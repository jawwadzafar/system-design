# Fact check: add-search, round 2

**Verdict: PASS**

No claim is unsupported. Checked 2026-12-26 against pages fetched that day.
SQL was run on a throwaway PostgreSQL 16, stopped afterwards. Scope: the round 1
failures and wording fixes, and claims added or changed since.

Counts (29 claims in scope): supported 19, supported with a wording fix 1, not
supported 0, could not verify 0, own inference 9.

## Fixes (neither blocks the pass)

1. Ledger, "controlling text search and features" row: the page also takes the
   weights limit from the features page ("treat all the input columns alike").
   Add it to "Used for".
2. Optional: the description of a stored generated column rests on the features
   page's note and our test. The manual section it points to (12.2.2) is not in
   the ledger.

## Claims

S = supported, W = supported with a wording fix, I = own inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Add an engine for ordering, load or a missing feature (round 1, claim 2) | Summary, short answer, Q1 | I | The three places now agree with the table | |
| 2 | Picture and alt text include the feature question | One picture | I | SVG text read; matches the page | |
| 3 | No index support "for finding words this way" | In plain words | S | Intro 12.1: LIKE, "no index support". Test: LIKE found 0 rows | |
| 4 | Trigger fills on insert, and on an update that sets title or body | Database | S | Test: updating another column filled nothing | |
| 5 | Manual calls the trigger method obsolete, prefers a stored generated column | Database | S | 12.4.3 note: "obsoleted by the use of stored generated columns" | |
| 6 | Adding such a column rewrites an existing table | Database | S | Test: relfilenode changed | |
| 7 | Trigger above cannot set weights; own function or generated column | Ranking | S | 12.4.3: built-in triggers "treat all the input columns alike" | See fix 1 |
| 8 | Indexer re-reads from the primary; delete uses old version plus one | Changes | I | Sound; in the ledger | |
| 9 | Folder rename raises each note's version and adds outbox rows (round 1, claim 23) | Changes | I | Gap closed | |
| 10 | Ranking can be slow, reads each match's word list; write claim removed (claim 40) | What it costs | S | 12.3.3, last paragraph | |
| 11 | Discord: mostly on demand, hourly fallback (claim 32) | Freshness | S | 2017 post: refresh if dirty; still auto-refreshes hourly | |
| 12 | Oversized document makes the save fail | A limit | S | Test: "string is too long for tsvector" | |
| 13 | One such row fails a whole backfill batch | A limit | S | Test: batch errored, 0 rows filled | |
| 14 | SoundCloud: settings and bulk loading cut the rebuild (claim 35) | Rebuild time | S | 2019 post: "concrete Elasticsearch tweaks" | |
| 15 | Marker must outlive the longest read-to-write gap; check the engine | Copy drifts | I | Sound. Elasticsearch docs: deleted version kept "a short time" | |
| 16 | Filter by tenant, folders and direct shares; check IDs; fetch more | Permissions | I | Sound; folder copy covered by claim 9 | |
| 17 | Counts, suggestions and filter lists can reveal hidden matches | Permissions | I | Sound | |
| 18 | April 1: down about 2 h 20; upgrade halted indexing; deployment cleared routing state | Search is down | S | Availability report, April 1 | |
| 19 | Index reset to an earlier point and re-indexed; current by 23:45 UTC (claim 44) | Search is down | S | Same entry | |
| 20 | Git repositories unaffected | Search is down | S | Same entry | |
| 21 | Scraping overloaded the system in front; searches timed out or failed (claim 45) | Search is down | S | April 27: load balancers saturated, timeouts or errors | |
| 22 | Copy from the primary after starting the double feed (claim 49) | Rebuild | I | Condition now stated | |
| 23 | Notion runs a separate check for blocks deleted during catch-up (claim 50) | Rebuild | S | "a separate phantom-detection step" | |
| 24 | SoundCloud "described in 2019 keeping" (claim 52) | Rebuild | S | 2019 post: compacted Kafka topics, replay | |
| 25 | Slow-changing fields; a moved note is indexed again (claim 55) | Many rows | I | Sound | |
| 26 | Q3: "or had already forgotten it" (claim 57) | Check yourself | S | Follows claim 15 | |
| 27 | Ledger's own-reasoning list (claim 60) | Sources | S | Now covers the indexer design and permissions | |
| 28 | Ledger's account of the PostgreSQL tests | Sources | S | Reproduced | |
| 29 | Ledger use of the features page | Sources | W | See claim 7 | See fix 1 |

## Ledger findings

- Access levels match the research logs.
- The second GitHub post is no longer needed: nothing on the page rests on it.
- Nothing rests on `model memory` or `secondary summary`.

## Link findings

All 17 external links returned 200 (github.blog redirects to blog.github.com).
Internal links and images resolve.

## Not checked

- Claims unchanged since round 1 were not re-verified.
- The SVGs were read as text, not rendered. No Elasticsearch was run.
