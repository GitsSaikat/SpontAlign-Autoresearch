#!/usr/bin/env python3
"""Dependency-free CC provenance-only, contract, routing, and compatibility validation."""
from pathlib import Path
import json, re, sys
from revision_records import entry_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = 'computational-complexity'


def validate(root=ROOT):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    module = json.loads((root / 'domains' / DOMAIN / 'module.json').read_text(encoding='utf-8'))
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in catalog['skills'] if e.get('domain') == DOMAIN]
    check(len(module['categories']) == 8 and len(entries) == 40, 'Expected eight CC categories and 40 skills')
    check([len(c['skills']) for c in module['categories']] == [5, 5, 5, 5, 5, 5, 5, 5], 'CC category distribution mismatch')
    names = {e['name'] for e in entries}
    check(names == {n for c in module['categories'] for n in c['skills']}, 'CC module/catalog mismatch')
    check(module['entry_skill'] == 'sa-cc-lead-discovery', 'Missing CC discovery entry point')

    source_dir = root / 'sources' / DOMAIN
    check_no_third_party_mirrors(root, source_dir, check)
    manifest = json.loads((source_dir / 'manifest.json').read_text(encoding='utf-8'))
    sources = manifest['sources']
    source_map = {s['file']: s for s in sources}
    check(set(source_map) == {'koat.txt', 'aprove.txt', 'coq_complexity.txt', 'isabelle_hol.txt', 'mathlib.txt', 'lean.txt'}, 'CC provenance collections missing')
    sections = json.loads((source_dir / 'section-index.json').read_text(encoding='utf-8'))['sections']
    ids = {s['id']: s for s in sections}
    check(len(ids) == len(sections), 'Duplicate CC source section ID')
    for s in sections:
        check(1 <= s['start_line'] <= s['end_line'] <= source_map[s['file']]['lines'], 'Invalid source section bounds')
        check(s['source_sha256'] == source_map[s['file']]['sha256'], 'Section fingerprint mismatch')

    fields = ['computation_model', 'encoding_and_input_size', 'parameters_and_quantifiers', 'resource_semantics', 'assumptions', 'proof_obligations', 'dependency_graph', 'reduction_direction_and_overhead', 'source_and_tool_versions', 'trusted_foundations', 'cost_adequacy', 'all_candidate_outcomes', 'counterexamples', 'input_families', 'independent_unit', 'confirmation_partition', 'analyzer_runs', 'certificate_checking', 'failures_and_exclusions', 'claim_gate', 'retry_and_stopping_rules', 'competing_conjectures', 'discriminating_predictions', 'evidence', 'execution_status']
    contract = (root / 'docs/CC_SCIENTIFIC_CONTRACT.md').read_bytes()
    refs_checked = 0
    for e in entries:
        folder = root / e['path']
        text = (folder / 'SKILL.md').read_text(encoding='utf-8')
        check('cc-scientific-contract.md' in text, 'Missing CC scientific contract: ' + e['name'])
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete CC procedure: ' + e['name'])
        check((folder / 'references/cc-scientific-contract.md').read_bytes() == contract, 'Divergent CC scientific contract')
        snippets = json.loads((folder / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(bool(snippets) and [s['id'] for s in snippets] == e['source_ids'], 'CC source routing mismatch')
        for s in snippets:
            check(s['id'] in ids and all(s[k] == ids[s['id']][k] for k in ['file', 'start_line', 'end_line', 'source_sha256', 'url']), 'Unindexed or mismatched CC ref')
            a = s['excerpt_start_line']
            b = s['excerpt_end_line']
            check(s['start_line'] <= a <= b <= s['end_line'] and b - a < 80, 'Invalid ref bounds')
            check_provenance_snippet(s, check, s['id'])
            refs_checked += 1
        template = json.loads((folder / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(template['skill'] == e['name'] and template['claim_status'] == 'unassessed' and template['execution_status'] == 'unexecuted', 'Invalid CC study template')
        for f in fields:
            check(f in template, 'Missing CC scientific field: ' + f)

    baseline = json.loads((root / 'domains' / DOMAIN / 'baseline-skill-records.json').read_text(encoding='utf-8'))
    all_entries = {e['name']: e for e in catalog['skills']}
    check(len(baseline) == 297, 'Previous CC baseline coverage mismatch')
    for name, record in baseline.items():
        check(entry_matches(root, all_entries, name, record), 'Unauthorized previous skill change: ' + name)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(n in route for n in names), 'Central router missing CC workflows')
    return {
        'passed': not errors,
        'cc_categories': 8,
        'cc_skills': len(entries),
        'historical_skill_revisions_verified': len(baseline),
        'source_collections': len(sources),
        'source_sections': len(sections),
        'provenance_refs_checked': refs_checked,
        'errors': errors,
        'scope': 'Structure, provenance-only compliance, and prior-entry compatibility; no external proof-assistant/analyzer execution or theorem certification.',
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['passed'] else 1)
