---
title: "How do you get from a blank page to a design?"
slug: design-method
type: foundation
stage: foundations
learned:
  - "Follow one loop: frame, list operations, estimate, sketch on one machine, find what breaks first, change one thing, repeat."
  - "Justify every part of a design by the number or failure that forced it, and leave out parts nothing forced."
  - "Record each decision with its reason, the alternatives rejected, and when its limit is due."
summary: "Start from the simplest design that could work, compare your estimates with its limits to find what breaks first, change one thing, and repeat; then examine failure, operation and cost, and record what you decided and rejected."
minutes: 13
status: published
fact_check: pass          # round 1, 2026-12-24, reviews/design-method/fact-check-1.md
comprehension: pass       # round 2, 2026-12-24, reviews/design-method/comprehension-2.md
last_reviewed: 2026-12-24
---

# How do you get from a blank page to a design?

## The short version

**Grow the design from the simplest one that could work.** Frame the
problem, list its operations and estimate its size. Sketch everything on
one machine. Compare
your numbers with that design's limits and find what breaks first. Change
one thing to remove that one problem, and compare again.

When nothing breaks, ask how the design fails, how it is run and what it
costs. Then record each decision, the number that forced it and what you
rejected.

Experienced designers argue for working this way. Nobody we read has
measured it against designing the final system first.

## Why this matters

The earlier steps each gave you a piece: requirements, targets, estimates,
and a sense of which decisions are hard to undo. None of them says what to
draw first, or when to add a part. Without an answer to that, a design goes
wrong in one of two directions.

### A part whose running cost kept growing

Segment, a company that forwards its customers' event data to other
services, published an account in 2018. Its first design was small: a
program that took events and put them in a queue. To keep a fault in one
destination from affecting the others, the team split the work into one
service for each destination.

Then the services passed 140, and shared code drifted between versions.
Three full-time engineers spent most of their time keeping the system
alive. The team merged it back into one service. Merging cost them
something too: faults were less isolated.

### A change made late

Notion, which makes a note-taking product, published an account in 2021.
One database had served it for five years. Then a routine clean-up process
inside the database began to stall, and the team faced a state in which
the database would stop accepting writes.

They split the data across many databases before that happened. Their own
lesson is that they should have split sooner: waiting until the database
was under heavy strain left them little freedom in how to migrate. A
footnote gives the other side. Splitting too early can constrain a product
before it is well defined.

One team added parts and paid for them later. The other waited until the
change was urgent. A method has to say **when** a change is due, and a
number is what tells you. For Segment that number could have been engineer
time spent on upkeep; for Notion, how fast the database neared its limit.

## The idea

### You already work this way with code

You do not write a large program whole and run it for the first time at the
end. You get something small running and extend it.

Frederick Brooks, in his 1986 report "No Silver Bullet", argues that whole
systems should be made the same way: grown, not built. Crediting Harlan
Mills, he says a system should first be made to run, even if it does
nothing useful, and then be filled in bit by bit. Going back is
then cheap, and, in his words, "One always has, at every stage in the
process, a working system."

### Google's version puts a number at every step

Google's *Site Reliability Workbook*, a book by its operations engineers,
has a chapter that teaches a method under the name Non-Abstract Large
System Design. You begin with a problem statement and gather requirements.
Then you go through designs of increasing sophistication until one is good
enough.

"Non-abstract" means the sketch is turned into concrete
estimates of machines, memory and disk, several times along the way.
Without that, the authors say, it is tempting to design systems that do not
translate to the real world.

The chapter's first design is the smallest one: "The simplest starting
point is to consider running our entire application on a single computer."
In its example that design fails the arithmetic on disk writes and on
memory. The
authors say of a design found unfeasible that the step was not a waste of
time.

![The method is a loop, read from the top. Frame the problem and list the operations. Estimate its size. Sketch the simplest design, on one machine. Compare the numbers with the limits and ask what breaks first. If something breaks, change one thing and compare again. If nothing breaks, examine failure, operation and cost, then record the decisions and what was rejected.](../assets/design-method/design-loop.svg)

*The method as a loop. You leave it when no comparison fails.*

The part of a design that runs out first is its **bottleneck**. The loop
removes one at a time.

### Why grow a design: argued, not measured

Three arguments:

- **You cannot specify it in advance.** Brooks says it is impossible to
  specify a modern software product completely and correctly before some
  versions of it have been built and tried.
- **You cannot foresee the consequences.** John Ousterhout, a computer
  science professor, said in a 2022 podcast interview that a system of any
  size cannot be designed up front and come out right. No one can picture
  every consequence of a design decision. He was speaking of designing
  software; applying it to systems of machines is our step.
