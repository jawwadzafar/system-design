**Verdict: FAIL**

Staff review 1 of `content/decisions/add-search.md`. SQL run on a throwaway PostgreSQL 16 container.

## Errors

### E1. Following the backfill advice can leave every old row unsearchable
"The trigger fills it only when a row is written, so update your old rows in batches." This is false for `tsvector_update_trigger`: on UPDATE it recomputes only when `title` or `body` is named in `SET`.

Run locally with the printed trigger, on a row that existed before it:

| Statement | `search` afterwards |
|---|---|
| `UPDATE note SET id = id` | empty |
| `UPDATE note SET search = NULL` | empty |
| `UPDATE note SET tenant_id = tenant_id` | empty |
| `UPDATE note SET title = title` | filled |

Scenario: a reader writes a batch loop that "touches" rows. It reports every row updated, and search silently never finds an old note.

Smallest fix: say "The trigger fills it on insert, and on an update that sets `title` or `body`. Backfill old rows in batches with `UPDATE note SET title = title WHERE id BETWEEN ...`, and switch users to the new search only when no row has an empty `search`."

### E2. A folder rename never reaches the index, or versions stop protecting it
The indexer writes with "the row's version" and the engine "refuses older versions". The next paragraph says renaming a folder means indexing every note in it. The rename does not change any note's version.

- If the engine requires a strictly higher version (Elasticsearch `version_type: external`), every reindexed note is refused and the old folder name stays. "Compare IDs and versions" cannot detect it, because both sides match.
- If it accepts equal versions (`external_gte`, which Elastic says to use with care), two reads of the same note version with different folder names can land in either order.

Smallest fix: add "Raise the version of every note whose document changes, including for a folder rename." Or narrow the advice: copy into the document nothing that lives outside the row.

### E3. The indexer can read stale data and keep it for ever
"The indexer then reads that row from the database ... If the row is gone, it deletes the document." The page also sends readers to a read replica. An indexer pointed at a lagging replica gets the message for a new note, finds no row, deletes (indexes nothing) and acknowledges. For an edit, it writes the old version and acknowledges. No later message repairs it.

Smallest fix: "reads that row from the primary database". Also say that a delete carries its version from the message, since the row that held it is gone (the outbox row for a delete needs old version plus one).

### E4. The permission defence can return "nothing found" for notes the user may see
The defence filters by tenant in the engine, then checks the returned IDs in the database, and says "A page may come back short." Scenario: a tenant has 100,000 notes and a contractor may see one folder of 200. A search for "delayed parcel" returns the engine's top 20 from the whole tenant, none permitted. The page is empty although matching notes exist. That is the outcome the page warns against under "Search is down".

Smallest fix: "also filter in the engine by the folders the user may see (copied into the document), keep the database check as the last word, and fetch further results until the page is full." At minimum say the page can come back empty when the user may see little of the tenant.

### E5. "A search with very many matches can slow your writes"
I found no support for this in the page's notes, and the PostgreSQL GIN page describes the reverse: a large pending list from writes slows searches, and the write that triggers cleanup is slow ([GIN, fast update](https://www.postgresql.org/docs/current/gin.html)). A reader would look for slow writes in the wrong place.

Smallest fix: delete the sentence. The sentence before it already says searches share the machine.

## Gaps

- **Weights are not possible with the printed SQL.** The table says try "Weights and sorting in the database", but `tsvector_update_trigger` cannot apply `setweight`. In my run, a title match and a body match scored the same (0.099). Add one line: weights need your own trigger function or a generated column.
- **The trigger method is marked obsolete** by the manual in favour of stored generated columns ([12.4.3](https://www.postgresql.org/docs/current/textsearch-features.html)). The trigger is still a reasonable choice for an existing large table, since adding a stored generated column rewrites it. Say which and why in one sentence.
- **The 1 MB limit breaks saves, not only search.** With this trigger an oversized document makes the INSERT or UPDATE fail, and a backfill batch with one such row fails whole.
- **The third signal is missing from the picture.** The table has three signals (ranking, load, missing feature). The picture, short answer and self-check 1 have two. A reader who needs a missing feature and finds no extension passes both questions and lands on "keep search in the database". Add "or lacks a feature you need" to the first question or the short answer.
- **Delete markers during a long rebuild.** "Check how long your engine remembers it" is right but gives no test. Say the marker must outlive the longest gap between reading a row for the copy and writing it, retries included. Elasticsearch's default (`index.gc_deletes`, 60 s as I remember it; not checked here) is short for a throttled copy with retries.

## Notes

- "Who may see a row is an ordinary condition" but the SQL shows only the tenant. A per-user rule (join or `EXISTS`) is what "lost permission" needs.
- `ts_rank` with default settings does not allow for document length. This could sit beside the rare-word limit.
- Arithmetic checked: 10,000 s is 2.8 hours. It excludes catch-up and compare time, and "at least" covers that.
- The ranking claim (no collection-wide information, so no extra weight for rare words) is sound.
- The query as printed returns the expected note, and `CREATE INDEX CONCURRENTLY` works outside a transaction.
- The rebuild order (create, dual feed, copy, compare, move alias, keep the old one fed) is sound once E2 and E3 are fixed.
