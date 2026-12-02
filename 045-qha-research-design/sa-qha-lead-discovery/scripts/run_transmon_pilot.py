#!/usr/bin/env python3
"""Bounded three-candidate charge-basis design/convergence pilot; no field/fabrication claim."""
from pathlib import Path
import argparse,datetime,hashlib,importlib.metadata,json,platform,time
import numpy as np
from hardware_reference import transmon_levels,transmon_observables,purcell_t1_seconds

def write_json(path,value):
    with path.open('x') as f:json.dump(value,f,indent=2,allow_nan=False);f.write('\n')

def run(output,ejs=(18.,20.,22.),ec=.3,resonator_ghz=9.):
    if not 1<=len(ejs)<=3 or len(set(ejs))!=len(ejs) or any(not np.isfinite(x) or not 5<=x<=40 for x in ejs):raise ValueError('Use up to three distinct EJ/h values in 5..40 GHz')
    if not np.isfinite(ec) or not .1<=ec<=.5:raise ValueError('Use EC/h in 0.1..0.5 GHz')
    if not np.isfinite(resonator_ghz) or not 3<=resonator_ghz<=12:raise ValueError('Use a resonator frequency in 3..12 GHz')
    output=Path(output)
    if output.exists():raise ValueError('Use a fresh output path to preserve previous evidence')
    output.mkdir(parents=True);started=time.monotonic()
    protocol={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':'synthetic reduced-model pilot',
      'question':'How do three nominal Josephson energies change transmon frequency, anharmonicity and a declared Purcell estimate after charge-basis refinement?',
      'competing_explanations':['Josephson energy changes charge-basis eigenstates and transition frequency.','An apparent difference could arise from insufficient charge cutoff or Hz/angular-rate mismatch.'],
      'model':'H/h = 4 EC/h (n-ng)^2 - EJ/h cos(phi), nearest-neighbor charge representation','EJ_over_h_GHz':list(ejs),'EC_over_h_GHz':ec,'ng':0,
      'charge_cutoffs':[10,15,20],'convergence_gate_GHz':1e-8,'reference_resonator_frequency_Hz':resonator_ghz*1e9,'coupling_g_over_2pi_Hz':.1e9,
      'resonator_linewidth_kappa_over_2pi_Hz':1e6,'loss_model':'Single-mode dispersive Purcell only; not a total T1 or measured loss model.',
      'selection':'No optimizer or winning-device claim; fixed three candidates.','budget':'<=3 designs and <=9 matrix diagonalizations, one local process; no paid services or laboratory actions.',
      'stopping':'Fixed design/refinement grid; stop interpretation on failed convergence or dispersive validity.',
      'implementation':{'python':platform.python_version(),'numpy':importlib.metadata.version('numpy')},
      'claim_scope':'Reduced-model parameter tradeoff and numerical checks only; no geometry, fabrication, full coherence, yield or architecture superiority.'}
    write_json(output/'protocol.json',protocol);digest=hashlib.sha256((output/'protocol.json').read_bytes()).hexdigest();write_json(output/'protocol-lock.json',{'sha256':digest})
    results=[];evaluations=0
    for ej in ejs:
        rows=[];spectra=[]
        for cutoff in [10,15,20]:
            levels=transmon_levels(ej,ec,ncut=cutoff);evaluations+=1;spectra.append(levels)
            rows.append(dict(charge_cutoff=cutoff,levels_GHz=levels.tolist(),**transmon_observables(levels)))
        difference=float(np.max(abs((spectra[-1]-spectra[-1][0])-(spectra[-2]-spectra[-2][0]))))
        valid=difference<=protocol['convergence_gate_GHz'];final=rows[-1]
        try:
            t1=purcell_t1_seconds(final['f01_GHz']*1e9,resonator_ghz*1e9,.1e9,1e6);purcell_status='within declared dispersive-ratio gate'
        except ValueError as exc:t1=None;purcell_status='unassessed: '+str(exc)
        results.append({'EJ_over_h_GHz':ej,'refinement':rows,'last_transition_change_GHz':difference,'convergence_passed':valid,
          'Purcell_T1_seconds':t1,'Purcell_status':purcell_status,'interpretation':'Nominal reduced-model result; other loss mechanisms, process distributions and control/readout effects are not evaluated.'})
    report={'status':'completed','protocol_sha256':digest,'matrix_evaluations':evaluations,'results':results,'wall_seconds':time.monotonic()-started,
      'claim_status':'bounded simulation evidence; no discovery or measured performance claim','next_decision':'Choose a discriminating coupling/loss or process-sensitivity question, validate its physical model, then lock a separately budgeted study.'}
    write_json(output/'report.json',report);write_json(output/'artifact-manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()})
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True);parser.add_argument('--resonator-frequency-ghz',type=float,default=9.);args=parser.parse_args();print(json.dumps(run(args.output,resonator_ghz=args.resonator_frequency_ghz),indent=2))
