---
title: "A rate limiter"
slug: rate-limiter
type: case-study
stage: case-studies
learned:
  - "Design a shared limit service that checks all of one request's limits in a single atomic step."
  - "Size the shared store, and compare designs by their store calls, updates and overshoot."
  - "State what happens when the store, the limit service or a rule change fails."
summary: "Design a rate limiter that several services share: where the check runs, atomic counting, sizing, rules, store failure, clocks, hot keys and growth."
minutes: 21
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/rate-limiter/fact-check-3.md
comprehension: pass       # round 1, 2026-12-26, reviews/rate-limiter/comprehension-1.md
last_reviewed: 2026-12-26
---

# A rate limiter

## The brief

Design a rate limiter that six services share. Their teams use three languages
and want limits changed in one place, without redeploying. Together they run
100 server processes and peak at 20,000 requests a second.

Each account gets 100 requests a second, burst 200. On top of that, each
account gets 5 a second, burst 20, on report routes, and 1 a second, burst
10, on a route that sends paid text messages. A runaway client may send 10,000 a second.

The check may hold a request at most 50 milliseconds. Nothing is billed from
these counts.

## Before you start

It leans on these earlier steps:

- [How do you limit what one caller can do?](../decisions/rate-limiting.md)
  Token buckets, keys, 429 and the choice to fail open or closed. This case
  applies them and does not repeat them.
- [How big is it? Estimating load](../decisions/estimate-load.md)
- [How do copies of data stay in step?](../blocks/replication.md)
- [How is data split across machines?](../blocks/partitioning.md)
- [How should a call fail?](../decisions/timeouts-and-retries.md)
- [What do you do about one very hot key?](../decisions/hot-keys.md)
- [What do you do when you are overloaded?](../decisions/overload.md)

## Your turn

Take 45 minutes and paper, before opening anything.

1. What would you assume that the brief does not say?
2. Where does the check run? What is the smallest thing that meets the brief?
3. A request on a report route falls under two limits. What exactly happens in
   the store, with 100 requests for one account arriving together?
4. How much work does the store do each second, and how much memory does it
   need? Work out the same for one other design.
5. How is a limit written down, and how does a change reach production without
   breaking everyone?
6. The store stops answering. Then the limiter itself does. What happens?
7. Server clocks disagree, or the store's clock jumps. What changes?
8. The runaway client starts. What does it cost you?
9. Traffic grows ten times. What changes first?

## A worked answer

One reasonable design, not the only one. Decide each step before opening it.

### Step 1: fix the promises

Decide how exact the limits must be, and what may go wrong briefly.

<details>
<summary>Assumptions to add before designing</summary>

- **The limits protect capacity.** A short overshoot after a failure is
  acceptable for most of them. Billing would need a different design.
- **The text message limit guards money.** When nothing can be counted, that
  route refuses. It is a rate, not a budget: 1 a second still allows 86,400 a
  day per account, so add a daily cap if money is the worry.
- **The account is already known.** Sign-in runs first. Limits for unknown
  callers are on the
  [decision page](../decisions/rate-limiting.md).
- **A limiter fault must not stop the six services.**
- **All six run in one region,** a group of data centres close together.
- **Only rate limits.** A limit on requests in progress is left out.

</details>

### Step 2: place the check

Decide what code runs where, and where the counts live.

<details>
<summary>Our answer on where the check runs</summary>

A small **limit service**: a few identical processes that hold no counts of
their own. Each server calls it once per request, naming the account and the
route. It looks up the rules, asks one shared Redis (an in-memory data store),
and answers: allow, or refuse with a wait and the rule's name. The server turns
a refusal into a 429 with `Retry-After`.

A thin client in each language makes the call and handles silence. Start with
four service processes, spread over machines, and load-test them.

**Why not only a library?** With one language, a shared library that calls
Redis itself is smaller and saves a network trip. It is the better answer
then. Here it means three copies of the rule loading, shard choice and failure
handling, so we pay the extra trip.

