---
title: "A chat service"
slug: chat-service
type: case-study
stage: case-studies
learned:
  - "Size a chat service and compare storing each message per conversation with storing it per member."
  - "Number messages and accept resends so that retries, failures and reconnects neither lose nor repeat them."
  - "State what a chat service does when a server, the message bus or the database stops."
summary: "Design one-to-one and group chat: sizing, one log per conversation, order, resend without duplicates, sync across devices, groups, online status and failure."
minutes: 21
status: published
fact_check: pass          # round 5, 2026-12-26, reviews/chat-service/fact-check-5.md
comprehension: pass       # round 2, 2026-12-26, reviews/chat-service/comprehension-2.md
last_reviewed: 2026-12-26
---

# A chat service

## The brief

Design one-to-one and group chat for 1 million daily users. At peak, 200,000
devices are connected and users send 1,500 messages a second. Nine in ten go
to one-to-one conversations; the rest go to groups averaging 100 members,
capped at 500. A person may use five devices.

Once the sender sees "sent", the message must not be lost, and everyone in the
conversation sees one order. An online device gets it within a second; an
offline one catches up later. Show how far each person has read, and who is
online.

## Before you start

It leans on these earlier steps:

- [How does the server tell the client something changed?](../decisions/push-or-poll.md)
  Held connections, and catching up by number.
- [Does order matter?](../decisions/ordering.md)
- [What does "delivered" mean?](../decisions/delivery-guarantees.md)
- [How do you make a retry safe?](../decisions/idempotency.md)
- [Build the feed when you write or when you read?](../decisions/fan-out.md)
- [How do copies of data stay in step?](../blocks/replication.md)
- [Where does state live?](../decisions/where-state-lives.md)
- [How do you change two systems together?](../decisions/cross-service-transactions.md)

## Your turn

Take 45 minutes and paper, before opening anything.

1. What would you assume that the brief does not say?
2. A message goes to a group. What do you store, and how many rows a second is
   that at peak?
3. What is the smallest set of parts that meets the brief?
4. The sender's phone loses signal just after sending, and tries again. What
   stops a second copy, and what fixes the order?
5. A laptop was closed for a week. What does it ask for?
6. Someone is removed from a group while others are typing. What may they
   still receive?
7. A server dies with its connections. Then the database. What happens?

## A worked answer

One reasonable design, not the only one. Decide each step before opening it.

### Step 1: fix the promises

Decide what "sent" means, what is ordered, and what you leave out.

<details>
<summary>Assumptions to add before designing</summary>

- **"Sent" means stored** so that losing one database machine does not lose it.
  It says nothing about anyone having seen it.
- **Order is per conversation.** Nobody needs two different conversations
  ordered against each other.
- **The one-second promise covers the normal case.** After a failure, late is
  acceptable and lost is not.
- **Online status may be wrong** for a minute or so.
- **Sign-in exists already.**
- **Left out:** attachments, end-to-end encryption, search, editing and
  deleting.

</details>

### Step 2: size it

Decide what one message stores, and count the peak both ways.

<details>
<summary>Rows, bytes, and the choice between two shapes</summary>

On average a message has 0.9 × 2 + 0.1 × 100 = **11.8 members** to reach,
the sender included. That is 1,500 × 11.8 = 17,700 member deliveries a second.
Inboxes write one message row and one row per delivery:
1,500 + 17,700 = 19,200 rows a second.

There are two shapes:

- **One log per conversation.** Store the message once. Each member reads the
  conversation's log.
- **One inbox per member.** Also add a row for each member. Meta described a
  queue of this kind for each user in its Messenger app in 2014.

| At peak | One log | Inboxes |
|---|---|---|
| New rows/s | 1,500 | 19,200 |
| Catch-up | 1 per changed chat | 1 in all |

