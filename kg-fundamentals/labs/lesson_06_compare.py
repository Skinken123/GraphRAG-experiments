"""Mission: catch a pipeline that finds the right fact with the wrong receipt."""
import argparse
import json
from pathlib import Path

from lab_support import FIXTURES, checkpoints, unpack


def score(predicted: set, expected: set) -> dict:
    # TODO 1: use set operations. Return tp, extra, missing (sets), precision and
    # recall (numbers). A zero denominator means None, not a perfect score.
    raise NotImplementedError('score: separate hits, extras and misses')


def keys(mentions):
    facts, receipts = set(), set()
    for m in mentions:
        facts.add(m.fact)
        # TODO 2: add (fact, doc, locator, exact quote) to receipts.
        raise NotImplementedError('keys: count two mentions separately from one fact')
    return facts, receipts


def annotations(dataset):
    # TODO 3: transcribe your own ground truth, NOT model predictions. Each row:
    # (canonical subject, predicate, canonical object, TEXT fixture filename, line number).
    # One row per supporting line, even when two lines describe the same arrow.
    clinic = [
        ('Harbor Library', 'RUNS', 'Fix-It Clinic', 'clinic-announcement.txt', 3),
        # Add the rest of your clinic mentions here (including the other RUNS receipt).
    ]
    garden = []  # fill only after freezing the extractor
    rows = garden if dataset == 'garden' else clinic
    if rows is clinic and len(rows) == 1:
        raise NotImplementedError('annotations: finish the clinic list from your notes')
    if not rows:
        raise NotImplementedError(f'annotations: add your {dataset} gold rows')
    facts, receipts = set(), set()
    for s, p, o, doc, n in rows:
        quote = (FIXTURES / doc).read_text(encoding='utf-8').splitlines()[n-1]
        locator = f'line:{n}'
        if dataset == 'pdf' and doc == 'clinic-update.txt':
            doc, locator = 'clinic-update.pdf', 'page:1'  # supplied one-page equivalent
        fact = s, p, o
        facts.add(fact)
        receipts.add((fact, doc, locator, quote))
    return facts, receipts


def check_score():
    """Score two hits, one extra prediction and two missed answers."""
    predicted, expected = set('abc'), set('abde')
    print('Predicted:', sorted(predicted), 'expected:', sorted(expected))
    assert score(predicted, expected) == dict(tp=set('ab'), extra={'c'}, missing=set('de'),
                                              precision=2/3, recall=1/2)
    assert score(set(), set())['precision'] is None and score(set(), set())['recall'] is None


def check_receipts():
    """Replay a mention, then move its locator. Which score should change?"""
    from lesson_04_writer import example, other
    f, r = keys([example, example, other])
    gold_f, gold_r = keys([example])
    assert len(f) == 1 and len(r) == 2
    assert score(f, gold_f)['precision'] == 1 and score(r, gold_r)['precision'] == 0.5


def compare(paths):
    dataset = None
    for path in paths:
        data = json.loads(path.read_text(encoding='utf-8'))
        if dataset and dataset != data['dataset']:
            raise ValueError('Compare tracks on the same dataset; score a PDF substitution separately.')
        dataset = data['dataset']
        predicted = keys(unpack(row) for row in data['accepted'])
        gold = annotations(dataset)
        print(f"\n{path.name}: model={data['model']}, {data['seconds']:.2f}s, "
              f"{len(data['calls'])} calls, {len(data['rejected'])} rejections")
        for kind, got, wanted in zip(('facts', 'receipts'), predicted, gold):
            result = score(got, wanted)
            print(kind, 'precision:', result['precision'], 'recall:', result['recall'])
            print('  extra:', sorted(result['extra']), '\n  missing:', sorted(result['missing']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports', type=Path, nargs='*')
    args = parser.parse_args()
    if args.reports:
        def check_reports():
            """Compare the saved predictions with your hand annotations."""
            compare(args.reports)
        checkpoints(check_score, check_receipts, check_reports)
    else:
        checkpoints(check_score, check_receipts)
