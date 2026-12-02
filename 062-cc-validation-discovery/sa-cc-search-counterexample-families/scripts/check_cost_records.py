#!/usr/bin/env python3
"""Check finite exact cost records against a specified bound; never infer Big O."""
import argparse,json
from fractions import Fraction

def check_records(data):
    if not isinstance(data,dict):raise ValueError('Expected a JSON object')
    def natural(value,label):
        if type(value) is not int or value<0:raise ValueError(label+' must be a nonnegative integer')
        return value
    constant=data.get('constant');offset=data.get('offset','0')
    if not isinstance(constant,(str,int)) or isinstance(constant,bool):raise ValueError('constant must be an exact integer or rational string')
    if not isinstance(offset,(str,int)) or isinstance(offset,bool):raise ValueError('offset must be an exact integer or rational string')
    constant=Fraction(constant);offset=Fraction(offset)
    if constant<0 or offset<0:raise ValueError('constant and offset must be nonnegative')
    exponent=natural(data.get('exponent'),'exponent');threshold=natural(data.get('threshold'),'threshold')
    records=data.get('records')
    if not isinstance(records,list) or not records:raise ValueError('Provide a nonempty records array')
    checked=[];ignored=0
    for record in records:
        if not isinstance(record,dict):raise ValueError('Each record must be an object')
        n=natural(record.get('input_size'),'input_size');cost=natural(record.get('cost'),'cost')
        if n<threshold:ignored+=1;continue
        bound=constant*n**exponent+offset
        checked.append(dict(input_size=n,cost=cost,bound=str(bound),satisfies=cost<=bound))
    return dict(evidence_type='finite-exact-record-check',statement='cost <= constant * input_size**exponent + offset for supplied records at or above threshold',constant=str(constant),offset=str(offset),exponent=exponent,threshold=threshold,checked=len(checked),ignored_below_threshold=ignored,violations=[r for r in checked if not r['satisfies']],records=checked,asymptotic_status='not-established',semantic_status='input sizes and costs are supplied claims; not independently measured or proved')

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('input');args=parser.parse_args()
    try:
        with open(args.input,encoding='utf-8') as f:result=check_records(json.load(f))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as error:parser.error(str(error))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