For storage, suppose 40 million messages a day, 40 per user. In a test of
ours, a million messages with 100-byte bodies took about 300 bytes each with
indexes. That is **12 gigabytes (GB) a day**, about 4.4 terabytes a year. An
inbox design adds 40 million × 11.8 = 472 million small rows a day on top.

**We pick one log per conversation.** It writes far less, and a group of 500
costs one message row, not 501. The price is paid on catching up, which step 5
keeps small.

</details>

### Step 3: the smallest design

Decide which parts you need, and how a message reaches a device connected
somewhere else.

<details>
<summary>Three parts, and no routing table</summary>

- **Chat servers**, identical processes. Each holds WebSocket (or Server-Sent
  Events, a one-way stream) device
  connections and answers ordinary requests, including sending. Slack also
  sends by ordinary request and delivers over WebSocket. Suppose one server
  carries 25,000 connections: 200,000 ÷ 25,000 = **8 servers**. Load-test that,
  and add one or two spares.
- **PostgreSQL**, the truth: conversations, members and messages.
- **Redis**, an in-memory data store, as a **bus**: what one server
  publishes, every subscribed server receives. It also holds online status.

**Publish to everyone.** After storing a message, the chat server publishes it
once, with the list of member IDs. All 8 servers receive it, and each sends it
to those of its own connections that appear on the list. No table says which
user is on which server.

For messages, the bus then delivers 1,500 × 8 = 12,000 a second. Step 5's read
updates are published too, and add more. Publishing
to one bus channel (a named stream that a server subscribes to) per member instead would cost up to 17,700 publishes a
second, plus subscribing as people come and go. A list of 100 eight-byte IDs
is under 1 kilobyte (KB); 500 IDs are 4 KB.

In our tests, one Redis 7 on a 24-thread machine took between about 110,000
and 200,000 publishes a second of 1,000 bytes with 8 subscribers, depending on
which of two Redis container images we used and what else the machine was
doing. With 5,000-byte messages published
as fast as it would go, it **closed the subscribers' connections**. We think,
but did not check, that they fell behind and Redis drops a subscriber whose
unread backlog grows too large. So load-test with your own message sizes, and
have a chat server expect to be cut off (step 8).

**Treat the bus as lossy.** It only makes delivery fast. A device that misses
a push finds the message in the database, by its number.

**Why not a queue or a log system between send and database?** At this rate
the database keeps up (next step), and "sent" then means stored, with no
second system to run.

