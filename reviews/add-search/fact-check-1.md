# Fact check: add-search, round 1

**Verdict: FAIL**

Two claims are not supported (35 and 40). Checked 2026-12-26 against pages
fetched that day; SQL and behaviour tests on a throwaway PostgreSQL 16, stopped
afterwards.

Counts (60 claims): supported 30, supported with a wording fix 11, not
supported 2, own inference 17 (gaps are listed as fixes),
could not verify 0.

## Fixes that matter most

1. **Claim 40.** "A search with very many matches can slow your writes." No
   source says it, and the ledger does not claim it as our reasoning. Cut it.
   If slow searching was meant, the next sentence already covers it. What the
   manual does support about writes is that updating a GIN index tends to be
   slow (GIN chapter, "Fast Update Technique").
2. **Claim 35.** SoundCloud did not report a pipeline redesign. The post
   credits Elasticsearch tweaks (bulk size, primary shard count, translog,
   refresh, replication, merging). The log-backed pipeline is described as
   what they already use. Say "changes to Elasticsearch settings and bulk
   loading".
3. **Claim 23 (versions and folder rename).** A folder rename does not raise a
   note's version. An engine that refuses equal versions (Elasticsearch's
   `external` type requires a strictly higher one) would refuse the reindex.
   If equal versions are accepted, a stale read can overwrite the new folder
   name. Say the version must rise when anything in the document changes, or
   say how renames are ordered.
4. **Claim 49 (rebuild order).** "So nothing falls in between" needs a
   condition: the copy must read data at least as new as the moment the double
   feed started (the primary, not a lagging replica or an older dump).
5. **Claims 44 and 45 (April incidents).** GitHub reset the index and
   re-indexed from that point; it does not say it rebuilt the whole index.
   "Showed no results" comes from a different, preliminary GitHub post that is
   not in the ledger.

## Claims

