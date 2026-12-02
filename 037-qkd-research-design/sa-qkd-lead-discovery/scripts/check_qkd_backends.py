#!/usr/bin/env python3
"""Optional TNO/SeQUeNCe convention smoke tests. No complete QKD security claim."""
import hashlib,importlib.metadata,inspect,json,math,shutil

def check_tno():
    import numpy as np
    from tno.quantum.communication.qkd_key_rate.quantum import standard_detector
    from tno.quantum.communication.qkd_key_rate.quantum.bb84 import BB84FullyAsymptoticKeyRateEstimate,compute_gain_and_error_rate
    from tno.quantum.communication.qkd_key_rate.classical import Message
    from tno.quantum.communication.qkd_key_rate.classical.privacy_amplification import PrivacyAmplification
    detector=standard_detector.customise(dark_count_rate=0,polarization_drift=0,efficiency_party=.8)
    mu=.5;loss=3.;eta=.8*10**(-loss/10)
    gain,error=compute_gain_and_error_rate(detector,[mu],loss)
    assert np.allclose(gain,[1-math.exp(-mu*eta)],atol=1e-12) and np.allclose(error,[0],atol=1e-12)
    rate=BB84FullyAsymptoticKeyRateEstimate(detector=detector).compute_rate(mu,loss)
    expected=mu*math.exp(-mu)*eta
    assert math.isclose(rate,expected,rel_tol=1e-10,abs_tol=1e-12)
    message=Message([0,1,1,0,1,0,0,1]);actual=PrivacyAmplification(8,0).do_hash(message,5)
    # Installed API uses a SHAKE-256 digest, not a randomly seeded Toeplitz family.
    assert bytes(message)==b'01101001'  # ASCII bit string, not packed bits or byte values 0/1.
    expected_digest=''.join(f'{x:08b}' for x in hashlib.shake_256(b'01101001').digest(1))[:5]
    assert actual==expected_digest
    implementation=inspect.getsource(PrivacyAmplification.do_hash)
    return {'checks':['ideal optical gain','ideal asymptotic single-photon contribution','actual hashing primitive/bit convention'],
            'rate':rate,'analytic_expected':expected,'hash_implementation_sha256':hashlib.sha256(implementation.encode()).hexdigest(),
            'primitive_observation':'Installed do_hash uses SHAKE-256; no automatic two-universal-extractor or composable secrecy claim.',
            'scope':'Known analytic/API limits only; not finite-key security, optimization validity, or production cryptography.'}

def check_sequence():
    from sequence.kernel.timeline import Timeline
    from sequence.topology.node import QKDNode
    from sequence.qkd.BB84 import pair_bb84_protocols
    from sequence.components.optical_channel import QuantumChannel,ClassicalChannel
    timeline=Timeline(10**9)
    params={'LightSource':{'frequency':10**6,'mean_photon_num':1}}
    a=QKDNode('alice',timeline,stack_size=1,seed=0,component_templates=params)
    b=QKDNode('bob',timeline,stack_size=1,seed=1,component_templates=params)
    pair_bb84_protocols(a.protocol_stack[0],b.protocol_stack[0])
    for src,dst in [(a,b),(b,a)]:
        classical=ClassicalChannel(src.name+'-classical',timeline,distance=10)
        classical.set_ends(src,dst.name)
        quantum=QuantumChannel(src.name+'-quantum',timeline,attenuation=0,distance=10,polarization_fidelity=1,frequency=10**6)
        quantum.set_ends(src,dst.name)
    class Sink:
        def __init__(self):self.values=[]
        def pop(self,info):self.values.append(info)
    sa=Sink();sb=Sink();a.protocol_stack[0].upper_protocols.append(sa);b.protocol_stack[0].upper_protocols.append(sb)
    timeline.init();a.protocol_stack[0].push(8,1);timeline.run()
    assert sa.values and sa.values==sb.values
    return {'checks':['paired BB84 event flow','classical/quantum channels','matching small synthetic output blocks'],
            'blocks':len(sa.values),'bits_per_requested_block':8,'stop_time_ps':10**9,'source_frequency_Hz':10**6,
            'scope':'Small simulated BB84 protocol output with matching bits; no authenticated finite-key secrecy certification.'}

def run():
    results=[]
    for name,distribution,fn in [('tno','tno.quantum.communication.qkd_key_rate',check_tno),('sequence','sequence',check_sequence)]:
        try:
            version=importlib.metadata.version(distribution)
        except importlib.metadata.PackageNotFoundError:
            results.append({'backend':name,'status':'missing_unexecuted'});continue
        try:results.append({'backend':name,'version':version,'status':'passed','result':fn()})
        except Exception as exc:results.append({'backend':name,'version':version,'status':'failed','error':type(exc).__name__+': '+str(exc)})
    results.append({'backend':'openqkdsecurity','status':'unexecuted','matlab_available':bool(shutil.which('matlab')),'reason':'MATLAB/CVX/QETLAB/solver stack not validated; source-guided workflows only.'})
    results.append({'backend':'qkdnetsim','status':'unexecuted','ns3_on_path':bool(shutil.which('ns3')),'reason':'No QKDNetSim/ns-3 build executed; source-guided workflows only.'})
    try:qosst_version=importlib.metadata.version('qosst-skr')
    except importlib.metadata.PackageNotFoundError:qosst_version=None
    results.append({'backend':'qosst','status':'unexecuted','installed_skr_version':qosst_version,'reason':'This check does not execute CV estimators or hardware. Validate in an independently resolved compatible QOSST environment.'})
    return results

if __name__=='__main__':
    results=run();print(json.dumps(results,indent=2));raise SystemExit(1 if any(r['status']=='failed' for r in results) else 0)
