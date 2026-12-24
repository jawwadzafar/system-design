# Fact check 1: one-machine

Page: `content/blocks/one-machine.md`. Date: 2026-12-24.

**Verdict: FAIL.**

Five claims are `not supported`:

- **65.** "No trustworthy number" for the cost of switching between threads
  and for reading in order against at random on a solid-state drive. The
  napkin-math README, which is in this page's own ledger, has a row for
  each.
- **71.** "The disk was the symptom and memory was the cause." Gregg's
  slides confirm a memory finding and a separate disk finding. They do not
  rank them.
- **76.** "Visitors got errors for 27 minutes, until the rules were switched
  off." The 27 minutes is right. It ends at recovery (14:09), two minutes
  after the switch-off (14:07), and what was switched off was the whole
  firewall, not the rules.
- **88.** The 60% and 70% figures "five years apart". 2017 is the date the
  page was last updated, not the date the 70% figure was written.
- **97.** Gunther presents his law "as a curve to fit ... not as a
  prediction". He says the opposite on both points.

The formula's assumptions are understated (claim 29): the result needs
exponentially distributed service times, and the page says only "work that
varies in length". The "Our own reasoning" list is wrong in two places and
short in four (ledger findings 1 to 6).

The chart, the table and all other arithmetic are correct. The page gives
no figure for anything it says it could not source. Every fix below is
exact replacement text. Once applied, only claims 65, 71, 76, 88 and 97
need a second look.

| Verdict | Count |
|---|---|
| supported | 72 |
| supported with a wording fix | 23 |
| not supported | 5 |
| could not verify | 0 |
| own inference (reasoning holds; 19 labelled, 4 not in the list; 3 carry a wording fix) | 23 |
| Total | 123 |

## How the check was done

All 20 ledger sources were downloaded again today with a plain request and
read as extracted text (`pdftotext -layout`, `w3m -dump`, or the raw
Markdown). No ledger source refused. Passages were found in the source
text, not in the research notes. Both SVG files were read as text, and
every plotted point, label, gridline and table row was recomputed. The
internal links were checked against the files in `content/`. Nothing was
watched or listened to. Pictures and charts inside the sources were not
seen.

## Claims

"Where" names the section. Fixes give exact replacement text.

### Short version, Before you read, In plain words

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A machine is four resources; requests queue for them; the first to run out sets the limit | Short version | own inference | Labelled (list item 1). Holds | None |
| 2 | One machine does far more than people assume | Short version | own inference | Labelled as a judgment | None |
| 3 | In the simplest model, 90% busy takes ten times as long as idle | Short version | own inference | 1 ÷ (1 − 0.9) = 10 on equation 4.9. A mean | None |
| 4 | Link and description of the estimating page | Before you read | supported | File exists; it is about estimating load | None |
| 5 | The SLO page defines latency | Before you read | supported | `choose-slos.md`, line 83 | None |
| 6 | Step 9: a waiting thread is blocked | Before you read | supported | `content/blocks/one-request.md`, lines 154 to 155 | None |
| 7 | Gregg lists processors, memory, network interfaces, storage devices, plus controllers and interconnects | In plain words | supported | USE Method, "Resource List": six bullets | None |
| 8 | He sorts them into two kinds, with a processor, a disk and a network link as the kind that queues | In plain words | supported with a wording fix | USE Method: "storage devices are a service request resource (I/O) and also a capacity resource"; "Both types can become a system bottleneck"; "Memory: capacity". His only named example of the queueing kind is the storage device (the 2012 slides say "I/O resource (eg, disks)"). The processor and the network link are our examples | Add to "Our own reasoning": "That a processor and a network link belong to Gregg's first kind. He names only the disk." |
| 9 | Diagram wording and alt text | In plain words | supported | SVG text matches the alt text line for line. The memory line carries the condition in claim 16 | None |
| 10 | McSherry, Isard and Murray, 2015; published results of distributed graph systems against a single-threaded program on a 2014 laptop | In plain words | supported | Paper, section 1.1: "a high-end 2014 laptop" | None |
| 11 | Many systems never beat it on any configuration reported | In plain words | supported | "many published systems have unbounded COST—i.e., no configuration outperforms the best single-threaded implementation" | None |
| 12 | The paper opens with Barham's line; quotation | In plain words | supported | Epigraph to section 1. Wording matches exactly | None |

