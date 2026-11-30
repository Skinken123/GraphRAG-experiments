# 05 · Give three extractors the same sentence

**Open [lesson_05_extract.py](labs/lesson_05_extract.py).** From `kg-fundamentals/labs`:

```sh
python lesson_05_extract.py
```

1. Extend the working `runs` pattern. Make the unseen names pass, then handle the clinic update. [Regex groups](https://docs.python.org/3/library/re.html#match-objects).
2. Implement `decode`. Try `[]`, a valid reply, then broken JSON. No API call is needed.
3. Implement `extract`. Watch the fake model's call list: a rules hit should cost **zero** calls in hybrid mode.

**Run on files:** `python lesson_05_extract.py --track rules`. Inspect `../work/lab-output/clinic-rules.json`: which paraphrase did you miss? Check each quote supports the assertion, not just that it exists. Fix one pattern and rerun.

**Live comparison (optional):** set `OPENAI_API_KEY` in your shell (and `OPENAI_BASE_URL` for a compatible local endpoint). Run with `--track llm --model YOUR_MODEL`, then `--track hybrid --model YOUR_MODEL`. These modes send synthetic fixture text to your chosen endpoint; hosted calls may cost money. The [provided runner](labs/extraction_run.py) holds the prompt. Each rerun replaces that track's preview; copy it first to compare versions.
