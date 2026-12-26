---
title: "A notification service"
slug: notification-service
type: case-study
stage: case-studies
learned:
  - "Size a sending service from peak rates and provider limits, and test whether one database can queue it."
  - "Keep urgent messages ahead of bulk ones with separate workers, rate shares and expiry times."
  - "Say what a crash, a provider error or a late opt-out does to one message."
summary: "Design one service that sends push, email and SMS for many teams: sizing, priority lanes, provider limits and failures, duplicates, opt-outs and campaigns, with every number worked through."
minutes: 21
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/notification-service/fact-check-3.md
comprehension: pass       # round 1, 2026-12-26, reviews/notification-service/comprehension-1.md
last_reviewed: 2026-12-26
---

# A notification service

## The brief

Design one service that sends push messages, email and SMS (text messages)
for 20 product teams and 10 million users.

Say 10 million requests a day, 1.5 messages each, with peaks five times the
average: 80% push, 17% email, 3% SMS. Campaigns reach 10 million users by
push within an hour, or 2 million by email the same day.

A one-time sign-in code must reach the provider within 5 seconds. Users can
opt out. Providers accept at most 10,000 pushes, 400 emails and 50 texts a
second.

## Before you start

- [A queue or a log?](../decisions/queue-or-log.md) The jobs table and the
  claim.
- [What does "delivered" mean?](../decisions/delivery-guarantees.md) Lost
  against repeated messages.
- [How do you make a retry safe?](../decisions/idempotency.md) Unique keys.
- [How should a call fail?](../decisions/timeouts-and-retries.md) Time limits
  and backoff.
- [How do you limit what one caller can do?](../decisions/rate-limiting.md)
  The token bucket.
- [Does order matter?](../decisions/ordering.md) Numbering changes.
- [Build the feed when you write or when you read?](../decisions/fan-out.md)
  One event, many readers.

A **provider** here is the outside company that does the last step: Apple or
Google for a push, an email service, a text message gateway.
So [push or poll](../decisions/push-or-poll.md) is not the question here.

## Your turn

Spend 45 minutes with paper first. Answer each.

1. What must never happen? What may be late, and by how much?
2. What is the peak rate of messages, per channel and in total?
3. Where does a message wait, and what do you run to move it?
4. A campaign is under way and someone asks for a sign-in code. Why is the
   code not stuck behind it?
5. A provider answers "slow down", or does not answer at all. What then?
6. A worker dies halfway through a send. Does the user get it twice?
7. A user opts out while their message is waiting. What happens?
8. "Order shipped" and "order delivered" are both waiting. What should the
   user get?
9. How does a team learn whether its message arrived?
10. Which other design did you reject, and why?

## A worked answer

Decide each step, then open it.

### Step 1: requirements

Decide which failures you can live with.

<details>
<summary>The promises</summary>

- **An accepted request is not forgotten.** Each of its messages ends in a
  recorded state.
- **Urgent means urgent.** Codes and security alerts reach the provider within
  5 seconds, whatever else is running. For a first attempt that gets an answer: a lost reply or a dead worker costs a minute or more (step 5).
- **An opt-out counts from the moment it is saved** for every message not
  already being sent.
- **Late has a limit.** Each message has an expiry time, after which it is
  dropped and recorded as such.
- **Repeats are rare and chosen.** You cannot promise exactly one copy on a
  phone, so you decide, for each kind of message, whether a doubt means
  sending again or not.

Out of scope: templates, targeting, and consent law, which we did not research.

</details>

### Step 2: sizing

Find each channel's peak rate, and the storage.

<details>
<summary>The rates, with the arithmetic</summary>

A day is 86,400 seconds.

- Requests: 10,000,000 ÷ 86,400 = 116 a second, or 579 at five times that.
- Messages: 15,000,000 ÷ 86,400 = 174 a second, 868 at peak.
- At peak: push 868 × 0.8 = 694, email 868 × 0.17 = 148, SMS
  868 × 0.03 = 26.

Campaigns are a steady flow that you choose.

- Push: 10,000,000 in an hour needs 2,778 a second. Take 3,000: the campaign
  lasts 3,333 seconds, 56 minutes.
- Email: take 150 a second. 2,000,000 take 13,333 seconds, 3.7 hours.

