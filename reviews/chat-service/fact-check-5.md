# Fact check: chat-service, round 5

**Verdict: PASS**

Checked 2026-12-26. Narrow scope: claims added by the two readability rewrites
(steps 3, 5, 6, 7, 8) and the two pictures. The page is untracked, so there is
no diff: I picked the passages by comparing with what rounds 1 to 4 and staff
review 4 recorded. The rest was not rechecked.

Counts, 20 claims: 18 supported, 2 supported with a wording fix, 0 not
supported, 0 could not verify.

## Fixes that matter most (neither blocks)

1. **Step 8, warned commit (claim 6).** Step 4 says "commits, publishes, then
   answers". The warning list says only not to answer "sent". Publishing a
   warned commit would hand other devices a number no standby is known to hold,
   the reuse hazard the paragraph above describes. Fix: in the first bullet,
   "treat the send as failed: do not answer and do not publish".
2. **Step 7, outbox against the one-a-minute key (claim 14).** A reader that
   sets the limit key and dies before handing the job over finds its own key on
   the second try and, by the rule above ("notify only if that worked"), sends
   nothing. Fix: say the retry of the same job must pass the limit, for example
   by storing the message number in the key and letting that number through.

## Claims

S = supported, W = supported with a wording fix.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Redis probably dropped subscribers whose unread backlog grew too large; labelled unchecked | Step 3 | S | [Redis client handling](https://redis.io/docs/latest/develop/reference/clients/): Pub/Sub clients, hard limit 32 MB, soft 8 MB for 60 s; over it the connection is closed. The server log was not rechecked, so "did not check" stays right | |
| 2 | Add the connection before the device asks for the list; the other order can miss a message until a later message or check | Step 5 | S | Own design; the gap follows | |
| 3 | 1,500 sends, 3,300 read updates, 670 or 3,300 list reads, each several times under its measured rate on 64 connections; measured alone on 10 million rows | Step 5 | S | `code-run-1.md`: 9,900 to 11,900 sends, 12,400 to 14,800 updates, about 22,000 lists. Ratios 3.6 to 33 | |
| 4 | A removed person can receive messages numbered before the removal, by late push or fetch; nothing after | Step 6 | S | Recipients are read after the row lock in the send's transaction; history stops at `left_seq`; a republish uses `left_seq IS NULL` | |
| 5 | A cancelled standby wait reports success with a warning `canceling wait for synchronous replication`; row committed on primary only | Step 8 | S | Reproduced (below): WARNING, "DETAIL: The transaction has already committed locally, but might not have been replicated", exit 0, row present | |
| 6 | Answer "sent" only after a completed wait; the warning raises no error; drivers report warnings as notices | Step 8 | W | Reproduced: no error. PostgreSQL sends warnings as notice messages | Fix 1 |
| 7 | The device keeps "sending" and retries with the same ID | Step 8 | S | Own design | |
| 8 | The retry finds the row, inserts nothing, and its own commit waits for a standby | Step 8 | S | Reproduced with the printed function: second call returned `dup` true, sat in `SyncRep`, count stayed 1 | |
| 9 | A completed retry wait means "sent" is safe | Step 8 | S | Own reasoning: the retry's commit is later in the log than the first, so a standby that has it has the row | |
| 10 | Set no driver deadline that cancels the commit; a cancelled commit's row can be read from the primary | Step 8 | S | A cancel request ends the wait (reproduced); the row is visible to a `SELECT`. For information: a server `statement_timeout` of 1 s did not end the wait here; a client cancel did | |
| 11 | Promote after hearing from both standbys, pick the furthest ahead | Step 8 | S | [PostgreSQL 16, standby servers](https://www.postgresql.org/docs/16/warm-standby.html): `ANY` waits for at least that many of the listed standbys, so either one may hold a given commit | |
| 12 | A dead server loses the notification; a job row in the message's transaction plus a reader of committed rows is the outbox | Step 7 | S | `cross-service-transactions.md`: outbox row and relay | |
| 13 | One job row per message, not per recipient | Step 7 | S | 1,500 rows a second against about 16,200 | |
| 14 | The reader can hand a job over twice, so it passes conversation and number as a key | Step 7 | W | `notification-service.md`: a unique (team, key) rule returns the first result to a retry | Fix 2 |
| 15 | A lost key shows offline until the next heartbeat; an app closed under 75 s ago may look online and get no notification | Step 7 | S | Follows from the 30 s heartbeat and 75 s expiry | |
| 16 | A rule tied to the read position can stay silent while the position is behind | Step 7 | S | Own reasoning | |
| 17 | With Redis down, send no notifications; recorded jobs wait | Step 8 | S | Own design; live keys and limits are in Redis | |
| 18 | The server notices a broken subscription, devices ask every 60 s, at worst 3,300 a second | Step 8 | S | 200,000 / 60 = 3,333 | |
| 19 | Push-rule picture and alt text | Figure | S | Rendered: branches match step 5 and `push-or-poll` | |
| 20 | Whole-design picture and alt text | Figure | S | Rendered: five numbered arrows and two standbys match steps 3, 4 and 8 | |

Also seen in the docs, supporting step 4: "transaction locks continue to be
held until the transfer is confirmed".

## The cancel test

One `postgres:16-alpine` container of my own, removed with `docker rm -fv`. The
function was extracted from the page; `synchronous_standby_names = 'ANY 1 (a,b)'`
with no standby connected. First send and retry were each cancelled with
`pg_cancel_backend` while in `SyncRep`.

## Ledger and links

- The new material is own design or own test, and the "our own reasoning"
  paragraph covers it. No new external source.
- The internal page links in the body point to files that exist. External links
  were not rechecked, and InfoQ was not requested.

## What was not checked

Benchmarks and the Redis load test were not rerun. Passages unchanged since
rounds 1 to 4 were not rechecked.