- **A simple design that fails tells you where.** This is our reading of
  the Google chapter. A one-machine design that fails on memory has told
  you memory is the limit to design around.

We found no measurement showing that growing a design beats designing it
whole. Brooks's evidence is his students' teams, and one cited paper we
did not open.
Ousterhout adds the limit on the other side: doing no design and fixing
things as they break is wrong too. His rule is to design until you can no
longer picture what will happen, then build and look.

## How to do it

The steps below are a default order, not a rule. The Google chapter says
that in practice its authors bounce between questions. arc42, a published
template for describing architecture, says its activities have no fixed
order, yet says to clarify the most important quality requirements before
anything else.

1. **Frame the problem.** Answer the six questions of
   [step 1](what-is-system-design.md), with requirements from
   [step 2](../decisions/requirements-first.md) and targets from step 3.
2. **List the operations and follow the data.** A handout from Google's
   design workshop asks which operations exist, what goes in and out of
   each, and which of them change stored data. Then, for each operation,
   what is read and what is written.
3. **Estimate.** Requests a second, bytes stored and bytes sent, at the
   average and at the peak, as in
   [step 4](../decisions/estimate-load.md). Add how fast each grows in a
   year.
4. **Sketch the simplest design that could work.** One program and one
   database on one machine.
5. **Compare, and find what breaks first.** Set each estimate against the
   limit it meets: bytes stored against the disk, bytes sent against the
   network link, requests against a request limit (see below). Write beside each limit
   how long until you reach it.

   Targets about failure are checked here too, inside the loop. For a
   target such as "no accepted write is lost", ask what the failure of one
   machine would lose. Step 7 is the wider sweep after the loop.
6. **Change one thing.** Choose the change that removes that one
   bottleneck or failure. The candidates are few: a larger machine, a copy
   that answers reads, a second machine that stores each write, splitting
   the data across machines, a store of ready answers (a cache), or a line
   where work waits (a queue). The building-block steps teach each one.
   Prefer the change that adds least. Estimate again, since the new design
   has new limits. Go back to 5 until no comparison fails at the peak.
7. **Examine failure, operation and cost.** The handout's questions: what
   is the scariest thing that can happen, how does the design defend
   against it, and what would preventing it cost. It also wants monitoring designed
   now, and asks whether the design is as simple as it could be. Count the
   machines. Name who does any manual work the design adds.
8. **Record.** For each change: the decision, the number that forced it,
   the alternatives you rejected, what it costs, and when to look again.
   Mark the decisions that are hard to undo, which step 5 taught.

### Where a request limit comes from before anything is built

Step 4 found no trustworthy general figure for the requests one machine
can serve. You have three places to get one, best first:

- **A test.** A **load test** sends a system artificial traffic until it
  stops meeting its target. Build design 1 as a rough prototype and test
  it, or test one part alone, such as the database.
- **A measurement you already have.** A comparable system you run, or a
  published figure for the part, with its source, date and conditions.
- **A stated supposition.** Write the number, mark it untested, and name
  the test that will replace it.

The third is allowed; hiding it is the mistake. The handout calls its
calculations a sanity check and says load testing is still a necessity.
Figma, which makes a design tool, wrote in 2024 that its databases team
used past data and load tests to put numbers on its limits, and so to
predict its runway: the time left before a limit is reached.

### The artefact is a short history of designs

You end with four things: the framing, the estimates, a sketch of each
design, and a log with one entry for each change:

```text
Decision:  what changed
Forced by: the number and the limit it met
Rejected:  the alternatives, and why
Costs:     what you gave up
Revisit:   the number that reopens this
```

Steps 7 and 8 of this path teach how to write and draw the result.

## A worked example

Take the parcel tracker from [step 1](what-is-system-design.md). Every
figure is our assumption. Each limit is a supposition of the third kind
above: untested, to be replaced by a load test.

**Frame.** A courier delivers 1 million parcels a day, with 10 scans and
20 lookups for each. A lookup answers within 1 second for 99% of requests.
A scan the tracker has accepted is not lost. Step 1 also said a rush of
lookups must not block scans.

**Operations.** Two. A scan writes one record. A lookup reads one parcel's
records.

**Estimate.** Suppose a scan record is 200 bytes. Step 4 says to compare at
the average and at ten times the average. We assume parcel numbers do not
grow; otherwise each request limit needs a date.