**Or run one already written.** The Envoy proxy project publishes a
reference rate limit service backed by Redis, with rules in configuration
files. It counts in fixed windows of time and has no burst setting, so it
cannot express this brief's bursts. The rest of this case shows what a limit
service has to get right.

</details>

### Step 3: check the limits

Decide what the store does for one check, and what stops two requests taking
the last token.

<details>
<summary>Our answer on atomicity</summary>

Each account has one token bucket per limit that applies. A report request
takes from two: the account's and the route's. **Both take, or neither does.**
Otherwise a refused report call would still spend the account's budget.

Separate read and write calls cannot do this. In our test, 100 connections made
3,000 attempts at a budget of 50 by reading a count and then writing it. In two
runs, 929 and 1,068 got through. So the whole check is one script, which Redis runs as one
step.

To read it:

- A **key** names one bucket: the account and the rule, such as `42:reports`.
  `KEYS` lists the keys this request needs; `ARGV` holds the numbers sent with
  them.
- **Cost** is the tokens this request takes. The service sets it. This brief
  counts requests, so we would set 1.
- The first loop reads each bucket (`HMGET`), adds what refilled since it was
  last written, up to the burst, and notes the longest wait if any is short.
- The second loop takes the cost only if no bucket was short. It writes every
  bucket (`HSET`) and sets it to be deleted once it would be full (`PEXPIRE`).
- `TIME` is the store's clock, and `ipairs` steps through a list.

```lua
-- KEYS: one account's buckets
-- ARGV: cost, then rate and burst
--       for each bucket
local cost = tonumber(ARGV[1])
local t = redis.call('TIME')
local now = t[1] + t[2] / 1000000
local left, worst, wait = {}, 0, 0

for i, key in ipairs(KEYS) do
  local rate = tonumber(ARGV[2 * i])
  local burst = tonumber(ARGV[2*i + 1])
  if cost > burst then
    return {i, -1}
  end
  local s = redis.call('HMGET', key,
                       'tokens', 'at')
  local at = tonumber(s[2]) or now
  local idle = math.max(0, now - at)
  local had = tonumber(s[1]) or burst
  left[i] = math.min(burst,
                     had + idle * rate)
  local need = math.ceil(
    (cost - left[i]) / rate * 1000)
  if need > wait then
    worst, wait = i, need
  end
end

for i, key in ipairs(KEYS) do
  if worst == 0 then
    left[i] = left[i] - cost
  end
  redis.call('HSET', key,
    'tokens', left[i],
    'at', string.format('%.6f', now))
  local full =
    ARGV[2*i + 1] / ARGV[2*i]
  redis.call('PEXPIRE', key,
    math.ceil(full * 1000))
end
return {worst, wait}
```

`{0, 0}` means allow. Otherwise it names the bucket with the longest wait, in
milliseconds. A wait of -1 means the cost can never fit: report an error. The
service rounds the wait up to whole seconds for `Retry-After`.

In our test, 3,000 concurrent checks met an account bucket of 100 and a route
bucket of 50, both refilling very slowly. Exactly 50 passed, and the account
bucket kept 50.

**Do not retry a check.** The first call may already have taken the tokens.

</details>

### Step 4: size the store

Count the store's work and memory at the peak, then compare another design on
the same numbers.

<details>
<summary>The load, the memory and the alternatives</summary>

**Calls.** One script per request: 20,000 a second at peak. The runaway
client's traffic is assumed to be inside that peak.

**Bucket updates.** Suppose every request falls under two limits, the worst
case: 20,000 × 2 = 40,000 a second.

**What one Redis did in our test.** Redis 7.4 in a container on a 24-thread
machine, the benchmark tool beside it, 50 and 200 connections, no saving to
disk and no replica:

- the script on two buckets: 64,000 to 74,000 calls a second;
- on one bucket: 93,000 to 115,000.

So 20,000 two-bucket calls are about 27% to 31% of what it managed. Your
hardware, network and replica will change this: measure it.