Publishing gets a message to every server's door, so each server handles all
1,500 a second. That stops being sensible at many more servers; see
[ten times the load](#at-ten-times-the-load).

![A device sends by ordinary request to one of 8 chat servers. That server stores the message in PostgreSQL, then publishes it on Redis. Every chat server receives it and pushes it over held connections to its own devices that belong to members. PostgreSQL has two standbys.](../assets/chat-service/whole-design.svg)

*Figure: the parts, and one message's path. Our own design.*

</details>

### Step 4: send once, in one order

Decide who numbers messages, and what a second attempt does.

<details>
<summary>A number from the database, an ID from the client</summary>

**The ID.** The device makes a random ID for the message before its first
attempt, and sends the same ID every time. The Matrix chat protocol calls this
a transaction ID. The database allows one message per conversation, sender and
ID.

**The number.** Each conversation's row holds its last number. Sending takes
the row's lock, raises the number and inserts the message in one transaction.

```sql
CREATE FUNCTION send_message(
  c bigint, s bigint,
  cid uuid, txt text,
  OUT n bigint, OUT dup boolean,
  OUT recipients bigint[])
LANGUAGE plpgsql AS $$
BEGIN
  -- sends here take turns
  PERFORM 1 FROM conversations
    WHERE id = c FOR NO KEY UPDATE;
  SELECT seq INTO n FROM messages
    WHERE conversation_id = c
      AND sender_id = s
      AND client_id = cid;
  dup := FOUND;
  IF NOT dup THEN
    UPDATE conversations
      SET last_seq = last_seq + 1
      WHERE id = c
      RETURNING last_seq INTO n;
    -- members only; own message read
    UPDATE members SET read_seq = n
      WHERE conversation_id = c
        AND user_id = s
        AND left_seq IS NULL;
    IF NOT FOUND THEN
      RAISE 'not a member';
    END IF;
    INSERT INTO messages
      (conversation_id, seq,
       sender_id, client_id, body)
    VALUES (c, n, s, cid, txt);
  END IF;
  SELECT array_agg(user_id)
    INTO recipients
    FROM members
    WHERE conversation_id = c
      AND left_seq IS NULL
      AND joined_seq < n;
END $$;
```

How to read it: `seq` is the message's number, `client_id` the device's ID,
`left_seq` is empty while someone is still a member, and `joined_seq`
is the number at which they joined. `FOR NO KEY UPDATE` locks the
conversation's row until commit, so the next sender there waits. `PERFORM` runs
a query only for its effect, here the lock. `FOUND` says whether the last
statement matched a row. A refusal undoes the whole transaction.

- The lock is held until the transaction commits. So number 8 cannot appear
  before number 7, and "everything after 6" never skips a late one.
- The duplicate check comes **after** the lock. A retry that arrives while the
  first attempt is running waits, then finds it. This relies on PostgreSQL's
  default, where each statement sees what had committed when it began.
- The server commits, publishes, then answers with the number.
- On a duplicate it publishes **again**, since the first attempt may have died
  between storing and publishing. `joined_seq < n` keeps it from anyone who
  joined after the message.

**The sender's own order.** A device keeps one unconfirmed message per
conversation in flight; the next waits. Otherwise a retried first message can
be numbered after the second. It saves unconfirmed messages on the device, so
they survive a restart, and retries with a growing, random delay. A refusal
such as "not a member" is final: stop retrying and show it, or everything
behind it waits. The sender's device also receives the push, perhaps before
the answer, so the push carries the client ID and the message is not shown
twice.

**Our test.** PostgreSQL 16 in a container on a 24-thread machine, default
settings, no standby, 4.5 million one-to-one and 10,000 group conversations,
on a machine doing other work, three runs of 20 seconds.

- One in ten sends to a group of 100: 1,300 to 1,900 a second on 8
  connections, 9,900 to 11,900 on 64.
- All to **one** conversation: about 200 to 500 a second.
- 100 connections sending one ID 3,000 times stored one message. 3,000
  different messages in one conversation got numbers with no gap.

So give the chat servers 64 database connections between them, not 8, which
in one run fell short of 1,500. One
conversation's limit is far above what people type. A standby that must
confirm each commit adds its delay while the lock is held, which we did not
test.

</details>

### Step 5: catch up, on every device

Decide what a device remembers, what it asks when it returns, and what "read"
costs.

<details>
<summary>One rule for pushes, one question on return</summary>

**Each device keeps the last number it holds for each conversation.** The
server keeps no delivery state per device, so a fifth device costs nothing
extra to store.

A pushed message applies the rule from
[catching up](../decisions/push-or-poll.md): next number, show it; lower or
equal, drop it; higher, fetch what is missing first.

![A message numbered n arrives and the device has every number up to h. If n is h plus one, show it. If n is h or less, it is a repeat: drop it. Otherwise something is missing: fetch after h, at most the latest 50.](../assets/chat-service/push-rule.svg)

*Figure: what a device does with a push. Fetched messages are then shown, and h
moves up to the last one.*

**On connect,** the chat server first adds the connection to those it pushes
to. Then the device asks for its conversation list: each one's last number and
read position. It compares and fetches only those that moved. In the other
order, a message sent after the list was read but before the server added the
connection would be missed by both, and show up only with a later message or a
later check.

The list also includes conversations the person has left, marked as left, with
`left_seq` as the last number. So a laptop that was closed during a removal
still fetches what came before it, then stops showing the person as a member.

Any fetch, on connect or after a gap, takes at most the latest 50 messages. If
there were more, the device records the new last number, marks a gap and loads
older ones when the user scrolls. Matrix's sync does the same with its
"limited" timeline. A device with nothing for a conversation starts from
`joined_seq`, so a new phone asks the same question under the same limit.

**Cost.** Our data set has 10 million membership rows, 50 for each of 200,000
users. At 1 million daily users it would be 50 million, which we did not test.
On it, the list query ran about 13,500 times a second on 8 connections and
22,000 on 64. Each changed conversation then costs one more read, which we did
not include.

**A push lost with nothing after it** leaves no gap to notice. So each device
also asks for the list every 5 minutes, at random offsets:
200,000 ÷ 300 = 670 a second. In that rare case a message can be 5 minutes
late, not 1 second.

**Read position** is one number per member: "read up to 41". It only moves
forward, and reading on the phone clears the laptop, because the change is
published to the person's own devices and to the other members of a one-to-one
chat. In a group, others' positions are fetched when it is opened. Sending
sets the sender's position to the new message, and joining sets it to
`joined_seq`. Unread is last number minus read number, which also counts join
and leave notices.

A device reports it at most every few seconds, and one report covers many
messages. Suppose one a minute from each connected device:
200,000 ÷ 60 = 3,300 updates a second. Each is also published, so on 8 servers
the bus delivers another 26,400, about 38,400 in all. In our test, the database did about 12,000 to 15,000 such updates a second on
64 connections.

**So is one database enough?** We take it to be. The peak needs 1,500 sends and
3,300 read updates a second, with 670 list reads in normal running or 3,300
when everyone reconnects (below and step 8). Each is several times under its
measured rate. But each rate was measured alone, on 10 million membership rows,
and all three share one database. So load-test them together at 50 million
rows before relying on it.

A "delivered" tick per device is not in the brief. It would add a stored number
for each member and device, and a write as messages arrive.

</details>

### Step 6: groups

Decide what a group message costs, and what changes when membership does.

<details>
<summary>One row, many copies sent, and a numbered removal</summary>

A group message is one row and one publish. The cost is in the frames, the
messages sent down held connections: with one connected device per member, 500
per message. Across all conversations the
peak is at most 17,700 frames a second with one device each, about 2,200 per
server. Five devices each would be five times that.

Discord wrote that a server's (a community's) fan-out work grows roughly with
the square of its size: more members send more messages, and each goes to more
people. The cap of 500 is what keeps this design this simple.

