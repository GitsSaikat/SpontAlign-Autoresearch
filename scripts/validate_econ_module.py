#!/usr/bin/env python3
"""Validate economics inventory, provenance-only references, and prior-entry preservation."""
from pathlib import Path
import hashlib, json, re, sys
from revision_records import document_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()


def validate(root=ROOT):
    errors = []

    def check(ok, msg):
        if not ok:
            errors.append(msg)

    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in cat['skills'] if e.get('domain') == 'economics']
    module = json.loads((root / 'domains/economics/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/economics'
    check_no_third_party_mirrors(root, src, check)
    manifest = json.loads((src / 'manifest.json').read_text(encoding='utf-8'))
    check(len(entries) == 66 and len(module['categories']) == 12, 'Economics inventory mismatch')
    check([len(c['skills']) for c in module['categories']] == [6, 6, 6, 7, 5, 6, 5, 5, 4, 4, 7, 5], 'Economics category distribution mismatch')
    check(module['entry_skill'] == 'sa-econ-lead-discovery', 'Missing scientific lead')
    check({e['name'] for e in entries} == {n for c in module['categories'] for n in c['skills']}, 'Module/catalog mismatch')

    for key in ['original_provenance', 'source_pins']:
        q = manifest[key]
        check(sha((root / q['path']).read_bytes()) == q['sha256'], 'Source metadata hash changed: ' + key)
    sources = manifest['sources']
    check(len(sources) == 48, 'Expected 48 collections')
    statuses = {s['file']: s['coverage_status'] for s in sources}
    check(statuses.get('fred_alfred.txt') == 'failed_collection', 'FRED failure status missing')
    check(statuses.get('dynare.txt') == 'landing_page_only', 'Dynare landing-only status missing')
    sections = json.loads((src / 'section-index.json').read_text(encoding='utf-8'))['sections']
    byid = {q['id']: q for q in sections}
    sm = {q['file']: q for q in sources}
    check(len(byid) == len(sections), 'Duplicate source section')
    for q in sections:
        check(1 <= q['start_line'] <= q['end_line'] <= sm[q['file']]['lines'], 'Source line bounds mismatch')
        check(q['source_sha256'] == sm[q['file']]['sha256'], 'Source index hash mismatch')

    contract = (root / 'docs/ECON_SCIENTIFIC_CONTRACT.md').read_bytes()
    count = 0
    used = set()
    for e in entries:
        p = root / e['path']
        text = (p / 'SKILL.md').read_text(encoding='utf-8')
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete scientific workflow: ' + e['name'])
        check((p / 'references/econ-scientific-contract.md').read_bytes() == contract, 'Scientific contract diverged: ' + e['name'])
        excerpts = json.loads((p / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(bool(excerpts), 'No task source evidence: ' + e['name'])
        check([q['id'] for q in excerpts] == e['source_ids'], 'Task source route mismatch')
        for q in excerpts:
            base = byid.get(q['id'])
            check(bool(base) and all(q[k] == v for k, v in base.items()), 'Unindexed ref')
            a = q['excerpt_start_line']
            b = q['excerpt_end_line']
            check(q['start_line'] <= a <= b <= q['end_line'], 'Ref bounds mismatch')
            check_provenance_snippet(q, check, q['id'])
            count += 1
            used.add(q['file'])
        record = json.loads((p / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(record['skill'] == e['name'] and record['execution_status'] == 'unexecuted' and record['claim_status'] == 'unassessed', 'Invalid study status')
        for key in ['competing_mechanisms', 'estimands', 'identifying_assumptions', 'availability_and_vintages', 'closure_and_financing', 'welfare_criteria_and_weights', 'group_gains_losses_and_access', 'all_candidate_outcomes', 'actual_commands_and_logs', 'confirmation_protocol', 'next_decision']:
            check(key in record, 'Missing study field: ' + key)
        policy = json.loads((p / 'templates/policy-options.json').read_text(encoding='utf-8'))
        check('distributional_gains_losses' in policy['required_option_fields'], 'Missing policy incidence field')

    check(used == {s['file'] for s in sources if s['file'] != 'fred_alfred.txt'}, 'Unrouted usable source collections: ' + str({s['file'] for s in sources} - used - {'fred_alfred.txt'}))
    baseline = json.loads((root / 'domains/economics/baseline-skill-records.json').read_text(encoding='utf-8'))
    byname = {e['name']: e for e in cat['skills']}
    aliases = {}
    check(len(baseline) == 599, 'Expected 599 prior entry snapshots')
    for e in cat['skills']:
        for a in [e['name'], e['path'], *e['aliases']]:
            aliases[a] = e['name']
    for name, b in baseline.items():
        e = byname.get(name)
        check(bool(e) and e['path'] == b['path'] and e['aliases'] == b['aliases'], 'Prior selectors changed: ' + name)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', b['sha256']), 'Prior SKILL.md changed: ' + name)
        for a in [name, b['path'], *b['aliases']]:
            check(aliases.get(a) == name, 'Prior selector unresolved: ' + a)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    local = (root / '107-econ-research-design/sa-econ-lead-discovery/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(e['name'] in route and e['name'] in local for e in entries), 'Incomplete economics routing')
    check('sa-econ-generate-research-ideas' in byname and 'sa-econ-develop-economic-policy' in byname, 'Missing ideation/policy workflows')
    return dict(
        passed=not errors,
        economics_skills=len(entries),
        economics_categories=len(module['categories']),
        prior_entries_verified=len(baseline),
        source_collections=len(sources),
        source_sections=len(sections),
        provenance_refs_checked=count,
        usable_collections_routed=len(used),
        errors=errors,
        validation_type='Structural, provenance-only compliance, coverage honesty and previous-selector preservation; not package or empirical execution',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(0 if r['passed'] else 1)
