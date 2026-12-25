# Research notes: "Bigger machine or more machines?" (written sources)

Researcher pass over written sources for step 29 of the path (slug `scale-up-or-out`), a decision
page: when a system runs out of capacity, move to a bigger machine (scale up) or spread over more
machines (scale out), and what each costs. Talks and first-party incident accounts are in the
companion file `talks-and-incidents.md`; its IDs (T-rows, I-rows) are used here for
cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Three web searches were used only
to find addresses; nothing is cited from a search digest. Where only part of a document was read
the level is `partial read` and the row says which part. Charts and diagrams did not survive text
extraction: nothing that lives only in a picture is cited. This matters for W1 (its scaling
curves were not seen; only table values and prose are used), W3 (its normalised bar charts were
not seen) and W6 (its latency and CPU graphs were not seen; only numbers in the prose are used).

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and none against the paths used: `www.usenix.org`, `arxiv.org`
  (allows `/pdf` and `/abs`), `docs.aws.amazon.com` (disallows only old dated API folders),
  `aws.amazon.com`, `letsencrypt.org`, `nickcraver.com`, `martinfowler.com`, `kubernetes.io`,
  `www.microsoft.com` (explicitly allows the uploads folder the paper sits in),
  `cloud.google.com` and `docs.cloud.google.com` (the first redirects to the second, which
  serves the page), `slack.engineering`, `www.infoq.com`.
- `motherduck.com`: content signals set to yes for search, AI input and AI training. Not a
  refusal.
- No robots file (not-found): `12factor.net`, `pricing.us-east-1.amazonaws.com` (the provider's
  documented bulk price list address), `files.usenix.org` (the host that serves USENIX PDFs after
  a redirect).