**Memory.** A bucket is deleted once it would be full again: after 2 seconds
for the account rule (200 ÷ 100), 4 for reports, 10 for messages. At worst
every request in 10 seconds touches two new buckets: 20,000 × 2 × 10 = 400,000.
Writing 400,000 of ours with short names grew Redis's used memory by about 150
bytes each, so about 60 megabytes. Longer names add to it. A rule that takes
an hour to refill would multiply this.

**So: one primary and one replica.** The **primary** takes the writes; the
replica is a copy ready to take over. No splitting.

**The same peak, other designs.** The 100 server processes get 200 requests a
second each if spread evenly.

| Design | Calls; updates a second | Cost |
|---|---|---|
| Ours | 20,000; 40,000 | A trip each time |
| A call per limit | 40,000; 40,000 | Not atomic |
| Batch every 100 ms | 1,000; up to 40,000 | Exactness |
| Split the limit by 100 | 0; 0 | Uneven use |

**A call per limit** would use 40,000 of the 93,000 or more one-bucket calls,
a larger share than ours, and can spend one bucket while another refuses.

**Counting in batches.** In the version we compare, each server allows requests
on its own and, every 100 milliseconds, sends the store one batch of what each
bucket used. The reply says which buckets are empty, and the server refuses
those.

100 servers × 10 batches = 1,000 calls a second. Each batch covers 20 requests,
so up to 40 bucket entries: calls fall, but updates fall only when the same
bucket repeats. Until a server hears back, it allows what it should refuse. At 10,000 a second, 100 milliseconds is about 1,000 requests
against a limit of 100 a second. Databricks, a data company, moved this way and
accepts some overshoot, to keep remote calls off the request path. It wins when
the store call is the problem.

**Splitting the limit.** 100 ÷ 100 servers is 1 request a second each. A client
using two connections would get about 2.

</details>

### Step 5: write the rules

Decide how a limit is expressed, and how a change is made safe.

<details>
<summary>Our answer on rules and rollout</summary>

One file, kept in version control:

```yaml
- name: account
  routes: ["/*"]      # every route
  rate: 100           # tokens a second
  burst: 200
  if_uncounted: allow
  mode: enforce
  accounts: 100%
- name: reports
  routes: ["/reports/*"]
  rate: 5
  burst: 20
  if_uncounted: allow  # or deny
  mode: enforce        # or shadow, off
  accounts: 100%       # share who get it
  # changing a live rule by share also
  # needs old_rate and old_burst
```

`rate` is always per second, so 2 an hour is written as 2 ÷ 3,600, about
0.00056. The service sets each request's cost, never the caller. Envoy's reference service has nested matches and a shadow
mode.

**A change is a deploy.** A bad rule reaches every request of six services.

- **Validate** before publishing: no blank fields, rate above zero, burst at
  least one, refill time within a set maximum.
- **A process that reads a bad file keeps the last good one** and alerts.
- **Shadow mode first.** A separate call counts in its own buckets and logs
  what it would refuse. It never affects the real answer. On every request it
  would double the calls, to 40,000, about 60% of our lower two-bucket figure.
- **Then a share of accounts,** for a new rule, once every process has the
  file. Choose by account, so that each one is consistently in or out. To
  change a rule that is already on, keep the old values in the file, as
  `old_rate` and `old_burst`, for the accounts outside the share. `accounts` alone would leave them with no limit.
  Keep the rule's name, so buckets carry over.
  See [safe deploys](../decisions/safe-deploys.md).
- **Keep a switch** that turns a rule, or all of limiting, off.
- **Alert** on the share of requests refused, per rule.

**How it arrives.** Publishing the file deploys the file, not the six
services. Our suggestion: the deploy copies it to the limit service's machines,
and each process checks every few seconds for a change and reloads it. Each
client, on a similar timer, fetches the routes
and, for each rule on them, including the account rule, its rate, burst and
`if_uncounted` from the service, and keeps the last copy. A client with no copy
yet uses defaults shipped with it, which refuse the text message route.

