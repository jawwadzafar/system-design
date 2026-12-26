**Verdict: FAIL**

# Staff review 1: A chat service (step 69)

Reviewed 2026-12-26. Read the page, both pictures, `research/chat-service/`,
the push-or-poll page and the test scripts. Ran the page's function in a
throwaway PostgreSQL 16 container (removed). Did not rerun the load tests.

The shape is right: one log, a locked counter, client IDs, catch-up by number,
publish to all. The arithmetic I rechecked holds. The errors are at the edges
between membership, sync, push and failover.

## Errors

### E1. A retry delivers a message to someone who joined after it

The duplicate path returns the **current** members. Message 1 is stored and the
reply is lost. User 3 joins (entry 2). The sender's phone retries, possibly
hours later, since unconfirmed messages survive restarts. Run result:

```
first | 1 | f | {1,2}
retry | 1 | t | {1,2,3}
```

The server publishes message 1 to user 3, who may only read numbers after
`joined_seq`. This also contradicts "History reads check membership".

Smallest fix: add `AND joined_seq < n` to the final SELECT.

### E2. The first-unread push rule goes silent, and stays silent

"Send one only if the read position is one behind this message." Once the read
position is two behind for any reason, no later message in that conversation
ever sends a push, until the person opens it, which they have no prompt to do.
Realistic ways to get there:

- **You send, then close the app.** Nothing on the page moves the sender's
  `read_seq` when they send. The reply arrives and `read_seq` is two or more
  behind. No push. This is the most ordinary exchange in chat.
- **A join or leave** takes a number that sends no push. Everyone who had read
  up to then is now two behind at the next message.
- **A new member** has `read_seq` 0 (the schema default), so never gets a push
  for the group. Their unread count is also the whole history.
- **The app closed under 75 seconds ago.** The live key still exists, so the
  first message is skipped, and then all the rest are too.
- The one push is lost because the server died (the page admits this loss, but
  says nothing about the silence that follows).

Smallest fix: drop the read-position test and limit volume by time, for example
at most one push per member per conversation per minute (a Redis key that is
set only if absent, with an expiry). It cannot get stuck. Separately, say that
sending sets the sender's read position and joining sets it to `joined_seq`, so
unread counts are right.

In the same step, say that "online" is per person: a desktop left open
suppresses the phone's push. That is a choice, but the reader should see it.

### E3. Someone removed while offline never finds out

The list is what a returning device asks for, and it covers current
memberships (the tested query has `left_seq IS NULL`). A removed person's
closed laptop reconnects: the group is absent, and the rule "compare and fetch
only those that moved" says nothing about an absent one. It never fetches the
messages sent before the removal (which "an offline one catches up later"
promises), never gets the removal entry (sent once over a lossy bus), and keeps
showing the group. Their other phone, offline at the time, does the same.

Smallest fix: the list also returns conversations the person has left, marked
as left, with `left_seq` as the last number.

### E4. A join or leave leaves a hole in the log

Step 6 says the change "takes a number and records it: `joined_seq` or
`left_seq`". Those are columns on `members`. Nothing puts a row at that number
in `messages`, and the run above shows a log with no entry 2. Built that way,
every device that gets message 3 while holding 1 fetches after 1, receives only
3, and still has a gap. This breaks the reason given for the lock ("numbers
with no holes").

Smallest fix: "it also inserts a row in `messages` at that number, saying who
joined or left". (The `sender_id` and `client_id` columns then need a value or
a kind column; one clause.)

### E5. "Promote the standby that is furthest ahead" can still reuse numbers

With one of two required, one standby may be far behind (slow, or cut off)
while the other confirms every commit. If the primary and the up-to-date
standby are lost or unreachable together (same rack or zone), the lagging one
is the furthest ahead of those you can see. Promoting it hands numbers out
again: the exact failure the paragraph warns about.

Smallest fix: "Promote only after you have heard from both standbys, and pick
the one furthest ahead. If you cannot, wait, or accept the loss and change the
history version." Also widen "change it on any restore" to any promotion that
may have lost commits; check yourself 3 already assumes that.

## Gaps

- **Bus count omits read positions.** 3,300 reports a second are "published",
  which is 26,400 deliveries on 8 servers, more than the 12,000 given "in all".
  Total about 38,400. Redis still copes. At ten times the load the omitted part
  is 33,000 x 80 = 2.6 million on top of 1.2 million, so say that reads are
  routed too.
- **"Not a member" blocks the outbox.** With one message in flight per
  conversation and retries, a permanent rejection must stop the retries and be
  shown.
- **The sending device gets its own push**, possibly before the reply. Say the
  push carries the client ID, or the message shows twice.
- **Fetch rules disagree.** The picture says "fetch all after h"; connect says
  take the latest 50 and mark a gap. A device just added to a busy group has no
  h. Say the 50 limit applies to both, and that h starts at `joined_seq`.
- **Ten times: "a per-user index ... updated after the send".** If it is
  updated per send, it is the inbox write rate the page rejected (about 177,000
  a second at ten times). If it only lists memberships, update it on join and
  leave.
- **Test basis.** The data set has 200,000 users; the brief has 1 million daily.
  At 50 conversations each that is 50 million membership rows, not 10 million.
  Each rate was also measured alone, while sends, list reads and read updates
  share one database. Say both.
- **A commit wait that is cancelled** (a driver's deadline sends a cancel)
  returns success with a warning in PostgreSQL, with the row only on the
  primary. "Sent" then does not survive losing it. Tell the server not to
  cancel a commit, or to treat that warning as failure.
- **Redis down** also removes every live key, and pushes to offline members
  depend on those keys. "Nothing depends on it for delivery" should say what
  the push step does then.
- **The old primary** must be stopped before promotion; a link to the
  replication page is enough.
- **Leave then rejoin** overwrites `joined_seq` and `left_seq`, so earlier
  history disappears. Say so.
- **History version** should make devices discard cached messages as well as
  numbers.

## Notes

- 20 x 200,000 / 30 is 133,333 keys; the page's 134,000 comes from the rounded
  6,700.
- The two shapes are compared fairly. A smaller design without Redis is not
  obviously available at 8 servers, and none needs to be argued.
- The sizing sums (11.8, 17,700, 19,200, 12 GB, 4.4 TB, 472 million, 2,200,
  6,700, 670, 3,300, 420) and the picture of the whole design agree with the
  text.
