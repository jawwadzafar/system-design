---
title: "What can one machine do?"
slug: one-machine
type: building-block
stage: building-blocks
learned:
  - "Name a machine's four resources, and say how each one runs out and how that shows."
  - "Work out mean response time at a given utilisation with the single-server formula, and say what the formula leaves out."
  - "Find a machine's limit with a load test and the USE method, and name the resource that sets it."
summary: "One machine is four resources that requests queue for; its limit is a number you measure, and waiting grows steeply long before any resource is full."
minutes: 14
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/one-machine/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/one-machine/comprehension-1.md
last_reviewed: 2026-12-24
---

# What can one machine do?

## The short version

**One machine is four resources: processor, memory, disk and network.
Requests queue for them, and the first to run out sets the machine's
limit.**

Three things to keep. One machine does far more than people assume. Its
limit is a number you measure, not one you guess. And it gets slow before
it gets full: in the simplest model, a machine that is busy 90% of the time
takes ten times as long to answer as an idle one.

## Before you read

- [How big is it? Estimating load](../decisions/estimate-load.md): you
  compare an estimate of load with a limit, and the part that runs out
  first is the constraint. This page is about the limit.
- [What should you promise?](../decisions/choose-slos.md): **latency** is
  how long an answer takes.
- Step 9, "What happens to one request?": a waiting thread is
  **blocked** and does no work.

## In plain words

Every question about scale is a comparison with one machine: can a single
server do this job, and if not, which part of it gives out first.

Brendan Gregg, a performance engineer, lists a server's resources as
processors, memory, network interfaces and storage devices, plus the
controllers and wiring between them. This page
keeps the first four.

He sorts them into two kinds. Some do work and can keep a queue of work
waiting: a processor, a disk reading and writing, a network link. Some are
a capacity that fills: memory, disk space. A disk is both. Either kind can
be the thing that limits the machine.

![One machine as four resources. The processor runs your code; when it is busy, threads wait for a core. Memory holds the data in use; when it is full, pages move to disk. The disk keeps data; when it is busy, reads and writes queue. The network carries requests and replies; when it is full, packets are dropped and resent. An arrow from memory to disk shows that full memory becomes disk work.](../assets/one-machine/four-resources.svg)

*The four resources, and what waiting looks like at each.*

The reason to learn this first is that one machine is the yardstick. A
2015 paper by Frank McSherry, Michael Isard and Derek Murray compared
published results from distributed graph-processing systems with a plain
single-threaded program on a 2014 laptop. Many of the systems never beat
it on any configuration they reported. The paper opens with a line
from Paul Barham: "You can have a second computer once you've shown you
know how to use the first one."

## How it works

### Each resource runs out in its own way

**Processor.** When more threads want to run than there
are cores, the extra ones wait in a line the operating system keeps, the
**run queue**. A processor can be interrupted at almost any moment, and a
disk cannot be interrupted in the middle of an operation. Gregg gives that
as the reason a processor copes better with being busy: urgent work need
not wait behind work already under way.

**Memory.** It holds the data a program is working on, and it fills.
When memory runs short, an operating system set up to do so moves some
pages out to disk and reads them back when they are needed again. This is
**paging**. Gregg's checklists treat it as the sign that memory is
saturated. So a machine that is out of memory and paging can look like a
machine with a busy disk.

**Disk.** Jim Gray and Prashant Shenoy of Microsoft Research set out in
1999 why a spinning disk is slow. To read from a random place, an arm
moves to the right track (a **seek**), the disk turns until the data comes
round, and only then does data flow. Reading in order needs no seek. On
their disk, reading in order moved about 200 times more data a second than
jumping about a kilobyte at a time.

Their consequence: keep the busy data in memory, and turn scattered
writes into writes added to the end of one file, a log.

**Network.** A network card carries a fixed number of bits a second. Past
that, packets are dropped and resent. Connections are
counted too: the operating system limits how many sockets and files may
be open.

### Throughput and latency are two measures

**Throughput** is the work a machine completes each second. Latency, also
called response time, is how long one request takes: the time it waits plus the time it is being
served. As a machine gets busier it completes more requests a second, and
each of them waits longer.

### A busier machine makes every request wait

**Utilisation** is the share of time a resource is busy. Queueing theory,
the mathematics of waiting lines, says what utilisation does to response
time. Its simplest model has one server, requests that arrive at random moments, service times that vary in one particular way (the exponential distribution), service in order of arrival, no limit on the queue, and work arriving more slowly than it can be done. The lecture notes of Ivo Adan and Jacques Resing of
Eindhoven University of Technology give the result:

