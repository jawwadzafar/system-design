---
title: "How does the server tell the client something changed?"
slug: push-or-poll
type: decision
stage: decisions
learned:
  - "Choose webhooks, mobile push, polling, server-sent events or WebSockets for each client you serve."
  - "Compare polling with held connections by working out requests, messages and connections for one load."
  - "Make a client catch up correctly after a lost message, a reconnect or a mass disconnect."
summary: "Start with a read that returns the truth. Poll it when you can afford to, hold a connection open when you cannot, and treat every notification as something that may never arrive."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/push-or-poll/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/push-or-poll/comprehension-1.md
last_reviewed: 2026-12-26
---

# How does the server tell the client something changed?

## The short answer

**Poll unless you have a reason not to.** Polling means the client asks on a
timer. Whatever else you add, keep a read that returns the truth.

Change when:

- the receiver is another company's server with a public address: send
  **webhooks**, requests you make to it;
- people must hear while your app is closed: add **push** through the platform
  vendor;
- polling is too slow or too costly, or the client sends a steady stream:
  hold a connection open, with **server-sent events (SSE)**, or **WebSockets**
  for the stream.

## Before you read

- [Timeouts and retries](timeouts-and-retries.md): wait longer after each
  failure, by a random amount.
- [Safe retries](idempotency.md): a unique ID lets you ignore a repeat.
- [Queue or log?](queue-or-log.md): how services pass each other changes.

## In plain words

You are waiting for a parcel. You can phone the depot every hour. You can
phone once and stay on the line until there is news. Or you can leave your
number and let the depot call you.

Software has the same three choices. In the first, the client **polls**: it
sends an ordinary request on a timer, and most answers say nothing changed.

In the second, the client opens a connection and the server answers on it when
there is something to say. **Long polling** holds one request until there is
news or a time limit passes, then the client asks again. **SSE** keeps one
response open and writes messages into it, from server to client only. A
**WebSocket** starts as a web request and becomes a two-way channel.

In the third, the server starts the conversation. A **webhook** is a request
to an address the receiver gave you. **Mobile push** goes through the phone
platform's service (Apple's or Google's), which holds the one connection to the
device. **Web Push** is the browser version.

![Three ways to hear about a change. Poll: the client asks again and again, and the server usually says nothing new. Held open: the client connects once, and the server sends news down that connection. Call back: the server, or a push service acting for it, contacts the receiver.](../assets/push-or-poll/who-speaks-first.svg)

*Our own drawing.*

## When to choose what

### Start with the read

Build a request that returns the current state, such as "where is parcel 42?".
Every method below can lose or delay a message. The read is how a client
recovers. A notification only prompts the client to read sooner, or carries
the value instead.

### Then ask, for each kind of client

A web page, a phone app, a device and a partner's server can each get a
different answer. Changes between your own services belong on a queue or log.

