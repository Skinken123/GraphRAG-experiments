# Knowledge Graph Fundamentals

**Finished Lesson 02? Open [`lesson_03_reader.py`](labs/lesson_03_reader.py).** With your repo virtual environment active, run this from the repository root:

```sh
cd kg-fundamentals/labs
python lesson_03_reader.py
```

The first run prints three lines from a real fixture and stops at `text_chunks`. Edit that function **in the starter file**, save, and rerun. Aim for one `PASS` at a time. The short lesson cards below have the run commands and a documentation link if you get stuck.

| Lesson | At the keyboard |
| --- | --- |
| [01 · Local Neo4j](01-local-neo4j.md) | Start your practice database |
| [02 · Model the graph](02-model-the-graph.md) | Sketch the clinic and build a small slice |
| [03 · Reader](03-read-documents.md) | Give a line of text and a page of PDF stable addresses |
| [04 · Writer](04-write-to-neo4j.md) | Validate a proposed relationship, then save it with both source citations |
| [05 · Extractors](05-extraction-tracks.md) | Extract claims with rules, a model, or a model called only when rules miss |
| [06 · Scoreboard](06-compare-results.md) | Find a missed fact and a misplaced quote |
| [07 · Query lab](07-query-your-graph.md) | Trace a two-hop answer back to the documents |

The labs build on your `RUNS`, `VOLUNTEERS_AT` and `MEETS_AT` arrows. They use the existing [requirements](../requirements.txt). No Docker or API key is needed for the first checkpoints. Database steps use **only** `work/.env` on loopback; use a disposable local database, not the [previous course](../README.adoc) graph. Before starting Compose, bind the host ports to `127.0.0.1` as in Lesson 01.
