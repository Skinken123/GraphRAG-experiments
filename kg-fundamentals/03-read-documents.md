# 03 · Turn text and PDF into traceable input

**Deliverable:** A reader for `.txt` and text-based `.pdf`, plus a way to inspect its output without Neo4j or an LLM.

1. Read `.txt` as UTF-8 and record original line boundaries before cleaning whitespace. Read PDFs page by page with a library such as [pypdf](https://pypdf.readthedocs.io/en/stable/user/extract-text.html); record 1-based page numbers. Warn if a page yields no text. Scanned PDFs need OCR, which is outside the core exercise.
2. Use the same record shape for both formats: a stable document ID, stable chunk ID, text, and a source locator (line range, or PDF page and optionally a text range within it). Decide whether document identity includes a content revision. Reruns of unchanged input should reuse IDs. Avoid timestamps or temporary absolute paths in identity keys.
3. Start with small line groups or paragraphs for text and one page per chunk for the fixture PDF. Preserve the source text for evidence checks even if you create a normalized copy for matching. If you add chunk overlap, identify a repeated evidence span by its source position, not its chunk ID. Check whether splitting the update separates the alias note from the statement that needs it.
4. Export [the clinic update](fixtures/clinic-update.txt) to PDF using Print to PDF or a document editor. Open it and verify you can select and copy the text. Use the PDF **instead of** the update text in a separate run, not as a third document supporting the same assertions.

## Checks

- Reading unchanged files twice yields the same IDs and locators.
- A text excerpt points to its original line(s); a PDF excerpt points to its page. If the PDF library changes whitespace, you can still point to the extracted source excerpt.
- Empty files, unreadable PDFs, and unsupported extensions produce a clear diagnostic instead of silently claiming there are no facts.

**If stuck:** Inspect one PDF page record before writing any chunking. Is the error in reading the page, splitting it, or interpreting the resulting text?