```text
mean response time
  = service time ÷ (1 − utilisation)
```

In their symbols this is E(S) = (1/μ) / (1 − ρ). E(S) is their name for
the mean response time, 1/μ is the mean service time and ρ is the
utilisation. In plain words: divide the time the
work takes by the fraction of time the machine is idle.

Suppose a request needs 10 ms of work. At 90% busy the mean response time
is 10 ÷ (1 − 0.9) = 10 ÷ 0.1 = 100 ms.

| Busy | Divide by | Mean response time |
|---|---|---|
| 50% | 0.5 | 20 ms |
| 70% | 0.3 | 33 ms |
| 80% | 0.2 | 50 ms |
| 90% | 0.1 | 100 ms |
| 95% | 0.05 | 200 ms |
| 99% | 0.01 | 1,000 ms |

![A curve of mean response time against how busy one server is. The work alone takes 1 unit. At 50% busy the response time is 2 times that, at 80% it is 5 times, at 90% it is 10 times and at 95% it is 20 times. The curve is nearly flat on the left and climbs almost straight up as it nears 100%.](../assets/one-machine/response-time-vs-utilisation.svg)

*Derived from the formula above. Not measured.*

There is no safe zone followed by a cliff: the response time is already
double at half busy. And the last steps cost the most. The notes define
utilisation as the rate at which requests arrive times the mean service
time, so it rises in step with arrivals: 10% more requests, 10% busier.
Going from 80% to 90% busy is 0.9 ÷ 0.8 = 1.125, or 12.5% more work, and
it doubles the response time from 50 ms to 100 ms. At 100% the formula divides by zero: work arrives as fast as it can be done, and the notes say the queue grows without limit.

The notes give the cause as variation in when work arrives and how long it
takes. Requests come in clumps. Suppose two 10 ms requests arrive
together at an idle machine. The first is answered in 10 ms and the second
in 20 ms, so the mean is 15 ms. The idle time afterwards gives the second
request nothing back.

The formula is for a mean, for one server, over a long steady period. A machine with many cores is more than one server. The same notes work that case: with every server 90% busy, the mean wait is 9 service times with one server, about 1.5 with five and about 0.3 with twenty. So take the shape and not the digits. The notes
say the shape is typical of almost every queueing system.

### A thread is usually waiting, not computing

Some servers give every connection its own thread. The web server NGINX's
own account says such a thread spends most of its time blocked, waiting
for the client. Each one uses memory and has to be switched on and off
the cores, so this design spends both on connections that are only
waiting.

An **event loop** is the other design. One thread asks the operating
system which of many connections are ready, and serves only those. Dan
Kegel's 1999 page "The C10K problem" names its
weakness: anything that blocks the one thread stops every client it
serves.

### The limit is found by loading the machine

A machine's **limit** is the highest rate of work at which it still meets
the response time you promised. A **load test** finds it. Send work at one
rate, record the response time, raise the rate and repeat. The limit is
the last rate that kept the promise.

Gregg's advice is to run each test for a long time at a steady rate and,
while it runs, to use other tools to find what is limiting it.

His way of looking is the **USE method**. For every resource, check
utilisation, **saturation** (work queued that the resource cannot serve
yet) and errors. The resource that saturates first is the one that sets
the limit.

## What it costs

This page makes no choice between one machine and several; a later part of
the path does. These are the costs of staying on one.

- **One machine is one failure.** Let's Encrypt, a certificate authority,
  runs its service against a single database to keep complexity down, and
  runs replicas beside that one primary server.
  [Should you add read replicas?](../decisions/read-replicas.md) takes up
  what replicas are for.
- **Big machines cost a lot.** Let's Encrypt, writing in 2021, calls its new database servers expensive and the move to them a large piece of work. It gives
  no price.
- **There is a ceiling.** One cloud product family's table lists at most 6,144 GiB of memory and 448 logical processors in a single machine. The same page mentions larger machines in another family, and we did not survey other vendors, so this is not the largest machine there is.
- **Speed costs spare capacity.** By the formula above, short response
  times need idle time.

The 2015 paper found distributed systems
that needed many cores to match one thread. Its authors list reasons that
can still be worth it: fitting an existing ecosystem, high availability
and security.

## Rough numbers

Hardware changes all of these. Each is one configuration on one date.

