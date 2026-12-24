# Research notes: "What can one machine do?" (written sources)

Researcher pass over written sources for step 10 of the path, a building block page
(slug `one-machine`). Talks, slide decks and incidents are in `talks-and-incidents.md`
(IDs T1 to T5 and I1 to I3 there). Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and its text
(converted with `w3m -dump` or `pdftotext -layout`) was read directly, not through a summarising
tool. Where only some sections or keyword-matched passages were read, the level is `partial read`
and the row says which parts. Images, charts and figures were not seen. Nothing is claimed as read
unless it was. Two sites refused the request; they were not retried by any other route and are
logged as `could not access`.

**Reuse.** The latency tables and per-machine figures already sourced for `estimate-load` are not
repeated here. They are referenced as EL-S1, EL-S8, EL-S9 (rows S1, S8, S9 of
`research/estimate-load/written-sources.md`) and EL-T1, EL-T2 (Jeff Dean's two 2009 decks in
`research/estimate-load/talks-and-incidents.md`). They were not re-opened in this pass.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple arithmetic or logic of my own from verified inputs.

Quotations are short, in quote marks, and are **for the fact checker to match against the source,
not for the page**.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | "The USE Method" | Brendan Gregg | page footer "Last updated: 24-Aug-2017"; the page says the method was published in 2012 | https://www.brendangregg.com/usemethod.html | 1 | partial read | Intro, Summary, "Does Low Utilization Mean No Saturation?", Resource List, Functional Block Diagram, Interconnects, Metrics (both tables), In Practice, Software Resources, Suggested Interpretations, Cloud Computing, Strategy, and the first paragraphs of Apollo. The rest of Apollo, Other Methodologies, Conclusion and Acks were not read. The flowchart image was not seen. |
| W2 | "USE Method: Linux Performance Checklist" | Brendan Gregg | not captured | https://www.brendangregg.com/USEmethod/use-linux.html | 1 | partial read | Only the table rows for CPU, memory, network and storage utilisation and saturation (keyword-matched), and footnote 2. |
| W3 | "CPU Utilization is Wrong" | Brendan Gregg | 9 May 2017 | https://www.brendangregg.com/blog/2017-05-09/cpu-utilization-is-wrong.html | 1 | partial read | From the start through "What performance monitoring products should tell you" (first lines). The remaining sections and comments were not read. Two diagrams are images, not seen. |
| W4 | "Active Benchmarking" | Brendan Gregg | not captured | https://www.brendangregg.com/activebenchmarking.html | 1 | partial read | Opening, Summary, Passive Benchmarking, Active Benchmarking, up to the Examples heading. |
| W5 | "Scalability! But at what COST?" (HotOS XV) | Frank McSherry, Michael Isard, Derek G. Murray | May 2015 | https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf (USENIX open-access copy; the lead author's own post of 15 Jan 2015 is at https://www.frankmcsherry.org/graph/scalability/cost/2015/01/15/COST.html, of which only the opening was read) | 1 | full text read | All five pages of text and Tables 1 to 5. Figures 1, 5 and 6 are charts; only their captions and the sentences describing them were read. References not read closely. |
| W6 | "How to Quantify Scalability: The Universal Scalability Law (USL)" | Neil J. Gunther | page undated; cites work from 1993 to 2019 | http://www.perfdynamics.com/Manifesto/USLscalability.html | 1 | partial read | Introduction and sections 1 (the model, the three Cs, theoretical justification, applicability), 2 (how to use it) and 3 (tools). Section 4 (presentations) and the bibliography were not read. The four small charts A to D are images; only their captions were read. |
| W7 | "Queueing Systems" (lecture notes) | Ivo Adan, Jacques Resing, Eindhoven University of Technology | dated 26 March 2015 on the title page | https://www.win.tue.nl/~iadan/queueing.pdf (the first author's own university page) | 1 | partial read | Table of contents; section 3.3 (performance measures) and the opening of 3.4 (Little's law); section 4.3 (mean performance measures of the M/M/1 queue); the end of 4.4 with Table 4.1. Chapters 5 onward (M/M/c, M/G/1 and the rest) were not read. |
| W8 | "Introduction to Queueing Theory and Stochastic Teletraffic Models" | Moshe Zukerman, City University of Hong Kong | arXiv 1307.2968, version 27, 15 March 2025 | https://arxiv.org/pdf/1307.2968 (the author's own free textbook) | 1 | partial read | Title page and preface opening; chapter 17 "Kingman's Formula" (one page). Nothing else in the book was read. |
| W9 | "The C10K problem" | Dan Kegel | first written 1999; footer "Last updated: 5 February 2014 (minor correction: 28 May 2019)" | http://www.kegel.com/c10k.html | 1 | partial read | The opening, the contents list, "I/O Strategies" overview, strategy 1 (level-triggered readiness, with select, poll, /dev/poll, kqueue), strategy 2 (edge-triggered, epoll) and strategy 4 (one thread per client). Strategies 3, 5, 6 and the sections on limits, kernel issues and examples were not read. |
| W10 | "Rules of Thumb in Data Engineering" (technical report MS-TR-99-100) | Jim Gray, Prashant Shenoy, Microsoft Research | December 1999, revised March 2000 | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ms_tr_99_100_rules_of_thumb_in_data_engineering.pdf (the authors' employer's research site) | 1 | partial read | Title page, abstract, the storage section (magnetic disk figures, reducing disk accesses, tape, price ratios) and the numbered summary of storage rules. The two-column extraction interleaves lines. The Amdahl, networking and caching sections were only skimmed by keyword and support no claim. |
| W11 | "Amazon EBS volume types" (EBS User Guide) | Amazon Web Services | read 2026-12-24; page carries no date | https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html | 1 | full text read | The whole page as served: SSD table and footnotes, multi-AZ table, HDD table, previous-generation table. |
| W12 | "About Local SSD disks" (Compute Engine documentation) | Google Cloud | "Last updated 2026-12-17 UTC" | https://cloud.google.com/compute/docs/disks/local-ssd | 1 | partial read | The introduction to Local SSD performance and three tables: Titanium SSD limits (first rows), NVMe limits by disk count, SCSI limits by disk count. The rest of the long page was not read. |
| W13 | "Amazon EC2 High Memory (U-1) Instances" (product page) | Amazon Web Services | read 2026-12-24; page carries no date | https://aws.amazon.com/ec2/instance-types/high-memory/ | 1 | partial read | The overview lines and the "Product Details" table. A customer testimonial on the page mentions a future 32 TB figure; that is a customer's statement about a planned product and is not used. |
| W14 | `pthread_create(3)` Linux manual page | Linux man-pages project (maintained page) | not captured | https://man7.org/linux/man-pages/man3/pthread_create.3.html | 1 | partial read | Only the NOTES paragraph on default thread stack size and the example's `ulimit -s` output. |
| W15 | "The Next Gen Database Servers Powering Let's Encrypt" | Josh Aas, James Renken | 21 January 2021 | https://letsencrypt.org/2021/01/21/next-gen-database-servers | 1 | full text read | Whole post. Four charts are images, not seen; the figures used are in the prose and the table. |
| W16 | "1 million is so 2011" | WhatsApp (unsigned) | 6 January 2012 | https://blog.whatsapp.com/1-million-is-so-2011 | 1 | full text read | Whole post (it is short). |
| W17 | "Stack Overflow: The Hardware - 2016 Edition" | Nick Craver | 29 March 2016 (date from the URL) | https://nickcraver.com/blog/2016/03/29/stack-overflow-the-hardware-2016-edition/ | 1 | partial read | Only the server specification lists (SQL servers, web servers, service, Redis, others; keyword-matched). Prose and photographs not read. |
| W18 | "Inside NGINX: How We Designed for Performance & Scale" | Owen Garrett, NGINX | 10 June 2015 | https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale | 1 (first-party, and a vendor describing its own product) | partial read | "Setting the Scene", "Why Is Architecture Important?", the worker-process passages, "A Blocking State Machine" (opening) and "Why Is This Faster than a Blocking, Multiprocess Architecture?". The configuration-reload sections were not read. |
| W19 | "The LMAX Architecture" | Martin Fowler | 12 July 2011 (date from memory; not captured from the page) | https://martinfowler.com/articles/lmax.html | 2 | partial read | The introduction, footnote 4, "Keeping it all in memory" (opening), "Tuning performance" (first paragraph), the mechanical-sympathy passage on cache and main memory, and the closing section's lines on memory. Keyword-matched; the Disruptor sections were not read. |
| W20 | wrk2 README | Gil Tene | not dated | https://github.com/giltene/wrk2 (raw `README.md` fetched) | 2 | partial read | The introduction and the closing note on latency measurement and "Coordinated Omission". Usage sections and sample output not read. |
| W21 | *Systems Performance*, 2nd ed. | Brendan Gregg | 2020 (from memory) | paid book, not opened | 2 | model memory | Nothing opened. Supports no claim. |
| W22 | *Performance Modeling and Design of Computer Systems* | Mor Harchol-Balter | 2013 (from memory) | paid book, not opened | 2 | model memory | Nothing opened. Supports no claim. |

Failed fetches (not retried by another route):

- `queue.acm.org/detail.cfm?id=2413037` (Gregg, "Thinking Methodically about Performance", ACM
  Queue, 2012): HTTP 403 with a block page. `could not access`. W1 is the author's own account of
  the same method and is used instead; W1 itself says the method "was published in ACMQ".
- `queue.acm.org/detail.cfm?id=1563874` (Adam Jacobs, "The Pathologies of Big Data", ACM Queue,
  2009, the usual citation for sequential disk outrunning random memory access): HTTP 403 with a
  block page. `could not access`. No claim rests on it.
- A Microsoft Research address guessed for Jim Gray's 1997 "five-minute rule" report: HTTP 404.
  `could not access`. W10 (same author, 1999) was read instead.
- `brendangregg.com/slides.html`: HTTP 404 (a guessed address; the slides were found from his
  methodology page instead, see T1).
- `blog.whatsapp.com/1-million` (a guess at the earlier "1 million" post that W16 refers to): the
  page served only site navigation, no post. `could not access`. The 1 million figure is used only
  as W16 itself reports it.

Gate: tier 1 or 2 sources at `full text read` or `partial read`: W1 to W20 (twenty), of which
three are full text. **Gate met.**

---

## 2. Findings

Grouped to match the building-block anatomy.

### 2.1 What it is and the problem it solves (In plain words)

- A server is a small set of resources that work is queued for. Gregg's generic list for a server
  is CPUs, memory capacity, network interfaces, storage devices (both I/O and capacity),
  controllers and interconnects (W1). `[verified: read in source]`
- He separates two kinds of resource: one that services requests and can queue them (a disk doing
  I/O, a CPU), and one that is a capacity that fills (memory, disk space). A storage device is
  both. "Both types can become a system bottleneck" (W1). `[verified: read in source]`
- A worked design method checks one workload against each resource in turn and the first to run
  out is the constraint (EL-S1, already used on the `estimate-load` page).
  `[verified: read in source]` in the earlier pass.
- Why the yardstick matters: McSherry, Isard and Murray compared published results of distributed
  graph systems with simple single-threaded programs on a 2014 laptop and found that many systems
  never beat the single thread on any configuration reported (W5). Their opening epigraph, from
  Paul Barham, is "You can have a second computer once you've shown you know how to use the first
  one." (W5; for checking). `[verified: read in source]`
- The same paper explains why this happens: a system can "scale" well because it carries overhead
  that is itself parallelisable; removing the overhead makes it faster everywhere and makes the
  scaling curve look worse (W5, Figure 1 caption and text). `[verified: read in source]`
- One company's stated reason for staying on one database machine: Let's Encrypt runs its
  certificate authority "against a single database in order to minimize complexity", accepts that
  the machines must therefore be powerful, and says hardware advances have let it avoid splitting
  the database so far (W15, January 2021). `[verified: read in source]`

### 2.2 How it works: the four resources and what exhausts each

**Processor.**

- What the operating system reports as CPU utilisation is the time the CPU was not running the
  idle thread. It counts time the processor was stalled waiting for memory as busy (W3).
  `[verified: read in source]`
- Gregg's explanation: processors have become much faster than main memory, so waiting on memory
  makes up much of what is called CPU utilisation; the gap levelled out around 2005 at about
  3 GHz and since then processors have grown by adding cores and threads, which puts more demand
  on memory (W3). `[verified: read in source]`
- His measure of real progress is instructions per cycle. His example system showed 0.78 on a
  processor whose top rate is 4.0, which he describes as running at 19.5% of top speed (W3; one
  example machine, 2017). `[verified: read in source]`
- CPUs can be interrupted (pre-empted) at almost any moment, which is why they tolerate high
  utilisation better than disks, which cannot be interrupted mid-operation (W1).
  `[verified: read in source]`

**Memory.**

- Memory is a capacity resource: utilisation is the space used, and saturation shows as paging or
  swapping (W1 metrics table: "anonymous paging or thread swapping"). `[verified: read in source]`
- Going to main memory is itself slow in processor terms; processors have several levels of cache,
  each much faster, so code and data that stay in cache run far faster (W19, reporting the LMAX
  team's reasoning; W3 agrees). `[verified: read in source]`
- The orders of magnitude (cache reference about 0.5 ns, main memory reference about 100 ns) are
  in EL-T1 and EL-S8 and are not repeated here.

**Disk, and why sequential beats random.**

- Gray and Shenoy give the mechanism for a spinning disk in one sentence: a random access costs a
  seek, half a rotation and then the transfer; a sequential transfer has no seek, and a whole-track
  transfer has no rotational wait (W10). `[verified: read in source]`
- Their 1999 figures for one disk: access time about 10 milliseconds, which they convert to about
  120 kilobyte-sized accesses a second, against a sequential transfer rate of about 25 MB a second
  (W10). `[verified: read in source]`
- Their consequence: disk accesses are the scarce thing, so systems cache hot pages in memory and
  turn random writes into sequential log writes. "caching, transaction logging, and log-structured
  file systems convert random writes into sequential writes" (W10; for checking).
  `[verified: read in source]`
- They also state the trend that makes this worse over time for spinning disks: capacity grows
  about 100 times a decade while throughput grows about 10 times, so the ratio of capacity to
  accesses per second rises and "disk accesses become more precious" (W10).
  `[verified: read in source]`
- They note that hot data of 1990 "has migrated to RAM", because 1990 disk cost more per megabyte
  than 1999 memory (W10). `[verified: read in source]` This is the origin of the habit of holding
  the working set in memory. `[derived]`
- Solid-state drives removed the seek but not the gap to memory. EL-S8 (measured late 2026) has an
  SSD random read at about 200 microseconds p99 against a memory random read at about 150 ns.
  `[verified: read in source]` in the earlier pass; ratio in section 3.2. `[derived]`
- A disk is two resources: operations per second and space. Cloud block storage makes this
  explicit by selling operations per second, throughput and size as three separate limits per
  volume (W11). `[verified: read in source]`

**Network.**

- Network interface utilisation is throughput over maximum bandwidth; saturation shows as drops
  and overruns (W1). `[verified: read in source]`
- Kegel's 1999 arithmetic is the classic statement that the hardware was already enough for ten
  thousand clients on one machine and the software design was the limit: a 1,000 MHz machine with
  2 GB of memory and a gigabit card, shared by 20,000 clients, leaves each "50KHz, 100Kbytes, and
  50Kbits/sec" (W9; for checking). `[verified: read in source]`
- Connections are also a counted resource: file descriptors and sockets have limits that must be
  raised. WhatsApp's 2012 post lists the kernel settings it raised (maximum sockets, maximum
  files) to hold over two million connections (W16). Gregg lists file descriptor capacity as a
  software resource to check (W1). `[verified: read in source]`

### 2.3 How it works: throughput, latency and what happens near the limit

- Definitions from the queueing notes: the sojourn time is "the waiting time plus the service
  time" (W7; for checking). That is the response time a caller sees. Throughput is the rate of
  completed work. `[verified: read in source]` for the first sentence, `[derived]` for the mapping
  to engineering terms.
- Little's law relates the three averages: mean number in the system equals arrival rate times
  mean time in the system, E(L) = λE(S) (W7). `[verified: read in source]`
- **The simplest queueing result (M/M/1).** One server, random (Poisson) arrivals at rate λ,
  exponentially distributed service times with mean 1/μ, served in order, unlimited queue.
  Utilisation is ρ = λ/μ. Then the mean time in the system is

  E(S) = (1/μ) / (1 − ρ)

  and the mean wait before service is E(W) = (ρ/μ) / (1 − ρ) (W7, section 4.3, equation 4.9 and
  the line after it). `[verified: read in source]`
- In words: mean response time is the service time divided by the idle fraction. `[derived]`
- The notes' own Table 4.1, with mean service time 1: mean wait is 1 at ρ = 0.5, 4 at 0.8, 9 at
  0.9 and 19 at 0.95 (W7). `[verified: read in source]`
- The notes state the cause: both quantities "grow to infinity as ρ approaches unity" and the
  behaviour "is caused by the variation in the arrival and service process" (W7; for checking).
  They add that this behaviour is "characteristic of almost every queueing system" (W7; for
  checking). `[verified: read in source]`
- The table also gives the chance of a long wait: at ρ = 0.9 the probability of waiting more than
  5 service times is 0.55, and more than 10 is 0.33 (W7, Table 4.1). `[verified: read in source]`
- **Kingman's formula** generalises this to any arrival and service distributions, as an
  approximation in heavy traffic (ρ close to 1): mean wait ≈ (ρ / (1 − ρ)) × ((c_a² + c_s²) / 2) ×
  E[S], where c_a and c_s are the coefficients of variation (standard deviation over mean) of the
  gaps between arrivals and of the service times (W8, chapter 17, equation 502).
  `[verified: read in source]`
- What Kingman adds for the reader: waiting scales with variability as well as with utilisation.
  With both coefficients equal to 1 it gives the M/M/1 wait above; with perfectly regular service
  (c_s = 0) and random arrivals it gives half of that. `[derived]` (W8 sets the consistency with
  the Pollaczek-Khinchine formula as an exercise and does not work it.)
- These are results for the **mean**, for **one** server, in **steady state**, with an
  **unlimited** queue. Neither source read gives the multi-server case in the part I read (W7
  chapter 5 covers M/M/c and was not read). A machine with many cores behaves like several
  servers and the knee comes later; that statement is `[unverified: memory]` here and needs W7
  chapter 5 or another source before it goes on the page.
- **The practitioner's threshold.** Gregg: 100% utilisation is usually a bottleneck; "High
  utilization (eg, beyond 70%) can begin to be a problem" (W1; for checking) for two reasons. A
  long averaging interval hides short bursts at 100%, and resources that cannot be interrupted,
  such as hard disks, show queueing delays that "become more frequent and noticeable" past 70%
  (W1). `[verified: read in source]` His 2012 slides give 60% for I/O resources (T1). The two
  numbers are both rules of thumb from the same author.
- His example of the averaging trap: a customer with CPU saturation whose monitoring never showed
  more than 80%, because it reported five-minute averages while utilisation hit 100% for seconds
  at a time (W1). `[verified: read in source]`
- Saturation is the queue: "the degree to which the resource has extra work which it can't
  service, often queued" (W1; for checking). Any non-zero saturation can be a problem (W1).
  `[verified: read in source]`
- **Beyond one resource: the Universal Scalability Law.** Gunther's model for throughput X at
  load or processor count N is X(N) = γN / (1 + α(N − 1) + βN(N − 1)). γ is the ideal linear
  slope, α is contention (waiting for shared resources) and β is coherency (the delay to keep
  data consistent between the parts) (W6, equation 3 and section 1.2).
  `[verified: read in source]`
- With β = 0 and γ = 1 the model reduces to Amdahl's law and throughput approaches a ceiling of
  1/α. With β above zero throughput peaks at N = √((1 − α)/β) and then falls as more is added
  (W6, equation 4 and the text after it). `[verified: read in source]`
- Gunther says the model needs "at least half a dozen data points" from a load test and warns that
  it is a regression model, not a prediction of failures: when data diverge, stop and find out why
  (W6, sections 2.1 and 2.2). `[verified: read in source]`
- This is why adding cores to one machine is not linear either, and it is the bridge to the later
  scaling pages. `[derived]`

### 2.4 How it works: concurrency models, by what they wait on

- Kegel frames the choice as two questions: whether one thread issues many I/O calls, and what
  code controls each client. The combinations he lists include many clients per thread with
  non-blocking I/O and readiness notification, many clients per thread with asynchronous I/O, and
  one client per thread with blocking I/O (W9). `[verified: read in source]`
- **A thread per client** lets read and write block, and each client then costs a whole thread
  stack. Kegel's arithmetic for 32-bit machines: with a 2 MB stack, virtual memory runs out at
  512 threads when 1 GB is addressable; the cures he gives are smaller stacks or a 64-bit
  processor (W9; written when 32-bit was normal). `[verified: read in source]`
- On Linux today the default thread stack size follows the stack resource limit when the program
  starts, and is 2 MB on most architectures if that limit is unlimited; the manual page's example
  shows a limit of 8 MB (W14). `[verified: read in source]` This is reserved address space, not
  memory touched; the manual page does not say how much is resident. `[derived]`
- **An event loop** has one thread wait on many connections at once by asking the kernel which are
  ready (select, poll, epoll, kqueue). Kegel notes poll gets slow at a few thousand descriptors
  because most are idle and all are scanned, which is what epoll and kqueue fix (W9).
  `[verified: read in source]`
- The weakness of an event loop is anything that blocks the one thread. Kegel: reading from disk
  blocks if the page is not in memory, non-blocking mode has no effect on disk files, and then
  "all clients must wait" (W9; for checking). `[verified: read in source]` Fowler reports the same
  rule from LMAX: a slow external call on the single thread halts all order processing (W19).
  `[verified: read in source]`
- NGINX's own account of why it uses an event loop: a thread or process per connection is simple,
  but each one uses memory and must be switched on and off the cores; performance degrades when
  memory is exhausted or I/O load causes many context switches. Its workers are single-threaded,
  one per core, each handling many connections without blocking, so context switches are rare
  (W18). `[verified: read in source]` It claims "hundreds of thousands" of connections per worker
  with tuning, with no measurement given; a vendor's statement about its own product (W18).
- In the blocking model a worker "spends most of its time 'blocked' – waiting for the client"
  (W18; for checking). That is the first-principles point: threads are held while waiting on the
  network or disk, not while computing. `[verified: read in source]` for the quote, `[derived]`
  for the framing.
- **The single-thread extreme.** LMAX ran all business logic on one thread, entirely in memory, at
  a reported 6 million orders a second; Fowler says simple sequential in-memory code reaches
  10,000 transactions a second without effort and 100,000 with well-factored code (W19; benchmark
  conditions in section 3.1). `[verified: read in source]`

### 2.5 What it costs (to stay on one machine)

- One machine is one failure. Let's Encrypt runs replicas beside its single primary (W15). The
  availability cost of one machine is the subject of later steps; no source in this pass
  quantifies it. `[verified: read in source]` for the first sentence.
- Big machines are expensive: Let's Encrypt says of its new database servers "The equipment is
  quite expensive" and the migration was "a sizable undertaking" (W15; for checking). No price is
  given. `[verified: read in source]`
- There is a ceiling you rent or buy up to: section 3.1 gives the largest memory size on one cloud
  product page read (W13). `[verified: read in source]`
- The opposite cost, from W5: a distributed system may need many cores only to match one thread.
  The authors list reasons a high figure can still be acceptable (integration with an existing
  ecosystem, high availability, security) (W5). `[verified: read in source]`

### 2.6 How it fails, and how each failure shows itself

- CPU saturation shows as run-queue length or scheduler latency (W1); on Linux, the `r` column of
  `vmstat 1` exceeding the CPU count (W2). `[verified: read in source]`
- Memory exhaustion shows as paging and swapping before anything errors (W1); on Linux, the
  `si`/`so` columns of `vmstat 1` (W2). `[verified: read in source]`
- Disk saturation shows as a wait queue and high wait time; on Linux, `iostat -xz 1` `%util` for
  utilisation and queue size above 1 or high `await` for saturation (W1, W2).
  `[verified: read in source]`
- Network saturation shows as drops, overruns and retransmits (W1, W2).
  `[verified: read in source]`
- Errors can hide as slowness, because failed operations are retried (W1).
  `[verified: read in source]`
- An average hides the failure: the five-minute-average case above (W1).
- A real case of a single database server near its processor limit: Let's Encrypt's old primary
  averaged over 90% CPU in the week before replacement, and the median API request took about
  90 ms; on the new server CPU sat at about 25% and the median was about 9 ms (W15).
  `[verified: read in source]` The post does not separate the effect of lower utilisation from
  the effect of faster hardware, so it illustrates the queueing result and does not prove it.
  `[derived]`
- Real incidents of whole-processor exhaustion are in `talks-and-incidents.md` (I1).

### 2.7 Finding a machine's real limit

- **USE method**: "For every resource, check utilization, saturation, and errors." (W1; for
  checking). It is meant for early in an investigation, to find systemic bottlenecks, and its
  author says it solves "about 80% of server issues with 5% of the effort" (W1; his own estimate,
  not a measurement). `[verified: read in source]`
- He also says what it misses: caches are left out, and a system can have more than one problem,
  so the first one found may not be the one that matters (W1). `[verified: read in source]`
- In cloud environments the limit may be an imposed cap (CPU, memory, network, storage I/O limits
  per tenant or container), and each cap is checked the same way (W1). W11 and W12 show such caps
  as published tables. `[verified: read in source]`
- **A load test, done actively.** Gregg: run the benchmark for a long time in a steady state, and
  while it runs use other tools to find "the true limiter of the benchmark" (W4; for checking).
  The test to apply to any published result is whether its author can say why it was X and not 2X
  (W4). `[verified: read in source]`
- His warning on careless tests: "you benchmark A, but actually measure B, and conclude you've
  measured C" (W4; for checking). `[verified: read in source]`
- **The load generator can lie about latency.** Tene: a generator that sends the next request only
  after the last response returns stops measuring exactly when the server is slow, an effect he
  calls coordinated omission. His fix is to send at a constant rate and time each response from
  when the request should have been sent (W20). `[verified: read in source]`
- **Fit a curve to the test.** Gunther's law takes six or more measured points and estimates where
  throughput will peak (W6). `[verified: read in source]`
- Report capacity in resources as well as request rate; Google's caution on requests per second is
  already on the `estimate-load` page (EL-S2 there).

---

## 3. Numbers

### 3.1 Sourced numbers

Latency orders of magnitude (cache, memory, SSD, disk, network) are in
`research/estimate-load/written-sources.md` section 3.1, from EL-T1, EL-T2 (2009) and EL-S8
(measured October to November 2026). Reuse those; they are not repeated here.

| Number | Source | Date | Conditions |
|---|---|---|---|
| Mean M/M/1 wait in units of service time: 1 at ρ = 0.5; 4 at 0.8; 9 at 0.9; 19 at 0.95 | W7, Table 4.1 | notes dated 2015 | A mathematical result, not a measurement. One server, Poisson arrivals, exponential service, unlimited queue, steady state. |
| P(wait > 5 service times) = 0.04, 0.29, 0.55, 0.74 at ρ = 0.5, 0.8, 0.9, 0.95 | W7, Table 4.1 | 2015 | Same model. |
| "beyond 70%" utilisation can begin to be a problem | W1 | page updated 2017 | Rule of thumb, stated for long averaging intervals and for resources that cannot be interrupted, such as hard disks. |
| "about 80% of server issues with 5% of the effort" | W1 | 2017 | The author's own estimate of the USE method's reach. |
| Instructions per cycle 0.78 on a processor capable of 4.0 | W3 | May 2017 | One production system measured for 10 seconds with `perf stat`. |
| One disk: about 10 ms access, about 120 kilobyte accesses/s, about 25 MB/s sequential, over 70 GB, 45 minutes to scan | W10 | December 1999 | Spinning disks of that year. Historical. |
| Storage capacity grows 100× a decade; device throughput 10× a decade | W10 | 1999 | The authors' trend rules for spinning disks, stated in 1999. |
| 1999 prices: 36 GB disk $1,200; 1 GB memory about $2,400; memory about 100 times disk per GB by their rule | W10 | 1999 | Named vendor list prices of the day. Historical. |
| 20,000 clients on a 1,000 MHz, 2 GB, gigabit machine costing about $1,200 leaves 50 KHz, 100 KB and 50 kbit/s each | W9 | written 1999 to 2001 | Kegel's arithmetic, not a measurement. |
| cdrom.com served 10,000 clients at once over gigabit Ethernet | W9 | 1999 | As reported by Kegel; not a first-party statement. |
| 512 threads exhaust 1 GB of address space at 2 MB of stack each | W9 | early 2000s | 32-bit Linux. Historical. |
| Default thread stack 2 MB on most architectures when the stack limit is unlimited; otherwise the stack limit (example shows 8 MB) | W14 | read 2026-12-24 | Linux, NPTL threading. Address space, not resident memory. |
| 2,277,845 open sockets on one server; CPU 41.9% idle; 27 GB memory free | W16 | 6 January 2012 | One WhatsApp chat server: 24 logical CPUs (Xeon X5675 at 3.07 GHz), about 103 GB physical memory, FreeBSD 8.2, Erlang R14B03. Mostly idle long-lived connections. |
| Earlier milestone of 1 million connections on one server | W16 | 2011, as reported in the 2012 post | The earlier post itself was not reached. |
| One database server: 2 × AMD EPYC 7542, 64 cores / 128 threads, 2 TB memory, 24 × 6.4 TB NVMe at 3,200 MB/s read and write each | W15 | January 2021 | Let's Encrypt primary database (MariaDB, InnoDB), Dell R7525, 2U. |
| Previous generation: 24 cores / 48 threads, 1 TB memory, 24 × 3.8 TB SATA SSD at 560/540 MB/s | W15 | before late 2020 | Same role. |
| CPU over 90% before, about 25% after; median API request about 90 ms before, about 9 ms after; mean query about 0.45 ms before, about 0.15 ms after | W15 | September 2020 changeover | Read from prose; charts not seen. Serving certificates for more than 235 million websites. |
| NVMe "~5.7x faster" than the SATA SSDs it replaced | W15 | 2021 | Vendor sequential ratings of the two named drive models (3,200 against 560 MB/s). |
| Stack Overflow web servers: 11 machines, each 2 × 12-core E5-2690v3, 64 GB memory | W17 | March 2016 | Use with the request counts in EL-S9. |
| Stack Overflow primary SQL servers: 2 machines with 2 × 12 cores and 384 GB; 2 with 2 × 8 cores and 768 GB, on NVMe SSD | W17 | March 2016 | Same. |
| 6 million orders a second on one thread | W19, footnote 4 | benchmark reported 2011 | "a 3Ghz dual-socket quad-core Nehalem based Dell server with 32GB RAM"; in-memory business logic only, no database call in the path. As reported by Fowler from LMAX. |
| 10,000 transactions a second from plain sequential in-memory code; about 100,000 with well-factored code | W19 | 2011 | LMAX's experience as reported by Fowler. JVM. |
| Single-threaded PageRank, 20 iterations, on a graph of 1.47 billion edges: 300 s from SSD, 275 s from memory; published systems on 128 cores took 249 s to 857 s | W5, Tables 1 and 2 | 2015 | "a high-end 2014 laptop" against other papers' reported cluster times. Graph analytics only. |
| With a better edge order: 110 s from memory | W5, Table 4 | 2015 | Same. |
| Connected components: 15 s on one thread with union-find; 242 s and 251 s on 128 cores with label propagation | W5, Table 5 | 2015 | Same graph. Different algorithm, which is the paper's point. |
| A provisioned SSD network volume: up to 256,000 operations/s and 4,000 MiB/s; general-purpose up to 80,000 operations/s and 2,000 MiB/s; under 500 microseconds average for 16 KiB operations on the top tier | W11 | read 2026-12-24 | AWS EBS `io2`/`io2a` and `gp3`/`gp3a`, per volume, published maximums on suitable instance types. |
| A throughput HDD network volume: 500 operations/s at 1 MiB each, 500 MiB/s | W11 | read 2026-12-24 | AWS EBS `st1`. Previous-generation magnetic: 40 to 200 operations/s. |
| One local NVMe SSD: 170,000 read and 90,000 write operations/s, 660 and 350 MiB/s; 32 of them: 3,200,000 and 1,600,000 operations/s | W12 | page updated 2026-12-17 | Google Cloud Local SSD, 375 GiB each, published limits by disk count. |
| Largest memory on the product page read: 6,144 GiB with 448 logical processors, 100 Gbps network | W13 | read 2026-12-24 | AWS EC2 High Memory U-1 family only. Not the largest machine available anywhere; other families and vendors were not surveyed. |

### 3.2 Derived arithmetic (inputs above)

- M/M/1 response time as a multiple of service time is 1/(1 − ρ): 2 at 50%, 3.3 at 70%, 5 at 80%,
  10 at 90%, 20 at 95%, 100 at 99%. This is wait plus one service time, which matches W7's
  Table 4.1 (1, 4, 9, 19 for the wait alone). `[derived]`
- Going from 80% to 90% utilisation adds 12.5% more work and doubles mean response time.
  `[derived]`
- Kingman with c_a = c_s = 1 gives ρ/(1 − ρ) × E[S], the M/M/1 wait. With c_s = 0 and c_a = 1 it
  gives half of that. `[derived]`
- Gray and Shenoy's 1999 disk: 120 random kilobyte reads a second is about 0.12 MB/s against
  25 MB/s sequential, about 200 times. With 8 KB pages at about 100 a second it is 0.8 MB/s, about
  30 times. The ratio depends on the size of each random read. `[derived]`
- EL-S8 (late 2026): SSD random read about 200 μs against memory random read about 150 ns is a
  ratio of about 1,300. A 2009 disk seek of 10 ms against a 100 ns memory reference (EL-T1) is
  100,000. `[derived]`
- Thread stacks: 10,000 threads at 2 MB is 20 GB of address space; at 8 MB it is 80 GB. Address
  space reserved, not memory used. `[derived]`
- WhatsApp 2012: about 103 GB of physical memory over 2,277,845 sockets is at most about 45 KB a
  connection for everything on the machine; with 27 GB free, about 33 KB. An upper bound that
  includes the operating system and the application, not a per-socket cost. `[derived]`
- Let's Encrypt: 24 × 6.4 TB is 153.6 TB raw; 3,200 ÷ 560 is 5.7, matching the post. Core count
  rose 2.7 times (24 to 64). `[derived]`
- EBS: 256,000 operations × 16 KiB is 4,000 MiB/s, which is why the table ties the maximum to that
  I/O size. `[derived]`
- Google Local SSD: 660 MiB/s ÷ 170,000 is about 4 KiB an operation. `[derived]`
- W5: 128 cores taking 249 s against one thread taking 110 s. `[derived]` comparison only; the
  hardware and code differ, as the authors say.

---

## 4. Disagreements and open questions

1. **Where the knee is.** W7's mathematics has no knee: the curve is smooth and the multiple is
   already 2 at 50%. W1 says trouble can begin beyond 70%, T1 (same author, 2012) says 60% for I/O
   resources. These are judgments about where the slope becomes painful, for one unbroken
   resource. The page should give the formula and present 60 to 70% as a practitioner's rule of
   thumb with its author named.
2. **One server versus many.** M/M/1 is one server. A machine with many cores, or a pool of
   threads, is closer to M/M/c, where waiting stays low until higher utilisation. I did not read
   that chapter of W7. The claim is `[unverified: memory]` until someone reads W7 chapter 5.
3. **Real arrivals are not Poisson and real service times are not exponential.** W8 covers that
   with Kingman's approximation, which holds in heavy traffic only. Neither source read says how
   good the approximation is at moderate load; W8 leaves it as a simulation exercise.
4. **"Sequential disk beats random memory".** The usual source (Jacobs, ACM Queue, 2009) could not
   be accessed. Nothing read supports that specific claim. Do not put it on the page.
5. **Utilisation has two definitions.** W1 notes that utilisation can mean time busy or proportion
   of capacity used, and under the second 100% means no more work is accepted. W3 adds that CPU
   busy time includes time stalled on memory. A page that says "70% CPU" should say which.
6. **Event loop versus threads is not settled by anything read.** W9 (to 2014) and W18 (2015, a
   vendor) favour events for many connections. Kegel himself notes thread support was improving
   and 64-bit removes the address-space limit. No source read covers current lightweight threads
   or coroutines. Treat any claim about them as unsourced.
7. **Published device limits are caps, not measurements.** W11, W12 and W13 are vendor maximums
   under stated conditions. W15's drive figures are manufacturer ratings. Only EL-S8 and W16 are
   measurements, each of one configuration.
8. **Single-machine record figures are narrow.** W16 is idle long-lived connections; W19 is
   in-memory logic with no I/O in the path; W5 is graph analytics on a laptop. None is a general
   "requests per second per machine". The `estimate-load` notes already record that no defensible
   general figure was found.
9. **Dates not captured from the page:** W19's publication date, W2, W4 and W14 dates. W9's
   content is mostly from 1999 to 2006 despite the 2014 footer.
10. **Gunther's law** is one author's model, widely used; the theorems he cites are in papers not
    opened. The page should present it as a model to fit, as he does.
11. **The largest machine.** Only one product family page was read (W13). The page must not say
    "the largest server has X".

---

## 5. Further reading picks

1. **Brendan Gregg, "The USE Method"** (W1). One web page, roughly a 15-minute read (my estimate;
   the page states no length). The checklist the page teaches, from its author.
2. **McSherry, Isard and Murray, "Scalability! But at what COST?"** (W5). Five pages. The best
   short argument for measuring against one machine first.
3. **Adan and Resing, "Queueing Systems", chapters 3 and 4** (W7). About ten pages of the free
   lecture notes. The M/M/1 result with its derivation and Table 4.1.
4. **Dan Kegel, "The C10K problem"** (W9). One long page, dated but still the clearest map of
   threads versus readiness notification.
5. **Let's Encrypt, "The Next Gen Database Servers Powering Let's Encrypt"** (W15). A short post.
   A real single database server, its specification and what happened at 90% CPU.
6. **Neil Gunther, "How to Quantify Scalability"** (W6). One page. For going deeper: contention
   and coherency as the two reasons more hardware gives less.

---

## 6. Could not source

- A first-party or primary statement that sequential disk access can outrun random memory access
  (Jacobs, ACM Queue: site refused the request).
- Gregg's ACM Queue article on the USE method (site refused). His own page was read instead.
- Jim Gray's "five-minute rule" papers (address not found). His 1999 report with Shenoy was read.
- The multi-server queueing result (M/M/c) and any sourced statement of how many cores move the
  knee. The chapter exists in W7 and was not read.
- A sourced, current figure for the memory actually used by one idle thread or one idle
  connection. Only stack address-space defaults (W14) and a whole-machine upper bound (W16) were
  found.
- A sourced cost of a context switch.
- Anything on current lightweight threads, coroutines or `io_uring`.
- A general, defensible "requests per second one machine can serve". None exists in what was
  read; every figure is one workload on one configuration.
- The largest single machine obtainable today across vendors. Only one product family was read.
- WhatsApp's original "1 million" post of 2011 (page served no post).
- Paid books (W21, W22) were not opened and support nothing.
