# push-or-poll: talks and incidents

Accessed 2026-12-26. Nothing was watched or listened to. Pages were fetched as
raw text, tags stripped, no summarising tool. Long pages were read in part.

## 1. Source access log

| ID | Title, speaker, event, year | URL | Length | Access | How |
|---|---|---|---|---|---|
| T1 | Akhilesh Gupta, LinkedIn real-time likes on live video (Play/Akka), QCon London 2020 | https://www.infoq.com/presentations/linkedin-play-akka-distributed-systems/ | 49:35 | partial read | Official transcript, passages picked by keyword: connections, SSE, performance, fallback question |
| T2 | Susheel Aroskar, Scaling Push Messaging for Millions of Devices at Netflix, QCon New York 2018 | https://www.infoq.com/presentations/neflix-push-messaging-scale/ | 49:09 | abstract only | Page summary; no transcript text returned |
| T2n | Srini Penchikala, InfoQ news report of T2, 2018 | https://www.infoq.com/news/2018/07/zuul-push-messaging/ | - | secondary summary | Raw text |
| I1 | Jamie Turner, How Convex took down T3 Chat (June 1, 2025) | https://news.convex.dev/how-convex-took-down-t3-chat-june-1-2025-postmortem/ | - | partial read | Raw text to the action items |
| I2 | Onfleet, High throughput after deployment, 2021 | https://stspg.io/r3qtddb09c0s | - | full text read | Raw text of the status page |
| I3 | Laura Nolan, Slack's Outage on January 4th 2021 | https://slack.engineering/slacks-outage-on-january-4th-2021/ | - | full text read | Raw text, not pictures |
| S1 | S. Thangudu, Real-time Messaging, Slack, 2023 | https://slack.engineering/real-time-messaging/ | - | full text read | Raw text, not pictures |
| S2 | A. van der Steldt, R. Kumari, Migrating Millions of Concurrent Websockets to Envoy, Slack, 2021 | https://slack.engineering/migrating-millions-of-concurrent-websockets-to-envoy/ | - | full text read | Raw text |
| S3 | Bing Wei, Flannel, Slack, 2017 | https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/ | - | full text read | Raw text, not pictures |

Discarded: generic reconnection guides and course pages from search (not first
party). Discord's voice outage post was not opened (discord.com refused another
page with HTTP 403).

## 2. What each source teaches

- T1: LinkedIn streams to clients with SSE, a normal HTTP GET whose response
  stays open. The speaker reports about 100,000 connections per frontend machine
  in their experiment, hitting file descriptor, port and memory limits on the
  way; fan-out goes dispatcher to frontends to connections. He says they had not
  met a case where SSE failed, while WebSockets are sometimes blocked by
  firewalls (his experience, not a measurement). He also loosely calls the
  stream a long poll, which differs from RFC 6202's usage. [verified: read in
  transcript]
- T2n: Netflix's Zuul Push supports WebSocket and SSE, more than 5.5 million
  connected clients at peak, with a push registry (Redis, Cassandra, Dynomite),
  Kafka between senders and push servers, fire-and-forget delivery, behind an
  AWS ALB. [verified only in a secondary report]
- S1: Slack clients hold a WebSocket to stateful gateway servers in the nearest
  region; channel servers are placed by consistent hashing; messages arrive
  worldwide in about 500 ms; replacing a channel server raises latency for under
  20 s. Sends go by ordinary HTTP API, delivery by WebSocket. [verified]
- S2: long-lived connections make load balancer changes awkward: with HAProxy,
  old processes were kept for hours to drain connections after each reload;
  Slack moved to Envoy over about six months. [verified]
- S3: reconnect storms (a whole office reconnecting) were costly because each
  connect loaded a full snapshot; an edge cache with lazy loading reduced that;
  about 4 million simultaneous connections at peak in 2017. [verified]

## 3. Real incidents

- Convex, 2025 (I1): a server queue limit dropped WebSockets; clients reconnected
  and re-ran all their queries. Backoff existed but reset on a successful
  connect, so a connect-then-drop loop never slowed. Background tabs kept old
  client code, and shipping a fix did not reach them. A wrong machine size also
  prolonged it. Fix: better backoff, restored hardware. Lesson: reset backoff
  only after the connection proves healthy. [verified]
- Onfleet, 2021 (I2): a WebSocket server release closed connections; immediate
  reconnects added load on application servers until rollback; backoff being
  explored. About 20 minutes for most customers. [verified]
- Slack, January 2021 (I3): not caused by push; a cloud network saturation.
  Relevant only as background: on the first day after holidays clients had cold
  caches and pulled more data on first connection. Do not present it as a
  WebSocket failure. [verified]

## 4. Numbers

| Number | Source, date, context |
|---|---|
| about 100,000 connections per frontend machine | T1, 2020, their workload, speaker's experiment |
| 5,000 events per second into one dispatcher node | T1, same conditions |
| more than 5.5 million connected clients at peak | T2n, 2018, secondary report; re-check |
| about 500 ms delivery worldwide | S1, 2023 |
| 4 million simultaneous connections at peak | S3, 2017 |

## 5. Watch or read next (none watched)

Beginner: T1 (49:35), one concrete SSE design, transcript available.
Senior: I1, how client backoff goes wrong; S2, what draining long connections
costs a load balancer tier; T2 (49:09), Netflix push design (only its abstract
was read).

## 6. Open items for the fact checker

- Re-open T1's performance and fallback passages; only selected parts were read.
- T1's date: page says recorded 30 March 2020.
- T2 figure rests on a news report.
- No first-party incident found for webhooks or mobile push.
