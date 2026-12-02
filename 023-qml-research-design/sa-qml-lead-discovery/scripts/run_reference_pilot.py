#!/usr/bin/env python3
"""Small, independent NumPy circuit/lifecycle check; not a quantum-advantage benchmark."""
from pathlib import Path
import argparse,datetime,hashlib,json,platform,time
import numpy as np

def ry(angle):
    c,s=np.cos(angle/2),np.sin(angle/2)
    return np.array([[c,-s],[s,c]],dtype=complex)

def expectation(x,theta):
    initial=np.array([1.,0.],dtype=complex)
    state=ry(theta)@ry(x)@initial
    return float(abs(state[0])**2-abs(state[1])**2)

def qvalues(x,theta):
    return np.array([expectation(float(v),float(theta)) for v in x])

def predict(x,params):
    theta,scale,bias=params
    return scale*qvalues(x,theta)+bias

def loss_grad(x,y,params):
    theta,scale,bias=params;q=qvalues(x,theta)
    dq=(qvalues(x,theta+np.pi/2)-qvalues(x,theta-np.pi/2))/2
    residual=scale*q+bias-y
    return np.mean(residual**2),np.array([np.mean(2*residual*scale*dq),np.mean(2*residual*q),np.mean(2*residual)])

def self_check():
    x=np.linspace(-2,2,7);p=np.array([.31,.8,.1]);y=np.sin(x)
    assert np.max(np.abs(qvalues(x,p[0])-np.cos(x+p[0])))<1e-12
    _,grad=loss_grad(x,y,p);eps=1e-6;finite=[]
    for j in range(3):
        d=np.zeros(3);d[j]=eps
        finite.append((np.mean((predict(x,p+d)-y)**2)-np.mean((predict(x,p-d)-y)**2))/(2*eps))
    error=float(np.max(np.abs(grad-finite)));assert error<1e-7
    features=np.column_stack([np.ones(len(x)),np.cos(x),np.sin(x)])
    exact=features@np.array([p[2],p[1]*np.cos(p[0]),-p[1]*np.sin(p[0])])
    assert np.max(np.abs(exact-predict(x,p)))<1e-12
    return {'statevector_formula':True,'loss_gradient_max_error':error,'classical_function_equivalence':True}

def mse(a,b):return float(np.mean((a-b)**2))
def write_json(path,obj):
    with path.open('x') as f:json.dump(obj,f,indent=2,allow_nan=False);f.write('\n')

