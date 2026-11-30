"""Mission: one arrow, two receipts. Default run is offline; --db opts into writes."""
import json
import argparse
from pathlib import Path
from dataclasses import replace

from lab_support import Candidate, Chunk, Mention, checkpoints, practice_driver, dataset_files, unpack

SCHEMA = {'RUNS': ('Organization', 'Project'), 'VOLUNTEERS_AT': ('Person', 'Project'),
          'MEETS_AT': ('Project', 'Place')}


def rejection(m: Mention) -> str | None:
    c = m.claim
    # TODO 1: reject empty/non-string fields, unknown predicate, wrong endpoint types,
    # and quotes not in m.source.text. Return a short reason, or None if valid.
    raise NotImplementedError('rejection: check schema, direction and literal quote')


def parameters(m: Mention):
    c = m.claim
    fact = json.dumps(m.fact, ensure_ascii=False)
    # TODO 2: add eid = JSON of [fact, doc, locator, quote]. Two receipts for
    # the same arrow must share fact but have different evidence IDs.
    return dict(sid=f'{c.subject_type}:{c.subject}', oid=f'{c.object_type}:{c.object}',
                subject=c.subject, object=c.object, fact=fact, doc=m.source.doc,
                locator=m.source.locator, quote=c.quote)


def store(tx, m: Mention):
    """Called ONLY after validation. A tx is one open database transaction."""
    c = m.claim
    subject_type, object_type = SCHEMA[c.predicate]
    query = f'''
        MERGE (s:LabEntity:{subject_type} {{id: $sid}}) SET s.name = $subject
        // TODO 3a: do the same for (o) using object_type, $oid and $object.
        // TODO 3b: MERGE the directed arrow of type {c.predicate}; SET r.fact = $fact.
        // TODO 3c: MERGE (e:LabEvidence) by $eid. SET fact, doc, locator and quote.
    '''
    # Double braces inside f-strings give Cypher a literal property map.
    # Remove the stop below after completing the three lines above.
    raise NotImplementedError('store: finish the MERGE statement')
    tx.run(query, parameters(m)).consume()


def load(session, mentions):
    for label in ('LabEntity', 'LabEvidence'):
        session.run(f'CREATE CONSTRAINT IF NOT EXISTS FOR (n:{label}) REQUIRE n.id IS UNIQUE').consume()
    for m in mentions:
        if reason := rejection(m):
            print('Rejected:', reason)
        else:
            session.execute_write(store, m)  # commit fact and evidence together


quote = 'Hilltop Library runs Map Night.'
example = Mention(Chunk('demo.txt', 'line:1', quote),
                  Candidate('Organization', 'Hilltop Library', 'RUNS', 'Project', 'Map Night', quote))
other = replace(example, source=replace(example.source, locator='line:4'))
invalid = replace(example, claim=replace(example.claim, quote='No such quote'))


def check_validation():
    """Reject a wrong direction, empty name, invented predicate and invented quote."""
    print('Sample input:', example)
    assert rejection(example) is None
    for change in [dict(subject_type='Project'), dict(subject=' '), dict(predicate='LENDS')]:
        assert rejection(replace(example, claim=replace(example.claim, **change)))
    assert rejection(invalid)
    # Swap just the subject NAME. Can quote matching catch that mistake?


def check_keys():
    """Same assertion, different source line: predict which key changes."""
    a, b = parameters(example), parameters(other)
    if 'eid' not in a:
        raise NotImplementedError('parameters: add the evidence id as eid')
    assert a['fact'] == b['fact'] and a['eid'] != b['eid']
    assert a == parameters(example)


def check_database():
    """Load two receipts for one arrow, then replay them on your practice DB."""
    with practice_driver() as driver, driver.session(database='neo4j') as session:
        for _ in range(2):
            load(session, [example, other, invalid])
            row = session.run('''MATCH (:LabEntity:Organization {name:'Hilltop Library'})
                -[r:RUNS]->(:LabEntity:Project {name:'Map Night'})
                MATCH (e:LabEvidence {fact:r.fact})
                RETURN count(DISTINCT r) AS arrows, collect(e.locator) AS places''').single()
            assert row['arrows'] == 1 and sorted(row['places']) == ['line:1', 'line:4'], row
            print('Map Night:', row.data())


def replay(path):
    """Load a reviewed Lesson 05 preview; confirm its source addresses still resolve."""
    from lesson_03_reader import read
    report = json.loads(path.read_text(encoding='utf-8'))
    sources = {c.id: c for p in dataset_files(report['dataset']) for c in read(p)}
    mentions = [unpack(row) for row in report['accepted']]
    for m in mentions:
        if sources.get(m.source.id) != m.source or rejection(m):
            raise ValueError(f'Stale or invalid preview at {m.source.id}; regenerate it.')
    if not mentions:
        raise ValueError('Preview contains no accepted mentions; revisit Lesson 05.')
    with practice_driver() as driver, driver.session(database='neo4j') as session:
        counts = []
        for _ in range(2):
            load(session, mentions)
            counts.append(tuple(session.run(q).single()[0] for q in (
                'MATCH (:LabEntity)-[r]->(:LabEntity) RETURN count(r)',
                'MATCH (e:LabEvidence) RETURN count(e)')))
        assert counts[0] == counts[1], f'Replay changed totals: {counts}'
        print('Arrow and evidence totals after each load:', counts)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', action='store_true', help='Allow practice database writes')
    parser.add_argument('--preview', type=Path, help='Load a reviewed Lesson 05 JSON instead of demo data')
    args = parser.parse_args()
    if args.preview and not args.db:
        parser.error('--preview requires --db')
    if args.preview:
        replay(args.preview)
    elif args.db:
        checkpoints(check_validation, check_keys, check_database)
    else:
        checkpoints(check_validation, check_keys)
        print('After both pass: implement store, start your practice DB, rerun with --db.')
