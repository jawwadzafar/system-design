# Fact-check: counting (step 64), round 1

**FAIL**

One claim is not supported (row 41), one result of our own run has no record (row 53), and the 'ours' list is incomplete. The outside facts otherwise hold, Canva, HyperLogLog and Count-Min included.

Counts: 21 supported, 6 supported with a wording fix, 1 not supported, 1 could not verify, 24 own inference (53 claims).

## Fixes that matter most

1. Reword 'about use, not size' (row 41).
2. Record the PostgreSQL run in the research notes, or cut its results (row 53).
3. Make the default agree: the short answer says stored total; the summary, table and picture say count first (rows 1, 10).
4. Attribute the once-a-second figure to Firestore's sample code comment (row 24).
5. Complete the 'ours' list (rows 5, 9, 21, 41, 47).

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Keep records, totals are rebuildable copies; default is record plus stored total in one transaction | Short answer | own inference | Listed. Conflicts with the summary, table and picture, which start at counting when asked | State one default: either count when asked (summary, table, picture) or stored total (short answer) |
| 2 | Batch or split a contended total; estimate distinct visitors when exact costs too much | Short answer | own inference | Listed (advice, picture). Holds |  |
| 3 | Money is never estimated; work it out from records | Short answer | own inference | Listed. Holds |  |
| 4 | Counter versus event; a bare counter cannot be checked | In plain words, mermaid | own inference | Doorman listed. Holds |  |
| 5 | Events win over totals; reset total from them | In plain words | own inference | Not in the list. Holds only if events are complete, which line 226 says | Add to the list |
| 6 | Exact count in PostgreSQL visits rows because transactions see different rows; so it slows as rows pile up | In plain words | supported | Wiki Slow Counting: MVCC, must walk rows; WHERE with an index limits them |  |
| 7 | One stored total makes changes wait | In plain words; Costs | supported | PostgreSQL Transaction Isolation: second updater waits for the first to commit or roll back |  |
| 8 | Display may be old or wrong; money must be exact and traceable; one stream feeds both | First: what for | own inference | Listed. Holds |  |
| 9 | Setting from events repeats safely; adding doubles | First: what for | own inference | Not in the list. Holds only over the same set of events | Say 'from the same events'; add to the list |
| 10 | Method table: five methods, what each gives, when to choose | Table | own inference | Listed. Split reads cost more: AWS sharding, Firebase. 'Move down only when measured' does not fit money, which the picture sends straight to totalling from events | Say the top-down rule is for display numbers, or after the money question |
| 11 | HyperLogLog estimates distinct values; two can be merged | Then: how | supported | Paper: abstract; footnote 4 (register-wise maximum). Redis PFMERGE |  |
| 12 | Count-Min estimates per-item frequency; never reads low if you only add | Then: how | supported | Cormode Theorem 1, non-negative case: estimate is at least the true value |  |
| 13 | DynamoDB says its atomic counter can count twice on retry | Retry | supported | AWS WorkingWithItems, Atomic counters: not idempotent, retry risks a double update |  |
| 14 | SQL counts an id once; one statement, both changes or neither; primary keys | Retry SQL | supported | Semantics agree with Transaction Isolation on ON CONFLICT. Not executed by me. psql variable syntax |  |
| 15 | The id is made once and resent unchanged | Retry | own inference | Listed. Holds |  |
| 16 | Same check covers redelivery; mark done after commit | Retry | own inference | Listed. Holds |  |
| 17 | Repeat leaves HyperLogLog unchanged; Count-Min counts it again | Retry | supported | Paper: observables ignore replications. Cormode: each update adds to cells |  |
| 18 | Picture, alt text, SVG title and description | Picture | own inference | Listed. Branches match alt text. The SVG description omits the box's 'and an estimate will do'. Read as source, not rendered | Add that condition to the SVG desc |
| 19 | Events and ids take space; a deleted id counts again | Costs | own inference | Listed. Holds |  |
| 20 | Put the total last in the transaction | Costs | own inference | Listed. Holds: shortens the lock |  |
| 21 | Later totals lag; sketches lose the list; two copies need checking; cache is older still | Costs | own inference | Only partly listed (the lag, the lost list and the two records are not). Hold | Add to the list |
| 22 | Recompute grows with events; keep closed periods and their events | Costs | own inference | Listed. Holds |  |
| 23 | 5 ms lock gives at most 200 additions a second | Rough numbers | own inference | Supposed; 1 / 0.005 = 200. Listed |  |
| 24 | Firestore's guide says each shard takes about one update a second; 10 shards give 10x | Rough numbers | supported with a wording fix | 10x is in the prose. 'Once per second' appears only in a comment in the Python sample code, without 'about'. Google's current Firestore best-practices page says the single-document rate depends highly on workload | 'A comment in the sample code of Firestore's counter guide puts it at once a second'; consider adding that Google says to load-test |
| 25 | 1,000 views/s x 100 B = 86.4 million events, 8.64 GB a day | Rough numbers | own inference | Arithmetic correct. Listed |  |
| 26 | Reddit 2017: a million 8-byte ids is 8 MB against 12 KB | Rough numbers | supported | Reddit post, r/pics paragraph |  |
| 27 | Standard error about 1.04/sqrt(m); typical miss, not a limit | Rough numbers | supported | Paper abstract and after Theorem 1 (mean-square sense, asymptotic, ideal hashing) |  |
| 28 | Four times the slots halves it | Rough numbers | own inference | Follows from 1/sqrt(m). Listed |  |
| 29 | Redis: 0.81%, up to 12 KB; about 8,100 on a million | Rough numbers | supported | Redis HyperLogLog page; 0.0081 x 1,000,000 = 8,100 |  |
| 30 | Count-Min: 0.1% of all counts; 10,000 on 10 million; useless for an item with 50 | Rough numbers | supported with a wording fix | Theorem 1 bounds the over-read; 0.001 x 10,000,000 = 10,000. It is a ceiling, not the miss you will see | 'The bound on its miss depends on...'; 'the guarantee says nothing useful for one with 50' |
| 31 | Drift; check total against count in one statement | Repair | own inference | Listed. Holds (one snapshot). 'Cheap' means simple, not inexpensive: it counts every event | Say 'easy to get right' |
| 32 | Unlocked repair can lose an addition; FOR UPDATE first fixes it; Read Committed, existing row; writers wait | Repair SQL, self-check 3 | supported | Transaction Isolation: a blocked command re-reads the target row only; a new statement takes a new snapshot |  |
| 33 | Canva describes a usage count that decides payments | Wrong events | supported | Canva, introduction: creators are paid on usage |  |
| 34 | Problems: new event type wrongly counted, source never connected, wrong category; hand repair slow | Wrong events | supported | Incident handling: overcounting, undercounting, misclassification |  |
| 35 | Moved from incrementing to recomputing from deduplicated events; most wrong totals fixed by rerunning | Wrong events | supported with a wording fix | Reduced operational complexity: rerun fixes most, provided source data stays accurate | Add 'as long as the source events are right' |
| 36 | Keep raw events; compare with the source system | Wrong events defence | own inference | Listed. Canva's backup and source-accuracy remarks agree |  |
| 37 | Offline phone changes Monday; store both times; close a period, adjust later | Late events | supported with a wording fix | Listed. Holds, but the page's SQL stores only now(), the arrival time | Say the SQL records arrival only, or add a happened-at column |
| 38 | TikTok 2020: stream behind by millions; 0 views while composing; 225,611 hashtags | Missing count | supported | Post: backlog of some millions; Compose screen; figure as stated |  |
| 39 | Each attribute written about 150 times, once per country; fixes: slower search, lag monitoring | Missing count | supported | Post: nearly 150 times; fallback search; more monitoring |  |
| 40 | Show 'not available' or last figure with time; alarm on lag | Missing count defence | own inference | 'Not available' listed; alarm follows TikTok's monitoring. Holds |  |
| 41 | 'Exact or estimated is about use, not size' | Going deeper | not supported | Reddit gives size as its reason: exact sets cost too much memory and CPU at scale, with near-real-time display. Canva never weighs an estimate. So the two posts do not show this, and it is not in the 'ours' list | 'Use decides whether you may estimate; size decides whether you need to.' List it as ours |
| 42 | Reddit: Kafka, one consumer judges the view, another adds to Redis HyperLogLog, saved to Cassandra | Going deeper | supported | Reddit post: Nazar, Abacus, periodic writes |  |
| 43 | Canva chose exact recomputation; both are large | Going deeper | supported | Canva: billions of usages a month; Reddit: posts with over a million viewers. 'Chose' over an estimate is not discussed by Canva | See row 41 |
| 44 | Hourly visitor numbers cannot be added; sketches merge | Going deeper, self-check 2 | supported | Paper footnote 4; 'not adding' listed |  |
| 45 | Canva: a single sequential worker stalled on bad records | Going deeper | supported | Processing delay: stuck for various reasons, unexpected data one example |  |
| 46 | Set unreadable events aside, count them, do not call the total final | Going deeper | own inference | Listed. Holds |  |
| 47 | 'Exactness need not be slow'; delay from over a day to under an hour; storage down over half | Going deeper | supported with a wording fix | Figures match. The gain came with a move to an OLAP warehouse (Snowflake), which Canva says added infrastructure complexity. The heading is ours and unlisted | Name the warehouse move; add the heading's lesson to the list |
| 48 | Label the screen figure provisional | Going deeper | own inference | Listed. Holds |  |
| 49 | PostgreSQL keeps a table estimate in its catalogue, as fresh as the last analyse | Going deeper | supported with a wording fix | Wiki Count estimate: pg_class.reltuples is updated by VACUUM, ANALYZE and some DDL such as CREATE INDEX; whole table only | 'as fresh as the last vacuum or analyse' |
| 50 | Self-check answers 1 and 2 | Check yourself | own inference | Follow from the body. Listed |  |
| 51 | Reading list: descriptions and how much was read | Read or watch | supported | Matches the log; lengths labelled as estimates |  |
| 52 | Ledger preamble: no video, figures unseen, docs as of December 2026, notes kept in the repository | Sources | supported | Log agrees; research/counting exists |  |
| 53 | We ran the SQL on PostgreSQL 16: 16 clients, 16,000 attempts, 500 ids, total 500; locked repair lost nothing in three runs, unlocked lost in all three | Sources | could not verify | research/counting has no run log. A script of this shape is in a temporary directory, with no saved output. I may not run SQL | Put the run log (version, script, output) in the research notes, as other pages do, or cut the two result sentences |

## Ledger

- Access levels match the research log. No claim rests on memory or a summary alone. No talk is implied watched.
- I read the whole text of the Reddit post (archived copy) and of the Canva post: both may be raised to full text read (figures not seen), fact checker, round 1.
- Firebase row: 'problem and solution' does not cover where the once-a-second figure sits (sample code) or the read cost (Limitations). Name both. The research note saying the figure is also in the prose is wrong.
- Canva row and reading list: add the year, 2024 (published 12 April 2024).
- 'Ours' list: missing events-win-over-totals, repeat-safe recomputation, the lag label, the lost list, two records of one fact, 'about use, not size' and 'exactness need not be slow'.
- No copied passages or figures found. The incident is first-party.

## Links

All external links returned 200 on 26 December 2026. The TikTok address redirects to the same post without the /en-us/ segment. Reddit's original address now redirects to a news index, so the archived copy is justified. The relative page links and the SVG exist.

## Not checked

- The SQL and the concurrency run: not executed (my shell use is limited to fetching and extracting).
- The SVG was read as source, not rendered.
- Figures in the sources were not viewed.
