#!/usr/bin/env python3
"""Verify optical provenance-only routes, isolated bundles, and selector compatibility."""
from pathlib import Path
import json, sys
from revision_records import document_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_definition, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    errors = []

    def check(ok, msg):
        if not ok:
            errors.append(msg)

    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = {e['name']: e for e in cat['skills']}
    module = json.loads((root / 'domains/photonics/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/photonics'
    check_no_third_party_mirrors(root, src, check)
    m = json.loads((src / 'module-manifest.json').read_text(encoding='utf-8'))
    check(module['version'] == '1.0.0' and tuple(map(int, cat['version'].split('.'))) >= tuple(map(int, module['version'].split('.'))), 'Release version mismatch')

    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    index = {q['id']: q for q in sections}
    check(len(index) == 327, 'Source unit count mismatch')
    provenance = json.loads((src / 'coverage_and_provenance.json').read_text(encoding='utf-8'))
    for lib, value in provenance.items():
        for q in value.get('sources', []):
            item = index[q['id']]
            check(item['url'] == q['url'] and item['original_sha256'] == q['sha256'], 'Native provenance identity mismatch: ' + q['id'])

    new = [e for e in cat['skills'] if e['origin'] == 'poem-new']
    names = [n for c in module['categories'] for n in c['skills']]
    check(len(new) == 64 and len(module['categories']) == 10 and set(names) == {e['name'] for e in new}, 'Module inventory mismatch')

    contract = (root / 'docs/PHOTONICS_SCIENTIFIC_CONTRACT.md').read_text(encoding='utf-8')
    checked = 0
    libs = set()
    for n in names + module['updated_skills']:
        e = entries[n]
        d = root / e['path']
        check((d / 'SKILL.md').is_file(), 'Missing SKILL.md: ' + n)
        prefix = '' if n in names else 'photonics-'
        if n in names:
            check((d / 'references/photonics-scientific-contract.md').read_text(encoding='utf-8') == contract, 'Scientific contract diverged: ' + n)
            record = json.loads((d / 'templates/study-record.json').read_text(encoding='utf-8'))
            check(record['execution_status'] == 'not_executed' and record['independent_confirmation'] == 'not_assessed', 'Template asserts unperformed science')
        snippets = json.loads((d / f'references/{prefix}source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        use = json.loads((d / f'references/{prefix}source-use.json').read_text(encoding='utf-8'))['sources']
        defs = json.loads((d / f'references/{prefix}documented-definitions.json').read_text(encoding='utf-8'))['definitions']
        defined = {v['source_id']: v for v in defs}
        check([q['id'] for q in snippets] == e.get('photonics_source_ids', e.get('source_ids')) == [q['source_id'] for q in use], 'Source route mismatch: ' + n)
        check(set(defined) == {q['id'] for q in snippets if q['role'] == 'definition'}, 'Active definition mismatch: ' + n)
        for q in snippets:
            base = index[q['id']]
            check(all(q[k] == v for k, v in base.items()), 'Changed unit identity: ' + q['id'])
            check_provenance_snippet(q, check, q['id'])
            check(q['role'] in ['definition', 'context'], 'Provenance selected as method: ' + q['id'])
            if q['role'] == 'definition':
                check_provenance_definition(defined[q['id']], check, q['id'])
            libs.add(q['file'][:-4])
            checked += 1
        for s in ['source-excerpts.json', 'source-use.json', 'documented-definitions.json', 'documented-scope.md', 'source-attribution.json']:
            check((d / f'references/{prefix}{s}').is_file(), f'Missing source resource: {n}/{prefix}{s}')

    check(libs == set(m['routed_collections']) and len(libs) == 68, 'Source collection routes mismatch')
    baseline = json.loads((root / 'domains/photonics/baseline-skill-records.json').read_text(encoding='utf-8'))
    check(len(baseline) == 1013, 'Prior inventory changed')
    for n, v in baseline.items():
        e = entries.get(n)
        check(e and e['path'] == v['path'] and e['aliases'] == v['aliases'], 'Prior selector changed: ' + n)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', v['sha256']), 'Unrecorded prior skill edit: ' + n)
    return dict(
        passed=not errors,
        new_skills=len(new),
        updated_skills=len(module['updated_skills']),
        new_categories=10,
        prior_selectors_verified=len(baseline),
        source_units=len(index),
        routed_collections=len(libs),
        provenance_refs_checked=checked,
        errors=errors,
        scope='Provenance-only public-distribution compliance, documented operation routes, standalone resources and compatibility. Optical solver execution, hardware measurements and independent discovery are separate evidence states.',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(not r['passed'])