```text
scans/s:    10,000,000 ÷ 86,400 ≈ 116
lookups/s:  20,000,000 ÷ 86,400 ≈ 231
both:       116 + 231 = 347
peak:       347 × 10 = 3,470
stored/day: 10,000,000 × 200 B = 2e9 B
            2e9 B = 2 GB
stored/yr:  2 GB × 365 = 730 GB
```

**Design 1: one machine.** One program and one database. Suppose its disk
holds 4,000 GB. Suppose it serves 3,000 requests a second, scans or
lookups, before lookups miss their target.

```text
disk:    4,000 ÷ 730 ≈ 5.5 years to fill
average: 3,000 ÷ 347 ≈ 8.6 times under
peak:    3,470 ÷ 3,000 ≈ 1.16 times over
```

The disk is not first. Requests at the peak are. Both gaps are under ten
times, so by step 4 neither is settled; find out the peak first. Suppose
the courier's records confirm a holiday peak near ten times the average.

**Iteration 1, forced by 3,470 against 3,000.** At the peak, scans are
116 × 10 = 1,160 a second and lookups 231 × 10 = 2,310. The change that
adds least here is a copy of the database on another machine, which
answers lookups. Such a copy is a **replica**. The building-block step on
replication explains how it works, and
[Should you add read replicas?](../decisions/read-replicas.md) when to use
one.

That page gives the catch: a copy must apply every write too. Suppose
applying a scan costs a copy one request. One copy would then carry all
3,470, and nothing is gained. Two copies share the lookups:

```text
machine 1: 1,160 scans
each copy: 1,160 + 2,310 ÷ 2 = 2,315
copy:      3,000 ÷ 2,315 ≈ 1.3 times under
machine 1: 3,000 ÷ 1,160 ≈ 2.6 times under
```

Every comparison now passes at the peak, so this loop ends. The gaps are
inside ten times, so a load test must confirm them.

The change raises a requirement. A copy runs a little behind, so an answer
can be slightly old. Step 1 asked how old an answer may be; now it needs a
number.
[How fresh do reads need to be?](../decisions/how-consistent.md) covers it.

**Iteration 2, forced by 116 a second of lag against 0.** Ask the second
target what one failure would lose. If the first machine's disk dies, the
scans the copies have not yet received are gone. Each second a copy is
behind is 116 accepted scans on average, and 1,160 at the peak. The target
is none.

Change one thing: a fourth machine must store each scan before the tracker
replies "accepted". It is a **standby**: a copy that answers no lookups.
It applies 1,160 scans a second at
the peak, under its 3,000. Lookups stay on the other copies, so a rush of
them cannot delay scans.

![Three designs of the parcel tracker, one below the other. Design 1 is one machine holding the program and the database. Design 2 adds two copies on other machines that answer lookups, forced by a peak of 3,470 requests a second against a supposed limit of 3,000. At the peak the first machine then takes 1,160 requests a second and each copy 2,315. Design 3 adds a standby that stores each scan before it is accepted, forced by 116 scans at risk for each second the copy lags against a target of none lost. All figures are assumed.](../assets/design-method/tracker-three-designs.svg)

*Each design adds one part, and a number forced it. Figures are assumed.*

**Examine.** Failure: when the standby is unreachable, the tracker refuses
scans, and scanners keep them and send them again, as step 1 required.
Resent scans arrive twice;
[How do you make a retry safe?](../decisions/idempotency.md) covers that.
Operation: measure how far each copy is behind. Cost: four machines where
there was one.

**Record.**

```text
Decision:  two copies answer lookups
Forced by: peak 3,470/s; limit 3,000/s
Rejected:  a larger machine (a rush of
           lookups could still block
           scans); splitting the data
           (the disk lasts 5.5 years)
Costs:     answers can be slightly old;
           two more machines
Revisit:   a copy's load nears 3,000/s

Decision:  a standby stores each scan
           before the reply
Forced by: 116 scans lost for each
           second of lag; target 0
Rejected:  a nightly backup alone (a
           day is 10,000,000 scans)
Costs:     a scan waits for two disks;
           one more machine
Revisit:   scans wait too long for
           their reply

Limits:    disk full in 5.5 years;
           decide by year 4
```

This is one reasonable design, not the only one.

## Where it goes wrong

- **Boxes without numbers.** You notice it when nobody can say which
  number forced a part. Every entry in the log should have a "forced by".
- **The estimate is taken as proof.** The handout's warning: calculations
  check a design, and a load test is still needed. You notice it when a
  limit is neither tested nor marked untested.
- **A change nothing forced.** Notion's footnote warns against splitting
  early. You notice it when the reason given is a future you have not
  estimated.