The worst second has both campaigns running at peak:
868 + 3,000 + 150 = **4,018 messages a second**. Each provider limit is above
its share: push 3,694 of 10,000, email 298 of 400, SMS 26 of 50. The push limit is the default quota of Google's Firebase Cloud Messaging (FCM),
600,000 a minute for each project (December 2026, subject to change). The
other two limits are made up. We treat all push as one such quota.

At an assumed 200 milliseconds a call, the worst
second needs 3,694 × 0.2 = about 740 pushes in flight, 298 × 0.2 = about 60
emails and 26 × 0.2 = about 5 texts.

Storage: suppose one campaign of each kind a day. That makes 15 + 10 + 2 = 27
million rows. Suppose 500 bytes each with indexes, about what our batched
jobs-table runs below produced, without message content. That is 13.5
gigabytes (GB) a day, and 405 GB if you keep 30 days.

</details>

### Step 3: where a message waits

Pick what holds waiting messages, and check it carries your peak.

<details>
<summary>One database, and the test we ran</summary>

Start with what [queue or log](../decisions/queue-or-log.md) says: a jobs
table in a database you already need for preferences and history. Here that
is PostgreSQL. The service is this database, a small program that accepts
requests, and some **workers**, programs that take rows and call providers.

A **request** row holds the team, its key and the content. A **send** row is
one message to one user on one channel. It is both the job and the record.
Intake writes the request and its sends in one transaction, then answers
"accepted". A unique rule on (team, key) makes a team's retry return the
first result. Each team first saves the message in its own
database, an **outbox**, and calls again until the service accepts it
([two systems](../decisions/cross-service-transactions.md)).

**The test.** PostgreSQL 16 in a container on one 24-processor machine,
default settings on a desktop doing other work, waiting for the disk on every
commit, a fresh table without partitions (see below) each run. The claim
included the opt-out check. A broker (separate queue server) design still
records each send and result in the database, so we measured that load too,
not a broker.

| Database work per send | 100 rows per commit | 1 row per commit |
|---|---|---|
| Jobs table: insert, claim, mark sent | 54,000 a second | 4,200 a second |
| Records only: insert, mark sent | 87,000 to 95,000 | 5,900 to 7,500 a second |

The batched runs used 8 connections for 30 seconds, the single-row runs 64
for 20 seconds. No provider was called.

Intake is not batched: it commits one request at a time, up to 579 a second.
The 64-connection figures cover that easily; 8 connections reached only 600
to 700 sends a second.

**What it decides.** Claiming and marking in batches, the jobs table has
about 13 times the 4,018 you need. One row at a time it barely clears it, so
batch. Your disk will differ: ours managed about 540 forced writes a second
for one writer. The test table also had no partitions,
no message content, no request rows, no replace keys and not 30 days of rows,
so repeat it on a full table before you trust it.

Cut old data by making one **partition**, a physical slice of the table, for
each day a request arrived, and dropping whole days. PostgreSQL wants the
partition column in a unique rule, so the rule on sends is
(request day, request, user, channel). Leave `requests` unpartitioned, or the
(team, key) rule would need the day too, and a retry across midnight would
pass it.

Every later update of one send names the day as well as the ID, so PostgreSQL
goes to one partition. Two partial indexes (indexes over only some rows) are
needed: on waiting rows for the claim, and on `claimed_at` of `sending` rows
for the clean-up in step 5.

![The design. Single requests from teams, and a campaign feeder that adds a batch at a time, write into one database holding a row for each message, plus preferences and addresses. Separate urgent, normal and bulk workers, each with its own rate, call the providers. Dead device tokens and bounces come back to the database.](../assets/notification-service/design.svg)

*Our own design.*

</details>

### Step 4: keeping urgent ahead of bulk

Keep a sign-in code from waiting behind a campaign, here and at the provider.

<details>
<summary>Lanes, rate shares and a slow feeder</summary>

**Lanes.** Each channel has three: urgent, normal and bulk. A lane is a value
on the send row with **its own workers**, so a full bulk lane occupies no
urgent worker. Grow Therapy, a health company, described this split in three
queues. The team does not pick the lane freely: it follows from the kind of message the team registered, such as sign-in code
or order update, so nobody marks a newsletter urgent. The kind also sets the
`category` column that opt-outs and step 5 check. A notice to every user, even about a security breach, is registered as a bulk
kind, not as a security alert, so neither the 5 second promise nor step 5's resending covers it. In the urgent lane, at 1,000 a second, its 10,000,000
messages would hold codes behind them for nearly three hours.

