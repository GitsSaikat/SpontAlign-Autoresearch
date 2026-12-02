#!/usr/bin/env python3
"""Validate evidence-grounded review workflows, original checklists, and selector compatibility."""
from pathlib import Path
import hashlib, json, sys
from revision_records import document_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_definition, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()


def validate(root=ROOT):
    errors = []

    def check(ok, msg):
        if not ok:
            errors.append(msg)

    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = {e['name']: e for e in cat['skills']}
    module = json.loads((root / 'domains/peer-review/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/peer-review'
    check_no_third_party_mirrors(root, src, check)
    check(not (src / 'Review_Guideline.pdf').exists(), 'Third-party publisher PDF still present in sources/peer-review')
    manifest = json.loads((src / 'module-manifest.json').read_text(encoding='utf-8'))
    check(module['version'] == '1.0.0' and tuple(map(int, cat['version'].split('.'))) >= tuple(map(int, module['version'].split('.'))), 'Version mismatch')
    check((src / 'simulation-protocol.txt').is_file() and sha((src / 'simulation-protocol.txt').read_bytes()) == manifest['files']['simulation-protocol.txt']['sha256'], 'Authored simulation-protocol.txt changed')
    check(manifest['target_venue'] is None, 'Unrequested default venue')
    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    index = {q['id']: q for q in sections}
    check(len(index) == 5, 'Source inventory mismatch')

    new = [e for e in cat['skills'] if e['origin'] == 'peerreview-new']
    names = [n for c in module['categories'] for n in c['skills']]
    check(len(new) == 14 and set(names) == {e['name'] for e in new} and len(module['categories']) == 1, 'Category/skill mismatch')
    contract = (root / 'docs/PEER_REVIEW_SIMULATION_CONTRACT.md').read_text(encoding='utf-8')
    checked = 0
    for n in names:
        e = entries[n]
        d = root / e['path']
        s = (d / 'SKILL.md').read_text(encoding='utf-8')
        check('Simulated peer review' in s and 'Which journal or conference are you targeting?' in s, 'Missing simulation/venue gate: ' + n)
        check('Preserve methods, experiments, numbers, conclusions and research locks.' in s, 'Missing research invariants: ' + n)
        check((d / 'references/review-contract.md').read_text(encoding='utf-8') == contract, 'Contract diverged: ' + n)
        check((d / 'references/structured-review-checklist.md').is_file(), 'Missing original structured review checklist: ' + n)
        check(not (d / 'assets/review-guideline.pdf').exists(), 'Third-party PDF copy still present: ' + n)
        plan = json.loads((d / 'templates/simulation-plan.json').read_text(encoding='utf-8'))
        check(plan['status'] == 'unassessed' and plan['independent_first_pass'] == 'not_run' and plan['venue'] == '', 'Template claims a performed review')
        check(plan['custom_menu_is_exercise_only'] and plan['preserve_scientific_record'], 'Missing process invariants')
        issues = json.loads((d / 'templates/issue-ledger.json').read_text(encoding='utf-8'))
        check(set(issues['allowed_resolution_statuses']) == {'resolved', 'partly_resolved', 'unresolved', 'withdrawn', 'superseded'}, 'Incomplete revision statuses')
        excerpts = json.loads((d / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        use = json.loads((d / 'references/source-use.json').read_text(encoding='utf-8'))['sources']
        defs = json.loads((d / 'references/documented-definitions.json').read_text(encoding='utf-8'))['definitions']
        check([q['id'] for q in excerpts] == e['source_ids'] == [q['source_id'] for q in use], 'Source routing mismatch')
        check([q['source_id'] for q in defs] == ['peer-review:1'], 'Specific publisher/custom protocol made universal')
        check_provenance_definition(defs[0], check, f'{n}:peer-review:1')
        for q in excerpts:
            base = index[q['id']]
            check(all(q[k] == v for k, v in base.items()), 'Changed unit identity')
            check_provenance_snippet(q, check, f'{n}:{q["id"]}')
            checked += 1

    baseline = json.loads((root / 'domains/peer-review/baseline-skill-records.json').read_text(encoding='utf-8'))
    check(len(baseline) == 999, 'Historical baseline mismatch')
    for n, v in baseline.items():
        e = entries.get(n)
        check(e and e['path'] == v['path'] and e['aliases'] == v['aliases'], 'Selector changed: ' + n)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', v['sha256']), 'Unrecorded prior edit: ' + n)
    return dict(
        passed=not errors,
        new_skills=14,
        updated_skills=len(module['updated_skills']),
        new_categories=1,
        prior_selectors_verified=len(baseline),
        source_units=5,
        provenance_refs_checked=checked,
        errors=errors,
        scope='Workflow invariants, provenance-only compliance, standalone packets and selector compatibility. Simulated judgments are not real editorial decisions.',
    )


if __name__ == '__main__':
    q = validate()
    print(json.dumps(q, indent=2))
    sys.exit(not q['passed'])
