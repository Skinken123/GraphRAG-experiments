# 05 · Extract proposed relationships from a sentence

Open [`lesson_05_extract.py`](labs/lesson_05_extract.py). From `kg-fundamentals/labs`, run `python lesson_05_extract.py`. These three exercises use sample sentences and a fake model; no API key or database is needed.

1. **`rules(source_line)`** takes one sentence and returns a list of `Candidate` objects. Copy the structure of the working `RUNS` pattern to recognize volunteering and meeting places. Keep the sentence as the quote. No match? Return `[]`.
2. **`decode(model_reply)`** takes JSON **text** and returns a Python **list of candidates**. For example, `'[]'` is a valid reply with no claims; `'[{}]'` is invalid because the claim fields are missing. Raise `ValueError` for a malformed reply.
3. **`extract(track, source_line, document_text, ask_model)`** chooses which extractor handles **one line**: rules only, model only, or rules with model fallback. Return candidates, not JSON. `ask_model` is a function passed to you; call it only when the selected track needs a model reply.

**Try real files:** run `python lesson_05_extract.py --track rules` and open `../work/lab-output/clinic-rules.json`. Compare `accepted` with the clinic update. Pick one missed paraphrase, add a pattern, and rerun. Don't treat a proposed move as a current venue. [Regex groups](https://docs.python.org/3/library/re.html#match-objects)

**Optional live runs:** put `OPENAI_API_KEY=your-key-here` in the repository-root `.env` next to `requirements.txt` (the same file as the earlier tutorials). If it’s already there, reuse it. Don’t commit the key or change the Neo4j settings in `work/.env`.

From `kg-fundamentals/labs`, run `python lesson_05_extract.py --track hybrid --model gpt-4o-mini` (or another Chat Completions model you can access). Switch `hybrid` to `llm` to send every nonblank line. These modes send fixture text and may cost money. Offline checkpoints and `--track rules` do not use the key.

The file-based key goes directly to OpenAI. An `OPENAI_API_KEY` already set in your shell takes precedence; for a compatible endpoint, set both the key and `OPENAI_BASE_URL` in the shell. Each run replaces that dataset/track’s preview; copy it first if comparing versions. [Provided runner and prompt](labs/extraction_run.py)
