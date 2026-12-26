**Verdict: PASS**

Staff review 2 of the revised `content/decisions/add-search.md`. All five errors are fixed and I found no new error in the changed text.

## Errors from review 1

| Error | Status | What I checked |
|---|---|---|
| E1 backfill can fill nothing | Fixed | The page now states when the trigger fills the column and prints `SET title = title`, which filled it in my PostgreSQL 16 run. |
| E2 folder rename against versions | Fixed | Every note whose document changes gets a higher version and an outbox row. |
| E3 indexer reading a lagging replica | Fixed | It reads from the primary, the delete takes old version plus one from the message, and the rebuild copy also reads the primary. |
| E4 empty page after permission filtering | Fixed | The engine filters by tenant and allowed folders, the database has the last word, and results are fetched until the page is full. A moved note is reindexed. |
| E5 searches slowing writes | Fixed | Sentence removed. |

## Changed text

- **Generated column.** Correct: the manual calls the trigger method obsolete, and adding a stored generated column rewrites an existing table. The advice to use one, or your own trigger function, for weights is sound.
- **Folder filter.** Sound for permissions granted by folder, which is the page's example. See the first note.
- **Picture.** Three questions now agree with the table, short answer, summary and self-check 1. I checked the SVG coordinates, not a rendering.
- **Delete marker lifetime, 1 MB consequence, `EXISTS` for per-user rules.** Correct.

## Notes (none blocks publishing)

- If a single note can be shared with someone outside their folders, the folder filter hides it. A half sentence would cover this: "and any notes shared with them directly".
- "No row has an empty `search`" means `IS NULL`. A note made only of common words gets an empty, non-null value, so a reader testing for `''` would never finish. Writing "no row has a null `search`" removes the doubt.
- "Fetch further results until the page is full" should also stop when the engine has no more.
- A generated column or trigger function with weights needs `to_tsvector` with the language named and `coalesce` for empty columns. The page only points that way, which is enough here.