### How it works

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 13 | Extra threads wait in the run queue | Processor | supported | USE Method metrics table: CPU saturation is "run-queue length or scheduler latency" | None |
| 14 | A processor can be interrupted at almost any moment, a disk not mid-operation; Gregg's reason a processor copes better | Processor | supported | USE Method, "Suggested Interpretations": hard disks "cannot be interrupted during an operation"; "Compare this to CPUs, which can be interrupted ('preempted') at almost any moment" | None |
| 15 | Memory holds data and fills | Memory | supported | USE Method: "Memory: capacity" | None |
| 16 | "A full machine does not stop. The operating system moves some pages of memory out to disk and reads them back ... This is paging." | Memory | supported with a wording fix | No listed source describes this as what any operating system does. Gregg lists "anonymous paging or thread swapping" as the sign of memory saturation, and his Linux checklist lists the out-of-memory killer in the same cell. The slides show page-ins read from disk in one case. So paging is sourced as what a saturated system set up for it does, not as a general rule | "When memory runs short, an operating system set up to do so moves some pages out to disk and reads them back when they are needed again. This is **paging**. Gregg's checklists treat it as the sign that memory is saturated." |
| 17 | A machine out of memory looks like a machine with a slow disk | Memory | own inference | Labelled. Holds only when the machine pages. In Gregg's case the disk was busy (bursts of 100%), not slow | "So a machine that is out of memory and paging can look like a machine with a busy disk." |
| 18 | Gray and Shenoy of Microsoft Research, 1999 | Disk | supported | Title page: December 1999, revised March 2000, technical report MS-TR-99-100, Microsoft Research | None |
| 19 | Random read: seek, rotation, then transfer; in order needs no seek | Disk | supported | "A random access costs a seek time, half a rotation time, and then the transfer time. If the transfer is sequential, there is no seek time" | None |
| 20 | Reading in order moved about 200 times more data a second than jumping about | Disk | supported with a wording fix | The ratio holds only for one-kilobyte reads (120 "kilobyte accesses per second"). The sentence drops that | "On their disk, reading in order moved about 200 times more data a second than jumping about a kilobyte at a time;" |
| 21 | Their consequence: busy data in memory, scattered writes turned into log writes | Disk | supported | "caching popular (hot) pages in main memory, and writing a log of their changes to disk. This ... converts random writes to sequential (log) writes" | None |
| 22 | Solid-state drives narrowed the gap to memory and have not closed it | Disk | own inference | Labelled, and no listed source states it. "Not closed" rests on the napkin-math figures. "Narrowed" has no input on the page: nothing here gives an earlier gap | "A random read took their 1999 disk about 10 milliseconds. A solid-state drive in 2026 takes about 200 microseconds, still far slower than memory." (Both figures are in listed sources.) |
| 23 | A network card carries a fixed number of bits a second; past that, packets are dropped and resent | Network | supported | USE Method: network utilisation is "RX/TX throughput / max bandwidth". Linux checklist, network saturation: "overruns", "dropped", "segments retransmited" | None |
| 24 | The operating system limits how many sockets and files may be open | Network | supported | WhatsApp post: `kern.ipc.maxsockets`, `kern.maxfiles`. USE Method lists "file descriptor capacity" | None |
| 25 | WhatsApp "wrote in 2012 that it raised those limits to keep over two million connections open" | Network | supported with a wording fix | The post prints a settings file (`kern.ipc.maxsockets=2400000`, `kern.maxfiles=3000000`, `kern.maxfilesperproc=2700000`). It does not say the limits were raised, from what, or why | "WhatsApp, the messaging service, published one server's settings in 2012: room for 2.4 million sockets and 3 million open files, with over two million connections open." |
| 26 | Latency is waiting time plus service time | Throughput and latency | supported | Notes, section 3.3: "The sojourn time is the waiting time plus the service time" | None |
| 27 | Throughput defined; a busier machine completes more and each request waits longer | Throughput and latency | own inference | Labelled (list item 2). Holds | None |
| 28 | Utilisation is the share of time a resource is busy | A busier machine | supported | Notes, section 3.2: "the fraction of time the server is working" | None |
| 29 | The model: one server, random arrivals, "work that varies in length", order of arrival, no limit on the queue | A busier machine | supported with a wording fix | Notes, chapter 4 opening: "exponential interarrival times with mean 1/λ, exponential service times with mean 1/µ and a single server. Customers are served in order of arrival. We require that ρ = λ/µ < 1". Section 3.1: "there is always room". Equation 4.9 needs exponential service times. For other service times the result differs, as the page's own Kingman paragraph shows | "Its simplest model has one server, requests that arrive at random moments, service times that vary in one particular way (the exponential distribution), service in order of arrival, no limit on the queue, and work arriving more slowly than it can be done." |
| 30 | Adan and Resing, Eindhoven; E(S) = (1/μ) / (1 − ρ); 1/μ mean service time, ρ utilisation | A busier machine | supported | Equation 4.9, section 4.3. Title page names the university | None |
| 31 | Worked example (100 ms) and the six table rows | A busier machine | own inference | Recomputed: 20, 33.3, 50, 100, 200, 1,000 ms. Divisors 0.5, 0.3, 0.2, 0.1, 0.05, 0.01. All correct | None |
| 32 | The chart: curve, four marked values, gridlines, axis labels, title, description | Chart SVG | own inference | Recomputed all 23 path points against y = 276 − 10 ÷ (1 − busy), x = 44 + 2.96 × percent. Largest error 0.4 of a unit, below a pixel. Dots at 2, 5, 10, 20 times are exact. Gridlines and both axes are placed correctly. The curve starts at 1 time at 0% | None |
| 33 | Caption: derived from the formula, one server, not measured | Chart | supported | True of the file | None |
| 34 | No safe zone: already double at half busy | A busier machine | own inference | 1 ÷ 0.5 = 2 | None |
| 35 | 80% to 90% is 12.5% more work and doubles 50 ms to 100 ms | A busier machine | own inference | 0.9 ÷ 0.8 = 1.125. Correct | None |
| 36 | At 100% the formula divides by zero and "the queue never empties" | A busier machine | supported with a wording fix | The notes state this themselves, so it is not ours: section 3.2, "the mean queue length also explodes when λE(B) = 1"; chapter 4 requires ρ < 1 "since, otherwise, the queue length will explode". They do not say the queue never empties | "At 100% the formula divides by zero: work arrives as fast as it can be done, and the notes say the queue grows without limit." Remove "and what happens at 100%" from the own-reasoning list |
| 37 | The notes give the cause as variation in arrivals and service | A busier machine | supported | Section 4.3: "caused by the variation in the arrival and service process" | None |
| 38 | Requests come in clumps | A busier machine | own inference | Labelled as a gloss. Holds | None |
| 39 | The formula is for a mean, one server, a long steady period | A busier machine | supported | Section 3.3: limiting distributions, "long-run average sojourn time" | None |
| 40 | Many cores are more than one server; result not sourced; take the shape, not the digits | A busier machine | own inference | Labelled, and honest about what was read. See "Read more fully" below: section 5.2 of the same notes has the result | Optional, below |
| 41 | The notes say the shape is typical of almost every queueing system | A busier machine | supported | "characteristic of almost every queueing system" | None |
| 42 | "Gregg's rule of thumb (2017)": beyond 70% can begin to be a problem | A busier machine | supported with a wording fix | "High utilization (eg, beyond 70%) can begin to be a problem for a couple of reasons". A rule about the utilisation of any resource. His two reasons: long averages hide bursts, and hard disks cannot be interrupted. 2017 is the page's "Last updated" date. The page does not date the figure | "Gregg's rule of thumb, on a page last updated in 2017, is that utilisation of any resource beyond 70% can begin to be a problem." |
| 43 | His 2012 slides say 60% for disks and other input and output devices | A busier machine | supported with a wording fix | Slide: "60%+ often a bottleneck for I/O resources, especially when high priority work cannot easily interrupt lower priority work (eg, disks)". A rule about input and output resources only, and it says "often a bottleneck", which is stronger than "can begin to be a problem" | "His 2012 slides say 60% or more is often a bottleneck for input and output resources such as disks." |
| 44 | NGINX's account: a worker in the thread-per-connection design is mostly blocked, waiting for the client | A thread is usually waiting | supported | "it spends most of its time 'blocked' – waiting for the client" | None |
| 45 | Each thread uses memory and is switched on and off the cores | A thread is usually waiting | supported | "They each use memory ... and they need to be swapped on and off the cores" | None |
| 46 | One thread asks the operating system which connections are ready | A thread is usually waiting | supported | Kegel, strategy 1: "use select() or poll() to tell which network handle has data waiting" | None |
| 47 | "The C10K problem", first written in 1999 | A thread is usually waiting | supported | Footer: "Copyright 1999-2018 Dan Kegel" | None |
| 48 | Anything that blocks the thread stops every client; his example is a disk read not in memory | A thread is usually waiting | supported | "read() or sendfile() from disk blocks if the page is not in core ... its process blocks, all clients must wait" | None |
| 49 | A load test sends more and more work until the machine shows strain | The limit is found | own inference | Not in the list. A plain definition. Holds | None |
| 50 | Gregg: run for a long time at a steady rate; use other tools to find the limiter | The limit is found | supported | "run for a long duration in a steady state"; "identify the true limiter of the benchmark" | None |
| 51 | Why X and not twice X | The limit is found | supported | "Can they explain why the benchmark result was X, and not 2X" | None |
| 52 | USE method: utilisation, saturation, errors; saturation defined | The limit is found | supported | "the degree to which the resource has extra work which it can't service, often queued" | None |