S = supported, W = supported with a wording fix, N = not supported, I = own
inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Built-in search is one system; index changes in the same transaction | Summary, short answer | S | PostgreSQL triggers section; trigger tested | |
| 2 | Add an engine for bad ordering or load after cheaper fixes | Short answer, Q1 | I | Ledger labels it | The table also lists a missing feature; the short answer, picture and Q1 omit it |
| 3 | Engine holds a copy; log, permission check, rebuild; database is the record | Short answer, In plain words | S | Kleppmann: indexes are not systems of record | |
| 4 | LIKE '%delayed parcel%' misses "Two parcels were delayed" | In plain words | S | Tested: 0 rows | |
| 5 | Manual: no word forms, no ranking, no index support | In plain words | W | Intro 12.1 says so of LIKE and regex, "tend to be slow because there is no index support"; but `pg_trgm` indexes can serve LIKE | "no index support for finding words this way" |
| 6 | Full-text search normalises words and builds an inverted index of places | In plain words | S | Intro 12.1; index types page | |
| 7 | A search reads lists, not every note | In plain words | S | Index types: GIN entry per word with locations | |
| 8 | Picture: delay 1,3; parcel 1,2; depot 1; "delayed parcel" gives note 1; alt and caption | Picture | S | Consistent with the three notes; labelled simplified | |
| 9 | PostgreSQL full-text search, GIN, trigger keeps column current | First: try the database | S | 12.9, 12.4.3 | |
| 10 | SQLite and MySQL have full-text indexes | same | S | FTS5 page; MySQL 8.4 full-text pages | |
| 11 | Extension compares runs of three characters | same | S | pg_trgm: trigram definition | |
| 12 | The SQL works | same | S | Ran as written on PostgreSQL 16 | |
| 13 | tsvector is the normalised word list; filled only on write; backfill in batches; schema-changes page explains both | same | S | Tested: old row found only after update; schema-changes.md covers batches and CONCURRENTLY | |
| 14 | Permission as a query condition: edit, delete, lost permission count from the next search | same | I | Holds on the primary, after commit, with no result cache | |
| 15 | Stay while tests pass and load is carried; small tables may need only an ordinary query | same | I | Labelled "our judgement" | A prefix match may need a `text_pattern_ops` index under non-C collations; optional |
| 16 | Built-in ranking looks at each document, not the collection | Ranking | S | 12.3.3: ranking functions use no global information | |
| 17 | So it cannot weight a rare word | Ranking | I | Follows from 16. Reproduced: one rare and one common word, once each, same `ts_rank` and `ts_rank_cd` | Holds. Listed as ours in the ledger |
| 18 | Write 20 test searches; sort by date where wanted | Ranking | I | Manual mentions modification time as extra ranking input | |
| 19 | Table of signals and first moves | Then: add an engine | I | Ledger labels it | |
| 20 | Replica can lag, so check access on the primary | same | S | Consistent with read-replicas page | |
| 21 | We found no size at which a database stops being enough | same | S | No such figure in the sources opened | |
| 22 | Outbox row, relay, indexer reads the row and writes or deletes | How changes reach it | I | Sound | |
| 23 | Versions make repeats harmless; folder rename means reindexing its notes | same | I | Repeats: holds | Gap: see fix 3 |
| 24 | Decision picture, alt, caption | One picture | I | Matches the text apart from the feature signal (claim 2) | See claim 2 |
| 25 | Engine costs: second system, pipeline, lag | What it costs | S | Follows from the design; refresh delay in Elastic docs | |
| 26 | Rebuilds needed for new text splitting, features, versions | What it costs | S | Notion: "Why we rebuild" | |
| 27 | Step 34 showed dual write: one write lands alone, or two arrive in different orders | What it costs | S | cross-service-transactions.md; Kleppmann on races and partial failure | |
| 28 | Kleppmann argues for one ordered log that the index reads | What it costs | S | Written talk, the proposal after dual writes | |
| 29 | Every write does more work; searches share the machine | What it costs | S | GIN fast update section; general | |
| 30 | Ranking can be slow as it reads each match's word list | What it costs | S | 12.3.3, last paragraph | |
| 31 | Elasticsearch: refresh every second for indexes searched in the last 30 seconds; pipeline time on top | Freshness | S | Near real-time search page | |
| 32 | Discord 2017: refreshed far less and only when a search needed it | Freshness | W | Post: app-controlled refresh on search, **plus** an automatic refresh every hour | "mostly only when a search needed it, with an hourly fallback" |
| 33 | A document's word list under 1 MB | A limit | S | 12.11 (lexemes and positions) | |
| 34 | 20,000,000 ÷ 2,000 = 10,000 s, about 2.8 h; a lower bound | Rebuild time | S | Recomputed (2.78 h); inputs labelled "suppose" | |
| 35 | SoundCloud: **redesigning its pipeline** cut the rebuild | Rebuild time | N | "concrete Elasticsearch tweaks we made" | See fix 2 |
| 36 | Over 720 million documents, week to hour, 5.6, 2019 | Rebuild time | S | Post dated 2019-03-12; 5.6.10 | |
| 37 | Plan about twice the index size | Space | I | Labelled in ledger | "at least"; new analysis can make the new index larger, and disk headroom is extra |
| 38 | Messages may arrive twice or late; version and refuse older | The copy drifts | I | Sound, with the gap in claim 23 | |
| 39 | Stand-in table: a late copy put a deleted row back | The copy drifts | S | Reproduced | |
| 40 | A search with very many matches can slow writes | What it costs | N | Not in 12.3.3 or the GIN chapter; not labelled as ours | See fix 1 |
| 41 | Delete markers; engine may forget them; compare IDs and versions | The copy drifts | I | Elasticsearch keeps a deleted version only for a short time (`index.gc_deletes`) | |
| 42 | Permissions: filter by tenant, check IDs in the database, build previews from rows; short pages; counts leak | Someone sees | I | Sound | Add that suggestions and facet lists from the engine can leak too. "With their text" applies only if results are served from the engine's copy |
| 43 | Discord 2025: queue dropped messages under backlog, moved to a durable queue; index hit about 2 billion and stopped writes | Pipeline stops | S | Redis to PubSub, guaranteed delivery; Lucene MAX_DOC | |
| 44 | April 2026 code search down about 2 h 20; upgrade, later deployment; reset and **rebuilt** from Git, unaffected | Search is down | W | April 1: reset to a point before the disruption, then re-indexing | "reset the index to an earlier point and re-indexed from there". Data was current only by 23:45 UTC, worth saying |
| 45 | Scraping overloaded the system in front of search; parts showed no results | Search is down | W | Availability report April 27: load balancers saturated, intermittent errors and timeouts, up to 65% of searches for some targets. "Showed no results" is in "An update on GitHub availability", which blamed the cluster | Say "searches timed out or failed", or add that post to the ledger |
| 46 | Alert on oldest unindexed change and on index size; show "Search is unavailable" | Defences | I | Labelled in ledger | |
| 47 | An alias names an index and can be moved in one step | Rebuild | S | Aliases page: atomic actions, swap | |
| 48 | Order of rebuild steps and diagram | Rebuild | I | Labelled "Our order of work" | See 49 |
| 49 | Double feed before copying so nothing falls in between; version check protects newer | Rebuild | W | Notion runs live writes to temporary indices while the snapshot is built | See fix 4 |
| 50 | Deletes need their own check: Notion reconciles them separately | Rebuild | W | Notion: a separate step, for blocks that moved between its alive and deleted index families, cleaned "when enabled" | "Notion runs a separate check for blocks deleted during catch-up" |
| 51 | Keep feeding the old index; limit copy speed | Rebuild | I | Labelled in ledger | |
| 52 | SoundCloud **keeps** latest versions in a log and replays it | Rebuild | W | 2019 post: compacted Kafka topics, offset reset | "SoundCloud described in 2019 keeping..." |
| 53 | Elasticsearch cannot change primary shard count in place | Rebuild | S | Index basics: fixed at creation | "Force a rebuild" is a little strong: split and shrink make a new index without rereading the database |
| 54 | Refresh on every write makes a miss rarer at a price; show the saved row | Freshness after edit | I | Sound; refresh does not remove pipeline lag | |
| 55 | Copying access into documents: one group change can reindex thousands; "stable fields such as tenant and folder" | Permissions for many rows | W | Own reasoning | A note can move folder. Say "slow-changing", and that moves must be indexed |
| 56 | Q2 answer | Check yourself | W | Follows claims 22 and 27 | "refusing older versions" inherits claim 23; fine once that is fixed |
| 57 | Q3 answer | Check yourself | W | Matches the test in 39 | Add "or had already forgotten it" after "kept no marker" (claim 41) |
| 58 | Reading list titles, authors, times, links | Read or watch next | S | All resolve; Kleppmann page states 29 minutes; other times are estimates | |
| 59 | Ledger: SQL run on PostgreSQL 16 on a table with those four columns | Sources | S | Reproduced with `id` added as serial | |
| 60 | Ledger: "That built-in ranking cannot weight..." and other own-reasoning list | Sources | W | Covers 2, 14, 17, 34, 37, 46, 48, 51 | Does not list the outbox and versioned-indexer design, the folder-rename and copy-only-what-you-search advice, or "Permissions that change for many rows" for the database side |

## Ledger findings

- Missing row: "An update on GitHub availability" if claim 45 keeps "showed no
  results" (research log I2, partial read).
- Access levels match the research logs. The Elastic "index basics" row is
  logged only inline in the findings, not in the access table (researcher may
  add it). I read the passages the rows name; no level needs raising.
- "Edited talk" for Kleppmann is right: the page says it is an edited
  transcript. No video is implied to have been watched.
- Nothing rests on `model memory` or `secondary summary`.
- The SoundCloud row's use, "Rebuild by replaying a log; the rebuild times",
  is right; the body sentence (claim 35) is what misreads it.

## Link findings

All external links in the ledger and reading list returned 200. github.blog
redirected to blog.github.com. Internal link targets exist.

## Honesty rules

No long copied text or copied figures. Numbers carry conditions. Incidents are
first-party. The one worked number is labelled as an assumption.

## Not checked

- The two SVGs were read as source (text, arrows, coordinates) but not
  rendered: headless rendering did not produce an image here. The Mermaid
  diagram was read as source only.
- Discord and Notion results figures are not on the page, so were not checked.
- No Elasticsearch was run; version and delete-marker behaviour rests on its
  documentation.
