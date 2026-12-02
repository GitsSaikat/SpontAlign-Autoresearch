#!/usr/bin/env python3
"""Dependency-free DE provenance-only, contract, routing, and compatibility validation."""
from pathlib import Path
import hashlib, json, re, sys
from revision_records import entry_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = 'data-engineering'


def validate(root=ROOT):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    module = json.loads((root / 'domains' / DOMAIN / 'module.json').read_text(encoding='utf-8'))
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in catalog['skills'] if e.get('domain') == DOMAIN]
    check(len(module['categories']) == 10 and len(entries) == 60, 'Expected ten DE categories and 60 skills')
    check([len(c['skills']) for c in module['categories']] == [6, 6, 6, 6, 6, 6, 6, 6, 6, 6], 'DE category distribution mismatch')
    names = {e['name'] for e in entries}
    check(names == {n for c in module['categories'] for n in c['skills']}, 'DE module/catalog mismatch')
    check(module['entry_skill'] == 'sa-de-lead-discovery', 'Missing DE discovery entry point')

    source_dir = root / 'sources' / DOMAIN
    check_no_third_party_mirrors(root, source_dir, check)
    manifest = json.loads((source_dir / 'manifest.json').read_text(encoding='utf-8'))
    sources = manifest['sources']
    source_map = {s['file']: s for s in sources}
    check(set(source_map) == {'airflow.txt', 'sqlalchemy.txt', 'pyspark.txt', 'dask.txt', 'duckdb.txt', 'beam.txt', 'confluent_kafka.txt', 'polars.txt', 'sqlglot.txt', 'great_expectations.txt', 'dbt.txt', 'fsspec.txt', 'pyarrow.txt', 'pyiceberg.txt', 'dagster.txt', 'pandera.txt', 'delta_rs.txt', 'dlt.txt', 'pandas.txt', 'openlineage.txt'}, 'DE provenance collections missing')
    check(hashlib.sha256((root / manifest['original_provenance']['path']).read_bytes()).hexdigest() == manifest['original_provenance']['sha256'], 'Original provenance changed')

    sections = json.loads((source_dir / 'section-index.json').read_text(encoding='utf-8'))['sections']
    ids = {s['id']: s for s in sections}
    check(len(ids) == len(sections), 'Duplicate DE source section ID')
    for s in sections:
        check(1 <= s['start_line'] <= s['end_line'] <= source_map[s['file']]['lines'], 'Invalid source section bounds')
        check(s['source_sha256'] == source_map[s['file']]['sha256'], 'Section fingerprint mismatch')

    fields = ['estimand_and_cohort', 'observational_unit', 'identity_and_grain', 'semantic_and_schema_contract', 'time_and_availability_contract', 'protected_partitions', 'source_snapshots', 'output_snapshots', 'change_and_commit_semantics', 'checkpoint_and_recovery', 'transformation_graph', 'quality_and_exclusion_rules', 'source_and_tool_versions', 'compatibility_matrix', 'all_candidate_outcomes', 'counterexamples', 'independent_references', 'workload_and_independent_units', 'cache_and_measurement_boundaries', 'fault_injection', 'lineage_evidence', 'actual_commands_and_logs', 'failures_and_exclusions', 'claim_gate', 'retry_and_stopping_rules', 'competing_hypotheses', 'discriminating_predictions', 'evidence', 'execution_status', 'cursor_contract', 'source_lateness_and_retention', 'durable_stage_commits', 'publication_atomicity', 'deduplication_horizon', 'delivery_guarantee_scope', 'fault_matrix']
    contract = (root / 'docs/DE_SCIENTIFIC_CONTRACT.md').read_bytes()
    refs_checked = 0
    for e in entries:
        folder = root / e['path']
        text = (folder / 'SKILL.md').read_text(encoding='utf-8')
        check('de-scientific-contract.md' in text, 'Missing DE scientific contract: ' + e['name'])
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete DE procedure: ' + e['name'])
        check((folder / 'references/de-scientific-contract.md').read_bytes() == contract, 'Divergent DE scientific contract')
        snippets = json.loads((folder / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(bool(snippets) and [s['id'] for s in snippets] == e['source_ids'], 'DE source routing mismatch')
        for s in snippets:
            check(s['id'] in ids and all(s[k] == ids[s['id']][k] for k in ['file', 'start_line', 'end_line', 'source_sha256', 'url']), 'Unindexed or mismatched DE ref')
            a = s['excerpt_start_line']
            b = s['excerpt_end_line']
            check(s['start_line'] <= a <= b <= s['end_line'] and b - a < 80, 'Invalid ref bounds')
            check_provenance_snippet(s, check, s['id'])
            refs_checked += 1
        template = json.loads((folder / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(template['skill'] == e['name'] and template['claim_status'] == 'unassessed' and template['execution_status'] == 'unexecuted', 'Invalid DE study template')
        for f in fields:
            check(f in template, 'Missing DE scientific field: ' + f)
        for case in template['fault_matrix']:
            check({'case_id', 'failure_boundary', 'observable_effect', 'expected_recovery', 'actual_recovery', 'evidence', 'execution_status', 'verdict'} <= set(case), 'Incomplete DE fault-record template')

    baseline = json.loads((root / 'domains' / DOMAIN / 'baseline-skill-records.json').read_text(encoding='utf-8'))
    all_entries = {e['name']: e for e in catalog['skills']}
    check(len(baseline) == 387, 'Previous DE baseline coverage mismatch')
    for name, record in baseline.items():
        check(entry_matches(root, all_entries, name, record), 'Unauthorized previous skill change: ' + name)
    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(n in route for n in names), 'Central router missing DE workflows')
    return {
        'passed': not errors,
        'de_categories': 10,
        'de_skills': len(entries),
        'historical_skill_revisions_verified': len(baseline),
        'source_collections': len(sources),
        'source_sections': len(sections),
        'provenance_refs_checked': refs_checked,
        'errors': errors,
        'scope': 'Structure, provenance-only compliance, and prior-entry compatibility; no production, distributed or twenty-tool integration certification.',
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['passed'] else 1)
