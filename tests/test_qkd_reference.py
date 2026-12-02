import importlib.util,itertools,math,sys,tempfile,unittest
from fractions import Fraction
from pathlib import Path
SCRIPTS=Path(__file__).resolve().parents[1]/'037-qkd-research-design/sa-qkd-lead-discovery/scripts'
spec=importlib.util.spec_from_file_location('qkd_reference',SCRIPTS/'qkd_reference.py');ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref);sys.modules['qkd_reference']=ref
spec=importlib.util.spec_from_file_location('qkd_pilot',SCRIPTS/'run_bb84_pilot.py');pilot=importlib.util.module_from_spec(spec);spec.loader.exec_module(pilot)

class QkdReferenceTests(unittest.TestCase):
    def test_known_quantum_disturbance_and_hash_family(self):
        self.assertEqual(ref.exact_intercept_resend_qber(),Fraction(1,4));self.assertEqual(ref.self_check()['collisions_each'],8)
    def test_entropy_limits_and_invalid_probabilities(self):
        self.assertEqual([ref.binary_entropy(x) for x in [0,.5,1]],[0,1,0])
        for x in [-.1,1.1,float('nan')]:
            with self.assertRaises(ValueError):ref.binary_entropy(x)
    def test_hypergeom_tail_matches_independent_subset_enumeration(self):
        population=8;sample=3
        for errors in range(population+1):
            outcomes=[sum(i<errors for i in subset) for subset in itertools.combinations(range(population),sample)]
            for k in range(sample+1):self.assertEqual(ref.hypergeom_cdf(population,errors,sample,k),Fraction(sum(x<=k for x in outcomes),len(outcomes)))
    def test_finite_population_bound_has_exact_small_case_coverage(self):
        n=8;m=3;alpha=.2
        for errors in range(n+1):
            misses=0
            for subset in itertools.combinations(range(n),m):
                k=sum(i<errors for i in subset);u=ref.remaining_error_upper(n,m,k,alpha)['remaining_error_count_upper']
                misses+=errors-k>u
            self.assertLessEqual(Fraction(misses,math.comb(n,m)),Fraction(1,5))
    def test_zero_observations_do_not_mean_zero_remaining_error(self):
        self.assertGreater(ref.remaining_error_upper(100,20,0)['remaining_error_count_upper'],0)
        for args in [(100,0,0),(100,100,0),(100,20,21),(100,20,-1)]:
            with self.assertRaises(ValueError):ref.remaining_error_upper(*args)
    def test_toeplitz_known_vector_and_dimensions(self):
        self.assertEqual(ref.toeplitz_hash([1,0,1],[1,0,1,1],2),[0,1])
        for seed in [[0,1],[0,1,2,0]]:
            with self.assertRaises(ValueError):ref.toeplitz_hash([1,0,1],seed,2)
    def test_entropy_arithmetic_aborts_and_never_certifies_security(self):
        result=ref.assumed_entropy_length(1000,800,100,2**-20)
        self.assertEqual(result['output_bits'],660);self.assertIn('unassessed',result['security_status'])
        self.assertTrue(ref.assumed_entropy_length(100,20,30,.01)['abort'])
        with self.assertRaises(ValueError):ref.assumed_entropy_length(100,101,0,.01)
    def test_pilot_conservation_public_sample_and_evidence_preservation(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'run';report=pilot.run(path,pulses=100)
            for result in report['results']:
                self.assertEqual(result['sifted']+result['basis_discarded'],100)
                self.assertEqual(result['public_estimation_bits']+result['remaining_candidate_bits'],result['sifted'])
                self.assertIsNone(result['secret_bits_certified'])
            with self.assertRaises(ValueError):pilot.run(path,pulses=100)
            bad=Path(folder)/'invalid'
            with self.assertRaises(ValueError):pilot.run(bad,pulses=2001)
            self.assertFalse(bad.exists())

if __name__=='__main__':unittest.main()
