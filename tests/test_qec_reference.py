"""Independent tiny-code and statistical/lifecycle regressions; NumPy required."""
from pathlib import Path
import importlib.util,sys,tempfile,unittest
try:
 import numpy as np
except ImportError:
 np=None
root=Path(__file__).resolve().parents[1];scripts=root/'030-qec-research-design/sa-qec-lead-discovery/scripts'
if np is not None:
 sys.path.insert(0,str(scripts))
 import qec_reference as reference
 from run_memory_pilot import interval,run

@unittest.skipIf(np is None,'optional NumPy unavailable')
class QecReferenceTests(unittest.TestCase):
 def test_gf2_rank_differs_from_real_rank(self):
  h=np.array([[1,1,0],[1,0,1],[0,1,1]],dtype=np.uint8)
  self.assertEqual(np.linalg.matrix_rank(h),3);self.assertEqual(reference.gf2_rank(h),2)
 def test_exact_steane_distance_and_single_errors(self):
  r=reference.self_check();self.assertEqual(r['code_audit']['exact_pauli_distance'],3)
  self.assertEqual(r['code_audit']['single_pauli_logical_failures'],0)
 def test_syndrome_zero_is_not_success(self):
  s,l=reference.steane();self.assertFalse(np.any(reference.symplectic(l[:1],s)))
  group={v.tobytes() for v in reference.stabilizer_space(s)}
  self.assertNotIn(l[0].tobytes(),group);self.assertIn(s[0].tobytes(),group)
 def test_bit_flip_noise_uses_z_checks(self):
  self.assertAlmostEqual(reference.exact_x_only_failure(.5),.5)
  self.assertEqual(reference.exact_x_only_failure(0),0)
  self.assertLess(reference.exact_x_only_failure(.01),reference.exact_x_only_failure(.05))
 def test_zero_failure_bound_and_count_validation(self):
  self.assertAlmostEqual(reference.zero_failure_upper(1000),1-.05**.001)
  self.assertGreater(interval(0,1000)['exact_95pct_one_sided_upper'],0)
  with self.assertRaises(ValueError):interval(11,10)
  with self.assertRaises(ValueError):reference.zero_failure_upper(0)
 def test_anticommuting_generators_rejected(self):
  with self.assertRaises(ValueError):reference.exhaustive_audit([[1,0],[0,1]],[[1,0]])
 def test_invalid_budget_does_not_create_output(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'invalid'
   with self.assertRaises(ValueError):run(p,shots=2001)
   self.assertFalse(p.exists())
 @unittest.skipUnless(importlib.util.find_spec('stim') and importlib.util.find_spec('pymatching'),'optional Stim/PyMatching unavailable')
 def test_noiseless_memory_lifecycle_and_no_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'run';r=run(p,shots=16,p=0.,distances=(3,))
   self.assertEqual(r['tasks'][0]['matching_failures'],0)
   self.assertGreater(r['tasks'][0]['matching_rate']['exact_95pct_one_sided_upper'],0)
   original=(p/'report.json').read_bytes()
   with self.assertRaises(ValueError):run(p,shots=16,p=0.,distances=(3,))
   self.assertEqual(original,(p/'report.json').read_bytes())

if __name__=='__main__':unittest.main()