**Joining and leaving are entries in the log.** A membership change takes the
same row lock and the next number. It writes that number to `joined_seq` or
`left_seq`, and inserts a row in `messages` at it, saying who joined or left,
with a column marking it as a notice. Without that row, the log would have a
hole that devices keep trying to fill. Every message is clearly before or after
the change.

- The list of recipients is read inside the send's own transaction. A message
  numbered after the removal does not include the removed person.
- History reads check membership: only numbers after `joined_seq`, and up to
  `left_seq`.
- The join entry is also sent to the person added, and the removal entry to
  the person removed. The query in `send_message` would leave both out, so a
  membership change builds its own list: the current members, plus the person
  removed. A device that gets a push for a conversation it does not
  know asks for its list.
- A message already on their device stays there.
- So a removed person can still receive any message numbered before the removal,
  even after the removal takes effect, by a late push or a fetch. Nothing
  numbered after it reaches them.
- Rejoining overwrites `joined_seq` and `left_seq`, so this design hides the
  history from before. Keeping it needs one row for each stay.

No server keeps a cached member list that could be out of date. That costs a
read of up to 500 rows per group send.

</details>

### Step 7: online status and offline devices

Decide how "online" is known, and what an offline member gets.

<details>
<summary>Expiring keys, and a nudge through the notification service</summary>

