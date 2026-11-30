# 04 · One arrow, two receipts

**Open [lesson_04_writer.py](labs/lesson_04_writer.py).** From `kg-fundamentals/labs`:

```sh
python lesson_04_writer.py
```

1. Make `rejection` catch a backwards arrow and an invented quote. Then add `eid` in `parameters`: a new source line changes the receipt, **not** the fact.
2. Finish the three missing Cypher clauses in `store`. Keep names and quotes in `$parameters`.
3. Start the Lesson 01 practice DB. Run `python lesson_04_writer.py --db`. Look for **one Map Night arrow and the same two locators on both loads**. Lab nodes use `:LabEntity` and `:LabEvidence` so your hand-built slice stays separate.

**Try breaking it:** in an explicit test transaction, call `store` for a new Map Night mention and roll back instead of committing. Did its receipt appear? [Driver transactions](https://neo4j.com/docs/python-manual/current/transactions/) · [Cypher MERGE](https://neo4j.com/docs/cypher-manual/current/clauses/merge/).
