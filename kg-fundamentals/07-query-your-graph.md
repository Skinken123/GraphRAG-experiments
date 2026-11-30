# 07 · Query your graph and explain the answers

**Deliverable:** Saved, parameterized Cypher queries with expected outputs, one end-to-end run from raw text and PDF, and an example answer backed by source locations. Start in Browser, then run the same query shapes from your Python driver.

## Core queries to write

1. For the project selected by the caller, list its volunteers once each; test with a project that doesn't exist as well.
2. For a volunteer selected by the caller, return the project and the organization that operates it. Show the path in Browser to check relationship directions.
3. Return the project's current venue. Confirm that a hypothetical venue from the sources is not returned as current.
4. Count distinct volunteers per project without inflating results when you join multiple evidence records.
5. For one fact or one multi-hop answer, return the relevant source excerpts and locator(s). For a multi-hop answer, cite evidence for each edge. Verify one citation directly in the underlying PDF or text file.

Write the expected answer before running each query. Compare your output with the [evaluation key](fixtures/evaluation-key.md). Decide how an absent answer is shown; don't let a consumer mistake missing evidence for proof that something is false.

## Capstone: From files to answers

Using your chosen track, start from an empty practice graph and ingest the text announcement plus the PDF update, loading only facts extracted from the raw documents. Show one multi-hop answer and its citations, then replay the saved payload to demonstrate no duplicate facts or evidence. Finally, try a small new text or selectable-text PDF you may use. If it describes a different domain, explain which schema or extraction rules you'd change instead of expecting the clinic schema to fit everything.

## Optional: Recreate the course's GraphRAG patterns

- **Text-to-Cypher:** Compare your schema and examples with [`text2cypher_rag.py`](../genai-fundamentals/text2cypher_rag.py). Ask a model for candidate read queries and compare them with your known-good Cypher. Manually review and run only safe, bounded read queries; don't wire automatic execution of model-generated Cypher to the practice writer account.
- **Vector + graph:** Compare [`vector_retriever.py`](../genai-fundamentals/vector_retriever.py) and [`vector_cypher_rag.py`](../genai-fundamentals/vector_cypher_rag.py). Instead of embedding movie plots, consider embedding source chunks. Link the matching chunks to evidence and facts, then traverse from them to answer a question. Check the index dimensions against your embedding model and keep the direct Cypher answers as a baseline. See the [Neo4j GraphRAG Python docs](https://neo4j.com/docs/neo4j-graphrag-python/current/).

**If stuck:** Run each hop separately before joining them. If the answer is right but the rows multiply, count evidence per fact separately from counting distinct people.
