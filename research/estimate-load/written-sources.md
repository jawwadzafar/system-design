# Research notes: "How big is it? Estimating load on the back of an envelope" (written sources)

Researcher pass over written sources (free official books, papers, first-party engineering
articles, practitioner reference pages). Talks, slide decks and incidents are in
`talks-and-incidents.md`; the two Jeff Dean slide decks that are the origin of the "numbers
everyone should know" are logged there (as `slides read`) and cross-referenced here as T1 and T2.
Date of access for every URL: 2026-12-24.

**How sources were read.** Web access was available. Each page or PDF was downloaded and its text
(converted with `w3m -dump` or `pdftotext -layout`) was read directly, not through a summarising
tool. Where only selected sections or keyword-matched passages were read, the level is
`partial read` and the row says which parts. Images and charts were not seen. Nothing is claimed
as read unless it was.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple arithmetic or logic of my own from verified inputs.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | The Site Reliability Workbook, ch. 12 "Introducing Non-Abstract Large System Design" | Salim Virji, James Youngman, Henry Robertson, Stephen Thorne, Dave Rensin, Zoltan Egyed, with Richard Bondi | 2018 (book year from the library survey, itself "from memory"; not shown on the page) | https://sre.google/workbook/non-abstract-design/ | 1 | full text read | Whole chapter text, introduction to conclusion and footnotes. Figures 12-1 to 12-4 are images and were not seen. |
| S2 | Site Reliability Engineering, ch. 21 "Handling Overload" | Alejandro Forero Cuervo (chapter author from memory; not captured from the page) | 2016 (year from memory, as in the library survey) | https://sre.google/sre-book/handling-overload/ | 1 | partial read | Only the section "The Pitfalls of 'Queries per Second'" and the lines directly after it. |
| S3 | Site Reliability Engineering, ch. 18 "Software Engineering in SRE" | chapter authors not captured | 2016 (from memory) | https://sre.google/sre-book/software-engineering-in-sre/ | 1 | partial read | Only "Traditional Capacity Planning", "Brittle by nature", "Laborious and imprecise" and the first paragraph of "Intent-Based Capacity Planning" (keyword-matched). |
| S4 | The Tail at Scale (CACM 56(2), pp. 74 to 80) | Jeffrey Dean, Luiz André Barroso | Feb 2013 | https://www.barroso.org/publications/TheTailAtScale.pdf (a co-author's own site; abstract page at https://research.google/pubs/the-tail-at-scale/) | 1 | partial read | The section "Component-Level Variability Amplified By Scale", Table 1 and the text around it, and the figure's printed axis values. The extraction interleaves three columns. The rest of the article was not read in this session. |
| S5 | "Teach Yourself Programming in Ten Years", appendix "Answers" | Peter Norvig | page footer says "Copyright 2001—2014"; the table itself is undated | https://norvig.com/21-days.html | 2 | partial read | Only the "Answers" table ("Approximate timing for various operations on a typical PC") and the footer. |
| S6 | "Latency Comparison Numbers (~2012 except when noted)" (GitHub gist 2841832) | gist account `jboner` (the name Jonas Bonér is from memory); credits Jeff Dean and "Originally by Peter Norvig" | first posted 2012 (from memory); the text fetched today has rows dated 2026 | https://gist.github.com/jboner/2841832 | 3 | full text read | The whole raw gist text as served on the access date. The comment thread was not read. |
| S7 | "Latency Numbers Every Programmer Should Know" (interactive page) | Colin Scott (name from the URL and the linked repository) | page has a year slider; source comments cite inputs dated 1998 to 2012 | https://colin-scott.github.io/personal_website/research/interactive_latency.html | 3 | partial read | The JavaScript model functions and their source comments in the page source. The rendered visual was not seen. |
| S8 | napkin-math README | Simon Eskildsen (`sirupsen`) | README states numbers "last measured in October-November 2026" (blob storage March 2026) | https://github.com/sirupsen/napkin-math (raw README fetched) | 2 | full text read | Whole README: numbers table and its notes, cost tables, compression ratios, techniques, resources. `BENCHMARKING.md` was not opened. |
| S9 | "Stack Overflow: The Architecture - 2016 Edition" | Nick Craver | 17 Feb 2016 | https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/ | 1 | partial read | The opening daily-statistics list, the server inventory, the web tier, Redis, websockets and SQL passages (keyword-matched). Dashboards are images, not seen. |
| S10 | "New Tweets per second record, and how!" | Raffi Krikorian, VP Platform Engineering, Twitter | 16 Aug 2013 | Original https://blog.x.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how returned HTTP 403. Read from the Internet Archive capture dated 2016-01-04: https://web.archive.org/web/20160104122129/https://blog.twitter.com/2013/new-tweets-per-second-record-and-how | 1 | partial read | The first screen of the archived first-party post: the record, the daily average and the 2010 World Cup paragraph. The architecture sections were not read. |
| S11 | "How Discord Stores Trillions of Messages" | Bo Ingram | 6 Mar 2023 | https://discord.com/blog/how-discord-stores-trillions-of-messages | 1 | partial read | Passages on cluster size, hot partitions, node counts, disk per node and p99 latency (keyword-matched). |
| S12 | Scaling Memcache at Facebook (NSDI '13) | Nishtala et al. | 2013 | https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | 1 | partial read | Only the abstract/introduction lines on total request rate and the section 3 line on items fetched per page. (The add-a-cache notes log a fuller read by an earlier researcher.) |
| S13 | Programming Pearls, column "The Back of the Envelope" | Jon Bentley | 2nd ed. 2000 (from memory) | paid book, not opened | 2 | model memory | Nothing opened. Supports no claim. |
| S14 | System Design Interview: An Insider's Guide, vol. 1, estimation chapter | Alex Xu | 2020 | paid book, not opened | 2 | model memory | Nothing opened. Supports no claim. |
| S15 | Designing Data-Intensive Applications, ch. 1 (describing load, the Twitter fan-out example) | Martin Kleppmann | 2017 (from memory) | paid book, not opened | 2 | model memory | Nothing opened. Supports no claim. |

Failed or redirected fetches:

- `blog.x.com` and `blog.twitter.com` versions of S10: HTTP 403 to both `curl` and the fetch tool.
  Read from the Internet Archive instead (a lawful public archive of a free first-party page).
- `research.google/pubs/the-tail-at-scale/` served only the abstract; the article text came from
  the co-author's site (S4).

Gate: tier 1 or 2 sources at `full text read` or `partial read`: S1, S2, S3, S4, S5, S8, S9, S10,
S11, S12 (ten). **Gate met.**

---

## 2. Findings

### 2.1 What estimation is and why it earns its place

- Google's SRE workbook treats turning "a whiteboard design into concrete estimates of resources"
  as a core skill that must be exercised at several steps of a design, because otherwise designs
  are produced that do not translate to real machines, datacentres and networks (S1).
  `[verified: read in source]`
- The same chapter says the reasoning and the assumptions matter more than the final value:
  early assumptions dominate the result and "making perfect assumptions isn't a requirement" (S1).
  The value is in combining "many imperfect-but-reasonable results" (S1).
  `[verified: read in source]`
- Jeff Dean's 2009 slides call the ability to estimate the performance of a design "without
  actually having to build it" an important skill, and place the numbers table directly before
  worked back-of-the-envelope examples (T1, T2 in the talks file). `[verified: read in source]`
- The purpose in every worked example read is to choose between designs or reject one, not to
  produce a purchase order. S1 uses the arithmetic to show a single machine cannot work and to
  size the next design. Dean uses it to compare a serial design (560 ms) with a parallel one
  (18 ms) (T1). `[verified: read in source]`
- S8 states the target accuracy directly: get the exponent right, since the coefficient
  "matters a lot less". `[verified: read in source]`

### 2.2 The method, as the sources do it

- **Start from stated rates and sizes.** S1 begins with assumed rates (500,000 search queries per
  second, 10,000 ad clicks per second) and builds a per-record size from field sizes (integers of
  8 bytes, a string of up to 500 bytes, 500 to 1,000 bytes of metadata), then rounds the record
  up to 2 KB "to make sure we don't prematurely hit a limit". `[verified: read in source]`
- **Multiply out per day.** S1: rate × 8.64 × 10^4 seconds per day × bytes per record gives
  86.4 TB per day of query log, rounded up to 100 TB to cover the smaller click log and index
  overhead. `[verified: read in source]`
- **Check each resource in turn against one machine.** S1 tests the same workload against disk
  operations (a "common 4 TB HDD" at about 200 IOPS gives 2,500 disks at one write per entry),
  then RAM (100 TB over 64 GB machines gives 1,563 machines), then network (a "standard machine"
  of 16 cores, 64 GB RAM, 1 Gbps). Whichever resource runs out first is the constraint.
  `[verified: read in source]`
- **Use scientific notation and keep units.** S1 says scientific notation limits "errors caused by
  arithmetic on inconsistent units". S8 gives the same advice in two rules: "Keep the units" (they
  act as a checksum) and "Calculate with exponents". `[verified: read in source]`
