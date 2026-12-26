# push-or-poll: written sources

Question: how does the server tell the client something changed? In scope:
polling, long polling, server-sent events (SSE), WebSockets, webhooks, mobile
push; when each wins, costs, failures. Out: brokers between services, API style.
Accessed 2026-12-26. Pages were fetched as raw text and tags stripped; no
summarising tool. Robots files were checked before fetching. Long pages were
read by section or keyword search, marked "partial read".

## 1. Source access log

| ID | Source | Year | URL | Access | What was read |
|---|---|---|---|---|---|
| W1 | IETF, RFC 6202, Bidirectional HTTP (long polling, streaming) | 2011 | https://www.rfc-editor.org/rfc/rfc6202.txt | partial read | 2.1, 2.2, 3, part of 4, 5.5 and passages of 5 |
| W2 | IETF, RFC 6455, WebSocket | 2011 | https://www.rfc-editor.org/rfc/rfc6455.txt | partial read | 5.5.2, 5.5.3, 7.2.3, start of 7.4.1 |
| W3 | WHATWG HTML, Server-sent events | living | https://html.spec.whatwg.org/multipage/server-sent-events.html | partial read | Passages on reconnect, Last-Event-ID, 204, keep-alive comments |
| W4 | MDN, Using server-sent events | n.d. | https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events | partial read | Connection limit warning |
| W5 | IETF, RFC 8030, HTTP Web Push | 2016 | https://www.rfc-editor.org/rfc/rfc8030.txt | partial read | Introduction, 5.2 TTL, size passage, 7.4 |
| W6 | Stripe, webhooks documentation | n.d. | https://docs.stripe.com/webhooks | partial read | Passages on retries, ordering, duplicates, 2xx, signatures |
| W7 | GitHub, webhook best practices | n.d. | https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks | partial read | Timeout, queueing, redelivery, replay passages |
| W8 | GitHub, handling failed webhook deliveries | n.d. | https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries | full text read | Whole page |
| W9 | GitHub, webhook events and payloads | n.d. | https://docs.github.com/en/webhooks/webhook-events-and-payloads | partial read | Payload cap passage |
| W10 | Shopify, webhooks | n.d. | https://shopify.dev/docs/apps/build/webhooks | partial read | Reconciliation passage (robots names AI clients but does not disallow this path) |
| W11 | Firebase, message lifespan | 2026 | https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan | full text read | Whole page |
| W12 | Firebase, collapsible message types | 2026 | https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types | full text read | Whole page |
| W13 | Android, Doze and App Standby | n.d. | https://developer.android.com/training/monitoring-device-state/doze-standby | partial read | Passages on maintenance windows and FCM |
| W14 | Apple, Communicating with APNs (archived guide) | archived | https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/CommunicatingwithAPNs.html | partial read | Headers apns-expiration, apns-collapse-id, payload size |
| W15 | AWS, API Gateway WebSocket quotas | n.d. | https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-execution-service-websocket-limits-table.html | full text read | Whole table |
| W16 | AWS, Application Load Balancer attributes | n.d. | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-load-balancer-attributes.html | partial read | Idle timeout passage |
| W17 | nginx, WebSocket proxying | n.d. | https://nginx.org/en/docs/http/websocket.html | full text read | Whole page |
| W18 | AWS, SQS short and long polling | n.d. | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html | partial read | Short and long polling passages |
| W19 | Netflix, Zuul wiki, Push Messaging | 2020 | https://github.com/Netflix/zuul/wiki/Push-Messaging | full text read | Whole page |
| - | Apple, Sending notification requests to APNs (current) | n.d. | https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns | could not access | Needs JavaScript; no text returned (a search digest was seen and is not used) |
| - | Uber Engineering, real-time push platform | 2020 | https://www.uber.com/blog/real-time-push-platform/ | could not access | HTTP 406 |
| - | Discord, scaling Elixir | 2017 | https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users | could not access | HTTP 403 |
| - | Figma, multiplayer technology | 2019 | https://www.figma.com/blog/how-figmas-multiplayer-technology-works/ | could not access | Robots file refuses AI clients; not fetched |
| - | LinkedIn Engineering, instant messaging | 2016 | engineering.linkedin.com | could not access | Redirects to linkedin.com, whose robots file refuses AI clients; text deleted, nothing used |

## 2. Findings

### The options
- Short polling: client asks on a timer; empty answers are common; server and
  network cost depend on how fresh the answer must be. Low-seconds freshness can
  make it an unacceptable burden. W1 [verified: read in source]
- Long polling: server holds the request until there is an event or a timeout,
  then the client asks again. Average delay near one network transit, worst case
  over three; each message carries full HTTP headers; every waiting client holds
  a connection and a request. Queued messages can batch under load. W1
  [verified: read in source]
- HTTP streaming keeps one response open; an intermediary may legally buffer it,
  so it can stall behind some proxies. W1 [verified: read in source]
- SSE: one-way server-to-client stream over HTTP. The browser reconnects by
  itself and sends Last-Event-ID so the server can resume (only if the server
  sends ids and keeps history: [derived]). HTTP 204 tells it to stop. The spec
  suggests a comment line about every 15 seconds against proxies that drop quiet
  connections. W3 [verified: read in source]
