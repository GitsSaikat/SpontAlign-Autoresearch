#!/usr/bin/env python3
"""Verify a sufficient exact rational PSD certificate Q = sum_i w_i b_i b_i^T.

Does not search for factors, certify an SDP optimum, or establish semantic adequacy.
"""
import argparse,json
from fractions import Fraction

def rational(value):
    if isinstance(value,bool) or not isinstance(value,(int,str)):
        raise ValueError('Use integer values or exact rational strings; floating values are rejected')
    return Fraction(value)

def check_certificate(data):
    if not isinstance(data,dict):raise ValueError('Expected a JSON object')
    q=data.get('matrix');rows=data.get('factor_rows');weights=data.get('weights')
    if not isinstance(q,list) or not 1<=len(q)<=32:raise ValueError('matrix must have 1 to 32 rows')
    n=len(q)
    if any(not isinstance(row,list) or len(row)!=n for row in q):raise ValueError('matrix must be square')
    if not isinstance(rows,list) or len(rows)>128 or any(not isinstance(row,list) or len(row)!=n for row in rows):raise ValueError('factor_rows must have at most 128 rows of matrix dimension')
    if not isinstance(weights,list) or len(weights)!=len(rows):raise ValueError('Provide one weight per factor row')
    q=[[rational(v) for v in row] for row in q];rows=[[rational(v) for v in row] for row in rows];weights=[rational(w) for w in weights]
    if any(w<0 for w in weights):raise ValueError('PSD certificate weights must be nonnegative')
    if any(q[i][j]!=q[j][i] for i in range(n) for j in range(n)):raise ValueError('matrix must be symmetric')
    reconstructed=[[sum((w*row[i]*row[j] for w,row in zip(weights,rows)),Fraction(0)) for j in range(n)] for i in range(n)]
    mismatches=[dict(row=i,column=j,target=str(q[i][j]),reconstructed=str(reconstructed[i][j])) for i in range(n) for j in range(n) if q[i][j]!=reconstructed[i][j]]
    passed=not mismatches
    return dict(evidence_type='exact-rational-psd-factor-certificate',certificate_valid=passed,matrix_dimension=n,factor_rows=len(rows),identity='Q = sum_i w_i b_i b_i^T, with w_i >= 0',mismatches=mismatches,conclusion='PSD for all real vectors under the supplied matrix identity' if passed else 'supplied sufficient certificate rejected; matrix PSD status unresolved',trust_boundary='Python Fraction checker and supplied coefficients; not Lean kernel checking, an SDP bound proof, or a tightness certificate')

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('input');args=parser.parse_args()
    try:
        with open(args.input,encoding='utf-8') as f:result=check_certificate(json.load(f))
    except (ValueError,TypeError,ZeroDivisionError) as error:parser.error(str(error))
    print(json.dumps(result,indent=2))
    return 0 if result['certificate_valid'] else 1
if __name__=='__main__':raise SystemExit(main())
