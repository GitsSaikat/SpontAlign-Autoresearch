import importlib.util,unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'078-de-orchestration-recovery/sa-de-make-tasks-replay-safe/scripts/transactional_replay_reference.py'
spec=importlib.util.spec_from_file_location('replay_reference',P);ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
class ReplayReferenceTests(unittest.TestCase):
    def setUp(self):self.c=ref.connect();self.events=[dict(seq=1,entity='a',revision=1,payload='old'),dict(seq=2,entity='a',revision=2,payload='new')]
    def tearDown(self):self.c.close()
    def test_atomic_rollback_before_checkpoint(self):
        with self.assertRaises(RuntimeError):ref.apply_batch(self.c,self.events,'after_write')
        self.assertEqual(ref.state(self.c),dict(checkpoint=0,rows=[],ledger_rows=0))
    def test_ack_loss_replay_has_one_logical_effect(self):
        with self.assertRaises(RuntimeError):ref.apply_batch(self.c,self.events,'after_commit')
        before=ref.state(self.c);ref.apply_batch(self.c,self.events);self.assertEqual(ref.state(self.c),before)
    def test_stale_revision_does_not_overwrite(self):
        ref.apply_batch(self.c,self.events);ref.apply_batch(self.c,[dict(seq=3,entity='a',revision=1,payload='old')]);self.assertEqual(ref.state(self.c)['rows'],[('a',2,'new')]);self.assertEqual(ref.state(self.c)['checkpoint'],3)
    def test_gap_refuses_progress(self):
        with self.assertRaises(ValueError):ref.apply_batch(self.c,[self.events[1]])
        self.assertEqual(ref.state(self.c)['checkpoint'],0)
    def test_conflicting_replay_rolls_back(self):
        ref.apply_batch(self.c,self.events);before=ref.state(self.c)
        with self.assertRaises(ValueError):ref.apply_batch(self.c,[dict(seq=2,entity='a',revision=2,payload='different')])
        self.assertEqual(ref.state(self.c),before)
    def test_conflicting_revision_rolls_back_batch(self):
        ref.apply_batch(self.c,self.events);before=ref.state(self.c)
        with self.assertRaises(ValueError):ref.apply_batch(self.c,[dict(seq=3,entity='b',revision=1,payload='x'),dict(seq=4,entity='a',revision=1,payload='wrong')])
        self.assertEqual(ref.state(self.c),before)
    def test_empty_batch_and_order(self):
        ref.apply_batch(self.c,[]);self.assertEqual(ref.state(self.c)['checkpoint'],0)
        with self.assertRaises(ValueError):ref.apply_batch(self.c,list(reversed(self.events)))
        self.assertEqual(ref.state(self.c)['checkpoint'],0)
    def test_invalid_identity_is_rejected(self):
        for change in [dict(seq=True),dict(revision=0),dict(entity=''),dict(payload=None)]:
            with self.subTest(change=change),self.assertRaises(ValueError):ref.apply_batch(self.c,[dict(self.events[0],**change)])
if __name__=='__main__':unittest.main()