### What it costs, Rough numbers

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 53 | Let's Encrypt runs against a single database to keep complexity down, with replicas beside the primary | What it costs | supported | "We run the CA against a single database in order to minimize complexity ... We have a number of replicas". True as of January 2021 | None |
| 54 | It "calls its 2021 database servers expensive" and the move a large piece of work; no price | What it costs | supported with a wording fix | "The equipment is quite expensive and it was a sizable undertaking". The servers went in during 2020 ("In late 2020, we upgraded"; promoted on 15 September). The post is from 2021 | "Let's Encrypt, writing in 2021, calls its new database servers expensive and the move to them a large piece of work." |
| 55 | "One cloud product page we read offers at most 6,144 GiB ... and 448 logical processors" | What it costs | supported with a wording fix | Product Details table: `u-6tb1.112xlarge`, 448, 6,144. The same page carries a news line: "Four new EC2 High Memory instances with up to 12TB of memory are now available". So the page read does not offer "at most" 6,144 | "One cloud product family's table lists at most 6,144 GiB of memory and 448 logical processors in a single machine. The same page mentions larger machines in another family, and we did not survey other vendors, so this is not the largest machine there is." |
| 56 | Short response times need idle time; 50% busy does half the work | What it costs | own inference | Labelled. Arithmetic holds | None |
| 57 | The 2015 paper found systems that needed many cores to match one thread | What it costs | supported | Abstract: "a surprisingly large COST, often hundreds of cores" | None |
| 58 | Its authors' reasons: existing ecosystem, high availability, security | What it costs | supported | Section 5: "integration with an existing ecosystem, high availability, or security" | None |
| 59 | A random read: about 150 ns from memory, about 200 microseconds from a solid-state drive, late 2026 | Rough numbers | supported with a wording fix | napkin-math README: "Memory Random Read (64 B), 1 thread, 150 ns"; "SSD Random Read (8 KiB), 1 thread, 200 μs"; "Last measured in October-November 2026". Conditions dropped: the reads differ in size, and "Disk ... latencies are p99; CPU and memory rows time a tight loop, which has only a mean" | "A random read of 64 bytes from memory takes about 150 nanoseconds on average. A random read of 8 KiB from a solid-state drive takes about 200 microseconds for the slowest 1 in 100. Both were measured in late 2026 (see [the estimating page](../decisions/estimate-load.md))." |
| 60 | 200,000 ÷ 150 is about 1,300 | Rough numbers | own inference | 1,333. Labelled. It compares a mean with a slowest-1-in-100 figure for a larger read, which claim 59's fix now shows | None |
| 61 | 1999 disk: about 120 kilobyte reads a second, 0.12 MB a second, against 25 MB a second; about 200 | Rough numbers | supported | "access times of about 10 milliseconds (~ 120 Kaps (kilobyte accesses per second)), and transfer rates of about 25MBps". 25 ÷ 0.12 = 208 | None |
| 62 | Google Cloud: 170,000 reads a second for one local drive, December 2026, a vendor cap | Rough numbers | supported | "NVMe Local SSD performance limits by disk count": 1 disk, 375 GiB, 170,000 read. "Last updated 2026-12-17 UTC". The figure is for the NVMe interface; the Titanium rows on the same page say 150,000 | Optional: "one NVMe-attached local solid-state drive" |
| 63 | WhatsApp: 2,277,845 open connections, January 2012, 24 logical processors, about 103 GB, 41.9% idle | Rough numbers | supported | `kern.ipc.numopensockets: 2277845`; `hw.ncpu: 24`; `hw.physmem: 103062118400`; "41.9% idle"; dated January 6, 2012. Reed's slides: "24 logical CPUs" | None |
| 64 | Let's Encrypt primary database server: 64 cores, 2 TB, 24 solid-state drives, more than 235 million websites | Rough numbers | supported | Specification table and first sentence of the post | None |
| 65 | "No trustworthy number. We found none ... for the cost of switching between threads, or for reading in order against jumping about on a solid-state drive" | Rough numbers | **not supported** | The napkin-math README is in this page's ledger at `full text read`. It has "CPU Context Switch, 1 μs", and "SSD Sequential Read (8 KiB), 1 thread, 150 μs" one row above "SSD Random Read (8 KiB), 1 thread, 200 μs". The other two items (requests a second on a typical server; memory for one thread or connection) hold: no listed source gives either | "**No trustworthy number.** We found none for requests a second on "a typical server", or for the memory one thread or connection uses. The napkin-math table has a row for a switch between threads (1 microsecond) and rows for reading 8 KiB from a solid-state drive in order and at random (150 and 200 microseconds, slowest 1 in 100). We did not check how those were measured." |

