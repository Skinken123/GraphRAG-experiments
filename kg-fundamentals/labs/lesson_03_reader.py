"""Mission: make a quote addressable. Run this file before editing it."""
from pathlib import Path
from tempfile import TemporaryDirectory

from pypdf import PdfReader
from lab_support import Chunk, FIXTURES, checkpoints


def text_chunks(path: Path) -> list[Chunk]:
    lines = path.read_text(encoding='utf-8').splitlines()
    chunk_list = []
    for i, line in enumerate(lines, start=1):
        if line:
            chunk_list.append(Chunk(path.name, f"line:{i}", line))

    #for chunk in chunk_list:
     #   print(f"{chunk.doc, chunk.locator, chunk.text}")

    return chunk_list


def pdf_chunks(path: Path) -> list[Chunk]:
    pages = PdfReader(path).pages
    chunk_list = []
    for i, page in enumerate(pages, start=1):
        text = page.extract_text()
        if text.strip():
            chunk_list.append(Chunk(path.name, f"page:{i}", text))
        else:
            raise ValueError(f"Page {i} has no selectable text")

    return chunk_list


def read(path: Path) -> list[Chunk]:
    readers = {'.txt': text_chunks, '.pdf': pdf_chunks}

    if path.suffix not in (".txt", ".pdf"):
        raise ValueError(f"Unsupported file type {path.name}")

    chunker = readers[path.suffix]
    list = chunker(path)
    
    if not list:
        raise ValueError(f"Empty file {path.name}") 

    return list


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
