# Fact check 1: scale-up-or-out

**Verdict: FAIL**

Two claims are `not supported`: the size of the largest AWS memory-optimised
instance (the source lists a bigger one), and the reason given for Roblox's
move to 128-core machines (the report gives a different reason). The chart
also matches a figure in Gunther's paper more closely than the page's "ours"
label admits. Everything else holds or needs a wording fix only.

Checked on 2026-12-25. Every source in the ledger was downloaded again and
read as text. The robots file of each host was read first; none of the hosts
used refuses AI clients or the paths fetched. The three company sources that
the notes record as refused were not opened.

## Counts

| Verdict | Claims |
|---|---|
| supported | 43 |
| supported with a wording fix | 12 |
| not supported | 2 |
| could not verify | 1 |
| own inference (labelled, reasoning holds) | 9 |
| Total | 67 |

## Fixes that matter most

Each fix is no longer than the text it replaces.

**F1. Largest AWS instance (claim 16, blocking).** The AWS table read today
has a family the researcher's filter missed, `u8inh-48tb`, with 2,064 vCPUs,
1,032 cores, 2 threads per core and 49,152 GiB.

- Replace: `instance in AWS's memory-optimised tables had 1,920 vCPUs and 32,768 GiB`
- With: `instance in AWS's memory-optimised tables had 2,064 vCPUs and 49,152 GiB`

Ledger row for the same source:

- Replace: `partial read: the performance table rows for five families | The 1,920 vCPU, 32,768 GiB instance; two threads per core`
- With: `partial read: the performance table rows for six families | The 2,064 vCPU, 49,152 GiB instance; two threads per core`

**F2. Why Roblox moved to 128 cores (claim 35, blocking).** The report ties
the suspicion of slow hardware to its first attempt, replacing one node. The
move of the whole cluster to 128-core machines came under a second theory:
that traffic had grown and the servers could no longer handle the load. It
also says most of the cluster, not all of it, had moved by the time it
describes.

- Replace: `Suspecting slow hardware, the team replaced every machine in that cluster with 128-core machines, double the cores, with faster drives.`
- With: `Suspecting the servers were overloaded, the team moved that cluster to 128-core machines, double the cores, with faster drives.`

**F3. Roblox: what going back to 64 cores did (claim 38).** The report says
the return to 64-core servers "did not help". It states the worsening three
ways: as a theory ("might have made the problem worse"), as "potentially
hurt stability", and, in the vendor's explanation, that contention "got
worse" on the two-socket machines. The page's "got worse" is in the source.
The dropped condition is that the return fixed nothing.

- Replace: `The report says contention got worse on the larger machines, and the team went back to 64 cores.`
- With: `The report says contention got worse on the larger machines. A return to 64 cores did not help.`

**F4. Roblox: one cause of two (claim 37).** The report's summary says the
root cause was two issues. The page names one as "the cause".

- Replace: `The cause was contention: a newly enabled feature concentrated work`
- With: `One of two causes was contention: a new feature concentrated work`

**F5. Roblox: what the cluster did (claim 34).** The report describes the
cluster as used for service discovery, health checks, locking and a
key-value store. It does not call it a configuration store.

- Replace: `a cluster that held its services' configuration`
- With: `a cluster its services used to find each other`

**F6. The chart and Gunther's Figure 1 (claims 31 and 32).** See "Likeness
to sources" below. The page must not present the chart as wholly ours
without saying the source has a similar one.

- Replace (caption): `Derived from the two formulas with our illustrative parameters. Not measured.`
- With: `Our illustrative parameters; not measured. Gunther's Figure 1 is similar.`
- Replace (note inside `gain-from-more-machines.svg`): `Illustrative: from two formulas. Not measured.`
- With: `Our illustrative values. Not measured.`

The alternative to the caption change is to pick other parameters and redraw.

**F7. Stack Overflow (claim 7).** The count of eleven is right; see "The
two counts" below. The account is one engineer's, on his own site, and two
of the eleven were the staging pair.

