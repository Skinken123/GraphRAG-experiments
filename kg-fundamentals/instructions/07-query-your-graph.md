# 07 · Query the clinic graph and cite the source

Open [`lesson_07_queries.py`](labs/lesson_07_queries.py). From `kg-fundamentals/labs`, run `python lesson_07_queries.py`. **Edit the four `None` values at the top**, not the Python checking functions. Each value should be a Cypher query string. The worked example shows how `$project` receives a name from Python.

The examples below assume the completed clinic PDF graph. Inputs are query parameters; outputs are the rows Python reads back. Row order doesn't matter.

1. **`PEOPLE`** — Return each volunteer once. An unknown project returns no rows (`[]`).

   Input: `{'project': 'Fix-It Clinic'}` → Expected: `[{'person': 'Jon Bell'}, {'person': 'Maya Chen'}]`.
2. **`PLACE`** — Return the current venue, not a proposed move.

   Input: `{'project': 'Fix-It Clinic'}` → Expected: `[{'venue': 'Pier Hall'}]`.
3. **`COUNT`** — Count people, not mentions.

   Input: `{'project': 'Fix-It Clinic'}` → Expected: `[{'people': 2}]`.
4. **`CITED_PATH`** — Return the project and operator names, plus the evidence node for each relationship. Jon’s volunteering has one source (`volunteer_note`, update PDF page 1). The operator has two sources (`announcement_note`, announcement line 3; `update_note`, update PDF page 1).

   Input: `{'person': 'Jon Bell'}` → Expected rows (the note names below stand for nodes):

   ```python
   [{'project': 'Fix-It Clinic', 'operator': 'Harbor Library',
     'volunteer_evidence': volunteer_note, 'operator_evidence': announcement_note},
    {'project': 'Fix-It Clinic', 'operator': 'Harbor Library',
     'volunteer_evidence': volunteer_note, 'operator_evidence': update_note}]
   ```

**Prepare the data once.** Use your completed labs and a fresh local practice graph. Use the PDF *instead of* the text update; don't mix runs or delete your Lesson 02 graph.

```sh
python lesson_05_extract.py --dataset pdf --track rules
python lesson_06_compare.py ../work/lab-output/pdf-rules.json
```

Review the preview: it should contain the four clinic facts and their seven supporting mentions. Then load it (the writer replays it to check for duplicates):

```sh
python lesson_04_writer.py --db --preview ../work/lab-output/pdf-rules.json
```

**Run `python lesson_07_queries.py --db` after each query edit.** For the last check, read Jon Bell's two citations: does one show that he volunteers, and the other that Harbor Library runs his project? [Cypher patterns](https://neo4j.com/docs/cypher-manual/current/patterns/)
