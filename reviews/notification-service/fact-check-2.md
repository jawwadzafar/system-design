FAIL

# Fact check 2: A notification service

Checked 2026-12-26. Scope: round 1's unsupported, unverified and wording-fix
claims, and claims added or changed since. Sources were fetched again as raw
text with curl (default client name), robots files first.

**Count (34 claims):** 28 supported, 4 supported with a wording fix,
1 not supported, 0 could not verify, 1 own inference (holds).

## Fixes that matter most

1. **Sender ID mismatch (claim 1).** "A sender mismatch is one token's
   problem" is not what FCM says. A token is tied to a sender, and "if you
   switch to a different sender, the existing registration tokens won't work".
   A service deployed with the wrong project or sender gets this 403 for every
   token, and the table then deletes each one. Keep: fail the row, do not stop
   a lane for one. Change: do not delete the token on this error alone (FCM's
   deletion list names `UNREGISTERED` and `INVALID_ARGUMENT`, not this), and
   say that many mismatches mean your sender is wrong: stop and page.
2. **Outage (claim 2).** Calls already in flight when the lane pauses also get
   no reply, not only the probes.
3. **Ledger (claim 5).** "Giving up" and most error handling are on the
   sending-at-scale page, not the throttling page. The research log has no
   entry for the FCM error codes page.

## Claims

