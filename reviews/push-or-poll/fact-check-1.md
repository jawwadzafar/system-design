# Fact check: push-or-poll, round 1

**PASS**, with wording fixes to make. Checked 2026-12-26.

Counts (62 claims): supported 32, supported with a wording fix 6, own inference 24, not supported 0, could not verify 0.

## Fixes that matter most

1. #18: Slack also sends typing events over the WebSocket; narrow to chat messages.
2. #19: the long-poll fallback is our conclusion, not stated as a rule by any source; add it to "Our own reasoning".
3. #27: Slack's draining was about reloads of its earlier balancer, not "changing settings" in general.
4. #21-22: say the client must be subscribed before it reads, and that this applies to both cases.
5. #26, #34, #49, #8: Netflix "probably", nginx direction, Android-only limit of 100, "phone maker".

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Polling is a timer-driven request; keep a read that returns the truth | Short answer; In plain words | supported | RFC 6202 sec 2 (short polling). The default "poll unless" is own, listed. |  |
| 2 | Webhooks: requests to another company's public server; push for closed app; SSE or WebSocket when polling costs too much | Short answer | own inference | Listed (four questions). Holds. |  |
| 3 | Prerequisite summaries (backoff with randomness; unique ID; services pass changes) | Before you read | supported | Linked pages exist. |  |
| 4 | Long polling holds a request until news or time limit, then asks again | In plain words | supported | RFC 6202 sec 2 |  |
| 5 | SSE is one response kept open, server to client only | In plain words | supported | WHATWG 9.2; LinkedIn transcript |  |
| 6 | WebSocket starts as a web request and becomes two-way | In plain words; ledger | supported | RFC 6455 sec 1.2-1.3 |  |
| 7 | Webhook is a request to an address the receiver gave | In plain words | supported | Stripe, Shopify docs |  |
| 8 | Mobile push goes through the phone maker's service, which holds the one device connection | In plain words | supported with a wording fix | Android Doze page: FCM holds one shared connection. It is Google's, and many Android phone makers are not Google. | Say "the phone platform's service (Apple's or Google's)". |
| 9 | Web Push is the browser version, through a push service | In plain words | supported | RFC 8030 intro |  |
| 10 | Drawing 1, its alt text and desc: poll, held open, call back | SVG who-speaks-first | supported | Matches the text. Own drawing. |  |
| 11 | Every method can lose or delay a message; the read recovers | Start with the read | own inference | Listed. Holds. |  |
| 12 | Internal service changes belong on a queue or log | Then ask | supported | Cross-reference to queue-or-log |  |
| 13 | Drawing 2, alt text, desc: four questions and outcomes | SVG four-questions | own inference | Matches the text. The long-poll outcome: see 19. |  |
| 14 | Public HTTPS receiver gets webhooks; otherwise question 3 | Q1 | own inference | Listed. Holds. |  |
| 15 | Android advises Google's service over your own connection; idle phone suspends network access | Q2 | supported | Doze page, "Doze restrictions" and the FCM section ("strongly recommend ... if possible"). The page also gives battery as a reason. |  |
| 16 | Delay up to about T; clients / T; poll if affordable; random offset | Q3 | own inference | Listed. Arithmetic form holds (delay excludes request time, covered by "about"). |  |
| 17 | Steady client stream: WebSocket; otherwise SSE plus ordinary requests | Q4 | own inference | Listed. Holds. |  |
| 18 | Slack sends by ordinary requests and delivers by WebSocket | Q4; ledger | supported with a wording fix | Slack Real-time Messaging: chat messages are sent through the web API, but typing events are sent by the client OVER the WebSocket ("Transient events"). | "Slack ... sends chat messages by ordinary requests and delivers them by WebSocket." |
| 19 | If a stream is buffered or blocked, fall back to long polling | Q4; SVG; Going deeper | own inference | RFC 6202 sec 3.2 and 5.3: a buffering intermediary breaks HTTP streaming, long polling works through most proxies. It does not prescribe a fallback for SSE or WebSocket. NOT listed under "Our own reasoning". | Add to the own-reasoning list: "Long polling as the fallback, drawn from RFC 6202's account of buffering proxies." |
| 20 | Detect a dead stream by a message sent at connect | Q4 | own inference | Listed. Holds for a proxy that buffers the whole response. |  |
| 21 | Latest value: connect first, then read; apply only higher numbers | Catch up | own inference | Listed. Holds if the server has subscribed the client before the read starts. Slack's gateway, for one, subscribes after the socket opens. | "Connect, wait for the server to confirm you are subscribed, then read" (the connect-time message can be that confirmation). |
| 22 | Every change: track N; gap means read after N; fall back to current state | Catch up | own inference | Listed. Gap check self-heals. "Connect first" is stated only for the first bullet, so a reader may read first here and miss a change until the next message or timer. | State that connect-then-read applies to both cases. |
| 23 | Slow timer bounds a silent loss; hint then read; reread if a replica is behind | Catch up | own inference | Listed. Holds (assumes the timed read succeeds). |  |
| 24 | Polling pays for empty answers, more as T shrinks | What it costs | supported | RFC 6202 sec 2 |  |
| 25 | Held connections tie a client to a server; lookup table or tell all; Zuul keeps a registry | What it costs | supported | Zuul wiki, Client Registration and Lookup |  |
| 26 | Netflix: use a balancer that understands WebSockets or forwards TCP, and raise its idle timeout | What it costs | supported with a wording fix | Zuul wiki: two options as stated; then you "probably also need" a longer idle timeout. It covers SSE too. | "... and probably raise its idle timeout." |
| 27 | Slack: changing balancer settings left old processes running for hours to drain | What it costs | supported with a wording fix | Slack Envoy post, Hot Restarts (2021): HAProxy reloads, triggered mostly by backend list changes rendered into config; Slack deliberately kept old processes for many hours. This was the old setup, replaced by Envoy. | "Slack wrote in 2021 that with its earlier balancer, each configuration reload meant keeping the old processes for hours while connections drained." |
| 28 | SSE without HTTP/2 limited to six connections per browser per site | What it costs | supported | MDN warning: per browser and domain |  |
| 29 | Webhooks need public address, signature checks, repeat handling; push depends on a vendor | What it costs | supported | Stripe docs; FCM docs |  |
| 30 | Table: 10,000 requests; at most about 3,500; 170 messages; 6,700 heartbeats; 100,000 open | Rough numbers | own inference | Redone: 10,000; 3,333 + 167 = 3,500 upper bound; 167; 6,667. Inputs labelled supposed. |  |
| 31 | Slow read every 5 minutes is 330/s | Rough numbers | own inference | 100,000 / 300 = 333. Holds. |  |
| 32 | Polling delay up to 10 s; others close to one network trip; long poll worst case above three (2011) | Rough numbers | supported | RFC 6202 sec 2.2 Maximal Latency: average close to one transit, maximum over three. The claim is exact. "Close to one trip" for SSE agrees with sec 3.2; for WebSocket it is reasonable inference. |  |
| 33 | T = 60 gives about 1,700 requests/s | Rough numbers | own inference | 1,667. Holds. |  |
| 34 | nginx and ALB cut quiet connections after 60 s by default | Rough numbers | supported with a wording fix | ALB attributes: 60 s, either direction. nginx WebSocket page: closes only if the PROXIED SERVER sends nothing for 60 s; client traffic does not count. | Add for nginx "when your server sends nothing". |
| 35 | 100,000 reconnecting in 5 s is 20,000 reads/s, twice polling | Everyone reconnects | own inference | Arithmetic holds. |  |
| 36 | Slack 2017: office-wide reconnect costly because each connection loaded a full snapshot | Everyone reconnects | supported | Flannel post: rtm.start snapshot; reconnection storms |  |
| 37 | Window of clients / spare reads; 50 s at 2,000 | Defence | own inference | Listed. 100,000 / 2,000 = 50. |  |
| 38 | WebSocket standard suggests random first delay up to 5 s | Defence; ledger | supported | RFC 6455 sec 7.2.3 |  |
| 39 | Netflix gives each connection a random lifetime | Defence | supported | Zuul wiki, reconnect dither (180 s) |  |
| 40 | Convex 2025: limit dropped WebSockets; queries rerun; backoff reset on connect; old tabs not reached | Backoff | supported | Convex postmortem, Timeline and Problem #2. A wrong machine size also prolonged it; the page does not claim otherwise. |  |
| 41 | Reset delay only after a healthy spell | Backoff defence | own inference | Listed; matches Convex Problem #2. |  |
| 42 | A path can stop carrying data without either end being told; heartbeat, three missed; WebSocket ping/pong | Dead connection | supported | RFC 6455 sec 5.5.2 (ping as keepalive/liveness). Three-missed rule is own, listed. The first sentence is general networking, unsourced. |  |
| 43 | Stripe retries up to three days, may repeat, no order | Webhook fails | supported | Stripe docs (three days is live mode) |  |
| 44 | GitHub does not automatically redeliver | Webhook fails | supported | GitHub handling-failed-deliveries |  |
| 45 | Shopify: delivery not guaranteed, run reconciliation | Webhook fails | supported | Shopify webhooks, reconciliation section |  |
| 46 | Receiver: verify, store, answer quickly, process later, dedupe, read state, reconcile | Webhook defence | supported | Stripe; GitHub best practices; Shopify |  |
| 47 | Sender: queued backoff per receiver; refuse internal addresses | Webhook defence | own inference | Listed. Holds. |  |
| 48 | FCM keeps four weeks by default; no order guarantee | Push; ledger | supported | FCM lifespan and collapsible pages |  |
| 49 | FCM discards stored messages when more than 100 non-collapsible pile up | Push | supported with a wording fix | Collapsible page: the limit of 100 is stated "For Android"; all stored messages are discarded when it is reached. | "... and, on Android, discards the stored ones when the limit of 100 ... is reached." |
| 50 | APNs expiry zero means one attempt | Push; ledger | supported | Apple archived guide, apns-expiration |  |
| 51 | Treat push as go and look | Push defence | own inference | Listed. Holds. |  |
| 52 | Hint vs value; 100,000 reads; who may see what | Going deeper | own inference | Listed. Holds. |  |
| 53 | SSE auto-reconnect with Last-Event-ID; 204 stops it | SSE resume | supported | WHATWG 9.2 |  |
| 54 | Comment line about every 15 s against proxies that drop quiet connections; not a heartbeat code can see | SSE resume | supported | WHATWG authoring notes (says "legacy" proxies). EventSource ignores comments. |  |
| 55 | Gupta, 2020: SSE, no case of failure; WebSockets sometimes blocked | SSE or WebSocket | supported | InfoQ transcript, Q&A; recorded at QCon London 2020 |  |
| 56 | About 100,000 connections per front-end machine; file, port, memory limits | SSE or WebSocket | supported | Same transcript, performance section |  |
| 57 | We found no general memory-per-connection figure | SSE or WebSocket | supported | Research log agrees; a statement about our search |  |
| 58 | 2011 report predates wide HTTP/2; connection worries weaker; buffering warning is why the fallback stays | Old advice | own inference | Dates hold. The judgment is own and is not in the own list. The RFC's warning is about HTTP streaming. | Cover it with the list entry from 19. |
| 59 | Connection can outlast login; random lifetime forces a fresh check | Long-lived authority | own inference | Listed. Holds. |  |
| 60 | Self-check 1: about 17 requests/s | Check yourself | own inference | 500 / 30 = 16.7 |  |
| 61 | Self-check 2 and 3 answers | Check yourself | own inference | Consistent with the four questions and the reconnect rule. |  |
| 62 | Read-next descriptions and reading times | Read or watch next | supported | Each page matches its description; times labelled estimates. |  |

## Ledger findings

- Access levels match the research log. No row rests on memory or a secondary summary. The Netflix InfoQ news figure is not used. No video is implied to have been watched.
- RFC 6455 is credited for the HTTP upgrade, but the log's sections read (5.5, 7.2.3, 7.4.1) do not include the handshake. The fact checker read sections 1.2-1.3 and 7.2.3; the claim holds, level stays `partial read`.
- The fact checker read the whole Convex article text; that row may be raised to `full text read` (fact checker, 2026-12-26).
- Robots: github.com names Claude clients but does not disallow wiki paths; infoq.com does not disallow the presentation path. No refusals met.
- No copied passages or figures noticed; drawings are our own; supposed loads are labelled.

## Links

All 21 external source links returned 200 and hold what the page says. Internal page links and both image paths resolve.

## Not checked

Nothing material. Apple's current APNs page was not opened (the log records it as needing JavaScript); the page rests on the archived guide and the ledger says so.
