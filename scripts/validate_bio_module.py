#!/usr/bin/env python3
"""Check biology inventory, provenance-only references, and prior-selector preservation."""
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
    entries = [e for e in cat['skills'] if e.get('domain') == 'biology']
    module = json.loads((root / 'domains/biology/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/biology'
    check_no_third_party_mirrors(root, src, check)
    m = json.loads((src / 'manifest.json').read_text(encoding='utf-8'))
    check(len(entries) == 76 and len(module['categories']) == 13, 'Biology inventory mismatch')
    check([len(c['skills']) for c in module['categories']] == [6, 6, 5, 6, 7, 6, 5, 5, 6, 5, 6, 6, 7], 'Biology category distribution mismatch')
    check(module['entry_skill'] == 'sa-bio-lead-discovery', 'Missing scientific lead')
    check({e['name'] for e in entries} == {n for c in module['categories'] for n in c['skills']}, 'Module/catalog mismatch')

    for key in ['original_provenance', 'source_pins', 'original_section_index', 'original_issues']:
        q = m[key]
        check(sha((root / q['path']).read_bytes()) == q['sha256'], 'Changed original metadata: ' + key)
    native = json.loads((root / m['native_file_manifest']).read_text(encoding='utf-8'))['files']
    records = m['sources']
    check(len(records) == 46, 'Expected all 46 source collections')
    sm = {s['file']: s for s in records}
    check(sm['mudata.txt']['coverage_status'] == 'overview_only', 'MuData overview gap missing')
    check(sm['tskit.txt']['coverage_status'] == 'narrow_metadata_and_intervals', 'Tskit source gap missing')
    check(sm['muon.txt']['coverage_status'] == 'narrow_atac_io', 'Muon source gap missing')
    check(sm['snapatac2.txt']['coverage_status'] == 'narrow_integration_with_unmaterialized_lfs', 'SnapATAC2 input gap missing')
    check(sm['cyvcf2.txt']['coverage_status'] == 'narrow_readme_and_writer_test', 'Cyvcf2 source gap missing')
    provenance = json.loads((src / 'coverage_and_provenance.json').read_text(encoding='utf-8'))
    check(provenance['export_policy']['coverage_reduced_for_size'] is True, 'Size-reduction scope missing')
    for record in records:
        original = provenance['collections'][Path(record['file']).stem]
        check(record['source_count'] == original['source_count'] and record['original_collected_source_count'] == original.get('original_collected_source_count', original['source_count']), 'Incorrect retained/original source count')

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

    contract = (root / 'docs/BIO_SCIENTIFIC_CONTRACT.md').read_bytes()
    count = 0
    used = set()
    for e in entries:
        p = root / e['path']
        text = (p / 'SKILL.md').read_text(encoding='utf-8')
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete workflow: ' + e['name'])
        check((p / 'references/bio-scientific-contract.md').read_bytes() == contract, 'Contract diverged: ' + e['name'])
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
            check(q['coverage_class'] != 'native_binary', 'Binary marker misrouted as method evidence')
            check(bool(q.get('support_scope')), 'Missing source applicability scope')
            count += 1
            used.add(q['file'])
        record = json.loads((p / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(record['skill'] == e['name'] and record['execution_status'] == 'unexecuted' and record['claim_status'] == 'unassessed', 'Invalid study template status')
        for key in ['competing_mechanisms', 'discriminating_predictions', 'biological_and_technical_replicates', 'donor_specimen_batch_hierarchy', 'assay_observation_model', 'confounding_support_and_identifiability', 'candidate_search_and_multiplicity', 'orthogonal_validation', 'independent_confirmation', 'all_candidate_outcomes_and_failures', 'actual_commands_and_logs', 'next_decision']:
            check(key in record, 'Missing biological study field: ' + key)
        model = json.loads((p / 'templates/biological-model.json').read_text(encoding='utf-8'))
        check('identifiable_combinations' in model and 'refuting_result' in model, 'Incomplete biological model/measurement record')

    check(used == {s['file'] for s in records if s['source_count'] > 0}, 'Nonempty collections missing task routes: ' + str({s['file'] for s in records if s['source_count'] > 0} - used))
    baseline = json.loads((root / 'domains/biology/baseline-skill-records.json').read_text(encoding='utf-8'))
    byname = {e['name']: e for e in cat['skills']}
    aliases = {}
    check(len(baseline) == 803, 'Expected 803 prior entry snapshots')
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
    local = (root / '143-bio-research-design/sa-bio-lead-discovery/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(e['name'] in route and e['name'] in local for e in entries), 'Incomplete biology routing')
    check('sa-bio-generate-research-ideas' in byname and 'sa-bio-confirm-biological-discoveries' in byname, 'Missing ideation/confirmation workflows')
    unit = root / '144-bio-experimental-design/sa-bio-resolve-biological-replication'
    check((unit / 'scripts/check_biological_units.py').is_file() and (unit / 'templates/biological-units.csv').is_file(), 'Missing biological unit checker assets')
    return dict(
        passed=not errors,
        biology_skills=len(entries),
        biology_categories=len(module['categories']),
        prior_entries_verified=len(baseline),
        source_collections=len(records),
        collections_with_sources=sum(s['source_count'] > 0 for s in records),
        source_sections=len(sections),
        provenance_refs_checked=count,
        errors=errors,
        validation_type='Structural, provenance-only compliance, coverage honesty and prior selectors; not biology package or empirical execution',
    )


if __name__ == '__main__':
    r = validate()
    print(json.dumps(r, indent=2))
    sys.exit(0 if r['passed'] else 1)
