# Fact check: chat-service, round 4

**Verdict: PASS**

Checked 2026-12-26. Very narrow scope: step 7's paragraph "This can exceed the
push limit". Nothing else was rechecked. The bound that failed in round 3 is
corrected. One condition is unstated; the fix does not block the pass.

Counts, 6 claims: 5 supported, 1 supported with a wording fix, 0 not supported,
0 could not verify.

## Claims

| # | Claim (short) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | 17,700 - 1,500 = 16,200 members a second, senders aside | supported | Arithmetic; 17,700 from step 2 | |
| 2 | At most 200,000 of 1 million daily users are online; with four in five recipients offline and one phone each, about 13,000 pushes a second | supported | Brief: 200,000 connected devices. 16,200 x 0.8 = 12,960. Marked "suppose" | |
| 3 | The one-a-minute rule removes little when messages are spread over many chats | supported (own reasoning) | Condition stated; not measured | |
| 4 | The notification service assumed 10,000 a second for all teams | supported | `content/cases/notification-service.md`: providers accept at most 10,000 pushes; "We treat all push as one such quota" | |
| 5 | So chat needs a larger or separate quota, or fewer pushes | supported | 13,000 > 10,000 | |
| 6 | One per member every 5 minutes means at most 1,000,000 / 300 = about 3,300 a second, even with every daily user offline | supported with a wording fix | 1,000,000 / 300 = 3,333. Holds with one phone each and only that day's users as recipients. The brief gives daily users, not all members: someone in a group who did not use the service that day could also be pushed | "even with every daily user offline, at one phone each and counting no one else" |

## What was not checked

Everything outside this paragraph. No external source or link is in it beyond
the internal link to `notification-service.md`, which resolves.
