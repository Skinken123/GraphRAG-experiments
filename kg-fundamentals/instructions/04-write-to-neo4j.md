# 04 · Validate a claim and save its evidence

Open [`lesson_04_writer.py`](labs/lesson_04_writer.py). From `kg-fundamentals/labs`, run `python lesson_04_writer.py`. **Start with `rejection` only.** You don't need Neo4j yet.

| Edit in order | Input → expected result |
| --- | --- |
| 1. `rejection(mention)` | A proposed relationship (`mention.claim`) and its source (`mention.source`) → `None` if valid, otherwise a short reason **returned as a string**, not an exception. Follow the four checks in the function. |
| 2. `parameters(mention)` | One valid mention → a dictionary of query parameters. Add the missing `evidence_id`. The same fact on lines 1 and 4 needs two IDs because each line is separate evidence. |
| 3. `store(transaction, mention)` | One valid mention and an open transaction → create or reuse the subject, object, relationship and evidence node. It writes to Neo4j; it doesn't return the nodes. |

**First example:** “Hilltop Library runs Map Night.” `Organization → RUNS → Project` is allowed. Change only the subject type to `Project`: `rejection` should now return a reason like `'RUNS requires an Organization as subject'`. The exact message is up to you.

Rerun after each edit. Once the two offline checks pass, start your Lesson 01 practice DB and run `python lesson_04_writer.py --db`. After each of two loads, expect **one `RUNS` relationship** and evidence from **`line:1` and `line:4`**. [Cypher `MERGE` reference](https://neo4j.com/docs/cypher-manual/current/clauses/merge/)
