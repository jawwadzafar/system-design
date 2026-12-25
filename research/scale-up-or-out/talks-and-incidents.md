# Research notes: "Bigger machine or more machines?" (talks, videos and incidents)

Researcher pass over conference talks and first-party incident accounts for step 29 of the path
(slug `scale-up-or-out`). Written sources are in `written-sources.md` and are cross-referenced
here as W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For one talk the official
transcript published by the conference's media site was read in part; for two more only the
event page was read. No talk below is recorded as watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Three web searches were used only to find addresses; nothing is cited from a search
digest. Timelines, graphs and screenshots inside the incident reports were not seen; only the
prose is used.

**Robots files** were read first for every host. `www.infoq.com`, `www.usenix.org`,
`aws.amazon.com` and `slack.engineering`: no rule against AI clients and none against the paths
used. `about.roblox.com` (the host that now serves the company's old blog address after a
redirect): allows everyone. Hosts that refused are listed in the written notes (X1 to X4) and in
the discarded table below.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Scaling Slack - The Good, the Unexpected, and the Road Ahead" | Mike Demmer (Slack) | QCon San Francisco 2018; posted on InfoQ 18 December 2018 | https://www.infoq.com/presentations/slack-scalability-2018/ | 37:53 (stated on the InfoQ page) | `partial read` of the official transcript | Raw page text. Read: the summary, the passage describing the original architecture and its workspace-based database assignment, and the whole database section (hot spots, the move to finer-grained sharding with Vitess, and the speaker's caveat on how slow the migration was). The sections on the real-time message service and edge caching were not read. Slides were not opened. |
| T2 | "Applied Performance Theory" | Kavya Joshi | QCon (the InfoQ page files it under the general QCon topic); posted on InfoQ 28 June 2018 | https://www.infoq.com/presentations/little-usl-scalability-performance/ | 36:51 (stated on the InfoQ page) | `abstract only` | Raw text of the InfoQ page: the summary, biography, date and length. The page text showed no transcript. Slides are offered for download and were not fetched. |
| T3 | Workshop presentation of "Scalability! But at what COST?" | Frank McSherry | HotOS XV, 19 May 2015 | https://www.usenix.org/conference/hotos15/workshop-program/presentation/mcsherry | not stated | `abstract only` | The USENIX presentation page: time slot, abstract, and a link to slides. The slides were not opened. The paper itself is W1 (`full text read`). |

### First-party incident and migration accounts

| ID | Title | Organisation | Date | URL | Access level | How it was read |
|----|-------|--------------|------|-----|--------------|-----------------|
| I1 | "Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region" | Amazon Web Services | event of 25 November 2020 | https://aws.amazon.com/message/11201/ | `partial read` | The account of the Kinesis failure itself, its cause and the remedies, and the paragraphs on the services that depend on it (Cognito, CloudWatch, autoscaling, Lambda, EventBridge). The closing section on customer communication was not read. |
| I2 | "Slack's Outage on January 4th 2021" | Slack (Laura Nolan) | published 1 February 2021 | https://slack.engineering/slacks-outage-on-january-4th-2021/ | `partial read` | From the top through the cause in the provider's network gateway and the first paragraph on monitoring. The remaining follow-up items were not read. Three timeline pictures were not seen. |
| I3 | "Scaling Datastores at Slack with Vitess" | Slack | published 1 December 2020 | https://slack.engineering/scaling-datastores-at-slack-with-vitess/ | `partial read` | The introduction, "The beginning", the advantages and the five challenges of the original design, and "What to do?". The evaluation of alternatives, the migration and the operations sections were not read. |
| I4 | "Roblox Return to Service 10/28-10/31 2021" | Roblox (Daniel Sturman, with colleagues and HashiCorp) | January 2022 (from the address; outage of 28 to 31 October 2021) | https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021 (the old blog address redirects here) | `partial read` | The summary bullet points, the passages on the first hardware replacement, the move to 128-core machines, "Research Into Contention", the explanation of why the streaming feature caused it, and the note on follow-up work with the vendor. Found by keyword and read in context; the cache-restoration and later sections were not read. Screenshots were not seen. |

### Discarded or failed candidates

