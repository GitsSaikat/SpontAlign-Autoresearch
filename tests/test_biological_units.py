import importlib.util,unittest
from pathlib import Path
PATH=Path(__file__).resolve().parents[1]/'144-bio-experimental-design/sa-bio-resolve-biological-replication/scripts/check_biological_units.py'
spec=importlib.util.spec_from_file_location('bio_units',PATH);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
def row(obs,unit,condition,batch):return dict(observation_id=obs,biological_unit=unit,condition=condition,batch=batch)
class BiologicalUnitChecks(unittest.TestCase):
    def test_technical_repeats_do_not_inflate_biological_units(self):
        rows=[row(str(i),'one_donor','control','A') for i in range(100)]
        result=module.audit(rows);self.assertEqual(result['observations'],100);self.assertEqual(result['labeled_biological_units'],1)
    def test_perfect_batch_condition_separation_is_reported(self):
        result=module.audit([row('1','d1','control','A'),row('2','d2','control','A'),row('3','d3','treated','B'),row('4','d4','treated','B')])
        self.assertTrue(any('inseparable' in warning for warning in result['warnings']))
    def test_paired_biological_units_can_appear_in_both_conditions(self):
        result=module.audit([row('1','d1','control','A'),row('2','d1','treated','A'),row('3','d2','control','B'),row('4','d2','treated','B')])
        self.assertEqual(result['labeled_biological_units'],2);self.assertEqual(result['units_per_condition'],{'control':2,'treated':2});self.assertEqual(result['warnings'],[])
    def test_duplicate_observation_ids_fail(self):
        with self.assertRaises(ValueError):module.audit([row('x','d1','control','A'),row('x','d2','treated','A')])
    def test_missing_and_empty_tables_fail(self):
        for rows in [[],[row('x','','control','A')],[{'observation_id':'x'}]]:
            with self.subTest(rows=rows):
                with self.assertRaises(ValueError):module.audit(rows)
