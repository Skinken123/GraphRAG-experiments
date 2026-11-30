"""Provided plumbing. Edit the numbered labs, not this file."""
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

COURSE = Path(__file__).resolve().parents[1]
FIXTURES = COURSE / "fixtures"
OUTPUT = COURSE / "work" / "lab-output"


@dataclass(frozen=True)
class Chunk:
    doc: str       # fixture filename, NOT an absolute path
    locator: str   # e.g. 'line:3' or 'page:1'
    text: str

    @property
    def id(self):
        return self.doc, self.locator


@dataclass(frozen=True)
class Candidate:
    subject_type: str
    subject: str
    predicate: str
    object_type: str
    object: str
    quote: str


@dataclass(frozen=True)
class Mention:
    source: Chunk
    claim: Candidate

    @property
    def fact(self):
        c = self.claim
        return c.subject, c.predicate, c.object  # canonical names within this small schema


def checkpoints(*steps):
    for n, step in enumerate(steps, 1):
        print(f'\n{n}. {step.__doc__}')
        try:
            step()
        except NotImplementedError as exc:
            print(f'NEXT: {exc}. Edit the starter, save, and run again.')
            return
        print('PASS')
    print('\nAll checkpoints passed.')


def practice_driver():
    """Deliberately ignore root .env and ambient production credentials."""
    from dotenv import dotenv_values
    from neo4j import GraphDatabase

    cfg = dotenv_values(COURSE / 'work' / '.env', interpolate=False)
    uri = cfg.get('NEO4J_URI') or ''
    if urlparse(uri).hostname not in {'localhost', '127.0.0.1', '::1'}:
        raise ValueError('Set a loopback NEO4J_URI in kg-fundamentals/work/.env')
    return GraphDatabase.driver(uri, auth=(cfg['NEO4J_USERNAME'], cfg['NEO4J_PASSWORD']))


def dataset_files(dataset):
    names = {'clinic': ['clinic-announcement.txt', 'clinic-update.txt'],
             'pdf': ['clinic-announcement.txt', 'clinic-update.pdf'],
             'garden': ['garden-notice.txt']}
    return [FIXTURES / name for name in names[dataset]]


def unpack(row):
    return Mention(Chunk(**row['source']), Candidate(**row['claim']))