- **Round in the safe direction and say so.** S1 rounds sizes and totals up at each step
  (2 KB record, 100 TB per day, 20 GB per day for a 14 GB result). `[verified: read in source]`
- **Keep the number of assumptions small.** S8: more than about six assumptions means the
  calculation is being made harder than it should be. `[verified: read in source]`
- **Fermi decomposition.** S8: write down the things you can guess (size of a log line, lines per
  second, unit cost) until an answer appears. `[verified: read in source]`
- **Iterate.** S1 frames the process as repeated questions (is it possible, can we do better, is
  it feasible, is it resilient), redoing the arithmetic for each new design. Replication for
  resilience doubles the transaction rates used in the next round (20,000 clicks and 1,000,000
  queries per second). `[verified: read in source]`
- **Sequential limits from latency.** S1 turns a latency into a throughput ceiling: about 25 ms
  per consensus operation between datacentres a few hundred kilometres apart means 40 sequential
  operations per second per process, so 10^4 per second needs at least 250 processes.
  `[verified: read in source]`
- **Bandwidth is rate × size × 8.** S1: 10^4 clicks per second × 2 × 10^3 bytes = 20 MB/s =
  160 Mbps. `[verified: read in source]`
- **The day-is-10^5-seconds shortcut** does not appear in any source opened. S1 uses the exact
  8.64 × 10^4. The shortcut is arithmetic, not a citation; see section 3.2. `[derived]`

