#!/usr/bin/env python3
"""Validate QEC provenance-only references, workflow contracts, routing, and baseline preservation."""
from pathlib import Path
import json, re, sys
from revision_records import entry_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    module = json.loads((root / 'domains/quantum-error-correction/module.json').read_text(encoding='utf-8'))
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in catalog['skills'] if e.get('domain') == 'quantum-error-correction']
    check(len(module['categories']) == 7 and len(entries) == 34, 'Expected seven categories and 34 QEC skills')
    check([len(c['skills']) for c in module['categories']] == [5, 5, 5, 6, 4, 4, 5], 'Category distribution mismatch')
    names = {e['name'] for e in entries}
    check(names == {n for c in module['categories'] for n in c['skills']}, 'Module/catalog mismatch')
    check(module['entry_skill'] == 'sa-qec-lead-discovery', 'Missing discovery entry point')

    source_dir = root / 'sources/quantum-error-correction'
    check_no_third_party_mirrors(root, source_dir, check)
    sources = json.loads((source_dir / 'manifest.json').read_text(encoding='utf-8'))['sources']
    source_map = {s['file']: s for s in sources}
    check(set(source_map) == {'stim.txt', 'pymatching.txt', 'sinter.txt', 'ldpc.txt'}, 'QEC provenance manifest collections missing')
    sections = json.loads((source_dir / 'section-index.json').read_text(encoding='utf-8'))['sections']
    ids = {s['id']: s for s in sections}
    check(len(ids) == len(sections), 'Duplicate source section IDs')

    refs_checked = 0
    fields = ['competing_explanations', 'discriminating_predictions', 'symplectic_convention', 'logical_observables', 'fault_model', 'decoder_information', 'comparators', 'independent_unit', 'sampling_scheme', 'rate_unit', 'stopping_rules', 'budget', 'invariant_checks', 'raw_counts', 'discards', 'evidence']
    contract = (root / 'docs/QEC_SCIENTIFIC_CONTRACT.md').read_bytes()
    for e in entries:
        folder = root / e['path']
        text = (folder / 'SKILL.md').read_text(encoding='utf-8')
        check('qec-scientific-contract.md' in text, 'Missing scientific contract: ' + e['name'])
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete scientific workflow: ' + e['name'])
        snippets = json.loads((folder / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(bool(snippets) and e['source_ids'] == [s['id'] for s in snippets], 'Source routing mismatch: ' + e['name'])
        for s in snippets:
            check(s['id'] in ids, 'Unindexed source: ' + s['id'])
            check(s['source_sha256'] == source_map[s['file']]['sha256'], 'Source fingerprint mismatch')
            a = s['excerpt_start_line']
            b = s['excerpt_end_line']
            check(s['start_line'] <= a <= b <= s['end_line'], 'Invalid excerpt bounds')
            check_provenance_snippet(s, check, s['id'])
            refs_checked += 1
        template = json.loads((folder / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(template['skill'] == e['name'] and template['claim_status'] == 'unassessed', 'Invalid study template')
        for f in fields:
            check(f in template, 'Missing scientific field: ' + f)
        check((folder / 'references/qec-scientific-contract.md').read_bytes() == contract, 'Divergent scientific contract')

    baseline = json.loads((root / 'domains/quantum-error-correction/baseline-skill-hashes.json').read_text(encoding='utf-8'))
    check(len(baseline) == 179, 'Baseline preservation coverage mismatch')
    all_entries = {e['name']: e for e in catalog['skills']}
    for name, digest in baseline.items():
        check(entry_matches(root, all_entries, name, digest), 'Unauthorized previous skill change: ' + name)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(n in route for n in names), 'Central router missing QEC skills')
    return {
        'passed': not errors,
        'qec_skills': len(entries),
        'qec_categories': 7,
        'historical_skill_revisions_verified': len(baseline),
        'source_collections': len(sources),
        'source_sections': len(sections),
        'provenance_refs_checked': refs_checked,
        'errors': errors,
        'scope': 'Structural and provenance-only public-distribution checks; scientific execution is separately recorded.',
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['passed'] else 1)
