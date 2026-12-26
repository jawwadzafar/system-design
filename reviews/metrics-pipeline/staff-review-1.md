**Verdict: FAIL**

# Staff review 1: A metrics pipeline

Run locally with `prom/prometheus:v3.5.0` (promtool rule tests, and one
Prometheus against a churning target). The containers and network were removed.

## Errors

### E1. The gauge maximum does not keep a spike (step 5)

The rules run every 5 minutes. `max by (service) (mem)` reads only the newest
sample at that instant, so 19 of every 20 reads are never looked at. This is
the fault the step warns about for counters.

Test: a gauge at 1 went to 100 for four reads (135 to 180 s) and back. Every
recorded maximum was 1. The page says "A maximum of gauges keeps a spike that
an average would flatten". A 400-day memory graph built this way would show
that the spike never happened. The sum is likewise one instant, not the 5
minutes.

The same step says an average is a sum ÷ a count, but the summary list stores
no count, so the average cannot be made from what is kept.

Smallest fix: in the list, say each gauge keeps, over the whole 5 minutes, the
largest value (`max by (service) (max_over_time(g[5m]))`), the sum of each
instance's average (`avg_over_time`), and the count of instances. Then fix "one
stored value" in the sizing: a gauge needs two or three, so 6-12 GB is a floor
(three for every row would be 17-35 GB).

### E2. The per-read cap does not bound the series held (step 3)

"The first cap still allows 1,000 × 1,500 = 1,500,000 series, and twice that
across a redeploy. Size memory for it." `sample_limit` limits one page at one
read. It does not limit how many different series arrive over hours.

Test: `sample_limit: 150`, a target serving 100 series whose label value is new
on every read. After 60 one-second reads: `up` = 1, no scrape rejected,
`prometheus_tsdb_head_series` = 5,505.

Scenario: an exporter that lists only current things (running job ids, query
text, pod names) stays under the cap forever while memory climbs. A release,
rollback and re-release inside the same couple of hours, with new instance
names each time, passes "twice" in the same way. A reader who sized for 3
million and trusted the cap runs both collectors out of memory together.

Smallest fix: narrow the claim. "These cap what one read holds, not what builds
up as old series are replaced by new ones. Watch the number of series held and
alert well below what memory allows." Drop "allows ... Size memory for it" as a
ceiling.

### E3. The pager is a single point of failure that no heartbeat tests (steps 4 and 8, picture)

The design has "One pager" and "whatever sends pages must send one", but never
says what it is or where it runs. In `whole-design.svg` the heartbeats go from
each machine straight to the outside watcher, around the pager, and the watcher
then pages through that same pager.

Scenario: the deduplicator is an Alertmanager on machine A, or a self-run
pager. It dies. Both collectors keep reading, so both heartbeats arrive and the
watcher is content. Real alerts go nowhere. If it was on machine A, this also
breaks "alerts keep working when one machine dies". The page lists "who pages
when the pager is broken" as a mistake and does not answer it.

Smallest fix, in words and picture: heartbeats travel the same route as real
alerts (collector, deduplicator, out); the deduplicator runs on both machines
or is a hosted service; the outside watcher pages by its own route, not through
that one. Say that "sending" is tested only if the heartbeat takes this route.

### E4. A nightly job can fail with no alert (step 2)

"Each one pushes ... the time it last succeeded. Alert when that time is too
old." If the series is absent, `time() - last_success > limit` returns nothing.
A Pushgateway keeps pushed values in memory unless started with a persistence
file. So it restarts, the night's job then fails, and nobody is ever told. The
same is true of a new job that has never succeeded. Step 8 explains this very
trap, but the job rule does not apply it, and the heartbeat does not count the
holding service.

Smallest fix: add "and alert when a job you expect has no time at all
(`absent`), since an empty holding service looks healthy".

### E5. "A blocked queue also stops the collector reading further" (step 7)

On this page "reading" means reading the instances. A reader will conclude that
a dead history store stops collection and therefore alerting, which contradicts
"Nothing at once" in the table. What stalls is remote write's reading of the
write-ahead log. Scraping and rules carry on.

Smallest fix: "A blocked queue stops forwarding from reading further through
the log; reading instances and alerting carry on."

## Gaps

1. **A missed read can remove counts from history for good.** The 5 m 15 s
   windows share one read. Tested: the read at the 300 s boundary was missed
   and 600 requests arrived between 285 and 315 s; the recorded total was 0.
   Step 2's "a missed read costs detail and no count" holds for raw data only,
   and "expect an estimate" undersells a total loss. A 6-minute window would
   survive one missed read but count some twice, so say the limit rather than
   retune: "one missed read at a window's edge can drop that interval from the
   summaries".
2. **A dead machine may not return with its disk.** A replacement starts with
   no 15 days and no 400 days, and "we do not copy data between them" leaves
   one copy of history for up to 400 days. A dashboard sent to the new machine
   shows nothing old. Say so, and say to copy the survivor's history when
   replacing a machine (untested, like the other copy on this page).
3. **Forwarding only the summaries needs a filter.** Remote write sends every
   sample unless `write_relabel_configs` keeps only the recorded series.
   Without it the history store takes raw data for 400 days, 2.3-4.6 TB on a
   disk sized for 185 GB.
4. **A full disk also blinds alerting on that machine**, not only "new
   samples": rules judge stored samples. The table should say so. Nothing on
   the page reads the collector's own disk, which the 70% alert needs.
5. **The memory test is six minutes**, so it never saw a head compaction or a
   restart replaying the log, where memory is usually highest. Say "before any
   compaction or restart" next to the 1.7 GB.
6. **One whole service can vanish quietly.** Its 20 instances leaving the list
   is a 2% drop, not a sharp one, and 980 keeps the heartbeat firing. An
   `absent` rule per expected service would catch it; the brief's 50 services
   can be listed.
7. **"Page on failed reads" has no threshold.** Across 1,000 instances single
   failed reads are routine. Say sustained, or a share of a service.

## Notes

- Table: 92.2 to 184.3 GB; "185" comes from adding rounded parts.
- "Cap the total" is offered as a limit, but stock settings have none as
  described. `target_limit` in the scrape config bounds the number of
  instances, if you wish to name it.
- The sums, the 545 ms and 99 ms percentiles, rate-then-sum, and the 10x
  figures are consistent with the scripts. The choice of two collectors over a
  cluster is argued on the same inputs, and I would make it.