- Replace: `Two organisations describe the resulting shape. Stack Overflow, the question-and-answer site, listed its hardware in 2016: eleven web servers, and database clusters that each had one primary taking nearly all the load.`
- With: `Two accounts show the shape. A Stack Overflow engineer listed the question-and-answer site's 2016 hardware: eleven web servers, two for staging, and database clusters each with one primary taking nearly all the load.`

**F8. Hamilton, wording too close to the source (claims 5 and 6).**

- Replace: `says scaling out is easy when the machines of one kind are interchangeable. He calls scaling the database one of the hardest problems in such services.`
- With: `says adding machines is simple if any machine of a kind can replace another. He ranks the database among the hardest parts of such a service to scale.`

**F9. Slack, wording too close to the source (claim 47).**

- Replace: `the server holding one of them reached the largest hardware available and regularly hit that machine's limits.`
- With: `one such customer's server was already the biggest machine on offer, and it still kept running out.`

**F10. Kinesis: threads per server (claims 40 and 45).** AWS says each
server creates threads for each other server and that the total is
proportional to fleet size. It does not say one thread each.

- Replace: `kept one thread for every other server in the fleet`
- With: `kept threads for every other server in the fleet`
- Replace: `By our arithmetic, n servers that each keep n − 1 threads hold n × (n − 1) in all.`
- With: `By our arithmetic, at one thread per peer, n servers hold n × (n − 1) in all.`

**F11. Kinesis: the remedy was a stated plan (claim 44).** The summary says
AWS "will be moving" to larger servers. The step actually taken that day was
removing the added capacity and restarting.

- Replace: `AWS's first remedy was to move to`
- With: `AWS said it would first move to`

**F12. Let's Encrypt and "avoided a stop" (claim 15).** The post says the
new server was promoted from replica to primary. It does not say there was
no stop.

- Replace: `Let's Encrypt avoided a stop: it started the new server as a replica, then made it the primary.`
- With: `Let's Encrypt went another way: it ran the new server as a replica, then made it the primary.`

**F13. Ledger preamble (claim 65).** The notes record that one talk's
transcript was read in part. Nothing on the page rests on it.

- Replace: `No talk was watched or read for this page.`
- With: `No talk was watched; none is relied on.`

**F14. Twelve-Factor date (claim 64).** The pages say "Last updated 2017"
and give no first date.

- Replace: `[Concurrency](https://12factor.net/concurrency), about 2011 |`
- With: `[Concurrency](https://12factor.net/concurrency), undated |`

## Claims

