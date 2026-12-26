# Talks and incidents: a rate limiter (case study, step 66)

Researched 2026-12-26. Nothing was watched or listened to. Pages were read as
raw text (curl, default client name, robots files checked).

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| I1 | Google Cloud, incident report for 12 June 2025, https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW | partial read | Full report narrative, remediation list and the mini report; product lists skipped |
| I2 | Cloudflare, "Cloudflare incident on June 20, 2024", https://blog.cloudflare.com/cloudflare-incident-on-june-20-2024 | partial read | Summary, rate-limiting background, root cause and spread; backbone event skimmed |
| I3 | GitHub availability report, September 2025, https://github.blog/news-insights/company-news/github-availability-report-september-2025/ | full text read | All three entries |
| I4 | Koschützki, "Apology for Rate Limiter outage & fixes implemented", Transloadit, 2015, https://transloadit.com/blog/2015/11/ratelimiter-outage-post-mortem/ | full text read | Whole post |
| I5 | Cohen, "Beyond rate limits: scaling access to Codex and Sora", OpenAI, 13 February 2026, https://openai.com/index/beyond-rate-limits/ | full text read | Whole post (an article, not an incident) |
| I6 | Buttondown, "Duplicate sends", https://buttondown.com/blog/incident-0021 | full text read | Whole post |
| T1 | Mendiratta and Fedorka, "Enhancing Reliability Using Service-Level Prioritized Load Shedding at Netflix", InfoQ, https://www.infoq.com/presentations/service-level-prioritized-load-shedding/ | partial read | Opening of the transcript and passages on rate limiting |
| T2 | Engebretson, "With Great Scalability Comes Great Responsibility", QCon on InfoQ, https://www.infoq.com/presentations/scalability-architectural-patterns/ | partial read | Transcript passages on being rate limited by a vendor |
| - | Visser, Doorman, SREcon16 Europe; Moore, "Stop Rate Limiting!", Strange Loop 2017 | abstract only (in the rate-limiting research) | Not reopened |

## What each source teaches

- I1: a policy change with blank fields reached quota data that replicated
  worldwide within seconds; an unguarded code path in the policy and quota
  check crashed the binaries. Recovery used a switch that disabled the path.
  Restarting tasks then overloaded the backing table in one large region, with
  no randomised backoff. Google committed to failing open, staged rollout of
  replicated data and feature flags. [verified: read in source]
- I2: a new anti-attack rule used the rate limiter in an unforeseen way; a key
  function ended up calling itself, and a process that met the triggering
  request looped forever. [verified: read in source]
- I3 (15 September): a partly deployed feature flag put the global rate
  limiter's configuration into an invalid state and it limited every request to
  Copilot, returning 403, for about 25 minutes. Reverting fixed it. [verified: read in source]
- I4: a small change to the limiter falsely rejected 2.7% of customers for two
  hours. Fixes included tests and an alarm when two or more customers are
  limited at once. [verified: read in source]
- I5: when limits also decide what is billed, OpenAI checks rate windows then
  credit balance in one path, debits asynchronously with an idempotency key,
  accepts a small overshoot and refunds it. [verified: read in source]
- I6: a bug in a per-domain sending limit sent many duplicate emails; it was
  switched off with a flag. [verified: read in source]
- T1: a per-user limit is a fixed cap for one caller; shedding is about total
  load. Use both. [verified: read in source]
- T2: a client with no backoff hammered a vendor that had no limit. Caller-side
  view only. [verified: read in source]

## Real incidents

I1, I2, I3 and I4 above (I6 is a minor one). Common thread for a design
[derived]: the limiter and its rules are on the request path, so a bad rule or
bad rule data can take everything down. Treat rule changes like code: validate,
roll out in stages, shadow first, keep a kill switch, and alert on refusal rate.
The PostHog and GitHub incidents on the published `rate-limiting` page should
not be retold.

## Numbers

| Number | Source | Context |
|---|---|---|
| Root cause found in 10 minutes; switch rolled out by 40 minutes; about 2 h 40 min to recover the largest region | I1 | Google, June 2025 |
| Rate limiter limited 100% of requests; 25 minutes | I3 | GitHub Copilot |
| 2.7% of customers, two hours | I4 | Transloadit, 2015 |

## Watch or read next

Not watched.

- Beginner: Transloadit post (3 minutes): how a small change rejects real customers.
- Senior: Google's June 2025 report (15 minutes): global replication of quota data.
- Senior: Cloudflare June 2024 (15 minutes): a loop inside a limiter.
- Senior: Netflix load shedding talk (length not noted): where shedding takes over.

## Open items for the fact checker

- I1 is about a quota and policy check in an API management plane, not a
  classic rate limiter; say so.
- I2: confirm the duration and scope of the loop's impact before quoting any figure.
- I4 is old and small.
- No talk specifically on building a limiter service with a transcript was found.
