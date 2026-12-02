#!/usr/bin/env python3
"""Record local release hashes after reviewing edits; not an authenticity signature."""
from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parents[1]
files = {
    p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
    for p in sorted(root.rglob('*'))
    if p.is_file()
    and '.git' not in p.parts
    and '__pycache__' not in p.parts
    and p.name not in {'integrity.json', '.spontalign-link-updates.json'}
}
(root / 'integrity.json').write_text(
    json.dumps({'schema_version': 1, 'algorithm': 'sha256', 'files': files}, indent=2) + '\n',
    encoding='utf-8',
)
print('Recorded', len(files), 'release files')
