#!/usr/bin/env python3
"""Tiny isolated SQLite replay/crash reference. Not a distributed integration test."""
import json,sqlite3

def connect():
    c=sqlite3.connect(':memory:')
    c.executescript('CREATE TABLE checkpoint(id INTEGER PRIMARY KEY, seq INTEGER NOT NULL); INSERT INTO checkpoint VALUES(1,0); CREATE TABLE ledger(seq INTEGER PRIMARY KEY, entity TEXT NOT NULL, revision INTEGER NOT NULL, payload TEXT NOT NULL); CREATE TABLE versions(entity TEXT NOT NULL, revision INTEGER NOT NULL, payload TEXT NOT NULL, PRIMARY KEY(entity,revision)); CREATE TABLE current(entity TEXT PRIMARY KEY, revision INTEGER NOT NULL, payload TEXT NOT NULL);')
    return c

def apply_batch(c,events,fail_at=None):
    if fail_at not in (None,'after_write','after_commit'):raise ValueError('unsupported failure point')
    previous=0
    with c:
        cursor=c.execute('SELECT seq FROM checkpoint WHERE id=1').fetchone()[0]
        for e in events:
            seq=e.get('seq');revision=e.get('revision');entity=e.get('entity');payload=e.get('payload')
            if type(seq) is not int or type(revision) is not int or seq<=0 or revision<=0 or not isinstance(entity,str) or not entity or not isinstance(payload,str):raise ValueError('events need positive integer seq/revision, nonempty entity string and payload string')
            if seq<=previous:raise ValueError('batch must be strictly source-sequence ordered')
            previous=seq
            old=c.execute('SELECT entity,revision,payload FROM ledger WHERE seq=?',(seq,)).fetchone()
            if old is not None:
                if old!=(entity,revision,payload):raise ValueError('conflicting source-sequence identity')
                continue
            if seq!=cursor+1:raise ValueError('source-sequence gap; refusing to advance')
            known=c.execute('SELECT payload FROM versions WHERE entity=? AND revision=?',(entity,revision)).fetchone()
            if known is not None and known[0]!=payload:raise ValueError('conflicting entity revision')
            c.execute('INSERT OR IGNORE INTO versions VALUES(?,?,?)',(entity,revision,payload))
            c.execute('INSERT INTO ledger VALUES(?,?,?,?)',(seq,entity,revision,payload))
            c.execute('INSERT INTO current VALUES(?,?,?) ON CONFLICT(entity) DO UPDATE SET revision=excluded.revision,payload=excluded.payload WHERE excluded.revision>current.revision',(entity,revision,payload))
            cursor=seq
        if fail_at=='after_write':raise RuntimeError('injected before checkpoint/commit')
        c.execute('UPDATE checkpoint SET seq=? WHERE id=1',(cursor,))
    if fail_at=='after_commit':raise RuntimeError('injected acknowledgment loss after durable commit')

def state(c):
    return dict(checkpoint=c.execute('SELECT seq FROM checkpoint WHERE id=1').fetchone()[0],rows=c.execute('SELECT entity,revision,payload FROM current ORDER BY entity').fetchall(),ledger_rows=c.execute('SELECT COUNT(*) FROM ledger').fetchone()[0])

def demo():
    events=[dict(seq=1,entity='a',revision=1,payload='old'),dict(seq=2,entity='a',revision=2,payload='new'),dict(seq=3,entity='b',revision=1,payload='value')]
    c=connect()
    try:apply_batch(c,events,fail_at='after_write')
    except RuntimeError:pass
    assert state(c)==dict(checkpoint=0,rows=[],ledger_rows=0)
    try:apply_batch(c,events,fail_at='after_commit')
    except RuntimeError:pass
    committed=state(c);apply_batch(c,events);assert state(c)==committed
    print(json.dumps(dict(evidence='executed tiny single-database reference',state=state(c),rollback_and_replay_checks='passed',limits='One SQLite transaction over a complete ordered synthetic log; no external source, Kafka, object storage, lateness or distributed guarantee.'),indent=2));c.close()
if __name__=='__main__':demo()