- **The next change comes late.** Notion's main lesson. You notice it when
  a limit has no date beside it.
- **Two things change at once.** You then cannot tell which one removed
  the bottleneck, or which one added the new cost.
- **The design is shown only when polished.** Tanya Reilly, writing in
  2019 about design reviews at Squarespace, a website-building company,
  says designs reached its organisation-wide review very polished. By
  then the author was invested and major changes were not welcome.
- **The alternatives are missing.** Rust, the programming language
  project, has a proposal template that asks why not to do it and which
  other designs were considered. Its process notes that proposals that are not candid about drawbacks or alternatives tend to be received
  poorly.
- **The steps are run once, in order.** The Google chapter says each of
  its iterations revealed new requirements. Going back is the method
  working.

## Check yourself

<details>
<summary>1. What are the steps of the method, in order?</summary>

Frame the problem. List the operations and follow the data. Estimate. Sketch the simplest
design, on one machine. Compare the numbers with its limits and find what
breaks first. Change one thing and compare again, until nothing breaks.
Then examine failure, operation and cost, and record each decision with
what you rejected.

</details>

<details>
<summary>2. A service expects 15 writes a second on average. A test shows one machine takes 2,000. A colleague proposes splitting the data across four databases now. What do you say?</summary>

Nothing forces it. At ten times the average the load is 150 a second, and
2,000 ÷ 150 is about 13 times under the limit. Keep one database. Record
the split as a rejected alternative, with the write rate that would reopen
it.

</details>

<details>
<summary>3. A design passed every comparison. Eighteen months later the database is nearly full and the team must migrate in a hurry. What was missing?</summary>

Time. The comparison said the data fits and did not say for how long.
Beside each limit, write how fast you approach it and when you will reach
it, and plan the next change with room to spare.

</details>

## Read or watch next

