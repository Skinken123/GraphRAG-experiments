"""Mission: make a quote addressable. Run this file before editing it."""
from pathlib import Path
from tempfile import TemporaryDirectory

from pypdf import PdfReader
from lab_support import Chunk, FIXTURES, checkpoints


def text_chunks(path: Path) -> list[Chunk]:
    lines = path.read_text(encoding='utf-8').splitlines()
    # TODO 1: enumerate BEFORE skipping blank lines. Keep the original nonblank text.
    # One example result: Chunk(path.name, 'line:1', lines[0]).
    raise NotImplementedError('text_chunks: give every nonblank line an address')


def pdf_chunks(path: Path) -> list[Chunk]:
    pages = PdfReader(path).pages
    # TODO 2: enumerate pages from 1. Use page.extract_text(); never invent OCR text.
    # If a page has no selectable text, raise ValueError naming its page.
    raise NotImplementedError('pdf_chunks: emit one Chunk per selectable page')


def read(path: Path) -> list[Chunk]:
    readers = {'.txt': text_chunks, '.pdf': pdf_chunks}
    # TODO 3: dispatch by suffix. Raise ValueError with filename for unsupported/empty
    # inputs. Let file and parser errors surface rather than silently returning [].
    raise NotImplementedError('read: choose a reader and reject empty results')


def check_lines():
    """Find the operator statement without losing the blank line above it."""
    path = FIXTURES / 'clinic-announcement.txt'
    print('Preview:', path.read_text(encoding='utf-8').splitlines()[:3])
    rows = text_chunks(path)
    assert rows[1] == Chunk(path.name, 'line:3', 'Harbor Library runs the Fix-It Clinic.')
    assert all(c.text.strip() for c in rows) and rows == text_chunks(path)
    print(rows[1])


def check_pages():
    """Open the supplied update PDF. Locate the same quote on the printed page."""
    path = FIXTURES / 'clinic-update.pdf'
    page, = pdf_chunks(path)
    assert page.id == (path.name, 'page:1') and 'Pier Hall' in page.text
    print(page.id, page.text[:100])


def check_dispatch():
    """Read both formats twice; try a blank file and an unsupported one."""
    for name in ['clinic-update.txt', 'clinic-update.pdf']:
        path = FIXTURES / name
        assert read(path) and read(path) == read(path)
    with TemporaryDirectory() as folder:
        for name in ['blank.txt', 'photo.jpg']:
            path = Path(folder) / name
            path.write_bytes(b'')
            try:
                read(path)
            except ValueError as exc:
                assert name in str(exc), 'Include the filename in the diagnostic'
            else:
                raise AssertionError(f'{name} should not be accepted')


if __name__ == '__main__':
    checkpoints(check_lines, check_pages, check_dispatch)