![Four questions in order. One: is the receiver another company's server with a public address? If yes, send webhooks. Two: must a person hear while the app or page is closed? If yes, add platform push, and go on. Three: can you afford to poll, with a delay of several seconds or more and no steady stream from the client? If yes, poll. Four, otherwise hold a connection: does the client send a steady stream? If yes, use a WebSocket; if no, use server-sent events. Long polling is the fallback when a stream does not get through.](../assets/push-or-poll/four-questions.svg)

*Our own rule.*

**1. Can you call them?** If the receiver is another company's server with a
public HTTPS (encrypted web) address, send webhooks. A partner that cannot
host one continues to question 3, like any other client.

**2. Must a person hear while the app is closed?** Add mobile push or Web
Push. On Android, the documentation advises using Google's service rather than
your own connection, because an idle phone suspends network access for long
stretches. Then continue, for the time the app is open. Where no push service
exists, the client finds out when it next opens.

**3. Can you afford to poll?** Name the longest acceptable delay, **T**.
Polling every T seconds gives a delay of up to about T. This test is
for T of several seconds or more: if T is about a second or less, or the client
sends a steady stream, go to question 4. Otherwise divide the clients open at
peak by T. If your service has that many requests per second to spare, poll.
Add a random offset to each client's timer so they do not all ask together. On
a phone or battery device, frequent polling also costs battery and data.

**4. Otherwise, hold a connection.** Does the client send a steady stream on
it too, such as cursor movements or game input? Use a WebSocket. If it only
sends now and then, use SSE and let it send with ordinary requests. A
WebSocket also works there: Slack, the workplace chat company, sends chat
messages by ordinary requests and delivers them by WebSocket.

If a stream does not get through, because something in between buffers it or
blocks it, fall back to long polling. To detect this, have the server send a
message as soon as the client connects. No message means no stream.

### Catch up without gaps

Give each changing thing a number that goes up by one per change, assigned one
change at a time. In both cases below, connect, wait for the server to confirm
you are subscribed (the first message can do that), then read. Reading first
would lose a change made between the read and the connection.

- **Only the latest value matters** (a parcel's status): apply a message, or
  the read's answer, only if its number is higher than yours.
- **Every change matters** (chat messages): remember the last number, N. A
  message numbered N or lower is a repeat: ignore it. One higher than N + 1
  means you missed some: read everything after N. If the server no longer has
  that history, read the current state.

Read this way on start and after every reconnect. Also read on a slow timer,
with a random offset, because a message can vanish while the connection looks
healthy. That timer is about the longest a silent loss lasts. So a held
connection meets T only while no message is lost. If a lost one must also be
noticed within T, you have to pay for polling at T.

A message may carry only a hint, "parcel 42 is now at number 7", and no value.
Read after it. Should the read return an older number than announced, as a
[lagging copy of the database](read-replicas.md) can, read again after a
pause.

## What it costs

- **Polling** pays for empty answers, and pays more as T shrinks.
- **Held connections** tie each client to one server. The server that learns of
  a change must find the one holding the client, by a lookup table or by
  telling them all. Netflix's push server, Zuul, keeps such a registry.
- **Everything in the path** must tolerate long, quiet connections. Netflix
  says to use a load balancer that understands WebSockets, or one that only
  forwards connections, and probably raise its idle timeout. Slack wrote in
  2021 that with its earlier balancer, each configuration reload meant keeping
  the old processes for hours while their connections finished.
- **SSE without HTTP/2** (a newer version of the web protocol that shares one
  connection) is limited to six connections per browser per site, so several
  tabs can use them all.
- **Webhooks** move work to the receiver: a public address, signature checks to
  prove who is calling, and handling for repeats.
- **Platform push** depends on another company's service and its limits.

## Rough numbers

Suppose 100,000 clients are open, each watching one thing of its own that
changes once in 10 minutes, and 10 seconds is the longest acceptable delay. A
message from the server carries the new value.

| Method | Server traffic per second | Open and waiting |
|---|---|---|
| Poll every 10 s | 100,000 ÷ 10 = 10,000 requests | Nothing |
| Long poll, 30 s limit | At most about 3,500 requests | 100,000 requests |
| SSE or WebSocket | About 170 messages, 6,700 heartbeats | 100,000 connections |

The 3,500 is 3,333 time limits plus 167 changes. A heartbeat is a tiny "still
here" message, here every 15 seconds. The last two rows also need the slow
read: every 5 minutes, that is 330 requests per second. With it, a lost
message can leave a client out of date for 5 minutes.

The delay is up to 10 seconds for polling. For the others it is usually close
to one trip across the network; for long polling, the standards body's 2011
report puts the worst case above three such trips.

At T = 60, polling is about 1,700 requests per second, and held connections
are hard to justify.

Default idle timeouts cut quiet connections after 60 seconds. That applies to
AWS's Application Load Balancer, and to nginx (a web server and proxy) when
your server is silent.

## How it fails

### Everyone reconnects at once

A server restarts and its clients come back together, each reading the state.
If all 100,000 above reconnect within 5 seconds, that is 20,000 reads per
second: twice the polling you avoided. Slack wrote in 2017 that a whole office
reconnecting was costly, because each connection loaded a full snapshot.

*Defence:* delay each reconnect by a random amount over a window of at least
clients ÷ spare reads per second. With 2,000 spare, that is 50 seconds. Back
off on further failures. The WebSocket standard suggests a random first delay
of up to 5 seconds, which is too short for this example. Netflix also gives
each connection a random lifetime, so they do not all end together.

### The backoff that never grows

Convex, a database service, reported that in 2025 a server limit dropped
WebSockets. Clients reconnected and ran all their queries again. Their backoff
reset on every successful connection, so connect-then-drop never slowed. A fix
did not reach background tabs still running old code.

*Defence:* reset the delay only after a connection has stayed healthy for a
while.

### A dead connection that looks alive

A network path can stop carrying data without either end being told.

*Defence:* the client's code should expect a heartbeat it can see, and
reconnect after about three are missed. In a browser, send it as an ordinary
message: WebSocket's ping and pong frames check liveness, but page code cannot
see them.

### A webhook that never comes, or comes twice

Providers differ. Stripe, a payments company, retries for up to three days,
may send an event twice and does not promise order. GitHub does not
automatically redeliver failed deliveries. Shopify says delivery is not always
guaranteed and tells apps to run reconciliation: periodically read the data
and compare.

*Defence:* as receiver, check the signature, store the event, answer success
quickly, and process it later. Ignore IDs you have seen, and read current
state instead of trusting arrival order. Run reconciliation. As sender, record
the send job in the same transaction as the change, as in a
[jobs table](queue-or-log.md), so a crash cannot lose it. Retry with backoff,
limit the calls in progress to each receiver so a slow one cannot use all your
workers, and refuse addresses inside your own network.

### A push that says too little or nothing

Google's service, Firebase Cloud Messaging (FCM), keeps messages four weeks by
default and does not promise order. On Android, when 100 stored messages that
cannot replace each other pile up, it discards the stored ones. With Apple's
service, an expiry of zero means delivery is tried only once.

*Defence:* treat a push as "go and look". Read the state when the app opens.

## Going deeper

For experienced readers.

**Send the value or only a hint?** A hint keeps the read as the one place that
decides who may see what. But one change watched by 100,000 clients becomes
100,000 reads. For widely shared data, send the value with its number, or
serve that read from a cache that is updated first.

**SSE resume.** After a dropped stream, the browser reconnects by itself on its
own timing, so your random delay does not apply: send different clients
different `retry:` values, or close the stream and reopen it yourself. After an
error status such as 503 it stops for good, and your code must reopen it. When
the browser reconnects by itself, it sends back the last event ID it saw, in a
`Last-Event-ID` header; a reopened stream does not. That helps only if
your
server sends IDs and keeps history. It does not remove the slow read. Status
204 (success, no content) tells the browser to stop reconnecting. The standard
suggests a comment line about every 15 seconds against proxies that drop quiet
connections; a comment is not a heartbeat your code can rely on, so send a real
message.

**SSE or WebSocket.** Akhilesh Gupta of LinkedIn, describing live likes on
video at a 2020 conference, said they used SSE and had not met a case where it
failed, while WebSockets are sometimes blocked by firewalls. That is one
team's experience. He reported about 100,000 connections
per front-end machine in an experiment, after hitting limits on open
files, ports and memory. We found no general figure for the memory one
connection costs.

**Old advice.** The 2011 report predates wide use of HTTP/2, which lets many
requests share a connection. Its worries about connection counts are weaker
now. Its warning that a proxy may legally buffer a streamed response is why
the fallback stays.

**Long-lived authority.** A connection can outlast the login that opened it.
Ending connections after a random lifetime also forces a fresh check, but if
access must end at once, the server has to close it.

## Check yourself

<details>
<summary>1. A dashboard has 500 users and may be 30 seconds behind. What do you use?</summary>

Polling: 500 ÷ 30 is about 17 requests per second. Spread the timers
randomly.

</details>

<details>
<summary>2. A phone app for drivers must announce new jobs even when closed, and, while open, keep sending its map position to the server. What do you use?</summary>

Platform push for the closed app, and the job list read on opening. While
open, hold a WebSocket, because the client sends a steady stream: positions go
up it and new jobs come down.

</details>

<details>
<summary>3. After each release your servers are swamped for a minute, although clients use backoff. What do you check?</summary>

The first reconnect. Backoff applies after a failure, so clients may all
return at once. Spread it over clients ÷ spare reads per second, and check
that the delay does not reset on a connection that drops immediately.

</details>

## Read or watch next

- **RFC 6202** (about 30 minutes). Polling, long polling and streaming, with
  their problems. [Read](https://www.rfc-editor.org/rfc/rfc6202.txt)
- **Netflix, Zuul push messaging** (about 10 minutes). What held connections
  ask of servers and balancers.
  [Read](https://github.com/Netflix/zuul/wiki/Push-Messaging)
- **Convex, "How Convex took down T3 Chat"** (about 10 minutes). A reconnect
  loop in production.
  [Read](https://news.convex.dev/how-convex-took-down-t3-chat-june-1-2025-postmortem/)
- **Stripe, webhooks** (about 15 minutes). The receiver's duties.
  [Read](https://docs.stripe.com/webhooks)

Times are estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video.

| Source | Access | Used for |
|---|---|---|
| IETF, [RFC 6202](https://www.rfc-editor.org/rfc/rfc6202.txt), 2011 | partial read | Polling and long polling; delay; proxy buffering |
| IETF, [RFC 6455, WebSocket](https://www.rfc-editor.org/rfc/rfc6455.txt), 2011 | partial read | Upgrade from HTTP; ping and pong; random first reconnect delay |
| WHATWG, [WebSockets](https://websockets.spec.whatwg.org/) | partial read | Ping and pong not exposed to page code |
| WHATWG, [Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html) | partial read | Reconnect, retry, failed connections, Last-Event-ID, status 204, comment lines |
| MDN, [Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) | partial read | Six-connection limit |
| IETF, [RFC 8030, Web Push](https://www.rfc-editor.org/rfc/rfc8030.txt), 2016 | partial read | Web Push through a push service |
| Android, [Doze and App Standby](https://developer.android.com/training/monitoring-device-state/doze-standby) | partial read | Idle phones; use of FCM |
| Firebase, [message lifespan](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) | full text read | Four weeks |
| Firebase, [collapsible messages](https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types) | full text read | Order; the 100 limit |
| Apple, [Communicating with APNs](https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/CommunicatingwithAPNs.html), archived guide | partial read | Expiry of zero |
| Stripe, [webhooks](https://docs.stripe.com/webhooks) | partial read | Retries, repeats, order, signatures, quick success |
| GitHub, [webhook best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) | partial read | Answer quickly, process later |
| GitHub, [failed deliveries](https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries) | full text read | No automatic redelivery |
| Shopify, [webhooks](https://shopify.dev/docs/apps/build/webhooks) | partial read | Reconciliation |
| Netflix, [Zuul wiki, Push Messaging](https://github.com/Netflix/zuul/wiki/Push-Messaging), 2020 | full text read | Registry, balancers, random lifetimes |
| nginx, [WebSocket proxying](https://nginx.org/en/docs/http/websocket.html) | full text read | 60 second idle close |
| AWS, [Load balancer attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-load-balancer-attributes.html) | partial read | 60 second default idle timeout |
| Slack, [Real-time Messaging](https://slack.engineering/real-time-messaging/), 2023 | full text read | Sending by HTTP, delivery by WebSocket |
| Slack, [Websockets to Envoy](https://slack.engineering/migrating-millions-of-concurrent-websockets-to-envoy/), 2021 | full text read | Draining old processes |
| Slack, [Flannel](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/), 2017 | full text read | Reconnect storm |
| Convex, [postmortem](https://news.convex.dev/how-convex-took-down-t3-chat-june-1-2025-postmortem/), 2025 | full text read | The reconnect loop and the fix not reaching tabs |
| A. Gupta, LinkedIn, [QCon talk transcript](https://www.infoq.com/presentations/linkedin-play-akka-distributed-systems/), 2020 | partial read: selected passages | SSE, firewalls, connections per machine |

**Our own reasoning, not taken from a source:**

- The four questions and their order, and the poll test of clients ÷ T.
- Keeping a read behind every method. Shopify advises this for webhooks;
  extending it to the rest is ours.
- The version number rules, connect before read, and the slow timer.
- Long polling as the fallback, drawn from RFC 6202's account of buffering
  proxies, and the view that its connection-count worries are now weaker.
- The heartbeat the client's code can see, three missed, and detecting a
  buffered stream by a first message.
- All arithmetic, the supposed loads and the 15-second and 5-minute choices.
- The reconnect window of clients ÷ spare reads, and resetting backoff only
  after a healthy spell, which draws on Convex's account.
- Treating a push as "go and look"; refusing internal webhook addresses;
  limiting outgoing webhooks by receiver and recording them with the change.
- The limits of the poll test: sub-second delays and steady streams.
- The advice on hints and values, and on access that must end.