**Online** means at least one device has checked in recently. Every 30 seconds
a connected device sends a heartbeat, and its server writes a key in Redis that
expires after 75 seconds: 200,000 ÷ 30 = 6,700 writes a second. Online is per
person, so a desktop left open also stops notifications to the phone.

A device asks only about people **on its screen**, every 30 seconds. Slack
tells clients only about visible users. It wrote that once clients subscribed
to presence only for what was in view, the presence events they received fell
by a factor of 5. Suppose 20 visible people: 6,700 requests a second, reading
about 133,000 keys. Slack pushes changes; asking is less
to build and reads more. We load-tested neither way.

A lost key shows someone offline until the next heartbeat. Nothing depends on
it for delivery.

**Offline members.** After publishing, the chat server checks which recipients,
the sender aside, have no live key. It hands them to the
[notification service](notification-service.md) to send a phone notification
that means "open the app". To limit volume, send at most one per member per
conversation a minute: set a Redis key only if it is absent, expiring in 60
seconds, and notify only if that worked. A later message can always notify
again.

**This can exceed the notification limit.** At peak, messages reach 17,700 − 1,500 =
16,200 members a second, senders aside. At most 200,000 of the 1 million daily
users are online, so suppose four in five recipients are offline, with one phone
each: about 13,000 notifications a second. The one-a-minute rule removes little when
messages are spread over many chats. The
[notification service](notification-service.md) case assumed a quota of 10,000
pushes a second for all teams together. The quota is set by the provider, the
outside company that delivers to the phone, such as Apple or Google. So chat
needs a larger or separate quota, or fewer notifications: one
per member every 5 minutes, across all chats, means at most 1,000,000 ÷ 300 =
about 3,300 a second, even with every daily user offline, at one phone each and
counting no one else. More messages then get no notification of their own.

We rejected a rule tied to the read position, such as "notify only for the
first unread message": it can stay silent for as long as the position is behind. A time limit cannot.
Someone whose app closed under 75 seconds ago may still look online, so those
messages send no notification.

If the server dies first, that notification is never sent. The message is still
there when the app opens. If that is not acceptable, write a notification job as
a row in the same transaction as the message, and have a separate program read
committed rows and hand them to the notification service. This is the outbox of
[two systems](../decisions/cross-service-transactions.md). Write one job row
per message, not one per recipient, or you pay for the inbox rows again. The
reader can hand a job over twice after a crash, so it passes a key, the
conversation and number, to the notification service. The retried job must also
pass the one-a-minute limit: store the message number in the limit key, and let
that number through.

</details>

### Step 8: when parts stop

Decide what each failure does to "sent", to order and to the one second.

<details>
<summary>Server, bus, database, and everyone returning at once</summary>

**A chat server dies.** Its 25,000 devices reconnect to the others after a
random delay of up to 60 seconds, then catch up: 25,000 ÷ 60 = 420 list queries
a second. A send with no reply is retried with the same ID on any server.

**Everyone returns at once**, after a network or whole-service failure:
200,000 ÷ 60 = 3,300 a second, plus reads of what changed. Size the delay from
the spare capacity you measure, and have servers refuse new connections beyond
what they can take ([overload](../decisions/overload.md)). Before a deploy,
close connections gradually: at 100 a second, one server drains in 250 seconds.

**The bus stops, or cuts a server off.** Sends still commit. If Redis itself is
down, the live keys and notification limits are gone too, so send no phone
notifications until it returns. Jobs recorded as rows (step 7) wait until
then. The chat server
knows its subscription broke and tells its devices to ask for the list every 60
seconds: at worst 3,300 a second. When the subscription returns, each device
asks once, after a random delay, to collect what was missed.

**The database.** "Sent" promised to survive a machine. So run two standbys and
make each commit wait until **one of the two** has it. With one required
standby, its failure would stop all sends.

Never fall back to
[asynchronous copying](../blocks/replication.md) here. A promoted copy that
lacks the last messages would hand their numbers out again. A device holding
number 501 would then **drop the new 501 as a repeat**, and nobody would know.

