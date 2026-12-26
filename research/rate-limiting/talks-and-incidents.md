# Rate limiting (step 50): talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Pages were fetched
with curl (after a robots check) and the raw text read; graphs and slides were
not seen. No transcript of a talk devoted to rate limiting was found, so no
source here is at `transcript read`.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Moore, "Stop Rate Limiting! Capacity Management Done Right", Strange Loop 2017, https://thestrangeloop.com/2017/stop-rate-limiting-capacity-management-done-right.html | abstract only | Abstract and speaker note |
| T2 | Visser, "Doorman: Global Distributed Client Side Rate Limiting", SREcon16 Europe, https://www.usenix.org/conference/srecon16europe/program/presentation/visser | abstract only | Abstract; video exists, not watched |
| D1 | Visser and Szopa, Doorman design document, https://raw.githubusercontent.com/youtube/doorman/master/doc/design.md (written version, authors' repository) | partial read | Opening, problem, architecture, resource configuration, failure modes passages |
| I1 | PostHog, post-mortem of feature flags outages, October 2025, https://posthog.com/handbook/company/post-mortems/2025-10-21-feature-flags-recurring-outages | partial read | Summary, 21, 24 and 28 October |
| I2 | GitHub, "When protections outlive their purpose", 15 January 2026, https://github.blog/engineering/infrastructure/when-protections-outlive-their-purpose-a-lesson-on-managing-defense-systems-at-scale/ | full text read | Whole post; charts not seen |
| I3 | GitHub Availability Report, September 2025, https://github.blog/news-insights/company-news/github-availability-report-september-2025/ | partial read | 15 September entry |
| I4 | GitHub Availability Report, January 2025, https://github.blog/news-insights/company-news/github-availability-report-january-2025/ | partial read | 30 January entry |
| I5 | OpenAI, "Elevated 429 error rates" write-up, March (year not on page), https://status.openai.com/incidents/01JQ78FH8SGRMX71XJ9Q1PZDWW/write-up | full text read | Whole write-up |
| I6 | Koschützki, "Apology for Rate Limiter outage", Transloadit, 27 November 2015, https://transloadit.com/blog/2015/11/ratelimiter-outage-post-mortem/ | full text read | Whole post |

Discarded: InfoQ presentation search hits where rate limiting is a side remark
(not opened); InfoQ news on Uber and OpenAI and on Airbnb (secondary, not
opened); Uber's blog (see written notes); several unverifiable or templated
"post-mortems" on general blogging sites.

## What the talks teach

- T1, abstract only: argues that a requests-per-time limit is the wrong
  abstraction and that limiting concurrency, using Little's Law, can be better.
  The argument itself was not read. [verified: abstract]
- T2 and D1: server-side rejection still costs network and processing, and a
  rejected client does not know when to return. [verified: D1] In Doorman,
  cooperating clients lease a share of capacity from a tree of servers, renewed
  on an interval; on losing contact they can assume zero capacity
  (pessimistic), all they asked for (optimistic), or a safe capacity. It works
  only with clients you control, since compliance is voluntary. [verified: D1]

## Real incidents

1. **PostHog, 24 October 2025** (I1). An IP-based limiter deployed after an
   earlier outage saw every request as coming from the load balancer's address,
   because the library did not trust the forwarded-for header. About 97% of
   flag evaluation requests got 429 for 72 minutes. It had been tested only
   direct to the service; there was no alert on 429, and detection took about
   an hour. Fix: disabled. [verified]
2. **GitHub, emergency rules** (I2). Blocks added during abuse incidents were
   left in place and began refusing some ordinary logged-out users. In the hour
   before cleanup about 3 to 4 requests in 100,000 were wrongly blocked.
   Finding the layer that refused took log correlation. Fix: rules removed;
   mitigations temporary by default. [verified]
3. **GitHub Copilot, 15 September 2025** (I3). A partial feature-flag rollout
   meant to lower limits for some users left the global limiter's configuration
   invalid and refused all requests with 403, within a 25 minute degradation.
   Fix: revert; more tests of limit scaling. [verified]
4. **GitHub, 30 January 2025** (I4). Hardware failure in the cache that
   supports rate limiting, with no automated failover; web requests failed for
   26 minutes, peaking at 44% errors. [verified] The limiter's store took down
   the thing it protected. [derived]
5. **OpenAI, 25 March** (I5). Traffic went to an unhealthy node; the bad state
   tripped rate-limit protections and returned unexpected 429s, up to 20%
   global error rate. Mitigation: all rate limits disabled for a time.
   [verified]
6. **Transloadit, November 2015** (I6). A small change to the limiter wrongly
   refused 2.7% of customers for two hours. Fix, then more tests and an alert
   when two or more customers are limited at once. [verified]

Common thread [derived]: the limiter itself, its key, its configuration or its
store caused the outage. Each calls for alerts on refusals, a quick off switch,
testing behind the real proxies, and a chosen behaviour when the store fails.

## Numbers

All from the incidents above with their dates; each was read in raw page text.
None measures limiter performance.

## Watch or read next

None of these was watched.

- Beginner: I1, PostHog post-mortem; a short section, one clear mistake.
- Beginner: I2, GitHub on stale protections; about 5 minutes.
- Senior: T1, Moore (video, length not stated on the page fetched); the case
  for concurrency limits.
- Senior: D1 or the T2 video; client-side global limiting.

## Open items for the fact checker

- I5's year: the page shows only 25 March. Do not state a year without
  confirming it.
- I1: the 72 minutes and 97% figures; the header trust setting.
- T1 supports only that the argument is made, not that it is right.
- D1 is an original design document and may not match the released code.