### 2.3 Reference numbers and where they really come from

The widely copied latency table has a traceable chain, and its values are mostly from 2009 or
earlier.

- **Earliest version opened with a firm date:** Jeff Dean's slides "Software Engineering Advice
  from Building Large-Scale Distributed Systems" (T2), PDF created 18 March 2009, and his LADIS
  keynote (T1), PDF created 13 October 2009. Both have a slide titled "Numbers Everyone Should
  Know". The two tables differ in three rows (section 3.1). `[verified: read in source]`
- **Norvig's table** (S5) has almost the same rows without "Compress 1K bytes" and "Round trip
  within same datacenter", and gives the disk seek as 8 ms where Dean gives 10 ms. The page
  footer is "Copyright 2001—2014" and the table carries no date, so it cannot be dated from the
  page. `[verified: read in source]` The gist (S6) says the numbers are "By Jeff Dean" and
  "Originally by Peter Norvig". `[verified: read in source]` Which of Norvig and Dean published
  first is not established by anything opened. `[unverified]`
- **The gist** (S6) is the copy most people cite. Its own title dates it "~2012 except when
  noted". It keeps Dean's October 2009 values for most rows, halves the network row (1K bytes in
  10,000 ns in place of 2K bytes in 20,000 ns) and adds two SSD rows. As fetched on the access
  date it also contains rows for language-model latency marked 2026, so the gist is still being
  edited and a quotation of it must give the date read. `[verified: read in source]`
