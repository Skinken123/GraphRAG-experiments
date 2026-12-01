"""Turn one source sentence into a list of proposed relationships. No database writes."""
from collections.abc import Callable
from dataclasses import asdict, replace
import json
import re

from lab_support import Candidate


def rules(source_line: str) -> list[Candidate]:
    """Return a Candidate for a supported sentence pattern, or [] if none matches."""
    # Worked example: the first group names the organization; the second names the project.
    runs_match = re.fullmatch(r'(.+) runs the (.+)\.', source_line)
    if runs_match:
        return [Candidate('Organization', runs_match[1], 'RUNS', 'Project', runs_match[2], source_line)]
    # TODO 1: add patterns BEFORE return []. Use the captured names, not the sample names.
    # 'Eli Park volunteers on the Map Night.' -> Person: Eli Park, VOLUNTEERS_AT, Project: Map Night
    # 'The Map Night meets at Oak Hall.'      -> Project: Map Night, MEETS_AT, Place: Oak Hall
    # In both cases the quote is the entire unchanged source_line. Later, add wording
    # from clinic-update.txt that describes these same three relationships. Skip future plans.
    return []


def decode(model_reply: str) -> list[Candidate]:
    """Convert JSON text into Candidate objects. Bad reply structure must raise ValueError."""
    # TODO 2: parse model_reply with json.loads. Expect a list, not a single dictionary.
    # Each item must be a dictionary with exactly these string-valued keys:
    # subject_type, subject, predicate, object_type, object, quote. Build one Candidate per item.
    # '[]' -> []; '[{}]' -> ValueError. Do NOT silently drop malformed items.
    # Lesson 04's rejection() checks the graph schema and quotes later; don't repeat that here.
    raise NotImplementedError('decode: validate the JSON structure and return the list of candidates')


def extract(track: str, source_line: str, document_text: str,
            ask_model: Callable[[str, str], str]) -> list[Candidate]:
    """Choose how to extract claims about source_line. document_text is context, not another input to scan."""
    # TODO 3: implement the three modes. ask_model(source_line, document_text) returns JSON TEXT.
    # 'rules': return the rules result; never call the model.
    # 'llm':   skip rules; call the model once and decode its reply.
    # 'hybrid': try rules first. If they found anything, return it without a model call.
    #           If nothing matched, skip titles (for these fixtures: lines not ending in '.').
    #           Otherwise call the model once and decode the reply. A skipped line returns [].
    raise NotImplementedError('extract: return candidates for the selected track')


def check_rules():
    """Extract the names from two sentences; return no claim for a possible future move."""
    print('Worked rule:', rules('Hilltop Library runs the Map Night.'))
    for source_line, expected_fact in [
        ('Eli Park volunteers on the Map Night.', ('Eli Park', 'VOLUNTEERS_AT', 'Map Night')),
        ('The Map Night meets at Oak Hall.', ('Map Night', 'MEETS_AT', 'Oak Hall')),
    ]:
        candidates = rules(source_line)
        if not candidates:
            raise NotImplementedError(f'rules: add a pattern that recognizes {source_line!r}')
        assert len(candidates) == 1, candidates
        claim = candidates[0]
        assert (claim.subject, claim.predicate, claim.object) == expected_fact and claim.quote == source_line
    assert not rules('The Map Night may move to West Hall next spring.')


def check_decode():
    """Accept a valid list and an empty list; reject invalid JSON, missing fields and non-string values."""
    claim, = rules('Hilltop Library runs the Map Night.')
    assert decode(json.dumps([asdict(claim)])) == [claim] and decode('[]') == []
    for invalid_reply in ['not json', '{}', '[{}]', json.dumps([{**asdict(claim), 'quote': 42}])]:
        try:
            decode(invalid_reply)
        except ValueError:
            continue
        raise AssertionError(f'Expected a ValueError for {invalid_reply!r}')


def check_router():
    """Use a fake model to check which sentences trigger calls, without an API key."""
    matched_line = 'Hilltop Library runs the Map Night.'
    unmatched_line = 'Hilltop Library coordinates Map Night.'
    unrelated_line = 'A visitor brought a pencil.'
    claim, = rules(matched_line)
    model_calls = []

    def fake_model(source_line, document_text):
        model_calls.append(source_line)
        assert source_line in document_text
        if source_line == unmatched_line:
            return json.dumps([asdict(replace(claim, quote=source_line))])
        return '[]'

    assert extract('rules', matched_line, matched_line, fake_model) == [claim] and not model_calls
    assert extract('hybrid', matched_line, matched_line, fake_model) == [claim] and not model_calls
    assert extract('hybrid', 'Title', 'Title', fake_model) == [] and not model_calls
    assert extract('hybrid', unmatched_line, unmatched_line, fake_model) == [replace(claim, quote=unmatched_line)]
    assert extract('hybrid', unrelated_line, unrelated_line, fake_model) == []
    assert model_calls == [unmatched_line, unrelated_line], model_calls
    assert extract('llm', matched_line, matched_line, fake_model) == [] and model_calls[-1] == matched_line


if __name__ == '__main__':
    from extraction_run import launch
    launch(extract, [check_rules, check_decode, check_router])
