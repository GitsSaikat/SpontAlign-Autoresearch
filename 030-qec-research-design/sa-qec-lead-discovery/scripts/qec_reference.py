#!/usr/bin/env python3
"""Independent tiny-code algebra/reference checks, not a general distance solver."""
import itertools,json,math
import numpy as np

def binary(value):
    array=np.asarray(value)
    if array.ndim!=2 or not np.all((array==0)|(array==1)):raise ValueError('Expected a binary matrix')
    return array.astype(np.uint8)

def gf2_rank(matrix):
    a=binary(matrix).copy();row=0
    for col in range(a.shape[1]):
        found=np.flatnonzero(a[row:,col])
        if not len(found):continue
        pivot=row+int(found[0]);a[[row,pivot]]=a[[pivot,row]]
        for i in range(a.shape[0]):
            if i!=row and a[i,col]:a[i]^=a[row]
        row+=1
        if row==a.shape[0]:break
    return row

def symplectic(a,b):
    a=binary(a);b=binary(b)
    if a.shape[1]!=b.shape[1] or a.shape[1]%2:raise ValueError('Expected equal x|z widths')
    n=a.shape[1]//2
    return (a[:,:n]@b[:,n:].T+a[:,n:]@b[:,:n].T)%2

def stabilizer_space(checks):
    checks=binary(checks)
    if len(checks)>16:raise ValueError('Tiny reference only: too many generators')
    vectors=np.array(list(itertools.product([0,1],repeat=len(checks))),dtype=np.uint8)
    return (vectors@checks)%2

def steane():
    h=np.array([[1,1,1,1,0,0,0],[1,1,0,0,1,1,0],[1,0,1,0,1,0,1]],dtype=np.uint8)
    zero=np.zeros_like(h);s=np.block([[h,zero],[zero,h]])
    logical_x=np.r_[np.ones(7,dtype=np.uint8),np.zeros(7,dtype=np.uint8)]
    logical_z=np.r_[np.zeros(7,dtype=np.uint8),np.ones(7,dtype=np.uint8)]
    return s,np.array([logical_x,logical_z])

def exhaustive_audit(checks,logicals):
    s=binary(checks);n=s.shape[1]//2
    if n>7:raise ValueError('Exhaustive reference is capped at seven physical qubits')
    if np.any(symplectic(s,s)):raise ValueError('Generators do not commute')
    group=stabilizer_space(s);group_keys={v.tobytes() for v in group}
    errors=np.array(list(itertools.product([0,1],repeat=2*n)),dtype=np.uint8)
    weights=np.sum(errors[:,:n]|errors[:,n:],axis=1);syndromes=symplectic(errors,s)
    normal=~np.any(syndromes,axis=1)
    nontrivial=[i for i in np.flatnonzero(normal) if errors[i].tobytes() not in group_keys]
    distance=int(np.min(weights[nontrivial])) if nontrivial else None
    decoder={}
    for i in np.argsort(weights,kind='stable'):
        key=syndromes[i].tobytes()
        if key not in decoder:decoder[key]=errors[i]
    single_ids=np.flatnonzero(weights==1);failed=0
    for i in single_ids:
        residual=errors[i]^decoder[syndromes[i].tobytes()]
        if residual.tobytes() not in group_keys:failed+=1
    return {'n':n,'stabilizer_rank':gf2_rank(s),'k':n-gf2_rank(s),'exact_pauli_distance':distance,
      'single_pauli_errors_checked':len(single_ids),'single_pauli_logical_failures':failed,
      'logicals_commute_with_stabilizers':not bool(np.any(symplectic(logicals,s))),
      'logical_commutation_matrix':symplectic(logicals,logicals).tolist(),
      'phase_limit':'Binary audit assumes the specified positive independent Steane generators; arbitrary signed redundant generators need a separate minus-identity audit.'}

def zero_failure_upper(shots,alpha=.05):
    if not isinstance(shots,int) or shots<1 or not 0<alpha<1:raise ValueError('Invalid fixed-shot bound inputs')
    return -math.expm1(math.log(alpha)/shots)

def exact_x_only_failure(p):
    if not 0<=p<=1:raise ValueError('Invalid bit-flip probability')
    s,_=steane();h=s[3:,7:];patterns=np.array(list(itertools.product([0,1],repeat=7)),dtype=np.uint8)
    weights=np.sum(patterns,axis=1);syndrome=patterns@h.T%2;corrections={}
    for i in np.argsort(weights,kind='stable'):corrections.setdefault(syndrome[i].tobytes(),patterns[i])
    x_stabilizers={v.tobytes() for v in stabilizer_space(s[:3,:7])}
    probability=0.
    for e,w,sy in zip(patterns,weights,syndrome):
        if (e^corrections[sy.tobytes()]).tobytes() not in x_stabilizers:probability+=p**int(w)*(1-p)**(7-int(w))
    return float(probability)

def self_check():
    s,l=steane();audit=exhaustive_audit(s,l)
    assert audit['n']==7 and audit['k']==1 and audit['exact_pauli_distance']==3
    assert audit['single_pauli_errors_checked']==21 and audit['single_pauli_logical_failures']==0
    assert audit['logical_commutation_matrix']==[[0,1],[1,0]]
    assert not np.any(symplectic(l[:1],s)) and np.any(symplectic(l[:1],l))
    assert zero_failure_upper(1000)>0
    assert exact_x_only_failure(0)==0 and abs(exact_x_only_failure(.5)-.5)<1e-12
    return {'status':'passed','code_audit':audit,'syndrome_zero_can_be_logical_failure':True,
      'zero_failures_1000_fixed_shots_95pct_upper':zero_failure_upper(1000),
      'x_only_code_capacity_logical_failure_p_005':exact_x_only_failure(.05),
      'scope':'Exact tiny-code checks under declared conventions; not a new code, threshold result, hardware validation, or general distance proof.'}

if __name__=='__main__':print(json.dumps(self_check(),indent=2))