- SSE without HTTP/2 is held to six connections per browser per domain; with
  HTTP/2 streams are negotiated, default 100. W4 [verified: read in source]
- WebSocket: two-way, starts as an HTTP upgrade; ping and pong frames check
  liveness. W2 [verified: read in source]. Proxies need explicit handling of the
  Upgrade headers; nginx closes a proxied connection after 60 s with no data
  from the upstream unless raised or pinged. W17 [verified: read in source]
- Webhooks: the provider calls your URL. You must run a public endpoint, verify
  signatures, answer fast and process later. W6, W7 [verified: read in source]
- Mobile push: the OS vendor's service holds the one connection to the device.
  Android advises using FCM rather than keeping your own connection, because
  Doze suspends network access outside maintenance windows. W13 [verified]
- Web Push is the browser equivalent: a push service stores messages for a TTL
  for intermittently connected clients. W5 [verified: read in source]

### When each wins
- [derived, from W1, W3, W13]: poll when minutes (or tens of seconds) of
  staleness are fine or clients are few; long poll when push is wanted through
  plain HTTP or as a fallback; SSE when updates flow only from server to
  browser; WebSocket when the client also sends often; webhook when the receiver
  is another company's server; mobile push when the app may not be running.

### Costs and failure modes
- Idle timeouts cut quiet connections: nginx 60 s (W17), AWS ALB 60 s by default
  (W16), API Gateway WebSocket 10 minutes idle and 2 hours maximum (W15).
  [verified] Long-poll timeouts: 30 s is the safer value, 120 s has worked. W1
  [verified]
- Persistent connections upset load balancers; older ones cut them, so use one
  that understands WebSockets or balance at layer 4, and raise the idle timeout.
  W19 [verified]. Netflix's push server keeps a registry of which node holds
  which client, externally in a multi-node cluster, and randomises each
  connection's lifetime to spread reconnects (default dither 180 s). W19
  [verified]
- Reconnect storms: after abnormal closure, clients should delay the first
  reconnect by a random amount (0 to 5 s suggested) and back off. W2 [verified]
- Webhook delivery: Stripe retries for up to three days with exponential
  backoff, may deliver the same event twice and does not promise order (W6).
  GitHub does not redeliver failed deliveries automatically (W8). So retry
  behaviour differs sharply between providers. Shopify says delivery is not
  always guaranteed and to run reconciliation fetches (W10). [verified]
- Mobile push is not a delivery guarantee: accepted is not delivered; stored up
  to four weeks by default (W11); FCM does not guarantee order, drops all stored
  non-collapsible messages past 100, keeps at most four collapse keys (W12).
  With APNs, expiry 0 means one attempt and no storage (W14). [verified]
  [derived]: send "something changed", then let the app fetch the truth.

### Defences
- Keep a way to ask for current state (resync on reconnect or on a timer).
  [derived from W10, W12, W3]
- Idempotent handlers keyed on event id (W6); queue webhook work (W7). [verified]

## 3. Numbers

| Number | Conditions | Source |
|---|---|---|
| 30 s safer long-poll timeout; up to 120 s worked | 2011, proxies of the day | W1 |
| 6 connections per browser and domain (SSE, no HTTP/2); 100 streams default on HTTP/2 | MDN, read 2026-12-26 | W4 |
| 15 s keep-alive comment | spec advice, "or so" | W3 |
| 60 s idle close | nginx default; ALB default | W17, W16 |
| 10 min idle, 2 h max, 32 KB frame, 128 KB message | AWS API Gateway WebSocket | W15 |
| 10 s to answer 2xx; payload cap 25 MB | GitHub webhooks | W7, W9 |
| Retries up to 3 days | Stripe live mode | W6 |
| 4 weeks default and maximum lifetime; 100 stored non-collapsible; 4 collapse keys | FCM | W11, W12 |
| 4096 bytes payload (VoIP 5120); collapse id 64 bytes | APNs, archived guide | W14 |
| Long poll wait at most 20 s | Amazon SQS (queue consumers, not browsers) | W18 |

Derived arithmetic [derived]: polling rate = clients / interval. 100,000 clients
every 10 s is 10,000 requests per second, whether or not anything changed; every
60 s it is about 1,700. With events spread evenly, average wait to be noticed is
half the interval.

## 4. Disagreements and open questions
- RFC 6202 (2011) predates wide HTTP/2; its connection-count concerns are weaker
  now. [derived]
- APNs figures come from an archived guide; current page unread.
- No sourced per-connection memory cost was found in written sources.
- "WebSockets blocked by firewalls" is only one speaker's claim (see talks file).

## 5. Further reading picks
1. RFC 6202, about 20 pages: polling and long polling trade-offs, neutral.
2. WHATWG server-sent events section: short; reconnect and resume.
3. Netflix Zuul Push wiki: one page on what long-lived connections do to
   load balancers.
4. Stripe webhooks documentation: receiver duties.
5. FCM lifespan and collapsible pages: what push does not promise.
