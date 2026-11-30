"""Read-only query notebook. Replace one None with a Cypher string at a time."""
import argparse
import json

from lab_support import checkpoints, dataset_files, practice_driver
from lesson_03_reader import read

PROJECT = 'Fix-It Clinic'
# Worked example: this query won't include your hand-created Lesson 02 nodes.
SAMPLE = 'MATCH (p:LabEntity:Project {name: $project}) RETURN p.name AS project'

# TODO 1: follow VOLUNTEERS_AT into the project named $project. Return DISTINCT name AS person.
PEOPLE = None
# TODO 2: from the same project, follow MEETS_AT. Return the place's name AS venue.
PLACE = None
# TODO 3: count DISTINCT volunteers on $project. Return the integer AS people.
COUNT = None
# TODO 4: from $person traverse VOLUNTEERS_AT then RUNS (which way?). Return
# project and operator names AS project, operator. For each edge match a LabEvidence
# node by its fact property. Return those two nodes AS first, second, in path order.
CITED_PATH = None


def query(session, cypher, **params):
    # Only run queries YOU wrote. Parameters are values, not parts of the query text.
    return session.execute_read(lambda tx: tx.run(cypher, **params).data())


def prompt():
    """Predict who you'll find; replace PEOPLE near the top of this file."""
    print('Example:', SAMPLE, '\nParameters:', {'project': PROJECT})
    if PEOPLE is None:
        raise NotImplementedError('PEOPLE: write the volunteer query using $project')
    assert '$project' in PEOPLE, 'Bind the caller’s project instead of hard-coding it.'


def inspect(session):
    def people():
        """Get the two volunteers once each; a missing project has no known answer."""
        rows = query(session, PEOPLE, project=PROJECT)
        assert sorted(r['person'] for r in rows) == ['Jon Bell', 'Maya Chen'], rows
        assert query(session, PEOPLE, project='Unknown project') == []
        print(rows)

    def place():
        """Find today's venue, not the proposed one."""
        if PLACE is None:
            raise NotImplementedError('PLACE: return the current venue')
        rows = query(session, PLACE, project=PROJECT)
        assert rows == [{'venue': 'Pier Hall'}], rows

    def count():
        """Two volunteer names must mean two people, even with seven receipts."""
        if COUNT is None:
            raise NotImplementedError('COUNT: return a distinct headcount')
        rows = query(session, COUNT, project=PROJECT)
        assert rows == [{'people': 2}], rows

    def path():
        """Show Jon's project, its operator and a receipt for EACH arrow."""
        if CITED_PATH is None:
            raise NotImplementedError('CITED_PATH: join both hops to their evidence')
        rows = query(session, CITED_PATH, person='Jon Bell')
        assert rows, 'Check each hop separately. Did your extractor find Jon?'
        sources = {c.id: c.text for f in set(dataset_files('clinic') + dataset_files('pdf')) for c in read(f)}
        for r in rows:
            assert (r['project'], r['operator']) == (PROJECT, 'Harbor Library'), r
            for column, fact in [('first', ['Jon Bell', 'VOLUNTEERS_AT', PROJECT]),
                                 ('second', ['Harbor Library', 'RUNS', PROJECT])]:
                e = r[column]
                print(f"{column}: {e['doc']} [{e['locator']}]: {e['quote']}")
                assert json.loads(e['fact']) == fact, 'Receipt belongs to a different arrow'
                assert e['quote'] and e['quote'] in sources[e['doc'], e['locator']], e
        print('Open each cited source. Does the excerpt support that hop?')

    checkpoints(prompt, people, place, count, path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', action='store_true', help='Run against your local practice graph')
    if parser.parse_args().db:
        with practice_driver() as driver, driver.session(database='neo4j', default_access_mode='READ') as session:
            inspect(session)
    else:
        checkpoints(prompt)
