# 02 · Model the graph before writing an extractor

**Deliverable:** A schema sketch, a short list of ingestion rules, and a hand-built slice in Neo4j. Don't open the [evaluation key](fixtures/evaluation-key.md) until you've annotated the fixtures yourself.

Read [the announcement](fixtures/clinic-announcement.txt) and [the update](fixtures/clinic-update.txt). Highlight explicit facts and their wording. Mark references that are aliases, hypothetical, or outside scope. Start from these questions:

- Who volunteers on a project, and which organization runs that project?
- Where does it currently meet? What do we actually know about a possible move?
- How can two documents support the same fact without duplicating it?

## Design tasks

1. Try four domain labels: `Person`, `Organization`, `Project`, and `Place`. Define a directed relationship for each supported fact type: person volunteers on project, organization runs project, and project meets at place. Draw arrows and choose names you can reuse across all extractors. Lending equipment is outside scope; future possibilities are not current facts.
2. Give each entity an ID distinct from its display name. Decide how to recognize `M. Chen` as `Maya Chen` in this fixture without merging everyone who shares a surname or initials. Define what happens with an ambiguous alias. Define a fact key from canonical IDs and relationship type so repeated statements converge.
3. Model provenance: keep **all** supporting mentions for a fact, not just the latest. Sketch how you'll query from a relationship to the document, source location, and excerpt. One design keeps domain edges for traversal and uses the same fact key to find separate fact/evidence records. Sketch what a single fact supported by two documents looks like. Evidence should be tied to a specific assertion, not just to one of its entities.
4. Read the [Cypher introduction](https://neo4j.com/docs/cypher-manual/current/introduction/). In Neo4j Browser, create a tiny proof of concept from the announcement only. Write your own query that traverses from a volunteer through the project to its operator; sketch the result first. Keep this hand-built slice separate from your ingestion tests or remove it before you check the pipeline.

**Checkpoint:** Explain why two different sentences can yield one edge and two evidence records, and why a possible future venue should not appear as the current one.

**If stuck:** Draw the volunteer and organizer paths independently. Which node must they share to join the two answers?
