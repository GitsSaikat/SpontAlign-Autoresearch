import copy,importlib.util,json,unittest
from pathlib import Path
BUNDLE=Path(__file__).resolve().parents[1]/'161-chem-thermodynamics/sa-chem-audit-thermodynamic-consistency'
spec=importlib.util.spec_from_file_location('chemical_cycle',BUNDLE/'scripts/check_thermodynamic_cycle.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class ThermodynamicCycleChecks(unittest.TestCase):
    def setUp(self):self.example=json.loads((BUNDLE/'templates/thermodynamic-cycle.json').read_text())
    def test_mixed_compatible_energy_units_close(self):
        result=module.audit(self.example);self.assertTrue(result['closure_within_tolerance']);self.assertAlmostEqual(result['closure_residual_kJ_per_mol'],0,places=12)
    def test_nonclosing_cycle_retains_discrepancy(self):
        self.example['edges'][2]['value']=12
        result=module.audit(self.example);self.assertFalse(result['closure_within_tolerance']);self.assertAlmostEqual(result['closure_residual_kJ_per_mol'],1.08)
    def test_incompatible_standard_states_and_energy_kinds_fail(self):
        for field,value in [('conditions',dict(self.example['conditions'],standard_state='1 bar')),('energy_kind','electronic_energy')]:
            data=copy.deepcopy(self.example);data['edges'][0][field]=value
            with self.subTest(field=field):
                with self.assertRaises(ValueError):module.audit(data)
    def test_open_or_undefined_state_cycles_fail(self):
        for target in ['B','unknown']:
            data=copy.deepcopy(self.example);data['edges'][-1]['to']=target
            with self.subTest(target=target):
                with self.assertRaises(ValueError):module.audit(data)
    def test_nonfinite_values_invalid_temperature_and_unknown_units_fail(self):
        for key,value in [('value',float('nan')),('unit','hartree')]:
            data=copy.deepcopy(self.example);data['edges'][0][key]=value
            with self.subTest(key=key):
                with self.assertRaises(ValueError):module.audit(data)
        self.example['conditions']['temperature_K']=0
        with self.assertRaises(ValueError):module.audit(self.example)
