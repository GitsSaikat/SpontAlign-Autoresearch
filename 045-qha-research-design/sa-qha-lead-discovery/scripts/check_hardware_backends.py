#!/usr/bin/env python3
"""Optional API/convention checks, explicitly scoped below full hardware validation."""
import contextlib,importlib.metadata,io,json,math,tempfile
from pathlib import Path
import numpy as np
from hardware_reference import transmon_levels

def check_scqubits():
    import scqubits as scq
    qubit=scq.Transmon(EJ=20.,EC=.3,ng=.17,ncut=15,truncated_dim=4)
    actual=qubit.eigenvals(evals_count=4);reference=transmon_levels(20.,.3,.17,ncut=15)
    delta=float(np.max(abs((actual-actual[0])-(reference-reference[0]))))
    assert delta<1e-9
    return {'checks':['actual four-level eigenspectrum','independent charge-basis matrix','GHz convention'],
            'max_transition_difference_GHz':delta,'scope':'A single transmon convention check, not a fabricated device or general circuit verification.'}

def check_qutip():
    import qutip as qt
    times=np.linspace(0,40,41);gamma=.05;annihilation=qt.destroy(2);rho0=qt.ket2dm(qt.basis(2,1))
    result=qt.mesolve(0*qt.sigmaz(),rho0,times,[math.sqrt(gamma)*annihilation],options={'rtol':1e-10,'atol':1e-12})
    excited=np.array([float(np.real(state[1,1])) for state in result.states]);expected=np.exp(-gamma*times)
    difference=float(np.max(abs(excited-expected)));assert difference<1e-8
    assert all(abs(state.tr()-1)<1e-10 and min(state.eigenenergies())>=-1e-10 for state in result.states)
    return {'checks':['amplitude damping versus analytic population decay','trace','positivity','sqrt(rate) collapse coefficient'],
            'time_unit':'microseconds','gamma_per_microsecond':gamma,'max_population_error':difference,
            'scope':'Two-level Markovian API/numerical check, not a calibrated noise model or gate measurement.'}

def check_gdsfactory():
    import gdsfactory as gf
    import klayout.db as kdb
    gf.gpdk.PDK.activate()
    component=gf.components.straight(length=10,cross_section=gf.cross_section.strip(width=.5,layer=(1,0)))
    port1=component.ports['o1'];port2=component.ports['o2']
    assert np.allclose(port1.center,[0,0]) and np.allclose(port2.center,[10,0])
    assert math.isclose(port1.width,.5) and math.isclose(port2.width,.5)
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'synthetic_straight.gds';component.write_gds(path,with_metadata=False)
        layout=kdb.Layout();layout.read(str(path));top=layout.top_cell();box=top.dbbox()
        assert math.isclose(box.width(),10,abs_tol=1e-6) and math.isclose(box.height(),.5,abs_tol=1e-6)
        layer_index=layout.layer(1,0);area=kdb.Region(top.begin_shapes_rec(layer_index)).area()*layout.dbu**2
        assert math.isclose(area,5,abs_tol=1e-6)
    return {'checks':['declared port centers/widths','GDS export/reimport with KLayout','10 x 0.5 micrometer geometry/layer/area'],
            'area_square_micrometers':area,'scope':'Generic-PDK synthetic geometry only; no foundry DRC/LVS, fabrication signoff, photonic field calculation or connectivity proof.'}

def run():
    results=[]
    for name,distribution,fn in [('scqubits','scqubits',check_scqubits),('qutip','qutip',check_qutip),('gdsfactory','gdsfactory',check_gdsfactory)]:
        try:version=importlib.metadata.version(distribution)
        except importlib.metadata.PackageNotFoundError:results.append({'backend':name,'status':'missing_unexecuted'});continue
        captured=io.StringIO()
        try:
            with contextlib.redirect_stdout(captured):answer=fn()
            results.append({'backend':name,'version':version,'status':'passed','result':answer})
        except Exception as exc:results.append({'backend':name,'version':version,'status':'failed','error':type(exc).__name__+': '+str(exc)})
    for name in ['kqcircuits','sqcircuit','pyepr','palace','meep','qtcad']:
        results.append({'backend':name,'status':'unexecuted','scope':'Source-informed workflow only; no compiled/optional/licensed backend or physical device execution is claimed by this checker.'})
    return results

if __name__=='__main__':
    answer=run();print(json.dumps(answer,indent=2));raise SystemExit(1 if any(r['status']=='failed' for r in answer) else 0)
