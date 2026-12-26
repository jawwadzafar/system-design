# Fact check 1: metrics-pipeline

**FAIL**

89 claims: supported 46; supported with a wording fix 12; not supported 3; could not verify 3; own inference 25.

## Fixes that matter most

1. **Gauge maximum (step 5).** The recipe does not keep spikes. Use
   `max_over_time` inside the 5-minute rule and say so.
2. **Blocked remote write (step 7).** It stops forwarding from the log, not
   scraping. As written it says collection stops.
3. **InfoQ (steps 4 and 8, ledger).** Two claims rest only on a source this
   page may not use. Cut both and the row, or keep them with a plain label.
4. **Fly.io reading note.** One loss and silent alarms, not two ways to lose data.
5. **Mimir (step 4).** The shape described is the classic one, no longer the
   preferred one.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | 50 services, 1,000 instances, 20 each, 1,000 series, 15 s, 15 and 400 days | Brief | own inference | Stated as the exercise's inputs; 50 x 20 = 1,000 | - |
| 2 | Counter only rises until restart; gauge rises and falls; sample is one value at one time | Worked answer intro | supported | Standard definitions; consistent with OTel data model and Monarch s.3 | - |
| 3 | Assumptions (gaps tolerable, alerts read recent data, instances listable, same series per service) | Step 1 | own inference | Labelled as assumptions | - |
| 4 | Collector reads each instance and stamps the time | Step 2 | supported | Cloudflare: the Prometheus server assigns the collection time | - |
| 5 | Prometheus prefers pull and calls the advantage slight | Step 2 | supported | Prometheus FAQ, 'pull rather than push': slightly better, not a major point | - |
| 6 | A failed read is a down signal, given as 'our own reason' | Step 2 | supported with a wording fix | The same FAQ answer lists telling that a target is down as an advantage of pull | Credit Prometheus for the first reason; only the slow-collector reason is ours |
| 7 | A slow collector reads less often; pushers would pile up work | Step 2 | own inference | Reasonable; labelled 'our own' | - |
| 8 | Cumulative totals keep the count across a missed read; delta moves work downstream | Step 2 | supported | OTel data model: delta unburdens the client, downstream bears conversion cost | - |
| 9 | Monarch recommends cumulative series because they survive missing points | Step 2 | supported with a wording fix | Monarch s.4.2: 'usually recommend', for metrics such as disk IOPs; the next sentences require deltas for collection aggregation | 'usually recommends cumulative series for counts such as disk operations, though it asks for deltas where it aggregates during collection' |
| 10 | Nightly job pushes last-success time to a holding service; alert on age | Step 2 | own inference | Design; fits Prometheus batch-job use | - |
| 11 | Pushgateway: a shared one is a single point of failure and keeps pushed series until deleted | Step 2 | supported | Pushing page, pitfalls | - |
| 12 | 1,000 x 1,000 = 1,000,000 series; about 67,000 samples/s | Step 3 | supported | sizing.py rerun: 66,667 | - |
| 13 | Cardinality is what fills memory | Step 3 | supported | Cloudflare, memory sections | - |
| 14 | Prometheus 3.5.0, 1,000 pretend targets of 1,000 counters | Step 3 | supported | run_memory.sh and target.py; rerun | - |
| 15 | About 1.7 GB for 1 million series after six minutes | Step 3 | supported | run_memory.out 1.67e9; my rerun 1.66e9 (1,006,645 series) | - |
| 16 | After renaming, 2 million series held, memory reached 3.1 GB | Step 3 | supported | Saved 3.08e9, rerun 3.04e9 peak (settled 2.81). 3.1 GB is the saved run's peak | Optional: 'about 3 GB' |
| 17 | Six minutes later old series still held | Step 3 | supported | head_series 2,011,645 at minute 6 in rerun | - |
| 18 | Plan at least twice live series; real labels longer; queries need memory | Step 3 | own inference | Holds for one full redeploy per head-compaction window | - |
| 19 | A user-id label makes a series per user | Step 3 | supported | Prometheus naming page; Cloudflare | - |
| 20 | 'Review new labels, as the measuring step advises: no unbounded values' | Step 3 | supported with a wording fix | Prometheus naming page supports the rule. what-to-measure.md says to keep user IDs out of labels; it does not speak of review | 'Keep unbounded values such as user ids out of labels, as the measuring step advises' |
| 21 | In stock Prometheus, exceeding the per-read cap fails the whole read | Step 3 | supported | Cloudflare: any limit breach fails the entire scrape | - |
| 22 | Test: cap 999 on 1,000 kept none; instance goes dark | Step 3 | supported | Rerun: up=0, no samples, lastError 'sample limit exceeded' | - |
| 23 | 1,000 x 1,500 = 1,500,000, twice across a redeploy | Step 3 | supported | Arithmetic | - |
| 24 | Cloudflare patches Prometheus to cap total series and drop only the excess, and calls it its own patch | Step 3 | supported | Cloudflare, 'Our custom patches' | - |
| 25 | Prometheus documents 1-2 bytes a sample | Step 4 | supported | Storage page | - |
| 26 | 5.8 billion samples/day, 6-12 GB; 15 days 86-173 GB before index | Step 4 | supported | sizing.py rerun | - |
| 27 | Cloudflare in 2023: average about 5 million series per server | Step 4 | supported | Cloudflare, 3 March 2023: 916 servers, 4.9 billion series | - |
| 28 | Two collectors, both evaluating; pages must be de-duplicated | Step 4 | own inference | Holds | - |
| 29 | Prometheus local storage is not replicated | Step 4 | supported | Storage page | - |
| 30 | Prometheus can forward samples by remote write | Step 4 | supported | Remote write page | - |
| 31 | Figure and alt: two machines, 15 days, rules, 400-day summaries, one pager, heartbeats to outside watcher | Step 4 figure | own inference | whole-design.svg matches the text; labelled 'our own design' | - |
| 32 | Ours: 92-185 GB per copy | Step 4 table | supported with a wording fix | (86.4 + 5.8) to (172.8 + 11.5) = 92.2 to 184.3; assumes one value per row and excludes index, though the table does not say | '92-184 GB, before index' |
| 33 | All raw 400 days 2.3-4.6 TB; distributed store same if raw | Step 4 table | supported | sizing.py | - |
| 34 | Drawbacks: fixed summaries, slow long graphs, many parts | Step 4 table | own inference | Holds | - |
| 35 | 'year-long line' reads 46 million points against 115,000 | Step 4 | supported with a wording fix | Both numbers are for 400 days (20 x 5,760 x 400; 288 x 400) | 'one 400-day line' |
| 36 | Mimir: distributors pass samples to ingesters with write-ahead logs; object storage long term | Step 4 | supported with a wording fix | Mimir architecture page: since 3.0 there are two architectures; the preferred one, ingest storage, puts Kafka between write and read. The page describes only Classic, unlabelled | 'in Grafana Mimir's classic setup'; better, add that the preferred setup now writes through Kafka |
| 37 | Datadog 2019 talk: intake writes to Kafka, a similar shape | Step 4 | could not verify | InfoQ only; treated as refusing for this page, not opened | Cut, or label as read by the researcher and not reachable by the fact check (see ledger findings) |
| 38 | A distributed store is for when one machine cannot hold the series; no queue needed here | Step 4 | own inference | Holds; 'the collector writes to its own disk' | - |
| 39 | Summaries: counter rate, gauge sum and max, histogram range rates, every 5 min per service | Step 5 | own inference | Design | - |
| 40 | 50,000 rows, 5.76 billion samples, 6-12 GB; 46 GB at 8 bytes | Step 5 | supported with a wording fix | Arithmetic right for one value per row, but gauges keep two (sum and max) | Say 'if each row were one value; gauge rows need two' |
| 41 | A rate function treats a fall as a restart | Step 5 | supported | promtool rerun of test 1 | - |
| 42 | Test: two instances at 1 req/s, one restarts: rate-then-sum about 1.97, sum-then-rate about 173 | Step 5 | supported with a wording fix | promtool rerun passes (1.974, 173.4). The 173 depends on counters standing at about 100,000 and a 10-minute window; neither is stated | Add 'with counters near 100,000 and a 10-minute window' |
| 43 | Chart, alt, caption: sum drops by half; 173 instead of 2 | Step 5 figure | supported with a wording fix | sum-then-rate.svg: the sum's slope before the restart (28 px over 166) is half its slope after (52 over 160); with both counters rising steadily the two must match | Start the first sum segment lower: M14 251 instead of M14 224 |
| 44 | A restart loses counts between last read and exit; do not bill | Step 5 | own inference | Holds | - |
| 45 | A 5-minute rule with a 1-minute window looks at one minute in five | Step 5 | supported | Arithmetic | - |
| 46 | Test: 600 requests in an unlooked-at minute, history showed none | Step 5 | supported | promtool rerun, test 2 | - |
| 47 | 5m15s with 15 s reads covers every step once; same test showed 600 | Step 5 | supported | promtool rerun; 3.5 selectors are left-open, 21 samples = 20 intervals | - |
| 48 | Zero-start counter or missed read gives an estimate | Step 5 | own inference | Holds (extrapolation) | - |
| 49 | 10,000 fast and 10 slow requests: average of p99s 545 ms, merged 99 ms | Step 5 | supported | promtool rerun, test 3 (0.545, 0.0992); hand check agrees | - |
| 50 | The average lets 10 requests weigh as much as 10,000 | Step 5 | supported | Follows from avg of two | - |
| 51 | A maximum of gauges keeps a spike an average would flatten | Step 5 | not supported | A 5-minute rule reads a gauge at one instant. My promtool test: gauge 1, spike to 100 for a minute between evaluations; max by(service)(g) recorded 1. Only max_over_time(g[5m]) inside recorded 100 | Define the summary as max by service of max_over_time(gauge[5m]) and say so (the same gap as the counter window), then rerun |
| 52 | Average over services is sum divided by count | Step 5 | supported with a wording fix | True, but the listed summary keeps no count | Add the instance count to the summary, or say where it comes from |
| 53 | Collector stamps reads, so instance clocks do not place samples; a failed read is not retried | Step 6 | supported | Cloudflare on timestamps; no retry is Prometheus scrape behaviour (no passage cited) | - |
| 54 | Late data comes from forwarding; store must accept old times; rule not rerun | Step 6 | own inference | Holds | - |
| 55 | Resent sample stored once, test it; retried delta counts twice; two copies not halves; job timestamp safe | Step 6 | own inference | Holds; phrased as requirements | - |
| 56 | Monarch: time buckets, admission window, drops older points so it can catch up, which alerting needs | Step 6 | supported | Monarch s.4.3, admission window; rejects older deltas | - |
| 57 | Datadog 2023: live data and alerts first, history afterwards, two days later | Step 6 | supported | Datadog post: all services 9 March 08:58, backfill done 10 March 06:25, trigger 8 March 06:00 | - |
| 58 | Live first is our default | Step 6 | own inference | Labelled | - |
| 59 | Failure table; dashboards switch; no copying of gaps | Step 7 | own inference | Holds | - |
| 60 | Remote write reads the write-ahead log into queues; an outage outlasting log clean-up loses data | Step 7 | supported | Remote write page (more than 2 hours) | Optional: give the two hours |
| 61 | Summaries remain 15 days on the collector; copying tool not built or tested | Step 7 | own inference | Labelled as untested | - |
| 62 | 'A blocked queue also stops the collector reading further' | Step 7 | not supported | Source: a full shard blocks reading from the write-ahead log into shards. It does not stop scraping. On this page 'read' means a scrape, so a reader concludes collection and alerting stop | 'also stops forwarding: nothing more is read from the log into any queue; collection goes on' |
| 63 | More parallel senders cost memory | Step 7 | supported | Remote write page, resource usage | - |
| 64 | Alert at, say, 70% full; full disk loses new samples | Step 7 | own inference | Hedged with 'say' | - |
| 65 | Fly.io, March 2026: full storage stalled intake; configuration mistake accepted and did not forward; about an hour lost | Step 7 | supported | Fly.io entry, 19 March | - |
| 66 | Series explosion reaches both collectors; depend on little | Step 7 | own inference | Holds | - |
| 67 | Roblox October 2021: telemetry depended on the failing system | Step 7 | supported | Roblox, Telemetry Improvements | - |
| 68 | Amazon December 2021: internal network congestion removed operators' live monitoring | Step 7 | supported | AWS summary, impact on real-time monitoring data | - |
| 69 | Empty result raises no alert; test: rule empty, absent() fired | Step 8 | supported | promtool rerun, test 4 | - |
| 70 | Heartbeat per collector, dependent on reads, outside; page on failed reads and shrinking list; test the watcher | Step 8 | own inference | Holds | - |
| 71 | Detection takes one read, one evaluation and the rule's wait | Step 8 | own inference | Holds as a lower bound; excludes delivery to the pager | Optional: 'plus delivery' |
| 72 | Datadog's 2019 talk prefers a short delay to judging incomplete data | Step 8 | could not verify | InfoQ only; not opened | Cut, or label as above |
| 73 | Exercise mistakes; 'the thing that fails is often the intake' | Where designs go wrong | own inference | Two incidents do not show 'often', and the line is not in the own-reasoning list | 'In these two incidents, the intake failed' |
| 74 | GitLab: 18 of 210 Mimir ingesters out of memory from series; quorum lost; queries and alerting stopped | Where designs go wrong | supported | GitLab issue 20782, Summary | - |
| 75 | Grafana Labs March 2021: new tenant sent 'far more' than expected; limits bug; replay waves | Where designs go wrong | supported with a wording fix | Post says more data than expected, not far more | Delete 'far' |
| 76 | Ten times: 10 M series, 667,000/s, about 17 and 31 GB, disk 0.9-1.7 TB | At ten times | supported | Linear scaling of the measurement, labelled as such | - |
| 77 | Cloudflare's largest server about 30 million series | At ten times | supported | Cloudflare | - |
| 78 | Split by service into pairs; cross-service needs a layer above; hand placement stops at 100x | At ten times | own inference | Holds | - |
| 79 | Monarch: in-memory recent data in independent zones, global query, partial results, zone keeps monitoring | At a hundred times | supported | Monarch abstract and introduction | - |
| 80 | 2021 slide: about 150,000 possible series to 150 million | At a hundred times | supported | Skillington SREcon21 slides, VM versus cloud-native | - |
| 81 | Collectors disagree; buy-it questions; a week would about halve disk, memory much the same | Senior colleague | own inference | 7 days: 46-92 GB against 92-185 | - |
| 82 | Answer 1: a partial fall counts the whole remaining total | Check 1 | supported | Test 1 | - |
| 83 | Answer 2: 80,000 per instance, 1.6 M, breaks the cap, instances go dark | Check 2 | supported with a wording fix | Arithmetic right if every customer reaches every instance | 'could reach 80,000' |
| 84 | Answer 3: what to check | Check 3 | own inference | Holds | - |
| 85 | Cloudflare covers series, memory, limits; Prometheus page covers buffers and loss | Read next | supported | Pages opened | - |
| 86 | Fly.io entry shows 'two ways to lose data quietly' | Read next | not supported | The entry says a storage stall would normally be backfilled; one thing lost data (the configuration mistake). The other surprise was that alarms did not fire | 'how a configuration mistake lost data while the alarms stayed silent' |
| 87 | Monarch: freshness before completeness at very large scale | Read next | supported | Monarch introduction, scale | - |
| 88 | No talk watched or listened to | Sources | supported | Research log | - |
| 89 | Ledger: InfoQ row, 'partial read: transcript paragraphs' | Sources | could not verify | Not opened; research log T1 says display truncated | Record 'could not access' for this page |

