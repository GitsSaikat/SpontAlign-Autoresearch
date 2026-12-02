#!/usr/bin/env python3
"""Audit declared fit partitions, target dependencies and timestamp availability.

This checks the supplied plan; inspect actual code and execution logs separately.
"""
import argparse,json,sys
from datetime import datetime

def audit(plan):
    errors=[]
    if not isinstance(plan,dict):return {'passed':False,'errors':['Plan must be an object']}
    def moment(value,label):
        try:
            if not isinstance(value,str):raise ValueError()
            stamp=datetime.fromisoformat(value.replace('Z','+00:00'))
            if stamp.tzinfo is None or stamp.utcoffset() is None:raise ValueError()
            return stamp
        except ValueError:errors.append('Timezone-aware ISO timestamp required: '+label);return None
    prediction=moment(plan.get('prediction_at'),'prediction_at')
    protected=plan.get('protected_fit_splits');sources=plan.get('sources');features=plan.get('features')
    if not isinstance(protected,list) or not protected or any(not isinstance(x,str) or not x for x in protected):errors.append('Declare nonempty protected_fit_splits')
    if not isinstance(sources,list) or not sources:errors.append('Declare nonempty sources')
    if not isinstance(features,list) or not features:errors.append('Declare nonempty features')
    if errors:return {'passed':False,'errors':errors}
    if len(sources)+len(features)>500:return {'passed':False,'errors':['Use at most 500 nodes per plan']}
    nodes={};times={};source_names=set();feature_names=set()
    for kind,records in [('source',sources),('feature',features)]:
        for record in records:
            if not isinstance(record,dict):errors.append('Every node must be an object');continue
            name=record.get('name')
            if not isinstance(name,str) or not name:errors.append('Every node needs a nonempty name');continue
            if name in nodes:errors.append('Duplicate node: '+name);continue
            nodes[name]=record
            if kind=='source':
                source_names.add(name)
                if record.get('role') not in ('input','target'):errors.append('Invalid source role: '+name)
                times[name]=moment(record.get('available_at'),name)
            else:
                feature_names.add(name);parents=record.get('inputs');fit=record.get('fit_splits')
                if not isinstance(parents,list) or not parents or any(not isinstance(x,str) or not x for x in parents):errors.append('Feature needs input names: '+name)
                if not isinstance(fit,list) or any(not isinstance(x,str) or not x for x in fit):errors.append('Declare fit_splits for '+name)
                elif set(fit)&set(protected):errors.append('Fit uses protected split: '+name)
                for flag in ('target_encoded','out_of_fold'):
                    if flag in record and not isinstance(record[flag],bool):errors.append('Flag must be boolean: '+name+'.'+flag)
                if 'available_at' in record:times[name]=moment(record['available_at'],name)
    if errors:return {'passed':False,'errors':errors}
    for name in feature_names:
        for parent in nodes[name]['inputs']:
            if parent not in nodes:errors.append('Unknown input '+parent+' for '+name)
    if errors:return {'passed':False,'errors':errors}
    colors={};available={}
    def visit(name):
        if colors.get(name)==1:errors.append('Dependency cycle at '+name);return prediction
        if colors.get(name)==2:return available[name]
        colors[name]=1;record=nodes[name];stamps=[]
        if name in source_names:stamps.append(times[name])
        else:
            for parent in record['inputs']:
                stamps.append(visit(parent))
                if parent in source_names and nodes[parent]['role']=='target' and not (record.get('target_encoded') is True and record.get('out_of_fold') is True):
                    errors.append('Raw target dependency requires declared out-of-fold target encoding: '+name)
            if name in times:stamps.append(times[name])
        available[name]=max(stamps);colors[name]=2
        if name in feature_names and available[name]>prediction:errors.append('Feature unavailable at prediction time: '+name)
        return available[name]
    for name in sorted(feature_names):visit(name)
    return {'passed':not errors,'errors':sorted(set(errors)),'features':len(feature_names),
            'effective_availability':{k:v.isoformat() for k,v in sorted(available.items()) if k in feature_names},
            'scope':'Declared lineage only; verify out-of-fold construction, partition identities and timestamps against code and logs.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('plan');args=p.parse_args()
    try:
        with open(args.plan,encoding='utf-8') as f:result=audit(json.load(f))
    except (OSError,ValueError) as e:result={'passed':False,'errors':[str(e)]}
    print(json.dumps(result,indent=2));return 0 if result['passed'] else 1
if __name__=='__main__':sys.exit(main())
