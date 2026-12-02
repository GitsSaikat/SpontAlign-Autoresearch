#!/usr/bin/env python3
"""Validate an explicit finite questionnaire routing graph; standard library only.

Each item lists response-code-to-next-item routes. null is a terminal.
This verifies the graph, not natural-language skip predicates or platform behavior.
"""
import argparse,json,sys

def validate(spec):
    errors=[]
    if not isinstance(spec,dict):return {'passed':False,'errors':['Instrument must be an object']}
    items=spec.get('items');start=spec.get('start')
    if not isinstance(items,list) or not items:
        return {'passed':False,'errors':['items must be a nonempty list']}
    if len(items)>500:return {'passed':False,'errors':['Use at most 500 items per instrument graph']}
    by_id={}
    for n,item in enumerate(items):
        if not isinstance(item,dict):errors.append(f'Item {n} must be an object');continue
        key=item.get('id')
        if not isinstance(key,str) or not key:errors.append(f'Item {n} needs a string id');continue
        if key in by_id:errors.append('Duplicate item id: '+key);continue
        by_id[key]=item
        responses=item.get('responses');routes=item.get('routes')
        if not isinstance(responses,list) or not responses or any(not isinstance(x,str) or not x for x in responses):
            errors.append('Response codes must be nonempty strings: '+key);continue
        if len(set(responses))!=len(responses):errors.append('Duplicate response code: '+key)
        if not isinstance(routes,dict):errors.append('Routes must be an object: '+key);continue
        if set(routes)!=set(responses):errors.append('Route keys must match response codes: '+key)
        if any(t is not None and not isinstance(t,str) for t in routes.values()):errors.append('Route targets must be item ids or null: '+key)
    if not isinstance(start,str) or start not in by_id:errors.append('start must reference an item')
    for key,item in by_id.items():
        routes=item.get('routes')
        if not isinstance(routes,dict):continue
        for target in routes.values():
            if isinstance(target,str) and target not in by_id:errors.append('Unknown route target from '+key+': '+target)
    if errors:return {'passed':False,'errors':errors}
    colors={};reached=set();cycle=set();terminals=0
    def visit(key):
        nonlocal terminals
        if colors.get(key)==1:cycle.add(key);return
        if colors.get(key)==2:return
        colors[key]=1;reached.add(key)
        for target in by_id[key]['routes'].values():
            if target is None:terminals+=1
            else:visit(target)
        colors[key]=2
    visit(start)
    if cycle:errors.append('Routing cycle: '+', '.join(sorted(cycle)))
    unreachable=set(by_id)-reached
    if unreachable:errors.append('Unreachable items: '+', '.join(sorted(unreachable)))
    if not terminals:errors.append('No terminal route is reachable')
    return {'passed':not errors,'errors':errors,'items':len(by_id),'reachable_items':len(reached),'terminal_edges':terminals,
            'scope':'Explicit response routing graph only; separately test predicates, item wording, displays and the fielding system.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('instrument');args=p.parse_args()
    try:
        with open(args.instrument,encoding='utf-8') as f:result=validate(json.load(f))
    except (OSError,ValueError) as e:result={'passed':False,'errors':[str(e)]}
    print(json.dumps(result,indent=2));return 0 if result['passed'] else 1
if __name__=='__main__':sys.exit(main())