- **The interactive "by year" page** (S7) is a model, not a set of measurements. Its code
  extrapolates each number from one anchor value with a growth rule, and holds several constant:
  memory reference fixed at 100 ns after 2000, datacentre round trip fixed at 500,000 ns with the
  comment "Assume this doesn't change much?", wide-area round trip fixed at 150 ms.
  `[verified: read in source]` Figures quoted from that page for any recent year are therefore
  extrapolations from inputs dated 2012 or earlier. `[derived]`
- **A current measured set exists.** S8 states its numbers were last measured in October to
  November 2026 on named cloud machine types with 48 vCPUs, that most cells are one run per
  machine, and that the reader should "trust the order of magnitude more than the digit".
  Disk, network and service latencies there are p99; CPU and memory rows are means of a tight
  loop. `[verified: read in source]`
- **What changed between 2009 and 2026, to an order of magnitude** (S8 against T1; my comparison):
  a random main-memory reference is still about 100 ns; a round trip inside one zone is still a
  few hundred microseconds; a spinning-disk random read is still tens of milliseconds. Sequential
  memory reads and anything involving SSDs are roughly ten times faster or more than the 2009
  table suggests. The 2009 table has no SSD row at all. `[derived]`
- Dean also advises writing microbenchmarks to build intuition, and knowing the implementation of
  the building blocks: "If you don't know what's going on, you can't do decent
  back-of-the-envelope calculations!" (T1). `[verified: read in source]`

### 2.4 What real systems report (first-party figures)

- **Stack Overflow, one day (9 Feb 2016)** (S9): 209,420,973 HTTP requests at the load balancer,
  of which 66,294,789 were page loads; 504,816,843 SQL queries from HTTP requests; 5,831,683,114
  Redis hits; 3.08 TB total sent. Served by 9 primary web servers (11 including dev/meta),
  4 SQL servers, 2 Redis servers. The author describes the web tier as deliberately
  over-provisioned for "rolling builds, headroom, and redundancy". `[verified: read in source]`
- **Twitter, 2013** (S10): more than 500 million tweets a day, "about 5,700 Tweets a second, on
  average"; a one-second peak of 143,199 tweets per second on 3 August 2013 (Japan time), which
  the post calls about 25 times the steady state. `[verified: read in source]`
- **Facebook memcache, 2013** (S12): the installation handled "over a billion requests per second",
  and loading one popular page fetched an average of 521 distinct items from memcache.
  `[verified: read in source]`
- **Discord messages store** (S11): 12 Cassandra nodes in 2017; 177 nodes at the start of 2022
  holding trillions of messages; after migration, 72 ScyllaDB nodes with 9 TB of disk each
  (Cassandra nodes averaged 4 TB). `[verified: read in source]`
- **Google's worked example** (S1) is explicitly a made-up scale ("we chose big numbers"), not a
  report of real AdWords traffic. `[verified: read in source]`

### 2.5 How estimates go wrong

- **Averages hide peaks.** Twitter's one-second peak was about 25 times its daily average (S10).
  A system sized from users × actions ÷ seconds in a day is sized for the average.
  `[verified: read in source]` for the figures, `[derived]` for the conclusion.
- **Peaks have structure.** Slack reports "mini-peaks at the top of each hour and half hour" from
  reminders and scheduled automation, and a yearly pattern where the first working Monday after
  the holidays goes from the quietest time to one of the biggest days overnight, with cold client
  caches pulling extra data (I2 in the talks file). `[verified: read in source]`
- **Demand can exceed the worst case.** Pokémon GO's launch traffic reached 50 times the target,
  ten times the worst-case estimate of 5 times (I1 in the talks file).
  `[verified: read in source]`
- **Fan-out multiplies backend load.** One page load at Facebook meant an average of 521 cache
  fetches (S12). Stack Overflow's day shows about 2.4 SQL queries and about 28 Redis hits per HTTP
  request (S9, section 3.2). The request rate at the front door is not the rate the storage tier
  sees. `[verified: read in source]` for inputs, `[derived]` for ratios.