**Rate shares.** Separate workers still share one provider quota. So give each
lane a fixed share, enforced by a
[token bucket](../decisions/rate-limiting.md) in its workers, with the share
divided among them.

| Channel, a second | Urgent / normal / bulk | Limit |
|---|---|---|
| Push | 1,000 / 4,000 / 3,000 | 10,000 |
| Email | 50 / 200 / 150 | 400 |
| SMS | 30 / 20 / 0 | 50 |

Each urgent share must exceed the urgent peak, which the brief does not give.
We assume under 1,000 pushes and 50 emails a second. All 26 texts at peak
could be codes and still fit in 30; we assume other texts stay under 20.

Fixed shares waste a quiet lane's rate. We accept that to avoid workers
negotiating. Urgent workers look for rows every 200 milliseconds, say, well
inside the 5 seconds.

**Do not write 10 million rows at once.** A **campaign feeder** adds the next
10,000 recipients whenever fewer than 30,000 bulk pushes are waiting, which
is 10 seconds of work. For email at 150 a second, it adds 500 when fewer than
1,500 wait. It inserts them and moves its bookmark in one transaction, so a
crash repeats neither, and the unique rule catches a mistake. Cancelling stops the feeder. FCM asks senders to
ramp up from zero over at least 60 seconds, so bulk push workers raise their
rate over the first minute. It also asks senders not to send within 2 minutes
of :00, :15, :30 and :45. A 56 minute campaign cannot; we accept that.

A second press of send must find the same campaign, by the team's key.

</details>

### Step 5: sending one message once, mostly

Decide what a worker checks and writes, and what a crash leaves behind.

<details>
<summary>The claim, the states and the doubt</summary>

A worker takes due rows with the **claim** from
[queue or log](../decisions/queue-or-log.md), and checks in the same
statement whether each is still wanted:

```sql
WITH due AS (
  SELECT request_day, id FROM sends
  WHERE channel = 'push' AND lane = 1
    AND state = 'waiting'
    AND due_at <= now()
  ORDER BY due_at
  LIMIT 100
  FOR UPDATE SKIP LOCKED
)
UPDATE sends s
SET state = CASE
  WHEN s.expires_at <= now()
    THEN 'expired'
  WHEN s.version < (
    SELECT r.version FROM replace_keys r
    WHERE r.team_id = s.team_id
      AND r.replace_key = s.replace_key)
    THEN 'superseded'
  WHEN EXISTS (
    SELECT 1 FROM opt_outs o
    WHERE o.user_id = s.user_id
      AND o.category = s.category
      AND o.channel = s.channel)
    THEN 'suppressed'
  ELSE 'sending' END,
  claimed_at = now(),
  attempts = attempts + 1
FROM due
WHERE s.request_day = due.request_day
  AND s.id = due.id
RETURNING s.request_day, s.id,
  s.user_id, s.state, s.attempts;
```

`superseded` means a newer message replaced this one (step 8). Match on
`request_day` as well as `id`. On 30 partitions and 2.9 million rows it took
under 3 milliseconds; matching `id` alone read every partition in full.

**Claim only what you can start now.** Take 100, as the query does, only if
the worker can start 100 calls at once. Results are written in batches too, so
a row in `sending` means a call is under way or its result is not yet written.
A worker that dies can leave up to a batch of them: codes and alerts are sent
again, and the rest become `unknown`, even any it never called. A bigger batch saves commits but leaves more in doubt. Give each call a
10 second limit (FCM asks for at least that) and call a row stale after 60.

![The states of one message to send. A waiting row is checked when a worker takes it and may stop as expired, superseded or suppressed. Otherwise it is sending. It ends as sent or failed, goes back to waiting after a delay, or, with no reply, becomes unknown unless it is a code or an alert, which gets up to 3 attempts.](../assets/notification-service/send-states.svg)

*Our own design.*

