#!/usr/bin/env python3
"""Bounded synthetic BB84 sifting/estimation pilot; deliberately produces NO secret key."""
from pathlib import Path
import argparse,csv,datetime,hashlib,json,random,time
from qkd_reference import remaining_error_upper,self_check

def write_json(path,value):
    with path.open('x') as f:json.dump(value,f,indent=2,allow_nan=False);f.write('\n')

def simulate(pulses,intercept,seed):
    rng=random.Random(seed);rows=[]
    for i in range(pulses):
        a=rng.randrange(2);x=rng.randrange(2);b=rng.randrange(2)
        basis=a;bit=x
        if intercept:
            e=rng.randrange(2);bit=x if e==a else rng.randrange(2);basis=e
        y=bit if b==basis else rng.randrange(2)
        rows.append({'pulse':i,'alice_basis':a,'bob_basis':b,'alice_bit':x,'bob_bit':y,'sifted':int(a==b),'public_estimation':0})
    return rows,rng

def run(output,pulses=2000,seed=19):
    if type(pulses) is not int or not 40<=pulses<=2000:raise ValueError('Use 40..2000 synthetic pulses per configuration')
    if type(seed) is not int or seed<0:raise ValueError('Use a nonnegative integer seed')
    output=Path(output)
    if output.exists():raise ValueError('Choose a fresh output path; previous evidence is preserved')
    checks=self_check();started=time.monotonic();output.mkdir(parents=True)
    protocol={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':'synthetic implementation pilot',
      'question':'Does a tiny matched-basis BB84 reference reproduce ideal zero QBER and the known intercept-resend disturbance?',
      'competing_explanations':['Expected disturbance arises from Eve choosing an incompatible basis.','Incorrect basis/bit alignment creates or hides apparent disturbance.'],
      'configurations':['ideal single-photon noiseless forwarding','full intercept-resend with uniform independent Eve basis'],
      'pulses_per_configuration':pulses,'seed':seed,'rng':'Python random for synthetic reproducibility only, NOT cryptographic randomness',
      'model':'Ideal two-basis single-photon measurement; no loss, device imperfections, finite-key security reduction, authenticated exchange, reconciliation, or privacy amplification.',
      'sampling':'Uniform one-quarter sample of sifted positions without replacement; exact hypergeometric inversion for remaining actual bit errors',
      'stopping':'Fixed emitted pulses; no outcome-based retries','security_status':'unassessed; no secret key is generated or certified','budget':'Two configurations, <=2000 pulses each, one worker, no hardware'}
    write_json(output/'protocol.json',protocol)
    digest=hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest();write_json(output/'protocol-lock.json',{'sha256':digest})
    results=[]
    for intercept in [False,True]:
        rows,rng=simulate(pulses,intercept,seed+int(intercept));sift=[r for r in rows if r['sifted']]
        if len(sift)<4:raise RuntimeError('Too few sifted events; preserve partial record and diagnose')
        sample=rng.sample(sift,max(1,len(sift)//4));sample_ids={r['pulse'] for r in sample}
        for r in rows:r['public_estimation']=int(r['pulse'] in sample_ids)
        k=sum(r['alice_bit']!=r['bob_bit'] for r in sample)
        bound=remaining_error_upper(len(sift),len(sample),k)
        remainder=[r for r in sift if not r['public_estimation']]
        actual_remaining=sum(r['alice_bit']!=r['bob_bit'] for r in remainder)
        observed=sum(r['alice_bit']!=r['bob_bit'] for r in sift)
        if not intercept:assert observed==0
        name='intercept-resend' if intercept else 'ideal'
        with (output/(name+'-SYNTHETIC.csv')).open('x',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
        results.append({'configuration':name,'emitted_pulses':pulses,'sifted':len(sift),'basis_discarded':pulses-len(sift),
          'public_estimation_bits':len(sample),'sample_bit_errors':k,'sample_qber':k/len(sample),'remaining_candidate_bits':len(remainder),
          'remaining_error_upper':bound,'synthetic_evaluation_only_full_sifted_errors':observed,'synthetic_evaluation_only_full_sifted_qber':observed/len(sift),
          'synthetic_evaluation_only_remaining_errors':actual_remaining,'inference_note':'Synthetic truth is evaluation-only; estimator sees sample errors and lengths. A 95% bound is not guaranteed to cover every realized run.',
          'secret_bits_certified':None,'key_status':'No secret key emitted; retained candidates are unprocessed, potentially compromised synthetic bits.'})
    report={'status':'completed','checks':checks,'protocol_sha256':digest,'results':results,'wall_seconds':time.monotonic()-started,
      'claim_scope':'Known synthetic protocol effect and sample-count correctness only; neither general attack detection nor end-to-end QKD secrecy.',
      'next_decision':'Audit applicable phase-error/entropy proof, authentication, leakage and finite-key budget before proposing a security calculation.'}
    write_json(output/'report.json',report)
    write_json(output/'artifact-manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()})
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True);parser.add_argument('--pulses',type=int,default=2000);parser.add_argument('--seed',type=int,default=19)
    args=parser.parse_args();print(json.dumps(run(args.output,args.pulses,args.seed),indent=2))
