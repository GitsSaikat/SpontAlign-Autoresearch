#!/usr/bin/env python3
"""Verify ML/GPU provenance-only routes, contracts, standalone resources, and legacy selectors."""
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
    module = json.loads((root / 'domains/ml-gpu/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/ml-gpu'
    check_no_third_party_mirrors(root, src, check)
    m = json.loads((src / 'module-manifest.json').read_text(encoding='utf-8'))
    check(len(m['collections']) == 20, 'Collection count changed')
    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    index = {q['id']: q for q in sections}
    check(len(index) == 1094, 'Source unit identity mismatch')

    new = [e for e in cat['skills'] if e['origin'] == 'mlgpu-new']
    check(len(new) == 20 and len(module['categories']) == 6, 'Module inventory mismatch')
    names = [n for c in module['categories'] for n in c['skills']]
    check(set(names) == {e['name'] for e in new}, 'Module/catalog mismatch')

    contract = (root / 'docs/ML_GPU_SCIENTIFIC_CONTRACT.md').read_bytes()
    checked = 0
    libraries = set()
    for n in names + module['updated_skills']:
        e = entries[n]
        d = root / e['path']
        check((d / 'SKILL.md').is_file(), 'Missing SKILL.md: ' + n)
        if n in names:
            check((d / 'references/ml-gpu-scientific-contract.md').read_bytes() == contract, 'Scientific contract diverged: ' + n)
        snippets = json.loads((d / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check([q['id'] for q in snippets] == e.get('ml_gpu_source_ids', e.get('source_ids')), 'Source route mismatch: ' + n)
        for q in snippets:
            base = index[q['id']]
            check(all(q[k] == v for k, v in base.items()), 'Changed source-unit identity: ' + q['id'])
            check_provenance_snippet(q, check, q['id'])
            check(q['role'] in ['definition', 'context'], 'Provenance selected as a method: ' + q['id'])
            libraries.add(q['file'])
            checked += 1
        defs = json.loads((d / 'references/documented-definitions.json').read_text(encoding='utf-8'))['definitions']
        for item in defs:
            check_provenance_definition(item, check, f'{n}:{item["source_id"]}')
        for rel in ['references/documented-scope.md', 'references/source-use.json', 'references/source-attribution.json', 'references/source-notes.md', 'agents/openai.yaml']:
            check((d / rel).is_file(), 'Missing standalone resource: ' + n + '/' + rel)

    check(libraries == {k + '.txt' for k in m['collections']}, 'Supplied libraries missing routes')
    baseline = json.loads((root / 'domains/ml-gpu/baseline-skill-records.json').read_text(encoding='utf-8'))
    check(len(baseline) == 950, 'Baseline inventory changed')
    for n, v in baseline.items():
        e = entries.get(n)
        check(bool(e) and e['path'] == v['path'] and e['aliases'] == v['aliases'], 'Prior selector changed: ' + n)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', v['sha256']), 'Unrecorded skill edit: ' + n)
    return dict(
        passed=not errors,
        new_skills=len(new),
        updated_skills=len(module['updated_skills']),
        categories=6,
        prior_selectors_verified=len(baseline),
        source_collections=20,
        source_units=len(sections),
        provenance_refs_checked=checked,
        errors=errors,
        scope='Structure, provenance-only compliance, documented operation routes, standalone resources and legacy selectors; domain execution is separately recorded.',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(not r['passed'])