**A cancelled wait also reports success.** Even with two standbys, a commit's
wait for one of them can be cancelled. In our test, the commit then succeeded
with a warning that began `canceling wait for synchronous replication`. The row
was committed on the primary, with no standby known to have it. So:

- **Answer "sent" only after a commit that completed its standby wait.** The
  warning raises no error. Find where your database driver reports warnings
  (often called notices), and check there after each commit. If this one is
  there, treat the send as failed: do not answer and do not publish.
- **The sender goes on seeing "sending"**, and the device retries with the same
  ID.
- **The retry is safe.** It finds the row and inserts nothing. It still locked
  the conversation row, so its own commit waits for a standby too, as it did in
  our test. When that commit returns without the warning, answer "sent".

Also set no driver deadline that cancels this commit. A cancelled commit's row
can be read from the primary by a list or history fetch, though no standby may
have it.

Before [promoting a standby](../blocks/replication.md), make sure the old
primary is stopped. Promote only after you have heard from both standbys, and
pick the one furthest ahead: with one confirmation required, the other may lag.
If you cannot hear from both, wait, or accept the loss and change the history
version below.

While there is no primary, sends fail. Devices show "sending", keep the
messages and retry with the same IDs; a send that had committed is found, not
stored twice. History waits, or comes from a standby and may lag.

**A restore from backup** also goes back in numbers. Keep a history version in
the reply to the conversation list request. Change it on any restore, and on any promotion that may have
lost commits. Devices then discard their numbers and cached messages.

</details>

## Where designs go wrong

<details>
<summary>Mistakes, and two reconnect incidents</summary>

In the exercise:

- **Ordering by device or server clocks**, when a number per conversation
  exists.
- **A new ID on each retry**, which makes every retry a new message.
- **Trusting the push**, with no way to fetch by number.
- **Sizing messages a second and forgetting reconnects.**

In production, a danger seen more than once is many clients returning together:

- **Gitter, 2015.** The chat company reported that one server's sockets
  dropped, and its users all reconnected at once and fetched fresh copies. One server
  alone had a timeout changed to adapt to load. This made the other servers
  close good connections, which caused more reconnecting.
- **Discord, 2026.** In its account of a voice outage, a scale-down ended 17%
  of sessions at once. The reconnects ran some gateway servers, which hold the
  connections, out of memory,
  and jammed the services controlling voice. Among its fixes: drain before scaling
  down.

*Defence:* step 8, rehearsed. Restart one server under load and watch the
database.

</details>

## Going deeper

### At ten times the load

<details>
<summary>What gives way first</summary>

15,000 messages a second, 2 million devices.

**Publishing to everyone** goes first. 2,000,000 ÷ 25,000 = 80 servers, each
receiving all 15,000: 1.2 million bus deliveries a second. Read updates add 33,000 × 80, about 2.6
million, so route those too. Now keep a record of
which servers hold a member of each conversation, or of which server each user
is on, and publish only there. Slack routes each channel to one channel server
chosen by a hash of its ID, and gateway servers, which hold the connections,
subscribe to the channels they need.

**The database** comes next: 15,000 sends a second is more than the 9,900 to 11,900 ours reached, and 120 GB a day is a lot for one machine.
[Split it](../decisions/shard-a-database.md) by conversation ID, which keeps
each send on one shard. The conversation list by user then crosses shards, so
keep a per-user index of memberships, updated on join and leave, not on each
send, and ask those shards for the last numbers.

**Old history** is the bulk. Discord partitions messages by channel and a time
window, and found busy channels made some partitions hot, taking far more
traffic than others. It put a service in
front that joins identical reads.

</details>

### What a senior colleague would push on

<details>
<summary>Three objections</summary>

