# 07 · Prove a two-hop answer

**Open [lesson_07_queries.py](labs/lesson_07_queries.py).** From `kg-fundamentals/labs`, run `python lesson_07_queries.py`. Predict the volunteers, then replace `PEOPLE` with your first query.

**Build the capstone graph** with your completed labs and a fresh local practice graph. The PDF **replaces**, not supplements, the text update. Don't mix track runs or erase your Lesson 02 graph.

```sh
python lesson_05_extract.py --dataset pdf --track rules
python lesson_06_compare.py ../work/lab-output/pdf-rules.json
```

Inspect the preview. Once it contains the clinic facts and supporting mentions, opt in to loading and replaying that **same** payload:

```sh
python lesson_04_writer.py --db --preview ../work/lab-output/pdf-rules.json
python lesson_07_queries.py --db
```

Fill in one query per run: `PEOPLE` → `PLACE` → `COUNT` → `CITED_PATH`. Finish by opening Jon's cited PDF page and checking the two excerpts actually support the two hops. Missing Jon? Inspect the saved candidates before changing the query.

[Cypher patterns](https://neo4j.com/docs/cypher-manual/current/patterns/) · Optional next experiment: compare your direct queries to the [earlier GraphRAG retriever](../genai-fundamentals/vector_cypher_rag.py).