"RN" is "Rough numbers", "HIF" is "How it fails", "GD" is "Going deeper".

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The Twelve-Factor App is a set of rules for web applications by Adam Wiggins | When to choose | supported | Both pages: "Written by Adam Wiggins"; home page calls it a methodology for software-as-a-service apps | |
| 2 | It asks for stateless processes, with lasting data in a database or similar store | When to choose | supported | "Processes": stateless and share-nothing; persistent data in a backing service | |
| 3 | It rules out a session held in one process's memory | When to choose | supported | "Processes": sticky sessions "should never be used" | |
| 4 | Hamilton, 2007 paper on large internet services, written at Microsoft | When to choose | supported | Title page: Windows Live Services Platform; LISA 2007 | |
| 5 | Hamilton: scaling out is easy when machines of a kind are interchangeable | When to choose | supported with a wording fix | "Partition the service" item. The page follows the sentence nearly word for word, unquoted | F8 |
| 6 | Hamilton: database scaling is one of the hardest problems | When to choose | supported with a wording fix | Same item. Same closeness | F8 |
| 7 | Stack Overflow listed its hardware in 2016: eleven web servers | When to choose | supported with a wording fix | Craver's post, hardware list: 11 IIS web servers. Web tier section: 9 "primary" plus 2 "dev/meta" staging. The author, not the company, published it | F7 |
| 8 | Each database cluster had one primary taking nearly all the load | When to choose | supported | Database section: two clusters, each with one primary "taking almost all of the load" | |
| 9 | Let's Encrypt issues free certificates; wrote in 2021 that it keeps one primary database and moved it to a larger server | When to choose | supported | Post of 21 January 2021: one database, replicas for some reads, new primary with more cores and memory | |
| 10 | Hardware progress has let it avoid splitting "so far" | When to choose | supported | "allowed us to avoid that so far" | |
| 11 | "Twice the size" as the point to start a split | Short answer, When to choose, picture, self-check | own inference | Labelled as ours in the text and the ledger. Consistent everywhere it appears | |
| 12 | A split takes long; Slack's account shows it | When to choose | supported | Vitess post: "exactly three years into this migration" | |
| 13 | In the two AWS families checked, price is proportional to size except at the very top | What it costs | supported | Price list: every size of the general-purpose family at 0.0504 dollars per vCPU-hour; the memory-heavy family flat to 256 vCPUs, higher at 384 | |
| 14 | An instance must be stopped to change type; plan for downtime | What it costs | supported | "Change the instance type", first consideration | |
| 15 | Let's Encrypt avoided a stop by starting the new server as a replica and promoting it | What it costs | supported with a wording fix | Post says promoted "from replica (read-only) to primary". No statement that a stop was avoided | F12 |
| 16 | On 25 December 2026 the largest instance in AWS's memory-optimised tables had 1,920 vCPUs and 32,768 GiB | What it costs | **not supported** | Performance table lists `u8inh-48tb.516xlarge`: 49,152 GiB, 2,064 vCPUs, 1,032 cores | F1 |
| 17 | A vCPU here is one of a core's two threads | What it costs | supported | Same table: 2 threads per core for both the 1,920 and the 2,064 vCPU rows. Keep "here": 156 rows of that table have 1 thread per core | |
| 18 | Google Cloud's two largest series cannot be moved to other hardware while running | What it costs | supported | X5 and X4 limitations: live migration not supported. They are the two largest by vCPUs on the page (2,064 and 1,920) | |
| 19 | Hamilton: a single system struggles to reach the highest availability | What it costs | supported | "Redundancy and fault recovery": four nines on one system "is difficult" | |
| 20 | McSherry and colleagues, 2015, list overheads, among them serialisation and networking | What it costs | supported | Section 5, third lesson | |
| 21 | Price list of 24 December 2026, US East (N. Virginia), Linux, hourly, no commitment | RN | supported | File header: publication date 2026-12-24. Rows: on-demand, Linux, shared tenancy, that region | |
| 22 | 2 vCPUs cost 0.1008 and 192 vCPUs cost 9.6768 dollars an hour | RN | supported | Rows for the smallest and largest size of the family | |
| 23 | 9.6768 ÷ 0.1008 = 96 and 192 ÷ 2 = 96 | RN | supported | Redone: 96 exactly, both | |
| 24 | 384 vCPUs cost 48.7444 and 192 cost 21.0077 | RN | supported | Listed as 48.74438 and 21.00768; rounding is right | |
| 25 | 48.7444 ÷ (2 × 21.0077) = 1.16, so 16% more per unit | RN | supported | Redone: 48.7444 ÷ 42.0154 = 1.160. Memory doubles too (3,072 to 6,144 GiB), so "per unit" holds for both | |
| 26 | Amdahl's law as n ÷ (1 + 0.05 × (n − 1)), as stated by Gunther | RN | supported | Gunther, section 2.1, equation 2, with a serial share of 0.05 | |
| 27 | Gunther's law was met in "What can one machine do?" | RN | supported | That page's "Going deeper" names him and the law | |
| 28 | 16 machines: 16 ÷ 1.75 = 9.1. 64: 64 ÷ 4.15 = 15.4. Never passes 20 | RN | supported | Redone: 9.143, 15.422, limit 1 ÷ 0.05 = 20 | |
| 29 | Gunther's law adds a cost per pair; add 0.001 × n × (n − 1) to the divisor | RN | supported | Section 2.3, equation 5; section 5 on pairwise exchange | |
| 30 | 31 machines: 31 ÷ 3.43 = 9.0. 64: 64 ÷ 8.18 = 7.8. Peak at 31 | RN, chart | supported | Redone: 1 + 1.5 + 0.93 = 3.43, 9.038; 1 + 3.15 + 4.032 = 8.182, 7.822. Peak formula gives 30.8; best whole number is 31 | |
| 31 | Both parameters are our illustrative choices | RN, ledger | own inference | Labelled. But the values coincide with what Gunther's Figure 1 appears to use: see "Likeness to sources" | F6 |
| 32 | The chart: curves, labels, alt text | RN | supported with a wording fix | All 46 plotted points recomputed from the SVG's coordinates: each within 0.1 of a pixel of the formula. Labels 15.4, 9.0 and 7.8 are right. The picture says "Illustrative" but not that the values are ours | F6 |
| 33 | Roblox: 73-hour outage, October 2021 | HIF | supported | Report summary; 28 to 31 October | |
| 34 | Writes to a cluster holding its services' configuration slowed from a median under 300 ms to about 2 seconds | HIF | supported with a wording fix | Figures are right. The cluster is described as service discovery, health checks, locking and a key-value store | F5 |
| 35 | Suspecting slow hardware, the team replaced every machine with 128-core machines, double the cores, faster drives | HIF | **not supported** | Slow hardware was the first theory and led to replacing one node. The 128-core move came under a second theory, that the servers could not handle the load. "128 cores (a 2x increase)" and faster drives are right | F2 |
| 36 | Write latency did not improve | HIF | supported | Median still "around 2 seconds" after the move | |
| 37 | The cause was contention: a newly enabled feature, one shared channel, writes blocked | HIF | supported with a wording fix | Mechanism is as the report gives it. The report names two root causes | F4 |
| 38 | The report says contention got worse on the larger machines; the team went back to 64 cores | HIF | supported with a wording fix | Both in the report. It adds that going back "did not help" | F3 |
| 39 | Kinesis failure, one region, 25 November 2020 | HIF | supported | Summary heading and first paragraph | |
| 40 | Each front-end server kept one thread for every other server | HIF | supported with a wording fix | "creates operating system threads for each of the other servers". Count per peer not given | F10 |
| 41 | A small addition pushed every server past its configured thread maximum; servers could not build their routing map | HIF | supported | Root cause paragraph | |
| 42 | A restart of a fleet in the thousands, at a few hundred servers an hour | HIF | supported | "many thousands of servers"; "a few hundred per hour" | |
| 43 | Errors from 5:15 in the morning to 10:23 at night, Pacific time | HIF | supported | First alarms 5:15 AM PST; normal at 10:23 PM PST | |
| 44 | AWS's first remedy was to move to larger servers so the fleet needs fewer | HIF | supported with a wording fix | Stated as a plan for "the very short term" | F11 |
| 45 | n servers each keeping n − 1 threads hold n × (n − 1); doubling the fleet doubles each server's count | HIF | own inference | Labelled. Holds on the one-thread assumption; AWS confirms the per-server count is proportional to fleet size | F10 |
| 46 | Slack kept each customer's data on one database server, thousands of them by 2016 | HIF | supported | Vitess post: all of a workspace's data on one shard; "thousands of sharded MySQL hosts" in autumn 2016 | |
| 47 | One large customer's server reached the largest hardware and regularly hit its limits | HIF | supported with a wording fix | "Scale limits" item. The page's phrasing tracks it closely, unquoted | F9 |
| 48 | More servers could not help, as one customer's work was not divided | HIF | own inference | Labelled. Holds, and the post's "Hot spots" item says the same: load of large customers could not be spread across the fleet | |
| 49 | Finer split begun in 2017; 99% of query load by December 2020 | HIF | supported | Post of 1 December 2020, opening | |
| 50 | An Auto Scaling group has a minimum, maximum and desired number; rules move the desired number | GD | supported | Opening definition and worked example | |
| 51 | Kubernetes autoscaler: every 15 seconds by default; current copies times metric over target, rounded up | GD | supported | "How does a HorizontalPodAutoscaler work" and the algorithm formula | |
| 52 | Scaling up cannot follow demand where a resize needs a stop | GD | own inference | Labelled; follows from claim 14 | |
| 53 | Slack, 4 January 2021: threads waiting, processor use fell, autoscaler removed machines | GD | supported | Paragraph on the two scaling signals | |
| 54 | It then asked for 1,200 servers in 14 minutes | GD | supported | 7:01 to 7:15 in the post; 14 minutes by subtraction | |
| 55 | The provisioning service was slowed and hit limits; many machines never became ready | GD | supported | Open-files limit and a provider quota; most instances "not fully provisioned" | |
| 56 | Low processor use is not always spare capacity | GD | own inference | Labelled; follows from claim 53 | |
| 57 | Twenty rounds over 1.47 billion edges took 300 seconds on one laptop thread | GD | supported | COST paper, tables 1 and 2: 1,468,365,182 edges; 300 s from SSD | |
| 58 | Four cluster systems on 128 cores each reported 249 to 857 seconds | GD | supported | Table 2: 857, 596, 249, 419, all at 128 cores | |
| 59 | Conditions: graph work, data fits one machine, times not rerun, "neither perfect nor always fair" | GD | supported | Section 1 and table 1 (5.76 GB) | |
| 60 | A system can scale well because it carries overhead that divides well | GD | supported | Abstract and section 1 | |
| 61 | Gunther's examples cover processors in one machine and machines in a cluster | GD | supported | Table 1 and section 5 | |
| 62 | Roblox met the law inside a machine, Kinesis between machines | GD, ledger | own inference | Labelled; the ledger says neither report mentions the law | |
| 63 | Reading list: six pages; about 1,200 words; about 3,000 words; nine minutes by the page's label | Read next | supported | PDF has 6 pages; text counts are close; the Slack page says "9 min read" | |
| 64 | Twelve-Factor pages date from about 2011 | Ledger | could not verify | Pages say only "Last updated 2017". Unimportant | F14 |
| 65 | No talk was watched or read for this page | Ledger | supported with a wording fix | The research log records one talk transcript read in part | F13 |
| 66 | Self-check answers 1 to 3 | Check yourself | own inference | Consistent with the page. 2 × 64 = 128; 2 × 128 = 256, more than 192 | |
| 67 | The first check, and the table's third row | When to choose | own inference | Labelled in the text and the ledger | |

