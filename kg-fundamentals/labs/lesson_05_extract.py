"""Mission: write one rule, then teach a second extractor when to abstain."""
from dataclasses import asdict, replace
import json
import re

from lab_support import Candidate


def rules(line: str) -> list[Candidate]:
    # Worked example: capture names, don't hard-code the project.
    m = re.fullmatch(r'(.+) runs the (.+)\.', line)
    if m:
        return [Candidate('Organization', m[1], 'RUNS', 'Project', m[2], line)]
    # TODO 1: add the two other announcement patterns above this return. Then
    # extend for update paraphrases. Skip future plans and lending. Keep quote exact.
    return []


def decode(reply: str) -> list[Candidate]:
    # TODO 2: parse a JSON array of Candidate objects. Require exactly the fields
    # and string values; raise ValueError for malformed replies, never invent facts.
    raise NotImplementedError('decode: turn a model reply into typed candidates')


def extract(track, line, context, ask):
    # TODO 3: rules -> rules(line); llm -> decode(ask(line, context));
    # hybrid -> try rules first; only call ask on an unmatched eligible sentence.
    # A title isn't eligible. Return a list (including [] for abstentions).
    raise NotImplementedError('extract: route ONE source line, not a whole page')


def check_rules():
    """Identify two unseen names; don't turn a possible move into a fact."""
    print('Worked rule:', rules('Hilltop Library runs the Map Night.'))
    for line, expected in [('Eli Park volunteers on the Map Night.', ('Eli Park', 'VOLUNTEERS_AT', 'Map Night')),
                           ('The Map Night meets at Oak Hall.', ('Map Night', 'MEETS_AT', 'Oak Hall'))]:
        found = rules(line)
        if not found:
            raise NotImplementedError(f'rules: add a pattern that recognizes {line!r}')
        assert len(found) == 1, found
        c = found[0]
        assert (c.subject, c.predicate, c.object) == expected and c.quote == line
    assert not rules('The Map Night may move to West Hall next spring.')


def check_decode():
    """Parse a recorded reply without contacting a model."""
    c, = rules('Hilltop Library runs the Map Night.')
    assert decode(json.dumps([asdict(c)])) == [c] and decode('[]') == []
    for broken in ['not json', '{}', '[{}]']:
        try:
            decode(broken)
        except ValueError:
            continue
        raise AssertionError(f'Expected a ValueError for {broken!r}')


def check_router():
    """Spy on hybrid routing: one bypass, one recovery, one abstention."""
    line = 'Hilltop Library runs the Map Night.'
    missed = 'Hilltop Library coordinates Map Night.'
    c, = rules(line)
    calls = []
    def fake(unit, context):
        calls.append(unit)
        return json.dumps([asdict(replace(c, quote=unit))]) if unit == missed else '[]'
    assert extract('hybrid', line, line, fake) == [c] and not calls
    assert extract('hybrid', missed, missed, fake) == [replace(c, quote=missed)]
    skip = 'A visitor brought a pencil.'
    assert extract('hybrid', skip, skip, fake) == []
    assert calls == [missed, skip], calls
    assert extract('llm', line, line, fake) == [] and calls[-1] == line


if __name__ == '__main__':
    from extraction_run import launch
    launch(extract, [check_rules, check_decode, check_router])
