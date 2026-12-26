---
title: "How do you limit what one caller can do?"
slug: rate-limiting
type: decision
stage: strategies
learned:
  - "Choose a counting method and the key to count on, and set a rate and a burst."
  - "Keep a shared limit correct when many servers check it at once."
  - "Decide what happens when the limiter's store fails, and what a refused caller is told."
summary: "Give each caller a token bucket, count it in one atomic step in a shared store, let requests through if the store fails unless each uncounted request does harm, and answer 429 with a time to retry."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/rate-limiting/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/rate-limiting/comprehension-1.md
last_reviewed: 2026-12-26
---

# How do you limit what one caller can do?

## The short answer

**Give each caller a budget that refills.** The default is a **token bucket**:
a steady rate, plus a burst the caller may spend at once. Count per account or
key, in a shared store that checks and takes in one step. If the store fails,
let requests through, limit them roughly on each server, and raise an alert.
Tell a refused caller when to try again.

The advice flips where each uncounted request does harm, such as password
guessing or spending: there, consider refusing when you cannot count.

## Before you read

- [Do you need an API gateway?](api-gateway.md): a gateway can sit in front
  of your services.
- [How should a call fail?](timeouts-and-retries.md): callers retry, and
  retries add work.

## In plain words

A car park gives each firm 50 passes. A firm can use them all one morning, and
passes come back slowly through the day. One busy firm cannot fill the whole
car park.

A server does the same for its callers. One customer's runaway script can take
the capacity that everyone else needs. A **rate limiter** counts what one
caller does and refuses, or delays, the excess. The thing it counts by, such
as an account or a network address, is the **key**.

The usual way to count is a bucket of **tokens** for each key. Each request
takes one. Tokens come back at a fixed **rate**, up to a maximum called the
**burst**. A caller who has been quiet can send a burst. A caller who never
stops gets the rate.

```mermaid
flowchart TD
    A["Request arrives"] --> Q(["Token left<br/>for this key?"])
    Q -- "yes" --> S["Take it,<br/>serve request"]
    Q -- "no" --> R["Refuse, say<br/>when to retry"]
```

This is not the same as protecting a full server. **Load shedding**, refusing
work because the whole system is busy, looks at your state. A rate limit looks
at who is asking. It can refuse a caller while you have capacity to spare. You
usually want both; shedding is the previous step on the path.

## When to choose what

### First: what are you limiting?

- **How often a caller asks.** A rate limit. Start here.
- **How much a caller has in progress.** A **concurrency limit**: at most N
  unfinished requests. Add it for slow or costly operations, where callers
  retry and pile up. The payment company Stripe described doing this. Give each
  of the N slots an expiry, or a crashed server holds it for good.
- **How much work a caller causes.** Let a costly request take several tokens.

### Then: how to count

| Method | What it does | Choose it when |
|---|---|---|
| **Token bucket** | A balance that refills | Default. Rate and burst are set apart |
| **Fixed window** | A count that resets each period | A rough limit is enough |
| **Sliding window estimate** | This window plus the still-overlapping share of the last | You promise "N a minute" and can accept an estimate |
| **Timestamp log** | Remembers each request | Exactness is worth the memory |

A fixed window lets a caller spend two windows' worth around the reset.

If the thing behind you needs smooth input, use a **leaky bucket**: it releases
requests at a steady pace instead of letting a burst through.

### Then: which key

Use the account or API (programming interface) key once you know who is
calling. Before that, use the network address, loosely: many people can share
one. Take the address your own proxy recorded, never a value the caller can
set. For IPv6, count by network prefix (commonly /64), since one host can use
very many addresses.

At sign-in, the address is not enough: guesses at one account can come from
thousands of addresses. Also count failures against the account name being
tried. Do not hard-lock on that count, or a stranger can lock the owner out;
slow down or challenge instead.

A gateway can apply coarse limits;
limits that depend on the account and the operation often belong in your
application.

### Then: where the count lives

With one server, keep the count in its memory. With several, you have two
choices.

- **A local share.** Each server enforces the limit divided by the number of
  servers. No extra network call. It is only right if each caller's requests
  spread evenly, and the share must change when the number of servers does.
- **A shared store**, such as Redis (an in-memory data store). One count for
  everyone, at the price of a network call and a new thing that can fail.

Default to shared for published or small limits (a small number split across
servers leaves each very little), local for high-volume safety limits.

Many servers will check the same key at once. If each reads the count, then
writes it, two can read the same last token and both accept. The check and the
take must be one step. In Redis, a script runs as one step:

```lua
-- KEYS[1]: one bucket per limit and caller
-- ARGV: rate per second, burst, cost
local rate = tonumber(ARGV[1])
local burst = tonumber(ARGV[2])
local cost = tonumber(ARGV[3])
if cost > burst then return -1 end

local t = redis.call('TIME')
local now = t[1] + t[2] / 1000000
local s = redis.call('HMGET', KEYS[1],
                     'tokens', 'at')
local tokens = tonumber(s[1]) or burst
local at = tonumber(s[2]) or now
local idle = math.max(0, now - at)
tokens = math.min(burst,
                  tokens + idle * rate)

local wait = 0
if tokens >= cost then
  tokens = tokens - cost
else
  wait = math.ceil((cost - tokens) / rate)
end
redis.call('HSET', KEYS[1],
  'tokens', tokens,
  'at', string.format('%.6f', now))
redis.call('PEXPIRE', KEYS[1],
           math.ceil(burst / rate * 1000))
return wait
```

It returns 0 to allow, or the seconds to wait. A result of -1 means the
request costs more than the bucket can ever hold: reject it as an error, not
as "try later". The script uses the store's clock, so servers with different
clocks cannot disagree. It needs Redis 5 or later, because it writes after
reading the time. An idle key expires once it would be full again, so
forgetting it changes nothing. Name the key after the limit and the caller, and
never take the cost from caller input.

### Then: when the store is down

Decide this for each limit, in advance.

- **Fail open** (let requests through): the default. A limiter fault should not
  become a full outage. Stripe advises this. Keep a loose local bucket behind
  it, so open does not mean unlimited.
- **Fail closed** (refuse): consider it where each uncounted request does harm,
  such as password guessing or spending. Answer 503 (service unavailable),
  because the fault is yours. At sign-in, that means nobody gets in while the
  store is down; a strict local limit is a third choice.

Give the store call a short timeout: a slow store is as bad as a dead one.

### The decision in one picture

![Four choices from top to bottom. One: pick the key, the account if known, otherwise the address, and both at sign-in. Two: use a token bucket with a rate and a burst. Three: keep the count in a shared store updated in one step, or a local share for rough high-volume limits. Four: if the store fails, let requests through with a local backstop, or consider refusing where each uncounted request does harm.](../assets/rate-limiting/decision.svg)

## What it costs

- **You refuse work you could have done.** A limit holds even when servers are
  idle. Set it from how customers really use the service, and revisit it.
- **A call on every request.** A shared store adds a network round trip and
  must be sized for your whole request rate. We found no trustworthy latency
  figure to quote.
- **A new dependency.** It needs monitoring, capacity and a way to switch the
  limiter off.
- **Unfair keys.** An address may hide a whole office. An account key lets
  someone with many accounts take many budgets.
- **Refusing is not free.** Each 429 uses connection and processor time. Under
  attack, a server may need to drop connections, or have something in front
  absorb them.
- **Limits become a contract.** Callers build around the numbers. Publish them,
  show how much is left, and expect requests for exceptions. A limit that
  is lowered later can break a customer's working program.

## Rough numbers

**What a bucket allows.** In any stretch of *t* seconds, at most
burst + rate × *t* requests. Suppose a rate of 10 a second and a burst of 50:
one minute admits at most 50 + 10 × 60 = 650. An emptied bucket takes
50 ÷ 10 = 5 seconds to fill.

**The window edge.** Suppose a fixed window of 100 a minute. A caller sends 100
just before the reset and 100 just after: 200 within seconds.

**The split.** Suppose 100 a second across 10 servers: 10 each. A caller whose
connections reach only 2 servers gets about 20.

**Published limits.** GitHub's documentation, read in December 2026, gave 60
requests an hour without signing in, counted by address, and 5,000 signed in,
with other limits on top.

**Memory.** NGINX's documentation says one megabyte of its shared memory holds
about 16 thousand 64-byte states or 8 thousand 128-byte ones; the size depends
on the platform. A million keys at 128 bytes is about 125 megabytes of NGINX memory.

**Estimation error.** Cloudflare, a network company, reported in 2017 that
across 400 million requests its sliding window estimate wrongly allowed or
limited 0.003% of them.

## How it fails

### The key is wrong

PostHog, an analytics company, described an outage of 24 October 2025. A new
limiter counted by address, but every request appeared to come from the load
balancer, because the header carrying the caller's address was not trusted.
About 97% of requests to one service were refused for 72 minutes. It had been
tested only without the proxy in front, and nothing alerted on refusals.

*Defence:* test behind the real proxies. Log the key you counted. Run a new
limit in report-only mode first, and alert on the share refused.

### The store takes the service with it

GitHub reported that on 30 January 2025 hardware failed in the cache that
supports its rate limiting, with no automatic failover. Web requests failed for
26 minutes, up to 44% of them.

