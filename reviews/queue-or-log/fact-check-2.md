**Verdict: PASS** (make fixes W1 to W4 before publishing; none blocks)

Fact check, round 2, of `content/decisions/queue-or-log.md` and its two SVGs, 2026-12-26.
Scope: round 1's unsupported, unverifiable and wording-fix claims, and claims added or
changed since. Untouched claims were not re-checked.

42 claims: 30 supported, 3 supported with a wording fix, 8 own inference, 1 could not
verify, 0 not supported.

## Fixes that matter most

- **W1 (row 76).** The ledger says we ran "a claim swept and retried until it failed".
  The run log in the research notes records that the sweep and the requeue ran, not a
  retry until failure. Add that result to the log, or cut "and retried until it failed".
- **W2 (row 52).** "RabbitMQ documents that setting" has no setting to point back to.
  Name it: "Prequel found no prefetch setting that stopped it" and "RabbitMQ documents
  the prefetch count as a limit on unacknowledged messages".
- **W3 (N20).** `transaction_timeout` and its version have no ledger row that says so.
  Add PostgreSQL's "Client Connection Defaults" (partial read: the timeout entries,
  opened by this check), or add the version to the PlanetScale row's "Used for".
- **W4 (N16).** The Consumer Prefetch link goes to the repository's front page. Point it
  at https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/consumer-prefetch.md

## Round 1 items

| # | Claim | Verdict now | Basis |
|---|---|---|---|
| 7 | A published message "need not know" its receiver | supported | Fixed as asked |
| 9 | River named as Leach's own job queue | supported | Fixed |
| 14 | Waiting again five to six minutes after the claim | supported | Arithmetic |
| 17 | `transaction_timeout`, PostgreSQL 17 on | supported | PostgreSQL client settings: ends a session whose transaction runs too long |
| 21 | Bilal routes to a queue; the jobs table is ours | supported | Fixed, ledger too |
| 25 | Iterable's point is about RabbitMQ | supported | Fixed |
| 27 | "AWS's managed Kafka" | supported | Fixed |
| 32 | "With ordinary consumer groups" | supported | Fixed |
| 34 | 5.6 million of HEY's daily jobs moved to the table | supported | 37signals post: about a third of roughly 18 million; 5.6 million a day |
| 36 | A modest rate was enough, with a transaction left open | supported | Fixed |
| 41 | Disk rule attributed to the RabbitMQ team alone | supported | Fixed |
| 42 | 60.48 GB against 0.36 GB, one copy each | supported | Like for like now |
| 43 | The 30-second "ruled out" test is gone | supported | Replaced by the `VACUUM` check |
| 47 | Leach "opens with a scene" | supported | Fixed |
| 49 | "End old transactions" | supported | Fixed |
| 50 | Timeouts do not stop overlapping short queries | supported | PlanetScale: three 40-second queries, staggered; timeouts do not solve it; ledger agrees |
| 52 | Prefetch is a limit on unacknowledged messages | supported with a wording fix | RabbitMQ consumer-prefetch doc and the Prequel post; W2 |
| 56 | Cannot get past a message without giving up on it | supported | Fixed |
| 65 | Morling works at Confluent | supported | Fixed |
| 69 | New feature reads old events only if the log keeps them | supported | Fixed |
| 70 | Confirmation text, not reminder | supported | Fixed |
| 76 | We ran the SQL on PostgreSQL 16 | could not verify | The run log now backs the rest; two claims at once rest on the earlier runs it names. Retry until failed is unlogged; W1. Removable |
| 77 | "The benchmarks we read were vendors' own" | supported | Fixed |

## New or changed claims

| # | Claim | Verdict | Basis |
|---|---|---|---|
| N1 | The sign also needs waits that more workers do not shorten (all places, both SVGs, self-checks) | own inference | Labelled; consistent everywhere |
| N2 | Partial index holds only waiting rows, so claims skip failed ones | supported | SQL; run log: index used past 200,000 failed rows |
| N3 | A half-hour outage can use all five tries; requeue statement | own inference | Five tries at 5 to 6 minutes each fail a job after about 25 to 30 minutes |
| N4 | A handler that fails without crashing is left to the sweep | own inference | Holds |
| N5 | `VACUUM (VERBOSE)` prints rows that "are dead but not yet removable" | supported | PostgreSQL source, `vacuumlazy.c`, versions 16 and 18; run log |
| N6 | Far more than a few seconds of jobs means stuck; otherwise the machine is too busy | own inference | Labelled |
| N7 | Outbox to the log; the relay can send twice; the job maker can repeat or rewind; finished rows are gone | supported | Steps 34 and 18; the SQL |
| N8 | An event that expires unread is lost without an error | supported | Step 18 |
| N9 | Set `transaction_timeout` on application roles | supported | Manual advises against setting it for all sessions |
| N10 | PlanetScale's warning, in "How it fails" | supported | As row 50 |
| N11 | Alarm on the age of the oldest unfinished message | own inference | Covers the held job round 1 raised |
| N12 | An unreadable message goes to a second topic, as Monzo does | supported | Monzo deadletter topic; step 18 for "topic" |
| N13 | The outbox also deletes rows: watch its clean-up | own inference | Holds |
| N14 | River link added; reading entry names both | supported | Link answers 200 |
| N15 | PlanetScale ledger row | supported | As row 50 |
| N16 | Consumer Prefetch ledger row | supported with a wording fix | Definition found; W4 |
| N17 | Own-reasoning list, revised | own inference | Bilal line now accurate; no "rate" claim left |
| N18 | Self-check 3: clean-up stuck, do not move | own inference | Follows the sign |
| N20 | Ledger covers the `transaction_timeout` version | supported with a wording fix | PlanetScale states "from Postgres 17.0", but its row does not say so; W3 |

## Ledger and links

- Access levels match the research log for the rows looked at. No claim rests on memory
  or a secondary summary. No talk or video is implied watched.
- Gaps: W1, W3, W4.
- Links added or changed answer 200.

## Not checked

- No SQL was run (Bash is for downloading only). The run log is the writer's own record.
- SVGs were read as text, not rendered.
- Untouched claims and their links, by scope.