Our choice, to keep the client simple: the copy holds only rules in `enforce`
mode with `accounts` at 100%. A rule that is `off`, in `shadow` or on a share of
accounts is left out, so the client neither limits nor refuses for it. Turning
all of limiting off empties the copy at the next fetch.

A smaller burst applies at a bucket's next check, because the script caps the
balance. Renaming a rule makes new keys, so everyone starts full.

</details>

### Step 6: survive silence

Decide what happens when the store does not answer, when the service does not,
and after a takeover.

<details>
<summary>Our answer on failure</summary>

**Time limits.** The server gives the service 50 milliseconds; the service
waits 30 for each Redis call, so it can still answer. Tune both to your
measured network. Databricks reported a 99th percentile (99 in 100 are faster)
network latency of 10 to 20 milliseconds in one cloud.

**Stop asking.** After several timeouts in a row, skip the store for a second,
then try one call (a **circuit breaker**). Otherwise every request waits the
full 30 milliseconds.

**Store silent, or answering with an error** such as out of memory. Treat both
as no answer, and count both towards the breaker. **If any rule on the request
says `deny`,** the service answers "cannot count" and the server sends 503. The
text message route is such a case, although the account rule says `allow`. If
all say `allow`, each service process counts in its own memory with the same
rules. Four processes can then pass up to four times the limit.

**Service silent.** The client uses its copy of each route's `if_uncounted`,
and again any `deny` refuses. Otherwise it keeps a tenth of each rule in
that copy per server, with a burst of at least 1, since less would refuse
everything. For the
account rule, 100 servers × 10 = up to 1,000 a second per account. That is ten
times the limit, so [load shedding](../decisions/overload.md) is the real
protection. An account that reaches only a few servers gets only those few
tenths.

Why a tenth? It is our compromise. A hundredth would hold 100 busy servers to
the limit, but an account that reaches only a few of them would get almost
nothing. Choose the share from your server count and how traffic spreads.

**Connections that hang.** The README of Envoy's service warns that a Redis
which stops answering without closing connections can leave them blocked for
about 15 minutes on default Linux settings.

Our inference: the 30 milliseconds frees the waiting check, not the connection.
Later checks sent on that connection can time out too, and count as silence.

So set a timeout on the connection
itself, separate from the 30 milliseconds and much longer: the README says well
above the slowest normal reply, a few hundred milliseconds to a couple of
seconds, because a timeout fails every command waiting on that connection. It
also advises a TCP user timeout (a cap on how long sent data may go
unacknowledged), a readiness check, and no restarting of the service because
Redis is down.

Our inference: with one shared store, a readiness check that
depends on Redis can remove every process at once, leaving callers on their own
backstops.

**Slow is not stopped.** The same README says commands already sent still run
and count. In our test, a call to a paused Redis timed out after 50
milliseconds, and its token was taken once Redis resumed.

