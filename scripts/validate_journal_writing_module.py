#!/usr/bin/env python3
"""Check journal workflow gates, provenance-only references, and selector compatibility."""
from pathlib import Path
import hashlib, json, sys
from revision_records import document_matches
from provenance_check import check_no_third_party_mirrors, check_provenance_definition, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()


def validate(root=ROOT):
    errors = []

    def check(ok, message):
        if not ok:
            errors.append(message)

    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    entries = {e['name']: e for e in cat['skills']}
    module = json.loads((root / 'domains/journal-writing/module.json').read_text(encoding='utf-8'))
    src = root / 'sources/journal-writing'
    check_no_third_party_mirrors(root, src, check)
    m = json.loads((src / 'module-manifest.json').read_text(encoding='utf-8'))
    check(module['version'] == '1.0.0' and tuple(map(int, cat['version'].split('.'))) >= tuple(map(int, module['version'].split('.'))), 'Release version mismatch')
    check(module['skills'] == 15 and len(module['categories']) == 1 and module['categories'][0]['name'] == '174-journal-manuscript-writing', 'Category identity mismatch')
    # Verify authored user-ground-rules.txt remains unchanged; third-party publisher guides are omitted.
    rules = src / 'user-ground-rules.txt'
    check(rules.is_file() and sha(rules.read_bytes()) == m['files']['user-ground-rules.txt']['sha256'], 'Authored user-ground-rules.txt changed')
    check(m['target_journal'] is None, 'Example journal was made a default')
    sections = json.loads((src / 'task-section-index.json').read_text(encoding='utf-8'))['sections']
    index = {q['id']: q for q in sections}
    check(len(index) == 3, 'Source inventory mismatch')

    new = [e for e in cat['skills'] if e['origin'] == 'journal-new']
    names = [n for c in module['categories'] for n in c['skills']]
    check(len(new) == 15 and set(names) == {e['name'] for e in new}, 'Skill inventory mismatch')
    contract = (root / 'docs/JOURNAL_MANUSCRIPT_CONTRACT.md').read_text(encoding='utf-8')
    checked = 0
    required = ['word_or_page_limits', 'abstract_length_and_format', 'keyword_count', 'section_structure', 'reference_style', 'figure_rules', 'table_rules', 'data_code_availability', 'funding', 'competing_interests', 'author_contributions', 'ethics_consent', 'highlights', 'graphical_abstract', 'anonymization', 'assistance_disclosure', 'declaration_placement']
    for n in names:
        e = entries[n]
        d = root / e['path']
        s = (d / 'SKILL.md').read_text(encoding='utf-8')
        check('Which journal are you targeting?' in s, 'Missing journal question: ' + n)
        check('begin journal-specific drafting after identity and applicable requirements are established' in s, 'Missing journal gate: ' + n)
        check('methods, experiments, numbers and conclusions' in s, 'Missing invariant: ' + n)
        check((d / 'references/journal-contract.md').read_text(encoding='utf-8') == contract, 'Editorial contract diverged: ' + n)
        profile = json.loads((d / 'templates/journal-profile.json').read_text(encoding='utf-8'))
        check(not profile['journal']['verified'] and not profile['journal']['name'], 'Template falsely verified')
        check(set(profile['requirements']) == set(required), 'Incomplete journal profile')
        check(all(q['status'] == 'unassessed' for q in profile['requirements'].values()), 'Template claims checked rules')
        style = json.loads((d / 'templates/style-card.json').read_text(encoding='utf-8'))
        check(not style['papers'] and style['official_rules_kept_separate'], 'Style observations fabricated')
        excerpts = json.loads((d / 'references/source-excerpts.json').read_text(encoding='utf-8'))['excerpts']
        check([q['id'] for q in excerpts] == e['source_ids'], 'Source routing mismatch')
        use = json.loads((d / 'references/source-use.json').read_text(encoding='utf-8'))['sources']
        check([q['source_id'] for q in use] == e['source_ids'], 'Source-use mismatch')
        defs = json.loads((d / 'references/documented-definitions.json').read_text(encoding='utf-8'))['definitions']
        check([q['source_id'] for q in defs] == ['journal-writing:1'], 'Publisher context used as universal rules')
        check_provenance_definition(defs[0], check, f'{n}:journal-writing:1')
        for q in excerpts:
            base = index[q['id']]
            check(all(q[k] == v for k, v in base.items()), 'Changed source identity')
            check_provenance_snippet(q, check, f'{n}:{q["id"]}')
            checked += 1

    baseline = json.loads((root / 'domains/journal-writing/baseline-skill-records.json').read_text(encoding='utf-8'))
    check(len(baseline) == 984, 'Historical inventory changed')
    for n, v in baseline.items():
        e = entries.get(n)
        check(e and e['path'] == v['path'] and e['aliases'] == v['aliases'], 'Selector changed: ' + n)
        if e:
            check(document_matches(root, e['path'] + '/SKILL.md', v['sha256']), 'Unrecorded prior edit: ' + n)
    return dict(
        passed=not errors,
        new_skills=15,
        updated_skills=len(module['updated_skills']),
        new_categories=1,
        prior_selectors_verified=len(baseline),
        provenance_refs_checked=checked,
        errors=errors,
        scope='Editorial workflow integrity, provenance-only compliance, and selector compatibility. Named-journal policy and manuscript checks occur when a concrete manuscript task is performed.',
    )


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(not result['passed'])
