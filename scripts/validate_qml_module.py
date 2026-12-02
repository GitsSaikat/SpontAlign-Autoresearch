#!/usr/bin/env python3
"""Validate QML provenance-only references, routing, and scientific workflow structure."""
from pathlib import Path
import json, re, sys
from provenance_check import check_no_third_party_mirrors, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    module = json.loads((root / 'domains/quantum-machine-learning/module.json').read_text(encoding='utf-8'))
    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = [e for e in catalog['skills'] if e.get('domain') == 'quantum-machine-learning']
    check(len(module['categories']) == 7 and len(entries) == 35, 'Expected seven categories and 35 QML skills')
    check(module['entry_skill'] == 'sa-qml-lead-discovery', 'Missing discovery entry point')
    names = {e['name'] for e in entries}
    registered = {name for cat in module['categories'] for name in cat['skills']}
    check(names == registered, 'Module/catalog skill mismatch')
    for cat in module['categories']:
        check(len(cat['skills']) == 5, 'Expected five skills in ' + cat['path'])

    source_dir = root / 'sources/quantum-machine-learning'
    check_no_third_party_mirrors(root, source_dir, check)
    sources = json.loads((source_dir / 'manifest.json').read_text(encoding='utf-8'))['sources']
    source_map = {s['file']: s for s in sources}
    check(set(source_map) == {'pennylane.txt', 'mitiq.txt', 'qiskit_aer.txt'}, 'QML provenance manifest collections missing')
    index = json.loads((source_dir / 'section-index.json').read_text(encoding='utf-8'))['sections']
    ids = {s['id']: s for s in index}
    check(len(ids) == len(index), 'Duplicate source section IDs')

    refs_checked = 0
    for e in entries:
        folder = root / e['path']
        text = (folder / 'SKILL.md').read_text(encoding='utf-8')
        check('qml-scientific-contract.md' in text, 'Missing QML scientific contract: ' + e['name'])
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 5, 'Incomplete scientific procedure: ' + e['name'])
        snippets = json.loads((folder / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check(e['source_ids'] == [s['id'] for s in snippets], 'Source routing mismatch: ' + e['name'])
        check(bool(snippets), 'Missing source support: ' + e['name'])
        for s in snippets:
            check(s['id'] in ids, 'Unindexed source: ' + s['id'])
            check(s['source_sha256'] == source_map[s['file']]['sha256'], 'Source fingerprint mismatch')
            a = s.get('excerpt_start_line', s['start_line'])
            b = s['excerpt_end_line']
            check(s['start_line'] <= a <= b <= s['end_line'], 'Invalid excerpt range: ' + s['id'])
            check_provenance_snippet(s, check, s['id'])
            refs_checked += 1
        template = json.loads((folder / 'templates/study-record.json').read_text(encoding='utf-8'))
        check(template['skill'] == e['name'] and template['claim_status'] == 'unassessed', 'Invalid protocol template: ' + e['name'])
        for field in ['competing_explanations', 'predictions', 'classical_controls', 'independent_unit', 'stopping_rules', 'evidence']:
            check(field in template, 'Missing scientific protocol field: ' + field)
        contract = (folder / 'references/qml-scientific-contract.md').read_text(encoding='utf-8')
        check('Supported procedure selection' in contract, 'Missing documented-operation selection: ' + e['name'])

    route = (root / '000-autoresearch-skill/sa-lead-research/references/skill-routing.md').read_text(encoding='utf-8')
    check(all(name in route for name in names), 'Original router cannot find QML skills')
    return {
        'passed': not errors,
        'qml_categories': 7,
        'qml_skills': len(entries),
        'source_collections': len(sources),
        'source_sections': len(index),
        'provenance_refs_checked': refs_checked,
        'errors': errors,
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['passed'] else 1)
