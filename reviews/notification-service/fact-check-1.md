FAIL

# Fact check 1: A notification service

Checked 2026-12-26. Sources were reopened as raw text with curl, except
LinkedIn (see below). The throughput test was run again in a new container,
which was removed afterwards.

**Count (61 claims):** 36 supported, 13 supported with a wording fix,
4 not supported, 4 could not verify, 4 own inference (of which 2 need a fix).

## Fixes that matter most

1. **Remove LinkedIn (claims 19 and 44 to 47).** `www.linkedin.com/robots.txt`
   disallows the whole site to `anthropic-ai`, `ClaudeBot`, `Claude-Web` and
   `Claude-User`. Under `docs/sources.md` this is `could not access`: no claim
   may rest on it. Cut the three body claims, the Read next entry and the
   ledger row. Research log W2 says `full text read`; delete the stored text
   and findings and record what happened.
2. **Error table (claim 29).** For FCM, `UNREGISTERED` is HTTP 404 and
   `SENDER_ID_MISMATCH` (one token from another sender) is HTTP 403. The table
   would mark the first `failed` and keep the dead token, and would stop a
   whole lane and page someone for the second. Sort by the provider's error
   code first: unregistered means delete the token; sender mismatch fails that
   row only; stop the lane only for errors about your own credentials (401,
   such as FCM `THIRD_PARTY_AUTH_ERROR`). Apple also uses 400 for a bad token
   and 403 for an expired provider token, so say the table is a simplification.
3. **Ten times case (claim 52).** "The push quota is exceeded first" is false.
   With the page's own figures, email at ten times is 1,480 + 1,500 = 2,980
   against 400 (7.5 times over), SMS 260 against 50 (5.2 times) and push 34,718
   against 10,000 (3.5 times). Email is also the first to break as traffic
   grows. Say all three limits break, email worst.
4. **Claim number rule (claim 28).** The claim statement returns
   `s.id, s.user_id, s.state`, not `s.attempts`, so a worker cannot know the
   number it claimed. Add `s.attempts` to `RETURNING`.
5. **Duolingo opt-outs (claim 51).** The talk says nothing about preferences or
   opt-outs. Make it conditional and ours: "If you read preferences when you
   prepare an audience, a later opt-out is missed unless you check again."
6. **FCM quarter hours (claim 21).** The advice is to avoid sending within 2
   minutes of :00, :15, :30 and :45, not only to avoid starting then. A 56
   minute campaign cannot follow it, so say so. Also, the feeder and bulk
   workers as described start at 3,000 a second with no 60 second ramp.

## Claims