**Where copies come from.** A team's retry is stopped by its key, a campaign
rerun by the unique rule. One gap stays: the provider accepts, and the worker
dies before writing `sent`. We assume the provider offers no key that would
block a second call. So choose per kind, as
[delivery guarantees](../decisions/delivery-guarantees.md) teaches:

- **Codes and security alerts:** send again, at most 3 attempts. A second
  copy of the same code costs little; a missing one locks someone out. The
  kind decides, not the channel: a code sent by text is resent too.
- **Everything else, campaigns above all:** mark it `unknown` and do not
  resend.

**No reply** means the request left and no answer came. If the worker could
not even connect, nothing was sent: that is an ordinary retry. Any worker runs this every few seconds:

```sql
UPDATE sends
SET state = CASE
  WHEN category IN ('code', 'security')
   AND attempts < 3 THEN 'waiting'
  ELSE 'unknown' END
WHERE state = 'sending'
  AND claimed_at
    < now() - interval '60 seconds';
```

A slow worker may report later. Record a success whatever
happened since, because the message did go. Accept a failure only if
`attempts` still equals the number that worker claimed. Both updates name
`request_day` and `id`.

</details>

### Step 6: when the provider says no

Decide what each answer does to the row, and when to stop.

<details>
<summary>Answers, retries and a provider that is down</summary>

| The answer | What you do |
|---|---|
| Accepted | `sent` |
| 429, too many requests | Wait as told, then retry |
| Apple 410, or FCM `UNREGISTERED` (404) | `failed`, delete the token |
| FCM `SENDER_ID_MISMATCH` (403) | `failed` for this row, keep the token |
| Your own credentials are wrong (401) | Stop what uses that credential and page someone |
| FCM `THIRD_PARTY_AUTH_ERROR` (401), iPhone and web only | Keep that row waiting with backoff and page |
| Another bad request (400) | `failed`, no retry |
| 5xx, or cannot connect | Back off and retry |
| No reply | The rule of step 5 |

Read the error code before the status. The table simplifies: Apple also uses
400 for a bad token and 403 for an expired provider token.

A **device token** is the address of one app on one phone. One sender
mismatch neither stops a lane nor deletes the token; many mean your own sender
is probably wrong, so stop and page. FCM says to wait as the
`retry-after` header says on a 429, or to back off from at least 60 seconds,
and not to retry 400, 401, 403 or 404. Keeping rows waiting on a bad
credential is our choice. On a 429 for your overall quota, also lower that
lane's rate. A 429 about one device (FCM and Apple limit those too) only
delays that row.

**Stop claiming when nothing answers.** After several timeouts or failed
connections in a row (say 10), pause that lane and probe with a few rows
until one succeeds. Otherwise an outage turns the backlog into `unknown`,
never resent.

A retry is a new `due_at`, later each time and partly random
([timeouts and retries](../decisions/timeouts-and-retries.md)). The worker
never sleeps on a row. **The expiry ends it.** A code might live 5 minutes, a
campaign a day. Pass the limit on where the provider takes one: Apple's push
service accepts an expiry with each send, and Twilio, a text message company,
queues for 10 hours by default and suggests a shorter validity for one-time
codes. Advice differs: FCM says a send still failing
after 60 minutes should not keep being retried, while Amazon's
notification service gives push, SMS and email about 6 hours. Choose by how long the message is useful.

**An hour without push.** At peak, 694 × 3,600 = 2.5 million normal and
urgent pushes arrive. With the lanes paused, all but the calls already in
flight and the probes stay waiting, never sent. Codes older than 5 minutes are marked `expired` at claim
time, without spending any rate. Suppose the rest are order updates and the
like, still worth sending, in the normal lane. It drains at its 4,000 while,
at most, 694 keep arriving: 2,500,000 ÷ (4,000 − 694) = 756 seconds, about 13
minutes.

</details>

### Step 7: opt-outs and addresses

Decide when to check what the user wants.

<details>
<summary>Check at send time, and what can still slip through</summary>

Store opt-outs as (user, category, channel). What someone is told about and
how they are told are two separate settings; Slack, the chat company,
described rebuilding its preferences to separate them. Sign-in codes offer no
opt-out.

**Check when you send, not when you accept.** A campaign row can wait most of
an hour, a retry longer, so the claim does the check. Read it
from the primary database, not a copy that lags.

