# Fact check: chat-service, round 2

**Verdict: FAIL**

Checked 2026-12-26. Scope: round 1's unsupported, unverifiable and wording
claims, plus claims added or changed since. Unchanged supported claims were not
rechecked. One claim is not supported: what a retry does after a cancelled
commit (claim 22).

Counts, 29 claims: 27 supported, 1 supported with a wording fix, 1 not
supported, 0 could not verify.

## Fixes that matter most

1. **Step 8, "The database" (claim 22).** "A retry then finds the row on the
   primary without waiting" is false for the page's own function. The retry
   takes the row lock, so its commit waits for a standby too. Suggested: "A
   retry finds the row, but it takes the row lock, so its commit waits for a
   standby too; cancelling it returns the same warning. Other reads see the row
   at once, so history can show a message that no standby holds." The closing
   advice, "answer 'sent' only while a standby is confirming", should be
   reworked to match: the wait already does this unless it is cancelled.

## Claims

S = supported, W = supported with a wording fix, N = not supported.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Meta queue per user, "in 2014" | Step 2 | S | Meta post: Iris; dated 2014 | |
| 2 | 19,200 against 1,500 is 12.8 times | Objections | S | Arithmetic | |
| 3 | Redis 7: about 110,000 to 200,000 publishes/s | Step 3 | S | Round 1 reruns (110,000 to 214,000); not rerun | |
| 4 | Million messages, about 300 bytes each | Step 2 | S | `code-run-1.md`: 304.1 MB | |
| 5 | The function as printed: sender read position, recipients joined before n, non-member refused | Step 4 | S | Page SQL extracted and run on PostgreSQL 16: created, sends and finds duplicates. Refusal and join cases: `code-run-1.md` | |
| 6 | Republish on duplicate never reaches a later joiner | Step 4, check 1 | S | `joined_seq < n`; `code-run-1.md` edge run | |
| 7 | 1,300 to 1,900 a second on 8, 9,900 to 11,900 on 64 | Step 4 | S | Raw: 1,339 to 1,914; 9,880 to 11,932 | |
| 8 | One conversation about 200 to 500 | Step 4 | S | Raw: 205 to 480 | |
| 9 | One ID 3,000 times, one message; no gap | Step 4 | S | `code-run-1.md`, `t.sh` | |
| 10 | 64 connections; 8 fell short of 1,500 in one run | Step 4 | S | Raw: 1,339 in round 1 | |
| 11 | List query about 13,500 on 8, 22,000 on 64 | Step 5 | S | Raw: 13,521 to 13,843; 21,701 to 22,029 | |
| 12 | Left conversations are listed, `left_seq` as last number | Step 5 | S | `sync.sql`; edge run | |
| 13 | Unread counts join and leave notices; send and join set the position | Step 5 | S | Own design, consistent with the function and step 6 | |
| 14 | 3,300 x 8 = 26,400; about 38,400 in all | Step 5 | S | Arithmetic | |
| 15 | 12,000 to 15,000 read updates a second on 64 | Step 5 | S | Raw: 12,398 to 14,842 | |
| 16 | Server's fan-out work grows roughly with the square of its size | Step 6 | S | Maxjourney: "grows quadratically with the size of the server" | |
| 17 | Flannel: presence events fell by a factor of 5 | Step 7 | S | Slack 2017, pub/sub paragraph: "reduced by a factor of 5" | |
| 18 | 20 visible: 6,700 requests, about 133,000 keys | Step 7 | S | Arithmetic | |
| 19 | Slack tells clients only about visible users; pushes changes | Step 7 | S | Real-time Messaging, Presence Servers | |
| 20 | Cancelled commit returns success with a warning, row only on primary | Step 8 | S | Reproduced | |
| 21 | Do not cancel commits; treat the warning as failure | Step 8 | S | Follows from claim 20 | |
| 22 | A retry finds the row without waiting | Step 8 | N | Test here, `synchronous_standby_names = 'ANY 1 (a,b)'`, none connected: the duplicate call to `send_message` sat in `IPC / SyncRep` for over 4 s until cancelled, then warned. A plain `SELECT` saw the row at once | See fix 1 |
| 23 | 10x: 15,000 is more than the 9,900 to 11,900 reached | 10x | S | Follows claim 7. Round 1 measured up to 16,600 with the earlier function, which did one write fewer, on a shared machine | |
| 24 | Read updates add about 2.6 million deliveries | 10x | S | 33,000 x 80 | |
| 25 | Gitter: one server's sockets dropped, its users reconnected, others closed good connections | Mistakes | S | Post, "Root cause" and "Cascading failure" | |
| 26 | "A danger seen more than once" | Mistakes | S | The two incidents | |
| 27 | Discord: 17%, some gateway servers out of memory, voice services jammed, drain first | Mistakes | S | Post: us-east1-b gateways; voice syncers concurrently; drain before scaling down | |
| 28 | Alt text of the design figure | Figure 1 | S | The notification sentence is gone; matches the SVG text | |
| 29 | "Each rate here was measured alone" and the three 20 s runs | Steps 4, 5 | W | True of `bench.sh`. The Redis figure in step 3 is from the round 1 check, whose raw output is not saved | Keep the run's output in `reviews/chat-service/` if Redis is measured again |

## Ledger findings

- The InfoQ row and the claim resting on it are gone from the page.
- The Flannel row (2017, `partial read`) matches the research log.
- `written-sources.md` still lists W1 as `partial read` in its table while the
  page says `full text read`. A note lower in the file records the fact
  checker's full reading, so the ledger is honest; raise the table row too.

## Link findings

- The eight external links returned 200 and point to what the page says.
- Relative page links and images exist, including
  `notification-service.md`.

## What was not checked

- Benchmarks were not rerun: the new figures match the raw output in
  `code-run-1.md`.
- The figures were not rendered (no renderer to hand); I read the SVG source of
  the push-rule picture and the labels of both.
- Tests run here used one throwaway `postgres:16-alpine` container, removed.
