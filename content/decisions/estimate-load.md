---
title: "How big is it? Estimating load"
slug: estimate-load
type: decision
stage: foundations
learned:
  - "Turn a product description into requests a second, bytes stored and bytes sent."
  - "Compare each number with what one machine can do, and know when to stop estimating and measure."
  - "Size for the busiest moment, not the average."
summary: "Estimate requests, storage and network traffic to the nearest power of ten before you design, stop when the answer is clearly inside or outside what one machine can do, and measure when it is too close to call."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/estimate-load/fact-check-3.md
comprehension: pass       # round 2, 2026-12-24, reviews/estimate-load/comprehension-2.md
last_reviewed: 2026-12-24
---

# How big is it? Estimating load

## The short answer

**Estimate first, and only roughly.** Multiply a few guesses to get three
numbers: requests a second, bytes stored a year, and bytes sent a second.
Compare each with what one machine can do, a limit you either know or get
from a test.

By default, stop as soon as the comparison is clear. More than ten times under
the limit: it fits. More than ten times over: it cannot fit, so change the
design.

**Within ten times either way, the estimate cannot decide. Measure.** And
size for the busiest moment, not the average.

## Before you read

- You know that a server answers requests, and that a machine has a limited
  amount of memory, disk and network.
- Nothing else. The arithmetic is multiplication and division.

## In plain words

A caterer asked to feed a wedding does not count grains of rice. She asks how
many guests are coming, guesses two plates each, and knows within a minute
whether her kitchen can do it or she must hire a second one.

You can size a system the same way. You multiply a few guesses: how many
people use it, how often each one does something, and how big each thing is.
The result is rough. It is still enough to tell a system that fits on one
machine from a system that needs a hundred. This is a **back-of-the-envelope
estimate**: arithmetic short enough to fit on the back of an envelope.

```mermaid
flowchart TD
    A["People × actions each<br/>= things per day"] --> B["÷ 86,400 seconds<br/>= things per second"]
    B --> C["× size of each<br/>= bytes per second"]
    C --> D["Compare with what<br/>one machine can do"]
```

The work a system has to do is its **load**. Three kinds of load matter first:
requests arriving each second, bytes stored, and bytes sent over the network.

The aim is not an accurate number. The aim is to choose between designs, or
rule one out, before you build anything.

## When to choose what

### First: what the estimate is for

An estimate answers a design question: does this fit on one machine, and if
not, which part runs out first. Google's *Site Reliability Workbook* works an
example this way. It uses arithmetic to show that one machine cannot carry the
workload, then sizes the next design, and repeats.

So estimate when you are choosing a design. Once the system is running, stop
guessing and measure it.

### Then: the method

1. **Write down the guesses.** People, actions per person per day, and the
   size of each thing. If you need more than about six guesses, you are making
   the sum harder than it should be.
2. **Turn a daily count into a rate.** A day has 86,400 seconds. Divide.
3. **Multiply by size.** Rate times size gives bytes per second. Network
   speeds are given in bits, and a byte is 8 bits, so multiply by 8.
4. **Check each number against one machine.** Bytes stored against its disk,
   bytes sent against its network link, requests against what a test shows it
   can serve. The one that runs out first is the **constraint**: the part the
   design must deal with.
5. **Round guesses up, and keep the units on every line.** Units multiply
   like numbers: requests per day times bytes per request gives bytes per
   day. If a line's units do not come out as what you wanted, the line is
   wrong. Write large numbers as powers of ten: `2e7` means 2 followed by
   seven zeros.

Suppose a notes application. One million people use it each day. Each makes
20 requests, and 2 of those save a note of about 1 KB. A typical response is
10 KB. All of these are guesses.

A KB (kilobyte) is a thousand bytes, an MB (megabyte) a million, and a GB
(gigabyte) a billion. Mbps is megabits per second: a million bits each second.

```text
requests/day: 1e6 × 20     = 2e7
average/s:    2e7 ÷ 86,400 = about 230
saves/day:    1e6 × 2      = 2e6
stored/day:   2e6 × 1 KB   = 2e6 KB = 2 GB
stored/year:  2 GB × 365   = 730 GB
sent/s:       230 × 10 KB  = 2.3 MB
in bits:      2.3 MB × 8   = about 18 Mbps
```

Now compare. Suppose each machine has a network link of 1,000 Mbps and a disk
of 4,000 GB.

