# Fact check: chat-service, round 3

**Verdict: FAIL**

Checked 2026-12-26. Narrow scope: the passages changed to fix round 2, the
push-volume sizing in step 7, and the sentences about telling an added person.
Nothing else was rechecked. One small claim does not hold: the "at most 2,700"
bound.

Counts, 12 claims: 11 supported, 0 supported with a wording fix, 1 not
supported, 0 could not verify.

## Fix that matters

**Step 7, last sentence of "This can exceed the push limit" (claim 10).** "At
most 200,000 are online" means **at least** 800,000 daily users are offline, not
at most. With 100,000 users online (two devices each), 900,000 are offline and
the ceiling is 3,000 a second. Suggested: "one per member every 5 minutes,
across all chats, means at most 1,000,000 ÷ 300 = 3,300 a second, even if every
daily user were offline." It stays under 10,000, so the conclusion holds.

## Claims

S = supported, N = not supported.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A retry of a message with a cancelled commit waits too | Step 8 | S | Round 2 test with the printed function: the duplicate call sat in `IPC / SyncRep`, then warned when cancelled. Not rerun | |
| 2 | So the rule (no cancel, or treat the warning as failure) covers it | Step 8 | S | Follows from claim 1. The false "finds the row without waiting" and the old closing advice are gone | |
| 3 | 17,700 - 1,500 = 16,200 members a second, senders aside | Step 7 | S | 1,500 x (11.8 - 1) = 16,200 | |
| 4 | At most 200,000 of 1 million daily users are online | Step 7 | S | Brief: 200,000 connected devices | |
| 5 | Four in five offline, one phone each: about 13,000 pushes a second | Step 7 | S | Own inference, marked "suppose"; 16,200 x 0.8 = 12,960 | |
| 6 | The one-a-minute rule removes little when messages are spread over many chats | Step 7 | S | Own inference, condition stated; not measured | |
| 7 | The notification service assumed 10,000 pushes a second for all teams | Step 7 | S | `content/cases/notification-service.md`: the brief's "at most 10,000 pushes" and "We treat all push as one such quota" | |
| 8 | This can exceed the limit: needs a larger or separate quota, or fewer pushes | Step 7 | S | 13,000 > 10,000 | |
| 9 | 800,000 / 300 = 2,700 | Step 7 | S | Arithmetic | |
| 10 | 2,700 a second is the most, under the 5 minute rule | Step 7 | N | Own reasoning does not hold: 800,000 is a floor on offline users | See above |
| 11 | The join entry is also sent to the person added, the removal entry to the person removed | Step 6 | S | Own design. Needed, since `joined_seq < n` and `left_seq IS NULL` leave them out of the function's recipients | |
| 12 | A device with a push for an unknown conversation asks for its list | Step 6 | S | Own design; step 5's list includes joined and left conversations | |

## Ledger and links

- "The push limit and volume" is listed under our own reasoning.
- `research/chat-service/written-sources.md` still shows W1 as `partial read` in
  its table (the note below it records the full reading). Raise the row.
- The link to `notification-service.md` resolves. No external link is in scope.

## What was not checked

Everything outside the scope above, including external sources, benchmarks and
figures. The cancel test was not rerun.
