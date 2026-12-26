# Overload (step 49): talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Pages were fetched
with curl and the raw text read; graphs and slides were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Mendiratta and Fedorka, "Enhancing Reliability Using Service-Level Prioritized Load Shedding at Netflix", QCon San Francisco 2025, 50:41 per page, https://www.infoq.com/presentations/service-level-prioritized-load-shedding/ | transcript read | Whole transcript |
| T2 | Hebert, "Planning for Overload", Erlang Factory SF 2014, 43:57 per page, https://www.infoq.com/presentations/erlang-overload/ | abstract only | Summary; no transcript on the page |
| T3 | Moore, "Stop Rate Limiting! Capacity Management Done Right", Strange Loop 2017, https://thestrangeloop.com/2017/stop-rate-limiting-capacity-management-done-right.html | abstract only | Abstract |
| I1 | Canva, "API Gateway outage", 2024-12-20, https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/ | full text read | Whole report; figures not seen |
| I2 | Nolan, "Slack's Outage on January 4th 2021", 2021, https://slack.engineering/slacks-outage-on-january-4th-2021/ | full text read | Whole report; timelines are images |
| I3 | Wilkie, Grafana Cloud outage, 2021-03-27, https://grafana.com/blog/2021/03/26/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/ | full text read | Whole post |
| I4 | AWS, us-east-1 event of 7 December 2021, https://aws.amazon.com/message/12721/ | partial read | Summary and the first service impact sections |
| I5 | AWS, us-east-1 event of October 2025, https://aws.amazon.com/message/101925/ | partial read | Paragraphs on the droplet manager, throttles, Lambda, remedies |
| I6 | AWS, Kinesis event of November 2020, https://aws.amazon.com/message/11201/ | partial read | Passages on the thread limit and Cognito buffering; not used for a main point |
| I7 | Datadog, 8 March 2023 platform recovery, https://www.datadoghq.com/blog/engineering/2023-03-08-deep-dive-into-platform-level-recovery/ | partial read | Passages on scaling limits and rate limits |

No SREcon transcript or slide deck on the subject was located by search.

## What each talk teaches

T1, all [verified: read in transcript], Netflix's own account:

- Autoscaling takes minutes; scaling ahead for peaks is costly, and capacity
  may not be available.
- Shed low priority first. Prefetch requests were about half of playback
  requests and their loss is not visible; a press of play is critical.
- One shared cluster with priorities lets critical traffic take capacity from
  the rest, which separate clusters cannot.
- Signals: CPU for the service itself; latency (share of requests over the
  target) or concurrency to see a slow dependency.
- Thresholds in order: example of autoscale target 50% CPU, non-critical
  shedding from 60%, critical from 80%.
- Priority is set at the edge, travels with the call, and may be lowered but
  not raised by services. Unverified priorities were often wrong; they test by
  injecting failures.
- A client that lies about priority needs a per-user rate limit too.
- Load test each cluster past its limit; keep shedding settings in the
  service's repository.
- Clients retry shed requests; they use a retry budget that drops low-priority
  retries first.
- "Success buffer" and "failure buffer": extra load served, and extra load
  refused cleanly.

T2 [abstract only]: two answers to overload, load shedding and back-pressure.
T3 [abstract only]: argues that limiting concurrency beats limiting requests
per second, using Little's Law.

## Real incidents

**Canva, 12 November 2024 (I1)** [verified]. A slow asset fetch held over
270,000 waiting requests; when it completed, clients called the API at once,
1.5 million requests a second, about 3 times the usual peak. A telemetry bug
had lowered each task's capacity. Tasks ran out of memory faster than
autoscaling could replace them; new tasks died as soon as marked healthy.
Raising the task count by hand did not help. Fix: block all traffic at the
CDN, let tasks start, restore gradually. Follow-ups include load shedding and
more headroom.

**Slack, 4 January 2021 (I2)** [verified]. A cloud network gateway was
saturated. Web threads waited, CPU fell and the autoscaler removed servers;
then thread use rose and it tried to add 1,200 between 07:01 and 07:15
Pacific. The service that sets up new servers hit an open-file limit and a
cloud quota, so most new servers never served, and they counted against the
group's maximum size.

**Grafana Cloud, 11 March 2021 (I3)** [verified]. A bug let one tenant exceed
its limits. Error paths cost more CPU than success paths; gateways failed
health checks and were removed. Scaling up met waves of replayed data and
out-of-memory crashes. Recovery: a stricter limit on that tenant plus more
capacity.

**AWS, 7 December 2021 (I4)** [verified for the parts read]. A scaling action
led to a surge of connections that swamped devices between two networks;
retries kept the congestion going; clients' back-off failed to work because of
a latent bug.

**AWS, October 2025 (I5)** [verified for the parts read]. After the first
fault, a manager of EC2 hosts had so much lease work queued that each item
timed out before finishing and was queued again (AWS calls it congestive
collapse). Engineers throttled incoming work and restarted hosts to clear the
queues. A remedy: limit intake by the size of the waiting queue. For Lambda
they throttled asynchronous work to keep synchronous calls.

**Datadog, March 2023 (I7)** [verified for the parts read]. Scaling up to work
through a backlog hit a cloud limit of 15,500 instances, full subnets and API
rate limits.

## Numbers

All from raw text, with the conditions above: Netflix 50/60/80% CPU are an
example configuration, not advice; about half of playback requests were
prefetch (their service, at that time); Canva 270,000 and 1.5 million; Slack
1,200 servers; Datadog 15,500.

## Watch or read next

None was watched.

- Beginner: T2, 43:57. Listed on its abstract only.
- Beginner: I1, a short report of a full overload and recovery.
- Senior: T1, 50:41. Priorities, thresholds and testing in practice.
- Senior: I2, how autoscaling made matters worse.

## Open items for the fact checker

- T1's thresholds and the "about half" prefetch share.
- I1: keep the causes together (burst, telemetry bug, memory); it was not load
  alone.
- I2: the root trigger was the network; autoscaling was an aggravator.
- I4 and I5: only parts were read.
