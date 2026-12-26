# Fact check 2: metrics-pipeline

**PASS**

Page checked at sha256 `0ff049bd68ee…` (modified 18:37; it changed during this
check and was re-read). Scope: round 1's failures and wording fixes, and what
was added or changed since.

36 claims: supported 25; supported with a wording fix 3; not supported 0;
could not verify 0; own inference 8.

## Fixes that matter most

1. **Heartbeat interval (step 8).** With `group_interval` and `repeat_interval`
   both at one minute, the heartbeat arrived every **two** minutes (test below).
   A watcher built to expect one a minute would page all the time.
2. **Ledger.** The research log has no entry for the Alertmanager configuration
   page. Add one.
3. **Gauge maximum (step 5), small.** It is the largest value *read*, not
   reached: a spike between two reads is still missed.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Knowing a target is down is Prometheus's point for pull; the slow-collector reason is ours | Step 2 | supported | FAQ: "tell if a target is down" | - |
| 2 | Monarch usually recommends cumulative series, asks for deltas when aggregating | Step 2 | supported | Monarch s.4.2 | - |
| 3 | "In the raw data" a missed read loses no count | Step 2 | supported | Cumulative counters; the summary exception is given in step 5 | - |
| 4 | Alert on an absent job time; an empty holding service looks healthy | Step 2 | supported | Rule test 7 | - |
| 5 | Pushgateway: single point of failure, keeps series until deleted | Step 2 | supported | Pushing page, pitfalls | - |
| 6 | Keep unbounded values out of labels | Step 3 | supported | Naming page | - |
| 7 | Cap of 150 on a page of 100 rejected nothing while 7,000 series piled up | Step 3 | supported | `run_config.sh` rerun: up=1, 7,000 series, 7,006 in head | - |
| 8 | Remote write sends everything unless filtered with `write_relabel_configs` | Step 4 | supported | Remote write; rerun: receiver held only `service:job_rows:sum` | - |
| 9 | Figure and alt | Step 4 | own inference | SVG source matches the text | - |
| 10 | Ours 92-196 GB, before index | Step 4 table | supported | 86.4 + 5.8 = 92.2; 172.8 + 23 = 195.8 | - |
| 11 | One 400-day line: 46 million against 115,000 points | Step 4 | supported | `sizing.py` | - |
| 12 | Mimir: classic setup described; preferred one writes through Kafka | Step 4 | supported | Mimir architecture page | - |
| 13 | Gauge summary: largest value in 5 minutes, `max_over_time` inside `max` | Step 5 | supported with a wording fix | Rule test 5: 100 against 1. Covers reads, not values between them | "largest value read from any instance" |
| 14 | Average of the service's sum, and of the instance count, by subquery | Step 5 | supported | `rules.yml`; tests 5 and 8 | - |
| 15 | Adding per-instance averages recorded 20 instead of 10 after a replacement | Step 5 | supported | Rule test 8 | - |
| 16 | Average per instance = average sum ÷ average count | Step 5 | supported | Arithmetic | - |
| 17 | 6-12 GB at one value a row; 12-23 ceiling; 92 GB at two 8-byte values | Step 5 | supported | Arithmetic | - |
| 18 | Counters near 100,000, 10-minute window: 1.97 against 173 | Step 5 | supported | Rule test 1 | - |
| 19 | Chart: the sum drops by half | Step 5 figure | supported | SVG paths: equal slopes before and after | - |
| 20 | A missed read at a window's edge loses the interval; all 600 went | Step 5 | supported | Rule test 6 | - |
| 21 | Outage beyond the log's clean-up, about two hours, loses unsent data | Step 7 | supported | Remote write: "more than 2 hours" | - |
| 22 | A blocked queue stops forwarding; collection goes on | Step 7 | supported | Remote write: a full shard blocks reading from the WAL into any shard | - |
| 23 | A full disk blinds that machine's alerts; something must report disk use | Step 7 | own inference | Reasonable; not tested | - |
| 24 | By default Alertmanager repeats every 4 h; `group_interval` is 5 min | Step 8 | supported | Alertmanager configuration, route | - |
| 25 | Set both to one minute for the heartbeat | Step 8 | supported with a wording fix | My test, 0.35.1, alert re-sent every 15 s: webhook received at 10, 120, 240, 360 s | Say it then arrives about every two minutes, so the watcher waits at least five. A `repeat_interval` below `group_interval` may give one a minute; not tested |
| 26 | Fallback: heartbeats straight to the watcher, test paging separately | Step 8 | own inference | Holds. The figure shows only the first route | - |
| 27 | Depend on real data: more than 900 instances read; tests reading to sending | Step 8 | own inference | Holds; does not test the history store | - |
| 28 | A rule per service with `absent` catches a lost service | Step 8 | supported | Rule test 7 | - |
| 29 | Detection: read, evaluation, wait, plus delivery | Step 8 | own inference | Holds | - |
| 30 | In these two incidents the intake failed | Incidents | own inference | Fits both accounts | - |
| 31 | Grafana Labs tenant sent "more than expected" | Incidents | supported | Grafana post, "The incident" | - |
| 32 | Each instance "could reach" 80,000 series | Check 2 | supported | 40 x 2,000 | - |
| 33 | Fly.io: a configuration mistake lost data while alarms stayed silent | Read next; step 7 | supported | Fly.io, 19 March: about an hour lost; "why our alarms didn't fire" | - |
| 34 | InfoQ claims and ledger row removed | Steps 4, 8; Sources | supported | No mention of InfoQ on the page | - |
| 35 | Alertmanager ledger row: "partial read: route settings" | Sources | supported with a wording fix | I read those settings; the research log has no entry | Add it to the research log |
| 36 | Own-reasoning list covers absence rules, disk level, advice at 100x and to buyers | Sources | own inference | Present | - |

## Tests rerun

- `promtool test rules rules_test.yml`, Prometheus 3.5.0, the current
  `rules.yml`, cases 1 to 8: success.
- `run_config.sh`: same results as `run_config.out`.
- Alertmanager heartbeat (my own, not saved in the repository): `group_wait 0s`,
  `group_interval 1m`, `repeat_interval 1m`, one webhook receiver, seven minutes.
- All containers and networks I started are removed.

## Ledger and links

- Ledger honest apart from the missing research-log entry (row 35).
- All 17 external links returned 200; internal links and image paths exist.

## Not checked

- `run_memory.sh` (unchanged; rerun in round 1).
- Claims unchanged since round 1 that passed there.
- The pictures were read as SVG source, not rendered.
