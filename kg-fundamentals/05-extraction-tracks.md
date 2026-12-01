# 05 · Extract proposed relationships from a sentence

Open [`lesson_05_extract.py`](labs/lesson_05_extract.py). From `kg-fundamentals/labs`, run `python lesson_05_extract.py`. These three exercises use sample sentences and a fake model; no API key or database is needed.

1. **`rules(source_line)`** takes one sentence and returns a list of `Candidate` objects. Copy the structure of the working `RUNS` pattern to recognize volunteering and meeting places. Keep the sentence as the quote. No match? Return `[]`.
2. **`decode(model_reply)`** takes JSON **text** and returns a Python **list of candidates**. For example, `'[]'` is a valid reply with no claims; `'[{}]'` is invalid because the claim fields are missing. Raise `ValueError` for a malformed reply.
3. **`extract(track, source_line, document_text, ask_model)`** chooses which extractor handles **one line**: rules only, model only, or rules with model fallback. Return candidates, not JSON. `ask_model` is a function passed to you; call it only when the selected track needs a model reply.

**Try real files:** run `python lesson_05_extract.py --track rules` and open `../work/lab-output/clinic-rules.json`. Compare `accepted` with the clinic update. Pick one missed paraphrase, add a pattern, and rerun. Don't treat a proposed move as a current venue. [Regex groups](https://docs.python.org/3/library/re.html#match-objects)

**Optional live runs:** set `OPENAI_API_KEY` (and `OPENAI_BASE_URL` for a compatible local endpoint). Use `--track llm --model YOUR_MODEL`, then `--track hybrid --model YOUR_MODEL`. These send fixture text to the configured endpoint and may cost money. Each run replaces that dataset/track's preview; copy it first if comparing versions. [Provided runner and prompt](labs/extraction_run.py)