**What still slips through.** An opt-out saved after the claim is missed. The gap is the length of one call, plus any wait in the
provider's own queue. So do not hand a provider more than it can send soon;
your rate share does that. 

**Addresses go bad.** Keep a **suppression list** of addresses that must not
be mailed: hard **bounces** (the address does not exist) and complaints.
Amazon's email service can keep one, but Gmail does not report complaints to
it. Check it where you look up the address, just before the call, and mark a
blocked send `suppressed`, like an opt-out. Store when
each device token was last updated, drop those reported unregistered, and
prune stale ones; FCM treats an Android registration as expired after 270
days without activity.

**Email has sender rules.** Gmail requires senders above 5,000 a day to Gmail
addresses to set up three kinds of email authentication (SPF, DKIM and
DMARC), to offer one-click unsubscribe on marketing and subscribed mail, and
to keep reported spam below 0.3%. You send about 4.5 million emails on a
campaign day; if more than 5,000 go to Gmail, these apply. One-click
unsubscribe is two message headers naming an HTTPS address that accepts a
POST request, with both headers covered by the email's DKIM signature. The
request writes your `opt_outs` table.

</details>

### Step 8: order, and telling the team

Decide what happens to "shipped" once "delivered" is queued, and what a team can ask.

<details>
<summary>Replace what is out of date, and keep a trail</summary>

Promise no order between messages. Where a newer one makes an older one
wrong, let the team send a **replace key**, such as `order-81`, and a version
number made where the change happens
([ordering](../decisions/ordering.md)). The key belongs to the team, so two
teams' `order-81` do not collide. Intake, in one transaction:

1. Looks up (team, key), and answers a retry with its first result.
2. Saves the version for that team and replace key only if it is higher than
   the saved one. Otherwise it drops the request and answers `superseded`.
3. Inserts the new sends, each carrying the replace key and version.

The claim in step 5 then drops a send with an older version, which also
covers an older message that comes back to `waiting` after a failed try. A
message already being sent still goes, and may land after the newer one. Put
the time in the text if that matters. Delete
`replace_keys` rows not updated for 30 days.

**"Did it arrive?"** Each send row answers: waiting, sending, sent, failed,
expired, suppressed, superseded or unknown, with the provider's own message
ID. `sent` means the provider accepted it, not that anyone saw it. Slack
described tracing each notification from trigger to opened and read, and said
support triage time fell 30%.

**Watch** each lane's oldest due row, the share of failed and unknown, and
repeated content to one user. Send those alerts by a route that avoids this
service.

</details>

### Step 9: the designs not chosen

Name two other designs and when each is right.

<details>
<summary>The alternatives, compared</summary>

**Each team calls the providers itself.**  Grow Therapy
started this way and reported scattered logic, and provider delays reaching
user requests. With 20 teams you would also have 20 versions of opt-outs and
no shared quota. Fine for one team with one channel.

**A queue broker, one queue per channel and lane.** It takes the claim off the database, which in our test could then carry about 1.4 to 1.8 times more. But
preferences, records and duplicate checks stay in the database, and you add a
second system and an outbox between them. It wins when messages wait despite
more workers, claims have become ten times slower although the database is still clearing
away deleted rows normally: the signs in [queue or log](../decisions/queue-or-log.md).

**A log of events that the service reads.** Good when several readers need the
same events. Here one reader does, and a single failing message holds back
its partition of the log until you set it aside.

</details>

## Where designs go wrong

<details>
<summary>Mistakes and production failures (open after the steps)</summary>

**Mistakes in the exercise**

- **One queue for everything.** The code waits behind the campaign.
- **Separate queues, one shared quota.** The campaign spends it first.
- **Checking preferences at intake only.**
- **Retrying every error**, including a dead token.

**How this design fails in production**

| What breaks | How it shows | Defence |
|---|---|---|
| Provider down | Oldest due row ages | Pause lane and feeder, probe, expiry |
| A lane's workers die | That lane ages | Run at least two; alert on age |
| Calls get slow | Rate falls below the share | Time limit, cap calls in flight |
| A team floods you | Its rows fill a lane | Limit each team at intake |
| Database down | Nothing is accepted or sent | A second copy ready to take over; outboxes |
| A bad message crashes workers | The same row returns | Cap attempts, set it aside |

