# Talks and incidents: a chat service (step 69)

Researched 2026-12-26. Same brief as the written notes. No talk was watched or
heard.

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Bing Wei, Slack scaling talk (QCon; transcript page dated 2018-01-03), 33:46, https://www.infoq.com/presentations/slack-scalability/ | partial read | Raw page text; searched transcript paragraphs, cut in display |
| T2 | Mike Demmer, Slack architecture talk (QCon; page dated 2018-12-18), 37:53, https://www.infoq.com/presentations/slack-scalability-2018/ | partial read | Same method |
| T3 | Keith Adams, Slack infrastructure, https://www.infoq.com/presentations/slack-infrastructure/ | abstract only | Summary; no transcript in the extracted page |
| I1 | Slack, "Slack's Outage on January 4th 2021", https://slack.engineering/slacks-outage-on-january-4th-2021/ | partial read | Narrative and follow-ups |
| I2 | Laura Nolan and others, "Slack's Incident on 2-22-22", https://slack.engineering/slacks-incident-on-2-22-22/ | partial read | Nearly whole; long lines cut |
| I3 | Discord, voice outage of 25 March 2026, https://discord.com/blog/behind-the-scenes-of-the-3-25-26-voice-outage | partial read | Nearly whole; long lines cut |
| I4 | Gitter, incident update, 2015-04-09, https://blog.gitter.im/2015/04/09/gitter-incident-update/ | full text read | Whole post |
| - | InfoQ "discord-scalability" guess | could not access | 404 |

## What the talks teach
- Early Slack downloaded the whole workspace on connect; this grew too big and
  made reconnects expensive, inviting reconnect storms. (T1) [verified]
- The fix was an edge cache holding workspace data, with lazy loading in the
  client. The speaker reports P99 connect latency for the largest customer
  dropping from 40 s to about 4 s (cut off in display; re-check). (T1) [verified]
- Presence had been about 60% of events; subscribing only to visible users cut
  it. (T1) [verified]
- Sharding real-time servers by team made a single server a failure point and
  broke on shared channels; they moved to sharding by topic or channel. (T1, T2)
  [verified]
- One database shard per workspace created hot spots; Slack moved to Vitess
  with per-table keys. (T2) [verified]

## Real incidents
- **Slack, January 2021 (I1).** Cold client caches after the holidays raised
  load; a cloud transit gateway did not scale and dropped packets. Autoscaling
  shrank and then rapidly grew the web tier, overwhelming provisioning.
  Dashboards also failed. Fixes: capacity, monitoring independence, load tests.
- **Slack, February 2022 (I2).** A discovery-agent rollout churned cache nodes,
  hit rate fell, and a query that had to hit every shard overloaded the
  database. Client boots were throttled, then the query fixed.
- **Gitter, 2015 (I4).** One server's sockets dropped; everyone reconnected and
  re-fetched snapshots; a load-adaptive timeout set on one server only made the
  others close good sockets, a subscription storm.
- **Discord, March 2026 (I3).** A scale-down ended 17% of sessions at once;
  reconnects ran gateways out of memory and then jammed voice control services.
  Fixes: drain before scale-down, retuned rate limits, more parallel pools.
  Mainly a voice incident; use it for reconnect behaviour only.

Common thread [derived]: the dangerous load in chat is many clients reconnecting
and re-syncing at once, more than the steady message rate.

## Numbers
- T1 figures above (2017-18, Slack). I3: 17% of sessions. I1: about 1,200 web
  servers requested in 14 minutes.

## Watch or read next (none watched)
- Beginner: T2 transcript, 37 min video, clear before-and-after.
- Beginner: I4, a few minutes, one storm explained plainly.
- Senior: I2, long, metastable failure in a real system.
- Senior: I3, medium, second-order effects of reconnects.

## Open items for the fact checker
- Re-read T1 for the latency and memory figures.
- Re-check speaker, event and year for T1 and T2 against the pages.
