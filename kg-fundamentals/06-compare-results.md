# 06 · Check facts separately from their citations

Open [`lesson_06_compare.py`](labs/lesson_06_compare.py). From `kg-fundamentals/labs`, run `python lesson_06_compare.py`.

1. **`score(predicted, expected)`** compares two sets. Return the items that are correct, extra or missing, plus precision and recall. The function comment gives the dictionary keys, formulas and an example. [Python sets](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
2. **`keys(mentions)`** turns the extractor's mentions into two sets: facts and citations. Two lines saying Harbor Library runs the same project count as **one fact, two citations**. Reading the same line twice shouldn't add another citation.
3. **`annotations(dataset)`** builds the expected sets. Your job is to **fill the lists**, not write another extractor: add one row per supporting source line from your Lesson 02 notes. Follow the first clinic row. Cross-check with the [evaluation key](fixtures/evaluation-key.md) after annotating.

**Check your extractor:** run `python lesson_06_compare.py ../work/lab-output/clinic-rules.json`. Append other report paths to compare tracks on the same dataset. Pick a missing fact: was its sentence unmatched, was the claim rejected, or did its name differ from yours?

**Test on unseen wording:** stop changing the extractor, annotate `garden-notice.txt`, then run Lesson 05 with `--track rules --dataset garden` and score `../work/lab-output/garden-rules.json`. Keep the annotation key out of the extractor's inputs.