The database is the one part everything needs, codes included. If that is not
acceptable for codes, give them their own database.

</details>

### What happened to others

<details>
<summary>Three published accounts</summary>

**A limiter that duplicated.** Buttondown, a newsletter service, reported that
a bug in its per-domain rate limiting sent five newsletters many times over.
An alert on duplicate deliveries caught it, and a flag turned the limiter off.

**An alarm on the thing it watched.** Buttondown also reported, in July 2026,
that an outside interface throttled its workers, their retries stalled the
queue, and the alerting missed it because it ran on the same queue.

**The broker behind the sender.** PagerDuty, an incident alerting company,
reported that in August 2025 a logic error created a new producer for its
message log on every request until the log cluster failed. About 23% of
notifications were delayed by 5 minutes or more.

</details>

## Going deeper

### A campaign in seconds

<details>
<summary>What changes if an hour is far too slow</summary>

Duolingo, a language learning app, described in 2024 sending one campaign to
about 4 million devices with a target of 5 seconds. It prepared the audience
ahead, held it in worker memory, added servers beforehand and packed hundreds
of users into each queue message. It reported 95% sent in 3.9 seconds, a
figure about leaving its system, not arriving on phones.

At that speed 4,000,000 ÷ 5 = 800,000 a second is far beyond both our database
figures and the FCM default. Duolingo's speakers said Apple and Google told
them there was no specific limit for their burst. Ask your provider before
you design. And if you read preferences when you prepare an audience, a later
opt-out is missed unless you check again.

</details>

### At ten times the traffic

<details>
<summary>The numbers again</summary>

Messages from requests rise to 8,680 a second at peak. Campaigns of 100 million
in an hour add 27,778 pushes a second, and email 1,500. The total, about 38,000,
is within 1.5
times the jobs table's 54,000, too close to trust.

- **All three provider limits break, email worst.** Email needs
  1,480 + 1,500 = 2,980 a second against 400, about 7 times over. SMS needs 260
  against 50, about 5 times. Push needs 6,940 + 27,778 = 34,718 against 10,000,
  about 3.5 times. Ask for more, or let campaigns take longer. FCM does not
  promise more: a standard request raises the quota by at most 25%, and larger
  temporary rises need notice to support and have yearly limits.
- **Split the sends by user** across databases
  ([when to split a database](../decisions/shard-a-database.md)). A user's
  preferences, tokens and sends then stay together.
- **Or move the waiting rows to a broker**, keeping records in the database.
- **History moves out.** 135 GB a day does not belong in the hot database for
  a month.

</details>

### What a senior reviewer pushes on

<details>
<summary>Three questions</summary>

- **Who stops one user getting 30 messages a day?** A cap per user over
  non-urgent kinds, checked in the claim. The device has limits too: FCM
  allows one Android device 240 messages a minute.
- **Do you wake people at night?** Set `due_at` from the user's time zone for
  non-urgent kinds, and expect a morning spike.
- **Should a failed push become a text?** Only for kinds that pay for it, and
  only after a clear failure. After "unknown" it may mean two messages.

</details>

## Check yourself

<details>
<summary>1. A 10 million push campaign is running. What two things keep a sign-in code fast?</summary>

Its own workers, so no campaign row is ahead of it, and its own share of the
provider's rate, so the campaign cannot spend the quota it needs. That covers
a first try that gets an answer, not a lost reply.

</details>

<details>
<summary>2. A team adds a weekly SMS digest to 1 million users. SMS allows 50 a second: urgent texts have 30 and normal ones 20. What do you do?</summary>

Put it in a bulk lane with its own share. Today's shares leave none. If normal
texts peak at 10 or less, move 10 from normal to bulk, never from urgent:
1,000,000 ÷ 10 = 100,000 seconds, nearly 28 hours. Usually too slow, so ask the provider for a higher limit or cut the
audience. Keep it out of the normal lane.

</details>

<details>
<summary>3. After a deploy that restarted all workers, some order updates are marked `unknown` and a few users got a code twice. Is something broken?</summary>

No, that is chosen. Calls cut off by the restart left rows in
`sending`: codes were sent again, other kinds marked `unknown`. To lose fewer,
let workers finish their calls before they stop.

</details>

## Read or watch next

