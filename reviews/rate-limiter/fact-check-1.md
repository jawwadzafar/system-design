# Fact check, round 1: rate-limiter (step 66)

**Verdict: FAIL**

Checked 2026-12-26 against `content/cases/rate-limiter.md` and both SVGs.
Sources were fetched again (all 13 external links answered 200; robots files
of the hosts allow these paths). Tests were re-run with the page's script on
Redis 7.4.12 in a throwaway container, removed afterwards.

Count: 62 claims. Supported 36, supported with a wording fix 12, not
supported 3, could not verify 1, own inference (holds, labelled) 10.

## Must fix

1. **Memory (claim 24). "About 42 megabytes" is too low.** `MEMORY USAGE`
   does give 104 bytes for a short key (96 to 128 for key names of 1 to 34
   characters), but it is not the whole cost of a key that expires. Writing
   400,000 such buckets raised `used_memory` by 59.6 MB, about 149 bytes each.
   Say about 60 MB for short names, and that longer names add to it.
2. **Refusal saving (claim 45). "About 500 calls instead of 10,000" does not
   hold.** It leaves out in-flight calls, which dominate. A simulation of the
   page's case (4 processes, rate 100, burst 200, 10,000 arrivals a second)
   gave about 600 calls a second at a 0.1 ms round trip, 1,500 at 1 ms, 2,500
   at 2 ms and 3,000 at 5 ms. The page's own test (2,000 to 2,300 calls, against
   about 850 by the same estimate) also shows about 2.5 times. Say 500 is the
   floor and give the figure at a stated round trip.
3. **"Never refuses a request the store would have allowed" (claim 42) is
   false as written.** The service sets a cost per request. A wait noted for a
   cost of 10 also blocks a cost of 1 that the store would allow sooner. Moving
   buckets to another primary (ten times the load) gives full buckets while old
   notes remain. State the condition (note the cost, and apply it only to
   requests costing at least as much) and drop notes on a map change too.
4. **Databricks latency (claim 32).** The source gives 99th percentile
   **network** latency of 10 to 20 ms in one cloud. The page drops "network",
   so the number has no subject and reads as the time of a limit check.
5. **Time limits against the Envoy README (claim 35).** The README says to keep
   the Redis I/O timeout well above the slowest normal reply (a few hundred ms
   to a couple of seconds), because a timeout fails every command in flight on
   that connection. The page sets 30 ms for Redis and then says to set read and
   write timeouts. Say the 30 ms is the call's deadline and the socket timeout
   is a separate, longer one.

## Claims

S = supported, W = supported with a wording fix, N = not supported,
CNV = could not verify, O = own inference.