| Candidate | Why it is not used |
|-----------|--------------------|
| Notion's account of splitting its single Postgres database | `could not access`: robots file disallows named AI crawlers (X3 in the written notes). `model memory`; supports nothing. |
| Figma's accounts of outgrowing its largest database instance | `could not access`: robots file disallows AI clients by name (X2). `model memory`; supports nothing. |
| Stack Overflow architecture talks by its engineers | No official transcript was looked for; the written 2016 account (W7) covers the same ground. Not opened, not recommended. |
| Martin Thompson and Michael Barker's conference talk on the LMAX architecture | Recalled as a 2010 QCon talk; not searched for or confirmed this session. `model memory`. Fowler's article (W4) is the written account used. |
| Neil Gunther's and Baron Schwartz's talks on the universal scalability law | Not searched for or confirmed this session. `model memory`; leads only. |
| Secondary write-ups of the Roblox outage that appeared in search results | Not first-party. Not opened. |

---

## 2. What each accessed source teaches

### T1: Slack's database tier, from one host per customer to fine-grained spreading

- The original design assigned each customer workspace to one database shard at creation; from
  then on nearly all activity for every user in that workspace went to that one shard (T1)
  `[verified: read in source]`.
- That spread load well while customers were many and small. It stopped working as single
  organisations grew, because all of a large organisation's activity was funnelled to one
  database (T1) `[verified: read in source]`. The speaker shows one day on which a single shard
  was several times busier than the rest; the figure is in a chart I did not see, and he gives
  it only loosely in speech ("5 to 10 times") (T1) `[verified: read in source]` for the spoken
  phrase only.
- The fix was to divide by smaller units (users, channels) so one organisation's load spreads
  over many hosts, using a routing layer in front of MySQL that knows which host holds which
  rows (T1) `[verified: read in source]`. The mechanics are step 30's.
- The speaker's caveat: the migration went more slowly than hoped, because it changes how the
  application uses data as well as where the data lives, and had to be done carefully to keep
  the site available (T1) `[verified: read in source]`.
- Lesson for this page: scaling out a stateful tier already existed here (many shards), yet the
  unit of division was too coarse, so one hot customer was still bound by one machine. Scale-out
  helps only as far as the work divides `[derived]`.

### T2 and T3

Nothing is claimed from either. T2's summary says it covers Little's law and the universal
scalability law and their use in real systems (T2) `[verified: read in source]`, which is why it
is a watch-next candidate. T3 is the spoken version of W1.

---

## 3. Real incidents

### I1. Adding servers broke the fleet (AWS Kinesis, 25 November 2020)

- **What happened.** A small addition of capacity to the front-end fleet of a streaming service
  began at 2:44 in the morning Pacific time. Errors began at 5:15. The service returned to
  normal at 10:23 that night (I1) `[verified: read in source]`.
- **Mechanism.** Each front-end server kept one operating-system thread for every other server
  in the fleet, to exchange routing information. The new servers pushed every server in the
  fleet over the configured maximum number of threads. Building the routing cache then failed,
  and servers could not route requests (I1) `[verified: read in source]`.
  **Quote for checking:** "the new capacity had caused all of the servers in the fleet to exceed
  the maximum number of threads".
- **Why recovery was slow.** The fix needed a restart of the whole fleet, which had "many
  thousands" of servers. A restarting server uses the same resources to rebuild its routing
  cache as to serve requests, so servers could be brought back only at a few hundred an hour
  (I1) `[verified: read in source]`.
- **The fix.** In the short term, move to servers with more processor and memory so the fleet
  needs fewer of them and each keeps fewer threads; add alarms on thread use; raise the limit
  after testing. Later, split the fleet into cells so that each stays within a size that has
  been tested (I1) `[verified: read in source]`.
- **Why it belongs on this page.** It is a coordination cost that grows with fleet size: threads
  per server proportional to the number of servers, so threads across the fleet grow with the
  square `[derived]`. That is the coherency term of the universal scalability law (W2) in a real
  system `[derived]`. And the remedy was to scale up in order to scale out less.
- **Knock-on effect.** Autoscaling policies that depended on the provider's metrics service were
  delayed while that service was impaired (I1) `[verified: read in source]`.

