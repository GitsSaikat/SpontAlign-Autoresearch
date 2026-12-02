#!/usr/bin/env python3
"""Audit an explicitly supplied unit table; labels do not prove independence."""
import argparse,csv,json,sys
from collections import Counter,defaultdict
REQUIRED={'observation_id','biological_unit','condition','batch'}
def audit(rows):
    rows=list(rows)
    if not rows:raise ValueError('Unit table has no observations')
    seen=set();units=defaultdict(set);batches=defaultdict(set);per_unit=Counter()
    for row in rows:
        if not REQUIRED.issubset(row) or any(not isinstance(row[k],str) or not row[k].strip() for k in REQUIRED):
            raise ValueError('Every observation needs nonempty observation_id, biological_unit, condition and batch')
        values={k:row[k].strip() for k in REQUIRED}
        if values['observation_id'] in seen:raise ValueError('Duplicate observation_id: '+values['observation_id'])
        seen.add(values['observation_id']);units[values['condition']].add(values['biological_unit'])
        batches[values['batch']].add(values['condition']);per_unit[values['biological_unit']]+=1
    counts={k:len(v) for k,v in sorted(units.items())};shared=sorted(k for k,v in batches.items() if len(v)>1);warnings=[]
    if len(units)<2:warnings.append('Only one condition: no between-condition comparison is represented')
    if any(n<2 for n in counts.values()):warnings.append('At least one condition has fewer than two labeled biological units')
    if len(units)>1 and not shared:warnings.append('Condition and batch are inseparable in the supplied labels: no batch contains multiple conditions')
    return {'observations':len(rows),'labeled_biological_units':len(per_unit),'units_per_condition':counts,'observations_per_unit':dict(sorted(per_unit.items())),'batches_with_multiple_conditions':shared,'warnings':warnings,'scope':'Counts and overlap of supplied labels only; not proof of independence, randomization, power, estimability under arbitrary models, or biological validity'}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('csv_path');args=parser.parse_args()
    try:
        with open(args.csv_path,newline='',encoding='utf-8') as handle:result=audit(csv.DictReader(handle))
    except (OSError,ValueError,csv.Error) as exc:
        print(json.dumps({'input_valid':False,'error':str(exc)}));return 2
    print(json.dumps({'input_valid':True,**result},indent=2));return 0
if __name__=='__main__':sys.exit(main())
