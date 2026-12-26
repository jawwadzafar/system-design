# Degrade gracefully (step 52): talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Pages were fetched
with curl after a robots.txt check and the raw text was read.

## Source access log

| ID | Title, speaker, event, year, URL | Access | How read |
|---|---|---|---|
| T1 | Kligerman, "Graceful Degradation as a Feature", QCon New York 2019, 45:08, https://www.infoq.com/presentations/graceful-degradation-chaos-engineering/ | transcript read | Official InfoQ transcript, raw text; slides not seen |
| I1 | Cloudflare, "Cloudflare service outage June 12, 2025", https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/ | full text read | Raw text; graphs not seen |
| I2 | Slack (Nolan), "Slack's Incident on 2-22-22", 2022, https://slack.engineering/slacks-incident-on-2-22-22/ | full text read | Raw text |
| I3 | AWS, S3 disruption in US-EAST-1, February 2017, https://aws.amazon.com/message/41926/ | full text read | Raw text |
| I4 | AWS, DynamoDB disruption, October 2025, https://aws.amazon.com/message/101925/ | partial read | Passages on DynamoDB, EC2, Lambda, Redshift and the changes, found by search |
| I5 | Google Cloud incident report, 12 June 2025, https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW | partial read | Summary, what happened, next steps |
| I6 | Cloudflare, "18 November 2025 outage", https://blog.cloudflare.com/18-november-2025-outage/ | partial read | Impact, bot module failure, bypass passages |
| D1 | Canva, API gateway outage, 2024, https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/ | partial read | Skimmed; mainly overload. No claim rests on it |

## What the talk teaches (T1)
- Ask which single user action must keep working, and let the rest fail
  quietly (for example general content instead of recommendations). It is a
  decision for product, design and engineering together. [verified]
- Test by injecting failure into one dependency at a time: errors, traffic
  black-holed with no reply, added latency. [verified]
- An endless spinner is not graceful. [verified]
- The speaker worked for a chaos engineering vendor (Gremlin): read the
  recommendation with that in mind. [verified from the bio and talk]

## Real incidents
- **I1.** Workers KV's central store failed (part of it on a third-party
  cloud) for 2 hours 28 minutes. 90.22 percent of KV requests failed; cached
  keys were still served. Access failed closed (all identity logins failed);
  Gateway failed closed on identity rules; most Gateway DNS queries were not
  affected. Turnstile had kill switches that let users through, with the cost
  that a token could be redeemed more than once. The dashboard login depended
  on several failed things. On recovery, cache refill added load. Fixes:
  remove single-provider dependencies, per-product blast radius work, gradual
  re-enabling. [verified]
- **I2.** A cache tier lost hit rate during an agent upgrade; a query that had
  to ask every shard on a miss overwhelmed the database. Users already loaded
  kept working once new session starts were throttled. Fixes: fetch only
  missing items, read immutable data from replicas, better-keyed table.
  [verified]
- **I3.** A mistyped command removed too many S3 servers. The status dashboard
  could not be updated because it depended on S3. [verified]
- **I4.** Running EC2 instances stayed healthy while new launches failed for
  hours, because launching depended on DynamoDB: static stability in practice.
  [verified for those passages]
- **I5.** A policy check in the API path crashed on bad data, so API requests
  failed globally. Stated fix: isolate the check so it fails open. [verified]
- **I6.** A bad feature file crashed the bot module; newer proxy returned 5xx,
  older proxy scored all traffic zero (wrong but up). Workers KV was later
  patched to bypass the proxy. [verified for those passages]

## Numbers
- I1: 2 h 28 min; 90.22 percent of KV requests failing (June 2025, KV).

## Watch or read next
- Beginner: T1 (45 min, not watched; transcript read).
- Senior: I1 (5 min read) for fail closed, fail open and kill switches;
  I2 (14 min read) for a dependency on a warm cache.

## Open items for the fact checker
- I4 and I6 were read in part; reread the lines used.
- Fail open against closed is a security choice: the page must not advise fail
  open for authorisation. Our reading, [derived].
