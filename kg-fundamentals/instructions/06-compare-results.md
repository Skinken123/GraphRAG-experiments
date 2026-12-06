# 06 · Check facts separately from their citations

Open [`lesson_06_compare.py`](labs/lesson_06_compare.py). From `kg-fundamentals/labs`, run `python lesson_06_compare.py`.

1. **`score(predicted, expected)`** takes two Python sets, not files: what the extractor found and what you expected it to find. Return a dictionary, not a printed report. [Python sets](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)

   ```python
   # Input (use names here to see the arithmetic):
   score(predicted={'Maya', 'Eli'}, expected={'Maya', 'Jon', 'Leila'})
   # Expected return: 1 of 2 predictions correct; 1 of 3 expected items found.
   {'correct': {'Maya'}, 'extra': {'Eli'}, 'missing': {'Jon', 'Leila'},
    'precision': 1/2, 'recall': 1/3}
   ```

2. **`keys(mentions)`** turns mentions into a pair of sets: facts first, citations second. Use the `first_mention` and `second_mention` objects from Lesson 04. Below, `fact` means `('Hilltop Library', 'RUNS', 'Map Night')` and `quote` means `'Hilltop Library runs Map Night.'`.

   ```python
   # Input:
   keys([first_mention, first_mention, second_mention])
   # Expected return: one fact, two different source lines, no duplicate for line 1.
   ({fact}, {(fact, 'demo.txt', 'line:1', quote), (fact, 'demo.txt', 'line:4', quote)})
   ```

3. **`annotations(dataset)`** builds the expected sets. Fill the lists from your Lesson 02 notes, one row per supporting line; don't use the extractor's output. Cross-check with the [evaluation key](fixtures/evaluation-key.md) after annotating.

   **Example input:** `annotations('clinic')` with just the two `RUNS` rows shown in the starter. **Expected return** (here `fact` means `('Harbor Library', 'RUNS', 'Fix-It Clinic')`):

   ```python
   ({fact}, {(fact, 'clinic-announcement.txt', 'line:3', 'Harbor Library runs the Fix-It Clinic.'),
             (fact, 'clinic-update.txt', 'line:3', 'The Fix-It Clinic is operated by Harbor Library.')})
   ```

**Check your extractor:** run `python lesson_06_compare.py ../work/lab-output/clinic-rules.json`. Append other report paths to compare tracks on the same dataset. Pick a missing fact: was its sentence unmatched, was the claim rejected, or did its name differ from yours?

**Test on unseen wording:** stop changing the extractor, annotate `garden-notice.txt`, then run Lesson 05 with `--track rules --dataset garden` and score `../work/lab-output/garden-rules.json`. Keep the annotation key out of the extractor's inputs.