## The points the writer asked about

**The two counts for Stack Overflow.** The notes give eleven and nine. Both
are in Craver's post. The hardware list has 11 web servers. The web tier
section says traffic goes to 9 "primary" servers and 2 "dev/meta" servers,
the staging pair. The page's eleven is the listed total and is right. F7
carries the split so a reader does not take all eleven as serving the main
sites. The figure rests on a source that was read and whose robots file
allows everyone: the author's own site. It does not rest on the refused
company pages.

**Roblox.** See F2 to F5. The 64 and 128 core counts, the doubling, the
latency figures, the single channel and "got worse" are all in the report.

**Cloud prices.** Date, region, operating system and pricing model are all
stated in the sentence that gives the numbers. Shared tenancy is stated in
the ledger only, which is enough. All four prices and both ratios are right.
The page says "two families we checked" while the ledger row says six were
read; both are true, since two are cited. I also read two further
memory-optimised families in the same file: both are exactly proportional
at every size.

**Timings.** Kinesis (5:15 and 10:23) and Slack (1,200 servers, 14 minutes;
2017; December 2020; 99%) all match.

**"Twice the size" and the Slack reading.** Both are labelled as ours in the
text and in the ledger, and both hold.

**The vCPU statement.** True for the instance it is attached to. It would be
false as a general definition, so the word "here" must stay.

