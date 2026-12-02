"""Validate explicitly authorized edits against preserved historical records."""
import hashlib,json
from functools import lru_cache

@lru_cache(maxsize=None)
def _revision_context(root):
    catalog=json.loads((root/'catalog.json').read_text())
    categories=tuple(catalog['categories'])
    records={}
    for name in ['documentation-review','ml-gpu','agent-security','journal-writing','peer-review','photonics']:
        path=root/'domains'/name/'revisions.json'
        if path.exists():records[name]=json.loads(path.read_text())['files']
    return categories,records

def document_matches(root, relative, expected):
    live_relative=relative
    historical_relative=relative
    categories,records=_revision_context(root)
    for new_category in categories:
        number=int(new_category.split('-',1)[0])
        suffix=new_category.split('-',1)[1]
        old_category='0-'+suffix if number==0 else f'{number:02d}-{suffix}'
        if relative.startswith(old_category+'/'):
            live_relative=relative.replace(old_category,new_category,1)
            break
        if relative.startswith(new_category+'/'):
            historical_relative=relative.replace(new_category,old_category,1)
            break
    actual=hashlib.sha256((root/live_relative).read_bytes()).hexdigest()
    if actual==expected:return True
    current=expected
    keys=(historical_relative,relative,live_relative)
    for ledger in records.values():
        record=next((ledger.get(key) for key in keys if ledger.get(key)),None)
        if record and record['after_sha256']==actual:return True
    changed=True
    while changed:
        changed=False
        for ledger in records.values():
            record=next((ledger.get(key) for key in keys if ledger.get(key)),None)
            if record and record['before_sha256']==current:
                current=record['after_sha256'];changed=True;break
    return current==actual

def entry_matches(root, entries, name, record):
    ledger=json.loads((root/'domains/authorized-revisions.json').read_text())
    catalog=json.loads((root/'catalog.json').read_text())
    categories=catalog['categories']
    def canonical(value):
        if not isinstance(value,str):
            return value
        for category in categories:
            number=int(category.split('-',1)[0])
            suffix=category.split('-',1)[1]
            old_category='0-'+suffix if number==0 else f'{number:02d}-{suffix}'
            if value==old_category or value.startswith(old_category+'/'):
                return value.replace(old_category,category,1)
        return value
    def canonical_aliases(values):
        return sorted(canonical(value) for value in values)
    item=next((x for x in ledger['skills'] if x['before']['name']==name),None)
    if item is None:return False
    before=item['before'];after=item['after'];e=entries.get(after['name'])
    if isinstance(record,str):
        if before['sha256']!=record:return False
    else:
        after_category=after['path'].rsplit('/',1)[0]
        allowed_paths={canonical(before['path']),canonical(after['path']),
                       canonical(before['path']+'/'+before['name']),
                       canonical(after_category+'/'+before['name'])}
        recorded_aliases=set(canonical_aliases(record['aliases']))
        allowed_aliases=set(canonical_aliases(after['aliases']))
        if (canonical(record['path']) not in allowed_paths
                or not recorded_aliases <= allowed_aliases
                or before['sha256']!=record['sha256']):return False
    return bool(e and e['path']==after['path'] and e['aliases']==after['aliases'] and document_matches(root,e['path']+'/SKILL.md',after['sha256']))