def run(output,seeds,updates,shots):
    started=time.monotonic();output=Path(output)
    if output.exists():raise ValueError('Output already exists; use a fresh directory. No prior evidence is overwritten.')
    if not seeds or len(set(seeds))!=len(seeds) or updates<1 or updates>30 or shots<1 or shots>1024:
        raise ValueError('Use unique seeds, 1..30 updates, and 1..1024 evaluation shots')
    output.mkdir(parents=True)
    protocol={'study':'reference-pilot','stage':'implementation-and-lifecycle-check','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'question':'Can the pilot distinguish a one-qubit regression model from its exactly equivalent classical feature representation?',
      'competing_predictions':{'quantum_specific_gain':'Not supported if the matched classical representation reproduces predictions.',
                               'classical_equivalence':'a*cos(x+theta)+b equals a linear model on [1,cos(x),sin(x)].'},
      'circuit':'|0> -> RY(x) -> RY(theta) -> expectation Z; linear scale and bias',
      'data':'64 independent x draws per seed; y=0.7*cos(x)-0.2*sin(x)+0.1+N(0,0.05^2)',
      'splits':{'train':40,'development':12,'test':12},'seeds':seeds,'updates':updates,
      'evaluation_shots':shots,'readout_bitflip_probability':.03,'learning_rate':.1,
      'selection':'Choose minimum-development-loss parameter checkpoint; test used after selection only.',
      'limits':'No hardware, paid services, novel discovery, or quantum-advantage claim.'}
    write_json(output/'protocol.json',protocol)
    locked_hash=hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest()
    write_json(output/'protocol-lock.json',{'sha256':locked_hash,'independent_preregistration':False})
    checks=self_check();runs=[]
    for seed in seeds:
        rng=np.random.default_rng(seed);x=rng.uniform(-np.pi,np.pi,64);y=.7*np.cos(x)-.2*np.sin(x)+.1+rng.normal(0,.05,64)
        order=rng.permutation(64);train,dev,test=order[:40],order[40:52],order[52:]
        np.savez(output/f'data-seed-{seed}.npz',x=x,y=y,train=train,development=dev,test=test)
        params=np.array([rng.uniform(-.5,.5),.5,0.]);history=[];best=None;calls=0
        for update in range(updates):
            loss,grad=loss_grad(x[train],y[train],params);calls+=3*len(train)
            params-=.1*grad
            devloss=mse(predict(x[dev],params),y[dev]);calls+=len(dev)
            history.append({'update':update+1,'training_loss_before_update':float(loss),'development_loss_after_update':devloss,'gradient_norm':float(np.linalg.norm(grad))})
            if best is None or devloss<best[0]:best=(devloss,params.copy())
        chosen=best[1];qtest=predict(x[test],chosen);calls+=len(test)
        f=lambda values:np.column_stack([np.ones(len(values)),np.cos(values),np.sin(values)])
        matched=np.linalg.lstsq(f(x[train]),y[train],rcond=None)[0]
        linear=np.linalg.lstsq(np.column_stack([np.ones(len(train)),x[train]]),y[train],rcond=None)[0]
        constant=np.full(len(test),float(np.mean(y[train])))
        exact_classical=f(x[test])@np.array([chosen[2],chosen[1]*np.cos(chosen[0]),-chosen[1]*np.sin(chosen[0])])
        parity=float(np.max(np.abs(qtest-exact_classical)));assert parity<1e-12
        q=qvalues(x[test],chosen[0]);noisy_expectation=.94*q;calls+=len(test)
        shot_rng=np.random.default_rng(seed+100000)
        zero=shot_rng.binomial(shots,(noisy_expectation+1)/2)
        measured=chosen[1]*(2*zero/shots-1)+chosen[2]
        row={'seed':seed,'selected_parameters':chosen.tolist(),'selected_development_mse':best[0],
          'test_mse':{'quantum_exact':mse(qtest,y[test]),'classically_identical_parameters':mse(exact_classical,y[test]),
            'matched_features_fitted_classically':mse(f(x[test])@matched,y[test]),
            'linear_input':mse(np.column_stack([np.ones(len(test)),x[test]])@linear,y[test]),'constant':mse(constant,y[test]),
            'quantum_synthetic_readout_shots':mse(measured,y[test])},
          'parity_max_error':parity,'reference_exact_circuit_evaluations':calls,'synthetic_measurement_shots':shots*len(test),
          'note':'Analytic training plus synthetic readout evaluation; no Mitiq, PennyLane, Aer, or QPU execution.'}
        write_json(output/f'training-seed-{seed}.json',history);write_json(output/f'raw-counts-seed-{seed}.json',{'shots_each':shots,'test_ids':test.tolist(),'zero_counts':zero.tolist(),'one_counts':(shots-zero).tolist()})
        runs.append(row)
    assert hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest()==locked_hash
    report={'status':'reference_checks_passed','checks':checks,'runs':runs,'python':platform.python_version(),'numpy':np.__version__,
      'wall_seconds':time.monotonic()-started,'protocol_sha256':locked_hash,
      'finding':'The one-qubit function is exactly representable by a small classical feature model; this pilot establishes no quantum advantage.',
      'scope':'Small synthetic implementation/lifecycle demonstration; not broad scientific validation.'}
    write_json(output/'report.json',report)
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()}
    write_json(output/'artifact-manifest.json',manifest)
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output');parser.add_argument('--seeds',default='0,1');parser.add_argument('--updates',type=int,default=30);parser.add_argument('--shots',type=int,default=1024);parser.add_argument('--self-check',action='store_true');args=parser.parse_args()
    if args.self_check:print(json.dumps(self_check(),indent=2))
    elif not args.output:parser.error('--output is required unless --self-check is used')
    else:
        result=run(args.output,[int(x) for x in args.seeds.split(',')],args.updates,args.shots)
        print(json.dumps({'status':result['status'],'runs':len(result['runs']),'output':str(Path(args.output).resolve()),'scope':result['scope']},indent=2))
