#!/usr/bin/env python3
"""Actual-library API and outcome checks. Missing optional packages are unvalidated."""
import argparse,importlib.util,importlib.metadata,json,sys,tempfile
from pathlib import Path
import numpy as np

def stim_check():
    import stim
    circuit=stim.Circuit.generated('surface_code:rotated_memory_x',distance=3,rounds=3)
    det,obs=circuit.compile_detector_sampler(seed=7).sample(shots=64,separate_observables=True)
    assert not np.any(det) and not np.any(obs)
    assert circuit.num_detectors>0 and circuit.num_observables==1
    return {'detectors':circuit.num_detectors,'observables':circuit.num_observables,'checks':['noiseless detectors','noiseless logical frame']}

def matching_check():
    import stim,pymatching
    circuit=stim.Circuit('R 0\nX_ERROR(0.1) 0\nM 0\nDETECTOR rec[-1]\nOBSERVABLE_INCLUDE(0) rec[-1]')
    model=circuit.detector_error_model();decoder=pymatching.Matching.from_detector_error_model(model)
    det,obs=circuit.compile_detector_sampler(seed=8).sample(shots=128,separate_observables=True)
    pred=decoder.decode_batch(det)
    assert pred.shape==obs.shape and not np.any(pred!=obs)
    return {'checks':['known detector-to-observable mapping','batch shape','exact logical predictions on one-fault toy'],'shots':128,
      'scope':'The toy is an API/convention check, not evidence of general decoding performance.'}

def ldpc_check():
    from ldpc import BpOsdDecoder
    from ldpc.bplsd_decoder import BpLsdDecoder
    h=np.array([[1,1,0],[0,1,1]],dtype=np.uint8);cases=[]
    for label,cls,kwargs in [('bp_osd',BpOsdDecoder,{'osd_method':'OSD_0','osd_order':0}),
                             ('bp_lsd',BpLsdDecoder,{'lsd_method':'LSD_0','lsd_order':0})]:
        decoder=cls(h,error_rate=.05,bp_method='minimum_sum',max_iter=10,**kwargs)
        for i in range(3):
            e=np.zeros(3,dtype=np.uint8);e[i]=1;sy=h@e%2;c=np.asarray(decoder.decode(sy),dtype=np.uint8)
            assert not np.any((h@c%2)!=sy)
            assert not np.any(e^c),'Toy repetition-code single-bit recovery failed'
        cases.append(label)
    return {'checks':['three single-bit syndromes','actual residual recovery on tiny repetition example'],'decoders':cases,
      'scope':'Classical component check; general quantum logical success requires separate logical operators.'}

def sinter_check():
    import stim,sinter
    task=sinter.Task(circuit=stim.Circuit.generated('repetition_code:memory',distance=3,rounds=3),json_metadata={'check':'noiseless','distance':3})
    with tempfile.TemporaryDirectory(prefix='sa-qec-sinter-') as d:
        csv=Path(d)/'results.csv'
        result=sinter.collect(num_workers=1,tasks=[task],decoders=['pymatching'],max_shots=32,save_resume_filepath=str(csv))
        assert len(result)==1 and result[0].shots==32 and result[0].errors==0 and result[0].discards==0
        reread=list(sinter.read_stats_from_csv_files(str(csv)))
        assert sum(s.shots for s in reread)==32
    return {'checks':['one-worker collection','noiseless outcome','CSV round-trip'],'shots':32,'note':'Noiseless zero errors is a correctness check, not a reliability estimate at nonzero noise.'}

CHECKS={'stim':stim_check,'pymatching':matching_check,'ldpc':ldpc_check,'sinter':sinter_check}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--backend',choices=['all',*CHECKS],default='all');args=parser.parse_args();results=[]
    for name in CHECKS if args.backend=='all' else [args.backend]:
        if importlib.util.find_spec(name) is None:results.append({'backend':name,'status':'missing_unvalidated'});continue
        try:results.append({'backend':name,'version':importlib.metadata.version(name),'status':'passed','result':CHECKS[name]()})
        except Exception as e:results.append({'backend':name,'status':'failed','error':f'{type(e).__name__}: {e}'})
    print(json.dumps(results,indent=2));return 1 if any(r['status']=='failed' for r in results) else 2 if any(r['status']=='missing_unvalidated' for r in results) else 0
if __name__=='__main__':sys.exit(main())