### How it fails

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 66 | Old server: processors averaged over 90% busy for a week; median API request about 90 ms | Slow before full | supported | "In the week before we upgraded ... its CPU usage ... averaged over 90%"; "~90 ms" | None |
| 67 | New server: 2.7 times the cores, about 25%, about 9 ms | Slow before full | supported | 64 ÷ 24 = 2.67; "sit at about 25%"; "~9 ms" | None |
| 68 | The post does not separate less waiting from faster hardware | Slow before full | own inference | Not in the list, but worded as ours. Holds: memory, drives and processors all changed | None |
| 69 | Gregg's customer: slow database, processor and network lightly used, memory exhausted, paging, disk at bursts of 100% | Looks like another's | supported | Slides, "Performance Issue, cont.": "CPU: ok (light usage) / network: ok (light usage) / memory: available memory was exhausted, and the system was paging! / disk: periodic bursts of 100% utilization" | None |
| 70 | One thread spent 97% of its time blocked on disk | Looks like another's | supported | "worst case app thread spent 97% of time blocked on disk (data faults)" | None |
| 71 | "The disk was the symptom and memory was the cause." | Looks like another's | **not supported** | The slides confirm two findings and rank neither. Memory: "anonymous page-ins were hurting the database". Disk: "synchronous latency at the application / file system interface; included up to 1000 ms fsync() calls". They do not say the disk bursts came from paging | "Tracing showed that thread was waiting for its own pages to be read back from disk. Writes to the disk were slow as well." |
| 72 | The cost of each request rose, not the number of requests | Heading | own inference | Labelled. Holds | None |
| 73 | On 2 July 2019 Cloudflare deployed a new firewall rule worldwide | Cost of each request | supported | "On July 2, we deployed a new rule in our WAF Managed Rules ... on the Cloudflare network worldwide" | None |
| 74 | Cloudflare "runs a firewall in front of its customers' websites" | Cost of each request | supported with a wording fix | The firewall is one product. The post: "This brought down Cloudflare's core proxying, CDN and WAF functionality" | "Cloudflare, which proxies its customers' web traffic and runs a firewall as part of that," |
| 75 | A regular expression took enormous processor time and exhausted every core handling web traffic | Cost of each request | supported | "a regular expression that backtracked enormously"; "CPUs to become exhausted on every CPU core that handles HTTP/HTTPS traffic" | None |
| 76 | "Visitors got errors for 27 minutes, until the rules were switched off." | Cost of each request | **not supported** | "the Cloudflare service went down for 27 minutes" holds. Timeline: deployed at 13:42; "a team member executed the global WAF termination at 14:07 and by 14:09 traffic levels and CPU were back to expected levels". 13:42 to 14:09 is 27 minutes; to the switch-off is 25. What was switched off was the whole firewall ("a mechanism ... to disable a single component worldwide"), not the rules | "The service was down for 27 minutes. It recovered within two minutes of the whole firewall being switched off worldwide." |
| 77 | Monitoring never showed above 80%; five-minute averages; 100% for seconds at a time | An average hides it | supported | USE Method, "Does Low Utilization Mean No Saturation?" | None |
| 78 | Processor saturation: threads waiting in the run queue | Table | supported | Metrics table and Linux checklist (`vmstat 1`, "r" above the CPU count) | None |
| 79 | Memory saturation: "Paging, before any error" | Table | supported with a wording fix | Checklists: "anonymous paging or thread swapping"; "paging or swapping". Neither says it comes before any error | "Paging or swapping" |
| 80 | Disk saturation: a queue of operations, long waits | Table | supported | "wait queue length"; Linux checklist: "avgqu-sz" above 1, or high "await" | None |
| 81 | Network saturation: dropped and resent packets | Table | supported | Linux checklist: "overruns", "dropped", "segments retransmited" | None |
| 82 | Errors can hide as slowness because failed operations are retried | After the table | supported | "may not be immediately noticed when the failure mode is recoverable. This includes operations that fail and are retried" | None |
| 83 | "Gregg's warning about careless load tests", with the quotation | The test can mislead | supported with a wording fix | Quotation matches exactly. His subject is "casual benchmarking" | "Gregg's warning about casual benchmarks:" |
| 84 | "Gil Tene of Azul Systems" | The test can mislead | supported with a wording fix | The wrk2 README names Gil Tene and does not name Azul. No ledger source gives his employer | "Gil Tene, who wrote the load-testing tool wrk2, describes one way." |
| 85 | A tool that waits for each answer sends fewer requests when the server is slow, so the slow period is barely measured | The test can mislead | supported | "Since each connection will only begin to send a request after receiving a response, high latency responses result in the load generator coordinating with the server to avoid measurement during high latency periods" | None |
| 86 | His fix is to send at a constant rate | The test can mislead | supported with a wording fix | Half of it. "combines the use of constant throughput load generation with latency measurement that takes the intended constant throughput into account" | "His fix is to send at a constant rate and time each answer from when its request was due." |