S supported, W supported with a wording fix, N not supported, CV could not
verify, OI own inference.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Traffic, deadline and provider inputs | Brief | OI | "Say"; ledger lists them as ours | Labelled. The brief states the email and SMS limits as fact and only step 2 says they are made up; acceptable |
| 2 | 116 and 579 requests; 174 and 868 messages; 694, 148, 26 a second | Step 2 | S | Arithmetic redone | |
| 3 | 2,778 needed; 3,333 s (56 min); 13,333 s (3.7 h) | Step 2 | S | Arithmetic | |
| 4 | Worst second 4,018; 3,694, 298, 26 against limits | Step 2 | S | Arithmetic | |
| 5 | FCM default 600,000 a minute per project, December 2026, subject to change | Step 2 | S | FCM throttling page, updated 2026-12-18; limits "subject to change" | |
| 6 | 27 million rows, 13.5 GB a day, 405 GB | Step 2 | S | Arithmetic, on stated suppositions | |
| 7 | About 500 bytes a row, as the test produced | Step 2 | W | Rerun: 487 to 489 B in batched jobs-table runs; 208 to 372 B in others; rows had no message content | Say "in our batched jobs-table runs, without message content" |
| 8 | Test setup: PostgreSQL 16, 24 processors, defaults, synced commits, fresh table, batched 8 connections 30 s, single 64 for 20 s, no provider | Step 3 | S | Rerun on 16.15 (alpine image), `fsync` and `synchronous_commit` on, 24 processors | |
| 9 | Jobs table 54,000 (batched) and 4,200 (single) a second | Step 3 table | S | Rerun, two runs: 57,563 and 53,398; 4,774 and 4,280 | |
| 10 | Records only 87,000 to 95,000 and 7,500 | Step 3 table | S | Rerun: 88,358 and 97,291; 7,196 and 5,894 (the single-row figure varies widely) | Optional: give a range for single rows too |
| 11 | About 540 forced writes a second for one writer; 600 to 700 sends with 8 connections, one row | Step 3 | S | Rerun: 525 and 500 single-connection commits; 623 and 684 | |
| 12 | About 13 times 4,018; single rows barely clear it | Step 3 | S | 54,000 / 4,018 = 13.4; 4,200 / 4,018 = 1.05 | |
| 13 | The test lacks 30 days of rows and called no provider | Step 3 | W | The test table was also not partitioned, had no message content and no request row, and replace keys were not exercised | Name at least the missing partitions and content |
| 14 | A unique rule on a partitioned table must include the partition column | Step 3 | S | PostgreSQL 16 docs, table partitioning, limitations | |
| 15 | Design figure: feeder, database, three lanes, providers, feedback | design.svg, alt | W | Matches the text. "A few at a time" is 10,000 rows in step 4 | "A batch at a time" |
| 16 | Grow Therapy, a health company, split work into three queues with own workers | Step 4 | S | Grow post: high, normal, low tiers, each with a dedicated worker pool | |
| 17 | Lane shares add to each limit; urgent polls every 200 ms | Step 4 | OI | Sums checked: 8,000 of 10,000, 400, 50 | Labelled |
| 18 | Feeder: 10,000 when under 30,000 wait; 10 s of work | Step 4 | S | 30,000 / 3,000 | Labelled as ours in ledger |
| 19 | LinkedIn spread daily batches over time | Step 4 | CV | Site refuses; not opened | Cut |
| 20 | FCM asks for a ramp from zero over at least 60 s | Step 4 | S | FCM scale page, "Avoid spikes" | |
| 21 | FCM asks to avoid starting on the quarter hours | Step 4 | W | Same page: avoid sending within a 2 minute window of each quarter mark | See fix 6 |
| 22 | Claim SQL marks expired, suppressed or sending; due rows only | Step 5 | S | Writer's statement matches what was run in the rerun | |
| 23 | 10 s call limit (FCM asks at least that), stale after 60 | Step 5 | S | FCM scale page, "Timeouts"; 60 is ours | |
| 24 | State figure: expired or suppressed, sent, waiting, failed, unknown | send-states.svg, alt | W | Figure says codes and alerts "wait to resend" with no cap; SQL caps at 3 attempts. `superseded` is missing | Add "up to 3 attempts"; show or mention superseded |
| 25 | Key stops a team's retry, unique rule a campaign rerun; one gap stays | Step 5 | S | Follows from the design; assumption stated | |
| 26 | Codes resent up to 3 times, others `unknown`; SQL | Step 5 | S | SQL read against the states; labelled as ours | |
| 27 | A success reported late is recorded | Step 5 | S | Own rule, reasoning holds | |
| 28 | Accept a failure only if `attempts` equals the claimed number | Step 5 | OI, needs fix | The claim statement never returns `attempts` | See fix 4 |
| 29 | Error table: what each status means you do | Step 6 | N | FCM error codes: `UNREGISTERED` 404, `SENDER_ID_MISMATCH` 403 | See fix 2 |
| 30 | A device token is one app on one phone | Step 6 | S | APNs and FCM pages | |
| 31 | FCM: wait per `retry-after` on 429 or at least 60 s; do not retry 400, 401, 403, 404 | Step 6 | S | FCM scale page, "Errors" | |
| 32 | Apple takes an expiry per send; status 410 | Step 6, ledger | S | APNs archive page, `apns-expiration`, status table | |
| 33 | Twilio queues 10 hours by default; suggests shorter validity for one-time codes | Step 6 | S | Twilio queueing page, default and OTP example | |
| 34 | FCM says give up after about 60 minutes | Step 6 | W | It says a request still failing after 60 minutes is wrongly classed as retryable or FCM is in an outage, and to stop retrying what is no longer timely | "FCM says a send still failing after 60 minutes should not simply keep being retried" |
| 35 | Amazon SNS keeps trying some endpoints for days | Step 6 | W | 23 days only for AWS-managed endpoints (Lambda, SQS). SMS, mobile push and email: 50 attempts over 6 hours | "for Amazon's own queues and functions, days; for push, SMS and email, about 6 hours" |
| 36 | An hour without push: 2.5 million; drain in 581 s | Step 6 | OI, needs fix | 2,500,000 / 4,306 = 581 holds only if the backlog splits exactly 1 to 4 between urgent and normal. With fixed shares, an all-normal backlog drains at 4,000: 756 s | State the assumption or give "10 to 13 minutes" |
| 37 | Slack rebuilt preferences to separate what from how | Step 7 | S | Coronel and Kannan, 2026 | |
| 38 | Opt-out checked in the claim; gap is one call plus the provider's queue | Step 7 | S | Own reasoning, labelled, holds | |
| 39 | SES can keep a suppression list; Gmail does not report complaints to it | Step 7 | S | SES page: Gmail gives SES no complaint data | |
| 40 | FCM treats an Android registration as expired after 270 days inactive; prune stale | Step 7 | S | FCM registration page | |
| 41 | Gmail: over 5,000 a day need SPF, DKIM, DMARC, one-click unsubscribe, spam under 0.3% | Step 7 | W | Google guidelines: the threshold is over 5,000 a day **to Gmail accounts** (personal ones) | Add "to Gmail addresses" |
| 42 | About 2.6 million emails a day, so these apply | Step 7 | W | 2.55 million is request email only; step 2 adds a 2 million campaign (about 4.55 million). Applying depends on the Gmail share | "About 4.5 million on a campaign day; if more than 5,000 go to Gmail, they apply" |
| 43 | One-click unsubscribe is two headers and a POST | Step 7 | W | RFC 8058 sections 3 and 4: HTTPS address, and a DKIM signature that must cover both headers | Add "HTTPS" and the DKIM condition |
| 44 | LinkedIn ledger access level `full text read` | Sources | N | The project rule makes a refusing site `could not access` | See fix 1 |
| 45 | LinkedIn's service picks channel and timing, combines, filters, apart from the sender | Step 9 | CV | Same | Cut |
| 46 | LinkedIn capped frequency | Reviewer questions | CV | Same | Cut |
| 47 | LinkedIn Read next entry and ledger row (`full text read`, 2018) | Read next, Sources | CV | Same | Cut |
| 48 | Slack traced trigger to opened and read; triage time fell 30% | Step 8 | S | Slack tracing post: customer experience triage time down 30% | |
| 49 | A send row answers: waiting, sent, failed, expired, suppressed, superseded or unknown, with provider ID | Step 8 | W | The design also has `sending` | Add it |
| 50 | Grow Therapy called providers directly and reported scattered logic and delays reaching user requests; fine for one team | Step 9 | S | Grow post, initial system | |
| 51 | "Preferences are read when the audience is prepared" | Going deeper | N | Duolingo transcript does not discuss preferences or opt-outs | See fix 5 |
| 52 | "The push quota is exceeded first" | Ten times | N | Page's own arithmetic | See fix 3 |
| 53 | 8,680, 27,778, 1,500, about 38,000, within 1.5 times of 54,000; 135 GB a day; 6,940 + 27,778 | Ten times | S | Arithmetic (38,000 is 1.42 times under 54,000) | |
| 54 | "Ask for more" push quota | Ten times | W | FCM: a standard request raises at most 25%; larger temporary rises go through support with notice and yearly limits. 3.5 times is needed | Say the increase is not a given |
| 55 | A broker wins when claims slow despite more workers, "the sign in queue or log" | Step 9 | W | `queue-or-log`: waits despite more workers, claims ten times slower, and cleanup not stuck | Give all conditions or say "the signs in" |
| 56 | In the test the database could carry 1.6 to 1.8 times more without the claim | Step 9 | S | 87 to 95 over 54; rerun ratios 1.5 and 1.8 | |
| 57 | FCM allows one Android device 240 messages a minute | Reviewer questions | S | FCM throttling page | |
| 58 | Buttondown: five newsletters duplicated by a per-domain limiter bug, alert, flag; July 2026 throttling stalled the queue and its alerting | Incidents | S | Incidents 0021 and 0033 | |
| 59 | PagerDuty: producer per request, August 2025, about 23% delayed 5 minutes or more. GitHub: September 2025, two days, peak about 50 minutes | Incidents | S | Both posts | |
| 60 | Answers: two protections for codes; 100,000 s, nearly 28 hours; `unknown` and doubled codes are chosen | Check yourself | S | Arithmetic and consistency with steps 4 and 5 | |
| 61 | Duolingo: about 4 million, 5 s target, 95% in 3.9 s measured leaving their system; prepared ahead, memory, extra servers, batched users; no specific burst limit | Going deeper | S | Transcript, design and questions | |

