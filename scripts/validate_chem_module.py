#!/usr/bin/env python3
"""Check chemistry inventory, provenance-only references, and prior-selector preservation."""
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
    entries = [e for e in cat['skills'] if e.get('domain') == 'chemistry']
    module = json.loads((root / 'domains/chemistry/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/chemistry'
    check_no_third_party_mirrors(root, src, check)
    m = json.loads((src / 'manifest.json').read_text(encoding='utf-8'))
    check(len(entries) == 71 and len(module['categories']) == 12, 'Chemistry inventory mismatch')
    check([len(c['skills']) for c in module['categories']] == [6, 6, 8, 6, 5, 6, 6, 6, 6, 5, 5, 6], 'Chemistry category distribution mismatch')
    check(module['entry_skill'] == 'sa-chem-lead-discovery', 'Missing scientific lead')
    check({e['name'] for e in entries} == {n for c in module['categories'] for n in c['skills']}, 'Module/catalog mismatch')

    for key in ['original_provenance', 'source_pins', 'original_section_index', 'original_issues']:
        q = m[key]
        check(sha((root / q['path']).read_bytes()) == q['sha256'], 'Changed original metadata: ' + key)
    native = json.loads((root / m['native_file_manifest']).read_text(encoding='utf-8'))['files']
    records = m['sources']
    check(len(records) == 48, 'Expected all 48 source collections')
    sm = {s['file']: s for s in records}
    check(sm['vasp.txt']['coverage_status'] == 'failed_collection' and sm['vasp.txt']['source_count'] == 0, 'Failed VASP collection misrepresented')
    check(sm['pymatgen.txt']['coverage_status'] == 'narrow_cli_and_interface_source', 'Pymatgen source gap missing')
    check(sm['spglib.txt']['coverage_status'] == 'narrow_magnetic_symmetry_material', 'Spglib source gap missing')
    check(sm['cclib.txt']['coverage_status'] == 'narrow_attributes_and_orbitals', 'Cclib source gap missing')
    for filename in ['orca.txt', 'gaussian.txt', 'qchem.txt']:
        check(sm[filename]['coverage_status'] == 'selected_web_pages_equations_and_editions_require_review', 'Web equation/edition gap missing: ' + filename)
    provenance = json.loads((src / 'coverage_and_provenance.json').read_text(encoding='utf-8'))
    for record in records:
        original = provenance[Path(record['file']).stem]
        check(record['source_count'] == original['source_count'] and record['omitted_source_count'] == original.get('omitted_source_count', 0), 'Incorrect retained/omitted source count')

    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    byid = {q['id']: q for q in sections}
    check(len(byid) == len(sections), 'Duplicate source IDs')
    for q in sections:
        check(1 <= q['start_line'] <= q['end_line'] <= sm[q['file']]['lines'], 'Source bounds mismatch: ' + q['id'])
        check(q['source_sha256'] == sm[q['file']]['sha256'], 'Source hash mismatch')
        if q['native_original_in_zip']:
            check(q['original_file'] in native and native[q['original_file']]['sha256'] == q['original_sha256'], 'Retained native provenance mismatch: ' + q['id'])
        else:
            check(q['original_file'] is None, 'Omitted native original represented as available: ' + q['id'])

    contract = (root / 'docs/CHEM_SCIENTIFIC_CONTRACT.md').read_bytes()
    count = 0
    used = set()
    for e in entries:
        p = root / e['path']
        text = (p / 'SKILL.md').read_text(encoding='utf-8')
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete workflow: ' + e['name'])
        check((p / 'references/chem-scientific-contract.md').read_bytes() == contract, 'Contract diverged: ' + e['name'])
        excerpts = json.loads((p / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(bool(excerpts), 'Missing task sources: ' + e['name'])
        check([q['id'] for q in excerpts] == e['source_ids'], 'Source-route mismatch')
        for q in excerpts:
            base = byid.get(q['id'])
            check(bool(base) and all(q[k] == v for k, v in base.items()), 'Unindexed source ref')
            a = q['excerpt_start_line']
            b = q['excerpt_end_line']
            check(q['start_line'] <= a <= b <= q['end_line'], 'Ref bounds mismatch')
            check_provenance_snippet(q, check, q['id'])
            check(q['unit_kind'] == 'source_file', 'Asset marker misrouted as method evidence')
            check(bool(q.get('support_scope')), 'Missing source applicability scope')
            count += 1
            used.add(q['file'])
        record = json.loads((p / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(record['skill'] == e['name'] and record['execution_status'] == 'unexecuted' and record['claim_status'] == 'unassessed', 'Invalid study template status')
        for key in ['competing_mechanisms', 'discriminating_predictions', 'chemical_system_and_state_identities', 'units_normalization_and_standard_states', 'sample_preparation_and_assignment_units', 'confounding_selection_and_identifiability', 'candidate_search_and_multiplicity', 'orthogonal_validation', 'independent_confirmation', 'all_candidate_outcomes_and_failures', 'actual_commands_and_logs', 'next_decision']:
            check(key in record, 'Missing chemical study field: ' + key)
        model = json.loads((p / 'templates/chemical-model.json').read_text(encoding='utf-8'))
        check('chemical_states' in model and 'refuting_result' in model, 'Incomplete chemical model/measurement record')

    check(used == {s['file'] for s in records if s['source_count'] > 0}, 'Nonempty collections missing task routes: ' + str({s['file'] for s in records if s['source_count'] > 0} - used))
    baseline = json.loads((root / 'domains/chemistry/baseline-skill-records.json').read_text(encoding='utf-8'))
    byname = {e['name']: e for e in cat['skills']}
    aliases = {}
    check(len(baseline) == 879, 'Expected 879 prior entry snapshots')
    for e in cat['skills']:
        for a in [e['name'], e['path'], *e['aliases']]:
            aliases[a] = e['name']
    for name, b in baseline.items():
        e = byname.get(name)
        check(bool(e) and e['path'] == b['path'] and e['aliases'] == b['aliases'], 'Prior selector changed: ' + name)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', b['sha256']), 'Prior SKILL.md changed: ' + name)
        for a in [name, b['path'], *b['aliases']]:
            check(aliases.get(a) == name, 'Prior selector unresolved: ' + a)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    local = (root / '156-chem-research-design/sa-chem-lead-discovery/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(e['name'] in route and e['name'] in local for e in entries), 'Incomplete chemistry routing')
    check('sa-chem-generate-research-ideas' in byname and 'sa-chem-confirm-chemical-discoveries' in byname, 'Missing ideation/confirmation workflows')
    unit = root / '161-chem-thermodynamics/sa-chem-audit-thermodynamic-consistency'
    check((unit / 'scripts/check_thermodynamic_cycle.py').is_file() and (unit / 'templates/thermodynamic-cycle.json').is_file(), 'Missing thermodynamic cycle checker assets')
    routes = json.loads((root / 'domains/chemistry/source-routing-review.json').read_text(encoding='utf-8'))['routes']
    check({q['collection'] + '.txt' for q in routes} == set(sm), 'A collection is missing declared task routing')
    check(all(not q['source_ids'] for q in routes if q['collection'] == 'vasp'), 'Failed VASP collection routed as implementation evidence')
    return dict(
        passed=not errors,
        chemistry_skills=len(entries),
        chemistry_categories=len(module['categories']),
        prior_entries_verified=len(baseline),
        source_collections=len(records),
        collections_with_sources=sum(s['source_count'] > 0 for s in records),
        source_sections=len(sections),
        provenance_refs_checked=count,
        errors=errors,
        validation_type='Structural, provenance-only compliance, coverage honesty and prior selectors; not chemistry package or empirical execution',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(0 if r['passed'] else 1)