**"An inbox per user makes sync one read."** True, and it also gives each
device one cursor (saved position), not one per conversation. It costs 12.8 times the rows here.
With small groups and users who reconnect constantly, it can be the better
trade.

**"Editing and deleting?"** Catching up by number sees only new entries. Make
an edit or a deletion a new numbered entry that names the old one.

**"Why hold a lock for a counter?"** Because it gives numbers with no holes,
which is what lets a device know it missed something. The price is one commit
at a time per conversation.

</details>

## Check yourself

**1. A send times out. The message was in fact stored. What happens on the
retry?**

<details>
<summary>Answer</summary>

The device sends the same ID. The function waits for the row lock, finds the
message and returns its number without adding one. The server publishes it again to members who joined before it; devices that have it drop it by its number.

</details>

**2. Product wants groups of 50,000. What do you revisit?**

<details>
<summary>Answer</summary>

The log is still one row per message, but each send reads 50,000 member rows
and publishes 400 KB of IDs, and sends up to 50,000 frames. Stop sending the
list: have each server know which of its users are in the conversation, and
decide how to keep that right when members leave. Also reconsider read
positions and who gets phone notifications.

</details>

**3. After a database failover, some users stop seeing new messages in busy
chats until they reinstall. What went wrong?**

<details>
<summary>Answer</summary>

Probably the promoted copy lacked the last commits, so numbers were handed out
again, and devices drop them as repeats. Check whether commits had stopped
waiting for a standby. Repair by changing the history version so devices
discard what they hold. The lost messages are not recovered by that.

</details>

## Read or watch next

- Slack,
  [Real-time Messaging](https://slack.engineering/real-time-messaging/),
  10 minutes: a whole send path.
- Meta,
  [mobile-first infrastructure for Messenger](https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/),
  10 minutes: a snapshot, then changes.
- Discord,
  [Maxjourney](https://discord.com/blog/maxjourney-pushing-discords-limits-with-a-million-plus-online-users-in-a-single-server),
  15 minutes: very large groups.
- Gitter,
  [incident update](https://blog.gitter.im/2015/04/09/gitter-incident-update/),
  3 minutes: a reconnect storm.

Reading times are our estimates.

## Sources

We did not watch or listen to any talk.

| Source | Access | Used for |
|---|---|---|
| Slack, [Real-time Messaging](https://slack.engineering/real-time-messaging/), 2023 | full text read | Channel servers and routing; sending by request, delivery by WebSocket; visible-only presence |
| Meta, [Messenger infrastructure](https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/), 2014 | full text read | A queue for each user |
| [Matrix Client-Server API](https://spec.matrix.org/latest/client-server-api/) | partial read | Transaction IDs; limited timeline |
| Discord, [Maxjourney](https://discord.com/blog/maxjourney-pushing-discords-limits-with-a-million-plus-online-users-in-a-single-server), 2023 | partial read | Growth of fan-out work |
| Discord, [Storing trillions of messages](https://discord.com/blog/how-discord-stores-trillions-of-messages), 2023 | full text read | Partitioning history; hot channels |
| Slack, [Flannel, an edge cache](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/), 2017 | partial read | Presence events after subscribing only to what is in view |
| Discord, [voice outage of 25 March 2026](https://discord.com/blog/behind-the-scenes-of-the-3-25-26-voice-outage) | full text read | Reconnect incident |
| Gitter, [incident update](https://blog.gitter.im/2015/04/09/gitter-incident-update/), 2015 | full text read | Reconnect incident |

**Our own reasoning, not taken from a source:** the brief and its inputs; every
calculation; our tests and their results; the function and the lock order;
publishing to every server; one message in flight per conversation;
republishing duplicates; the periodic list check; numbered membership entries
and the recipient list from the transaction; read positions; the heartbeat,
expiry and asking for status; the notification limit and volume; why Redis
dropped subscribers; the cancelled-commit test; the failure behaviour,
including numbers reused after a failover or restore; and the check yourself
cases.
