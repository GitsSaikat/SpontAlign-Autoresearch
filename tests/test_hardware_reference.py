import importlib.util,math,sys,tempfile,unittest
from pathlib import Path
try:
    import numpy as np
except ImportError:
    np=None
SCRIPTS=Path(__file__).resolve().parents[1]/'045-qha-research-design/sa-qha-lead-discovery/scripts'
if np is not None:
    spec=importlib.util.spec_from_file_location('hardware_reference',SCRIPTS/'hardware_reference.py');ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref);sys.modules['hardware_reference']=ref
    spec=importlib.util.spec_from_file_location('hardware_pilot',SCRIPTS/'run_transmon_pilot.py');pilot=importlib.util.module_from_spec(spec);spec.loader.exec_module(pilot)

@unittest.skipIf(np is None,'optional NumPy unavailable')
class HardwareReferenceTests(unittest.TestCase):
    def test_lc_angular_and_cyclic_units(self):
        f=ref.lc_frequency_hz(10e-9,100e-15)
        self.assertAlmostEqual(f*2*math.pi,1/math.sqrt(10e-9*100e-15),places=4)
        with self.assertRaises(ValueError):ref.lc_frequency_hz(-1,1)
    def test_free_charge_limit_and_charge_conjugation(self):
        # At vanishing EJ, the charge-model energies approach sorted 4*EC*(n-ng)^2.
        e=ref.transmon_levels(1e-9,.3,.13,ncut=8)
        expected=sorted(4*.3*(n-.13)**2 for n in range(-8,9))[:4]
        self.assertTrue(np.allclose(e,expected,atol=1e-8))
        self.assertTrue(np.allclose(ref.transmon_levels(20,.3,.21),ref.transmon_levels(20,.3,-.21)))
    def test_transmon_refinement_and_anharmonicity(self):
        a=ref.transmon_levels(20,.3,ncut=10);b=ref.transmon_levels(20,.3,ncut=20)
        self.assertLess(max(abs((a-a[0])-(b-b[0]))),1e-6)
        self.assertLess(ref.transmon_observables(b)['anharmonicity_GHz'],0)
    def test_well_boundary_refinement_and_length_scaling(self):
        errors=[]
        for n in [32,64,128]:
            actual,exact=ref.infinite_well_fd(n);errors.append(max(abs(actual-exact)/exact))
        self.assertTrue(errors[2]<errors[1]<errors[0]);self.assertLess(errors[2],errors[0]/10)
        a,_=ref.infinite_well_fd(32,length_m=10e-9);b,_=ref.infinite_well_fd(32,length_m=20e-9)
        self.assertTrue(np.allclose(a,4*b))
    def test_coupler_energy_conservation_and_phase(self):
        for theta in [0,.3,math.pi/4,math.pi/2]:
            u=ref.passive_coupler(theta);self.assertTrue(np.allclose(u.conj().T@u,np.eye(2)))
        self.assertTrue(np.allclose(ref.passive_coupler(math.pi/2)@np.array([1,0]),[0,-1j]))
    def test_purcell_linewidth_convention_and_breakdown(self):
        t1=ref.purcell_t1_seconds(5e9,7e9,.1e9,1e6)
        self.assertAlmostEqual(t1,1/(2*math.pi*1e6*.05**2))
        with self.assertRaises(ValueError):ref.purcell_t1_seconds(6.9e9,7e9,.1e9,1e6)
    def test_invalid_reference_inputs(self):
        with self.assertRaises(ValueError):ref.transmon_levels(20,.3,ncut=1000)
        with self.assertRaises(ValueError):ref.transmon_levels(float('nan'),.3)
        with self.assertRaises(ValueError):ref.infinite_well_fd(2)
    def test_pilot_lock_budget_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'run';result=pilot.run(p,ejs=(20.,))
            self.assertEqual(result['matrix_evaluations'],3);self.assertTrue(result['results'][0]['convergence_passed'])
            with self.assertRaises(ValueError):pilot.run(p)
            bad=Path(folder)/'bad'
            with self.assertRaises(ValueError):pilot.run(bad,ejs=(10,20,30,40))
            self.assertFalse(bad.exists())

if __name__=='__main__':unittest.main()
