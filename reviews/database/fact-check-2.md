PASS

# Fact check: database, round 2 (2026-12-27)

Scope: round 1 fixes, changed sentences, `picture-5.svg`, ledger. Sources fetched again as page text.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "the database gives it an `id`" | SQL | supported with a wording fix (optional) | True when the `id` column is set up to number rows itself; a plain PostgreSQL primary key column is not. The page does not show the table definition | "the database, set up to number the orders, gives it an `id`" |
| 2 | Index finds one row without reading every row | Step 2, ledger | supported (fix made) | Zero to Prod, "indexes that find one row among millions without reading them all"; ledger row now says indexes | |
| 3 | SQLite runs inside the application's program, one file | Which database | supported (now listed) | SQLite About, "in-process library", "does not have a separate server process", "single disk file" | |
| 4 | Picture table matches the page table (rows 41, 42) | picture-5 | supported (fix made) | SVG and page | |
| 5 | On a laptop, customers cannot rely on it: it sleeps, usually no public address | The limit | supported | MDN "What is a web server?", dedicated server and fixed IP passage | |

Count: 4 supported, 1 wording fix, 0 not supported, 0 could not verify.

## Ledger

All five rows open and support what they are listed for. "partial read" matches. No research log exists to compare.

## Links

All 5 external links return 200; the image and the Go deeper file exist.

## Not checked

Picture not rendered; queries not run. Unchanged claims were not re-verified line by line.

## Outside the fact check

`scripts/check-content.py` still errors: "slug must match the file and be listed in content/books.json". Fix before publishing.