| # | Claim (short) | Where | V | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The brief's inputs | Brief | O | Ledger lists them as ours | |
| 2 | Linked earlier steps exist | Before you start | S | All files present | |
| 3 | 429 with `Retry-After`; limit service design | Step 2 | O | Labelled | |
| 4 | Library is better with one language | Step 2 | O | Holds | |
| 5 | Envoy publishes a reference service, Redis-backed, rules in files | Step 2 | S | Envoy global rate limiting page; README | |
| 6 | "Check that how it counts meets your limits" | Step 2 | W | `src/limiter/cache_key.go`: counts per fixed time window; rule format has unit and requests_per_unit, no burst | Say it counts in fixed windows with no burst setting, so it cannot express this brief's burst |
| 7 | Both buckets take or neither | Step 3 | S | Script; re-run | |
| 8 | Read then write: 100 connections, 3,000 attempts, budget 50; 929 and 1,068 passed | Step 3 | S | Re-run passed 479 to 849. Same failure; exact counts depend on timing | |
| 9 | The script is one step and behaves as described (argument layout, cost over burst, longest wait, ms) | Step 3 | S | Read and run | |
| 10 | 3,000 concurrent checks: exactly 50 passed, account kept 50 | Step 3 | S | Re-run: 50 passed, 50.00007 left | |
| 11 | Do not retry a check | Step 3 | O | Holds | |
| 12 | 20,000 calls a second; 40,000 bucket updates | Step 4 | S | Arithmetic | |
| 13 | Redis 7.4; script loads, one or two buckets | Step 4 | S | 7.4.12 ran it | |
| 14 | 64,000 to 74,000 (two buckets), 93,000 to 115,000 (one) | Step 4 | CNV | Not reproduced exactly: I got 93,000 to 107,000 and 139,000 to 147,000 on a shared 24-thread machine. Page's figures are lower, so safe, and labelled with conditions | None required |
| 15 | 20,000 is 27% to 31% of that | Step 4 | S | 20/74, 20/64 | |
| 16 | Idle expiry 2, 4, 10 s | Step 4 | S | Burst over rate | |
| 17 | At worst 400,000 buckets | Step 4 | S | 20,000 x 2 x 10, an upper bound | |
| 24 | 104 bytes, about 42 MB | Step 4 | N | See must-fix 1 | |
| 18 | One primary, one replica, no splitting | Step 4 | O | Holds | |
| 19 | 200 requests a second per server | Step 4 | S | 20,000/100 | |
| 20 | Table: 20k/40k; 40k/40k; 1,000/up to 40k; 0/0 | Step 4 | S | Arithmetic | |
| 21 | Call per limit: 40,000 of 93,000 or more, larger share | Step 4 | S | 35% to 43% against 27% to 31% | |
| 22 | 1,000 reports, 20 requests each; 1,000 requests in 100 ms at 10,000 a second; split gives about 2 | Step 4 | S | Arithmetic | |
| 23 | Databricks moved to batched reports, accepts overshoot, no remote call on request path | Step 4 | S | "Batch-reporting" passage; overlimit tolerated by its backends | |
| 25 | Rule format; account rule on every route; server-set cost | Step 5 | O | Holds | |
| 26 | Envoy's service has a richer form: nested matches, shadow mode | Step 5 | W | README: nested descriptors, `shadow_mode`; no burst | "Nested matches and a shadow mode", not "richer" |
| 27 | Validation, last good file, shadow, share of accounts, switch, alert | Step 5 | O | Labelled in part | |
| 28 | Smaller burst applies at next check; renamed rule starts full | Step 5 | S | `math.min(burst, ...)`; key naming assumed | |
| 29 | 50 ms and 30 ms limits | Step 6 | O | Labelled. See claim 35 | |
| 30 | Circuit breaker | Step 6 | O | Holds | |
| 31 | Four processes up to 4 times; client backstop up to 1,000 a second, ten times | Step 6 | S | 100 x 10. The local burst multiplies too | |
| 32 | Databricks 99th percentile 10 to 20 ms in one cloud | Step 6 | W | "P99 network latency of 10ms-20ms in one of the cloud providers" | Add "network latency" |
| 33 | README: hung connections can stay blocked about 15 minutes on default Linux | Step 6 | S | "Redis failover and unresponsive Redis" | |
| 34 | README advises TCP user timeout, readiness check, no restart on Redis failure | Step 6 | S | Same section | |
| 35 | Set a read and write timeout (beside a 30 ms Redis limit) | Step 6 | W | README: I/O timeout well above the slowest normal reply | See must-fix 5 |
| 36 | With one shared store a readiness check can remove every process | Step 6 | W | Not in README, which speaks of the rest serving on | Mark as our inference |
| 37 | Commands already sent still run and count | Step 6 | S | "Request Deadlines": handed to Redis, always executed and counted | |
| 38 | Paused Redis: call timed out at 50 ms, token taken on resume | Step 6 | S | Re-run: timed out, 99 to 98 | |
| 39 | Redis Cluster replication asynchronous; acknowledged writes can be lost | Step 6 | S | Specification, write safety; "we assume" is labelled | |
| 40 | Script uses the store's clock; monotonic clock for timeouts | Step 7 | S | Script | |
| 41 | 30 s ahead: full again. 30 s behind: one refusal, 100 ms, time stored | Step 7 | S | Re-run: {0,0} with 49 left; {1,100} then allowed. Skip-the-write reasoning holds | |
| 42 | Remembering refusals never refuses what the store would allow | Step 8 | N | See must-fix 3 | |
| 43 | Key the note by the refusing bucket; drop on rule change or takeover | Step 8 | O | Holds; add map change. Counted under claim 42 | |
| 44 | Envoy's service caches keys over limit | Step 8 | W | README "Local Cache": optional, off when size is 0 | "can cache" |
| 45 | Token back in 10 ms; about 500 calls instead of 10,000 | Step 8 | N | See must-fix 2 | |
| 46 | Test: two runs of about 56,000 requests, 2,000 to 2,300 calls, 249 passed, 250 allowed | Step 8 | W | Re-run: 249 passed every time. Calls ranged 850 to 5,700 with concurrency and pacing | State the concurrency and delay used, or say calls depend on them |
| 47 | Envoy documents a local bucket in front | Step 8 | S | Global rate limiting page | |
| 48 | Whole design drawing, caption, alt text | Drawing | W | Box says "holds rules, no counts", but step 6 counts locally and step 8 keeps notes. Alt text mentions refusing from memory, which the drawing lacks | "no shared counts"; align alt text |
| 49 | One-check drawing and alt text | Drawing | S | Matches steps 6 and 8 | |
| 50 | "Code and rules on every request's path can stop everything" | Incidents | W | Copilot only; Transloadit 2.7% of customers | "can refuse or stop large shares of traffic" |
| 51 | GitHub, 15 Sep 2025: partial flag, invalid configuration, every request to Copilot, about 25 minutes | Incidents | W | Report: limited 100% of requests at "a" global rate limiter; Copilot degraded for the majority of features; 25 minutes | "limited 100% of requests, and most Copilot features were degraded" |
| 52 | Google, 12 Jun 2025: blank fields, replicated in seconds, crashed the check; fail open and staged rollout promised | Incidents | S | Incident report. "Not a classic limiter" is fair | |
| 53 | Cloudflare, June 2024: new defence rule, unforeseen use, self-calling function, endless loop | Incidents | S | Root cause passages | |
| 54 | Transloadit 2015: one change, 2.7% of customers, two hours, alarm at two or more | Incidents | S | Whole post | |
| 55 | 10x: seven primaries at 32,000 each | Going deeper | S | 200,000/32,000 = 6.25 | |
| 56 | Choose primary by account hash; Cluster uses hash slots by name; map change gives extra allowance, not wrong refusals | Going deeper | W | Specification (hash tags). With remembered refusals there can be a short wrong refusal | See must-fix 3 |
| 57 | Netflix engineers: per-caller cap and total-load shedding differ | Going deeper | S | InfoQ transcript | |
| 58 | 100x: over 60 primaries; Databricks in-memory key owners | Going deeper | S | 62.5; Databricks Dicer passage | |
| 59 | Grab: publish to a log, receive decisions, read local memory, lag up to 200 ms | Going deeper | W | Post of 10 Aug 2018; the 200 ms is from "Internal benchmarks" | Add "in its internal benchmarks, 2018" |
| 60 | Envoy assigns shares; Doorman leases to cooperating clients; 2007 UCSD finding | Going deeper | S | Quota filter page; Doorman design; paper introduction | |
| 61 | Check yourself 2 and 3 | Check yourself | S | 2 + 2 in an hour; burst 1, 1 an hour gives at most 2 | |
| 62 | Read or watch descriptions; reading times labelled ours; no talk watched | End | S | Links open | |

## Ledger findings

- Access levels match the research logs. No row rests on model memory or a
  secondary summary, and no talk is implied to have been watched.
- Our tests are reported as evidence, but no harness, settings or output is
  recorded in `research/rate-limiter/`. Add them, including concurrency and
  delay for claim 46.
- Add to "our own reasoning": the readiness inference (claim 36).
- I read the README's deadline, TCP and failover sections in full, and opened
  `src/limiter/cache_key.go` (not in the ledger; add it if claim 6 is fixed).
- `written-sources.md` says the Grab post's date is not on the page. It is:
  10 Aug 2018.

## Links

All external links resolve and match their descriptions (GitHub's redirects to
`blog.github.com`). All internal links point to existing files.
`scripts/check-content.py rate-limiter` reports no errors.

## Not checked

- Exact test counts and benchmark rates from the writer's runs (no record).
- Test hardware claims (benchmark tool beside Redis, no replica).
- Diagrams and figures inside sources. Drawings here were viewed in light mode
  only.