## Likeness to sources

**The chart follows Gunther's Figure 1 closely.** I rendered page 2 of the
paper and looked at the figure, which the research log says was not seen.
It plots the Amdahl curve and the universal scalability curve against a
dashed straight line, with a vertical axis from 0 to 20. Ours has the same
three elements and the same axis. Reading values off the figure: its Amdahl
curve levels towards 20 and passes about 16.8 at 100 processors, which is an
undividable share of 0.05; its other curve peaks near 30 processors and
falls to about 8.4 at 100, which fits a pair cost of about 0.001. Those are
the page's two parameters. The paper does not print the values, and calls
them "exaggerated". The figure differs from ours in three ways: it has a
third curve, it runs to 100, and its peaked curve is higher (about 14),
which points to a smaller undividable share for that curve.

I found no evidence of copying. Our points are computed from the formulas,
and 5% and 0.1% are natural round choices. But the result is a chart that
a reader of the paper would recognise, labelled as wholly ours. F6 is the
least change that makes the page honest about it. The ledger line "Charts
... in these sources were not seen" stays true for the writer; it may add
that the fact checker saw Gunther's Figure 1 on 2026-12-25.

**The other two pictures** are our own. No source read has a comparable
diagram.

**The table** is ours. Its three rows restate the page's verdict.