*Defence:* a short timeout, the chosen open or closed behaviour, and a test
that stops the store on purpose.

### The count is quietly wrong

- **Lost counters.** If the store also holds other cached data and evicts a
  bucket, that caller starts full again. Keep limiter state where it is not
  evicted early.
- **A full store.** If it rejects writes when full instead of evicting, a flood
  of new keys causes store errors, and a fail-open limit opens just when you
  need it. Size the store for your callers and alert on its errors.
- **Reading a stale copy.** GitHub found that reading usage from a replica (a
  copy) and writing to the primary produced refusals whose headers said
  requests remained. Check that what you tell a refused caller matches the
  count that refused it.
- **A takeover.** A replica that takes over without the newest counts gives
  callers extra tokens. For most limits that is acceptable.

### Old limits keep refusing

GitHub wrote in January 2026 that emergency blocks added during abuse had been
left in place and were refusing some ordinary users. Finding which layer
refused took work across logs.

*Defence:* give every temporary rule an expiry date, and name the rule in the
log line.

### Refused callers hammer you

A client that retries at once turns one refusal into many.

*Defence:* answer **429 Too Many Requests**, with a `Retry-After` header giving
seconds to wait, and a short explanation. Ask callers to back off further each
time, with some randomness so that they do not all return together. Keep 503 for "we cannot", so both sides can tell the cases apart.

## Going deeper

**Shared or approximate.** A round trip per request is not the only way.
Servers can count locally and report in batches, accepting some overshoot.
Databricks, a data company, described clients reporting about every 100
milliseconds and allowing by default. Cloudflare counts separately at each of
its sites and updates counters off the request path.

**One owner per key.** You can also send every request for a key to one server
that counts it in memory. A very busy key then loads that one server. A local
bucket in front can absorb the worst of it. The proxy Envoy documents a local
bucket in front of a shared limit service.

**Leaky bucket.** The NGINX web server offers one: it delays excess requests,
up to a set burst, to a steady pace.

**GCRA.** The generic cell rate algorithm behaves like a leaky bucket but
stores one value, the time the next request is expected, instead of a balance
and a timestamp.

**Choices differ for real reasons.** Cloudflare picked the window estimate
partly because its store could not practically update a leaky bucket in one
step. Databricks
moved all its limits to token buckets.

**Is rate the right unit?** A talk abstract by Moore (2017) argues that
limiting concurrency can be better than limiting requests per time. We read
only the abstract.

**Clients you control.** Google's book *Site Reliability Engineering* describes
clients that start failing calls locally when the server is refusing many of
them. Doorman, a system published under the YouTube account on GitHub, had
cooperating clients lease a share of capacity. Neither restrains a caller who
does not cooperate.

**Draft headers.** `RateLimit` and `RateLimit-Policy` headers, which announce
the remaining budget, were still an Internet-Draft in December 2026. If
`Retry-After` is sent with them, it wins.

The full design of a limiter service is a later case study on the path.

## Check yourself

<details>
<summary>1. A limit is 5 a second with a burst of 20. A quiet caller sends 30 at once. What happens?</summary>

Twenty are served and ten refused. A token is back after 0.2 seconds; the
script still says 1, because it rounds up to whole seconds.

</details>

<details>
<summary>2. You run eight servers and sell "1,000 requests a minute per customer". Where do you keep the count?</summary>

In a shared store, updated in one step. Local shares of 125 each would refuse a
customer whose requests land on few servers. Fail open with a loose local
backstop, and alert. With a token bucket instead of a window estimate, a
bucket of 1,000 refilling at 1,000 a minute would admit
up to 2,000 in the first minute. Keep burst + 60 × rate within the promise,
say a burst of 100 and 15 a second, or publish the rate and burst instead.

</details>

<details>
<summary>3. Right after a new limit ships, most users get 429. What do you suspect?</summary>

The key. If many callers share one value, such as the proxy's address, they
share one bucket. Switch the limit off, then log the keys and test behind the
real proxy.

</details>

## Read or watch next

