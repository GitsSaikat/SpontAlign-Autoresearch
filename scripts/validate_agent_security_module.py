#!/usr/bin/env python3
"""Verify agent/security provenance-only routes, additive source scopes, and legacy selectors."""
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
    module = json.loads((root / 'domains/agent-security/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/agent-security'
    check_no_third_party_mirrors(root, src, check)
    check(module['version'] == '1.0.0' and tuple(map(int, cat['version'].split('.'))) >= tuple(map(int, module['version'].split('.'))), 'Release version mismatch')
    for rel in ['package.json', 'packages/spontalign-autoresearch/package.json']:
        check(json.loads((root / rel).read_text(encoding='utf-8'))['version'] == cat['version'], 'Package version mismatch')
    check(json.loads((root / 'docs/build-summary.json').read_text(encoding='utf-8'))['skills'] == len(entries) and len(entries) >= 984, 'Release summary mismatch')

    prov = json.loads((src / 'coverage_and_provenance.json').read_text(encoding='utf-8'))
    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    index = {q['id']: q for q in sections}
    check(len(index) == sum(len(v['sources']) for v in prov.values()), 'Source unit completeness')
    for lib, v in prov.items():
        for p in v['sources']:
            q = index[p['source_id']]
            check(q['file'] == lib + '.txt', 'Source collection mismatch')
            check(q['source_path'] == p['path'] and q['original_sha256'] == p['sha256'] and q['url'] == p['url'], 'Source provenance changed')

    new = [e for e in cat['skills'] if e['origin'] == 'agentsec-new']
    names = [n for c in module['categories'] for n in c['skills']]
    check(len(new) == 14 and set(names) == {e['name'] for e in new}, 'Module inventory')
    check(len(module['updated_skills']) == 17, 'Updated inventory')

    libraries = set()
    checked = 0
    contract = (root / 'docs/AGENT_SECURITY_SCIENTIFIC_CONTRACT.md').read_bytes()
    for n in names + module['updated_skills']:
        e = entries[n]
        d = root / e['path']
        check((d / 'SKILL.md').is_file(), 'Missing SKILL.md: ' + n)
        prefix = '' if n in names else 'agent-security-'
        if n in names:
            check((d / 'references/agent-security-scientific-contract.md').read_bytes() == contract, 'Scientific contract changed: ' + n)
        snippets = json.loads((d / f'references/{prefix}source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check([q['id'] for q in snippets] == e.get('agent_security_source_ids', e.get('source_ids')), 'Source route mismatch: ' + n)
        use = json.loads((d / f'references/{prefix}source-use.json').read_text(encoding='utf-8'))['sources']
        check([p['source_id'] for p in use] == [q['id'] for q in snippets], 'Source-use mismatch: ' + n)
        definitions = json.loads((d / f'references/{prefix}documented-definitions.json').read_text(encoding='utf-8'))['definitions']
        defined = {v['source_id']: v for v in definitions}
        check(set(defined) == {q['id'] for q in snippets if q['role'] == 'definition'}, 'Definition coverage mismatch: ' + n)
        for q, p in zip(snippets, use):
            base = index[q['id']]
            check(all(q[k] == v for k, v in base.items()), 'Changed section identity: ' + q['id'])
            check_provenance_snippet(q, check, q['id'])
            if q['role'] == 'definition':
                check_provenance_definition(defined[q['id']], check, q['id'])
            check(q['role'] in ['definition', 'context'], 'Provenance used as method: ' + q['id'])
            libraries.add(q['file'][:-4])
            checked += 1
        for suffix in ['source-excerpts.json', 'source-use.json', 'documented-definitions.json', 'documented-scope.md', 'source-attribution.json']:
            check((d / f'references/{prefix}{suffix}').is_file(), f'Missing resource: {n}/{prefix}{suffix}')

    check(libraries == set(prov) and len(prov) == 20, 'Missing supplied library route')
    baseline = json.loads((root / 'domains/agent-security/baseline-skill-records.json').read_text(encoding='utf-8'))
    check(len(baseline) == 970, 'Historical baseline count')
    for n, v in baseline.items():
        e = entries.get(n)
        check(e and e['path'] == v['path'] and e['aliases'] == v['aliases'], 'Selector changed: ' + n)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', v['sha256']), 'Unrecorded skill edit: ' + n)
    return dict(
        passed=not errors,
        new_skills=14,
        updated_skills=17,
        prior_selectors_verified=len(baseline),
        source_collections=len(prov),
        source_units=len(index),
        provenance_refs_checked=checked,
        errors=errors,
        scope='Structure, provenance-only compliance, task routes and compatibility. External APIs and scientific outcomes are separate evidence states.',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(not r['passed'])
