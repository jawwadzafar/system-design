# Fact check 3: metrics-pipeline

**PASS**

Page checked at sha256 `8fbe5da92764…`. Narrow scope: what the readability
pass added, and the two wording fixes from fact check 2.

11 claims: supported 4; supported with a wording fix 3; not supported 0;
could not verify 0; own inference 4.

## Fixes that matter most

1. **Stuck queue (step 7).** Prometheus has one queue per destination, split
   into **shards**. What the page calls "each queue" and "its own sender" are
   the shards, and a full one stops forwarding to **that destination**. Fix:
   "The queue for a destination is split into shards, each sending in
   parallel. If one shard fills ..., nothing more is read from the log into any
   of them. So one stuck shard holds back all forwarding to that store."
2. **Counter from zero (step 5).** "Approximate" is true but misses the larger
   loss: what a new instance counted **before its first read** is in no
   summary. In my test a counter first read at 500, then rising by 240,
   recorded 250. Fix: add "and leaves out whatever it counted before its first
   read".
3. **Recording rules (step 5), small.** Alert rules also write series
   (`ALERTS`, `ALERTS_FOR_STATE`), so "unlike alert rules" is not quite right.
   Fix: "where an alert rule raises an alert, a recording rule saves its result
   as a new series".

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The paging service pages nobody for the heartbeat, passes it on; the watcher pages when it stops | Step 8 | own inference | Holds with the figure and the fallback for a service that will not pass repeats on. Whether a given product can do this is left conditional | - |
| 2 | The history store is a second database that receives and keeps samples; no product picked | Step 4 | own inference | Holds. Step 6 states what it must accept (old times, one copy of a resend) | - |
| 3 | Recording rules, unlike alert rules, save results as new series | Step 5 | supported with a wording fix | Recording rules page: results saved as new series. Alerting rules page: "Prometheus also stores synthetic time series of the form ALERTS{...}" | Fix 3 |
| 4 | `up` is 1 for an instance whose read succeeded | Step 5 | supported | Jobs and instances: "1 if the instance is healthy, i.e. reachable, or 0 if the scrape failed" | - |
| 5 | A histogram counts requests by duration, "up to" each bound; each range is a counter | Step 5 | supported | Metric types: cumulative counters for the buckets | - |
| 6 | The extra 15 s takes in the earlier read, so each gap is counted once | Step 5 | own inference | Holds for reads 15 s apart and runs 5 min apart: a 5m15s window holds 21 reads and neighbours share one. Rule test 2 gives 600 | - |
| 7 | A failed shared read loses the 30 s around it for both runs | Step 5 | own inference | Rule test 6 gives 0 of 600. My test: failing the read after the shared one instead still gives 600. Steady traffic is partly filled in by rate extrapolation; a burst is lost | - |
| 8 | A summary for a counter just started from zero is approximate | Step 5 | supported with a wording fix | My test: true rise 240 recorded as 243; counter first read at 500 recorded 250 of 740 | Fix 2 |
| 9 | One full queue stops reading into any; one stuck sender holds back all forwarding; collection goes on; more senders cost memory | Step 7 | supported with a wording fix | Remote write tuning (W6): "When one shard backs up and fills its queue, Prometheus will block reading from the WAL into any shards"; shard memory grows with the number of shards | Fix 1 |
| 10 | Fact check 2 fix: "largest value read from any instance" | Step 5 | supported | On the page; rule test 5 | - |
| 11 | Fact check 2 fix: a beat every two minutes, watcher waits several | Step 8 | supported | On the page; matches the fact check 2 test (not rerun) | - |

## Tests

`prom/prometheus:v3.5.0`, throwaway container, removed afterwards (`--rm`).

- `promtool test rules rules_test.yml`, cases 1 to 8: success.
- My own cases, not saved in the repository, using `rules.yml`: the two
  counters starting mid-window (claim 8) and the failed read at 5m15s
  (claim 7).

## Ledger and links

The research log now has the Alertmanager configuration entry (W10). No links
were added in this scope; the others were not rechecked.

## Not checked

Everything outside the items above.
