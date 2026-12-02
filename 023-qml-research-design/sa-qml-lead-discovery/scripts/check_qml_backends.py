#!/usr/bin/env python3
"""Small actual-library tests. Missing optional packages are unvalidated, not passes."""
import argparse,importlib.util,importlib.metadata,json,math,sys
import numpy as np

def pennylane_check():
    import pennylane as qml
    dev=qml.device('default.qubit',wires=1)
    @qml.qnode(dev,interface='autograd',diff_method='parameter-shift')
    def circuit(theta):
        qml.RY(theta,wires=0)
        return qml.expval(qml.PauliZ(0))
    theta=qml.numpy.array(.37,requires_grad=True)
    value=float(circuit(theta));grad=float(qml.grad(circuit)(theta))
    assert abs(value-math.cos(.37))<1e-10
    assert abs(grad+math.sin(.37))<1e-7
    return {'expectation':value,'gradient':grad,'checks':['RY expectation','parameter-shift gradient']}

def aer_check():
    from qiskit import QuantumCircuit,transpile
    from qiskit_aer import AerSimulator
    from qiskit_aer.noise import NoiseModel,ReadoutError
    qc=QuantumCircuit(2,2);qc.x(0);qc.measure([0,1],[0,1])
    backend=AerSimulator();counts=backend.run(transpile(qc,backend,seed_transpiler=7),shots=128,seed_simulator=7).result().get_counts()
    assert counts=={'01':128},counts
    noise=NoiseModel();noise.add_readout_error(ReadoutError([[0.,1.],[1.,0.]]),[0])
    noisy=AerSimulator(noise_model=noise)
    changed=noisy.run(transpile(qc,noisy,seed_transpiler=7),shots=128,seed_simulator=7).result().get_counts()
    assert changed=={'00':128},changed
    return {'ideal_counts':counts,'deterministic_readout_flip_counts':changed,'checks':['asymmetric bit ordering','readout noise attached']}

def mitiq_check():
    import cirq
    from mitiq import Executor,zne
    from mitiq.zne.inference import LinearFactory
    from mitiq.zne.scaling import fold_gates_at_random
    q=cirq.LineQubit(0);circuit=cirq.Circuit(cirq.ry(.37)(q))
    calls=[]
    def exact_executor(program) -> float:
        state=cirq.Simulator(dtype=np.complex128).simulate(program).final_state_vector
        calls.append(len(list(program.all_operations())))
        return float(abs(state[0])**2-abs(state[1])**2)
    executor=Executor(exact_executor)
    raw=executor.evaluate(circuit)[0]
    folded=fold_gates_at_random(circuit,scale_factor=3.,seed=7)
    folded_value=exact_executor(folded)
    corrected=zne.execute_with_zne(circuit,exact_executor,factory=LinearFactory(scale_factors=[1.,3.]))
    assert abs(raw-math.cos(.37))<1e-10
    assert abs(folded_value-raw)<1e-10
    assert abs(float(corrected)-raw)<1e-8
    return {'raw':raw,'folded':folded_value,'zne_ideal':float(corrected),'backend_calls':len(calls),
      'checks':['typed float executor','ideal folding invariance','ideal ZNE consistency'],
      'limit':'Checks API wiring on an ideal circuit, not mitigation effectiveness under noise.'}

CHECKS={'pennylane':pennylane_check,'aer':aer_check,'mitiq':mitiq_check}
IMPORTS={'pennylane':'pennylane','aer':'qiskit_aer','mitiq':'mitiq'}
DISTS={'pennylane':'pennylane','aer':'qiskit-aer','mitiq':'mitiq'}
def run(names):
    results=[]
    for name in names:
        if importlib.util.find_spec(IMPORTS[name]) is None:
            results.append({'backend':name,'status':'missing_unvalidated'});continue
        try:results.append({'backend':name,'status':'passed','version':importlib.metadata.version(DISTS[name]),'result':CHECKS[name]()})
        except Exception as error:results.append({'backend':name,'status':'failed','error':f'{type(error).__name__}: {error}'})
    return results
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--backend',choices=['all',*CHECKS],default='all');args=parser.parse_args()
    results=run(list(CHECKS) if args.backend=='all' else [args.backend]);print(json.dumps(results,indent=2))
    sys.exit(1 if any(r['status']=='failed' for r in results) else 2 if any(r['status']=='missing_unvalidated' for r in results) else 0)
