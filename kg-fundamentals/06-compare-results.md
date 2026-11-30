# 06 · Compare the three pipelines

**Deliverable:** An evaluation log with candidate previews, graph/query checks, and a short recommendation about which track to use and when.

## Set up a fair comparison

1. Before looking at outputs, annotate the [announcement](fixtures/clinic-announcement.txt) and [update](fixtures/clinic-update.txt): write down each unique directed fact and every supporting mention. Check your annotation against the [evaluation key](fixtures/evaluation-key.md). Don't feed the key into any extractor. Use these two documents to develop and debug; set aside [the garden notice](fixtures/garden-notice.txt) until your rules, prompt, and fallback policy are fixed.
2. Run all three tracks on the same text fixtures and then on the same held-out fixture. Annotate the holdout before seeing its outputs. Use the same chunking, schema, alias policy, validation, and query suite within a comparison; log any unavoidable differences. Compare candidate outputs without touching Neo4j first. For graph runs, start with an empty **practice** graph each time (separate Compose instances with different ports/volumes, or a snapshot/test setup you can restore). Don't combine tracks in one graph: later runs would inherit earlier answers.
3. Repeat with the PDF version substituted for the text update. Treat that as a format comparison, not new unseen facts. Use the same model/settings for the LLM-only and hybrid comparison and log each version. Try repeating model runs to see whether their candidate sets change. To test loader idempotency, re-ingest a **saved** accepted payload separately from rerunning the extractor.

## Record results for each dataset and track

| Measure | What to record |
| --- | --- |
| Unique facts | True positives, false positives, and misses, comparing canonical subject–predicate–object triples against your annotations |
| Precision and recall | Precision = correct predicted facts / predicted facts; recall = correct predicted facts / expected facts. Mark a zero denominator as N/A. |
| Evidence | Correct supporting mentions found, missing mentions, and bad quotes or locators. Count multiple mentions of the same fact here, not in fact precision. |
| Operational cost | Wall-clock time, LLM calls, tokens and estimated API cost (if applicable), or local runtime/hardware. Log a cold start separately if relevant. |
| Behavior | Duplicates on replay, unexpected model variation, rejections, and query pass/fail results |

For at least one error, trace the source → chunk → candidate → validation → graph path. Identify where it first went wrong, propose one fix, and say how you'd verify it on a fresh fixture. Don't conclude one track is universally best from a few tiny documents.

**If stuck:** If all three tracks miss the same fact, check the shared reader and validator before changing a regex or prompt.
