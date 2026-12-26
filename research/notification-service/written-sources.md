# Written sources: a notification service (case study, step 67)

Researched 2026-12-26. Brief: design one service that sends push, email and SMS
for many product teams. In scope: intake, preferences, routing, priority
queues, provider limits and feedback, duplicates, tracing. Out of scope:
connection transport (`push-or-poll`), delivery guarantees and idempotency
theory (`delivery-guarantees`, `idempotency`), feed fan-out (`fan-out`).

## Source access log

Raw text via curl (default client name), robots files checked. Images not seen.

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Yanacek, "Avoiding insurmountable queue backlogs", Amazon Builders' Library, 2019, https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/ (redirects to builder.aws.com) | full text read | Whole article |
| W2 | LinkedIn, "Air Traffic Controller: Member-First Notifications at LinkedIn", 2018, https://www.linkedin.com/blog/engineering/messaging-notifications/air-traffic-controller-member-first-notifications-at-linkedin | full text read | Whole post |
| W3 | Grow Therapy, "Scaling notifications at Grow Therapy", https://engineering.growtherapy.com/post/scaling-notifications-at-grow-therapy-deliverability-and-reliability-at-scale (date not on the extracted page) | full text read | Whole post |
| W4 | Slack, "Tracing Notifications", https://slack.engineering/tracing-notifications/ | full text read | Whole post |
| W5 | Coronel and Kannan, "How Slack Rebuilt Notifications", 2026, https://slack.engineering/how-slack-rebuilt-notifications/ | full text read | Whole post |
| W6 | Firebase, "FCM throttling and quotas", https://firebase.google.com/docs/cloud-messaging/throttling-and-quotas | full text read | Whole page |
| W7 | Firebase, "Best practices when sending FCM messages at scale", https://firebase.google.com/docs/cloud-messaging/scale-fcm | full text read | Whole page |
| W8 | Firebase, token and registration management, https://firebase.google.com/docs/cloud-messaging/manage-tokens | partial read | Staleness and error-response passages |
| W9 | Apple, "Communicating with APNs" (documentation archive, updated 2018), https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/CommunicatingwithAPNs.html | full text read | Whole page |
| W10 | AWS, "Amazon SNS message delivery retries", https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html | full text read | Whole page |
| W11 | AWS, Amazon SES sending quotas, https://docs.aws.amazon.com/ses/latest/dg/manage-sending-quotas.html | partial read | Quota and rate definitions |
| W12 | AWS, SES account-level suppression list, https://docs.aws.amazon.com/ses/latest/dg/sending-email-suppression-list.html | partial read | Considerations and behaviour |
| W13 | Google, "Email sender guidelines", https://support.google.com/a/answer/81126 | partial read | Requirements for all and bulk senders, unsubscribe, spam rate |
| W14 | RFC 8058, One-Click Unsubscribe, https://www.rfc-editor.org/rfc/rfc8058.txt | partial read | Sections 3 and 4 passages |
| W15 | Twilio, "Build to scale: queueing and latency", https://www.twilio.com/docs/messaging/guides/scaling-queueing-latency | partial read | Queue, validity period and worked example passages |
| - | Netflix, "Rapid Event Notification System" (Medium) | could not access | Robots file refuses named AI clients; not opened |
| - | Whatnot engineering, notifications post | could not access | Host returned 403; not retried |

## Findings

### Intake and shape

- Grow Therapy started with product code calling providers directly; logic was
  scattered and provider delays reached user flows. Its engine takes a
  notification name, destination and variables, and every send is an
  asynchronous job. (W3) [verified: read in source]
- LinkedIn routes almost all notifications through one decision service that
  picks channel, aggregates, times, filters and rate-limits upstream apps. It is
  not the service that sends. It partitions by recipient so one member's state
  is local. (W2) [verified: read in source]

### Preferences and noise

- Slack's old settings tied what you are told about to how you are told, and
  differed by device; the rebuild separated the two. Migration reinterpreted the
  old value when reading instead of rewriting stored data, to allow rollback.
  (W5) [verified: read in source]
- LinkedIn delays and batches notifications, drops ones already seen on site,
  duplicated or expired, and caps frequency. (W2) [verified: read in source]

### Priority and backlog

- Grow Therapy uses high, normal and low queues with separate workers so bulk
  sends cannot starve urgent ones. (W3) [verified: read in source]
