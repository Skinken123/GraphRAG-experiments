# 02 · Model the graph before writing an extractor

In Lesson 01 you set up an empty Neo4j database. Now you'll decide what belongs in it and enter a few records by hand to see whether your design can answer a question. **You're not writing a Python extractor, importing PDFs, or storing evidence in Neo4j yet.** For now, keep your design in a notes file such as `work/lesson-02-notes.md`.

The worked examples below use **Map Night**, a made-up example separate from the clinic exercise. Use it to understand the steps, then do them yourself with the clinic documents.

## Step 1 · Turn sentences into a list of facts

Read the [clinic announcement](fixtures/clinic-announcement.txt) and the [clinic update](fixtures/clinic-update.txt). For each relevant sentence, write the source line and decide what to do with it. A fact has three parts: **subject → what it does → object**. For example, “Hilltop Library runs Map Night” becomes **Hilltop Library → runs → Map Night**.

| Example source sentence | What I'd write in my notes |
| --- | --- |
| “Hilltop Library runs Map Night.” | Keep: Hilltop Library → runs → Map Night. |
| “Map Night is organized by Hilltop Library.” | Keep: same fact, different wording and another piece of evidence. |
| “Map Night might move to Oak Hall.” | Skip as a current venue: it mentions a possibility, not where the project meets now. |
| “The club donated some pencils.” | Skip: donations are outside the scope of this graph. |

For the clinic, keep only facts about **who volunteers, who runs the project, and where it currently meets**. Mark any sentence that explains a nickname or abbreviation as *identity context*: it can help interpret a fact but isn't itself one of those three facts. Use the [evaluation key](fixtures/evaluation-key.md) only after you've made your own list.

## Step 2 · Sketch the nodes and arrows

A **node** is a thing, a **label** says what kind of thing it is, and a **relationship** is a named arrow between two nodes. For example:

```text
[Organization: Hilltop Library] --ORGANIZES--> [Project: Map Night]
```

Read the arrow from left to right: “Hilltop Library organizes Map Night.” If the document says “Map Night is organized by Hilltop Library,” the arrow still goes the same way. The name `ORGANIZES` is a design choice; what matters is that you use it consistently.

**Your task:** Write three arrow patterns for the clinic using the labels `Person`, `Organization`, `Project`, and `Place`. For each fact type from Step 1, choose a relationship name and decide what label goes at each end. Then draw one concrete clinic example for each pattern using the names you found in the documents.

## Step 3 · Decide when two names mean the same node

Give each node a stable `id` and a readable `name`. For example, Hilltop Library could have the ID `org-hilltop-library` and the display name `Hilltop Library`. If a source explicitly says “Hilltop Lib.” means that same library, both names should resolve to the same ID—not create two nodes. Don't assume names match just because they look similar. If an abbreviation could refer to multiple people, leave it unresolved and note why rather than guessing.

**Your task:** Make a small table with `label`, `id`, `display name`, and `aliases` for the things in your clinic sketch. Find the alias note in the update and record which person ID it points to. You can assign IDs by hand for this exercise; you don't need to automate name matching.

## Step 4 · Separate a fact from its evidence

The Map Night example has **one fact**: Hilltop Library organizes Map Night. Suppose it appears in two files. You still want one `ORGANIZES` arrow, but you want to keep **both quotes** that support it:

| Fact key | Source | Excerpt |
| --- | --- | --- |
| `org-hilltop-library / ORGANIZES / project-map-night` | `announcement.txt`, line 3 | “Hilltop Library runs Map Night.” |
| Same key | `update.txt`, line 5 | “Map Night is organized by Hilltop Library.” |

The **fact key** is a way to identify the same assertion across sources: subject ID + relationship type + object ID. The **evidence** is a specific mention of that assertion: which document, where in it, and what it said.

**Your task:** Pick one clinic fact that appears in both documents and make a two-row table like the example. Then note how you'd find the quotes from an arrow later. One option is to put the fact key on the arrow and use it to find evidence records with that same key. **Keep this on paper or in your notes for now**; you don't have to implement evidence storage in Browser.

## Step 5 · Test a small piece in Neo4j Browser

Use only **the clinic announcement** for this step. By hand, create the three nodes needed to represent **one volunteer, the project, and its operator**, then connect them with the two relationship types you chose. You don't need to add the venue or the update yet.

Here's a one-hop example with unrelated sample data. Read it to see the syntax; you don't need to run it in your clinic graph:

```cypher
CREATE (:Author {id: 'author-eli', name: 'Eli Park'})
       -[:WROTE]->(:Book {id: 'book-night-maps', title: 'Night Maps'});
```

```cypher
MATCH (a:Author)-[:WROTE]->(b:Book)
RETURN a.name AS author, b.title AS book;
```

`CREATE` adds data; run your creation statement only once because running it again can create duplicates. `MATCH` looks for the pattern without adding anything. `a` and `b` are variable names you can use in `RETURN`. See the [Cypher introduction](https://neo4j.com/docs/cypher-manual/current/introduction/) if you want more examples.

**Your task:** First match each of your clinic relationships on its own. Then write a query that answers **“Which project does this person volunteer on, and who runs it?”** Predict the result before running it. Hint: both patterns must refer to the **same project**. Take note of the IDs you used so you can remove just these practice records or use a fresh practice graph before testing ingestion later.

## You're done when…

- Your notes show which clinic statements you kept or skipped and why, plus the three arrow patterns you chose.
- You can point to a consistent ID for the person mentioned under two names and a single fact with two supporting excerpts.
- Your Browser query returns the volunteer, project, and operator you predicted. You can explain how it got from the volunteer to the operator through the project.
