import hashlib, importlib.util, json, shutil, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
spec = importlib.util.spec_from_file_location('apply_link_updates', ROOT / 'scripts/apply_link_updates.py')
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)

OLD = 'https://docs.example.org/en/latest/examples/Old_Tutorial.ipynb'
NEW = 'https://docs.example.org/en/stable/examples/new-tutorial.html'


def entry(**overrides):
    base = dict(original_url=OLD, current_url=NEW, status='moved', method='same-host',
                evidence='Same project host; title matches recorded label', checked_at='2026-12-02',
                skill='sa-demo-skill', source_id='demo:1')
    base.update(overrides)
    return base


def dump(path, data, ascii_only=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=ascii_only) + '\n').encode('utf-8'))


class LinkUpdateTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root)
        dump(self.root / 'catalog.json', {'skills': [{'name': 'sa-demo-skill', 'path': '001-demo/sa-demo-skill'}]})
        refs = self.root / '001-demo/sa-demo-skill/references'
        self.excerpts = refs / 'source-excerpts.json'
        self.attribution = refs / 'source-attribution.json'
        self.use = refs / 'source-use.json'
        dump(self.excerpts, {'distribution_mode': 'provenance_reference_only', 'excerpts': [
            {'id': 'demo:1', 'url': OLD, 'start_line': 3, 'end_line': 9, 'source_sha256': 'a' * 64, 'content_status': 'external_reference_only'},
            {'id': 'demo:2', 'url': 'https://docs.example.org/other', 'content_status': 'external_reference_only'}]})
        dump(self.attribution, {'sources': [{'id': 'demo:1', 'url': OLD, 'title': 'Résumé tutorial'}]}, ascii_only=False)
        dump(self.use, {'skill': 'sa-demo-skill', 'sources': [
            {'source_id': 'demo:1', 'role': 'definition'},
            {'role': 'context', 'resource': 'source-attribution.json', 'sha256': hashlib.sha256(self.attribution.read_bytes()).hexdigest()}]})
        (self.root / '001-demo/sa-demo-skill/references/notes.md').write_text(f'See [tutorial]({OLD}).\n', encoding='utf-8')

    def test_moved_link_is_annotated_without_changing_provenance(self):
        report = module.apply_updates(self.root, [entry()], today='2026-12-03')
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['records_updated'], 2)
        record = json.loads(self.excerpts.read_text())['excerpts'][0]
        self.assertEqual(record['url'], OLD)
        self.assertEqual((record['start_line'], record['end_line'], record['source_sha256']), (3, 9, 'a' * 64))
        self.assertEqual(record['current_url'], NEW)
        self.assertEqual((record['url_status'], record['url_checked_at'], record['url_update_method']), ('moved', '2026-12-02', 'same-host'))
        self.assertNotIn('current_url', json.loads(self.excerpts.read_text())['excerpts'][1])
        self.assertEqual(module.record_annotation_errors(record), [])
        registry = json.loads((self.root / module.REGISTRY).read_text())
        self.assertEqual(registry['updates'][0]['original_url'], OLD)
        self.assertEqual(registry['updates'][0]['records_updated'], 2)
        self.assertEqual(registry['updates'][0]['applied_at'], '2026-12-03')
        self.assertIn('001-demo/sa-demo-skill/references/notes.md', registry['updates'][0]['markdown_mentions'])

    def test_formatting_and_context_resource_hash_are_preserved(self):
        module.apply_updates(self.root, [entry()])
        raw = self.attribution.read_text(encoding='utf-8')
        self.assertIn('Résumé', raw)
        self.assertEqual(raw, json.dumps(json.loads(raw), indent=2, ensure_ascii=False) + '\n')
        resource = json.loads(self.use.read_text())['sources'][1]
        self.assertEqual(resource['sha256'], hashlib.sha256(self.attribution.read_bytes()).hexdigest())

    def test_dry_run_writes_nothing(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        report = module.apply_updates(self.root, [entry()], dry_run=True)
        self.assertEqual(report['errors'], [])
        self.assertEqual(len(report['files_changed']), 3)
        self.assertEqual({p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}, before)

    def test_invalid_or_unmatched_entries_abort_all_writes(self):
        before = self.excerpts.read_bytes()
        cases = [entry(status='renamed'), entry(current_url=None), entry(status='unavailable'),
                 entry(current_url=OLD), entry(checked_at='02/12/2026'), entry(evidence=' '),
                 entry(method='guess'), entry(original_url='https://unknown.example.org/page')]
        for case in cases:
            with self.subTest(case=case):
                report = module.apply_updates(self.root, [entry(original_url='https://docs.example.org/other', current_url=NEW), case])
                self.assertTrue(report['errors'])
                self.assertEqual(self.excerpts.read_bytes(), before)
                self.assertFalse((self.root / module.REGISTRY).exists())

    def test_unavailable_replaces_stale_replacement_and_older_entries_lose(self):
        module.apply_updates(self.root, [entry()])
        module.apply_updates(self.root, [entry(current_url=None, status='unavailable', checked_at='2026-12-05', method='archive')])
        record = json.loads(self.excerpts.read_text())['excerpts'][0]
        self.assertNotIn('current_url', record)
        self.assertEqual(record['url_status'], 'unavailable')
        self.assertEqual(module.record_annotation_errors(record), [])
        module.apply_updates(self.root, [entry(checked_at='2026-12-01')])
        record = json.loads(self.excerpts.read_text())['excerpts'][0]
        self.assertEqual((record['url_status'], record['url_checked_at']), ('unavailable', '2026-12-05'))

    def test_newest_duplicate_wins_and_check_rejects_unreachable_links(self):
        merged = module.merge_entries([entry(current_url=NEW + '?v=2', checked_at='2026-12-04'), entry()])
        self.assertEqual(merged[OLD]['current_url'], NEW + '?v=2')
        report = module.apply_updates(self.root, [entry()], check=True, checker=lambda url: (False, 'GET 404'))
        self.assertIn('unreachable', report['errors'][0])
        report = module.apply_updates(self.root, [entry()], check=True, checker=lambda url: (True, 'GET 200'))
        self.assertEqual(report['errors'], [])

    def test_markdown_only_links_are_registered_but_records_untouched(self):
        md_only = 'https://docs.example.org/only-in-notes'
        (self.root / '001-demo/sa-demo-skill/references/notes.md').write_text(f'See {md_only}\n', encoding='utf-8')
        before = self.excerpts.read_bytes()
        report = module.apply_updates(self.root, [entry(original_url=md_only)])
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['markdown_only'][0]['original_url'], md_only)
        self.assertEqual(self.excerpts.read_bytes(), before)

    def test_annotation_validator_flags_inconsistent_records(self):
        self.assertTrue(module.record_annotation_errors({'url': OLD, 'current_url': NEW}))
        self.assertTrue(module.record_annotation_errors({'url': OLD, 'url_status': 'unavailable', 'current_url': NEW, 'url_checked_at': '2026-12-02'}))
        self.assertTrue(module.record_annotation_errors({'current_url': NEW, 'url_status': 'moved', 'url_checked_at': '2026-12-02'}))
        self.assertEqual(module.record_annotation_errors({'url': OLD}), [])

    def test_repository_contract_and_bundles_carry_the_protocol(self):
        contract = (ROOT / 'docs/RESEARCH_CONTRACT.md').read_text(encoding='utf-8')
        self.assertIn('## Source links', contract)
        self.assertIn(module.LOCAL_FILE, contract)
        for status in module.STATUSES | module.METHODS:
            self.assertIn(f'`{status}`', contract)
        catalog = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
        for skill in catalog['skills']:
            self.assertEqual((ROOT / skill['path'] / 'references/research-contract.md').read_text(encoding='utf-8'), contract, skill['name'])


if __name__ == '__main__':
    unittest.main()