## Ledger findings

- **LinkedIn: not honest under the project rule** (claim 44). See fix 1.
- Grow Therapy "Used for" lists keys by recipient and channel, which no
  sentence on the page uses. The post scopes keys to notification, recipient
  and channel. Drop the phrase or complete it.
- "Every input in the brief except the FCM push limit, the row size, and all
  arithmetic on them" is hard to parse, and can be read as the row size not
  being ours. Split it.
- Own reasoning list should cover the Duolingo trade-off if it is kept.
- The throughput test has no script, settings or raw output in
  `research/notification-service/`. Add them, so the next checker runs the
  same statements and not a reconstruction. In this rerun, the single-row jobs
  script needed an empty-array guard (a client can claim nothing).
- The other access levels match the research log. The Duolingo talk is stated
  as read, not watched. I read the FCM error-code page, which the ledger does
  not list; add it if fix 2 uses it.
- Grow Therapy's page shows "4 min" reading time; Read next says about 10.
  Times are labelled as our estimates, but this one should come down.

## Link findings

- All non-LinkedIn source links returned 200. The Amazon article redirects to
  `builder.aws.com` and Google's guidelines to `support.google.com/mail/`;
  both show the named document.
- LinkedIn link: not requested, so not checked.
- All internal page and picture links exist.
- Both pictures render without clipping or overlap (light theme checked).

## What could not be checked

- Anything from LinkedIn.
- Apple's current documentation: the page cites the 2018 archive, and says so.
- Dark theme of the pictures.
- The writer's exact test scripts are not on record, so the rerun is a close
  reconstruction.
