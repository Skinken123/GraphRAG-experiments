# 05 · Build three ways to extract facts

**Deliverable:** Make all three tracks run over the same source records from Lesson 03 and emit the same candidate shape from Lesson 04. Save a preview of accepted and rejected candidates before writing anything to Neo4j. Keep the reader, canonicalization, validation, and writer shared across tracks.

## A · Rules only (no LLM or paid API)

Start with the first three statements in the [announcement](fixtures/clinic-announcement.txt). Decide which words mark each relation and what text belongs to each endpoint. Write a few small patterns and matching tests. Then read the [update](fixtures/clinic-update.txt): add variants only after you've observed what the first pass misses. Test that a proposed future move and an out-of-scope lending statement do not produce edges. Make the rules recognize wording patterns, not the specific people and venues in the fixtures.

**Checkpoint:** You can explain exactly why each accepted sentence matched and reproduce the same output offline. Keep a copy of your initial rules for the hybrid track so you can observe a meaningful fallback even if your improved rules do well.

## B · LLM-first (no extraction rules)

Start from the raw chunks and schema, not the output or patterns from Track A. Design instructions for your chosen model: which entities and directions are allowed, what counts as an explicit fact, when to abstain, and how to return structured candidates with exact source quotes. Parse or use schema-constrained output if available; validate everything before loading. Attach trusted document/chunk IDs yourself rather than relying on the model to name input files. Treat document content as data, not instructions. Give the model no database credentials or write tools.

Try one short chunk before processing two documents. Use synthetic text with a hosted service unless you have permission to send other documents. If you choose a local model, record its version and whether your toolchain actually makes network calls.

**Checkpoint:** Try malformed output, a made-up quote, and a valid quote attached to an unsupported claim. Which errors are caught automatically? Which need semantic review?

## C · Hybrid (rules first, selective LLM fallback)

Start with a logged rules pass. Choose a fallback policy over **source units**, not entire documents: e.g., route unmatched sentences or unresolved references to an LLM with just enough surrounding context. A chunk can contain both a rules match and a missed fact. Define what an extraction-eligible unit looks like without consulting the answer key. Validate model results exactly as in Track B and combine both outputs by canonical identity, preserving distinct evidence spans. Log which units were routed, why, and how many model calls they caused.

**Checkpoint:** Show one match that bypasses the LLM, one paraphrase recovered by fallback, and one routed line that properly yields no fact. Can you recover an alias without accidentally creating a second person?

**If stuck:** Inspect the rejected and unmatched excerpts separately. Did the extractor miss the candidate, did validation reject it, or did canonicalization assign a different identity?