## Tests rerun

- `promtool test rules rules_test.yml` on 3.5.0: success.
- `run_memory.sh`, from a copy: 1.66 GB at 1,006,645 series; peak 3.04 GB and
  settled 2.81 GB at 2,011,645; capped job `up=0`, "sample limit exceeded".
  The script removed its two containers and network; none remain.
- `sizing.py`: matches the page, apart from the rounding in row 32.
- One extra rule test of my own for row 51 (not saved in the repository). If the
  summary is changed, add that case to `rules_test.yml`; `rules.yml` records no
  gauge or histogram summary at present.

## Ledger findings

- The InfoQ row and `talks-and-incidents.md` (T1; T2 and T5 are InfoQ too)
  record partial reads. Under the ruling for this page they should be
  `could not access`, supporting no claim.
- "Our own reasoning" gives the down-target reason for pull as ours (row 6); it
  is in the Prometheus FAQ, which the ledger already lists.
- The same list omits: the disk alert level, the advice at a hundred times and
  to buyers, and "often the intake". Add them or soften the last.
- The other access levels agree with the research log. I opened each of the 16
  other external sources and checked the passages used; no level needs raising
  on the page's account.
- The Prometheus storage row lists "retention"; the page's 15 days comes from
  the brief. Harmless.
- No long quotations, copied figures or invented measurements found. The
  incidents are first-party.

## Link findings

- The 16 external links other than InfoQ returned 200 and match their
  descriptions.
- InfoQ: page link **not checked**.
- Internal links and both image paths exist.

## Not checked

- The InfoQ talk, including its year and event. Only the site's robots file was
  requested; no page was.
- The pictures were read as SVG source, not rendered (no renderer here); light,
  dark and text fit are unchecked.
- Reading times, and the memory figures on other hardware or label sizes.
