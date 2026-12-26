# Talks and incidents: a chat service (step 69)

Researched 2026-12-26. Same brief as the written notes. No talk was watched or
heard. I3 was later read in full by the fact checker (2026-12-26).

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| I1 | Slack, "Slack's Outage on January 4th 2021", https://slack.engineering/slacks-outage-on-january-4th-2021/ | partial read | Narrative and follow-ups |
| I2 | Laura Nolan and others, "Slack's Incident on 2-22-22", https://slack.engineering/slacks-incident-on-2-22-22/ | partial read | Nearly whole; long lines cut |
| I3 | Discord, voice outage of 25 March 2026, https://discord.com/blog/behind-the-scenes-of-the-3-25-26-voice-outage | partial read | Nearly whole; long lines cut |
| I4 | Gitter, incident update, 2015-04-09, https://blog.gitter.im/2015/04/09/gitter-incident-update/ | full text read | Whole post |

## Talks
No talk is used. The pages first found are on a site that refuses AI clients
(fact check, round 1), so nothing from them may be stated.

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
- I3: 17% of sessions. I1: about 1,200 web servers requested in 14 minutes.

## Read next
- Beginner: I4, a few minutes, one storm explained plainly.
- Senior: I2, long, metastable failure in a real system.
- Senior: I3, medium, second-order effects of reconnects.
