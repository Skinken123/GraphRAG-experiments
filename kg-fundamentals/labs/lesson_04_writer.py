"""Validate one proposed fact, then save it and its source in Neo4j."""
import argparse
import json
from dataclasses import replace
from typing import LiteralString
from pathlib import Path
from neo4j import ManagedTransaction

from lab_support import Candidate, Chunk, Mention, checkpoints, dataset_files, practice_driver, unpack

# predicate (relationship name) -> (required subject type, required object type)
SCHEMA = {'RUNS': ('Organization', 'Project'), 'VOLUNTEERS_AT': ('Person', 'Project'),
          'MEETS_AT': ('Project', 'Place')}


def rejection(mention: Mention) -> str | None:
    """Return None if the claim passes every check; otherwise return a reason string."""
    claim = mention.claim

    fields = ("subject_type", "subject", "predicate", "object_type", "object", "quote")
    for field in fields:
        value = getattr(claim, field)

        if not isinstance(value, str) or not value.strip():
            return f"Invalid candidate field: {field}"
    
    try:
        expected_subject_object = SCHEMA[claim.predicate]
    except KeyError:
        return "Unknown predicate"
    
    if (claim.subject_type, claim.object_type) != expected_subject_object:
        return "Invalid subject -> object combination"
    
    if claim.quote not in mention.source.text:
        return "Quote not found in source chunk text"

    return None



def parameters(mention: Mention) -> dict:
    """Build the dictionary of values that store() will bind to Cypher's $parameters."""
    claim = mention.claim
    fact_key = json.dumps(mention.fact, ensure_ascii=False)  # subject name, predicate, object name
    values = dict(subject_id=f'{claim.subject_type}:{claim.subject}',
                  object_id=f'{claim.object_type}:{claim.object}',
                  subject_name=claim.subject, object_name=claim.object, fact_key=fact_key,
                  document_name=mention.source.doc, locator=mention.source.locator, quote=claim.quote)

    data = [fact_key, mention.source.doc, mention.source.locator, claim.quote]
    values["evidence_id"] = json.dumps(data)
    return values


def store(transaction: ManagedTransaction, mention: Mention):
    """Save ONE validated mention using the supplied transaction. Return nothing."""
    claim = mention.claim
    subject_type, object_type = SCHEMA[claim.predicate]
    # Double curly braces = put actual curly braces not substitute for a variable
    # $subject_id and $subject_name are Cypher query parameters 
    # the query is executed with a transaction that provides parameters to Neo4j and Neo4j 
    # binds the parameters to their corresponding values during execution rather than 
    # performing textual string replacement.
    query: LiteralString = f'''
        MERGE (subject:LabEntity:{subject_type} {{id: $subject_id}}) SET subject.name = $subject_name
        MERGE (object:LabEntity:{object_type} {{id: $object_id}}) SET object.name = $object_name
        MERGE (subject)-[r:{claim.predicate}]->(object) SET r.fact = $fact_key
        MERGE (node:LabEvidence {{id: $evidence_id}}) 
        SET node.fact = $fact_key, node.doc = $document_name, node.locator = $locator, node.quote = $quote
    '''

        # TODO 3a: repeat the line above for the object node. Use {object_type}, $object_id, $object_name.
        # TODO 3b: MERGE a relationship of type {claim.predicate} FROM subject TO object.
        # Give the relationship a variable name, then SET its fact property to $fact_key.

        # TODO 3c: MERGE a LabEvidence node by id = $evidence_id. SET its fact, doc, locator,
        # and quote properties from $fact_key, $document_name, $locator, and $quote.

    # Keep labels/types in the f-string (already validated); keep all data in $parameters.
    # In the Python source, use double braces around Cypher property maps, as above.

    transaction.run(query, parameters(mention)).consume()


# Provided loader and checkpoints. You only edit the three functions above.
def load(session, mentions):
    for label in ('LabEntity', 'LabEvidence'):
        session.run(f'CREATE CONSTRAINT IF NOT EXISTS FOR (node:{label}) REQUIRE node.id IS UNIQUE').consume()
    for mention in mentions:
        if reason := rejection(mention):
            print('Rejected:', reason)
        else:
            session.execute_write(store, mention)