- **Memory against disk.** A random read of 64 bytes from memory takes about 150 nanoseconds on average. A random read of 8 KiB from a solid-state drive takes about 200 microseconds for the slowest 1 in 100. Both were measured in late 2026 (see [the estimating page](../decisions/estimate-load.md)). 200 microseconds
  is 200,000 nanoseconds, and 200,000 ÷ 150 is about 1,300 times.
- **In order against jumping about.** Gray and Shenoy's 1999 spinning
  disk: about 120 random reads of a kilobyte each second, which is
  0.12 MB a second, against 25 MB a second read in order. 25 ÷ 0.12 is
  about 200.
- **Connections.** WhatsApp, the messaging service, reported 2,277,845 open connections on one
  server in January 2012: 24 logical processors, about 103 GB of memory,
  the processors 41.9% idle.
- **A whole database.** Let's Encrypt's primary database server in 2021:
  64 cores, 2 TB of memory, 24 solid-state drives, serving certificates
  for more than 235 million websites.

**No trustworthy number.** We found none for requests a second on "a typical server", or for the memory one thread or connection uses. The napkin-math table has a row for a switch between threads (1 microsecond) and rows for reading 8 KiB from a solid-state drive in order and at random (150 and 200 microseconds, slowest 1 in 100). We did not check how those were measured.

## How it fails

**It gets slow before it gets full.** Before Let's Encrypt replaced its
database server, that server's processors averaged over 90% busy for a
week, and the median API request took about 90 ms. On the new server,
with 2.7 times the cores, the figures were about 25% and about 9 ms. The
post does not separate less waiting from faster hardware, so it
illustrates the queueing result and does not prove it.

**One resource's failure looks like another's.** Gregg describes a
customer whose database was slow. Processor and network were lightly used.
Memory was exhausted, the system was paging, and the disk showed bursts of
100% utilisation. One thread spent 97% of its time blocked on disk. Tracing showed that thread was waiting for its own pages to be read back from disk. Writes to the disk were slow as well.

**The cost of each request rises, not the number of requests.** On 2 July
2019 Cloudflare, which proxies its customers' web traffic and runs a firewall as part of that,
deployed a new firewall rule worldwide. By its own account, a regular
expression in the rule took enormous processor time to evaluate and
exhausted every core handling web traffic. The service was down for 27 minutes. It recovered within two minutes of the whole firewall being switched off worldwide.

**An average hides it.** Gregg tells of a customer whose monitoring never
showed the processors above 80%. It reported five-minute averages, and
the processors were at 100% for seconds at a time.

How saturation shows at each resource, from Gregg's checklists:

| Resource | Saturated, it shows as |
|---|---|
| Processor | Threads waiting in the run queue |
| Memory | Paging or swapping |
| Disk | A queue of operations, long waits |
| Network | Dropped and resent packets |

**The test itself can mislead.** Gregg's warning about casual benchmarks: "you benchmark A, but actually measure B, and conclude you've
measured C". Gil Tene, who wrote the load-testing tool wrk2, describes one way. A test tool that
waits for each answer before sending the next request sends fewer requests
exactly when the server is slow, so the slow period is barely measured.
His fix is to send at a constant rate and time each answer from when its request was due.

## Going deeper

**Where trouble starts is a judgment.** The formula has no knee, no point
where the curve turns. Gregg's rule of thumb, on a page last updated in 2017, is that utilisation of any resource beyond 70% can begin to be a problem. His 2012 slides say 60% or more is often a bottleneck for input and output resources such as disks. Both are one practitioner's rules of thumb.

**Variation counts as much as utilisation.** Kingman's formula, as given
in Moshe Zukerman's free textbook on queueing, extends the result to other distributions of arrival gaps and service times, provided each is independent. It is an approximation for a
server near full. The wait is multiplied by a term that grows with how
irregular the arrivals and the service times are.

**Processor utilisation overstates work done.** The figure an operating
system reports is time not idle, and Gregg points out that it includes
time the processor is stalled waiting for memory. On one system he measured for 10 seconds, in a post of 2017, the processors completed 0.78 instructions a cycle where they could do 4.0.

**More cores do not add up in a straight line.** Neil Gunther's Universal
Scalability Law models throughput with two penalties: **contention**,
waiting for something shared, and **coherency**, the delay to keep data
consistent between the parts. With the second above zero, throughput
peaks and then falls as more is added. He applies it as a regression on at least six measured points, to estimate scaling beyond the loads tested, and warns that it is "not a crystal ball". WhatsApp's 2012 slides
report the same from practice: every step from 200,000 to two million
connections on a server was a contention fix.