### Going deeper, Check yourself, Read next

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 87 | The formula has no knee | Going deeper | own inference | Not in the list. Holds: 1 ÷ (1 − ρ) is smooth | None |
| 88 | The 60% and 70% figures are "one practitioner's rules of thumb, five years apart" | Going deeper | **not supported** | Same author: yes. The slides are dated 13 December 2012. The 70% page says only "Last updated: 24-Aug-2017", and says the method was published in 2012. Nothing dates the 70% figure to 2017 | "The 60% and 70% figures are one practitioner's rules of thumb, from slides of 2012 and a page last updated in 2017." |
| 89 | Kingman's formula, in Zukerman's free textbook, "extends the result to any pattern of arrivals and service times" | Going deeper | supported with a wording fix | Chapter 17: inter-arrival and service times "are IID, and the service times are independent of the arrival process". Not any pattern | "extends the result to other distributions of arrival gaps and service times, provided each is independent." |
| 90 | It is an approximation for a server near full | Going deeper | supported | "under heavy traffic, namely, ρ → 1 ... the following approximation" | None |
| 91 | The wait is multiplied by a term that grows with irregularity | Going deeper | supported | Equation 502: (c_a² + c_s²) ÷ 2 | None |
| 92 | Perfectly regular service with random arrivals halves the wait | Going deeper | own inference | Labelled. (1 + 0) ÷ 2 = 0.5 of the wait before service | None |
| 93 | The reported figure is time not idle and includes time stalled waiting for memory | Going deeper | supported | "really 'non-idle time'"; "waiting on memory dominates what is still called 'CPU utilization'" | None |
| 94 | "On one production system he measured in 2017", 0.78 instructions a cycle where it could do 4.0 | Going deeper | supported with a wording fix | "0.78 insns per cycle"; "this processor's top speed is an IPC of 4.0"; "measuring the entire system for 10 seconds". The post does not call this system production, and does not date the measurement. "Production" appears only for a drawing: "what I typically see in production" | "On one system he measured for 10 seconds, in a post of 2017, the processors completed 0.78 instructions a cycle where they could do 4.0." |
| 95 | Gunther's law: contention is waiting for something shared; coherency is the delay to keep data consistent | Going deeper | supported | Section 1.2: "waiting or queueing for shared resources"; "the delay for data to become consistent" | None |
| 96 | With the second above zero, throughput peaks and then falls | Going deeper | supported | "A non-zero value of β is associated with measured throughput that goes retrograde"; equation 4 | None |
| 97 | "He presents it as a curve to fit to at least six measured points, not as a prediction." | Going deeper | **not supported** | "at least half a dozen data points" holds. The rest is reversed. On curves: "The objective of using eqn.(3) is NOT to produce a curve that passes through every data point. That's called curve fitting". On prediction, section 2.1: from those points "determine how your application will scale under larger user loads than you may be able to generate in your test lab". His caution is narrower: "Equation (3) is not a crystal ball. It cannot foretell the onset of broken measurements or intrinsic pathologies" | "He applies it as a regression on at least six measured points, to estimate scaling beyond the loads tested, and warns that it is "not a crystal ball"." |
| 98 | WhatsApp's 2012 slides: every step from 200,000 to two million connections was a contention fix | Going deeper | supported | Slide 19: "From 200k to 2M were all contention fixes" | None |
| 99 | The slides "report the same from practice" | Going deeper | own inference | Labelled. Holds | None |
| 100 | Not settled by what we read; no source on current lightweight threads | Going deeper | supported | No listed source covers them | None |
| 101 | Answer 1 | Check yourself | own inference | Not in the list. Restates the body. Arithmetic correct | None |
| 102 | Answer 2: 500 a second is 100% busy, "where the queue never empties"; 450 is 90% busy and the mean response time doubles | Check yourself | own inference | Labelled. 400 ÷ 0.8 = 500; 450 ÷ 500 = 0.9; 5 times to 10 times. Two flaws: "never empties" (claim 36), and the question says "processors", the case the page says it could not source | "400 ÷ 0.8 = 500 a second is 100% busy, where the queue grows without limit. Even 450 a second is 90% busy, and in the single-server model the mean response time doubles. With several processors the digits differ." |
| 103 | Answer 3: check memory first | Check yourself | own inference | Labelled. Holds when the machine pages | None |
| 104 | Gregg, "The USE Method": link, description, "we read most of it" | Read next | supported | Link resolves. The research log lists most sections as read | None |
| 105 | COST paper: five pages, read in full, link | Read next | supported | Five pages of text and a sixth of references | None |
| 106 | Adan and Resing, "sections 3.3 and 4.3 ... The formula and its table" | Read next | supported with a wording fix | The table (4.1) is at the end of section 4.4 | "sections 3.3, 4.3 and the end of 4.4" |
| 107 | Let's Encrypt post: short, read in full, link | Read next | supported | Link resolves to the post | None |
| 108 | Kegel: one long page, dated, read in part, link | Read next | supported | Link resolves | None |

