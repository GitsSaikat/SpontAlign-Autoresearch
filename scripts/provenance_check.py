"""Shared helpers for provenance-only public-distribution compliance checks."""
from pathlib import Path

KEEP_AUTHORED_TXT = {
    'sources/journal-writing/user-ground-rules.txt',
    'sources/peer-review/simulation-protocol.txt',
}


def check_no_third_party_mirrors(root: Path, src_dir: Path, check):
    """Verify a domain's sources/ folder contains only provenance metadata/authored files, not mirrored third-party archives or docs."""
    check(not (src_dir / 'originals').exists(), f'Third-party mirror directory present: {src_dir.relative_to(root).as_posix()}/originals')
    for p in sorted(src_dir.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        check(not p.name.startswith('.'), f'Stray hidden file present: {rel}')
        check(p.suffix != '.zip' and not p.name.endswith('.tar.gz'), f'Third-party or backup archive present: {rel}')
        if p.suffix == '.txt':
            check(rel in KEEP_AUTHORED_TXT, f'Third-party scraped TXT or compendium present: {rel}')


def check_provenance_snippet(snippet: dict, check, label: str = ''):
    """Verify a source-excerpts.json entry carries provenance metadata without verbatim third-party text."""
    tag = label or snippet.get('id', '?')
    check('excerpt' not in snippet, f'Verbatim third-party excerpt present: {tag}')
    check(snippet.get('content_status') == 'external_reference_only', f'Missing external_reference_only status: {tag}')


def check_provenance_definition(defn: dict, check, label: str = ''):
    """Verify a documented-definitions.json entry carries provenance metadata without verbatim third-party text."""
    tag = label or defn.get('source_id', '?')
    check('text' not in defn, f'Verbatim third-party definition text present: {tag}')
    check(defn.get('content_status') == 'external_reference_only', f'Missing external_reference_only status: {tag}')
