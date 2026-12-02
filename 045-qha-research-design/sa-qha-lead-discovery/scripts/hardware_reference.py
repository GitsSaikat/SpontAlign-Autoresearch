#!/usr/bin/env python3
"""Small physical/numerical references, not fabricated-hardware validation."""
import math,json
import numpy as np
H=6.62607015e-34
HBAR=H/(2*math.pi)
ELECTRON_MASS=9.1093837139e-31
EV=1.602176634e-19

def positive(*values):
    if any(not math.isfinite(v) or v<=0 for v in values):raise ValueError('Use finite positive physical values')

def lc_frequency_hz(inductance_h,capacitance_f):
    positive(inductance_h,capacitance_f)
    return 1/(2*math.pi*math.sqrt(inductance_h*capacitance_f))

def transmon_levels(ej_ghz,ec_ghz,ng=0.,ncut=15,levels=4):
    """Charge basis -ncut..ncut, H/h in GHz, nearest-neighbor Josephson cosine."""
    positive(ej_ghz,ec_ghz)
    if not math.isfinite(ng) or abs(ng)>2 or type(ncut) is not int or not 3<=ncut<=80:raise ValueError('Invalid charge bias or reference cutoff')
    if type(levels) is not int or not 2<=levels<=2*ncut+1:raise ValueError('Invalid requested levels')
    charges=np.arange(-ncut,ncut+1,dtype=float)
    matrix=np.diag(4*ec_ghz*(charges-ng)**2)
    matrix+=np.diag(np.full(2*ncut,-ej_ghz/2),1)+np.diag(np.full(2*ncut,-ej_ghz/2),-1)
    assert np.allclose(matrix,matrix.T)
    return np.linalg.eigvalsh(matrix)[:levels]

def transmon_observables(levels):
    levels=np.asarray(levels,dtype=float)
    if len(levels)<3 or not np.all(np.isfinite(levels)) or not np.all(np.diff(levels)>0):raise ValueError('Need at least three increasing finite levels')
    return {'f01_GHz':float(levels[1]-levels[0]),'anharmonicity_GHz':float(levels[2]-2*levels[1]+levels[0])}

def purcell_t1_seconds(fq_hz,fr_hz,g_hz,linewidth_hz):
    """Single-mode dispersive estimate; linewidth is kappa/(2*pi), all inputs cyclic Hz."""
    positive(fq_hz,fr_hz,g_hz,linewidth_hz)
    delta=abs(fq_hz-fr_hz)
    if delta==0 or g_hz/delta>.1:raise ValueError('Dispersive estimate requires |g/Delta| <= 0.1 and nonzero detuning')
    gamma_per_second=2*math.pi*linewidth_hz*(g_hz/delta)**2
    return 1/gamma_per_second

def infinite_well_fd(interior_points=64,length_m=10e-9,mass_kg=.067*ELECTRON_MASS):
    """Dirichlet infinite well. Return low FD and analytic energies in eV."""
    positive(length_m,mass_kg)
    if type(interior_points) is not int or not 8<=interior_points<=256:raise ValueError('Use 8..256 interior points')
    dx=length_m/(interior_points+1);scale=HBAR**2/(2*mass_kg*dx**2)/EV
    matrix=np.diag(np.full(interior_points,2*scale))+np.diag(np.full(interior_points-1,-scale),1)+np.diag(np.full(interior_points-1,-scale),-1)
    numerical=np.linalg.eigvalsh(matrix)[:3]
    analytic=np.array([HBAR**2*math.pi**2*j*j/(2*mass_kg*length_m**2)/EV for j in [1,2,3]])
    return numerical,analytic

def passive_coupler(theta):
    if not math.isfinite(theta):raise ValueError('Finite coupling angle required')
    return np.array([[math.cos(theta),-1j*math.sin(theta)],[-1j*math.sin(theta),math.cos(theta)]])

def self_check():
    lc=lc_frequency_hz(10e-9,100e-15);assert 5e9<lc<5.1e9
    ladder=[]
    for n in [32,64,128]:
        actual,exact=infinite_well_fd(n);ladder.append(float(np.max(abs(actual-exact)/exact)))
    assert ladder[2]<ladder[1]<ladder[0]
    u=passive_coupler(math.pi/4);assert np.allclose(u.conj().T@u,np.eye(2))
    assert np.allclose(abs(u[:,0])**2,[.5,.5])
    a=transmon_levels(20,.3,ncut=15);b=transmon_levels(20,.3,ncut=20)
    assert np.max(abs((a-a[0])-(b-b[0])))<1e-9
    t1=purcell_t1_seconds(5e9,7e9,.1e9,1e6)
    return {'status':'passed','LC_frequency_Hz':lc,'transmon':transmon_observables(b),
            'well_relative_errors_32_64_128':ladder,'lossless_balanced_coupler_probabilities':[.5,.5],
            'dispersive_single_mode_Purcell_T1_seconds':t1,'scope':'Tiny analytic/numerical models only; no EM solve, foundry validation, calibrated yield or fabricated-device evidence.'}

if __name__=='__main__':print(json.dumps(self_check(),indent=2))
