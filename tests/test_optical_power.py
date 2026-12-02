"""Scientific bookkeeping cases for the declared steady-state passive regime."""
from pathlib import Path
import importlib.util,unittest,copy,math
P=Path(__file__).resolve().parents[1]/'178-poem-electromagnetic-devices/sa-poem-audit-optical-power-budgets/scripts/check_optical_power.py'
spec=importlib.util.spec_from_file_location('power_auditor',P);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class OpticalPowerTests(unittest.TestCase):
 def setUp(self):self.r=dict(regime='steady_state',passive=True,budget_complete=True,values_are_power=True,units='W',incident=1.0,outgoing={'reflected':0.22,'transmitted':0.73},absorbed=0.05,absolute_tolerance=1e-12,relative_tolerance=0.0)
 def test_known_passive_balance(self):self.assertTrue(module.audit(self.r)['passed'])
 def test_omitted_measured_channel_fails_balance(self):self.r['outgoing']['transmitted']=0.63;self.assertFalse(module.audit(self.r)['passed'])
 def test_active_gain_is_not_judged_passive_failure(self):self.r.update(passive=False,outgoing={'signal':2.0});self.assertIsNone(module.audit(self.r)['passed'])
 def test_transient_storage_needs_different_accounting(self):self.r['regime']='transient';self.assertFalse(module.audit(self.r)['assessed'])
 def test_incomplete_accounting_cannot_be_certified(self):self.r['budget_complete']=False;self.assertIsNone(module.audit(self.r)['passed'])
 def test_amplitudes_cannot_be_summed_as_power(self):self.r['values_are_power']=False;self.assertIsNone(module.audit(self.r)['passed'])
 def test_unknown_units_are_not_implicitly_converted(self):self.r['units']='mW';self.assertFalse(module.audit(self.r)['assessed'])
 def test_nonfinite_and_negative_terms_rejected(self):
  for v in [float('nan'),float('inf'),-0.01,True]:
   r=copy.deepcopy(self.r);r['outgoing']['reflected']=v
   with self.assertRaises(ValueError):module.audit(r)
 def test_scale_invariance_with_relative_tolerance(self):
  self.r.update(absolute_tolerance=0.0,relative_tolerance=1e-10)
  for factor in [1e-9,1e6]:
   r=copy.deepcopy(self.r);r['incident']*=factor;r['absorbed']*=factor;r['outgoing']={k:v*factor for k,v in r['outgoing'].items()};self.assertTrue(module.audit(r)['passed'])
if __name__=='__main__':unittest.main()
