"""Compare extracted facts and their source citations with your hand-checked answers."""
import argparse
import json
from pathlib import Path

from lab_support import FIXTURES, checkpoints, unpack, Mention


def score(predicted: set, expected: set) -> dict:
    """Return a dictionary with five keys. Do not print or change the input sets."""
    # TODO 1: 'correct' = items in both sets; 'extra' = predicted only; 'missing' = expected only.
    # 'precision' = number correct / number predicted. 'recall' = number correct / number expected.
    # If a denominator is zero, return None for THAT fraction. Keep the three sets in the result.
    # Each call compares just ONE kind of item (facts OR citations), not whole JSON reports.

    # Example input:  score(predicted={'Maya', 'Eli'}, expected={'Maya', 'Jon', 'Leila'})
    # Expected return (one dict): {'correct': {'Maya'}, 'extra': {'Eli'}, 'missing': {'Jon', 'Leila'},'precision': 1/2, 'recall': 1/3}
    # Empty-input example: score(set(), {'Jon'}) 
    # returns {'correct': set(), 'extra': set(),'missing': {'Jon'}, 'precision': None, 'recall': 0.0}.

    correct = predicted.intersection(expected)
    extra = predicted.difference(expected)
    missing = expected.difference(predicted)

    if predicted == set():
        precision = None
    else:
        precision = len(correct)/len(predicted)

    if expected == set():
        recall = None
    else:
        recall = len(correct)/len(expected)

    return_dict = {"correct": correct, "extra": extra, "missing": missing, "precision": precision, "recall": recall}
    return return_dict


def keys(mentions: set[Mention]):
    """Return two sets: unique facts, then unique citations supporting those facts."""
    facts, citations = set(), set()
    for mention in mentions: 
        # citation: (mention.fact, source filename, source locator, exact quote), 
        # fact: ('Hilltop Library', 'RUNS', 'Map Night')

        # Example input: keys([first_mention, first_mention, second_mention]) from Lesson 04's demo.
        # Both mention the fact = ('Hilltop Library', 'RUNS', 'Map Night') with the same
        # quote = 'Hilltop Library runs Map Night.' but on lines 1 and 4 of demo.txt.

        # Expected return (a tuple of two sets):
        # ({fact}, {(fact, 'demo.txt', 'line:1', quote), (fact, 'demo.txt', 'line:4', quote)})
        facts.add(mention.fact)
        citations.add((mention.fact, mention.source.doc, mention.source.locator, mention.claim.quote))

    return facts, citations


def annotations(dataset):
    """Build the expected facts and citations from your notes, independent of any predictions."""
    # TODO 3: edit the lists only. One row = one line of text that supports a fact.
    # Each row holds (subject name, predicate, object name, text filename, 1-based line number).
    # If another line says the same thing, add another row with the SAME fact and its own location.
    # Example input: annotations('clinic') when your list contains ONLY these two annotations:
    #   ('Harbor Library', 'RUNS', 'Fix-It Clinic', 'clinic-announcement.txt', 3)
    #   ('Harbor Library', 'RUNS', 'Fix-It Clinic', 'clinic-update.txt', 3)
    # Expected return, writing fact = ('Harbor Library', 'RUNS', 'Fix-It Clinic') for short:
    # ({fact}, {(fact, 'clinic-announcement.txt', 'line:3', 'Harbor Library runs the Fix-It Clinic.'),
    #           (fact, 'clinic-update.txt', 'line:3', 'The Fix-It Clinic is operated by Harbor Library.')})
    # Your finished list will include the other clinic facts too.
    clinic_rows = [
        ('Harbor Library', 'RUNS', 'Fix-It Clinic', 'clinic-announcement.txt', 3),
    ]
    garden_rows = []  # fill after you've finished tuning the extractor on the clinic documents
    rows = garden_rows if dataset == 'garden' else clinic_rows
    if rows is clinic_rows and len(rows) == 1:
        raise NotImplementedError('annotations: add the remaining clinic source lines from your notes')
    if not rows:
        raise NotImplementedError(f'annotations: add the expected source lines for {dataset}')
    # Provided: translate your line references into the same keys that keys() returns.
    facts, citations = set(), set()
    for subject_name, predicate, object_name, document_name, line_number in rows:
        quote = (FIXTURES / document_name).read_text(encoding='utf-8').splitlines()[line_number - 1]
        locator = f'line:{line_number}'
        if dataset == 'pdf' and document_name == 'clinic-update.txt':
            document_name, locator = 'clinic-update.pdf', 'page:1'
        fact = subject_name, predicate, object_name
        facts.add(fact)
        citations.add((fact, document_name, locator, quote))
    return facts, citations


def check_score():
    """Check both the individual items and the two fractions, including empty inputs."""
    predicted, expected = set('abc'), set('abde')
    print('Predicted:', sorted(predicted), 'expected:', sorted(expected))
    assert score(predicted, expected) == dict(correct=set('ab'), extra={'c'}, missing=set('de'),
                                              precision=2/3, recall=1/2)
    assert score(set(), {'a'})['precision'] is None and score(set(), {'a'})['recall'] == 0
    assert score({'a'}, set())['precision'] == 0 and score({'a'}, set())['recall'] is None


def check_citations():
    """A repeated mention counts once. An extra source line changes citation precision only."""
    from lesson_04_writer import first_mention, second_mention
    predicted_facts, predicted_citations = keys([first_mention, first_mention, second_mention])
    expected_facts, expected_citations = keys([first_mention])
    assert len(predicted_facts) == 1 and len(predicted_citations) == 2
    assert score(predicted_facts, expected_facts)['precision'] == 1
    assert score(predicted_citations, expected_citations)['precision'] == 0.5


def compare(report_paths):
    dataset = None
    for path in report_paths:
        report = json.loads(path.read_text(encoding='utf-8'))
        if dataset and dataset != report['dataset']:
            raise ValueError('Compare tracks on the same dataset; score a PDF substitution separately.')
        dataset = report['dataset']
        predicted_sets = keys(unpack(row) for row in report['accepted'])
        expected_sets = annotations(dataset)
        print(f"\n{path.name}: model={report['model']}, {report['seconds']:.2f}s, "
              f"{len(report['calls'])} calls, {len(report['rejected'])} rejections")
        for category, predicted, expected in zip(('facts', 'citations'), predicted_sets, expected_sets):
            result = score(predicted, expected)
            print(category, 'precision:', result['precision'], 'recall:', result['recall'])
            print('  extra:', sorted(result['extra']), '\n  missing:', sorted(result['missing']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports', type=Path, nargs='*')
    options = parser.parse_args()
    if options.reports:
        def check_reports():
            """Compare the saved predictions with your hand annotations."""
            compare(options.reports)
        checkpoints(check_score, check_citations, check_reports)
    else:
        checkpoints(check_score, check_citations)
