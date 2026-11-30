# 06 · Score facts and receipts separately

**Open [lesson_06_compare.py](labs/lesson_06_compare.py).** From `kg-fundamentals/labs`:

```sh
python lesson_06_compare.py
```

1. Implement `score`, then `keys`. Move one citation to the wrong line: why is fact precision still perfect?
2. Fill `annotations` from your Lesson 02 notes, one row per supporting line. Cross-check with the [key](fixtures/evaluation-key.md); never pass it to the extractor.
3. Run `python lesson_06_compare.py ../work/lab-output/clinic-rules.json`. Append the LLM and hybrid JSON paths if you made them. Pick **one miss**: inspect its source, prediction and rejection reason before changing code.

**Blind round:** freeze your rules and prompt. Annotate `garden-notice.txt` before seeing predictions, then rerun Lesson 05 with `--dataset garden` and score the garden report(s). Compare fact/receipt scores, seconds and calls for the *same* dataset. Which track earned its extra calls? [Python set operations](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset).
