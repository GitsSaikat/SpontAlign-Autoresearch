"""Numerical and lifecycle regression checks; requires NumPy, no quantum frameworks."""
from pathlib import Path
import hashlib,importlib.util,json,tempfile,unittest
try:
 import numpy as np
except ImportError:
 np=None

ROOT=Path(__file__).resolve().parents[1]
script=ROOT/'023-qml-research-design/sa-qml-lead-discovery/scripts/run_reference_pilot.py'
if np is not None:
 spec=importlib.util.spec_from_file_location('qml_reference',script)
 pilot=importlib.util.module_from_spec(spec);spec.loader.exec_module(pilot)

@unittest.skipIf(np is None,'optional NumPy unavailable')
class ReferenceChecks(unittest.TestCase):
 def test_state_and_gradient_equivalence(self):
  result=pilot.self_check();self.assertLess(result['loss_gradient_max_error'],1e-7)
 def test_nontrivial_loss_chain_rule(self):
  x=np.array([.1,.7,1.2]);y=np.array([-.2,.3,.6]);p=np.array([.4,1.3,-.1]);eps=1e-6
  _,g=pilot.loss_grad(x,y,p)
  finite=(np.mean((pilot.predict(x,p+np.array([eps,0,0]))-y)**2)-np.mean((pilot.predict(x,p-np.array([eps,0,0]))-y)**2))/(2*eps)
  self.assertAlmostEqual(g[0],finite,places=6)
 def test_protocol_precedes_results_and_no_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'study';r=pilot.run(out,[7],2,128)
   lock=json.loads((out/'protocol-lock.json').read_text())
   self.assertEqual(lock['sha256'],hashlib.sha256((out/'protocol.json').read_bytes()).hexdigest())
   arrays=np.load(out/'data-seed-7.npz')
   parts=[set(arrays[k].tolist()) for k in ['train','development','test']]
   self.assertEqual(len(set.union(*parts)),64)
   self.assertFalse(parts[0]&parts[1] or parts[0]&parts[2] or parts[1]&parts[2])
   self.assertLess(r['runs'][0]['parity_max_error'],1e-12)
   before=(out/'report.json').read_bytes()
   with self.assertRaises(ValueError):pilot.run(out,[7],2,128)
   self.assertEqual(before,(out/'report.json').read_bytes())
 def test_invalid_budget_has_no_output(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'invalid'
   with self.assertRaises(ValueError):pilot.run(out,[1],31,128)
   self.assertFalse(out.exists())

if __name__=='__main__':unittest.main()