- **Refused, not read:**
  - `stackexchange.com`: the robots request was answered with an error status and a file that
    disallows everything and sets a content signal of no for AI training (X1).
  - `www.figma.com`: disallows AI clients by name for all but two pricing pages (X2).
  - `www.notion.com`: disallows two AI crawlers by name for the whole site, among other named
    bots. Read conservatively as a refusal under the project's rule. The article was downloaded
    in the same batch before the robots file had been inspected; the file was deleted unread and
    nothing from it is used (X3).
  - `b0.p.awsstatic.com` (the data feed behind the provider's pricing web page): the robots
    request itself was answered 403. Not fetched; the documented bulk price list was used
    instead (W8).
  - `www.amd.com`: no answer to the robots request. Not retried (X4).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say scale up or vertical scaling for a bigger machine, and scale out or
horizontal scaling for more machines. These notes use "scale up" and "scale out". "vCPU" is a
cloud provider's unit; on the Intel instances cited it is one hardware thread, two per core.
Spelling is British; product names keep their own.

**What this page must not repeat or decide.** Load balancing mechanics (17), caches (16, 27),
read replicas (28), sharding a database (30), capacity headroom (58), cost in general (59) and
redundancy (51) belong to other pages. They appear here only where a source draws the boundary:
several sources say the database is the part that is hard to spread (W5, W10, I3, T1), and that
is where step 30 starts.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W14 (fourteen), plus T1 and I1 to I3 in the talks file. The gate (three) is met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | "Scalability! But at what COST?" | Frank McSherry, Michael Isard, Derek G. Murray | HotOS XV, May 2015 | https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf (served from `files.usenix.org`) | 1 | `full text read` | The whole six-page paper (five of text, one of references) as extracted text, including tables 1 to 5. The scaling curves in figures 1, 5 and 6 were not seen; their captions and the prose about them were. |
| W2 | "A General Theory of Computational Scalability Based on Rational Functions" | Neil J. Gunther | arXiv 0808.1431, version 2, August 2008 | https://arxiv.org/pdf/0808.1431 | 1 | `partial read` | Abstract, section 1, section 2 (Amdahl's law, Gustafson's speedup, the universal scalability law and its table of application classes), and the start of section 5 with its proof and interpretation of the three latency terms. The queueing proofs in sections 3 and 4 and the appendices were not read. |
| W3 | "Scale-up vs Scale-out for Hadoop: Time to rethink?" | Raja Appuswamy, Christos Gkantsidis, Dushyanth Narayanan, Orion Hodson, Antony Rowstron (Microsoft Research) | ACM SoCC 2013 | The authors' employer's copy: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/a20-appuswamy.pdf | 1 | `partial read` | Abstract, introduction, the job-size evidence in section 2, the hardware and price paragraph around table 3, the map and shuffle discussion in section 4, the cloud pricing paragraph in section 5.1 and the opening of "Limitations to scale-up". The Hadoop optimisations in section 3 and the per-job results were not read. |
| W4 | "The LMAX Architecture" | Martin Fowler | 12 July 2011 | https://martinfowler.com/articles/lmax.html | 2 | `partial read` | The summary, the overall-structure passage with the throughput figure and its footnote on hardware, "Keeping it all in memory", the passages on restart, snapshots, replicas and failover, and the closing section. The Disruptor internals were skimmed, not read closely. |
| W5 | "On Designing and Deploying Internet-Scale Services" | James Hamilton (Windows Live Services Platform) | LISA '07, November 2007 | https://www.usenix.org/legacy/event/lisa07/tech/full_papers/hamilton/hamilton.pdf | 1 | `partial read` | The "Overall Application Design" tenets on redundancy and fault recovery and on the commodity hardware slice, and the items "Avoid single points of failure" and "Partition the service". The operations, deployment and monitoring sections were not read. |
| W6 | "The Next Gen Database Servers Powering Let's Encrypt" | Josh Aas, James Renken | 21 January 2021 | https://letsencrypt.org/2021/01/21/next-gen-database-servers | 1 | `full text read` | The whole post. Its graphs were not seen. |
| W7 | "Stack Overflow: The Architecture - 2016 Edition" | Nick Craver (then at Stack Overflow) | 17 February 2016 | https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/ | 1 | `partial read` | From the top through the daily statistics, the hardware list, the web tier, service tier, Redis, search and the first half of the database section. The rest (libraries, deployment, closing) was not read. Screenshots were not seen. |
| W8 | Amazon EC2 bulk price list, region US East (N. Virginia) | Amazon Web Services | publication date in the file: 2026-12-24 | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/us-east-1/index.csv | 1 | `partial read` | The file is about 300 MB. It was streamed once and only rows for the `m7i`, `r7i`, `x8i`, `x2iedn`, `u-` and `u7i` families were kept; of those, on-demand Linux rows with shared tenancy and no bundled software were tabulated. Every other row was discarded unread. |
| W9 | "Amazon EC2 instance types: memory optimized" (specifications tables) | Amazon Web Services | undated page, fetched 2026-12-25 | https://docs.aws.amazon.com/ec2/latest/instancetypes/mo.html | 1 | `partial read` | The list of families and the rows of the performance table (memory, processor, vCPUs, cores, threads per core) for the `r8i`, `x8i`, `x2iedn`, `u-` and `u7i` families. Networking and storage tables not read. |
| W10 | "Change the instance type for your Amazon EC2 instance" and its parent page "Amazon EC2 instance type changes" | Amazon Web Services | undated, fetched 2026-12-25 | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/change-instance-type-of-ebs-backed-instance.html and https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html | 1 | `partial read` | The parent page in full; on the child page the "Considerations" list and the first steps of the procedure. The compatibility page it links was not opened. |
| W11 | "Memory-optimized machine family for Compute Engine" | Google Cloud | undated, fetched 2026-12-25 | https://cloud.google.com/compute/docs/memory-optimized-machines (served from `docs.cloud.google.com`) | 1 | `partial read` | The X5 and X4 series overviews, their limitations lists and machine-type tables. The M-series sections were not read. |
| W12 | "What is Amazon EC2 Auto Scaling?" | Amazon Web Services | undated, fetched 2026-12-25 | https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html | 1 | `partial read` | The opening definition, the worked example of group sizes and the feature list. Pricing and getting-started sections not read. |
| W13 | "Horizontal Pod Autoscaling" | Kubernetes documentation | undated, fetched 2026-12-25 | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ | 1 | `partial read` | The opening definition of horizontal against vertical scaling, "How does a HorizontalPodAutoscaler work" with the algorithm and its defaults, and the passages on the stabilisation window and tolerance. The metrics API and worked configuration examples were not read. |
| W14 | "The Twelve-Factor App", factors VI "Processes" and VIII "Concurrency" | Adam Wiggins | first published about 2011; the pages carry no date | https://12factor.net/processes and https://12factor.net/concurrency | 2 | `full text read` | Both pages in full. |
| W15 | "Big Data is Dead" | Jordan Tigani (MotherDuck) | 7 February 2023 | https://motherduck.com/blog/big-data-is-dead/ | 2 | `partial read` | The section "The Big Data Frontier keeps receding" and scattered sentences on data sizes found by keyword. An essay by a vendor founder with a product to sell; used only for its dated statements about instance sizes, each checked against W8 or W9 where possible. |

### Not accessed

| ID | Candidate | Why it is not used |
|----|-----------|--------------------|
| X1 | Stack Exchange's public performance page (live counts of servers and load) | `could not access`: the host's robots file disallows everything and says no to AI training. Not fetched. W7 is the 2016 account by an engineer on his own site. |
| X2 | Figma engineering posts on growing out of its largest single database instance | `could not access`: the robots file disallows AI clients by name. What I recall of them is `model memory` and supports nothing. |
| X3 | Notion, "Herding elephants: lessons learned from sharding Postgres at Notion" | `could not access`: the robots file disallows named AI crawlers for the whole site. Downloaded before the file was inspected, deleted unread. `model memory`; supports nothing. |
| X4 | A processor maker's specification pages for current server processors (cores per socket) | `could not access`: the host did not answer. Core counts in these notes come from the cloud tables (W9, W11) and the server in W6 only. |
| X5 | Gene Amdahl, "Validity of the single processor approach to achieving large scale computing capabilities", AFIPS 1967 | Not opened: no copy on the author's or publisher's open pages was located. `model memory`. The formula used here is Gunther's statement of it (W2). |
| X6 | Mark Hill and Michael Marty, "Amdahl's Law in the Multicore Era", IEEE Computer 2008 | `could not access`: the address guessed on the first author's university page returned not-found; not pursued. Supports nothing. |
| X7 | Martin Abbott and Michael Fisher, *The Art of Scalability* (paid book, in the library survey) | `model memory`. Not opened. Supports nothing. |
| X8 | Google Cloud's VM pricing page | Fetched, but the prices are filled in by script and did not appear in the page text. Nothing cited. |
| X9 | Neil Gunther's own site pages on the universal scalability law | Not fetched: the arXiv paper (W2) states the model in the author's words. |

---

## 2. Findings

### 2.1 What the choice is and why it exists

- A system that has run out of capacity has two moves. Give the same work a bigger machine, or
  divide the work over more machines. The twelve-factor text states the reason the second move
  must exist at all: a single process or virtual machine can only grow so far, so an application
  has to be able to span several machines (W14, "Concurrency") `[verified: read in source]`.
  **Quote for checking:** "an individual VM can only grow so large (vertical scale)".
- The Kubernetes documentation defines the two the same way: horizontal scaling answers load by
  running more copies; vertical scaling gives more memory or processor to the copies already
  running (W13) `[verified: read in source]`.
- The older orthodoxy, stated by Hamilton in 2007, was to scale out on cheap machines. His four
  reasons: clusters of commodity servers cost much less than the few large servers they replace;
  processor speed was outgrowing disk speed, so a small server was better balanced; power rises
  much faster than linearly with clock speed; and a small server takes a smaller share of the
  service with it when it fails (W5) `[verified: read in source]`. He gives the commodity
  machine of the time as dual socket, two to four cores, 1,000 to 2,500 US dollars (W5)
  `[verified: read in source]`.
- Two of those four reasons depend on the price and size of hardware in 2007. Sections 2.2 and 3
  show both have moved: one rented machine now offers hundreds of cores, and within a family
  the rental price is proportional to size. The fourth reason (failure takes a smaller share)
  has not moved `[derived]`.

### 2.2 How far one machine goes today

- Largest single cloud instances listed on 2026-12-25. AWS: an instance with 1,920 vCPUs on 960
  cores and 32,768 GiB of memory; several with 896 vCPUs and 16,384 to 32,768 GiB; an 8th
  generation memory-optimised family that tops out at 384 vCPUs and 6,144 GiB (W9)
  `[verified: read in source]`. Google Cloud: bare-metal instances up to 2,064 vCPUs and
  49,152 GB of memory in one series, and up to 1,920 vCPUs and 32,768 GB in another (W11)
  `[verified: read in source]`.
- These giants have strings attached. Google's documentation says its two largest series are
  bare metal only and that live migration is not supported on them (W11)
  `[verified: read in source]`. So maintenance on the host is an outage for that machine unless
  a second one stands by `[derived]`.
- A general-purpose family is far smaller at the top: the 7th generation Intel general-purpose
  family on AWS ends at 192 vCPUs and 768 GiB (W8) `[verified: read in source]`.
- An owned server, 2020: Let's Encrypt's database machines are two-socket servers with 64 cores
  (128 threads), 2 TB of memory and 24 NVMe drives of 6.4 TB each, replacing machines with 24
  cores and 1 TB (W6) `[verified: read in source]`. That is 153.6 TB of raw flash in one 2U
  chassis `[derived]`.
- An in-memory system on one thread, 2011: the LMAX trading platform ran its core business logic
  on a single thread, entirely in memory, at a benchmarked 6 million orders per second on a
  dual-socket quad-core server with 32 GB of memory (W4) `[verified: read in source]`. Fowler's
  closing judgement is that most business systems need far less and so have headroom on one
  machine (W4) `[verified: read in source]`.
- How the frontier moved: Tigani notes that the only instance on offer when EC2 launched in 2006
  had one core and 2 GB of memory (W15) `[verified: read in source]`; that figure itself was not
  checked against a provider page.
- Data sizes are usually smaller than assumed. At two production analytics clusters the median
  job input was under 14 GB, and on a third about nine jobs in ten read under 100 GB (W3,
  citing other studies; 2013) `[verified: read in source]`.

### 2.3 The price curve

- Within one instance family the on-demand price is exactly proportional to size. In the AWS
  price list published 2026-12-24 for US East (N. Virginia), Linux, the general-purpose family
  costs 0.0504 US dollars per vCPU-hour at every size from 2 vCPUs (0.1008 dollars an hour) to
  192 vCPUs (9.6768 dollars an hour) (W8) `[verified: read in source]` for the two prices,
  `[derived]` for the per-vCPU rate. One 192-vCPU machine costs the same as 96 two-vCPU machines
  `[derived]`.
- The premium appears only at the extremes. In the 8th generation memory-optimised family the
  rate is flat up to 256 vCPUs and 4,096 GiB, and the largest size (384 vCPUs, 6,144 GiB, 48.7444
  dollars an hour) costs about 16 per cent more per unit than the sizes below it (W8)
  `[verified: read in source]` for prices, `[derived]` for the percentage. The 32,768 GiB
  instance with 896 vCPUs is 360.9869 dollars an hour (W8) `[verified: read in source]`, about
  263,500 dollars for a 730-hour month `[derived]`, and its memory costs about a third more per
  GiB than the ordinary memory-optimised family (0.0110 against 0.0083 dollars per GiB-hour)
  `[derived]`.
- Tigani makes the same claim in prose: in the cloud a whole-server instance costs eight times
  an eighth-of-a-server instance, so cost is linear in size up to very large sizes (W15)
  `[verified: read in source]`. W8 confirms it for the families checked.
- Owned hardware is not linear. In W3 (prices at August 2013) a four-socket 32-core server with
  512 GB of memory cost about 25,000 dollars, against about 19,000 for eight and 38,000 for
  sixteen four-core workstation-class machines, before the network switch the cluster needs
  (W3) `[verified: read in source]`. The big machine cost more than eight small ones with the
  same core count and less than sixteen `[derived]`.
- The page should not say "bigger machines cost disproportionately more" as a general law. The
  honest statement from these sources: rented, the price is proportional until the very top of
  a family, where a premium of tens of per cent appears; bought, a large multi-socket server
  carried a premium in 2013 (W3) and in 2007 (W5, stated without numbers) `[derived]`.

### 2.4 What scaling up cannot fix

- **One machine is one failure.** Hamilton: even a mainframe with redundant parts is not
  reliable enough alone; redundancy is required for the highest availability, and even four
  nines on a single system is hard (W5) `[verified: read in source]`. Every single-machine
  account read here in fact runs more than one machine for this reason: Let's Encrypt keeps
  several replicas of its one database (W6); Stack Overflow could serve from one web server and
  ran nine, giving "rolling builds, headroom, and redundancy" as the reasons (W7); LMAX keeps
  several copies of its single-threaded processor fed with the same input and fails over between
  them (W4) `[verified: read in source]` for all three. Scaling up for capacity and running
  spares for availability are separate decisions (the second is step 51's) `[derived]`.
- **A ceiling exists.** Section 2.2 gives today's. Slack's account is of reaching it: the
  database host holding a large customer reached the largest hardware available and kept hitting
  that host's limits (I3) `[verified: read in source]`. Let's Encrypt says plainly that hardware
  progress is what has let it avoid splitting its database "so far" (W6)
  `[verified: read in source]`.
- **Resizing needs a stop.** On EC2 an instance must be stopped before its type can be changed;
  the documentation tells the reader to plan for downtime, says the stop and change may take a
  few minutes plus the application's own start-up, and notes that the instance moves to new
  hardware and may lose its public address (W10) `[verified: read in source]`. Let's Encrypt
  avoided the stop by a different route: it brought the new machine up as a replica and then
  promoted it to primary (W6) `[verified: read in source]`.
- **More cores are not always more speed.** See the Roblox incident (I4): doubling cores from 64
  to 128 on two-socket machines made a contended workload worse. The universal scalability law
  (2.6) predicts this for work that fights over shared state (W2)
  `[verified: read in source]`.

### 2.5 What scaling out requires

- **Work that divides, and no state on one machine.** The twelve-factor text asks for processes
  that are stateless and share nothing, with anything that must persist kept in a backing store
  such as a database. It rules out sticky sessions (session data held in one process's memory
  with later requests routed back to it) and says such data belongs in a store with expiry
  (W14, "Processes") `[verified: read in source]`. Hamilton says the same from the operations
  side: prefer stateless implementations, do not tie clients to particular servers, and scaling
  out is easy when machines of a class are interchangeable (W5) `[verified: read in source]`.
- **Something to spread load.** Hamilton: balance over a group of servers able to take the load;
  static assignment of work to servers suffers from skew over time (W5)
  `[verified: read in source]`. EC2 Auto Scaling registers and deregisters instances with a load
  balancer as they come and go (W12) `[verified: read in source]`. Mechanics are step 17's.
- **Stateful stores are the hard part.** Hamilton calls database scaling one of the hardest
  problems in designing such services and notes that databases are often the single point of
  failure (W5) `[verified: read in source]`. The pattern in W6 and W7 follows from this: the
  stateless web tier is spread over interchangeable machines, while the database stays on one
  large primary with replicas. Stack Overflow in 2016: eleven web servers, but each SQL Server
  cluster had one primary taking nearly all the load, on machines with 384 GB or 768 GB of
  memory (W7) `[verified: read in source]`. Splitting the data itself is step 30.
- **Overheads the single machine does not pay.** W1 lists three: the programming model that
  makes parallelism possible restricts which algorithms can be expressed; cluster hardware trades
  per-core speed for capacity; and the system adds its own costs (serialisation, memory
  management, networking) (W1, section 5) `[verified: read in source]`. W3 names the
  communication cost directly: one of its sort jobs was dominated by the shuffle between
  machines on the cluster and by the map phase on the single server, where shuffling was cheap
  (W3) `[verified: read in source]`.
- **Coordination between the machines.** In the Kinesis incident (I1) every front-end server
  kept a thread for every other server, so adding servers raised the load on all of them.

### 2.6 Why adding machines gives less than proportional gain

- **Amdahl's law.** If a fraction σ of a job cannot be divided, the speed-up on p processors is
  p / (1 + σ(p − 1)), which approaches 1/σ however many processors are added (W2, section 2.1)
  `[verified: read in source]`.
- **Gustafson's reply.** Amdahl assumes the job is fixed. If the work grows with the number of
  processors, near-linear speed-up is recovered in theory; Gunther notes that truly linear
  speed-up has proved hard in practice (W2, section 2.2) `[verified: read in source]`. For a web
  system this is the hopeful case: more users bring more independent requests `[derived]`.
- **The universal scalability law.** Gunther adds a second penalty: relative capacity on p
  processors is p / (1 + σ(p − 1) + κp(p − 1)). σ measures contention (waiting in a queue for
  something that is done one at a time). κ measures coherency (the cost of keeping copies of
  data consistent, which involves exchanges between pairs, so it grows with the square of p)
  (W2, section 2.3 and section 5) `[verified: read in source]`.
- With κ above zero the curve has a peak, at p = √((1 − σ)/κ), and beyond it adding processors
  lowers total throughput; Gunther calls this retrograde (W2) `[verified: read in source]`.
  **Quote for checking:** "beyond p∗ the throughput becomes retrograde".
- His table sorts workloads: read-only queries and parallel text search are near ideal; work
  needing locks or sequencing is contention-limited; work on shared writable data, with updating
  database records and reservation systems as examples, pays both penalties (W2, table 1)
  `[verified: read in source]`. This is the theory behind 2.5's observation that stateless tiers
  spread easily and stores do not `[derived]`.
- The law applies to cores inside one machine as well as to machines in a cluster: his examples
  include cache coherency in a multiprocessor and inconsistent state between cluster nodes (W2)
  `[verified: read in source]`. So neither move escapes it; scaling up meets it as lock and
  memory contention (I4), scaling out as network coordination (I1) `[derived]`.
- **Scalable is not the same as fast.** W1's central point: a system can show an excellent
  scaling curve because it carries overhead that happens to parallelise. Its example is one
  computation before and after an optimisation; the optimised version scales worse and is faster
  at every size (W1, section 1) `[verified: read in source]`. The paper proposes asking what
  hardware a system needs before it beats one competent thread (W1)
  `[verified: read in source]`.
  **Quote for checking:** "any system can scale arbitrarily well with a sufficient lack of care
  in its implementation".

### 2.7 Measured accounts

Single machine matching or beating clusters:

- W1 (2015): twenty PageRank iterations over a graph of 1.47 billion edges took 300 seconds on
  one thread of a 2014 laptop reading from SSD. Published figures for cluster systems on the same
  graph: 857 seconds (Spark, 128 cores), 596 (Giraph, 128 cores), 419 (GraphX, 128 cores), 249
  (GraphLab, 128 cores) (W1, tables 1 and 2) `[verified: read in source]`. With a better edge
  ordering the single thread took 110 seconds in memory, faster than all of them (W1, table 4)
  `[verified: read in source]`. For connected components a single-threaded union-find took 15
  seconds where the two fastest cluster systems took 242 and 251 on 128 cores (W1, table 5)
  `[verified: read in source]`.
- Conditions the page must carry with those numbers: graph workloads only; cluster times are
  the systems' own published figures, not reruns; the authors say the comparisons are "neither
  perfect nor always fair"; the data fits on one machine (under 6 GB for that graph); and the
  paper grants that such systems may offer things a laptop cannot, naming integration, high
  availability and security (W1) `[verified: read in source]`.
- W3 (2013): on eleven Hadoop jobs, one 32-core server beat an eight-machine cluster with the
  same total cores on nine jobs and came within 11 per cent on the other two; against sixteen
  machines it gave better performance per dollar on every job (W3) `[verified: read in source]`.
  Conditions: the authors first modified Hadoop to suit one machine; jobs were below terabyte
  scale; and they state that beyond some job-specific size the cluster wins. In their sort test
  all three set-ups handled 50 GB, and the single server could not go far past 100 GB (W3)
  `[verified: read in source]`; the exact crossover was in a chart I did not see.
- W6 (2020): one scale-up step. After moving the primary database to the larger server, median
  API request time fell from about 90 ms to about 9 ms, primary CPU use from over 90 per cent to
  about 25 per cent, and average query time from about 0.45 ms to about 0.15 ms (W6)
  `[verified: read in source]`. The same change also replaced SATA SSDs with NVMe, so the gain
  is not from cores and memory alone (W6) `[verified: read in source]`. The authors' reason for
  one database: fewer moving parts is better for security, reliability and maintenance; their
  stated cost: the machines are "quite expensive" and the move was a sizeable project (W6)
  `[verified: read in source]`.
- W7 (2016): Stack Overflow served 209 million HTTP requests a day, 66 million of them page
  loads, from 11 web servers, 4 SQL Server machines, 2 Redis servers, 3 tag-engine servers, 3
  search servers and 4 load balancers, and by the author's account needed one web server to
  carry the load (W7) `[verified: read in source]`. That is an average of about 2,400 requests a
  second `[derived]`; the peak is not given.

Systems that had to scale out are in the talks file: Slack's database tier (I3, T1).

### 2.8 Elastic scaling, at a high level

- An autoscaling group has a minimum, a maximum and a desired number of machines; policies move
  the desired number with demand inside those bounds, and failed machines are replaced (W12)
  `[verified: read in source]`.
- The Kubernetes autoscaler runs a control loop, every 15 seconds by default. It sets the number
  of copies to the current number times the ratio of the measured metric to its target, rounded
  up, and does nothing if that ratio is within a tolerance of 1 (0.1 by default) (W13)
  `[verified: read in source]`.
- It is deliberately slower going down than up: scale-down uses the highest recommendation of
  the last five minutes by default, to stop the count flapping when the metric wobbles (W13)
  `[verified: read in source]`.
- Elastic scaling is a scale-out technique. Changing a machine's size means a stop (W10), so it
  cannot follow demand minute by minute `[derived]`.
- It only works for the tier that meets 2.5's conditions, and it adds its own machinery, which
  can fail under the very load it exists for (I2) `[derived]`.

### 2.9 Failure modes and defences (pointers)

Full accounts are in the talks file. In brief:

- Adding machines crossed a per-machine limit that grew with fleet size (I1). Defence there:
  fewer, larger machines, alarms on the limit, and cells that keep each group inside a tested
  size.
- An autoscaler read a misleading signal and removed machines during an incident, then asked for
  more than the provisioning system could deliver (I2).
- A bigger machine made contention worse (I4).
- A design that put each customer on one database host ran out of host (I3).

---

## 3. Numbers

Each with source, date and conditions.

| Number | Source | Date | Conditions |
|--------|--------|------|------------|
| 1,920 vCPUs, 960 cores, 32,768 GiB: largest instance in the AWS memory-optimised table | W9 | page as of 2026-12-25 | Specification table. This size did not appear among the on-demand rows kept from W8, so no price is given for it. |
| 2,064 vCPUs, 49,152 GB: largest Google Cloud machine type in the page | W11 | page as of 2026-12-25 | Bare metal; no live migration. |
| 0.1008 and 9.6768 US dollars per hour for 2 and 192 vCPUs of the same general-purpose family | W8 | price list published 2026-12-24 | On-demand, Linux, shared tenancy, US East (N. Virginia). Other regions and commitment discounts differ. |
| 48.7444 dollars per hour for 384 vCPUs and 6,144 GiB; 21.0077 for 192 vCPUs and 3,072 GiB of the same family | W8 | 2026-12-24 | Same conditions. |
| 360.9869 dollars per hour for 896 vCPUs and 32,768 GiB | W8 | 2026-12-24 | Same conditions. |
| About 25,000 dollars for one 32-core, 512 GB server; about 19,000 and 38,000 for 8 and 16 four-core machines | W3 | prices at August 2013 | Purchase prices, switch not counted. |
| 9 of 11 jobs faster on one 32-core server than on 8 machines; other two within 11 per cent | W3 | 2013 | Modified Hadoop, SSDs on both sides, jobs below terabyte scale. |
| 300 s on one thread against 857, 596, 419 and 249 s on 128 cores | W1 | 2015 | Twenty PageRank iterations, graph of 41.7 million nodes and 1.47 billion edges; cluster figures as published by others. |
| 15 s against 242 and 251 s on 128 cores | W1 | 2015 | Connected components, same graph; a different algorithm on the single thread. |
| 6 million orders per second on one thread | W4 | 2011 | In-memory business logic only, benchmark on a 3 GHz dual-socket quad-core server with 32 GB. Input and output handling runs on other threads. |
| 24 cores and 1 TB replaced by 64 cores and 2 TB; median API time about 90 ms to about 9 ms; CPU over 90 per cent to about 25 per cent | W6 | upgrade in late 2020, post January 2021 | One primary database; storage changed from SATA SSD to NVMe at the same time. |
| 209,420,973 HTTP requests in a day; 11 web servers, 4 SQL Server machines | W7 | 9 February 2016 | One named day. By the author's account one web server could carry it. |
| 15 s loop, 0.1 tolerance, 5 minute scale-down window | W13 | docs as of 2026-12-25 | Defaults; all configurable. |
| 1,000 to 2,500 dollars: a commodity server | W5 | 2007 | Dual socket, 2 to 4 cores. Historical only. |

Derived arithmetic, labelled as derived:

- Price per vCPU-hour in the general-purpose family: 0.1008 / 2 = 9.6768 / 192 = 0.0504 dollars.
  Ratio of the two prices: 96, equal to the ratio of sizes. `[derived]` from W8.
- Premium at the top of the memory-optimised family: 48.7444 / (2 × 21.0077) = 1.16. `[derived]`
- 360.9869 × 730 hours ≈ 263,500 dollars a month. `[derived]`
- Amdahl with σ = 0.05: ceiling 1/0.05 = 20 times. At 16 processors 16 / 1.75 ≈ 9.1 times; at
  64, 64 / 4.15 ≈ 15.4 times. `[derived]` from the formula in W2; σ = 0.05 is my illustrative
  choice, not a measurement.
- Universal scalability law with σ = 0.05 and κ = 0.001: peak at √(0.95 / 0.001) ≈ 31
  processors, where capacity is 31 / 3.43 ≈ 9.0 times one processor; at 64 processors
  64 / 8.18 ≈ 7.8 times, lower than at 31. `[derived]`; both parameters are illustrative.
- Stack Overflow's day: 209,420,973 / 86,400 ≈ 2,424 requests a second on average. `[derived]`
- Let's Encrypt: 64 / 24 ≈ 2.7 times the cores; 24 × 6.4 TB = 153.6 TB raw. `[derived]`
- W1: 857 / 300 ≈ 2.9, so the 128-core Spark figure is about three times slower than one
  thread; 249 / 110 ≈ 2.3 for the best cluster figure against the tuned single thread.
  `[derived]`

---

## 4. Disagreements and open questions

- **Hamilton (2007) against the single-machine accounts (2011 to 2023).** Hamilton says commodity
  clusters are much cheaper than large servers; W3, W6, W7 and W15 argue one large machine is
  often enough and often cheaper to run. They do not contradict on availability: all of them
  keep spare machines. The disagreement is about capacity and price, and the hardware changed
  between them. The page should date both.
- **Is the cloud price curve linear?** W8 says yes within a family and no at the extreme top.
  Only one provider, one region and one pricing model were read. Committed-use discounts, other
  providers and owned hardware today were not checked.
- **How representative is W1?** Graph processing is a favourable case for a single machine
  (poor locality punishes distribution). The paper says so. It should not be stretched into a
  claim about request-serving systems.
- **No measured universal-scalability parameters for a real system were read.** The σ and κ
  values in section 3 are illustrative. Gunther's books and site have fitted examples; not
  opened.
- **Could not verify:** current per-socket core counts from a processor maker (X4); the 2006
  instance size in W15 against a provider page; the crossover size in W3 (chart only); any
  statement about how often a resize can be done without a stop on other providers or on managed
  databases (not researched); whether W7's server counts still hold (X1 refused; the 2016 post is
  ten years old).
- **Not researched:** memory hot-add, live resize of containers or virtual machines on
  hypervisors that allow it. The Kubernetes page lists vertical autoscaling as a separate topic
  that was not opened.

---

## 5. Further reading picks

1. McSherry, Isard and Murray, "Scalability! But at what COST?" (W1). Six pages. The shortest
   corrective to the idea that a scaling curve is a performance result.
2. Let's Encrypt, "The Next Gen Database Servers Powering Let's Encrypt" (W6). About 1,200 words.
   A plain account of choosing one big database and what the upgrade bought.
3. Nick Craver, "Stack Overflow: The Architecture - 2016 Edition" (W7). About 3,000 words. A
   large site's full hardware list with a day's traffic.
4. Neil Gunther, "A General Theory of Computational Scalability Based on Rational Functions"
   (W2). Sections 1, 2 and 5 are readable in fifteen minutes and give Amdahl's law and the
   universal scalability law in the author's own statement; the proofs can be skipped.
5. Appuswamy and others, "Scale-up vs Scale-out for Hadoop: Time to rethink?" (W3). Thirteen
   pages. Measured cost and performance on both sides, with a section on where scale-up stops.
6. The Twelve-Factor App, "Processes" and "Concurrency" (W14). Two short pages. What an
   application must give up to be spread across machines.