**Takeover.** A primary and a replica do not swap by themselves. Use Redis
Sentinel (Redis's own failover watcher) or a managed service that promotes the
replica, and a client that finds the new primary. Run at least three Sentinels, on separate
machines: one alone is a single point of failure. A failover needs a majority of the
Sentinels, so with two, losing a machine that runs one leaves no majority.
Until the takeover finishes there is no store, and the rules above apply. Redis Cluster's specification says replication is asynchronous,
and acknowledged writes can be lost around failover. We assume the same for our
pair. Automatic failover is acceptable here: the cost is some extra allowance.
A Redis that restarts empty gives every caller one full burst.

</details>

### Step 7: time

Decide whose clock measures the refill, and what a jump does.

<details>
<summary>Our answer on time</summary>

Server and service clocks never enter a bucket. The script reads the **store's**
clock, so all callers of a bucket share one. Timeouts and breakers measure
durations, with a clock that does not jump (a **monotonic** clock).

The store's clock can still differ after a takeover
([time and order](../blocks/time-and-order.md)). We set a bucket's stored time
by hand to copy that, with a rate of 10 and a burst of 50:

- **New clock 30 seconds ahead:** an empty bucket was full again. A jump gives
  at most one burst per bucket.
- **New clock 30 seconds behind:** one refusal, with a wait of 100
  milliseconds. The script stored the new time, so refill resumed at once. No
  caller was locked out for 30 seconds.

That second result depends on writing on refusals too. Skip that write, and an
empty bucket stays empty until the clock catches up.

</details>

### Step 8: the runaway client

Decide what 10,000 requests a second from one account cost you.

<details>
<summary>Our answer on the hot key</summary>

All of that account's buckets are on one store. At this size it can take the
calls: they are inside the 20,000. But a runaway client does not respect your
estimate.

**Remember refusals.** When the script refuses, the service notes the refusing
bucket, the cost and the time the wait ends, counted from the reply.
Until then it refuses from memory
any request on that bucket that costs at least as much. A cheaper one goes to
the store. With the rule and the store unchanged, this refuses nothing the
store would have allowed, apart from at most the time the reply took to arrive: other callers can only lower a bucket, and only time
refills it.

- Key the note by the **refusing** bucket. A refusal by the report bucket must
  not block the account's other routes.
- Drop notes when a rule changes, the store takes over, the map of accounts
  to stores changes, or someone clears a bucket by hand.
- Envoy's reference service can also cache keys that are over limit.

**What it saves.** At 100 a second a token is back within 10 milliseconds, so
a refusal keeps a process quiet for at most that long. With no requests in
flight, each of four processes would then send at most about 100 refused calls a
second, and with the 100 admitted that is about 500 calls a second
instead of 10,000. Treat 500 as the floor. While a refusal is on its way back,
the process forwards everything else that arrives.

We ran the brief's case (limit 100, burst 200) with four simulated processes,
each with up to 50 store connections, 10,000 arrivals a second in all for 3
seconds, and a delay added to each store call:

| Added delay | Store calls a second |
|---|---|
| None | about 1,200 |
| 1 ms | about 2,400 |
| 5 ms | 3,200 to 3,400 |
| 10 ms | 3,500 to 3,800 |

Each run passed 499 to 501 requests; burst plus rate × time allows 500. So
expect a few thousand calls, still well under 10,000. Your numbers depend on
the round trip and on concurrency.

The service still receives every request. A flood far above plan needs
[load shedding](../decisions/overload.md), or a local bucket in front, which
Envoy documents.

</details>

### The whole design

Draw it first.

<details>
<summary>The drawing of the whole design</summary>

![From top to bottom: 100 server processes call one of four limit service processes, waiting at most 50 milliseconds. The service holds no shared counts; it keeps the rules, read from a versioned file, and notes of refusals. It runs one script on the Redis primary, waiting at most 30 milliseconds. A replica can be promoted to take over.](../assets/rate-limiter/whole-design.svg)

*Figure: the parts, derived from the steps above.*

![One check, top to bottom. If a remembered refusal covers this cost, refuse from memory. Otherwise run the script on the store: it answers allow or refuse. If the store gives no answer or an error, the request's rules decide: if any says deny, answer 503; if all say allow, count locally.](../assets/rate-limiter/one-check.svg)

*Figure: what the limit service does with one check.*

</details>

## Where designs go wrong

<details>
<summary>Mistakes, and incidents in limiters and their rules</summary>

In the exercise:

- **Checking limits one at a time,** so a refused request still spends a budget.
- **Splitting the store before measuring it.**
- **Deciding what to do without the store, and forgetting the service itself.**

In production, the code and rules on every request's path can refuse or stop
large shares of traffic:

- **Bad rule state.** GitHub reported that on 15 September 2025 a partly
  deployed feature flag left its global rate limiter's configuration invalid.
  The limiter limited 100% of requests, and most Copilot features were
  degraded, for about 25 minutes.
- **Bad rule data.** Google reported that on 12 June 2025 a policy change with
  blank fields replicated worldwide within seconds and crashed the quota and
  policy check of its API management layer. That is not a classic rate limiter,
  but it is on the same path. Among its promises: fail open, and roll out
  replicated data in stages.
- **An unforeseen rule.** Cloudflare reported that in June 2024 a new defence
  rule used its rate limiter in a way nobody had expected. A function ended up
  calling itself, and a process that met the triggering request looped forever.
- **A small code change.** The company Transloadit wrote in 2015 that one
  change made its limiter refuse 2.7% of customers for two hours. Among
  the fixes: an alarm when two or more customers are limited at once.

*Defence:* step 5 for rules. Release the service's own code in stages too, and
make an error inside it lead to the rule's `if_uncounted`, not to a crash.

</details>

## Going deeper

### At ten times the load

<details>
<summary>What gives way first</summary>

200,000 requests a second means 200,000 script calls, above what one Redis did
in our test. To stay under half of the lower figure, 32,000 each, take 200,000
÷ 32,000 = 6.25, so **seven primaries**, each with a replica.

Choose the primary by a hash of the account, so that all of one request's
buckets stay together, as one script needs. The service can do this itself.
Redis Cluster instead places keys in hash slots by name, so one account's two
keys can land on different primaries. Before using it for this script, make
sure they share a slot. We have not designed that here; the cluster
specification in Sources covers slots.

Changing the number of primaries moves accounts, which start with full buckets.
While processes disagree about the map, an account can have two buckets. Both
are extra allowance. Drop remembered refusals when the map changes, or an old
note can wrongly refuse against a new, full bucket.

The client backstops also grow with the server count: 1,000 servers keeping a
tenth each could pass 100 times the limit.

A limit across **all** accounts would be one key hit by every request. Do not
add it here; let servers shed load instead. Netflix engineers made the related
point that a per-caller cap and shedding on total load do different jobs.

</details>

### At a hundred times

<details>
<summary>When the trip itself goes</summary>

Two million calls a second by the same rule is over 60 primaries. Now a
different design is worth its errors:

- **Count in batches,** as above. Databricks also replaced its single Redis
  with servers that each own some keys and count in memory.
- **Decide centrally, later.** Engineers at the company Grab described
  clients publishing usage to a log and receiving decisions, so the check reads
  local memory. In its internal benchmarks, published in 2018, decisions
  lagged up to 200 milliseconds.
- **Lease shares.** Envoy's quota design gives each proxy an assigned share.
  Doorman, published under YouTube's GitHub account, leases capacity to
  cooperating clients.

A 2007 paper from the University of California, San Diego, observed that a
limiter spread over sites cannot be both perfectly accurate and quick to react,
because news between them takes time.

</details>

### What a senior colleague would push on

<details>
<summary>The objection and our reply</summary>

**"Your limiter is a new way for six services to fail."** Yes. That is why the
client has its own time limit, backstop and per-route answer. If only one
service needs limits, keep them inside it and build none of this.

**"Why not delete Redis and give each account to one service process?"** That
saves a trip, and Databricks did a form of it. It needs a system that assigns
keys to processes and moves them. At 20,000 a second we would not build it.

</details>

## Check yourself

**1. Why is a request's whole set of limits checked in one script?**

<details>
<summary>Answer</summary>

So that no other request runs between reading and taking, and so that all
buckets take or none does. Separate calls let two requests read the same last
token, or spend the account's budget on a request the route refused.

</details>

**2. A team adds a limit of 2 password reset emails an hour per account, to
stop abuse. What changes?**

<details>
<summary>Answer</summary>

A rate of 2 an hour and a burst of 2 is a bucket that takes an hour to refill.
The idle expiry grows to match, so check memory and the validation maximum.
Losing the bucket grants a fresh burst, so decide `if_uncounted`: probably
`deny`. This bucket can allow up to 4 in one hour (2 + 2). If the promise is
at most 2 in any hour, use a burst of 1 and a rate of 1 an hour.

</details>

**3. After a store takeover, one caller got a few hundred requests through in
a second. Is that a bug?**

<details>
<summary>Answer</summary>

Perhaps not. The new primary may lack recent takes, or its clock may be ahead.
Each of those two can grant at most about one extra burst per bucket, here 200. Notes of refusals should have been
dropped. If it lasts, or far exceeds a burst plus the rate, check whether
service processes are using two different primaries, or are on their local
backstops.

</details>

## Read or watch next

- Databricks,
  [High performance ratelimiting](https://www.databricks.com/blog/high-performance-ratelimiting-databricks),
  10 minutes: a redesign and its trade-offs.
- [Envoy ratelimit README](https://raw.githubusercontent.com/envoyproxy/ratelimit/main/README.md),
  15 minutes to skim: a real rule format and failure settings.
- Grab,
  [the Quotas service](https://engineering.grab.com/quotas-service),
  10 minutes: decisions made off the request path.
- Transloadit,
  [a limiter outage](https://transloadit.com/blog/2015/11/ratelimiter-outage-post-mortem/),
  3 minutes: how a small change refuses real customers.

Reading times are our estimates.

## Sources

We did not watch or listen to any talk.

| Source | Access | Used for |
|---|---|---|
| [Envoy ratelimit README](https://raw.githubusercontent.com/envoyproxy/ratelimit/main/README.md), read 2026-12-26 | partial read | Reference service; rules and shadow mode; over-limit cache; hung connections, timeouts, probes; Sentinel support; sent commands still count |
| Envoy ratelimit, [cache_key.go](https://github.com/envoyproxy/ratelimit/blob/main/src/limiter/cache_key.go), checked in review 2026-12-26 | partial read | Counting in fixed time windows |
| Envoy, [Global rate limiting](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting) | full text read | Reference service; quota design; local bucket in front |
| Envoy, [Rate Limit Quota filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_quota_filter) | partial read | Assigned shares |
| Databricks, [High performance ratelimiting](https://www.databricks.com/blog/high-performance-ratelimiting-databricks) | full text read | Batched reports and overshoot; key owners; network latency |
| Grab, [Quotas service](https://engineering.grab.com/quotas-service) | full text read | Decisions pushed back; lag |
| Visser and Szopa, [Doorman design](https://raw.githubusercontent.com/youtube/doorman/master/doc/design.md) | partial read | Leased capacity |
| Raghavan and others, [Cloud Control with Distributed Rate Limiting](https://cseweb.ucsd.edu/~snoeren/papers/drl-sigcomm07.pdf), 2007 | partial read | Accuracy against responsiveness |
| [Redis Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/), checked in review 2026-12-26 | partial read | Deployment count, quorum and majority; asynchronous replication |
| [Redis cluster specification](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/) | partial read | Hash slots; lost writes around failover |
| Netflix engineers, [Service-level prioritised load shedding](https://www.infoq.com/presentations/service-level-prioritized-load-shedding/), InfoQ | partial read | Per-caller caps and shedding |
| [GitHub availability report, September 2025](https://github.blog/news-insights/company-news/github-availability-report-september-2025/) | full text read | Limiter configuration incident |
| [Google Cloud incident report, 12 June 2025](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | partial read | Policy data incident |
| [Cloudflare incident, 20 June 2024](https://blog.cloudflare.com/cloudflare-incident-on-june-20-2024) | partial read | Rule loop |
| [Transloadit, limiter outage](https://transloadit.com/blog/2015/11/ratelimiter-outage-post-mortem/), 2015 | full text read | False refusals; alarm |

**Our own reasoning, not taken from a source:** the brief and its inputs; every
calculation; our tests and their results; the script; the choice of a service
over a library; the time limits, breaker and backstops; remembering refusals by
bucket, cost and end time; the clock analysis; rule validation, rollout by
account, file delivery and the last good file; treating store errors as silence;
"any deny refuses"; the readiness check inference; the shard count; and the
check yourself cases.
