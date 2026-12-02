#!/usr/bin/env python3
"""Validate data-generation bundles, provenance-only references, and previous selectors."""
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

    domain = 'data-generation-verification-analysis'
    src = root / 'sources' / domain
    check_no_third_party_mirrors(root, src, check)
    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in cat['skills'] if e.get('domain') == domain]
    module = json.loads((root / 'domains' / domain / 'module.json').read_text(encoding='utf-8'))
    manifest = json.loads((src / 'manifest.json').read_text(encoding='utf-8'))
    check(len(entries) == 76 and len(module['categories']) == 12, 'Data-generation inventory mismatch')
    check([len(c['skills']) for c in module['categories']] == [6, 8, 8, 6, 6, 6, 6, 6, 6, 6, 6, 6], 'Category distribution mismatch')
    check(module['entry_skill'] == 'sa-dgv-lead-discovery', 'Missing scientific lead skill')
    check({e['name'] for e in entries} == {s for c in module['categories'] for s in c['skills']}, 'Catalog/module routing mismatch')

    sources = manifest['sources']
    check(len(sources) == 41, 'Expected all 41 collections')
    for label in ['original_provenance', 'source_pins']:
        d = manifest[label]
        check(sha((root / d['path']).read_bytes()) == d['sha256'], 'Source metadata hash changed: ' + label)
    sections = json.loads((src / 'section-index.json').read_text(encoding='utf-8'))['sections']
    by_id = {s['id']: s for s in sections}
    sm = {s['file']: s for s in sources}
    check(len(by_id) == len(sections), 'Duplicate source sections')
    for s in sections:
        check(1 <= s['start_line'] <= s['end_line'] <= sm[s['file']]['lines'], 'Source line bounds mismatch')
        check(s['source_sha256'] == sm[s['file']]['sha256'], 'Indexed source hash mismatch')

    contract = (root / 'docs/DGV_SCIENTIFIC_CONTRACT.md').read_bytes()
    refs_checked = 0
    for e in entries:
        p = root / e['path']
        text = (p / 'SKILL.md').read_text(encoding='utf-8')
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete scientific workflow: ' + e['name'])
        check(not re.search(r'\blimitations?\b', text, re.I), 'Standalone deficit prose: ' + e['name'])
        check((p / 'references/dgv-scientific-contract.md').read_bytes() == contract, 'Scientific contract diverged: ' + e['name'])
        ss = json.loads((p / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check([s['id'] for s in ss] == e['source_ids'], 'Task ref routing mismatch')
        for s in ss:
            q = by_id.get(s['id'])
            check(bool(q) and all(s[k] == v for k, v in q.items()), 'Unindexed source ref')
            a = s['excerpt_start_line']
            b = s['excerpt_end_line']
            check(s['start_line'] <= a <= b <= s['end_line'], 'Task ref bounds mismatch')
            check_provenance_snippet(s, check, s['id'])
            refs_checked += 1
        record = json.loads((p / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(record['skill'] == e['name'] and record['execution_status'] == 'unexecuted' and record['claim_status'] == 'unassessed', 'Study status template mismatch')
        for f in ['population', 'observational_unit', 'independent_unit', 'competing_mechanisms', 'discriminating_predictions', 'scientific_data_contract', 'format_contract', 'feature_lineage', 'real_and_synthetic_partitions', 'generator_fits', 'generation_lineage', 'repairs_and_rejections', 'curation_and_cohort_changes', 'annotation_and_reference_evidence', 'metric_definitions', 'all_candidate_outcomes', 'independent_checks', 'privacy_unit_and_threat_model', 'privacy_accounting', 'actual_commands_and_logs', 'evidence', 'next_decision']:
            check(f in record, 'Missing study field: ' + f)

    baseline = json.loads((root / 'domains' / domain / 'baseline-skill-records.json').read_text(encoding='utf-8'))
    all_entries = {e['name']: e for e in cat['skills']}
    check(len(baseline) == 523, 'Previous inventory snapshot mismatch')
    aliases = {}
    for e in cat['skills']:
        for a in [e['name'], e['path'], *e['aliases']]:
            aliases[a] = e['name']
    for name, b in baseline.items():
        e = all_entries.get(name)
        check(bool(e) and e['path'] == b['path'] and e['aliases'] == b['aliases'], 'Previous name/path/aliases changed: ' + name)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', b['sha256']), 'Previous entry document changed: ' + name)
        for a in [name, b['path'], *b['aliases']]:
            check(aliases.get(a) == name, 'Previous selector unresolved: ' + a)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(e['name'] in route for e in entries), 'Central router incomplete')
    lead = root / '095-dgv-research-design/sa-dgv-lead-discovery/references/skill-routing.md'
    check(all(e['name'] in lead.read_text(encoding='utf-8') for e in entries), 'Domain specialist router incomplete')
    check(sum(e['category'] == '096-dgv-data-formatting' for e in entries) == 8, 'Formatting inventory mismatch')
    check(sum(e['category'] == '097-dgv-feature-engineering' for e in entries) == 8, 'Feature inventory mismatch')
    for e in entries:
        folder = root / e['path']
        if e['category'] == '096-dgv-data-formatting':
            check((folder / 'templates/format-contract.json').exists(), 'Missing format contract')
        if e['category'] == '097-dgv-feature-engineering':
            check((folder / 'templates/feature-study.json').exists(), 'Missing feature record')
    return dict(
        passed=not errors,
        dgv_skills=len(entries),
        dgv_categories=len(module['categories']),
        prior_entries_verified=len(baseline),
        source_collections=len(sources),
        source_sections=len(sections),
        provenance_refs_checked=refs_checked,
        errors=errors,
        validation_type='Structural, provenance-only compliance and previous-selector preservation',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(0 if r['passed'] else 1)