- **Fan-out also multiplies the chance of a slow response.** If each server is slow (over one
  second) for 1 request in 100 and a user request needs 100 servers in parallel, 63% of user
  requests take over a second. At 1 in 10,000 and 2,000 servers, almost one in five (S4).
  `[verified: read in source]`
- **"Requests per second" is a weak unit of capacity.** Google SREs report learning "the hard way"
  that queries differ widely in cost, that the mix changes with client and time of day, and that
  ratios which held once can shift gradually or suddenly with a software release. They prefer to
  express capacity in resources (CPU, memory) and to speak of the cost of a request (S2).
  `[verified: read in source]`
- **Ignoring variance.** Dean annotates his own 18 ms estimate as ignoring variance, "so really
  more like 30-60 ms, probably" (T1). An estimate from typical values understates by a factor of
  about two to three in his own example. `[verified: read in source]`
- **Stale reference numbers.** Section 2.3. `[derived]`
- **Units.** S1 and S8 both name unit handling as a source of error and give the same defence
  (scientific notation, carrying units). `[verified: read in source]` S1 itself mixes decimal
  conventions without comment: 100 TB ÷ 64 GB is given as 1,563 machines (decimal units), and
  4 TB ÷ 64 GB as 64 machines (the decimal result is 62.5). Its field list also gives "Three
  64-bit integers, 8 bytes" for `ad_id`, which reads as 24 bytes in total; the 2 KB round-up
  absorbs it. `[verified: read in source]` for the text, `[derived]` for the observation.
- **Plans built on forecasts are brittle.** The SRE book describes forecast-driven capacity plans
  as disrupted by small changes: an efficiency regression, faster adoption, a slipped hardware
  delivery, a changed performance goal (S3). This belongs mostly to the `capacity-headroom` page
  and is noted here only as the limit of what an estimate can promise.
  `[verified: read in source]`

### 2.6 When an estimate is good enough

