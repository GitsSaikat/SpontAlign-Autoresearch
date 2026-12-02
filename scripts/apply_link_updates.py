#!/usr/bin/env python3
"""Fold agent-recorded source-link replacements back into skill reference records.

Agents record moved or missing upstream links in `.spontalign-link-updates.json`
(see "Source links" in docs/RESEARCH_CONTRACT.md). This maintainer tool validates
those entries and annotates every matching record inside the skill bundles with
`current_url`, `url_status`, `url_checked_at`, `url_update_method` and
`url_update_evidence`. The original `url`, source hashes and line extents are never
changed, so provenance stays intact and validators keep matching source indexes.

Usage:
  python3 scripts/apply_link_updates.py UPDATES.json [UPDATES.json ...] [--check] [--dry-run]

If any entry is invalid, unmatched or (with --check) unreachable, nothing is written.
After a successful run, execute `python3 scripts/update_integrity.py` and
`npm run validate`.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, re, sys, urllib.error, urllib.request

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = 'domains/link-updates.json'
LOCAL_FILE = '.spontalign-link-updates.json'
STATUSES = {'moved', 'archived', 'unavailable'}
METHODS = {'redirect', 'same-host', 'upstream-repo', 'docs-search', 'archive'}
URL_KEYS = ('url', 'source_url', 'requested_url', 'resolved_url', 'final_url', 'repository')
ENTRY_KEYS = ('original_url', 'current_url', 'status', 'method', 'evidence', 'checked_at', 'skill', 'source_id')


def is_http(value):
    return isinstance(value, str) and re.fullmatch(r'https?://\S+', value) is not None


def is_date(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def entry_errors(entry):
    """Return schema problems for one link-update entry (empty list when valid)."""
    if not isinstance(entry, dict):
        return ['entry is not an object']
    problems = []
    status = entry.get('status')
    current = entry.get('current_url')
    if not is_http(entry.get('original_url')):
        problems.append('original_url must be an http(s) URL')
    if status not in STATUSES:
        problems.append('status must be one of ' + ', '.join(sorted(STATUSES)))
    if status == 'unavailable':
        if current is not None:
            problems.append('current_url must be null when status is unavailable')
        if 'method' in entry and entry['method'] not in METHODS:
            problems.append('method must be one of ' + ', '.join(sorted(METHODS)))
    else:
        if not is_http(current):
            problems.append('current_url must be an http(s) URL')
        elif current == entry.get('original_url'):
            problems.append('current_url must differ from original_url')
        if entry.get('method') not in METHODS:
            problems.append('method must be one of ' + ', '.join(sorted(METHODS)))
    if not isinstance(entry.get('evidence'), str) or not entry['evidence'].strip():
        problems.append('evidence must be a non-empty string')
    if not is_date(entry.get('checked_at')):
        problems.append('checked_at must be an ISO date (YYYY-MM-DD)')
    return problems


def record_annotation_errors(record):
    """Return problems with link annotations on one reference record (empty list when valid)."""
    if not isinstance(record, dict) or not ({'current_url', 'url_status'} & set(record)):
        return []
    problems = []
    status = record.get('url_status')
    if not any(is_http(record.get(k)) for k in URL_KEYS):
        problems.append('annotated record lost its original URL')
    if status not in STATUSES:
        problems.append('url_status must be one of ' + ', '.join(sorted(STATUSES)))
    if status == 'unavailable' and 'current_url' in record:
        problems.append('unavailable record must not carry current_url')
    if status in {'moved', 'archived'} and not is_http(record.get('current_url')):
        problems.append('moved or archived record needs an http(s) current_url')
    if not is_date(record.get('url_checked_at')):
        problems.append('url_checked_at must be an ISO date')
    return problems


def load_entries(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, dict) or data.get('schema_version') != 1 or not isinstance(data.get('updates'), list):
        raise ValueError(f'{path}: expected {{"schema_version": 1, "updates": [...]}}')
    return data['updates']


def merge_entries(entries):
    """Keep one entry per original_url: the newest checked_at, later input winning ties."""
    merged = {}
    for entry in entries:
        key = entry['original_url']
        if key not in merged or entry['checked_at'] >= merged[key]['checked_at']:
            merged[key] = entry
    return merged


def json_style(raw, data):
    """Return ensure_ascii setting that reproduces the file byte-for-byte, or None."""
    for ascii_only in (False, True):
        if json.dumps(data, indent=2, ensure_ascii=ascii_only) + '\n' == raw:
            return ascii_only
    return None


def annotate(node, updates, hits):
    """Annotate dicts whose URL field matches an update; return True when anything changed."""
    changed = False
    if isinstance(node, dict):
        original = next((node[k] for k in URL_KEYS if isinstance(node.get(k), str) and node[k] in updates), None)
        if original is not None:
            entry = updates[original]
            hits[original] = hits.get(original, 0) + 1
            if node.get('url_checked_at', '') <= entry['checked_at']:
                before = dict(node)
                if entry['status'] == 'unavailable':
                    node.pop('current_url', None)
                else:
                    node['current_url'] = entry['current_url']
                node['url_status'] = entry['status']
                node['url_checked_at'] = entry['checked_at']
                if entry.get('method'):
                    node['url_update_method'] = entry['method']
                else:
                    node.pop('url_update_method', None)
                node['url_update_evidence'] = entry['evidence'].strip()
                changed = node != before
        for value in node.values():
            changed = annotate(value, updates, hits) or changed
    elif isinstance(node, list):
        for value in node:
            changed = annotate(value, updates, hits) or changed
    return changed


def reachable(url, timeout=20):
    """Return (ok, detail) for an HTTP(S) URL, following redirects."""
    headers = {'User-Agent': 'spontalign-link-check/1.0'}
    last = ''
    for method in ('HEAD', 'GET'):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method=method, headers=headers), timeout=timeout) as response:
                return response.status < 400, f'{method} {response.status} {response.geturl()}'
        except urllib.error.HTTPError as error:
            last = f'{method} {error.code}'
            if error.code not in {403, 405, 501}:
                return False, last
        except (urllib.error.URLError, OSError, ValueError) as error:
            return False, f'{method} {error}'
    return False, last


def apply_updates(root, entries, check=False, dry_run=False, today=None, checker=reachable):
    """Validate entries and annotate matching skill records under root. Returns a report dict."""
    root = Path(root)
    today = today or datetime.date.today().isoformat()
    report = {'errors': [], 'records_updated': 0, 'files_changed': [], 'markdown_only': [], 'applied': []}
    for index, entry in enumerate(entries):
        for problem in entry_errors(entry):
            report['errors'].append(f'entry {index}: {problem}')
    if report['errors']:
        return report
    updates = merge_entries(entries)
    if check:
        for original, entry in updates.items():
            if entry['status'] != 'unavailable':
                ok, detail = checker(entry['current_url'])
                if not ok:
                    report['errors'].append(f'unreachable current_url for {original}: {detail}')
    if report['errors']:
        return report

    catalog = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    hits, pending, markdown = {}, {}, {}
    for skill in catalog['skills']:
        folder = root / skill['path']
        refs = folder / 'references'
        changed_names = set()
        documents = {}
        for path in sorted(refs.glob('*.json')):
            raw = path.read_text(encoding='utf-8')
            data = json.loads(raw)
            if annotate(data, updates, hits):
                style = json_style(raw, json.loads(raw))
                if style is None:
                    report['errors'].append(f'cannot preserve formatting: {path.relative_to(root).as_posix()}')
                    continue
                documents[path] = (data, style)
                changed_names.add(path.name)
        if changed_names and (refs / 'source-use.json').is_file():
            use_path = refs / 'source-use.json'
            if use_path in documents:
                use_data, use_style = documents[use_path]
            else:
                raw = use_path.read_text(encoding='utf-8')
                use_data, use_style = json.loads(raw), json_style(raw, json.loads(raw))
            touched = False
            for source in use_data.get('sources', []):
                resource = source.get('resource')
                target = refs / resource if resource else None
                if target in documents and 'sha256' in source:
                    data, style = documents[target]
                    digest = hashlib.sha256((json.dumps(data, indent=2, ensure_ascii=style) + '\n').encode('utf-8')).hexdigest()
                    if source['sha256'] != digest:
                        source['sha256'] = digest
                        touched = True
            if touched:
                if use_style is None:
                    report['errors'].append(f'cannot preserve formatting: {use_path.relative_to(root).as_posix()}')
                else:
                    documents[use_path] = (use_data, use_style)
        pending.update(documents)
        for path in sorted(folder.rglob('*.md')):
            text = path.read_text(encoding='utf-8')
            for original in updates:
                if original in text:
                    markdown.setdefault(original, []).append(path.relative_to(root).as_posix())

    for original in updates:
        if original not in hits:
            if original in markdown:
                report['markdown_only'].append({'original_url': original, 'files': markdown[original]})
            else:
                report['errors'].append(f'original_url not found in any skill bundle: {original}')
    if report['errors']:
        return report

    report['records_updated'] = sum(hits.values())
    report['files_changed'] = sorted(p.relative_to(root).as_posix() for p in pending)
    registry_path = root / REGISTRY
    registry = json.loads(registry_path.read_text(encoding='utf-8')) if registry_path.exists() else {'schema_version': 1, 'updates': []}
    existing = {e['original_url']: e for e in registry['updates']}
    for original, entry in updates.items():
        previous = existing.get(original)
        if previous and previous['checked_at'] > entry['checked_at']:
            continue
        record = {k: entry[k] for k in ENTRY_KEYS if k in entry}
        record['records_updated'] = hits.get(original, 0)
        if original in markdown:
            record['markdown_mentions'] = markdown[original]
        record['applied_at'] = today
        existing[original] = record
        report['applied'].append(original)
    registry['updates'] = [existing[k] for k in sorted(existing)]
    if not dry_run:
        for path, (data, style) in pending.items():
            path.write_bytes((json.dumps(data, indent=2, ensure_ascii=style) + '\n').encode('utf-8'))
        registry_path.parent.mkdir(parents=True, exist_ok=True)
        registry_path.write_bytes((json.dumps(registry, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('files', nargs='+', help=f'{LOCAL_FILE} files collected from agents')
    parser.add_argument('--check', action='store_true', help='require every current_url to answer with HTTP < 400')
    parser.add_argument('--dry-run', action='store_true', help='report changes without writing')
    parser.add_argument('--root', default=str(ROOT), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    entries = []
    for name in args.files:
        try:
            entries.extend(load_entries(name))
        except (OSError, ValueError) as error:
            print(f'error: {error}', file=sys.stderr)
            return 1
    report = apply_updates(args.root, entries, check=args.check, dry_run=args.dry_run)
    print(json.dumps(report, indent=2))
    if report['errors']:
        print('No files were written.', file=sys.stderr)
        return 1
    if not args.dry_run:
        print('Next: python3 scripts/update_integrity.py && npm run validate', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