sample_quote = 'Hilltop Library runs Map Night.'
first_mention = Mention(Chunk('demo.txt', 'line:1', sample_quote),
                        Candidate('Organization', 'Hilltop Library', 'RUNS', 'Project', 'Map Night', sample_quote))
second_mention = replace(first_mention, source=replace(first_mention.source, locator='line:4'))
unquoted_claim = replace(first_mention, claim=replace(first_mention.claim, quote='No such quote'))


def check_validation():
    """Accept the sample claim; explain why each altered claim is invalid."""
    print('Source text:', first_mention.source.text, '\nClaim:', first_mention.claim)
    assert rejection(first_mention) is None, 'A valid mention should return None.'
    for change in [dict(subject_type='Project'), dict(subject=' '), dict(predicate='LENDS'), dict(quote=42)]:
        altered_claim = replace(first_mention.claim, **change)
        reason = rejection(replace(first_mention, claim=altered_claim))
        assert isinstance(reason, str) and reason.strip(), f'Expected a reason for {change!r}'
    assert rejection(unquoted_claim), 'The quote is absent from the source.'


def check_keys():
    """Check that two lines support one fact but have separate evidence IDs."""
    first_values, second_values = parameters(first_mention), parameters(second_mention)
    for values in (first_values, second_values):
        if 'evidence_id' not in values:
            raise NotImplementedError("parameters: add the 'evidence_id' entry to values")
        assert json.loads(values['evidence_id']) == [values[key] for key in ('fact_key', 'document_name', 'locator', 'quote')]
    assert first_values['fact_key'] == second_values['fact_key']
    assert first_values['evidence_id'] != second_values['evidence_id']


def check_database():
    """After each load, expect one RUNS relationship and two source lines."""
    with practice_driver() as driver, driver.session(database='neo4j') as session:
        for load_number in (1, 2):
            load(session, [first_mention, second_mention, unquoted_claim])
            row = session.run('''MATCH (:LabEntity:Organization {name:'Hilltop Library'})
                -[relationship:RUNS]->(:LabEntity:Project {name:'Map Night'})
                MATCH (evidence:LabEvidence {fact:relationship.fact})
                RETURN count(DISTINCT relationship) AS relationships, collect(evidence.locator) AS locators''').single()
            assert row['relationships'] == 1 and sorted(row['locators']) == ['line:1', 'line:4'], row
            print(f'Load {load_number}:', row.data())


def replay(preview_path):
    """Reload a Lesson 05 preview twice; reject stale sources and check for duplicates."""
    from lesson_03_reader import read
    report = json.loads(preview_path.read_text(encoding='utf-8'))
    sources = {chunk.id: chunk for path in dataset_files(report['dataset']) for chunk in read(path)}
    mentions = [unpack(row) for row in report['accepted']]
    for mention in mentions:
        if sources.get(mention.source.id) != mention.source or rejection(mention):
            raise ValueError(f'Stale or invalid preview at {mention.source.id}; regenerate it.')
    if not mentions:
        raise ValueError('Preview contains no accepted mentions; revisit Lesson 05.')
    with practice_driver() as driver, driver.session(database='neo4j') as session:
        counts = []
        for load_number in (1, 2):
            load(session, mentions)
            counts.append(tuple(session.run(query).single()[0] for query in (
                'MATCH (:LabEntity)-[relationship]->(:LabEntity) RETURN count(relationship)',
                'MATCH (evidence:LabEvidence) RETURN count(evidence)')))
            print(f'Load {load_number} (relationships, evidence):', counts[-1])
        assert counts[0] == counts[1], f'Replay changed totals: {counts}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', action='store_true', help='Allow practice database writes')
    parser.add_argument('--preview', type=Path, help='Load a reviewed Lesson 05 JSON instead of demo data')
    options = parser.parse_args()
    if options.preview and not options.db:
        parser.error('--preview requires --db')
    if options.preview:
        replay(options.preview)
    elif options.db:
        checkpoints(check_validation, check_keys, check_database)
    else:
        checkpoints(check_validation, check_keys)
        print('After both pass: implement store, start your practice DB, rerun with --db.')