- **Grow Therapy, scaling notifications** (about 5 minutes). A small team's
  engine.
  [Read](https://engineering.growtherapy.com/post/scaling-notifications-at-grow-therapy-deliverability-and-reliability-at-scale)
- **Yanacek, avoiding queue backlogs** (about 25 minutes). Priority and
  recovery.
  [Read](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)
- **Duolingo, QCon talk** (49 minutes; we read the transcript). A send under a
  deadline.
  [Talk](https://www.infoq.com/presentations/duolingo-high-scale-notification/)

Reading times are our estimates.

## Sources

All read on 26 December 2026. For the talk we read the transcript and watched
nothing.

| Source | Access | Used for |
|---|---|---|
| David Yanacek, [Avoiding insurmountable queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/), Amazon, 2019 | full text read | Separate queues, expiry, watching message age |
| Grow Therapy, [Scaling notifications](https://engineering.growtherapy.com/post/scaling-notifications-at-grow-therapy-deliverability-and-reliability-at-scale) | full text read; images not seen | Direct calls, priority queues |
| Slack, [Tracing notifications](https://slack.engineering/tracing-notifications/) | full text read; images not seen | Tracing and triage time |
| Coronel and Kannan, [How Slack rebuilt notifications](https://slack.engineering/how-slack-rebuilt-notifications/), 2026 | full text read; images not seen | Separating preference settings |
| Firebase, [FCM throttling and quotas](https://firebase.google.com/docs/cloud-messaging/throttling-and-quotas) | full text read | Quotas and quota increases, device limit |
| Firebase, [Sending FCM messages at scale](https://firebase.google.com/docs/cloud-messaging/scale-fcm) | full text read | Ramp up, quarter hours, request time limit, error handling, giving up |
| Firebase, [Registration management](https://firebase.google.com/docs/cloud-messaging/manage-tokens) | partial read: staleness and error responses | Dead and stale tokens |
| Firebase, [FCM error codes](https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode) | partial read: the unregistered, sender mismatch, credential and quota entries | Sender ID mismatch, unregistered tokens, the iPhone and web credential error, device limit |
| Apple, [Communicating with APNs](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/CommunicatingwithAPNs.html), archive, 2018 | full text read | Expiry per send, status 410 |
| AWS, [SNS delivery retries](https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html) | full text read | Long retry horizon, retryable errors |
| AWS, [SES suppression list](https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html) | partial read: considerations and behaviour | Bounces and complaints |
| Google, [Email sender guidelines](https://support.google.com/a/answer/81126) | partial read: sender requirements, unsubscribe, spam rate | Email rules |
| [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058.txt), one-click unsubscribe | partial read: sections 3 and 4 | The two headers and the POST |
| Twilio, [Queueing and latency](https://www.twilio.com/docs/messaging/guides/scaling-queueing-latency) | partial read: queue and validity period | Text queue and validity |
| Pellegrino and Zhou, [How we created a high-scale notification system](https://www.infoq.com/presentations/duolingo-high-scale-notification/), QCon London 2024 | transcript read; slides not seen | The 5 second campaign |
| Buttondown, [Duplicate sends](https://buttondown.com/blog/incident-0021) | full text read | The duplicate incident |
| Buttondown, [Email sending delayed](https://buttondown.com/blog/incident-0033), 2026 | full text read | Alerting on the same queue |
| PagerDuty, [August 28 Kafka outages](https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/), 2025 | full text read | The delayed notifications |

**Our own reasoning, not taken from a source:**

- The inputs in the brief, except the FCM push limit.
- The assumed row size, and all the arithmetic.
- Reading preferences at preparation and missing a later opt-out.
- Our two tests on PostgreSQL 16 and what we conclude from them.
- Pausing a lane and probing, the urgent peaks we assume, calls in flight at an
  assumed 200 milliseconds, and putting mass notices in the bulk lane.
- The table design, daily partitions, lane shares, the campaign feeder's
  numbers, the states, both statements of SQL and the claim number rule.
- Which kinds are resent after no reply, checking opt-outs in the claim, the
  gap that leaves, replace keys, and what to watch and how to alert.
- Handling of bad credentials and of many sender mismatches, lowering the rate on a 429, the failure table,
  and why each alternative loses here.
- The ten times case and the three reviewer questions' answers, apart from
  what is credited to FCM.