- A queue backlog can make recovery long and results late. Remedies: separate
  queues or shuffle sharding, move excess or old messages aside, drop by
  time-to-live, backpressure, dead-letter queues, heartbeats on long work, and
  measure the age of messages at first attempt. (W1) [verified: read in source]
- LinkedIn gives member messaging its own high-priority topics and spreads
  daily batches over time. (W2) [verified: read in source]

### Provider limits and retries

- FCM has a per-project per-minute quota and returns 429 when exceeded; on 429
  wait for `retry-after` or back off from at least 60 s; do not retry 400, 401,
  403, 404; give up on stale sends. It asks senders to ramp up and avoid the
  quarter-hour marks. (W6, W7) [verified: read in source]
- A single Android device and APNs per token are also limited. (W6, W9)
  [verified: read in source]
- APNs: keep connections open; each send can carry an expiry, a priority and a
  collapse identifier; 410 means the token is dead. (W9) [verified: read in source]
- SES limits both a rolling 24-hour count and a per-second rate. (W11)
  [verified: read in source]
- SNS retries each delivery protocol by its own policy, discards after it is
  exhausted unless a dead-letter queue is attached, and treats 5xx and 429 as
  retryable. (W10) [verified: read in source]
- Twilio queues messages for 10 hours by default; a shorter validity period is
  suggested for one-time codes. (W15) [verified: read in source]

### Addresses, consent and reputation

- Store a last-updated time with each device registration, remove those the
  provider reports unregistered, and prune stale ones. (W8) [verified: read in source]
- SES can keep a suppression list of hard bounces and complaints; Gmail does
  not report complaints to SES. (W12) [verified: read in source]
- Gmail requires authentication from all senders; senders over 5,000 a day need
  SPF, DKIM, DMARC and one-click unsubscribe for marketing and subscribed mail,
  and a reported spam rate kept below 0.3% (0.1% advised). (W13) [verified: read in source]
- One-click unsubscribe is two headers and an HTTPS POST covered by DKIM. (W14)
  [verified: read in source]
- Grow Therapy validates addresses and numbers before sending and caches the
  result. (W3) [verified: read in source]

### Duplicates and tracing

- Grow Therapy scopes a caller's idempotency key by notification, recipient and
  channel, and records successful sends. (W3) [verified: read in source]
  A crash between the provider accepting and the record being written can still
  duplicate. [derived]
- Slack models each notification as its own trace (trigger, notify, sent,
  received, opened, read), sampled fully, linked to the sender's trace; triage
  time for support fell 30%. (W4) [verified: read in source]

## Numbers

| Number | Source | Conditions |
|---|---|---|
| FCM default 600,000 messages a minute per project; Android device 240 a minute, 5,000 an hour; collapsible burst 20, refill 1 per 3 minutes | W6 | Updated December 2026, "subject to change" |
| FCM: ramp from zero to peak over at least 60 s; request timeout at least 10 s | W7 | Same |
| Android registration treated as expired after 270 days inactive | W8 | Read December 2026 |
| APNs payload up to 4 KB (5 KB for VoIP); token valid one hour | W9 | 2018 archive page; re-check against current docs |
| SNS AWS-managed endpoints: 100,015 attempts over 23 days | W10 | Read December 2026 |
| LinkedIn: over a billion requests a day; complaints halved; p90 message push latency from about 12 s to 1.5 s | W2 | 2018 |
| Twilio default queue 10 hours | W15 | Read December 2026 |

Derived example only: 10 million pushes at the FCM default 600,000 a minute
take at least about 17 minutes.

## Disagreements and open questions

- Retry horizons differ widely: FCM advises giving up around 60 minutes; SNS
  retries managed endpoints for days. The right horizon depends on how long the
  message is useful. [derived]
- LinkedIn centralises decisions (what to send); Grow Therapy centralises
  sending. The case should say which it designs.
- Quiet hours and time zones: only LinkedIn's delivery-time choice was found.
- SMS law and consent rules were not researched.

## Further reading picks

- LinkedIn ATC (about 12 minutes): the decision layer.
- Grow Therapy (about 10 minutes): a small team's engine, concrete.
- Amazon queue backlogs (25 minutes): priority and recovery.
- Slack tracing (about 12 minutes): answering "did it arrive?".
