import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'062-cc-validation-discovery/sa-cc-search-counterexample-families/scripts/check_cost_records.py'
spec=importlib.util.spec_from_file_location('cost_records',P);ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
class CostRecordTests(unittest.TestCase):
    def run_case(self,**changes):
        d=dict(constant='1',offset='0',exponent=2,threshold=1,records=[dict(input_size=2,cost=4),dict(input_size=3,cost=10)]);d.update(changes);return ref.check_records(d)
    def test_explicit_finite_violation_is_not_big_o_refutation(self):
        r=self.run_case();self.assertEqual([x['input_size'] for x in r['violations']],[3]);self.assertEqual(r['asymptotic_status'],'not-established')
    def test_exact_rational_boundary(self):
        r=self.run_case(constant='1/3',exponent=1,records=[dict(input_size=3,cost=1),dict(input_size=4,cost=2)])
        self.assertEqual([x['input_size'] for x in r['violations']],[4])
    def test_below_threshold_does_not_validate_claim(self):
        r=self.run_case(threshold=100);self.assertEqual(r['checked'],0);self.assertEqual(r['ignored_below_threshold'],2);self.assertEqual(r['asymptotic_status'],'not-established')
    def test_large_integer_precision(self):
        n=2**100;r=self.run_case(exponent=1,records=[dict(input_size=n,cost=n+1)]);self.assertEqual(len(r['violations']),1)
    def test_rejects_invalid_cost_domain(self):
        for v in [-1,1.5,True,'3']:
            with self.subTest(v=v),self.assertRaises(ValueError):self.run_case(records=[dict(input_size=1,cost=v)])
    def test_rejects_invalid_bound_domain(self):
        for d in [dict(exponent=-1),dict(constant=-1),dict(constant=True),dict(constant=1.1),dict(threshold=True),dict(records=[])]:
            with self.subTest(d=d),self.assertRaises(ValueError):self.run_case(**d)
if __name__=='__main__':unittest.main()
