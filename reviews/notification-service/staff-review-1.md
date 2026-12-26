**Verdict: FAIL**

# Staff review 1: a notification service

Run: the page's claim statement on PostgreSQL 16 in my own container (since
removed), 30 daily partitions, 2.9 million sent rows and 5,000 waiting, with a
primary key of (request_day, id) and the partial index on waiting rows. FCM's
error table: https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode

## Errors

### E1. The claim, as printed, reads every partition in full

`WHERE s.id = due.id` carries no partition column. The plan was a hash join with
a sequential scan of all 30 days: about 500 ms for 100 rows at 2.9 million rows.
At the page's 27 million rows a day, a claim takes far longer than that, and no
number of lanes reaches 4,018 a second. The throughput test did not use this
statement on partitions, so it does not warn the reader.

Fix, tested at about 2 ms:

    SELECT request_day, id FROM sends ...
    FROM due WHERE s.request_day = due.request_day AND s.id = due.id
    RETURNING s.request_day, s.id, ...

Say that later updates of a row name `request_day` too, and that the sweep needs
an index on `claimed_at` where `state = 'sending'` (the only index implied is on
waiting rows, so each sweep also scans 30 days). Say the test table was not
partitioned, if it was not.

### E2. A provider that stops answering burns the backlog into `unknown`

Scenario: push times out, or refuses connections, for an hour. The table says
"No reply: the rule of step 5", and step 5 marks everything except codes and
alerts `unknown`, never to be resent. Workers keep claiming at their lane rate,
so order updates and other normal pushes are used up as fast as they arrive.
"An hour without push" says the opposite: the rows wait and drain afterwards.
That holds only if the provider answers with 429 or 5xx.

Fix: "no reply" means the request was sent and no answer came. A failure to
connect is a retry. After several timeouts in a row, stop claiming in that lane
and probe with a few rows. Then limit the hour example to rows never sent.

### E3. A retried old message arrives after the newer one

Scenario: "shipped" is in `sending` when "delivered" is accepted, so it is not
marked `superseded`. The call returns 429 or 5xx (or is a code the sweep
requeues), the row goes back to `waiting`, and it is sent after "delivered",
perhaps after an hour of backoff. "A message already being sent still goes" does
not cover a later retry.

Fix: when a row with a replace key would return to `waiting`, compare its version
with the saved one and mark it `superseded` if older (or make the claim do it).
Also say the key is scoped by team, or two teams' `order-81` collide.

### E4. One 403 for one token stops the whole push lane

The table says "401 or 403, your credentials: stop the lane and page". FCM
returns 403 `SENDER_ID_MISMATCH` for a single registration token that belongs to
another sender (a test build, a changed Firebase project). Followed literally,
one such row in the urgent lane stops every sign-in push.

Fix: "403 `SENDER_ID_MISMATCH` from FCM is one bad token: fail that row and drop
the token". Stop the lane on credential errors only.

### E5. The SMS shares can hold up codes, and self-check 2 makes it worse

SMS peaks at 26 a second. Its urgent share is 20, and the page never says how
many texts are codes. Sign-in codes are a usual use of SMS. At 26 urgent a
second the lane falls behind by 6 a second while normal's 30 sits idle (shares
are fixed): after 100 seconds a new code waits about 30. That breaks the
5 second promise with the provider healthy and under its limit.

Self-check 2 then takes 10 from urgent for a weekly digest, leaving codes 10 a
second.

Fix: state the assumed urgent SMS peak, or set the shares to 30 / 20 / 0 and say
that non-urgent texts are under 20 a second. In self-check 2, take the digest's
10 from normal if there is room, never from urgent.

### E6. The outage drain uses a rate the design does not allow

"Those two lanes drain at their 5,000" needs lanes to lend each other capacity,
which step 4 rules out. A backlog of order updates sits in the normal lane, at
4,000: 2,500,000 / (4,000 - 694) = 756 seconds, not 581, and not "under
10 minutes". (Subtracting all 694 from the normal lane is slightly pessimistic.)

Fix: "the normal lane drains at 4,000 ... about 13 minutes".

## Gaps

- **The 5 second promise and lost replies.** A call may run 10 seconds, and a
  dead worker's code is resent only after 60. "While the provider is up" does not
  cover either. Narrow the promise to a first attempt that gets an answer.
- **Codes by text.** Step 5 says to resend codes, and also "campaigns and texts
  above all" are not resent. Say which wins for a code sent by SMS. The SQL
  resends it.
- **Batching widens the duplicate and loss window.** Step 3 says to mark in
  batches; step 5 speaks of one message. A worker that dies with a batch
  unmarked resends up to a batch of codes, and marks rows it never called as
  `unknown`, which are then never sent. One sentence.
- **The test is not the workload for intake.** Requests arrive one per commit
  (up to 579 a second), not 100 rows per commit. It is within the 4,200 and
  7,500 measured with 64 connections, but 8 connections managed only 600 to 700.
  Say so, and say the test omitted the opt-out check and partitions if it did.
- **Question 3, "what do you run", has no number.** 3,694 pushes a second at an
  assumed 200 ms a call is about 740 calls in flight. Without it a reader cannot
  size workers or the in-flight cap.
- **A mass security alert is urgent too.** A breach notice to all users enters
  the urgent lane, oldest first, and codes queue behind it (10 million at 1,000 a
  second is nearly three hours). Say that bulk alerts go in the bulk lane.

## Notes

- "About 2.6 million emails a day" leaves out the 2 million campaign that step 2
  assumes daily; with it, about 4.6 million. The conclusion is unchanged.
- The feeder's 10,000 and 30,000 are for push. Email at 150 a second needs its
  own numbers (30,000 waiting would be 200 seconds).
- "400 or 404: failed" and "'unregistered': delete the token" both match FCM's
  `UNREGISTERED`, which is a 404.
- APNs and FCM also use 429 for too many messages to one device. That should not
  lower the whole lane's rate.
- If `requests` is partitioned by day like `sends`, the (team, key) rule would
  need the day and a retry across midnight would duplicate. Say it is not.
- The arithmetic for rates, campaign durations, storage and ten times checks
  out. The broker comparison is on the same database basis.
- A smaller design (one database, no broker) is what the page already proposes;
  I found nothing to remove.
