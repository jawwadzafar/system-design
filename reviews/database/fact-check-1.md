PASS

# Fact check: database, round 1 (2026-12-27)

Sources opened as raw page text and searched for the passages below. "ZtP" is Zero to Prod, "Why databases exist". "Unlisted" means I verified the claim at a source the ledger does not name.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A database keeps data on disk and finds it again; code sends queries, not file operations | Intro, summary | supported | ZtP | |
| 2 | Memory is emptied when a program stops; disk keeps data without power; a list in memory is lost on restart | Memory and disk | supported | ZtP, "variables vanish the moment it stops" | |
| 3 | A plain file can lose a write when two save at once, or be left half written | same | supported | ZtP, Problems 1 and 2 | |
| 4 | A database is built to handle both | same | supported | ZtP, durability and concurrency table | |
| 5 | Relational databases keep tables of rows and columns | Tables | supported | PostgreSQL tutorial, Concepts | |
| 6 | Primary key: different in every row | Tables | supported | ZtP, "PRIMARY KEY, so the database enforces uniqueness" | |
| 7 | SQL is the language for querying relational databases | SQL | supported | ZtP | |
| 8 | The `INSERT` and `SELECT` statements | SQL | supported with a wording fix | PostgreSQL "Populating a Table" shows the column-list form. The `INSERT` gives no `id`, so it works only if the database assigns ids, which the page never says | Add one line: "The database gives the new row its id." |
| 9 | The first adds a row, the second reads one | SQL | supported | PostgreSQL tutorial | |
| 10 | An index finds row 42 without reading every row | Step 2 | supported | ZtP, "indexes that find one row among millions without reading them all" | Add "indexes" to that ledger row |
| 11 | JSON is a plain text format for data | Step 4 | supported | Standard definition | |
| 12 | PostgreSQL and MySQL run as their own programs | Which database | supported | SQLite "When to use", client/server engines; ZtP, "a separate server" | |
| 13 | SQLite keeps the database in one file and runs inside your app's program | same | supported (second half unlisted) | SQLite "About": "an in-process library", "does not have a separate server process", "contained in a single disk file" | Add https://www.sqlite.org/about.html to the ledger |
| 14 | All three are relational | same | supported | ZtP kinds table | |
| 15 | Non-relational, often called NoSQL, stores documents or name and value pairs | same | supported | ZtP, key-value and document rows. The word "NoSQL" is common usage, not in that page | |
| 16 | Start with a relational one unless there is a clear reason | same | own inference | Reasonable; ZtP gives PostgreSQL as the usual default. Written as advice | |
| 17 | A laptop sleeps and usually has no public address | The limit | supported | MDN web server, dedicated server is more available with a fixed address | |
| 18 | Book 1 step 12 explains indexes and surviving a crash | Go deeper | supported | `content/blocks/how-databases-work.md` | |
| 19 | Picture: query, one row, orders table, disk | picture-5 and alt text | supported with a wording fix | The picture's table has a third row (43, carrot cake) that the page's table lacks | Make the two tables match |

## Ledger

- The four listed rows are reachable and support what they are listed for. "partial read" is consistent with what I did.
- No `research/database/` notes exist, so access levels cannot be compared with a research log.
- "In-process" (claim 13) needs the SQLite "About" page added.

## Links

All four ledger links return 200. The image and `../blocks/how-databases-work.md` exist.

## Not checked

The picture was checked from its text and drawing script, not rendered. The queries were not run.

## Outside the fact check

`scripts/check-content.py` reports "slug must match the file and be listed in content/books.json" for this page. It must be clean before publishing.
