#!/usr/bin/env python3
"""Tiny independent scientific references. Not production cryptography or a QKD proof."""
from fractions import Fraction
from itertools import product
import json, math

def bits(value, name='bits'):
    value=list(value)
    if not value or any(type(x) is not int or x not in (0,1) for x in value):
        raise ValueError(name+' must be a nonempty sequence of integer bits')
    return value

def binary_entropy(p):
    if not math.isfinite(p) or not 0<=p<=1:raise ValueError('Probability must be in [0,1]')
    return 0. if p in (0,1) else -p*math.log2(p)-(1-p)*math.log2(1-p)

def toeplitz_hash(message, seed, output_bits):
    """T[i,j]=seed[n-1+i-j]. Public seed must be independent and uniform in real use."""
    message=bits(message);seed=bits(seed,'seed');n=len(message)
    if type(output_bits) is not int or not 1<=output_bits<=n:raise ValueError('Use 1..input_length output bits')
    if len(seed)!=n+output_bits-1:raise ValueError('Toeplitz seed length must be n+ell-1')
    return [sum(seed[n-1+i-j]*message[j] for j in range(n))%2 for i in range(output_bits)]

def hypergeom_cdf(population,total_errors,sample,observed):
    """Exact rational CDF for a simple random sample without replacement."""
    if any(type(v) is not int for v in [population,total_errors,sample,observed]):raise ValueError('Counts must be integers')
    if not 1<=population<=2000 or not 0<=total_errors<=population or not 0<=sample<=population or not 0<=observed<=sample:raise ValueError('Invalid counts or reference ceiling exceeded')
    lo=max(0,sample-(population-total_errors));hi=min(observed,sample,total_errors)
    return Fraction(sum(math.comb(total_errors,x)*math.comb(population-total_errors,sample-x) for x in range(lo,hi+1)),math.comb(population,sample))

def remaining_error_upper(population,sample,observed,alpha=.05):
    """Invert a lower tail; confidence applies only to this random-sampling model.

    This bounds actual errors in remaining population positions. It is not by itself
    a phase-error bound or a security parameter for a complete QKD protocol.
    """
    if not math.isfinite(alpha) or not 0<alpha<1:raise ValueError('alpha must be in (0,1)')
    hypergeom_cdf(population,observed,sample,observed)
    if not 0<sample<population:raise ValueError('Both sample and remaining population must be nonempty')
    threshold=Fraction(str(alpha));lo=observed;hi=population-sample+observed
    while lo<hi:
        mid=(lo+hi+1)//2
        if hypergeom_cdf(population,mid,sample,observed)>threshold:lo=mid
        else:hi=mid-1
    return {'remaining_error_count_upper':lo-observed,'remaining_population':population-sample,'alpha':alpha,
            'scope':'Simple random sample without replacement of a fixed binary population; not a QKD phase-error theorem.'}

def assumed_entropy_length(input_bits,entropy_before_leakage,public_leakage,epsilon_pa):
    """Conservative nonsmooth LHL arithmetic under explicitly ASSUMED entropy.

    If a valid conditional min-entropy bound h remains after all transcript leakage,
    an independent uniform two-universal seed gives distance <= .5*sqrt(2**(ell-h)).
    ell <= h-2*log2(1/epsilon_pa) therefore gives <= epsilon_pa/2. Smoothing,
    authentication, PE and correctness contributions are NOT established here.
    """
    if type(input_bits) is not int or input_bits<1 or type(public_leakage) is not int or public_leakage<0:raise ValueError('Invalid lengths')
    if not math.isfinite(entropy_before_leakage) or not 0<=entropy_before_leakage<=input_bits:raise ValueError('Invalid entropy assumption')
    if not math.isfinite(epsilon_pa) or not 0<epsilon_pa<1:raise ValueError('Invalid PA epsilon')
    candidate=math.floor(entropy_before_leakage-public_leakage-2*math.log2(1/epsilon_pa))
    return {'output_bits':max(0,candidate),'abort':candidate<=0,'security_status':'unassessed: entropy and full protocol assumptions not certified',
            'scope':'Nonsmooth conditional-min-entropy chain-rule/LHL arithmetic only; supplied leakage bound must cover all required disclosures exactly once.'}

def exact_intercept_resend_qber():
    # Condition on matched Alice/Bob bases. Eve's incompatible basis randomizes twice.
    failures=Fraction(0);total=Fraction(0)
    for a,x,e,u,v in product((0,1),repeat=5):
        ebit=x if e==a else u
        bbit=ebit if e==a else v
        total+=1;failures+=bbit!=x
    return failures/total

def self_check():
    assert exact_intercept_resend_qber()==Fraction(1,4)
    assert binary_entropy(0)==0 and binary_entropy(.5)==1 and binary_entropy(1)==0
    # Independently verify two-universality of every nonzero 4-bit difference to 2 bits.
    collision_counts=[]
    for difference in product((0,1),repeat=4):
        if not any(difference):continue
        collisions=sum(toeplitz_hash(difference,seed,2)==[0,0] for seed in product((0,1),repeat=5))
        assert collisions==8;collision_counts.append(collisions)
    bound=remaining_error_upper(100,20,0)
    assert bound['remaining_error_count_upper']>0
    return {'status':'passed','intercept_resend_sifted_qber_exact':str(exact_intercept_resend_qber()),
            'toeplitz_nonzero_differences_checked':len(collision_counts),'seeds_per_difference':32,'collisions_each':8,
            'zero_observed_errors_bound_example':bound,'scope':'Tiny scientific references; no cryptographic RNG, authenticated exchange, entropy proof, or production security certification.'}

if __name__=='__main__':print(json.dumps(self_check(),indent=2))
