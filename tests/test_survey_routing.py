import copy,importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BUNDLE=ROOT/'084-ss-questionnaire-design/sa-ss-validate-questionnaire-routing'
spec=importlib.util.spec_from_file_location('routing',BUNDLE/'scripts/check_routing.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class RoutingTests(unittest.TestCase):
 def setUp(self):self.doc=json.loads((BUNDLE/'templates/routing-example.json').read_text())
 def test_valid_branching(self):self.assertTrue(module.validate(self.doc)['passed'])
 def test_unknown_target(self):
  self.doc['items'][0]['routes']['yes']='missing';self.assertFalse(module.validate(self.doc)['passed'])
 def test_duplicate_items(self):
  self.doc['items'].append(copy.deepcopy(self.doc['items'][0]));self.assertFalse(module.validate(self.doc)['passed'])
 def test_unreachable(self):
  self.doc['items'][0]['routes']['yes']=None;self.assertFalse(module.validate(self.doc)['passed'])
 def test_cycle(self):
  self.doc['items'][1]['routes']['yes']='eligibility';self.assertFalse(module.validate(self.doc)['passed'])
 def test_route_coverage(self):
  del self.doc['items'][1]['routes']['unknown'];self.assertFalse(module.validate(self.doc)['passed'])
 def test_invalid_start(self):
  self.doc['start']='missing';self.assertFalse(module.validate(self.doc)['passed'])
 def test_malformed_items(self):self.assertFalse(module.validate({'items':[1],'start':'x'})['passed'])
 def test_invalid_target_type(self):
  self.doc['items'][0]['routes']['yes']=[];self.assertFalse(module.validate(self.doc)['passed'])
 def test_no_terminal(self):
  d={'start':'x','items':[{'id':'x','responses':['a'],'routes':{'a':'x'}}]};r=module.validate(d);self.assertFalse(r['passed']);self.assertEqual(r['terminal_edges'],0)
 def test_terminal_start(self):
  d={'start':'x','items':[{'id':'x','responses':['stop'],'routes':{'stop':None}}]};self.assertTrue(module.validate(d)['passed'])
 def test_empty_and_nonobjects(self):
  for v in [None,[],{}, {'items':[]}]:self.assertFalse(module.validate(v)['passed'])
if __name__=='__main__':unittest.main()