**Threads or events is not settled by what we read.** We read no source
on current lightweight threads.

## Check yourself

<details>
<summary>1. Why does a machine get slow before it gets full?</summary>

Work arrives in clumps, so requests queue even when the machine is idle
part of the time. In the simplest model the mean
response time is the service time divided by the idle fraction: double at
50% busy, ten times at 90%.

</details>

<details>
<summary>2. A server handles 400 requests a second with its processors 80% busy. A colleague says there is 20% spare, so 100 more a second will fit. What do you say?</summary>

400 ÷ 0.8 = 500 a second is 100% busy, where the queue grows without limit. Even 450 a second is 90% busy, and in the single-server model the mean response time doubles. With several processors the digits differ. Decide the response time you need, then run a load
test to find the rate that still meets it.

</details>

<details>
<summary>3. A database is slow. Its disk shows bursts of 100% utilisation and the processors are nearly idle. Someone proposes faster disks. What do you check first?</summary>

Memory. A machine that has run out of memory and is paging moves data out
to disk and reads it back, which shows as disk load. Look for paging before buying
disks.

</details>

## Read or watch next

- **Brendan Gregg, "The USE Method"** (about 15 minutes). The checklist
  from its author. We read most of it.
  [Read](https://www.brendangregg.com/usemethod.html)
- **McSherry, Isard and Murray, "Scalability! But at what COST?"** (five
  pages). The case for measuring against one machine first. Read in full.
  [Read](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf)
- **Adan and Resing, "Queueing Systems"**, sections 3.3, 4.3 and the end of 4.4 (a few
  pages of free lecture notes). The formula and its table. We read those
  sections.
  [Read](https://www.win.tue.nl/~iadan/queueing.pdf)
- **Let's Encrypt, "The Next Gen Database Servers Powering Let's
  Encrypt"** (a short post). One real database server at its limit. Read
  in full.
  [Read](https://letsencrypt.org/2021/01/21/next-gen-database-servers)
- **Dan Kegel, "The C10K problem"** (one long page, dated). Threads
  against events. We read part.
  [Read](http://www.kegel.com/c10k.html)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Brendan Gregg, [The USE Method](https://www.brendangregg.com/usemethod.html), last updated 2017 | partial read: summary, resource list, metrics tables, suggested interpretations and nearby sections; not the Apollo example's remainder or the conclusion | The resource list and the two kinds; processors can be interrupted and disks cannot; the method; saturation; the 70% rule of thumb; the five-minute average case; how saturation shows |
| Brendan Gregg, [USE Method: Linux Performance Checklist](https://www.brendangregg.com/USEmethod/use-linux.html), last updated 2013 | partial read: the utilisation and saturation rows for the four resources | How saturation shows at each resource |
| Brendan Gregg, [CPU Utilization is Wrong](https://www.brendangregg.com/blog/2017-05-09/cpu-utilization-is-wrong.html), 2017 | partial read: from the start to the first lines of the section on monitoring products | Utilisation includes time stalled on memory; 0.78 of 4.0 instructions a cycle |
| Brendan Gregg, [Active Benchmarking](https://www.brendangregg.com/activebenchmarking.html), last updated 2014 | partial read: opening to the examples heading | Running a test at a steady rate and finding its limiter; the quotation |
| Brendan Gregg, [Performance Analysis Methodology](https://www.brendangregg.com/Slides/LISA2012_methodologies.pdf), USENIX LISA, 2012 | slides read: the opening case and the USE method slides | The customer case of exhausted memory; 60% for input and output resources; high-priority work that cannot interrupt, as on disks |
| McSherry, Isard and Murray, [Scalability! But at what COST?](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf), HotOS 2015 | full text read; charts not seen | The laptop comparison; the Barham line; many cores to match one thread; reasons that can still be worth it |
| Adan and Resing, [Queueing Systems](https://www.win.tue.nl/~iadan/queueing.pdf), lecture notes, 2015 | partial read: sections 3.1 to 3.3, the opening of 3.4, the opening of chapter 4, section 4.3, the end of 4.4 with its table (3.1, 3.2 and the chapter opening read by the fact checker, 2026-12-24), and section 5.2 with its table (read by the fact checker, 2026-12-24); later chapters not read | Response time as waiting plus service; utilisation as arrival rate times service time; the model's assumptions; the formula; the queue growing without limit at 100%; variation as the cause; the shape being typical; the mean wait with several servers |
| Moshe Zukerman, [Introduction to Queueing Theory and Stochastic Teletraffic Models](https://arxiv.org/pdf/1307.2968), version of March 2025 | partial read: the one-page chapter on Kingman's formula | Kingman's formula |
| Neil Gunther, [How to Quantify Scalability](http://www.perfdynamics.com/Manifesto/USLscalability.html), undated | partial read: introduction and sections 1 to 3; charts not seen | Contention and coherency; the peak; six data points; a regression model; not a crystal ball |
| Dan Kegel, [The C10K problem](http://www.kegel.com/c10k.html), first written 1999, updated to 2014 | partial read: the overview of strategies and strategies 1, 2 and 4 | One thread asking which connections are ready; a blocking call stops all clients |
| Gray and Shenoy, [Rules of Thumb in Data Engineering](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ms_tr_99_100_rules_of_thumb_in_data_engineering.pdf), Microsoft Research, 1999, revised 2000 | partial read: abstract, the storage section and its summary of rules | Seek, rotation and transfer; the 1999 disk figures; hot data in memory and random writes turned into log writes |
| Amazon Web Services, [EC2 High Memory (U-1) Instances](https://aws.amazon.com/ec2/instance-types/high-memory/), read December 2026 | partial read: overview and the product details table | 6,144 GiB and 448 logical processors |
| Aas and Renken, [The Next Gen Database Servers Powering Let's Encrypt](https://letsencrypt.org/2021/01/21/next-gen-database-servers), 2021 | full text read; charts not seen | A single database to keep complexity down; replicas; expense; the server's specification; processor and response time before and after |
| WhatsApp, [1 million is so 2011](https://blog.whatsapp.com/1-million-is-so-2011), 2012 | full text read | The connection count and server; its limits on sockets and files |
| Rick Reed, WhatsApp, [Scaling to Millions of Simultaneous Connections](http://www.erlang-factory.com/upload/presentations/558/efsf2012-whatsapp-scaling.pdf), Erlang Factory, 2012 | slides read: slides 1 to 20; charts not seen | Every step to two million connections was a contention fix |
| Owen Garrett, NGINX, [Inside NGINX](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale), 2015. A vendor on its own product | partial read: the architecture and worker sections | A blocked worker waits for the client; threads use memory and are switched |
| Gil Tene, [wrk2 README](https://github.com/giltene/wrk2), undated | partial read: the introduction and the closing note on measurement | A test tool that waits for answers; sending at a constant rate |
| John Graham-Cumming, Cloudflare, [Details of the Cloudflare outage on July 2, 2019](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/), 2019 | partial read: the opening section and matched lines of the timeline and lists; the timeline from 13:42 to 14:52 read by the fact checker, 2026-12-24; the appendix not read | The Cloudflare incident |
| Simon Eskildsen, [napkin-math](https://github.com/sirupsen/napkin-math), README, measured late 2026 | full text read for the earlier page on estimating load; the table and its notes reread by the fact checker, 2026-12-24 | Memory and solid-state drive read times; the rows for a switch between threads and for reading a solid-state drive in order and at random |

**Our own reasoning, not taken from a source:**

- Keeping four of Gregg's six resources, and the three properties in "The
  short version". That a processor and a network link belong to Gregg's first kind. He names only the disk. "Far more than people assume" is our judgment from the
  figures on this page.
- Reading the notes' "time in the system" as response time, the plain
  definition of throughput, and that the two measures move together as a
  machine gets busier.
- "Divide by the idle fraction", the 10 ms table, the chart and the 12.5%
  step. All are arithmetic on the notes' formula.
- The picture of clumps and the example of two requests arriving
  together, as a gloss on the notes' word "variation".
- "Take the shape and not the digits" for a machine with many cores.
- The ratios of about 1,300 and about 200.
- That out-of-memory can look like a busy disk as a general rule. In Gregg's case one thread waited on disk for its own pages.
- The definition of a machine's limit as the highest rate that still
  meets a promised response time, and the steps of the load test.
- The plain definition of a load test, that the formula has no knee, that the Let's Encrypt post does not separate its two effects, and the first self-check answer.
- That the Cloudflare incident was a rise in cost for each request.
- That speed costs spare capacity.
- That WhatsApp's contention fixes match Gunther's contention term.
- The answers to the second and third self-check questions.

We could not open Brendan Gregg's and Adam Jacobs's ACM Queue articles, so
the common claim that a disk read in order can outrun memory read at
random is not on this page. The research notes and review reports for this page
are kept in the project repository.
