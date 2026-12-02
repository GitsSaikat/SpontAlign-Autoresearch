from pathlib import Path
import importlib.util,json,unittest
R=Path(__file__).resolve().parents[1];B=R/'097-dgv-feature-engineering/sa-dgv-fit-features-without-leakage'
s=importlib.util.spec_from_file_location('feature_audit',B/'scripts/check_feature_contract.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class FeatureContractTests(unittest.TestCase):
 def setUp(self):self.p=json.loads((B/'templates/feature-contract-example.json').read_text())
 def test_clean_plan(self):self.assertTrue(m.audit(self.p)['passed'])
 def test_protected_fit(self):
  self.p['features'][0]['fit_splits']=['train','test'];self.assertFalse(m.audit(self.p)['passed'])
 def test_late_source(self):
  self.p['sources'][1]['available_at']='2026-01-10T01:00:00Z';self.assertFalse(m.audit(self.p)['passed'])
 def test_transitive_availability(self):
  self.p['features'][0]['inputs']=['history_count'];self.p['sources'][1]['available_at']='2026-01-11T00:00:00Z';r=m.audit(self.p);self.assertFalse(r['passed']);self.assertIn('Feature unavailable at prediction time: scaled_age',r['errors'])
 def test_target(self):
  self.p['sources'][0]['role']='target';self.assertFalse(m.audit(self.p)['passed']);self.p['features'][0].update(target_encoded=True,out_of_fold=True);self.assertTrue(m.audit(self.p)['passed'])
 def test_target_encoding_without_oof(self):
  self.p['sources'][0]['role']='target';self.p['features'][0]['target_encoded']=True;self.assertFalse(m.audit(self.p)['passed'])
 def test_cycle(self):
  self.p['features'][0]['inputs']=['history_count'];self.p['features'][1]['inputs']=['scaled_age'];self.assertFalse(m.audit(self.p)['passed'])
 def test_unknown_input(self):
  self.p['features'][0]['inputs']=['other'];self.assertFalse(m.audit(self.p)['passed'])
 def test_naive_time(self):
  self.p['prediction_at']='2026-01-10';self.assertFalse(m.audit(self.p)['passed'])
 def test_duplicate(self):
  self.p['features'][0]['name']='age';self.assertFalse(m.audit(self.p)['passed'])
 def test_same_time_and_timezone(self):
  self.p['sources'][1]['available_at']='2026-01-10T06:00:00+06:00';self.assertTrue(m.audit(self.p)['passed'])
 def test_malformed_inputs(self):
  for p in [None,{},[],{'prediction_at':3}]:self.assertFalse(m.audit(p)['passed'])
 def test_bad_flag(self):
  self.p['features'][0]['out_of_fold']='yes';self.assertFalse(m.audit(self.p)['passed'])
if __name__=='__main__':unittest.main()