- S1's implicit test: the estimate has done its job when it answers the design question in
  front of you (does this fit on one machine, which resource runs out first, how many machines of
  a standard shape). It moves on as soon as the answer is clear, even skipping a calculation ("we'll
  move straight to evaluating RAM"). `[verified: read in source]`
- S8's explicit test: within an order of magnitude. `[verified: read in source]`
- Dean's framing: the estimate identifies the most promising design; microbenchmarks and
  measurement come after (T1). `[verified: read in source]`
- No source opened gives a numeric rule for how much margin to add to an estimate. Stack Overflow
  names headroom as a reason for over-provisioning without a ratio (S9). Headroom policy is out of
  scope for this page. `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

**The "numbers everyone should know", by version.** All are single round figures with no stated
hardware, method or percentile; treat as order of magnitude for the year given.

| Operation | Norvig (S5), undated | Dean, PDF dated Mar 2009 (T2) | Dean, PDF dated Oct 2009 (T1) | Gist (S6), "~2012" |
|---|---|---|---|---|
| L1 cache reference | 0.5 ns | 0.5 ns | 0.5 ns | 0.5 ns |
| Branch mispredict | 5 ns | 5 ns | 5 ns | 5 ns |
| L2 cache reference | 7 ns | 7 ns | 7 ns | 7 ns |
| Mutex lock/unlock | 25 ns | 100 ns | 25 ns | 25 ns |
| Main memory reference | 100 ns | 100 ns | 100 ns | 100 ns |
| Compress 1K bytes with Zippy | not listed | 10,000 ns | 3,000 ns | 3,000 ns |
| Send 2K bytes over 1 Gbps network | 20,000 ns | 20,000 ns | 20,000 ns | 1K bytes: 10,000 ns |
| Read 4K randomly from SSD | not listed | not listed | not listed | 150,000 ns |
| Read 1 MB sequentially from memory | 250,000 ns | 250,000 ns | 250,000 ns | 250,000 ns |
| Round trip within same datacentre | not listed | 500,000 ns | 500,000 ns | 500,000 ns |
| Read 1 MB sequentially from SSD | not listed | not listed | not listed | 1,000,000 ns |
| Disk seek | 8,000,000 ns | 10,000,000 ns | 10,000,000 ns | 10,000,000 ns |
| Read 1 MB sequentially from network | not listed | 10,000,000 ns | not listed | not listed |
| Read 1 MB sequentially from disk | 20,000,000 ns | 30,000,000 ns | 20,000,000 ns | 20,000,000 ns |
| Packet California to Netherlands and back (Norvig: "US to Europe and back") | 150 ms | 150 ms | 150 ms | 150 ms |

Norvig's table also has "execute typical instruction: 1 nanosec". All cells
`[verified: read in source]`.

**Measured in late 2026** (S8; cloud VMs with 48 vCPUs on two providers, local SSD variants; most
cells one run per machine; disk, network and service latencies are p99, CPU and memory are means;
service rows exclude the network round trip). Rounded by the author for memorising.

| Operation | Latency | Throughput |
|---|---|---|
| Memory random read, 64 B, one thread | 150 ns | 20 GiB/s |
| Memory sequential read, one thread | 5 ns per 64 B | 30 GiB/s |
| Mutex lock + unlock (uncontended) | 10 ns | |
| System call | 100 ns | |
| SSD random read, 8 KiB, one thread | 200 μs | 5 GiB/s |
| SSD sequential durable write, 8 KiB | 40 μs | 3 GiB/s |
| HDD random read, 256 KiB | 25 ms | 100 MiB/s |
| HDD sequential read | 100 μs per 8 KiB | 200 MiB/s |
| Network, same zone | 250 μs | 3 GiB/s |
| Network, cross zone | 1 ms | 3 GiB/s |
| Network, cross region, same continent | 50 ms | |
| Network, cross Atlantic | 100 ms | |
| Network, US to Singapore | 200 ms | |
| Cache get (Memcached, Redis), plus one round trip | 25 μs | |
| Database primary-key query (MySQL, Postgres), plus one round trip | 40 μs | |
| Proxy request (HAProxy, Nginx), plus one round trip | 30 μs | |
| TLS 1.3 handshake, plus one round trip | 300 μs | |
| Blob storage regional read, 128 KiB | 100 ms | |

S8 cost figures (list prices, cheapest US region, averaged over two clouds, late 2026): 1 vCPU
about $30 a month on demand; 1 GB of memory about $2.5 a month; 1 GB of SSD about $0.15 a month;
1 GB of regional blob storage about $0.02 a month; internet egress about $0.1 per GB.
S8 compression ratios: logs 6 to 30 times, JSON RPC 5 to 13 times, English text 2 to 4 times
(range spans lz4 to zstd -19). All `[verified: read in source]`.

**Other sourced numbers.**

| Number | Source | Date | Conditions |
|---|---|---|---|
| 500,000 queries/s and 10,000 clicks/s | S1 | book 2018 | Assumed inputs of a teaching example, chosen to be large. Not real traffic. |
| Query log 86.4 TB/day, rounded to 100 TB | S1 | 2018 | 2 KB per entry, rounded up. |
| HDD about 200 IOPS for "a common 4 TB HDD" | S1 | 2018 | Stated as "might be able to sustain". |
| Standard machine: 16 cores, 64 GB RAM, 1 Gbps | S1 | 2018 | An assumption for the example. |
| About 25 ms per cross-datacentre consensus operation | S1 | 2018 | Datacentres "at least a few hundred kilometers apart"; an assumption. |
| 63% of requests over 1 s with 100-server fan-out | S4 | 2013 | Idealised model: each server over 1 s for 1 in 100 requests, independent. |
| Almost 1 in 5 over 1 s with 2,000 servers | S4 | 2013 | Same model at 1 in 10,000. |
| p99 10 ms for one leaf; 140 ms for all leaves; 70 ms for 95% of leaves | S4 | 2013 | "a real Google service", large fan-out, measured at the root. Table 1 and adjacent text. |
| 209,420,973 HTTP requests in a day; 66,294,789 page loads | S9 | 9 Feb 2016 | Whole Stack Exchange network at the load balancer. |
| 504,816,843 SQL queries; 5,831,683,114 Redis hits in that day | S9 | 9 Feb 2016 | SQL count is "from HTTP requests alone". |
| 9 primary web servers, 4 SQL servers, 2 Redis servers | S9 | Feb 2016 | Deliberately over-provisioned per the author. |
| About 500,000 concurrent websocket connections at peak | S9 | Feb 2016 | |
| Redis about 160 billion operations a month, every instance below 2% CPU | S9 | Feb 2016 | |
| Question page render 22.71 ms average | S9 | 9 Feb 2016 | Over 49,180,275 renders. |
| More than 500 million tweets/day; about 5,700/s average | S10 | Aug 2013 | Company statement. |
| Peak 143,199 tweets/s, about 25 times steady state | S10 | 3 Aug 2013 (JST) | One-second peak during a TV broadcast in Japan. |
| Over a billion memcache requests/s | S12 | 2013 | Whole Facebook installation. |
| 521 distinct memcache items per popular page load (average) | S12 | 2013 | "one of our popular pages". |
| 12 Cassandra nodes (2017); 177 nodes (start of 2022); 72 ScyllaDB nodes after | S11 | 2023 post | Messages cluster only. |
| 9 TB disk per ScyllaDB node; average 4 TB per Cassandra node | S11 | 2023 | Disk space per node, not data stored. |
| Historical message fetch p99 40 to 125 ms before, 15 ms after | S11 | 2023 | Cassandra versus ScyllaDB. |

### 3.2 Derived arithmetic (no source needed; inputs above)

- Seconds in a day: 86,400. Using 10^5 overstates the day by 15.7%, so a rate found by dividing
  by 10^5 is 13.6% low. Harmless for an order-of-magnitude answer; state it if the result sits
  near a threshold. `[derived]`
- 1 million events a day ≈ 11.6 a second (about 12). 1 billion a day ≈ 11,600 a second.
  `[derived]`
- Seconds in a year: 365 × 86,400 = 31,536,000, about 3.2 × 10^7. `[derived]`
- Twitter: 500,000,000 ÷ 86,400 = 5,787 a second, which matches the post's "about 5,700" for
  "more than 500 million". 143,199 ÷ 5,700 = 25.1. `[derived]`
- Stack Overflow, 9 Feb 2016: 209,420,973 ÷ 86,400 = 2,424 HTTP requests a second on average,
  or about 269 a second per primary web server (÷ 9). Page loads 767 a second. SQL 5,843 queries a
  second, 2.4 per HTTP request. Redis 67,496 hits a second, 27.8 per HTTP request. Total sent
  3.08 TB ÷ 86,400 s = 35.7 MB/s = 286 Mbps on average. Page loads are 32% of HTTP requests.
  These are daily averages; the post gives no peak request rate. `[derived]`
- Tail at Scale check: 1 − 0.99^100 = 0.634; 1 − 0.9999^2000 = 0.181. Both match S4. `[derived]`
- NALSD checks: 5 × 10^5 × 8.64 × 10^4 × 2 × 10^3 = 8.64 × 10^13 bytes = 86.4 TB (matches).
  1.02 × 10^6 ÷ 40 = 25,500 (matches). 4 × 10^12 ÷ 25,500 = 157 MB (matches). 16 Gbps ÷ 25,500 =
  627 kbps (source says 640). `[derived]`
- Dean's example: 30 × 10 ms + 30 × 256 KB ÷ 30 MB/s = 300 + 256 = 556 ms (slide says 560).
  Parallel: 10 + 8.5 = 18.5 ms (slide says 18). `[derived]`
- 2009 "read 1 MB sequentially from memory: 250,000 ns" implies 4 GB/s, which agrees with the
  "Memory BW is ~4 GB/s" on a later slide of T2. S8's 30 GiB/s for one thread in 2026 is about
  7 to 8 times that. `[derived]`
- 2009 "read 1 MB sequentially from disk: 20 to 30 ms" implies 33 to 50 MB/s. S8's HDD
  sequential 200 MiB/s is about 5 ms per MiB, and its local SSD 5 GiB/s is about 0.2 ms per MiB.
  `[derived]`
- Discord: 177 × 4 TB ≈ 708 TB of provisioned disk before, 72 × 9 TB = 648 TB after. Provisioned
  capacity only; the post does not state bytes stored. `[derived]`

---

## 4. Disagreements and open questions

1. **Who originated the latency table.** The gist credits Dean and says "originally by" Norvig.
   Norvig's table is undated on the page; Dean's earliest deck opened is March 2009. Not resolved.
   A page should say "popularised by Jeff Dean's 2009 talks, with an earlier form on Peter
   Norvig's site" and avoid claiming a first author.
2. **Dean's two 2009 decks disagree with each other** on mutex (100 ns versus 25 ns), Zippy
   compression (10,000 ns versus 3,000 ns) and 1 MB from disk (30 ms versus 20 ms). The dates are
   PDF creation metadata, not dates printed on the slides. A third deck often cited (Stanford,
   2010) returned 404 and was not read.
3. **Norvig versus Dean on disk seek**: 8 ms versus 10 ms.
4. **The gist is a moving target.** Its "~2012" label covers values first presented in 2009, and it
   now carries 2026 rows. The first-posted date (2012) is from memory. `[unverified: memory]`
5. **Same-datacentre round trip.** 500 μs in 2009 (T1, no conditions) against 250 μs p99 same-zone
   in 2026 (S8, cloud VMs). Same order of magnitude, different conditions; not a like-for-like
   trend.
6. **Requests per second as the unit.** The estimation method (S1, S8, interview practice) is built
   on request rates; S2 says request rate is a poor model of capacity once a service is real.
   These are reconcilable (rate for the first design, measured resource cost afterwards), but the
   page should say so. `[derived]`
7. **Peak-to-average ratios.** Only one first-party ratio was verified (Twitter, about 25 times for
   a one-second peak, an extreme event). No source opened gives a typical daily peak-to-average
   ratio for an ordinary service. Any rule of thumb such as "peak is 2 to 3 times average" is
   `[unverified: memory]` and must not be stated as sourced.
8. **Read:write ratios.** No source opened in this pass gives one. S12's introduction says users
   consume far more content than they create (read with the "dominated by fetching" sentence) but
   I did not capture a ratio. Stack Overflow gives counts of queries, not a read:write split.
   Open.
9. **What one database node can serve.** No source opened gives a defensible general figure. S8's
   40 μs is server-side time for a primary-key lookup, not a capacity. S9 shows 4 SQL servers
   handling about 5,800 queries a second on average at low CPU, which is one site's workload, not a
   limit. Treat any "a node handles N queries per second" as needing its own benchmark citation.
10. **S1 and S3 book years and S2's chapter author** are from memory or the library survey, not
    from the fetched pages.
11. **S8 is a personal project**, single-run measurements, re-measured over time. Its figures may
    change after the access date; quote with the "October-November 2026" label.
12. **Paid books** (S13 to S15) were not opened and support nothing. In particular the well-known
    Twitter timeline fan-out numbers in S15 are not verified here.

---

## 5. Further reading picks

1. **SRE Workbook ch. 12, "Introducing Non-Abstract Large System Design"** (S1). One chapter,
   roughly a 25-minute read (my estimate; the page states no length). The best free worked
   example of estimation driving a design through several iterations.
2. **napkin-math README** (S8). A single long page. Current measured numbers, costs and four short
   rules for doing the arithmetic.
3. **Dean and Barroso, "The Tail at Scale"** (S4). Seven pages. Why fan-out makes averages
   misleading.
4. **Nick Craver, "Stack Overflow: The Architecture - 2016 Edition"** (S9). A long blog post. A
   rare complete set of one day's real numbers to practise dividing by 86,400 on.
5. **Jeff Dean's LADIS 2009 keynote slides** (T1 in the talks file). The primary source for the
   latency table, with its date visible, plus the thumbnail example.
6. **SRE book ch. 21, section "The Pitfalls of 'Queries per Second'"** (S2). A few paragraphs.
   The counterweight: why request counts stop being a good model.