**Worked examples.** The 16-machine and 64-machine cases appear in no
source. The 31-machine case is the peak the formula gives for our
parameters. The price example uses AWS's listed prices, which is the
point of it.

**Self-check scenarios.** None retells an incident. Scenario 2 uses 64 and
128, the same pair as Roblox's core counts, and 192, the top of the
general-purpose family in the price list. The situation is different (a
full database processor, where scaling up is the right answer), so this is
a coincidence of round numbers, not a retelling. Scenario 3 matches no
source.

**The courier and its vans** appear in no source.

## Wording that follows a source closely

| Page | Source wording it tracks | Fix |
|---|---|---|
| Hamilton sentence in "When to choose" | "Scaling out is easy when machines in a class are interchangeable"; "one of the hardest problems" | F8 |
| Slack sentence in "How it fails" | "reached the largest available hardware"; "regularly hitting the limits" | F9 |

"Plan for downtime" (AWS) and "so far" (Let's Encrypt) are short enough to
stand; the second is already in quotation marks. Nothing else tracks a
source for more than three or four common words.

## Ledger findings

- Access levels match the research log for every row.
- Nothing on the page rests on `abstract only`, `secondary summary` or
  `model memory`. The one `abstract only` row says so itself.
- No figure about any company rests on a refused source. Stack Overflow's
  figures rest on Craver's own site. The two other refused companies do not
  appear on the page.
- No talk is implied to have been watched. F13 tightens the sentence.
- AWS memory-optimised row: wrong instance, and a family was missed. F1.
- Twelve-Factor row: date not on the pages. F14.
- Read more fully than the log records, by the fact checker on 2026-12-25:
  the AWS performance table in full for its vCPU and memory columns;
  Gunther's Figure 1; the price list rows of one extra family. Levels stay
  `partial read`.

## Link findings

All 19 external links in the page and ledger answered with the expected
document. Two redirect to another host of the same publisher (the HotOS
paper and the Google Cloud page); both hosts permit the fetch. The four
internal links point to files that exist.

## What I could not check

- The first publication year of the Twelve-Factor App (claim 64).
- The parameter values behind Gunther's Figure 1. They are read off a
  rendered image and are estimates.
- Whether the AWS table held the 2,064 vCPU row at the hour the researcher
  read it. It holds it now, on the date the page names.
- Screenshots and graphs in the Roblox, Slack and Let's Encrypt posts.
  No claim on the page depends on them.