### The ledger rows

| # | Row | Verdict | Finding | Fix |
|---|---|---|---|---|
| 109 | Gregg, The USE Method, last updated 2017, partial read | supported | Footer "Last updated: 24-Aug-2017". Access matches the log. Every "used for" item was found in a section the log lists | None |
| 110 | Gregg, Linux checklist, "date not recorded" | supported with a wording fix | The page footer gives a date | "last updated 2013" |
| 111 | Gregg, CPU Utilization is Wrong, 2017, partial read | supported | Dated 09 May 2017. Both items are in the part read | None |
| 112 | Gregg, Active Benchmarking, "date not recorded" | supported with a wording fix | The page gives "Last updated: 20-Apr-2014" | "last updated 2014" |
| 113 | Gregg, LISA 2012 slides, slides read | supported | Slides dated 13 December 2012. Both items found | None |
| 114 | McSherry, Isard and Murray, HotOS 2015, full text read | supported | All four items found | None |
| 115 | Adan and Resing, 2015, partial read of 3.3, 4.3, opening of 3.4, end of 4.4 | supported with a wording fix | Dated March 26, 2015. The model's assumptions on the page (order of arrival, no limit on the queue) are in section 3.1 and the opening of chapter 4, which the row does not list | Access: "partial read: sections 3.1 to 3.3, the opening of 3.4, the opening of chapter 4, section 4.3, the end of 4.4 with its table (3.1, 3.2 and the chapter opening read by the fact checker, 2026-12-24); later chapters not read". Used for: add "the model's assumptions; the queue growing without limit at 100%" |
| 116 | Zukerman, version of March 2025, partial read | supported | arXiv version 27, 15 March 2025. Chapter 17 is one page | None |
| 117 | Gunther, undated, partial read | supported | No date on the page. See claim 97 for "a model to fit" | Used for: change "a model to fit" to "a regression model; not a crystal ball" |
| 118 | Kegel, first written 1999, updated to 2014 | supported | "Last updated: 5 February 2014" | None |
| 119 | Gray and Shenoy, 1999, revised 2000, partial read | supported | Title page. All three items are in the storage section | None |
| 120 | Google Cloud, updated December 2026 | supported | "Last updated 2026-12-17 UTC" | None |
| 121 | Amazon Web Services, read December 2026 | supported | Table found as described | None |
| 122 | Let's Encrypt (Aas and Renken, 2021); WhatsApp post (2012); Reed (Erlang Factory, 2012); NGINX (Garrett, 2015, a vendor on its own product); wrk2 (undated); Cloudflare (Graham-Cumming, 2019) | supported | Authors, dates and events all match the source pages: January 21, 2021; January 6, 2012; "Erlang Factory SF, March 30, 2012"; Jun 10, 2015; July 12, 2019. One "used for" entry is wrong: WhatsApp, "the raised limits" (claim 25) | WhatsApp row, used for: "The connection count and server; its limits on sockets and files" |
| 123 | napkin-math, "full text read, for the earlier page on estimating load; not opened again for this one" | supported with a wording fix | Honest as written. Reopened today: both figures are there, with the conditions in claim 59. The same file has the rows behind claim 65 | Access: "full text read for the earlier page on estimating load; the table and its notes reread by the fact checker, 2026-12-24". Used for: add the rows cited by the fix to claim 65 |

