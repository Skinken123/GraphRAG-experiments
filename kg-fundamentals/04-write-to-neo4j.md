# 04 · Load validated facts into Neo4j

**Deliverable:** A Python writer that can store a small manually assembled payload twice without duplicating graph data or losing evidence. Test this before connecting any extractor.

## Define the contract

All extractors emit the same candidate fields: typed subject, predicate, typed object, and supporting excerpt with a source locator. Canonicalization resolves entity IDs. Validation checks label and predicate allowlists, endpoint types and direction, required fields, and whether the excerpt is present at the claimed source location. Quote matching proves a quote exists, not that it supports the claim. Review semantic support separately. Record rejected candidates and their reasons.

## Implement the writer

1. Use the [Python driver manual](https://neo4j.com/docs/python-manual/current/) and Cypher references for [constraints](https://neo4j.com/docs/cypher-manual/current/constraints/managing-constraints/), [`MERGE`](https://neo4j.com/docs/cypher-manual/current/clauses/merge/), and [parameters](https://neo4j.com/docs/cypher-manual/current/syntax/parameters/). Use uniqueness constraints for stable node identities. Choose from fixed query templates for your labels and relationship types; bind source-provided values as parameters, never as executable query text.
2. Use the configured practice database explicitly. Match or merge entities by stable identity, not a complete map of mutable properties. Resolve both endpoints before writing the relationship. Use stable identities for facts and evidence too. Group writes that must succeed or fail together in one transaction (for example, a fact and its evidence). Report accepted/rejected inputs and failed writes; close the driver cleanly.
3. Test with data you assemble by hand: one fact backed by two excerpts, one distinct fact, and one invalid candidate. Keep the hand-built Browser exercise separate or remove it first.

## Checks

- Verify identities, edge direction, and each fact's evidence, not just graph totals.
- Load the exact same payload again. No logical counts increase. A new supporting excerpt increases evidence for that fact but does not duplicate the edge.
- A rejected input writes nothing. If a database write fails midway through your chosen atomic unit, verify it leaves no partial records for that unit.
- State whether changed file revisions are retained, replaced, or out of scope. Idempotency on unchanged inputs does not imply automatic cleanup after edits.

**If stuck:** Try loading just one fact twice. Which part of its identity changes? Is a display name, timestamp, or chunk-local position being used as a permanent key?