### I2. The autoscaler shrank the fleet, then could not grow it (Slack, 4 January 2021)

- **What happened.** On the first working day of the year, packet loss in the provider's network
  raised latency between the web tier and its backends. Slack became unavailable around 7 in the
  morning Pacific time and was degraded, not down, by about 9:15 (I2)
  `[verified: read in source]`.
- **Mechanism, part one.** The web tier scaled on two signals: processor use and the share of
  busy worker threads. With threads waiting on a slow network, processor use fell, and the
  autoscaler removed machines. Engineers logged into those machines lost their sessions (I2)
  `[verified: read in source]`.
- **Mechanism, part two.** Thread use then rose, and the autoscaler tried to add 1,200 servers
  between 7:01 and 7:15. The service that configures new machines was itself slowed by the
  network, and under that burst hit the operating system's open-files limit and a provider quota.
  Many machines were created but never became ready, and the half-built ones filled the group up
  to its configured maximum size (I2) `[verified: read in source]`.
  **Quote for checking:** "Unfortunately, our scale-up did not work as intended."
- **The fix.** Downscaling was switched off during the incident, broken machines were cleared by
  hand, the provisioning service was repaired (back at about 8:15), and the provider raised the
  gateway's capacity by hand, complete by 10:40 (I2) `[verified: read in source]`. The underlying
  trigger was a provider-managed gateway that did not scale fast enough for the jump from the
  quietest week of the year to one of the busiest days (I2) `[verified: read in source]`.
- **Why it belongs on this page.** Elastic scale-out depends on a chain (metrics, a rule, a
  provisioning service, quotas, a size limit), and each link can fail under the load that makes
  scaling necessary. Low processor use is not always a sign of spare capacity `[derived]`.
- Note on wording: the post says "scale-up" for adding machines. The page should keep its own
  terms straight when citing it.

### I3. One customer outgrew the largest host (Slack, 2016 to 2020)

- **What happened.** Slack kept each customer's data on one MySQL shard. As larger customers
  joined, the shard holding such a customer reached the largest hardware available and
  regularly hit the limits of that one host (I3) `[verified: read in source]`.
  **Quote for checking:** "their designated shard reached the largest available hardware".
- **Related costs of that design.** A few hot hosts alongside a mostly under-used fleet, because
  shards were hard to split and so were provisioned generously; and when one shard failed, every
  customer on it lost the whole product (I3) `[verified: read in source]`.
- **Scale at the time.** In autumn 2016: hundreds of thousands of queries a second and thousands
  of sharded MySQL hosts (I3) `[verified: read in source]`.
- **The fix.** A migration, begun in 2017, to a system that spreads tables over hosts by finer
  keys; by the post's date it served 99 per cent of query load, with a stated peak of 2.3
  million queries a second (2 million reads, 300 thousand writes), median latency 2 ms and 99th
  percentile 11 ms (I3) `[verified: read in source]`. Three years and more for the move
  `[derived]`.
- **Why it belongs on this page.** It is the clearest first-party statement found of the ceiling
  on scaling up, and it shows the price of leaving it late. How the split is done is step 30.

### I4. Twice the cores made it worse (Roblox, 28 to 31 October 2021)

- **What happened.** A 73-hour outage centred on the cluster that provides service discovery and
  configuration. Writes to its key-value store slowed from a typical median under 300 ms to
  about 2 seconds (I4) `[verified: read in source]`.
- **The scale-up attempt.** Suspecting slow hardware, the team replaced every node of that
  cluster with machines that had 128 cores (double the previous) and faster drives. The cluster
  stayed unhealthy and the write latency did not improve (I4) `[verified: read in source]`.
- **Mechanism.** The cause was contention: a newly enabled streaming feature concentrated work
  on a single Go channel under very high read and write load, and writes blocked. The report
  says the larger machines were two-socket with non-uniform memory access, and that contention
  on shared resources got worse on them; the team went back to 64-core machines (I4)
  `[verified: read in source]`.
  **Quote for checking:** "Faster hardware hadn’t helped and, as we learned later, potentially
  hurt stability."
