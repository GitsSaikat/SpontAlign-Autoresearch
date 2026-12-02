#!/usr/bin/env python3
"""Check compatible energy units and algebraic closure of an explicit ordered cycle."""
import argparse,json,math,sys
FACTORS={'J/mol':0.001,'kJ/mol':1.0,'kcal/mol':4.184}
def number(value,label):
    if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):raise ValueError(label+' must be finite numeric data')
    return float(value)
def audit(record):
    conditions=record.get('conditions');states=record.get('state_definitions');edges=record.get('edges')
    if not isinstance(conditions,dict) or not {'temperature_K','phase','solvent','standard_state'}.issubset(conditions):raise ValueError('Explicit temperature_K, phase, solvent and standard_state are required')
    if number(conditions['temperature_K'],'temperature_K')<=0:raise ValueError('temperature_K must be positive')
    if any(not isinstance(conditions[k],str) or not conditions[k].strip() for k in ['phase','solvent','standard_state']):raise ValueError('Phase, solvent and standard state must be explicit nonempty labels')
    kind=record.get('energy_kind')
    if kind not in ['gibbs_free_energy','enthalpy','electronic_energy']:raise ValueError('Unsupported or missing energy_kind')
    if not isinstance(states,dict) or not states or any(not isinstance(v,str) or not v.strip() for v in states.values()):raise ValueError('Explicit state definitions are required')
    if not isinstance(edges,list) or len(edges)<2:raise ValueError('An ordered closed cycle requires at least two edges')
    tolerance=number(record.get('tolerance_kJ_per_mol'),'tolerance_kJ_per_mol')
    if tolerance<0:raise ValueError('Tolerance must be nonnegative')
    values=[]
    if any(not isinstance(edge,dict) for edge in edges):raise ValueError('Every edge must be an object')
    for i,edge in enumerate(edges):
        if edge.get('conditions')!=conditions:raise ValueError('Incompatible or missing conditions on edge '+str(i))
        if edge.get('energy_kind')!=kind:raise ValueError('Incompatible or missing energy kind on edge '+str(i))
        if edge.get('from') not in states or edge.get('to') not in states:raise ValueError('Undefined state on edge '+str(i))
        if edge['to']!=edges[(i+1)%len(edges)].get('from'):raise ValueError('Edges do not form an ordered closed cycle')
        unit=edge.get('unit')
        if unit not in FACTORS:raise ValueError('Unsupported energy unit on edge '+str(i))
        values.append(number(edge.get('value'),'energy value')*FACTORS[unit])
    residual=math.fsum(values)
    if not math.isfinite(residual):raise ValueError('Converted cycle residual is nonfinite')
    return {'energy_kind':kind,'conditions':conditions,'edge_energies_kJ_per_mol':values,'closure_residual_kJ_per_mol':residual,'tolerance_kJ_per_mol':tolerance,'closure_within_tolerance':abs(residual)<=tolerance,'scope':'Algebraic closure for supplied states and matching metadata only; no identity, stoichiometric/charge balance, uncertainty model, chemical accuracy or experimental validity established'}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('json_path');args=parser.parse_args()
    try:
        with open(args.json_path,encoding='utf-8') as handle:record=json.load(handle)
        if not isinstance(record,dict):raise ValueError('Cycle input must be an object')
        result=audit(record)
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as exc:
        print(json.dumps({'input_valid':False,'error':str(exc)}));return 2
    print(json.dumps({'input_valid':True,**result},indent=2));return 0 if result['closure_within_tolerance'] else 1
if __name__=='__main__':sys.exit(main())
