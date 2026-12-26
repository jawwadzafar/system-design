# Talks, videos and incidents: "Do you need an API gateway?"

Research date: 2026-12-26. Written sources are in `written-sources.md`.

No video or audio was watched or listened to. Pages were downloaded with an
ordinary request and the extracted text read directly.

## 1. Source access log

| ID | Title, speaker or author | Publisher, year | URL | Access | What was read |
|----|--------------------------|-----------------|-----|--------|---------------|
| T1 | Evolution of Edge @Netflix, Vasily Vlasov | InfoQ, 2019 (page date) | https://www.infoq.com/presentations/netflix-edge-gateway/ | partial read | Official transcript, keyword-matched passages on routing, config mistakes, gateway insights, retries, regions and latency |
| T2 | API gateway history, Richard Li (then CEO of a gateway vendor) | InfoQ, QCon London 2020 | https://www.infoq.com/presentations/api-gateways-history/ | partial read | Official transcript, keyword-matched passages on generations of gateways, discovery, strangler pattern |
| I1 | Canva incident report: API Gateway outage, Brendan Humphreys | Canva, 2024 | https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/ | partial read | Nearly the whole report (short lines filtered; images not seen) |
| I2 | Google Cloud incident, 12 June 2025 | Google Cloud Service Health, 2025 | https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW | partial read | Incident report: cause, timeline prose, recovery |
| I3 | Cloudflare outage on November 18, 2025 | Cloudflare blog, 2025 | https://blog.cloudflare.com/18-november-2025-outage/ | partial read | Summary and the passages on the feature file limit and recovery times |
| I4 | Cloudflare outage, 5 December 2025 | Cloudflare blog, 2025 | https://blog.cloudflare.com/5-december-2025-outage/ | partial read | Summary and passages on the two changes and rollout |
| I5 | Postmortem: August 28, 2025 | Clerk, 2025 | https://clerk.com/blog/postmortem-aug-28-2025-elevated-latency-errors | partial read | Whole body. About an auth store, not a gateway |

Discarded or unused: InfoQ "cloud native API gateways" (Daniel Bryant), only
the abstract extracted (`abstract only`). Third-party retry-storm write-ups
found by search were not opened (not first-party). Netflix Tech Blog was not
opened (robots file disallows ClaudeBot).

## 2. What the talks teach

- A central gateway sees all traffic, so it gives consistent metrics and a
  place for tooling across every backend. Netflix also retries for clients
  from there, and says this mostly improves what the client perceives.
  [verified: T1]
- Routing is configuration. Netflix says bad routing pushes have caused
  incidents several times, and a route applies globally. [verified: T1]
- An edge tends to accumulate extra domains and services over time, and
  changing what clients call is the hard part. [verified: T1, partial]
- A gateway can serve as the facade for moving off a monolith gradually
  (strangler fig). Some companies' monolith is in effect their gateway.
  Speaker sells gateways. [verified: T2]

## 3. Real incidents

### Canva, 12 November 2024 (I1) [verified]

A CDN network fault stalled one JavaScript asset. Over 270,000 requests for it
queued on a shared cache stream; when it completed at once, clients all called
the API at the same moment: 1.5 million requests per second, about three times
typical peak. A telemetry change had introduced lock contention in the
gateway, cutting each task's throughput. Off-heap memory grew and the
out-of-memory killer terminated every gateway task within about two minutes,
faster than autoscaling. New tasks were overwhelmed as they became healthy,
and raising the task count by hand did not help. Recovery: block all traffic
at the CDN, let tasks start, then restore gradually by region under rate
limits. Down about 9:08 to 10:00 UTC. Fixes: more baseline capacity and
memory, load shedding, regular load tests, a traffic-blocking runbook. The
gateway was custom, built on Netty, on ECS, doing auth, authorisation and rate
limiting.

### Google Cloud, 12 June 2025 (I2) [verified]

Every API request passes a policy and quota check in Service Control, part of
Google's API management layer. New code without error handling or a feature
flag met a policy change with blank fields, replicated globally within
seconds, and crashed in every region, returning 503s. A kill switch was rolled
out within about 40 minutes; in us-central1 restarting tasks overloaded the
backing store (no randomised backoff), taking up to about 2 h 40 min. The
report's forward plan includes making such check paths fail open where needed
and using randomised exponential backoff. Lesson: a check that every request
passes has global blast radius; decide whether it fails open or closed
[derived].

### Cloudflare, 18 November 2025 (I3) and 5 December 2025 (I4) [verified]

An edge proxy, not an application API gateway; same position. 18 November: a
generated config file doubled in size, passed a preset limit (200 features,
about 60 in use) and the proxy failed; started 11:20 UTC, core traffic largely
normal 14:30, all normal 17:06. 5 December: a configuration change sent by a
system with no gradual rollout broke about 28% of HTTP traffic for about 25
minutes. Lesson: config pushes to the front door need staged rollout.

### Clerk, 28 August 2025 (I5) [verified]

Credential stuffing against one tenant's sign-in raised latency across APIs
through a contended database. Error rate 2.52% on the backend API. Shows that
edge rate limiting protects shared stores; only tangential.

## 4. Numbers

All read in source text, 2026-12-26: Canva 270,000+ queued requests, 1.5M
requests/s, 3x peak, about 52 minutes (I1); Google recovery times (I2);
Cloudflare times and limits (I3, I4). Netflix figures were not extracted.

## 5. Watch or read next (none watched)

- Beginner: I1, Canva report (about 10 minutes, estimate).
- Senior: I2, Google report; T1, Netflix edge talk (length not captured);
  T2, gateway history, with the vendor caveat.

## 6. Open items for the fact checker

- Confirm T1 passages in context; only matched lines were read.
- Confirm I2's exact wording on failing open before quoting it.
- I3 and I4 are edge-proxy incidents; the page must not call them API gateway
  outages.