- **Tarjan, "Scaling your API with rate limiters"** (Stripe, about 8 minutes).
  Four kinds of limiter and advice on shipping them safely.
  [Read](https://stripe.com/blog/rate-limiters)
- **Yanacek, "Fairness in multi-tenant systems"** (about 25 minutes). Fairness,
  local and shared counting, and what clients need.
  [Read](https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/)
- **GitHub, "How we scaled the GitHub API"** (about 8 minutes). Real bugs in a
  shared limiter.
  [Read](https://github.blog/engineering/infrastructure/how-we-scaled-github-api-sharded-replicated-rate-limiter-redis/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We did not watch or
listen to any talk.

| Source | Access | Used for |
|---|---|---|
| Tarjan, [Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters), Stripe, 2017 | full text read | Purpose; token bucket in Redis; concurrency limits; load shedding; fail open, off switch, report-only launch; limits in application middleware |
| Yanacek, [Fairness in multi-tenant systems](https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/), Amazon Builders' Library, 2020 | full text read | Fairness; refusing with spare capacity; cost weighting; layers; local shares and uneven spread; one owner per key; 429 and 503; showing callers their usage |
| Desgats, [How we built rate limiting capable of scaling to millions of domains](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/), Cloudflare, 2017 | full text read; figures not seen | Fixed window, log and sliding estimate; 0.003% figure; counting per site and off the request path |
| Mosolgo, [How we scaled the GitHub API](https://github.blog/engineering/infrastructure/how-we-scaled-github-api-sharded-replicated-rate-limiter-redis/), 2021 | partial read | Scripts for one-step updates; eviction; replica read bug |
| Google, *Site Reliability Engineering*, [Handling Overload](https://sre.google/sre-book/handling-overload/) | partial read | Client-side throttling |
| [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.txt), sections 4 and 7.2 | partial read | 429, its explanation and cost |
| [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.txt), section 10.2.3 | partial read | `Retry-After` |
| [RateLimit header fields](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/), IETF draft 12, 2026 | partial read | Draft status; precedence |
| NGINX, [limit_req module](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html) | full text read | Leaky bucket; memory figures |
| Envoy, [Local rate limiting](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/local_rate_limiting) | full text read | Local bucket before a global limiter |
| Envoy, [Global rate limiting](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting) | full text read | Local bucket absorbing bursts in front of a shared service |
| Redis documentation, [scripting with Lua](https://redis.io/docs/latest/develop/programmability/eval-intro/) and [replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) | partial read, by the fact checker | Atomic scripts; Redis 5 condition; asynchronous replication, so a takeover can lose writes |
| OWASP, [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | partial read, by the staff reviewer and the fact checker | Counting failed sign-ins against the account, not the source address |
| GitHub Docs, [Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) | partial read | Published limits; cost points; back off |
| Brandur, [Rate Limiting, Cells, and GCRA](https://brandur.org/rate-limiting), 2015 | partial read | GCRA |
| Databricks, [High performance ratelimiting](https://www.databricks.com/blog/high-performance-ratelimiting-databricks) | partial read | Batched reporting; move to token buckets |
| Visser and Szopa, [Doorman design document](https://raw.githubusercontent.com/youtube/doorman/master/doc/design.md) | partial read | Leased client capacity |
| Moore, [Stop Rate Limiting! Capacity Management Done Right](https://thestrangeloop.com/2017/stop-rate-limiting-capacity-management-done-right.html), Strange Loop 2017 | abstract only | The concurrency argument, as a claim made |
| PostHog, [post-mortem of feature flag outages](https://posthog.com/handbook/company/post-mortems/2025-10-21-feature-flags-recurring-outages), 2025 | partial read | The wrong-key incident; alerting |
| GitHub, [Availability report, January 2025](https://github.blog/news-insights/company-news/github-availability-report-january-2025/) | partial read | The store failure |
| GitHub, [When protections outlive their purpose](https://github.blog/engineering/infrastructure/when-protections-outlive-their-purpose-a-lesson-on-managing-defense-systems-at-scale/), 2026 | full text read; charts not seen | Stale rules; temporary by default |

**Our own reasoning, not taken from a source:**

- The car park comparison and the order of the four choices.
- The token bucket as the default, and what belongs at a gateway or in the
  application.
- A leaky bucket where the thing behind needs smooth input.
- Taking the address your proxy recorded, the IPv6 prefix, and slowing instead
  of locking at sign-in.
- Concurrency slot expiry, key naming, server-set cost, autoscaling, the full
  store and its sizing, matching refusal headers to the count, random back-off, and fitting a bucket to a per-minute promise.
- The short store timeout, logging the key and naming the rule.
- The "choose it when" column, and our default of shared or local.
- The script, the explanation of the race, and using the store's clock.
- A loose local bucket behind a failed-open limiter.
- Failing closed for password guessing and spending, its price, the strict
  local limit, and answering 503 then.
- Network addresses as a loose key, the many-accounts problem, and publishing
  limits as a contract.
- A takeover by a stale replica giving extra tokens.
- The arithmetic for the bucket, window edge, split, a million keys and the
  quiz. The split example follows Amazon's point about uneven spread.

The research notes for this page are kept in the project repository.
