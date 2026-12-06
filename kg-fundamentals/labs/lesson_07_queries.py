"""Write four read-only Cypher queries. Replace one None at a time; leave the runner below alone."""
import argparse
import json

from lab_support import checkpoints, dataset_files, practice_driver
from lesson_03_reader import read

PROJECT_NAME = 'Fix-It Clinic'
# Worked example: $project is the caller's input; AS project names the output column.
# Limit domain nodes to :LabEntity so the matches exclude your hand-built Lesson 02 graph.
SAMPLE_QUERY = 'MATCH (project_node:LabEntity:Project {name: $project}) RETURN project_node.name AS project'

# TODO 1: input $project (project name). Find Person nodes connected by VOLUNTEERS_AT
# to that Project. Return one row per DISTINCT volunteer name, in a column named person.
# Example input: {'project': 'Fix-It Clinic'}
# Expected rows (either order): [{'person': 'Jon Bell'}, {'person': 'Maya Chen'}]
# Input {'project': 'Unknown project'} -> [] (no rows).
PEOPLE = """
MATCH (p:LabEntity:Person)-[:VOLUNTEERS_AT]->(:LabEntity:Project {name:$project})
RETURN DISTINCT p.name AS person
"""

# TODO 2: input $project. Follow the project's outgoing MEETS_AT relationship to a Place.
# Return its name in a column named venue.
# Example input: {'project': 'Fix-It Clinic'}
# Expected rows: [{'venue': 'Pier Hall'}]
PLACE = """
MATCH (:LabEntity:Project {name:$project})-[:MEETS_AT]->(p:LabEntity:Place)
RETURN p.name as venue
"""

# TODO 3: input $project. Match the same people as TODO 1, but count DISTINCT people
# instead of listing their names.
# Example input: {'project': 'Fix-It Clinic'}
# Expected rows: [{'people': 2}]  (one row containing a number, not two name rows)
COUNT = """
MATCH (p:LabEntity:Person)-[:VOLUNTEERS_AT]->(:LabEntity:Project {name:$project})
RETURN count(DISTINCT p) AS people
"""

# TODO 4: input $person (volunteer name). Match Person -> VOLUNTEERS_AT -> Project and
# Organization -> RUNS -> that SAME Project. Return the project and organization names
# AS project and operator. Give each relationship a name so you can read its .fact key.

# Match a LabEvidence node for EACH relationship: evidence.fact must equal relationship.fact.
# Return the two evidence nodes AS volunteer_evidence and operator_evidence, respectively.
# Each row now answers 'who runs this person's project?' AND cites a source for both steps.

# Example input: {'person': 'Jon Bell'} on the completed PDF dataset.
# Let volunteer_note be the LabEvidence node for "Jon Bell joined the Fix-It Clinic team as a volunteer."
# (clinic-update.pdf, page:1). The RUNS fact has two evidence nodes: announcement_note
# (clinic-announcement.txt, line:3) and update_note (clinic-update.pdf, page:1).
# Expected rows (either order; the note names stand for whole nodes, not strings):
# [{'project': 'Fix-It Clinic', 'operator': 'Harbor Library',
#   'volunteer_evidence': volunteer_note, 'operator_evidence': announcement_note},
#  {'project': 'Fix-It Clinic', 'operator': 'Harbor Library',
#   'volunteer_evidence': volunteer_note, 'operator_evidence': update_note}]
CITED_PATH = """
MATCH (pe:LabEntity:Person {name: $person})-[v:VOLUNTEERS_AT]->(p:LabEntity:Project)
MATCH (o:LabEntity:Organization)-[r:RUNS]->(p)
MATCH (lab:LabEvidence) WHERE lab.fact = v.fact
MATCH (lab2:LabEvidence) WHERE lab2.fact = r.fact
RETURN p.name AS project, o.name AS operator, lab AS volunteer_evidence, lab2 AS operator_evidence
"""


def query(session, cypher, **parameters):
    return session.execute_read(lambda transaction: transaction.run(cypher, **parameters).data())


def prompt():
    """Use SAMPLE_QUERY as a parameter example; write your own match in PEOPLE."""
    print('Example:', SAMPLE_QUERY, '\nParameters:', {'project': PROJECT_NAME})
    if PEOPLE is None:
        raise NotImplementedError('PEOPLE: replace None with the query described in TODO 1')
    assert '$project' in PEOPLE, 'Bind the caller’s project instead of hard-coding it.'


def inspect(session):
    def check_people():
        """Find both volunteers exactly once and no volunteers for an unknown project."""
        rows = query(session, PEOPLE, project=PROJECT_NAME)
        assert sorted(row['person'] for row in rows) == ['Jon Bell', 'Maya Chen'], rows
        assert query(session, PEOPLE, project='Unknown project') == []
        print(rows)

    def check_venue():
        """Return the current venue, not the proposed future venue."""
        if PLACE is None:
            raise NotImplementedError('PLACE: return the place name as venue')
        rows = query(session, PLACE, project=PROJECT_NAME)
        assert rows == [{'venue': 'Pier Hall'}], rows

    def check_count():
        """Count people rather than quotes or source lines."""
        if COUNT is None:
            raise NotImplementedError('COUNT: return the number of distinct volunteers as people')
        rows = query(session, COUNT, project=PROJECT_NAME)
        assert rows == [{'people': 2}], rows

    def check_cited_path():
        """Check Jon's project and operator, then look up each returned quote in the original document."""
        if CITED_PATH is None:
            raise NotImplementedError('CITED_PATH: return the two names and both evidence nodes')
        rows = query(session, CITED_PATH, person='Jon Bell')
        assert rows, 'No path for Jon. Check each relationship separately and inspect the saved predictions.'
        source_paths = set(dataset_files('clinic') + dataset_files('pdf'))
        source_texts = {chunk.id: chunk.text for path in source_paths for chunk in read(path)}
        expected_facts = {'volunteer_evidence': ['Jon Bell', 'VOLUNTEERS_AT', PROJECT_NAME],
                          'operator_evidence': ['Harbor Library', 'RUNS', PROJECT_NAME]}
        for row in rows:
            assert (row['project'], row['operator']) == (PROJECT_NAME, 'Harbor Library'), row
            for column, expected_fact in expected_facts.items():
                evidence = row[column]
                print(f"{column}: {evidence['doc']} [{evidence['locator']}]: {evidence['quote']}")
                assert json.loads(evidence['fact']) == expected_fact, 'Evidence belongs to a different relationship.'
                source_text = source_texts[evidence['doc'], evidence['locator']]
                assert evidence['quote'] and evidence['quote'] in source_text, evidence
        print('Read each cited excerpt: does it support the relationship it is attached to?')

    checkpoints(prompt, check_people, check_venue, check_count, check_cited_path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', action='store_true', help='Run against your local practice graph')
    if parser.parse_args().db:
        with practice_driver() as driver, driver.session(database='neo4j', default_access_mode='READ') as session:
            inspect(session)
    else:
        checkpoints(prompt)