## Ledger findings

**The "Our own reasoning" list, checked in both directions.**

Listed as ours but stated by a listed source:

1. "what happens at 100%" (list item 3). Adan and Resing state it, in
   section 3.2 and at the opening of chapter 4 (claim 36). Remove it from
   the list and credit the notes in the sentence.

Credited to a source, or left unmarked, but ours:

2. A processor and a network link as examples of Gregg's first kind
   (claim 8). Add the line given there.
3. Paging as what an operating system does in general (claim 16). The fix
   there ties it to what Gregg's checklists say. No list entry is then
   needed.
4. "The disk was the symptom and memory was the cause" (claim 71). Fixed
   by the replacement there. The list item "Gregg's case shows one
   instance" then needs this wording: "That out-of-memory can look like a
   busy disk as a general rule. In Gregg's case one thread waited on disk
   for its own pages."
5. "Before any error" in the saturation table (claim 79). Removed by the
   fix.
6. Four inferences are not in the list: the definition of a load test
   (49), that the Let's Encrypt post does not separate the two effects
   (68), "the formula has no knee" (87), and the first self-check answer
   (101). All hold. Add: "The plain definition of a load test, that the
   formula has no knee, that the Let's Encrypt post does not separate its
   two effects, and the first self-check answer."

Checked and correctly listed as ours, with no listed source stating them:
the three properties in the short version; the definition of throughput;
the table, chart and 12.5% step; the clumps; shape not digits; both ratios;
the Cloudflare reading; spare capacity; the Kingman halving; the WhatsApp
and Gunther match; self-check answers 2 and 3.

