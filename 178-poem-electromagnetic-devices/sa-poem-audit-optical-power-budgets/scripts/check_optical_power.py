#!/usr/bin/env python3
"""Check arithmetic of a declared complete steady-state passive power budget."""
import argparse,json,math

def audit(record):
    if record.get('regime')!='steady_state' or record.get('passive') is not True or record.get('budget_complete') is not True or record.get('values_are_power') is not True:
        return {'assessed':False,'passed':None,'reason':'Requires a declared complete steady-state passive budget of power quantities.','scope':'Arithmetic under supplied assumptions; not a certificate of physical completeness.'}
    if record.get('units') not in ('W','normalized_power'):
        return {'assessed':False,'passed':None,'reason':'Use a single declared W or normalized_power convention for every term.','scope':'No implicit unit conversion.'}
    def number(value,name):
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):raise ValueError(name+' must be a finite number')
        if value<0:raise ValueError(name+' must be nonnegative under the outward-power convention')
        return float(value)
    incident=number(record.get('incident'),'incident')
    if incident<=0:raise ValueError('incident must be positive')
    outgoing=record.get('outgoing')
    if not isinstance(outgoing,dict) or not outgoing:raise ValueError('outgoing must name all represented channels; use an explicit zero channel if needed')
    total_out=math.fsum(number(v,'outgoing.'+str(k)) for k,v in outgoing.items())
    absorbed=number(record.get('absorbed'),'absorbed')
    absolute=number(record.get('absolute_tolerance',0.0),'absolute_tolerance')
    relative=number(record.get('relative_tolerance',0.0),'relative_tolerance')
    tolerance=absolute+relative*incident
    residual=math.fsum([incident,-total_out,-absorbed])
    return {'assessed':True,'passed':abs(residual)<=tolerance,'incident':incident,'outgoing_total':total_out,'absorbed':absorbed,'balance_residual':residual,'tolerance':tolerance,'units':record['units'],'scope':'Arithmetic only. Completeness, passivity, numerical convergence and monitor definitions require separate evidence.'}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('record');args=parser.parse_args()
    try:
        with open(args.record,encoding='utf-8') as f:result=audit(json.load(f))
    except (ValueError,TypeError,OSError) as error:
        print(json.dumps({'assessed':False,'passed':None,'input_error':str(error)},indent=2));return 2
    print(json.dumps(result,indent=2));return 0 if result['passed'] is True else (1 if result['passed'] is False else 2)
if __name__=='__main__':raise SystemExit(main())