- **The fix.** The streaming feature was turned off, which restored the cluster's health; a
  second, separate cause in the storage library is described in parts of the report I did not
  read closely (I4) `[verified: read in source]` for the first clause only.
- **Why it belongs on this page.** A bigger machine helps only if the bottleneck is the resource
  being added. Here the bottleneck was a serial point, and more cores meant more parties waiting
  on it. Also relevant: the report lists a single cluster carrying several workloads as a factor
  that widened the damage (I4) `[verified: read in source]`.

---

## 4. Numbers

| Number | Source | Date | Context |
|--------|--------|------|---------|
| Capacity added from 2:44 to 3:47; first alarms 5:15; normal at 22:23 (Pacific time) | I1 | 25 November 2020 | One region. Fleet size is given only as "many thousands"; restart rate as "a few hundred per hour". |
| Up to an hour for an existing server to learn of new ones | I1 | 2020 | Explains the gap between the change and the failure. |
| 1,200 servers requested between 7:01 and 7:15 | I2 | 4 January 2021 | Attempted, not delivered. |
| 99 per cent of messages sent successfully at 6:57, against a usual figure above 99.999 per cent | I2 | 4 January 2021 | Before the full outage. |
| 2.3 million queries a second at peak; median 2 ms; 99th percentile 11 ms | I3 | December 2020 | After the migration, across the whole database tier. |
| Hundreds of thousands of queries a second on thousands of MySQL hosts | I3 | autumn 2016 | Before the migration. Not exact figures. |
| 73 hours; 64 to 128 cores; write latency under 300 ms to about 2 s | I4 | October 2021 | One cluster of a coordination service. |
| 37:53 and 36:51 | T1, T2 | as stated on the InfoQ pages | Talk lengths. |

All were read in the source text, none through a digest.

Derived: in I1, if each of n servers keeps a thread for each of the other n − 1, the fleet holds
n(n − 1) threads in total; doubling the fleet roughly quadruples the total and doubles each
server's share `[derived]`. I3: 2017 to the end of 2020 is at least three years of migration
`[derived]`.

---

## 5. Watch or read next

None of the talks below was watched. Recommendations rest on the text that was read, as stated.

Beginner friendly:

1. Slack, "Slack's Outage on January 4th 2021" (I2). A nine-minute read by the page's own
   label. Read in part. A clear story of automatic scaling going wrong in both directions.
2. AWS, "Summary of the Amazon Kinesis Event" (I1). About 3,000 words. Read in part. Shows how
   adding machines can be the trigger for a failure.

Senior:

3. Mike Demmer, "Scaling Slack - The Good, the Unexpected, and the Road Ahead" (T1), 37:53 with
   a full transcript on the page. Transcript read in part. How a scale-out design still ran
   into single-host limits, told by the engineer who led the change.
4. Roblox, "Return to Service 10/28-10/31 2021" (I4). About 5,500 words. Read in part. A long,
   candid account in which bigger machines were tried and withdrawn.
5. Kavya Joshi, "Applied Performance Theory" (T2), 36:51. **Not watched and no transcript
   read**; recommended only on the strength of the conference's own summary, which says it
   covers the universal scalability law with examples from real systems.

---

## 6. Open items for the fact checker

- I4: I read the report by keyword and context, not from start to finish. Re-read the passage on
  the 128-core machines and the later decision to return to 64 cores, and check whether the
  report says the larger machines caused harm or only that they might have. My reading: it says
  "potentially hurt" in one place and states that contention "got worse" on them in another.
- I4's publication date is taken from the address (2022/01), not from a date line in the text.
- I1: "many thousands" of servers and "a few hundred per hour" are the report's only sizes. Do
  not let the page turn them into exact figures.
- I2: the post uses "scale-up" to mean adding instances. Check the page does not quote it in a
  way that confuses the two terms.
- I3 and T1 describe the same system two years apart. The 99 per cent and 2.3 million figures
  are from I3 (2020), not T1 (2018).
- T1: the "5 to 10 times" busier shard is a spoken estimate about a chart I did not see. Safer
  left off the page.
- T2 and T3 support no claim.
- Nothing here establishes how common any of these failures is. Each is one organisation's
  account of one event.
