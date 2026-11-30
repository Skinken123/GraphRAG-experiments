# Fixture evaluation key

Annotate the inputs yourself first. This is a checklist of expected results, not input for your pipeline. Keep this file out of model prompts and ingestion directories.

## Clinic development set

`A` = `clinic-announcement.txt`; `U` = `clinic-update.txt`. Line numbers are 1-based (including title and blank line). Use PDF page locators instead for the PDF variant.

| Subject | Predicate (plain English) | Object | Direct supporting mentions |
| --- | --- | --- | --- |
| Harbor Library | runs | Fix-It Clinic | A:3, U:3 |
| Maya Chen | volunteers on | Fix-It Clinic | A:4, U:5 (interpret the alias using U:4) |
| Jon Bell | volunteers on | Fix-It Clinic | U:6 |
| Fix-It Clinic | meets at | Pier Hall | A:5, U:7 |

Expect **4** distinct domain facts, **5** distinct endpoints across them, and **7** direct supporting mentions. The alias note (U:4) is identity context, not a separate domain fact or a direct mention of volunteering. A:6 is an out-of-scope lending fact; U:8 does not establish a second current venue. Your graph may have additional provenance/alias records; don't include those in the domain counts.

For the clinic, expect two distinct volunteers. Both have a two-hop path through the Fix-It Clinic to Harbor Library. The current venue is Pier Hall only. Pier Hall has two direct supporting mentions; Jon Bell's volunteering has one.

## Garden holdout — open after annotating it

Expect three distinct facts, supported respectively by lines 3, 4, and 5: Riverside Club runs Seed Swap, Leila Ross volunteers on Seed Swap, and Seed Swap meets at Cedar Room. Line 6 does not make Omar Shah a current volunteer. If you tune against this notice, treat it as another development document and create a new holdout.
