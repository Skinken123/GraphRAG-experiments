# 07 · Query the clinic graph and cite the source

Open [`lesson_07_queries.py`](labs/lesson_07_queries.py). From `kg-fundamentals/labs`, run `python lesson_07_queries.py`. **Edit the four `None` values at the top**, not the Python checking functions. Each value should be a Cypher query string. The worked example shows how `$project` receives a name from Python.

| Query to write | Input → columns to return |
| --- | --- |
| `PEOPLE` | `$project` → `person`: one row per distinct volunteer name; no rows for an unknown project. |
| `PLACE` | `$project` → `venue`: the current place's name, not a proposed venue. |
| `COUNT` | `$project` → `people`: the number of distinct volunteers, not the number of mentions. |
| `CITED_PATH` | `$person` → `project`, `operator`, `volunteer_evidence`, `operator_evidence`. The first two are names; the last two are evidence nodes, one for each relationship. |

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
