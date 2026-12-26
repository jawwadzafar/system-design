**Verdict: FAIL**

# Staff review 2: A metrics pipeline (confirming fixes)

All five errors from review 1 are fixed. One of the new rules brings in one new
error, with a one-line fix. Checked with `promtool test rules`
(`prom/prometheus:v3.5.0`, container removed). I did not rerun `run_config.sh`
or `run_memory.sh`; their results are taken from the recorded runs. The redrawn
picture was checked from its source, not rendered.

## Review 1 errors

| Error | Now |
|---|---|
| E1 gauge spike, no count | Fixed: `max_over_time` inside `max`, a count is kept, sizing is a floor and a ceiling. See N1 for the sum |
| E2 per-read cap taken as a bound | Fixed: "Watch the number of series held" |
| E3 pager untested, unplaced | Fixed in design and picture. See gap 1 |
| E4 missing job time | Fixed: `absent` |
| E5 blocked queue | Fixed: "collection goes on" |

## New error

### N1. The stored gauge sum doubles when instances are replaced (step 5)

"the sum of each instance's average". `avg_over_time` averages only the samples
a series has, so an instance present for part of the window counts in full,
and so does its replacement.

Test: one instance using 10, replaced by another using 10 half way through the
window. `sum by (service) (avg_over_time(mem[5m]))` recorded **20**, and the
count recorded 2. `avg_over_time((sum by (service) (mem))[5m:15s])` recorded
**10**.

Scenario: the page's own full redeploy renames every instance. Every 400-day
graph of memory or queue depth for the service shows a step of up to double in
that window, and someone reads it as a leak or a surge. The average (sum ÷
count) stays right, which hides it.

Smallest fix: say the gauge keeps "the average over the 5 minutes of the
service's sum (a subquery, `avg_over_time((sum by (service) (g))[5m:15s])`)".
For the average, keep the count the same way
(`avg_over_time((count by (service) (up == 1))[5m:15s])`) so the pair still
divides correctly, and change "sum of averages" in the last paragraph of step 5
to "average sum ÷ average count".

## Review 1 gaps

| Gap | Now |
|---|---|
| 1 missed read at a window edge | Fixed |
| 2 lost disk | Fixed |
| 3 remote write filter | Fixed |
| 4 full disk blinds alerts, disk unread | Fixed |
| 5 memory test length | Fixed |
| 6 one whole service vanishes | Fixed |
| 7 failed-read threshold | Fixed ("a share of a service") |

## New gap

1. **The pass-on assumption, and the missing sender** (step 8, picture). Two
   things a reader will hit.
   - Paging services usually merge repeats of an open alert into it. I found no
     documentation that one passes **every** repeat to an outside address, and
     did not establish that none does. If only the first beat is passed on, the
     watcher pages a few minutes later and keeps paging: loud, not silent, but
     the design as drawn cannot be built with that service. "Name them apart"
     does not help, since each heartbeat repeats itself.
   - Prometheus does not send to a paging service itself; it sends to an
     Alertmanager, which the page never names. "Sent every minute" is that
     component's repeat setting (`repeat_interval`, 4 hours by default), not
     the rule's. Left at the default, the watcher hears a beat every 4 hours.

   Smallest fix, no new source needed: "whatever delivers your alerts must be
   set to repeat the heartbeat every minute. If your paging service will not
   pass every repeat on, send the heartbeats from that sender straight to the
   watcher, and test the paging service with a scheduled test page."

## Changed config and sizing

- The sizing is consistent: 6-12 GB floor, 12-23 GB ceiling, table 92-196 GB.
- The `absent` rules, the `service:.*` filter and the 7,000-series run agree
  with what the page says.
