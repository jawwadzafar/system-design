FAIL

# Fact check 3: database (2026-12-27)

Scope: sentences changed since round 2, sources fetched again.

Claims by verdict: 4 supported, 1 not supported, 1 own inference.

| Claim | Verdict | Source and passage | Fix |
|---|---|---|---|
| SQL is the language for querying relational databases | supported | PostgreSQL tutorial, "The SQL Language" | none |
| The first statement adds a row; a database set up to number orders gives it an `id` | supported | Tutorial 2.4 for INSERT; numbering is stated with its condition | none |
| The second reads one row; `*` means all columns | supported | Tutorial 2.5: "* is a shorthand for all columns" (not the page in the ledger) | see below |
| Ledger: tutorial-populate is used for "INSERT and SELECT" | not supported | That page is "2.4. Populating a Table With Rows". The string SELECT occurs 0 times. SELECT is on 2.5, Querying a Table. Round 2 missed this | see below |
| The limit: on a laptop, customers cannot rely on it | supported | MDN What is a web server?: a dedicated server is more available and can keep one IP address | none |
| "The server and database are built" | own inference | Summary of pages 4 and 5 | none |

## Required fix

Replace the second ledger row with these two:

`| [PostgreSQL tutorial: Populating a table](https://www.postgresql.org/docs/current/tutorial-populate.html) | partial read | INSERT |`

`| [PostgreSQL tutorial: Querying a table](https://www.postgresql.org/docs/current/tutorial-select.html) | partial read | SELECT, and * for all columns |`
