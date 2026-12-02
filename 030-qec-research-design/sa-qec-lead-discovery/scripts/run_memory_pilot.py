#!/usr/bin/env python3
"""Bounded fixed-shot Stim/PyMatching memory pilot; not a threshold or discovery claim."""
from pathlib import Path
import argparse,datetime,hashlib,importlib.metadata,json,math,time
import numpy as np
from qec_reference import self_check,zero_failure_upper

def interval(errors,shots):
    if not isinstance(errors,int) or not isinstance(shots,int) or shots<1 or not 0<=errors<=shots:raise ValueError('Invalid counts')
    p=errors/shots;z=1.959963984540054;den=1+z*z/shots
    middle=(p+z*z/(2*shots))/den;radius=z*math.sqrt(p*(1-p)/shots+z*z/(4*shots*shots))/den
    result={'estimate':p,'wilson_95pct':[max(0.,middle-radius),min(1.,middle+radius)],'sampling':'independent fixed-shot binomial; marginal intervals'}
    if errors==0:result['exact_95pct_one_sided_upper']=zero_failure_upper(shots)
    return result

def write_json(path,value):
    with path.open('x') as f:json.dump(value,f,indent=2,allow_nan=False);f.write('\n')

def run(output,shots=1000,seed=7,p=.005,distances=(3,5)):
    if not isinstance(shots,int) or not 1<=shots<=2000 or not 0<=p<=.05:raise ValueError('Use 1..2000 shots and 0..0.05 noise probability')
    if not distances or len(distances)>3 or len(set(distances))!=len(distances) or any(d not in [3,5] for d in distances):raise ValueError('Pilot distances must be unique members of {3,5}')
    output=Path(output)
    if output.exists():raise ValueError('Output already exists; choose a fresh location to preserve evidence')
    import stim,pymatching
    checks=self_check();output.mkdir(parents=True);started=time.monotonic()
    protocol={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'study':'fixed-shot memory pilot','stage':'exploratory implementation and comparison',
      'question':'How does a verified matching decoder compare with a zero-logical-frame baseline on the same generated memory shots?',
      'competing_explanations':['Matching uses detector information to predict logical frame.','An apparent benefit could arise from a frame/order mismatch; tiny exact mapping checks must precede interpretation.'],
      'code':'surface_code:rotated_memory_x','distances':list(distances),'rounds':'equal to distance','shots_per_task':shots,'seed':seed,
      'noise':{'after_clifford_depolarization':p,'before_round_data_depolarization':p,'after_reset_flip_probability':p,'before_measure_flip_probability':p},
      'comparators':['PyMatching from graphlike-decomposed DEM','always predict zero logical frame'],
      'decoder_information':'Known generated model and detector events, no true logical outcomes as inference input',
      'primary_event':'Any predicted logical observable differs from sampled truth, per complete memory shot',
      'stopping':'fixed shot count; no target-error stopping or postselection','selection':'none; no tuning or threshold fit',
      'interpretation':'Different distances have different round counts. These per-block rates are not a per-round scaling or threshold estimate.',
      'versions':{x:importlib.metadata.version(x) for x in ['stim','pymatching','numpy']}}
    write_json(output/'protocol.json',protocol);lock=hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest()
    write_json(output/'protocol-lock.json',{'sha256':lock,'independent_preregistration':False});results=[]
    for i,distance in enumerate(distances):
        circuit=stim.Circuit.generated(protocol['code'],distance=distance,rounds=distance,**protocol['noise'])
        (output/f'd{distance}.stim').write_text(str(circuit))
        original=circuit.detector_error_model();model=circuit.detector_error_model(decompose_errors=True)
        (output/f'd{distance}-original.dem').write_text(str(original));(output/f'd{distance}-matching.dem').write_text(str(model))
        construction=time.monotonic();decoder=pymatching.Matching.from_detector_error_model(model);build_seconds=time.monotonic()-construction
        sampler=circuit.compile_detector_sampler(seed=seed+i)
        t=time.monotonic();detectors,truth=sampler.sample(shots=shots,separate_observables=True);sample_seconds=time.monotonic()-t
        t=time.monotonic();predictions=decoder.decode_batch(detectors);decode_seconds=time.monotonic()-t
        if predictions.shape!=truth.shape:raise ValueError('Logical-observable shape mismatch')
        decoded_failure=np.any(predictions!=truth,axis=1);baseline_failure=np.any(truth,axis=1)
        np.savez_compressed(output/f'd{distance}-samples.npz',detectors=detectors,logical_truth=truth,predictions=predictions,
                            matching_failures=decoded_failure,zero_frame_failures=baseline_failure)
        fail=int(np.sum(decoded_failure));base=int(np.sum(baseline_failure))
        results.append({'distance':distance,'rounds':distance,'shots':shots,'discards':0,'num_qubits':circuit.num_qubits,
           'num_detectors':circuit.num_detectors,'num_observables':circuit.num_observables,
           'matching_failures':fail,'zero_frame_failures':base,'matching_rate':interval(fail,shots),'zero_frame_rate':interval(base,shots),
           'paired_failure_difference':float(np.mean(decoded_failure.astype(float)-baseline_failure.astype(float))),
           'decoder_build_seconds':build_seconds,'sampling_seconds':sample_seconds,'batch_decode_seconds':decode_seconds,
           'timing_limit':'Batch time on this CPU; not per-shot online latency or a hardware deadline result.',
           'model_limit':'Original and decomposed DEMs are retained; graphlike decomposition is not a universal guarantee of independent physical errors.'})
    assert hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest()==lock
    report={'status':'completed','checks':checks,'protocol_sha256':lock,'tasks':results,'wall_seconds':time.monotonic()-started,
       'claim_scope':'Small fixed-shot, one-basis synthetic memory comparison; no threshold, full fault-tolerance, or discovery claim.',
       'next_scientific_decision':'Inspect counts, mapping, and uncertainty before choosing a separately locked explanatory or confirmatory study.'}
    write_json(output/'report.json',report)
    write_json(output/'artifact-manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()})
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True);parser.add_argument('--shots',type=int,default=1000);parser.add_argument('--seed',type=int,default=7);parser.add_argument('--noise',type=float,default=.005);args=parser.parse_args()
    result=run(args.output,args.shots,args.seed,args.noise)
    print(json.dumps({'status':result['status'],'tasks':len(result['tasks']),'output':str(Path(args.output).resolve()),'claim_scope':result['claim_scope']},indent=2))