- **Network:** 18 Mbps is about 50 times under the link. It fits. Stop.
- **Disk:** 730 GB a year is about five times under the disk, before any
  backup copies. Too close to call. Check the guess behind it: write some
  realistic notes and see how big they are.
- **Requests:** 230 a second is an average, and there is no limit to compare
  it with yet.

We found no trustworthy general figure for how many
requests one server or one database can handle. It depends on what each
request does. Until you can test your own system, use the 230 to compare one
design with another, and treat "does it fit on one machine" as an open
question.

### The decision in one picture

![Compare the estimate with the limit. If it is more than ten times under the limit, it fits: stop estimating. If it is more than ten times over, it cannot fit: change the design and estimate again. Anywhere in between is too close to call: measure with a test or real traffic.](../assets/estimate-load/fits-or-measure.svg)

Why ten (our rule, not a source's): a chain of guesses is good to about one
power of ten. The napkin-math project, a maintained set of estimation
numbers, puts it as getting the power of ten right, because the digits in
front of it matter much less. A
gap smaller than ten times is inside the error of the estimate.

### Average and peak are two numbers

Step 2 gives an average. Systems fail in their busiest second. Estimate the
peak as its own number.

If you have traffic graphs, read the ratio of peak to average from them. We
found no published typical ratio for an ordinary service. So without graphs,
compare twice: at the average, and at ten times the average. If the two
verdicts differ, the peak is the first thing to find out.

## What it costs

An estimate takes minutes. Its costs come later, from trusting it too much.

- **A number that looks firmer than it is.** "2.3 MB a second" reads like a
  measurement. It is three guesses multiplied, so an error in any one of them
  carries straight into the answer. Keep the guesses written beside the answer, so that
  anyone reading it can see which one to question.
- **It goes out of date.** People sign up faster than planned, or a new
  version of the code makes each request more work for the machine. Redo the sum when
  an input changes.
- **It treats every request alike.** One count covers cheap requests and
  expensive ones. That is acceptable for a first design. For a running
  system, Google's reliability engineers advise measuring what requests cost
  in processor time and memory instead of counting them.
- **It cannot check its own inputs.** The arithmetic can be perfect and the
  guess about how many people will turn up can be wrong by ten times.

## Rough numbers

**Time.** At 86,400 seconds a day, 1 million things a day is about 12 a
second, and 1 billion is about 11,600.

**How long operations take.** These serve a second kind of estimate: how long
one request takes. Count the slow steps it makes and add up their times.

They were measured in October and November 2026 by the napkin-math project,
on rented cloud machines with 48 virtual CPUs. Most are one run on each of
three machine types, so trust the power of ten, not the digit. Each figure is
for one request of a fixed size, from 64 bytes for the memory read to about a
megabyte across the Atlantic. For disk and network, 99 in 100 operations
were faster than the time shown.

| Operation | Time |
|---|---|
| Random read from memory | 150 nanoseconds |
| Random read, solid-state drive | 200 microseconds |
| Random read, spinning disk | 25 milliseconds |
| Network, across the Atlantic | 100 milliseconds |

A microsecond is 1,000 nanoseconds. A millisecond is 1,000 microseconds.

**A real day.** Nick Craver of Stack Overflow published the site's figures
for 9 February 2016: 209 million HTTP requests at its load balancers. That
is about 2,400 a second on average.

The load balancers fed nine "primary" web servers, and two more that ran the
meta sites and staging. Spread over the nine alone, that is at most about 270
each. The author says they were over-provisioned on purpose, so this is what
they ran, not what a server can do.

## How it fails

### The average hides the peak

In 2013 Twitter reported more than 500 million tweets a day, about 5,700 a
second on average. During a television broadcast in Japan that August, one
second brought 143,199.

![Two bars for Twitter in 2013. The average over a day was about 5,700 tweets a second. The busiest second had 143,199, about 25 times the average.](../assets/estimate-load/average-vs-peak.svg)

*Source: Twitter's own post, 2013. An extreme case, not a typical ratio.*

Twitter absorbed that peak. The same post says that surges during the 2010
World Cup made the site unavailable for short periods.

Peaks also have a shape. Slack wrote in 2021 that it sees small peaks at the
top of every hour and half hour, from reminders and scheduled jobs. Its first
working Monday of the year goes from the quietest time to one of the busiest
days overnight.

*Defence:* estimate the peak separately, from your own graphs when you have
them. Ask what in your system happens on the hour.

### One request becomes many behind it

On Stack Overflow's day above, 209 million HTTP requests caused 505 million
database queries: about 2.4 each. Facebook reported in 2013 that loading one
of its popular pages fetched 521 separate items from its cache on average. (See
[Should you add a cache?](add-a-cache.md)) This
multiplication is **fan-out**. The rate at the front door is not the rate the
storage sees.

*Defence:* estimate each layer separately: the web servers, then the
database behind them. Multiply the front-door rate by
the calls each request makes.

### The demand guess is wrong

Google's account of the 2016 launch of Pokémon GO says the teams planned for
a target level of traffic, with a worst case of roughly five times that.
Actual traffic reached 50 times the target, and the launch had stability
problems. No arithmetic catches this.

*Defence:* pair the estimate with a plan for being wrong. Know which resource
runs out first, and how you would add more of it quickly.

### The reference numbers are old

The best-known table of operation times appears in two sets of talk slides
by Jeff Dean of Google, both dated 2009. Peter Norvig's site carries a
near-identical table with no date on it. The 2009 slides have no row for
solid-state drives at all.

*Defence:* use numbers that carry a date and conditions, and measure your own.

### The units slip

One line is in kilobytes and the next in bytes, and the answer is wrong by a
thousand. *Defence:* step 5 of the method.

## Going deeper

For readers with more experience.

**Request rate is a weak unit of capacity.** Google's book *Site Reliability
Engineering* (SRE) reports learning this the hard way. Queries differ widely
in cost, the mix shifts with the client and the time of day, and a ratio that
once held can change with a release. Our reading: use rates for the first
design, and measured resource cost per request after that.

**Typical values understate.** Dean's 2009 slides estimate 18 ms for a design
that reads 30 thumbnails in parallel, then note that this ignores variance (some
reads are slower than typical) and is "really more like 30-60 ms, probably". Fan-out makes it worse. In "The Tail
at Scale", an idealised model has each server slow, over a second, for 1
request in 100. A user request that needs 100 servers is then slow 63% of the
time: 1 − 0.99^100.

**The famous table has no single version.** The two 2009 slide decks we read
disagree with each other in three rows; for example, reading 1 MB from disk
is 30 ms in one and 20 ms in the other. Norvig's table is undated on the
page. Internet Archive copies of his page from 2003 to June 2010 show a
different table of five rows, labelled 2001. The table there now first
appears in a copy from 19 June 2010, after Dean's 2009 slides. That shows when it
reached the page, not who first compiled the numbers.

A popular interactive version that
shows the numbers "by year" is a model that extrapolates from older inputs,
not a set of measurements.

**How far the old table has drifted.** Its 250,000 ns to read 1 MB from
memory implies 4 GB a second. The 2026 measurement is about 30 GB a second on
one thread, seven to eight times faster. A random memory read has hardly moved: 100 ns in
the 2009 table, 150 ns measured in 2026.

**An estimate is not a capacity plan.** How much spare capacity to keep above
the estimate is a separate decision, with its own page planned.

## Check yourself

<details>
<summary>1. When has an estimate done its job, and when can it not decide?</summary>

It has done its job when the number is more than ten times under the limit
(it fits) or more than ten times over (change the design). Within ten times
either way it cannot decide, and you measure.

</details>

<details>
<summary>2. A service receives 50 million events a day, each about 1 KB. Roughly what are the average rate and the storage per day?</summary>

50 million ÷ 86,400 is about 580 a second on average. 50 million × 1 KB is
50 GB a day.

</details>

<details>
<summary>3. A system was sized for 600 requests a second, worked out from its daily total. It slows down for a minute at the start of every hour. What went wrong?</summary>

It was sized for the average. Something scheduled, such as reminders or
timed jobs, creates a peak on the hour that the daily total hides. Estimate
the peak as its own number.

</details>

## Read or watch next

- **Google, *The Site Reliability Workbook*, chapter 12** (about 25 minutes).
  The best free worked example: one design estimated, rejected and redone
  several times.
  [Read](https://sre.google/workbook/non-abstract-design/)
- **napkin-math** (one long page). Current measured numbers, costs, and four
  short rules for the arithmetic.
  [Read](https://github.com/sirupsen/napkin-math)
- **Jeff Dean, 2009 keynote slides** (a few minutes for the relevant slides).
  The numbers table and one example worked in three steps. We read the slides
  and did not watch the talk.
  [Slides](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf)
- **Slack, "Slack's Outage on January 4th 2021"** (9 minutes by the page's
  own label). Peak shape and a yearly step in traffic, in a real system. We
  read most of it.
  [Read](https://slack.engineering/slacks-outage-on-january-4th-2021/)

Reading times are our estimates unless stated.

## Sources

What each source was used for, and how much of it we read. For talks we read
slides only. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Google, *The Site Reliability Workbook*, chapter 12, [Introducing Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) | full text read; figures not seen | What an estimate is for; checking each resource against one machine; rounding up; units and powers of ten; early guesses weigh heavily |
| Simon Eskildsen, [napkin-math](https://github.com/sirupsen/napkin-math), README, numbers measured October to November 2026 | full text read | The operation times table and its conditions; about six assumptions; keep the units; getting the exponent right |
| Jeff Dean, [Designs, Lessons and Advice from Building Large Distributed Systems](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf), slides, file dated October 2009 | slides read | The 2009 numbers table; the 18 ms example and its note on variance |
| Jeff Dean, [Software Engineering Advice from Building Large-Scale Distributed Systems](https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf), slides, file dated March 2009 | slides read | The second version of the numbers table, and the rows where the two differ |
| Nick Craver, [Stack Overflow: The Architecture - 2016 Edition](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/), 2016 | partial read: daily statistics, server list, web tier and database passages | The day's request and query counts; nine web servers; over-provisioned on purpose |
| Twitter, [New Tweets per second record, and how!](https://web.archive.org/web/20160104122129/https://blog.twitter.com/2013/new-tweets-per-second-record-and-how), 2013 | partial read: the opening of the post, from an Internet Archive copy because the live page refused us | Average and peak tweets a second; the 2010 World Cup |
| Slack Engineering, [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/), 2021 | partial read: most of the article, by passages | Peaks on the hour and half hour; the first working Monday of the year |
| Google Cloud, [Bringing Pokémon GO to life on Google Cloud](https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud), 2016 | partial read: the launch section and closing list; graph not seen | Target, worst case and actual traffic |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), NSDI 2013 | partial read for this page: the introduction and one line of section 3 | 521 items fetched for one page |
| Dean and Barroso, [The Tail at Scale](https://www.barroso.org/publications/TheTailAtScale.pdf), 2013 | partial read: one section and its table | The 63% example |
| Google, *Site Reliability Engineering*, [Handling Overload](https://sre.google/sre-book/handling-overload/), 2016 | partial read: the section on queries per second | Request rate as a weak unit of capacity |
| Google, *Site Reliability Engineering*, [Software Engineering in SRE](https://sre.google/sre-book/software-engineering-in-sre/), 2016 | partial read: the capacity planning passages | Why an estimate goes out of date |
| Peter Norvig, [Teach Yourself Programming in Ten Years](https://norvig.com/21-days.html) | partial read: the timing table and page footer | A near-identical table, undated on the page |
| Internet Archive copies of Peter Norvig's page, fourteen captures from 2003-10-08 to 2011-05-23, for example [11 June 2010](https://web.archive.org/web/20100611205824/http://www.norvig.com/21-days.html) and [19 June 2010](https://web.archive.org/web/20100619021128/http://www.norvig.com/21-days.html) | partial read: the timing table only, by the fact checkers in rounds 1 and 2 | When the present table reached Norvig's page |
| Colin Scott, [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html) | partial read: the page's code and comments; the picture not seen | That the "by year" version is a model |

**Our own reasoning, not taken from a source:**

- The ten-times rule for when an estimate can decide. The napkin-math project
  says to aim for the right power of ten; the three-way rule built on that is
  ours.
- The notes application example, and every number in it.
- All the divisions by 86,400, and the
  per-server and per-request ratios for Stack Overflow.
- "About 25 times" for Twitter is the post's own figure; 143,199 ÷ 5,700
  confirms it.
- Estimating the peak as a separate number, checking the decision at ten
  times the average when you have no traffic graphs, and estimating each
  layer separately.
- Using the operation times by counting a request's slow steps and adding
  them. Dean's 2009 slides work their examples this way; the wording is ours.
- The comparison of the 2009 table with the 2026 measurements.
- That request rates suit a first design and measured cost suits a running
  system.
- "Pair the estimate with a plan for being wrong."

Not verified, and so left out: any typical ratio of peak to average, any
typical ratio of reads to writes, and any general figure for what one
database or server can handle. Three well-known books on this subject were
not opened and support nothing here. The workbook page shows a copyright year
of 2018 and no publication date, so the ledger gives no year.
