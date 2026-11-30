# Knowledge Graph Fundamentals

In the [previous course](../README.adoc), you queried a ready-made recommendations graph. Here you'll run your own Neo4j instance, decide what belongs in a graph, and build a pipeline from plain text and a text-based PDF. You'll finish by answering questions in Cypher and tracing answers back to the source. These lessons give you requirements, hints, and checks—not a finished Compose file, Python pipeline, or Cypher solution.

| Lesson | What you'll build |
| --- | --- |
| [01 · Run Neo4j locally](01-local-neo4j.md) | A persistent, local-only Neo4j Community instance and a Python connectivity check |
| [02 · Model the graph](02-model-the-graph.md) | A graph sketch, identity rules, an evidence model, and a small hand-built slice |
| [03 · Read text and PDFs](03-read-documents.md) | One format for both file types, with stable source locations |
| [04 · Write to Neo4j](04-write-to-neo4j.md) | A validated, repeatable loader tested separately from extraction |
| [05 · Build three extractors](05-extraction-tracks.md) | Rules-only, LLM-first, and rules with LLM fallback |
| [06 · Compare the results](06-compare-results.md) | A fair comparison of correctness, evidence, repeatability, time, and cost |
| [07 · Query your graph](07-query-your-graph.md) | Direct Cypher, an evidence-backed capstone, and optional GraphRAG |

Use Python and the official Neo4j driver, as the course did. Docker Compose is for the database; run Python on your host at first. The rules-only pipeline and direct queries require no paid API. For the other tracks, use a local model or an API you choose; start with the synthetic fixtures either way.

Keep your own deliverables under `kg-fundamentals/work/` (suggested): `compose.yaml`, a local `.env`, Python modules/tests, a schema sketch, and an evaluation log. Keep credentials and private inputs out of commits. Don't repoint or overwrite the original course's root `.env`.

## How to ask for a hint

Send the lesson number, what you tried, what you expected, and what happened. Include your best guess or a small snippet or error with secrets removed. I'll start with a question or the smallest useful hint, help you pick a check that isolates the issue, then review your next attempt. If you're still stuck, we'll move to a more specific hint or pseudocode before discussing a full solution.
