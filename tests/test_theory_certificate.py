import importlib.util,unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'071-mlt-computer-assisted-analysis/sa-mlt-reconstruct-optimization-certificates/scripts/check_psd_certificate.py'
spec=importlib.util.spec_from_file_location('psd_certificate',P);ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
class TheoryCertificateTests(unittest.TestCase):
    def case(self,**changes):
        d=dict(matrix=[[2,1],[1,2]],factor_rows=[[1,1],[1,0],[0,1]],weights=[1,1,1]);d.update(changes);return ref.check_certificate(d)
    def test_exact_sufficient_certificate(self):self.assertTrue(self.case()['certificate_valid'])
    def test_singular_and_zero_matrices(self):
        self.assertTrue(self.case(matrix=[[1,1],[1,1]],factor_rows=[[1,1]],weights=[1])['certificate_valid'])
        self.assertTrue(self.case(matrix=[[0,0],[0,0]],factor_rows=[],weights=[])['certificate_valid'])
    def test_rational_arithmetic(self):self.assertTrue(self.case(matrix=[['1/3','1/6'],['1/6','1/12']],factor_rows=[[1,'1/2']],weights=['1/3'])['certificate_valid'])
    def test_reconstruction_failure_is_not_non_psd(self):
        r=self.case(weights=[1,1,2]);self.assertFalse(r['certificate_valid']);self.assertIn('PSD status unresolved',r['conclusion'])
    def test_indefinite_matrix_cannot_use_wrong_factor(self):self.assertFalse(self.case(matrix=[[1,2],[2,1]])['certificate_valid'])
    def test_rejects_negative_weights(self):
        with self.assertRaises(ValueError):self.case(weights=[1,-1,1])
    def test_rejects_floating_and_boolean_coefficients(self):
        for value in [1.0,True]:
            with self.subTest(value=value),self.assertRaises(ValueError):self.case(weights=[1,value,1])
    def test_rejects_invalid_shape_or_symmetry(self):
        for changes in [dict(matrix=[[1,2],[0,1]]),dict(factor_rows=[[1]]),dict(weights=[1]),dict(matrix=[])]:
            with self.subTest(changes=changes),self.assertRaises(ValueError):self.case(**changes)
if __name__=='__main__':unittest.main()