S supported, W supported with a wording fix, N not supported, OI own inference.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Sender mismatch is one token's problem; fail the row and delete the token | Step 6 table and text | N | FCM ErrorCode: sender ID differs from the token's; after switching sender, existing tokens do not work. FCM registration page lists only 404 `UNREGISTERED` and 400 `INVALID_ARGUMENT` as grounds to delete | See fix 1 |
| 2 | With lanes paused, all but the few probes stay waiting, never sent | Step 6, hour without push | W | Own design: the pause follows several timeouts, by which time many calls are in flight (about 740 pushes at the worst second, 200 ms a call) | "all but the calls in flight at the pause and the probes" |
| 3 | 401 such as `THIRD_PARTY_AUTH_ERROR`: your credentials are wrong; stop the channel | Step 6 table | W | FCM: APNs certificate or web push key invalid or missing. It does not affect Android sends, which "stop the channel" would stop | "stop what uses that credential" |
| 4 | Every later update of a send names the day as well as the ID | Step 3 | W | The clean-up statement in step 5 names neither | "Every later update of one send" |
| 5 | Ledger: throttling page used for quotas, error handling, giving up, device limit | Sources | W | The 60 minute passage and the 400 to 404 no-retry rule are on the scale page | Move them to the scale row |
| 6 | 13.5 GB from about 500 bytes, batched jobs-table runs, no content | Step 2 | S | Condition now stated; matches round 1 rerun (487 to 489 B) | |
| 7 | Records only, 5,900 to 7,500 a second | Step 3 table | S | Round 1 rerun 5,894 and 7,196 | |
| 8 | Claim included the opt-out check; no partitions, content, request rows, replace keys or 30 days of rows | Step 3 | S | `throughput-test.sql` | |
| 9 | Intake 579 a second, within one-row figures, close with 8 connections | Step 3 | S | 600 to 700 with 8 connections; arithmetic | |
| 10 | Partition by day; unique rule includes the day; `requests` unpartitioned; two partial indexes | Step 3 | S | PostgreSQL rule checked in round 1; reasoning holds | |
| 11 | Campaign feeder "a batch at a time" | Design alt and SVG | S | Matches step 4 | |
| 12 | A mass notice in bulk; 10,000,000 at 1,000 a second is nearly three hours | Step 4 | S | 10,000 s | |
| 13 | SMS shares 30 / 20 / 0; 26 texts at peak fit in 30; assumed urgent peaks | Step 4 | S | Arithmetic; labelled "we assume" | |
| 14 | Email feeder: 500 when fewer than 1,500 wait | Step 4 | S | 10 s at 150 a second; labelled ours | |
| 15 | FCM asks not to send within 2 minutes of the quarter marks | Step 4 | S | Scale page, "Avoid on-the-hour traffic" | |
| 16 | Claim SQL with `superseded`, returns `attempts`; under 3 ms on 30 partitions and 2.9 million rows; `id` alone reads every partition | Step 5 | S | My own run on PostgreSQL 16: 1.3 ms; `id` only, 313 ms with 30 sequential scans. Container removed. Version and clean-up behaviour: `code-run-1.md` | |
| 17 | A code sent by text is resent too | Step 5 | S | SQL tests the category, not the channel | |
| 18 | Failure to connect is an ordinary retry; accept a failure only if `attempts` matches | Step 5 | S | Own rules; the number is now returned | |
| 19 | Send-state picture and alt: superseded, up to 3 attempts | Step 5 | S | SVG text matches the SQL | |
| 20 | Apple 410 and FCM `UNREGISTERED` (404): failed, delete the token | Step 6 table | S | APNs status table; FCM ErrorCode | |
| 21 | Apple also uses 400 for a bad token and 403 for an expired provider token | Step 6 | S | APNs archive: `BadDeviceToken` 400, `ExpiredProviderToken` 403 | |
| 22 | A 429 about one device (FCM and Apple) only delays that row | Step 6 | S | FCM ErrorCode, device message rate; APNs 429 "same device token" | |
| 23 | FCM says a send still failing after 60 minutes should not keep being retried | Step 6 | S | Scale page, "Exponential backoff" | |
| 24 | SNS: days for its own queues and functions; push, SMS, email about 6 hours | Step 6 | S | 23 days (Lambda, SQS, Firehose); 50 attempts over 6 hours | |
| 25 | 2,500,000 ÷ (4,000 − 694) = 756 s, about 13 minutes | Step 6 | S | Arithmetic; lane assumption now stated | |
| 26 | Gmail: above 5,000 a day to Gmail addresses; about 4.5 million emails on a campaign day | Step 7 | S | Google guidelines; 2.55 + 2 million | |
| 27 | One-click: two headers, HTTPS address, POST, DKIM covers both | Step 7 | S | RFC 8058 section 3.1 | |
| 28 | Replace keys per team, saved version, older dropped at claim | Step 8 | OI | Holds; behaviour in `code-run-1.md` | |
| 29 | Send states include `sending` | Step 8 | S | Matches step 5 | |
| 30 | Broker wins: waits despite more workers, claims ten times slower, cleanup not stuck | Step 9 | S | `queue-or-log`, summary and body | |
| 31 | Reading preferences at preparation misses a later opt-out | Going deeper | S | Now conditional, ours, and listed as ours. Duolingo no longer credited | |
| 32 | All three limits break: email about 7 times, SMS 5, push 3.5 | Ten times | S | 2,980/400, 260/50, 34,718/10,000 | |
| 33 | FCM: standard request at most 25%; larger temporary rises need notice and have yearly limits | Ten times | S | Throttling page, "Request a quota increase" | |
| 34 | Grow Therapy reading time about 5 minutes; self-check 2 takes 10 from normal, 27.8 hours | Read next, Check yourself | S | Labelled estimate; 1,000,000 ÷ 10 | |

## Round 1 failures

- LinkedIn: gone from the page, both pictures and the ledger. The research log
  now records `could not access` and why. Resolved.
- Error table (old claim 29): the 404 and lane-stopping errors are fixed; the
  token deletion on mismatch remains (claim 1).
- Duolingo opt-outs and "push quota first": fixed.

## Ledger findings

- Claim 5: two uses sit on the wrong Firebase row.
- The FCM error codes page is in the ledger at `partial read` but not in
  `research/notification-service/written-sources.md`. Add it (I read its
  `UNREGISTERED`, sender mismatch, quota and third-party entries).
- The Apple row could add the token errors and the per-device 429.
- Otherwise the access levels match the log. The talk is stated as read.

## Link findings

- All 18 external source links returned 200. The Amazon and Google links
  redirect to the named documents.
- All internal page and picture links exist.

## What could not be checked

- The pictures were not rendered this round (no working renderer here). I read
  the SVG source only; look at the changed boxes once in a browser.
- The throughput test was not run again; round 1 reran it.
- For the owner, not a finding against the page: InfoQ's robots file disallows
  a few named crawlers, one of which (`ShapBot`) may be an AI agent's client.
  Earlier reviews treated InfoQ as open. `docs/sources.md` leaves this to a
  reading of what that client is.
