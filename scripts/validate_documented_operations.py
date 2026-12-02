#!/usr/bin/env python3
"""Validate positive operation scopes and provenance-only external source references across all skills."""
from pathlib import Path
import collections, hashlib, json, sys
from provenance_check import check_provenance_definition, check_provenance_snippet

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()


def validate(root=ROOT):
    errors = []
    roles = collections.Counter()
    units = 0

    def check(ok, msg):
        if not ok:
            errors.append(msg)

    cat = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    for e in cat['skills']:
        d = root / e['path']
        scope = d / 'references/documented-scope.md'
        inv = d / 'references/source-use.json'
        check(scope.is_file() and inv.is_file(), 'Missing documented scope: ' + e['name'])
        if not inv.exists():
            continue
        data = json.loads(inv.read_text(encoding='utf-8'))
        check(data['skill'] == e['name'], 'Scope identity changed: ' + e['name'])
        snippets_path = d / 'references/source-excerpts.json'
        excerpts = {}
        if snippets_path.exists():
            snip_doc = json.loads(snippets_path.read_text(encoding='utf-8'))
            check(snip_doc.get('distribution_mode') == 'provenance_reference_only', 'Non-provenance source-excerpts: ' + e['name'])
            for q in snip_doc['excerpts']:
                check_provenance_snippet(q, check, f'{e["name"]}:{q["id"]}')
                excerpts[q['id']] = q
        check({q['source_id'] for q in data['sources'] if 'source_id' in q} == set(excerpts), 'Source-use route mismatch: ' + e['name'])

        definitions_path = d / 'references/documented-definitions.json'
        bundled = {}
        if definitions_path.exists():
            def_doc = json.loads(definitions_path.read_text(encoding='utf-8'))
            check(def_doc.get('distribution_mode') == 'provenance_reference_only', 'Non-provenance documented-definitions: ' + e['name'])
            for q in def_doc['definitions']:
                check_provenance_definition(q, check, f'{e["name"]}:{q["source_id"]}')
                bundled[q['source_id']] = q

        active = set()
        for q in data['sources']:
            check(q['role'] in ['defined_operation', 'definition', 'context', 'provenance'], 'Invalid source role: ' + e['name'])
            roles[q['role']] += 1
            if 'resource' in q:
                check(sha((d / 'references' / q['resource']).read_bytes()) == q['sha256'], 'Changed context resource: ' + e['name'])
                continue
            original = excerpts[q['source_id']]
            for k in ['source_sha256', 'start_line', 'end_line']:
                if k in q and k in original:
                    check(q[k] == original[k], f'Changed source extent: {e["name"]}:{q["source_id"]}')
            if q['role'] in ['defined_operation', 'definition']:
                active.add(q['source_id'])
                b = bundled.get(q['source_id'])
                check(bool(b), f'Missing provenance definition pointer: {e["name"]}:{q["source_id"]}')
                if b:
                    units += 1
        check(set(bundled) == active, 'Active definition route mismatch: ' + e['name'])

    return {
        'passed': not errors,
        'skills_reviewed': len(cat['skills']),
        'provenance_definition_pointers': units,
        'roles': dict(roles),
        'errors': errors,
        'scope': 'Positive operation scopes and provenance-only upstream reference integrity across all skills; no third-party documentation text redistributed.',
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(not result['passed'])