"Solid-state drives narrowed the gap" (claim 22): no listed source states
it, so the label is right. The reasoning lacks an input on the page. The
fix replaces the judgment with two sourced figures. If applied, remove
"and that solid-state drives narrowed the gap without closing it" from the
list.

**Access levels.** Every row matches the research log. Nothing on the page
rests on a source at `model memory` or `secondary summary`. No talk is
implied to have been watched; the two slide decks are `slides read`. Gil
Tene's talk (abstract only in the log) is correctly absent from the page,
but his employer came from that talk's page and not from the README
(claim 84).

**Read more fully by the fact checker (2026-12-24).** The level can be
raised with this note:

- Adan and Resing: sections 3.1 and 3.2, the opening of chapter 4, and
  section 5.2 with Table 5.1.
- napkin-math README: the table and the notes beneath it.
- Cloudflare post: the timeline from 13:42 to 14:52.

**Optional, from section 5.2 of the notes.** The page says it could not
source the result for several servers. The same notes give it. Table 5.1,
with mean service time 1 and every server 90% busy: the mean wait is 9.00
with 1 server, 4.26 with 2, 1.53 with 5, 0.67 with 10 and 0.28 with 20.
The text adds: "The mean waiting time however decreases fast (a little
faster than 1/c)." If the writer wants it, replace "A machine with many
cores is more than one server, and we could not source the result for that
case. So take the shape and not the digits." with:

> A machine with many cores is more than one server. The same notes work
> that case: with every server 90% busy, the mean wait is 9 service times
> with one server, about 1.5 with five and about 0.3 with twenty. So take
> the shape and not the digits.

Then drop "The chapter of the queueing notes on several servers was not
read" from the closing paragraph and add section 5.2 to the ledger row.
This is not required for a pass.

**Honesty rules.**

- Copied text: two short marked quotations (Barham, Gregg). Both match
  their sources exactly. No copied figure.
- Invented numbers: none found. Every figure is in a source or is
  arithmetic shown on the page.
- Numbers and their conditions: three drop a condition (claims 20, 59,
  94). Fixes given.
- Things the page says it could not source: it gives no figure for
  requests a second on a typical server, memory for one thread or
  connection, the cost of switching threads, reading in order against at
  random on a solid-state drive, a price for the Let's Encrypt servers, or
  the several-server queueing result. The claim that a disk read in order
  can outrun memory is absent. One leak: self-check answer 2 applies the
  single-server figure to a machine described as having "processors"
  (claim 102). Fix given.
- Incidents are first-party: Cloudflare and Let's Encrypt write about
  themselves; the Gregg cases are told by the engineer who worked them.

## Link findings

All 20 ledger addresses and all five "Read or watch next" addresses
returned the document the page says they are. Three use plain `http`
(Kegel, Gunther, Erlang Factory) and resolve. The three internal links
(`estimate-load.md`, `choose-slos.md`, `read-replicas.md`) and both image
files exist. "Step 9" is named without a link;
`content/blocks/one-request.md` exists and says what the page says it does.

## What could not be checked, and why

- Pictures, charts and diagrams inside the sources were not seen. No claim
  on the page rests on one.
- The closing paragraph says the ACM Queue articles could not be opened.
  One plain request to each address today returned a refusal (HTTP 403),
  and no other route was tried. The page's statement is accurate, and no
  claim rests on those articles.
- `minutes: 13` and the reading times in "Read or watch next" are
  estimates and were not checked.
- Whether the 70% figure was on Gregg's page before 2017 could not be
  established from the page. That is why claim 88 fails as worded.

## The fixes that matter most

1. Claim 65: the page says it found no figure for two things that a source
   in its own ledger gives.
2. Claim 76: 27 minutes ends at recovery, not at the switch-off, and the
   whole firewall was switched off.
3. Claim 97: Gunther's law is a regression used to estimate beyond the
   tested loads; the page says the reverse.
4. Claim 71: Gregg's case has two confirmed findings; the page reduces
   them to one cause.
5. Claim 29: the formula needs exponential service times. Name the
   assumption.
6. Claim 88, with 42 and 43: say what each of the 60% and 70% rules is
   about, and date them by what the sources show.
