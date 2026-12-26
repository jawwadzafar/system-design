# Fact check: batch-or-stream, round 1

**Verdict: FAIL**

Date: 2026-12-26. One claim is not supported (the step number of
`queue-or-log`, given twice on the page), and one attribution (the Lambda name tied to
Marz) is not in any source the page lists. The Spark latency figure is true but
the ledger links pages that do not contain it. Sources were fetched with curl
(default client name) and read as extracted text.

Counts over 64 claims: supported 29; supported with a wording fix 9; not
supported 1; could not verify 2; own inference 23.

## Claims

"S" = supported, "W" = supported with a wording fix, "NS" = not supported,
"CNV" = could not verify, "Own" = own inference (reasoning checked).

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A batch job runs at set times or on demand, then stops | Short answer, In plain words | S | Toil paper, "What is a Batch Job?" | |
| 2 | The F and R rule; start with batch | Short answer, summary | Own | F >= 4R follows from the two conditions; listed as ours | |
| 3 | A stream job never stops and updates as records arrive | Short answer, In plain words | S | SRE ch. 25 introduction (continuous pipelines); Spark overview | |
| 4 | `queue-or-log` is step 40 | Before you read; "step 40 covers where it waits" | NS | `content/topic-map.json` and `docs/status.md`: queue-or-log is step 39; step 40 is delivery-guarantees | Write 39 in both places |
| 5 | A log keeps every message for its retention period | Before you read | S | queue-or-log page | |
| 6 | Doing work twice must change nothing; transactions are all or nothing | Before you read | S | Linked pages | |
| 7 | Spark's engine works as micro-batches by default | In plain words | S | [Spark streaming overview](https://spark.apache.org/docs/latest/streaming/index.html): default is a micro-batch engine | Ledger, see below |
| 8 | Record at a time is the other kind | In plain words | S | Spark Real-time Mode page; Kafka Streams core concepts | |
| 9 | Diagram two-ways, alt and caption | In plain words | Own | Matches the text | |
| 10 | F and R definitions; totals read each morning can be hours old | Find the two numbers | Own | | |
| 11 | Worst wait T + R, and T + 2R with a rerun | The test | Own | Redone: correct, assuming the rerun starts at once and takes R | |
| 12 | Conditions T + 2R <= F and 2R <= T; possible exactly when F >= 4R; T from 2R to F - 2R | The test | Own | Redone: correct | |
| 13 | R = 10, F = 120: T from 20 to 100 | The test | Own | Correct | |
| 14 | 30 seconds: no schedule passes | The test | Own | Correct for R = 10 min | |
| 15 | Recomputing all history gets slower; handle only changes | Shrink the run | Own | | |
| 16 | A 2026 single-system account: delay came from the scheduler, not computing | Shrink the run | S | Saini, "Background" and "Impact on End-to-End Latency" | |
| 17 | It moved to micro-batches; worst case about 10 min to 30 s | Shrink the run | W | Saini states this. The same "Impact" section also says end-to-end latency fell about 50 percent, which does not match a 10 min to 30 s fall. The 30 s equals the trigger interval. The job also skips to the newest partition | Report both figures and say they are not reconciled, or drop the numbers. Also move it: the fix was a job that never stops, not a run that handles less, so it does not illustrate "shrink the run" |
| 18 | Micro-batches: about 100 ms at best per Spark | Never stops | S | Spark overview: "as low as 100 milliseconds". Also on the Real-time Mode page. Not on the two pages the ledger links | Fix the ledger link |
| 19 | Use micro-batches; record at a time only if needed | Never stops | Own | | |
| 20 | Two conditions for adding a batch job; stream feeds screen, batch invoices | Batch beside stream | Own | Listed as ours | |
| 21 | Marz proposed such a design in 2011 | Batch beside stream | S | Marz, 13 October 2011, batch and realtime layers | |
| 22 | It was "later known as the Lambda architecture" | Batch beside stream | CNV | The Marz post never says Lambda. Schaaf's talk names Lambda but does not tie it to Marz. No listed source links the two | Cite a source that was opened, or cut the clause |
| 23 | Batch result overrides realtime, so fast-path errors are temporary | Batch beside stream | S | Marz, "Batch layer + realtime layer" section | |
| 24 | The price is two programs that must agree | Batch beside stream | Own | Sits inside the Marz paragraph and can read as his; the ledger's own-reasoning list omits it | Mark as ours |
| 25 | Decision picture, alt text, "no source we read states it" | Picture | Own | SVG matches the text and alt | |
| 26 | Event time; database adds arrival time; query recomputes changed days | What it costs | Own | SQL read; logic holds | |
| 27 | "This PostgreSQL run"; "We ran it on PostgreSQL 16" with repeat, older day, rerun, two runs | What it costs, ledger | CNV | The research notes hold no record of the run. I may not run code under my limits | Record the script and output in `research/batch-or-stream/` |
| 28 | A week-late scan puts its day back; a repeat adds nothing; a rerun is safe | Bullets | Own | Holds: `received_at` filter, `count(DISTINCT)`, delete then insert. A repeat must carry the same event time (it is a resend) | |
| 29 | Two runs at once cannot both commit the same day | Bullets | Own | Holds: serialization failure on existing rows, primary-key violation on new ones | |
| 30 | `-infinity` rebuilds every day, so fixes a bug | Bullets | W | It rebuilds every depot and day that still has a scan. A row whose pair no scan has any more is not deleted; a bug in the stored `day` column is not fixed by this job | Add one clause: a fix to the totals query; clear `depot_day` if keys changed |
| 31 | The one-hour overlap covers uncommitted inserts | Below bullets | W | True only for insert transactions that commit within that hour of starting (`received_at` defaults set at transaction start) | "covers uploads that commit within an hour" |
| 32 | A watermark is a guess of completeness; records behind it are late | What a stream keeps | S | Beam guide 8.4 | |
| 33 | Kafka Streams discards after grace; Beam allows no late data by default | What a stream keeps | S | Kafka core concepts, grace period; Beam 8.4 | |
| 34 | Waiting longer means holding more state | What a stream keeps | S | Kafka, out-of-order handling. "Remember what you counted" is inference; fine | |
| 35 | 70 and 80 minutes; 26 and 28 hours | Rough numbers | Own | Correct | |
| 36 | worst-wait SVG, alt, caption | Rough numbers | Own | Positions match 0, 60, 70, 80 min | |
| 37 | 48, 16 and 48 machine-hours | The machines | Own | Correct; supposed figures labelled | |
| 38 | Batch saves "when machines would otherwise sit idle" | The machines | W | The sums assume batch machines are released, or unpaid, between runs; the sentence does not say whose machines are idle | "It saves when the stream's machines would mostly wait and you can give batch machines back between runs" |
| 39 | Google engineers, 2021: spare or interruptible machines; close to free only for a large fleet | The machines | W | Toil paper, "Benefits": the near-free remark is about off-peak unused resources, given a large deployment; preemptible instances are called cheaper, with no fleet condition. Authors include non-Google ones (for example Slack) | "can run off-peak on unused machines, close to free for a large enough fleet, or on cheaper interruptible ones". "Authors at Google and elsewhere" |
| 40 | Fly.io 2026: new scheduler never started its periodic job manager; about five hours; billing usage not queued; restarted and backfilled | Batch stops | S | Fly infra log, 2 September 2026. "Never completed initialization" is the exact sense of "never started" | |
| 41 | Alarm on result age | Batch stops | Own | Listed as ours | |
| 42 | Data grows until a run overlaps the next or is killed by it | Runs take longer | W | SRE ch. 25 describes growth causing missed deadlines, and separately overlap or kill when the interval is shortened below the scheduling delay | "runs miss their deadline as data grows; a schedule tighter than the work allows stacks runs or kills one" |
| 43 | The slowest piece sets the finish time | Runs take longer | S | SRE ch. 25, largest customer example. The page's sentence is garbled ("describes this, and the slowest piece...") | "It also describes the slowest piece..." |
| 44 | A later step reads unfinished input; stale is almost always better than wrong; gate on success | Step reads input | S | Workbook ch. 13, delayed data; feature "gate a job until another completes" | |
| 45 | InfoQ 2018: retention as short as four to six hours; raw data kept one to two days | Cannot go back | S | Bryant, "Data recovery" | |
| 46 | Schaaf, 2020: replay about 30 steps, rarely practised | Cannot go back | S | QCon London 2020 transcript, repeatability paragraph; his revenue pipeline | |
| 47 | Keep raw records; rehearse replay; skip messages | Cannot go back | Own | | |
| 48 | A Netflix team: restart from checkpoint produced duplicates | Counts twice | S | Sharma and Arora, duplicates paragraph | |
| 49 | Spark exactly-once needs replayable source, checkpoints, safe-to-repeat writes | Counts twice | S | Spark getting started, fault tolerance | |
| 50 | Netflix join: batch could wait a day | Going deeper | S | Same talk, completeness paragraph | |
| 51 | "They chose to wait 4 to 5 hours", about the 99th percentile | Going deeper | W | They experimented with expiry from 4 to 5 hours and settled on one value in it | "They tried waits of 4 to 5 hours and chose one that reaches about..." |
| 52 | Dataflow paper 2015, Akidau and others: cannot optimise all three; summary only | Going deeper | S | research.google abstract page, VLDB 2015 | |
| 53 | Google 2017 chapter: do not use a periodic pipeline for a continuous problem | Going deeper | S | SRE ch. 25 summary | |
| 54 | 2021 paper from the same company treats batch as normal and hardens it | Going deeper | S | Toil paper (see 39 on authors) | |
| 55 | Netflix join team: operations work grew, event time and state size | Going deeper | S | Same talk, operations paragraphs | |
| 56 | Arora warned against streaming everything; micro-batch may be cheaper when results are only needed sooner | Going deeper | W | Bryant's write-up adds a second condition: the organisation is already heavily invested in batch | Add "and you have already built much in batch" |
| 57 | Spark, Kafka Streams, Dataflow each describe counting each effect once | Exactly-once | S | Spark fault tolerance; Kafka exactly-once; Dataflow modes (default) | |
| 58 | It covers repeats from failures, not late records or bugs | Exactly-once, wrong clock | Own | Reasonable; not in the ledger's own list | Add to that list |
| 59 | Self-check answers 1 and 3 | Check yourself | Own | Consistent with the page | |
| 60 | Answer 2: 24 > 15 fails, 8 passes, every 4 to 11 minutes | Check yourself | Own | Correct | |
| 61 | Read-next: titles, levels, "9 minutes" from InfoQ, content | Read or watch next | S | InfoQ page shows 9 min read | |
| 62 | Ledger: authors, years, venues, versions | Sources | W | Correct except the Spark link (18) and "Coucke, Sodt and others, Google" (39) | As above |
| 63 | "Kappa design replays a log instead of running a batch path" | Left out | S | A statement about this page's own omissions; matches the research log | |
| 64 | Sites refusing automated readers; nothing rests on them | Left out | S | Research access log | |

