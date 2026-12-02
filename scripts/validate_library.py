#!/usr/bin/env python3
"""Dependency-free structural and public-distribution compliance validator. Does not validate scientific outcomes."""
from pathlib import Path
import collections, hashlib, json, re, sys
from provenance_check import KEEP_AUTHORED_TXT
from apply_link_updates import LOCAL_FILE, REGISTRY, entry_errors, record_annotation_errors

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    revisions = json.loads((root / 'domains/authorized-revisions.json').read_text(encoding='utf-8'))
    errors = []

    def check(condition, message):
        if not condition:
            errors.append(message)

    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    migration = json.loads((root / 'migration.json').read_text(encoding='utf-8'))
    contract = (root / 'docs/RESEARCH_CONTRACT.md').read_bytes()
    registry_path = root / REGISTRY
    check(registry_path.is_file(), f'Missing link-update registry: {REGISTRY}')
    if registry_path.is_file():
        registry = json.loads(registry_path.read_text(encoding='utf-8'))
        check(registry.get('schema_version') == 1 and isinstance(registry.get('updates'), list), f'Malformed link-update registry: {REGISTRY}')
        seen_links = set()
        for item in registry.get('updates', []):
            for problem in entry_errors(item):
                errors.append(f'Invalid link-update registry entry: {problem}')
            original = item.get('original_url') if isinstance(item, dict) else None
            check(original not in seen_links, f'Duplicate link-update registry entry: {original}')
            seen_links.add(original)
    entries = catalog['skills']
    categories = catalog['categories']
    release = json.loads((root / 'domains/release-counts.json').read_text(encoding='utf-8'))
    check(len(categories) == release['categories'], 'Release category count mismatch')
    check(len(entries) == release['skills'], 'Release skill count mismatch')
    check(len(release['baseline_categories']) == 23 and categories[:23] == release['baseline_categories'], 'Original categories changed')
    check(len({e['name'] for e in entries}) == len(entries), 'Duplicate skill names')
    check(len({e['path'] for e in entries}) == len(entries), 'Duplicate skill paths')
    check(set(categories) == {p.name for p in root.iterdir() if p.is_dir() and re.match(r'^\d+-', p.name)}, 'Category directories differ')
    check({p.relative_to(root).as_posix() for p in root.rglob('SKILL.md')} == {e['path'] + '/SKILL.md' for e in entries}, 'Unregistered or missing skills')

    aliases = {}
    counts = collections.Counter()
    origin = collections.Counter()
    for e in entries:
        name = e['name']
        folder = root / e['path']
        file = folder / 'SKILL.md'
        counts[e['category']] += 1
        origin[e['origin']] += 1
        check(bool(re.fullmatch(r'sa-[a-z0-9]+(?:-[a-z0-9]+)*', name)) and len(name) <= 64, f'Invalid name: {name}')
        check(folder.name == name and folder.parent.name == e['category'], f'Path/name mismatch: {name}')
        if not file.exists():
            continue
        text = file.read_text(encoding='utf-8')
        pieces = text.split('---', 2)
        check(text.startswith('---\n') and len(pieces) == 3, f'Missing frontmatter: {name}')
        try:
            meta = dict(line.split(':', 1) for line in pieces[1].strip().splitlines())
            check(set(meta) == {'name', 'description'}, f'Unexpected frontmatter fields: {name}')
            check(meta['name'].strip() == name, f'Frontmatter name mismatch: {name}')
            check(json.loads(meta['description'].strip()) == e['description'], f'Description mismatch: {name}')
        except (ValueError, KeyError):
            errors.append(f'Malformed frontmatter: {name}')
        check(len(text.splitlines()) < 500, f'Entry too long: {name}')
        for heading in ['Inputs and scope', 'Workflow', 'Checks and failure handling', 'Deliverable', 'Resources']:
            check('## ' + heading in text, f'Missing {heading}: {name}')
        check(len(re.findall(r'^\d+\. ', text, re.M)) >= 4, f'Insufficient workflow: {name}')
        check((folder / 'references/research-contract.md').is_file(), f'Missing bundled contract: {name}')
        if (folder / 'references/research-contract.md').is_file():
            check((folder / 'references/research-contract.md').read_bytes() == contract, f'Bundled contract differs from docs/RESEARCH_CONTRACT.md: {name}')
        for ref in sorted((folder / 'references').glob('*.json')):
            stack = [json.loads(ref.read_text(encoding='utf-8'))]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    for problem in record_annotation_errors(node):
                        errors.append(f'Invalid link annotation: {ref.relative_to(root).as_posix()}: {problem}')
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
        ui = folder / 'agents/openai.yaml'
        check(ui.exists(), f'Missing UI metadata: {name}')
        if ui.exists():
            try:
                fields = dict((k.strip(), json.loads(v.strip())) for k, v in (line.split(':', 1) for line in ui.read_text(encoding='utf-8').splitlines()[1:]))
                check(fields['display_name'] == e['title'], f'UI title mismatch: {name}')
                check(25 <= len(fields['short_description']) <= 64, f'Invalid UI description length: {name}')
                check('$' + name in fields['default_prompt'], f'UI prompt missing public name: {name}')
            except (KeyError, ValueError):
                errors.append(f'Malformed UI metadata: {name}')
        for target in re.findall(r'\]\(([^)\n]+)\)', text):
            if re.match(r'^[a-zA-Z][\w+.-]*:|^#', target):
                continue
            resolved = (folder / target.split('#')[0]).resolve()
            check(resolved == folder.resolve() or folder.resolve() in resolved.parents, f'Non-self-contained entry resource: {name}: {target}')
            check(resolved.exists(), f'Missing entry resource: {name}: {target}')
        for alias in [name, e['path'], *e['aliases']]:
            check(alias not in aliases or aliases[alias] == name, f'Ambiguous alias: {alias}')
            aliases[alias] = name
        if e['origin'] == 'rewritten':
            check((folder / 'references/seed-guide.md').is_file(), f'Missing inherited guide: {name}')

    check(origin == release['origins'], 'Incorrect origin counts')
    for c in release['baseline_categories']:
        check(sum(e['origin'] == 'new' and e['category'] == c for e in entries) == 2, f'Expected two additions in {c}')
    check(len(migration['mappings']) == 98, 'Expected 98 migration mappings')
    for m in migration['mappings']:
        check(aliases.get(m['old_name']) == m['new_name'], f'Old name unresolved: {m["old_name"]}')
        check(aliases.get(m['old_path']) == m['new_name'], f'Old path unresolved: {m["old_path"]}')

    audit = json.loads((root / 'docs/source-audit.json').read_text(encoding='utf-8'))
    check(len(audit) == 98, 'Source audit incomplete')
    for m in migration['mappings']:
        old = next((x for x in audit if x['path'] == m['old_path'] + '/SKILL.md'), None)
        new = next((x for x in entries if x['name'] == m['new_name']), None)
        check(old and new and old['sha256'] == new['source_sha256'], f'Source provenance mismatch: {m["new_name"]}')
        if old and new and 'code_block_sha256' in old:
            guide = (root / new['path'] / 'references/seed-guide.md').read_text(encoding='utf-8')
            blocks = [hashlib.sha256(b.encode()).hexdigest() for b in re.findall(r'```[^\n]*\n.*?\n```[^\n]*', guide, re.S)]
            resource = (root / new['path'] / 'references/seed-guide.md').relative_to(root).as_posix()
            revision = revisions['resources'].get(resource)
            if revision:
                check(revision['original_code_block_sha256'] == old['code_block_sha256'] and hashlib.sha256(guide.encode()).hexdigest() == revision['after_sha256'], f'Unrecorded reference revision: {m["new_name"]}')
            else:
                check(blocks == old['code_block_sha256'], f'Inherited reference changed: {m["new_name"]}')

    # Validate standalone component manifest
    comp_path = root / 'components.json'
    check(comp_path.is_file(), 'Missing components.json')
    if comp_path.is_file():
        comp_data = json.loads(comp_path.read_text(encoding='utf-8'))
        check(comp_data.get('schema_version') == 1 and comp_data.get('total_skills') == len(entries), 'Component manifest skill count mismatch')
        comp_total = 0
        for c in comp_data.get('components', []):
            comp_total += c['skill_count']
            check((root / c['entry_path']).is_file(), f'Missing component entry_path: {c["id"]}')
            check((root / c['guide']).is_file(), f'Missing component guide: {c["id"]}')
            check((root / c['contract']).is_file(), f'Missing component contract: {c["id"]}')
        check(comp_total == len(entries), 'Component partition total mismatch')

    market = json.loads((root / '.claude-plugin/marketplace.json').read_text(encoding='utf-8'))
    check(len(market['plugins']) == len(categories), 'Marketplace category count mismatch')
    check(collections.Counter(p for plugin in market['plugins'] for p in plugin['skills']) == collections.Counter('./' + e['path'] for e in entries), 'Marketplace skill mismatch')
    index = (root / 'docs/SKILL_INDEX.md').read_text(encoding='utf-8')
    for e in entries:
        check(f'[{e["name"]}]' in index, f'Missing skill index entry: {e["name"]}')
    for p in [root / 'package.json', root / 'packages/spontalign-autoresearch/package.json']:
        data = json.loads(p.read_text(encoding='utf-8'))
        check(data['version'] == catalog['version'] and data['license'] == 'MIT', f'Package metadata mismatch: {p}')

    # Public-distribution compliance: ensure no verbatim third-party mirrors/archives/excerpts remain.
    sources_dir = root / 'sources'
    if sources_dir.exists():
        for p in sorted(sources_dir.rglob('*')):
            rel = p.relative_to(root).as_posix()
            if p.is_dir() and p.name == 'originals':
                errors.append(f'Third-party mirror directory present: {rel}')
            elif p.is_file():
                if p.name.startswith('.'):
                    errors.append(f'Stray hidden file under sources/: {rel}')
                if p.suffix == '.zip' or p.name.endswith('.tar.gz'):
                    errors.append(f'Third-party or backup archive under sources/: {rel}')
                if p.suffix == '.txt' and rel not in KEEP_AUTHORED_TXT:
                    errors.append(f'Third-party scraped TXT or compendium under sources/: {rel}')
    for p in sorted(root.rglob('*')):
        if not p.is_file() or '.git' in p.parts:
            continue
        if p.suffix.lower() in {'.pdf', '.sty', '.bst'}:
            errors.append(f'Third-party PDF or LaTeX style file present: {p.relative_to(root).as_posix()}')
    for p in sorted(root.rglob('*source-excerpts.json')):
        if p.relative_to(root).parts[0] == 'sources':
            continue
        data = json.loads(p.read_text(encoding='utf-8'))
        if any(isinstance(x, dict) and 'excerpt' in x for x in data.get('excerpts', [])):
            errors.append(f'Verbatim third-party excerpt present: {p.relative_to(root).as_posix()}')
    for p in sorted(root.rglob('*documented-definitions.json')):
        if p.relative_to(root).parts[0] == 'sources':
            continue
        data = json.loads(p.read_text(encoding='utf-8'))
        if any(isinstance(x, dict) and 'text' in x for x in data.get('definitions', [])):
            errors.append(f'Verbatim third-party definition text present: {p.relative_to(root).as_posix()}')
    for p in sorted(root.rglob('*source-attribution*.json')):
        if p.relative_to(root).parts[0] == 'sources':
            continue
        data = json.loads(p.read_text(encoding='utf-8'))
        has_pm_text = any(
            isinstance(info, dict) and 'text' in info
            for entries in (data.get('source_pins') or {}).values()
            if isinstance(entries, list)
            for entry in entries
            if isinstance(entry, dict) and isinstance(entry.get('package_metadata'), dict)
            for info in entry['package_metadata'].values()
        )
        if has_pm_text:
            errors.append(f'Verbatim third-party package_metadata text present: {p.relative_to(root).as_posix()}')
    for p in sorted((root / 'domains').rglob('*.txt')):
        txt = p.read_text(encoding='utf-8', errors='ignore')
        if 'originals/' in txt and 'SOURCE ' in txt and 'SHA256:' in txt:
            errors.append(f'Raw third-party source dump present: {p.relative_to(root).as_posix()}')

    # Check local Markdown file links
    for p in root.rglob('*.md'):
        content = re.sub(r'```.*?```', '', p.read_text(encoding='utf-8'), flags=re.S)
        for target in re.findall(r'\]\(([^)\n]+)\)', content):
            if re.match(r'^(?:[a-zA-Z][\w+.-]*:|#|/)', target):
                continue
            if re.search(r'\s', target):
                continue
            target = target.split('#')[0].split(' "')[0]
            check(not target or (p.parent / target).exists(), f'Broken Markdown link: {p.relative_to(root).as_posix()}: {target}')

    integrity_path = root / 'integrity.json'
    if integrity_path.exists():
        integrity = json.loads(integrity_path.read_text(encoding='utf-8'))
        actual = {
            p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*')
            if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name not in {'integrity.json', LOCAL_FILE}
        }
        missing = sorted(set(integrity['files']) - set(actual))
        extra = sorted(set(actual) - set(integrity['files']))
        changed = sorted(k for k in set(actual) & set(integrity['files']) if actual[k] != integrity['files'][k])
        if missing or extra or changed:
            details = []
            if missing:
                details.append('missing=' + ','.join(missing[:10]))
            if extra:
                details.append('extra=' + ','.join(extra[:10]))
            if changed:
                details.append('changed=' + ','.join(changed[:10]))
            errors.append('Release file integrity mismatch: ' + '; '.join(details))
    else:
        errors.append('Missing integrity.json')

    return {
        'passed': not errors,
        'skills': len(entries),
        'categories': len(categories),
        'rewritten': origin['rewritten'],
        'added': sum(v for k, v in origin.items() if k != 'rewritten'),
        'qml_skills': origin['qml-new'],
        'qec_skills': origin['qec-new'],
        'qkd_skills': origin['qkd-new'],
        'qha_skills': origin['qha-new'],
        'cc_skills': origin['cc-new'],
        'mlt_skills': origin['mlt-new'],
        'de_skills': origin['de-new'],
        'ss_skills': origin['ss-new'],
        'dgv_skills': origin['dgv-new'],
        'econ_skills': origin['econ-new'],
        'fin_skills': origin['fin-new'],
        'phy_skills': origin['phy-new'],
        'bio_skills': origin['bio-new'],
        'chem_skills': origin['chem-new'],
        'ml_gpu_skills': origin['mlgpu-new'],
        'agent_security_skills': origin['agentsec-new'],
        'journal_writing_skills': origin['journal-new'],
        'peer_review_skills': origin['peerreview-new'],
        'photonics_skills': origin['poem-new'],
        'aliases': len(aliases),
        'errors': errors,
        'scope': 'Structural, provenance-only public-distribution compliance, resource, and integrity validation; not execution of domain frameworks.',
    }


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['passed'] else 1)