- **Google, *The Site Reliability Workbook*, chapter 12** (about 25
  minutes). The method worked from one machine to several data centres,
  with arithmetic at every step. Read in full.
  [Read](https://sre.google/workbook/non-abstract-design/)
- **Google, Non-Abstract Large Scale Design workbook** (7 pages). The
  method as a checklist to keep beside you. Read in full.
  [Read](https://static.googleusercontent.com/media/sre.google/en//static/pdf/nalsd-workbook-a4.pdf)
- **Frederick Brooks, "No Silver Bullet"**, sections 5.2 and 5.3 (about
  two pages). The argument for growing a system. We read those sections.
  [Read](https://www.cs.unc.edu/techreports/86-020.pdf)
- **Figma, "How Figma's databases team lived to tell the scale"** (a long
  post). A design changed in steps, timed by measured limits. Read in
  part.
  [Read](https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/)

## Sources

What each source was used for, and how much of it we read. Nothing was
watched or listened to. Figures and diagrams in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Google, *The Site Reliability Workbook*, chapter 12, [Introducing Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) (no publication date on the page; its footer carries a 2018 copyright line) | full text read; the figures were not seen | The method's name; problem statement, requirements, then designs of increasing sophistication; what "non-abstract" means and the temptation without it; the one-machine starting point, quoted; that design failing on disk and memory; an unfeasible design not being a waste of time; the authors bouncing between questions; each iteration revealing new requirements |
| Google SRE, [Non-Abstract Large Scale Design Workbook](https://static.googleusercontent.com/media/sre.google/en//static/pdf/nalsd-workbook-a4.pdf), handout to the SRE Classroom workshop (undated; no author named) | full text read | Operations, inputs and outputs, and which change state; following the data; the review questions on the scariest failure, the defence and the cost of a fix; monitoring in the design phase; "as simple as it could be"; calculations as a sanity check, with load testing still needed; with "as simple as it could be", the ground for our "prefer the change that adds least" |
| Google SRE, [SRE Classroom: Distributed PubSub slides](https://static.googleusercontent.com/media/sre.google/en//static/pdf/nalsd-pubsub-slides.pdf) (undated) | slides read in part: the opening, problem statement, requirements, the first walk-through, the bill of materials, "Last thoughts"; speaker notes are not in the file | The exercise ending in a count of machines, which our "count the machines" follows |
| Frederick Brooks, [No Silver Bullet](https://www.cs.unc.edu/techreports/86-020.pdf), technical report, 1986 | partial read: sections 5.2 and 5.3 | A product cannot be specified completely before versions are built and tried; grow, not build, credited to Harlan Mills; made to run first, then filled in; cheap backtracking; a working system at every stage, quoted; his evidence being his own classes and one cited paper, not opened |
| John Ousterhout interviewed by Jeff Doolittle, [SE Radio 520](https://se-radio.net/2022/07/episode-520-john-ousterhout-on-a-philosophy-of-software-design/), 2022 (page dated 12 July 2022; confirmed by the fact checker) | partial read: about three minutes of the publisher's automatically generated transcript, on when to design; the rest only searched by keyword; not listened to | A system of any size cannot be designed up front and come out right; nobody can picture all consequences; no design at all is wrong too; design until you cannot picture what happens, then build |
| arc42, [Method](https://arc42.org/method) (undated; footer 2003 to 2026) | partial read: the introduction, the text describing its six activities, the two principles | Activities with no fixed order; the most important quality requirements first |
| The Rust project, [RFC process README](https://github.com/rust-lang/rfcs) and [template](https://github.com/rust-lang/rfcs/blob/main/0000-template.md) (living documents, read 2026-12-24) | partial read: the README's opening and process sections; the template's headings and prompts | The prompts on why not to do it and which other designs were considered; proposals not candid about drawbacks or alternatives being poorly received |
| Tanya Reilly, Squarespace, [The Power of "Yes, if"](https://engineering.squarespace.com/blog/2019/the-power-of-yes-if), 2019 (year from the address) | partial read: the opening, the list of problems, the template passage, most of "Architecture Review" | Designs arriving polished, with the author invested; "operational work", which our "who does the manual work" follows |
| Figma, [How Figma's databases team lived to tell the scale](https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/), 2024 | partial read: the introduction, the passages on limits and runway, the goals, the closing | Past data and load tests to quantify limits, which two of our three sources of a request limit follow; runway |
| Garrett Fidalgo, Notion, [Herding elephants: Lessons learned from sharding Postgres at Notion](https://www.notion.com/blog/sharding-postgres-at-notion), 2021 | partial read: "Deciding when to shard", the start of the design section, the first two lessons, footnote 1 | One database for five years; the stalled clean-up process and the risk of writes stopping; the lesson to split sooner; the footnote on splitting too early |
| Alexandra Noonan, Segment, [Goodbye Microservices](https://segment.com/blog/goodbye-microservices/), 2018 (now served from twilio.com) | partial read: the opening, the first design, where the direction reversed, "Trade Offs", the conclusion | The first design; one service for each destination; over 140 services; three engineers; merging back and its cost |

Limits of one machine come from this handbook's own
[step 4](../decisions/estimate-load.md), which found no trustworthy general
figure for requests a second. The 4,000 GB disk is the illustrative figure
that page uses. That a copy must apply every write comes from this
handbook's published page on read replicas.

**Our own reasoning, not taken from a source:**

- The eight steps as a set and their order. Each draws on a source named
  beside it; the list, and "change one thing", are ours. The Google
  chapter shows designs changed one named problem at a time; it does not
  state a rule.
- That a failed simple design tells you which limit to design around. The
  chapter says the step was not wasted, because it taught how to reason
  about the system's constraints; it names no single limit.
- Carrying Ousterhout's remarks from software design to systems of
  machines.
- The three places a request limit can come from before anything is
  built, as a list and in that order; a published figure and a stated
  supposition as sources of one; and that hiding a supposition is the
  mistake.
- That failure targets are checked inside the loop by asking what one
  failure would lose.
- The list of candidate changes in step 6.
- The numbers Segment and Notion could have watched.
- The lesson drawn from Segment and from Notion: that both are failures of
  timing, and that a number says when a change is due. Segment's post does
  not say its split was unforced, and we do not claim it.
- Writing a date beside each limit. It applies Figma's runway and Notion's
  lesson.
- The log format, and "forced by" as a test of each part.
- The parcel tracker: every figure, the supposed limit of 3,000 requests
  a second, the supposition that applying a scan costs a copy one request,
  the peak of ten times, both iterations, the rejected alternatives and
  the record.
- How to notice each mistake, and the mistakes "two things change at once"
  and "the steps are run once, in order"; the Google chapter says each
  iteration revealed new requirements.
- That nobody has measured growing a design against designing it whole. We
  found no such measurement; we cannot show that none exists.

**Things we did not verify and left out:** "Gall's law", the saying that working complex systems evolve from simple ones, which we read only on Wikipedia and not in John Gall's *Systemantics*;
Ousterhout's book *A Philosophy of Software Design* and its advice to
design a thing twice; Brooks's *The Mythical Man-Month*; a Prime Video
account of rebuilding a service; any figure for what one machine can serve;
any figure for how much time or money iteration saves.

The research notes for this page are kept in the project repository.