## Ledger findings

- **Spark row links the wrong pages.** The default micro-batch engine and the
  100 ms figure are on the streaming overview page
  (`.../streaming/index.html`). The getting-started and APIs pages linked do not
  contain the figure. Add the overview link; the research log should list it
  (I read it).
- **Own-reasoning list** omits rows 24 and 58.
- **PostgreSQL run** (row 27) has no record in the notes.
- **Saini:** I read the whole article text. The level may be raised to
  `full text read` (fact checker). Do so only with the fix in row 17.
- Other access levels match the research log. No talk is implied to be watched.

## Link findings

All external links returned 200 and point to what the page says, apart from the
Spark row above. `sre.google` PDF redirects to `static.googleusercontent.com`,
whose robots file is a 404. Internal links and the three SVG files exist.
Robots files of the hosts used have no rule against the paths read.

## Honesty rules

No copied passages or figures. Numbers carry conditions except Saini's (row
17). The incident is first-party.

## Not checked

The SQL was not executed (row 27). Figures in sources were not seen. The
Netflix 2020 talk was read in selected paragraphs, not whole.

## Fixes that matter most

1. Step 40 to step 39, twice (row 4).
2. Lambda clause: source it or cut it (row 22).
3. Saini: the 50 percent figure, and move him out of "shrink the run" (row 17).
4. Spark ledger link (row 18).
5. Record the PostgreSQL run (row 27).
