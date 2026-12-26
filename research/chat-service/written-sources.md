# Written sources: a chat service (case study, step 69)

Researched 2026-12-26. Brief: design one-to-one and group chat. In scope: send
path, durable history, delivery to online and offline devices, catch-up, group
fan-out, reconnect storms. Out of scope (published decision pages; link, do not
repeat): transport choice (`push-or-poll`), ordering, delivery guarantees,
idempotency, general fan-out.

## Source access log

Fetched with curl (default client name) after checking robots files, converted
to text by script. Figures were not seen. "Partial" means long lines were cut in
display or only searched passages were read.

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Slack, "Real-time Messaging", 2023-04-11, https://slack.engineering/real-time-messaging/ | partial read | Server roles, send path, transient events, scale figures |
| W2 | Discord, "How Discord Scaled Elixir to 5,000,000 Concurrent Users", 2017, https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users | partial read | Fan-out, ring lookup, concurrency limit |
| W3 | Discord, "Maxjourney", 2023, https://discord.com/blog/maxjourney-pushing-discords-limits-with-a-million-plus-online-users-in-a-single-server | partial read | Fan-out cost, passive sessions, relays, handoff |
| W4 | Discord, "How Discord Stores Trillions of Messages", 2023, https://discord.com/blog/how-discord-stores-trillions-of-messages | full text read | Whole post |
| W5 | Meta, "Building Mobile-First Infrastructure for Messenger", 2014, https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/ | full text read | Whole post |
| W6 | Matrix, Client-Server API, https://spec.matrix.org/latest/client-server-api/ | partial read | Transaction identifiers; limited timeline and gaps in sync |
| W7 | XEP-0198 Stream Management, https://xmpp.org/extensions/xep-0198.html | partial read | Resumption and unacknowledged stanzas |
| W8 | XEP-0313 Message Archive Management, https://xmpp.org/extensions/xep-0313.html | partial read | Archive IDs, paging |
| W9 | RFC 6121, https://www.rfc-editor.org/rfc/rfc6121.txt | partial read | Offline storage rules, section 8 opening |
| W10 | WhatsApp, "1 million is so 2011", 2012-01-06, https://blog.whatsapp.com/1-million-is-so-2011 | partial read | Connection count and machine |
| W11 | Slack, "Flannel: An Application-Level Edge Cache to Make Slack Scale", 2017, https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/ | partial read | Added by the fact checker (2026-12-26): pub/sub and lazy-loading passages |
| - | LinkedIn, instant messaging post | could not access | Robots file refuses named AI clients; not requested |

## Findings

### Send path and routing
- Slack: the client sends through the web API; an admin server routes by channel
  ID, using a consistent hash ring, to a stateful channel server, which sends to
  every gateway server subscribed to that channel; gateways hold the websockets
  and are deployed in several regions. (W1) [verified: read in source]
- Typing indicators are not persisted and take a lighter path from gateway to
  channel server. (W1) [verified: read in source]
- Presence is a separate service, and a client is told only about users
  currently visible on its screen. (W1) [verified: read in source]

### Store then deliver, and catch-up
- Messenger moved from "notify, then pull a large view" to a snapshot followed
  by pushed deltas. A per-user ordered queue has separate pointers for the app
  and for disk storage, so a slow disk or offline phone does not stall the
  other. (W5) [verified: read in source]
- That queue tiers by age: memory for the newest, its MySQL-and-flash store for
  about a week, older history from disk. (W5) [verified: read in source]
- A client-chosen transaction ID in the send request lets the server recognise
  a retransmission and return the original result. (W6) [verified: read in source]
- When too much arrived since the last sync, the server returns only the latest
  events, marks the timeline limited, and the client fills the gap separately.
  (W6) [verified: read in source]
- Resuming a stream replays unacknowledged stanzas; duplicates cannot be
  prevented by the protocol, so IDs let the receiver weed them out. (W7)
  [verified: read in source]
- Archive IDs are server-assigned, unique within an archive, and opaque to
  clients. They are not promised to be sortable, so a design that wants "give me
  everything after X" must define that. (W8) [verified: read in source]; the
  design consequence is [derived].
- XMPP allows storing a message for an offline user, or returning an error:
  offline delivery is a server choice. (W9) [verified: read in source]

### Group fan-out
- Fan-out work grows with members online, and activity grows with members too,
  so one busy server's load grows roughly with the square of its size. (W3)
  [verified: read in source]
- Discord answers this with: not sending to passive sessions, relays that split
  fan-out across machines, and worker processes for slow whole-member
  operations. (W3) [verified: read in source]
- Grouping recipients by node before sending cut the cost on the guild process.
  (W2) [verified: read in source]

### History storage
- Partition key is channel plus a time bucket, IDs are sortable by time. Busy
  channels made hot partitions; a service in front coalesces identical reads and
  routes by channel. (W4) [verified: read in source]

- Slack: once clients subscribed to presence only for what was in view, the
  presence events they received fell by a factor of 5. (W11) [verified: read by
  the fact checker]

The fact checker also read W1's body text in full (2026-12-26).

## Numbers

| Value | Conditions | Source |
|---|---|---|
| About 16 million channels per host at peak; delivery worldwide in 500 ms | Slack, 2023; "channel" includes users, teams, files; percentile not stated | W1 |
| Channel server replaced in under 20 s | Slack, 2023 | W1 |
| Nearly 5 million concurrent users; publishing in a large guild took 900 ms to 2.1 s before the fix | Discord, 2017 | W2 |
| Up to 15,000 sessions per relay; over 1 million online in one server | Discord, 2023 | W3 |
| 177 Cassandra nodes to 72 ScyllaDB; history read p99 40-125 ms to 15 ms | Discord, migration May 2022 | W4 |
| Over 2 million TCP connections on one server | WhatsApp, 2012, one 24-thread machine, FreeBSD; connections, not message load | W10 |

Derived: 1,000 members online each sending one message is 1,000 x 1,000 = 1
million deliveries (W3's own example).

## Disagreements and open questions
- Slack routes by channel; Messenger keeps a queue per user. These are the two
  shapes (write once per conversation, or once per recipient). [derived]
- Read receipts and multi-device read state: no source read covers them well.
- Attachments: not researched; see `file-sharing`.
- End-to-end encryption: not researched.

## Further reading picks
- W1, short: a whole send path on one page.
- W3, medium: what breaks in very large groups.
- W5, short: snapshot plus deltas.
- W4, medium: history storage and hot channels.
