---
title: "What is system design, and what is a design for?"
slug: what-is-system-design
type: foundation
stage: foundations
learned:
  - "Say what a design is: decisions about structure, with their reasons, judged by named qualities and not by a best answer."
  - "Ask six questions of any system before a technology is named, and write the answers on one page."
  - "Sort decisions by how hard they are to undo, and spend your care on the hard ones."
summary: "System design is deciding how a system is put together so it meets its requirements within its limits; a design is those decisions with their reasons, written down so others can check them."
minutes: 13
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/what-is-system-design/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/what-is-system-design/comprehension-1.md
last_reviewed: 2026-12-24
---

# What is system design, and what is a design for?

## The short version

**System design is deciding how a system is put together**: which parts it
has, what each does and how they talk. You decide so that the system meets
its requirements, within its limits, without knowing the future.

There is no right answer to find. Most choices buy one quality and pay with
another, so the work is choosing what to pay for.

**A design is that set of decisions, with their reasons.** You write it down
so that other people can check it before it is built. Spend your care on the
decisions that would be hard to undo.

## Why this matters

Code often tells you when it is wrong: a test fails, usually the same day. A
decision about structure gives no such signal. Its consequences show at a
size you have not reached, under a failure you have not had, or after years
of change.

### A cost that showed only at size

Amazon Web Services (AWS) published an account of a 2020 failure of its
Kinesis service. Each server in the fleet that receives requests kept
operating-system threads for every other server in that fleet. So the
threads one server needed grew in step with the number of servers.

A relatively small addition of servers took every one of them over the
thread limit in the operating system's configuration. They could no longer
build the data they use to route requests. AWS calls the added servers the
trigger and not the root cause. The decision was a thread for every other
server: a cost that grows with the fleet, against a fixed limit.

### A sensible rule that made a rare failure total

Meta published an account of Facebook's 2021 outage. A maintenance command
cut every connection between its data centres, and a bug in a checking tool
let the command through.

The servers that turn Facebook's names into addresses announce their own
addresses to the internet, which is how traffic finds them. They were
designed to stop announcing when they could not reach the data centres.
That is taken as a sign of an unhealthy connection. With every connection
gone, all of them withdrew at once: running, and unreachable. As we read
it, the rule suited one site being cut off, not all of them.

Repair was slow too, since the data centres had been made hard to get into,
for security. The post's author judges the slower recovery worth the
everyday protection.

In both accounts the part that made the failure large worked as designed.
James Hamilton, in a 2007 paper on running large internet services, wrote:
"We have long believed that 80% of operations issues originate in design
and development." That is a belief, not a measurement.

## The idea

### There is no agreed definition, so here is ours

Martin Fowler, who writes on software architecture, reports that
"architecture" is an overloaded word. The definitions we read fall into three
families:

- **Structure.** The international standard on describing architecture, as
  quoted on its website, speaks of a system's elements, their relationships
  and the principles of its design and evolution.
- **Shared understanding.** Ralph Johnson, whom Fowler quotes,
  calls it the understanding a system's expert developers share: the
  important stuff, whatever that turns out to be.
- **What is hard to change.** Johnson again, through Fowler: the decisions
  you wish you could get right early. Fowler adds: because people see
  them as hard to change.

This handbook uses **system design** for the activity: deciding structure
to meet requirements within constraints. A **requirement** is a fact the
finished system must satisfy. A **constraint** is a limit you do not get to
change, such as a budget, a team, a deadline or a law. We use
**architecture** for the part of the result that is important and hard to
change. That is our choice of words.

### There is no best design

Butler Lampson's 1983 paper of hints for system designers says a system
probably has no best design, in whole or in any major part. Avoiding a
terrible one matters more, he says.

One reason is that the things a design is judged by pull against each
other. Kate Matsudaira, in a book chapter on scalable web systems, gives an
example: adding servers buys capacity and costs you a system that is harder
to manage.

### The qualities, as this handbook defines them

We read three lists: an international standard on software
quality as a web portal presents it, AWS's design guidance, and
Matsudaira's chapter. They do not agree. **Reliability** has three
meanings. In the standard it is performing specified functions under
specified conditions for a specified time, with availability as a part of
it. AWS means doing the intended job correctly whenever expected, and lists availability
separately. Matsudaira means that the same data
comes back and that what is written persists.

From here on, these words mean the following. **Load** is the work
arriving, such as requests each second.

| Quality | What we mean |
|---|---|
| **Reliability** | It does what it is meant to do, correctly, whenever it is expected to |
| **Availability** | The share of time it is working and reachable |
| **Durability** | Data, once stored, is not lost |
| **Performance** | How quickly it answers and how much work it gets through, for the resources it uses |
| **Scalability** | It can take more load, and adding the capacity is little work |
| **Maintainability** | It can be changed, corrected and adapted with reasonable effort |
| **Operability** | Running, diagnosing and updating it is little work |
| **Security** | Only those entitled to can read or change it |
| **Cost** | All it costs to own, including the time of the people who build and run it |

A service that answers every request with the wrong balance is available
and not reliable.

Each is a level you choose, not a maximum. Google's book *Site Reliability
Engineering* says 100% is the wrong reliability target for nearly
everything, since users cannot tell the difference at the extreme.

### The path follows the shape of the work

This order is ours.

![The path has five stages, read from the top. One, foundations, steps 1 to 8: frame the problem and capture a design. You are here. Two, building blocks, steps 9 to 20: what each part does, and why. Three, decisions, steps 21 to 47: which part, and what it costs. Four, strategies, steps 48 to 64: staying up, running, growing. Five, case studies, steps 65 to 72: whole systems, start to end.](../assets/what-is-system-design/five-stages.svg)

*The five stages of this handbook. Each needs the one above it.*

Foundations frame a problem before any technology is named. Building
blocks come next, since you cannot weigh a trade between parts whose
workings you do not know. Decisions choose between parts. Strategies keep
a whole system working under failure and load. Case studies use it all.

## How to do it

Before any technology is named, write an answer to each of six questions.
One line each is enough to start.

1. **What must it do, and for whom?** Name the users and the few things
   they do most. Say what it will not do. Step 2,
   [What must you know before you design?](../decisions/requirements-first.md),
   teaches this.
2. **How much, and how good?** Give size as numbers: users, requests, data.
   Then say which qualities matter most here, and at what level. Step 4,
   [How big is it?](../decisions/estimate-load.md), teaches size. Step 3,
   on choosing targets for speed and uptime, teaches levels.
3. **What limits you?** Write the constraints: money, people, time, law,
   and the systems already there. Step 2 covers limits too.
4. **What do you not know?** Google's book *Software Engineering at
   Google* says
   engineering decisions are often based on imprecise estimates of time
   and growth. Write each unknown as an assumption someone can correct.
   Gregor Hohpe, in a talk on thinking like an architect, says a choice
   you can put off is worth more the more uncertain things are. So for
   each unknown, ask whether the decision that depends on it can wait.
5. **Which decisions would be hard to undo?** Jeff Bezos, in Amazon's
   letter to shareholders for 2015, separates decisions that are nearly
   irreversible, which deserve slow care, from the reversible majority,
   which should be made quickly. Step 5, on which decisions are hard to
   reverse, teaches how to tell them apart.
6. **What happens when a part fails, or the load is ten times larger?**
   The first of three tenets Hamilton credits to Bill Hoffman is to expect
   failures. The
   building blocks, steps 9 to 20, teach how parts fail. The strategies,
   steps 48 to 64, teach what to do about it.

### Hard to undo is not fixed

Fowler's example is a database schema, the layout of its tables. It is
usually treated as architecture, since it is hard to change once live. A
colleague of his built a way to change and migrate it readily, and it
stopped being architecture. So one answer to question 5 is to make the
decision cheaper to undo. Johnson's warning is the limit: make everything
changeable and the whole system becomes very complex.

### The artefact is a page of decisions with reasons

The six answers, the structure you choose and what you gave up for it are a
design. The standard on describing architecture keeps two things apart: the
architecture, which is abstract, and its description, which is an artefact.
The design is the decisions. The document is how other people check them.

Malte Ubl, an engineer writing on his own site about design documents at
Google, describes them as informal documents written before coding. They
record the high-level approach and the key decisions, with emphasis on the
trade-offs considered. The first function he lists is finding design
problems while changing them is still cheap. We found no trustworthy figure
for how much cheaper.

Michael Nygard, in a 2011 post on recording decisions, says one of the hardest
things to keep over a project's life is the motivation behind a decision.
Without it, a newcomer can only accept the decision blindly or change it
blindly.

Step 6 teaches a method for getting from these answers to a structure.
Steps 7 and 8 teach how to write a design down and how to draw it.

## A worked example

Suppose a courier delivers 1 million parcels a day. Its **parcel tracker**
lets customers see where a parcel is. Every figure here is our assumption.

![Drivers and depot staff scan each parcel at every handover, about 10 million scans a day. The scans go into the parcel tracker, which keeps each parcel's history. Customers ask it where a parcel is, about 20 million lookups a day. All figures are assumed.](../assets/what-is-system-design/parcel-tracker.svg)

*The parcel tracker and the people who use it. Figures are assumed.*

1. **What, for whom.** Drivers and depot staff scan a parcel at each
   handover. A customer enters the tracking number from the label and sees
   where the parcel is, with its history. The tracker does not plan routes
   or take payment.
2. **How much, how good.** Say 10 scans a parcel: 1,000,000 × 10 =
   10,000,000 scans a day. A day has 24 × 60 × 60 = 86,400 seconds, so
   10,000,000 ÷ 86,400 ≈ 116 scans a second on average. Say 20 lookups a
   parcel: 20,000,000 ÷ 86,400 ≈ 231 a second. Assume two targets. A
   lookup answers within 1 second for 99% of requests. A scan the tracker
   has accepted is not lost: that is durability of stored data, not a
   promise that the service never fails.
3. **Limits.** Scanners are handheld devices in vans, often with no signal.
   Their software is updated slowly.
4. **Unknowns.** The peak. Lookups bunch on the morning of delivery, and
   parcels multiply before holidays. Assume a peak several times the
   average until step 4 gives a method. The choice of machines can wait
   for that number. The tracking number format cannot.
5. **Hard to undo.** The tracking number format is printed on labels and
   sits in customers' messages. The scan message format lives on thousands
   of devices. The layout of the tracking page can change in an afternoon.
6. **Failure and growth.** A van without signal sends its scans late. If
   the tracker itself is down, scanners must keep their scans and send
   them later. A scanner that gets no reply sends a scan again. Ten times
   the load is 116 × 10 = 1,160 scans and 231 × 10 = 2,310 lookups a
   second on average. Ask what would have to change at that size, and
   do not build it yet.

The answers raise four design questions that code alone does not settle:

- **Should scans and lookups share machinery?** A failed lookup can be
  tried again. A lost scan leaves the record wrong for good. A rush of
  lookups must not block scans.
- **How old may an answer be?** If a scan from a minute ago is not shown
  yet, decide whether that is acceptable.
  [How fresh do reads need to be?](../decisions/how-consistent.md) is the
  later step.
- **What does a customer see when scans arrive twice, or out of order?**
  "Delivered" may arrive before "out for delivery".
  [How do you make a retry safe?](../decisions/idempotency.md) covers the
  duplicate. A later step covers order.
- **Which choices are fixed for years?** The tracking number, at least.

None of these needed a technology.

## Where it goes wrong

- **A technology comes first.** You notice it when the first sentence of a
  design names a product and the six answers are missing.
- **Qualities stay as words.** "Fast" and "reliable" decide nothing. You
  notice it when no design could fail the stated goal.
- **Every decision gets the same care.** Bezos warns that large
  organisations tend to apply the heavy process to reversible decisions
  too, and become slow. Fowler's rule of thumb: "an architect's value is
  inversely proportional to the number of decisions he or she makes". The
  aim is to leave fewer decisions hard to undo, as with the schema above.
- **The document has no trade-offs.** Ubl says a document with no
  trade-offs or alternatives is an implementation manual, and writing the
  code would probably have been better. You notice it when nothing was given up.
- **The reason is lost.** Nygard's point: with the reason gone, a decision
  is kept or dropped blindly.
- **Capacity is built before it is needed.** Matsudaira says investing in
  scaling ahead of need is generally not a smart business proposition,
  though some forethought saves substantial time later.
- **One picture is taken for the design.** Frederick Brooks, in his 1986 report
  "No Silver Bullet", observes that software has no natural picture: a
  diagram of it is several graphs laid over one another. You notice it
  when a question about failure has no place on the drawing.

## Check yourself

<details>
<summary>1. What is a design, and what is the written document for?</summary>

A design is a set of decisions about a system's structure, with their
reasons, made to meet requirements within constraints. There is no best
one: it is judged by the qualities it trades. The document lets other
people check the decisions before the system is built, and keeps the
reasons.

</details>

<details>
<summary>2. Your team gives every design decision the same two-hour review. What do you change?</summary>

Sort decisions by how hard they are to undo. Reversible ones are made
quickly by one person or a small group. The few that are nearly irreversible, such as
a format that customers or devices will hold for years, get the slow
review and a written reason.

</details>

<details>
<summary>3. A service ran for three years. A small addition of servers takes all of it down, with no code change. Where do you look?</summary>

At the structure, not the last change. Look for a cost per server that
grows with the number of servers, such as a connection or thread to every
peer, and a fixed limit it has now crossed. The added servers were the
trigger and not the cause.

</details>

## Read or watch next

- **Martin Fowler, "Who Needs an Architect?"** (3 pages). Why design is
  the important, hard-to-change part. Read in full.
  [Read](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf)
- **Meta, "More details about the October 4 outage"** (short post). A
  trade-off named by the people who made it. Read in full.
  [Read](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/)
- **Malte Ubl, "Design Docs at Google"** (the page says 11 minutes). What
  the artefact is and when not to write one. Read in part.
  [Read](https://www.industrialempathy.com/posts/design-docs-at-google/)
- **Butler Lampson, "Hints for Computer System Design"** (27 pages). How
  designing a system differs from designing an algorithm. We read the
  introduction only.
  [Paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf)
- **Gregor Hohpe, "Thinking Like an Architect"** (49:33, with a
  transcript). Trade-offs and choices kept open. Transcript read in part;
  not watched.
  [Watch](https://www.infoq.com/presentations/architect-lessons/)

## Sources

What each source was used for, and how much of it we read. Nothing was
watched or listened to. Figures and diagrams in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Martin Fowler, [Who Needs an Architect?](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf), IEEE Software, 2003 | full text read | "Architecture" as an overloaded word; Johnson's two definitions; Fowler's step to "hard to change"; the schema example; Johnson's warning that making everything changeable makes a system very complex; the rule of thumb on an architect's value, quoted; removing irreversibility as one of an architect's most important tasks |
| ISO/IEC/IEEE 42010 website, [Defining architecture](http://www.iso-architecture.org/ieee-1471/defining-architecture.html) (undated; the standard itself is paid and was not opened, and its edition is not confirmed) | partial read: the definition as quoted on the page, the commentary on it, "Other definitions" | The structure family of definitions; architecture as abstract and its description as an artefact |
| ISO 25000 portal, [ISO/IEC 25010](https://iso25000.com/index.php/en/iso-25000-standards/iso-25010) (a portal's rendering, footer 2024; the standard itself is paid and was not opened) | partial read: the definitions of the quality characteristics on both parts of the page | The standard's meaning of reliability, with availability under it; the wording our availability, performance and maintainability rows follow |
| AWS, Well-Architected Framework, [Definitions](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html) (current documentation, undated) | full text read | Availability listed apart from reliability; the wording our reliability row follows, the first half of our scalability row, and the starting point for durability |
| Kate Matsudaira, [Scalable Web Architecture and Distributed Systems](https://aosabook.org/en/v2/distsys.html), in *The Architecture of Open Source Applications*, volume 2 (year not confirmed in our research) | partial read: the introduction, section 1.1, the first paragraph of 1.2 | Her meaning of reliability; servers for capacity against manageability; scalability as effort, operability and cost in our table; scaling before it is needed |
| Butler Lampson, [Hints for Computer System Design](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf), 1983 | partial read: the abstract and section 1 | No best way to build a system; avoiding a terrible way |
| *Software Engineering at Google*, [chapter 1, What Is Software Engineering?](https://abseil.io/resources/swe-book/html/ch01.html) (year not confirmed in our research) | partial read: the opening, "Time and Change" as far as Hyrum's Law, the start of "Trade-offs and Costs" | Decisions based on imprecise estimates of time and growth |
| *Site Reliability Engineering*, [chapter 1, Introduction](https://sre.google/sre-book/introduction/) (year not confirmed in our research) | partial read: the definition of the role, the paragraph on development and operations, the error-budget paragraph | 100% as the wrong reliability target |
| Jeff Bezos, Amazon, [2015 Letter to Shareholders](https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF) | partial read: the passage on the two types of decision | Nearly irreversible and reversible decisions; heavy process applied to everything |
| James Hamilton, [On Designing and Deploying Internet-Scale Services](https://www.usenix.org/legacy/event/lisa07/tech/full_papers/hamilton/hamilton.pdf), LISA 2007 | partial read: abstract, introduction, the three tenets, the opening of "Overall Application Design" | The 80% belief, as a belief, quoted; expect failures, the first of three tenets he credits to Bill Hoffman |
| Malte Ubl, [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), 2020. One engineer's account on his own site, not an official Google document | partial read: introduction, the list of functions, the trade-off paragraph, "Alternatives considered", "When not to write a design doc" | What a design document is; finding problems while change is cheap; a document with no trade-offs |
| Michael Nygard, [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011 | partial read: the "Context" and "Decision" sections | Keeping the motivation; blind acceptance or blind change |
| Frederick Brooks, [No Silver Bullet](https://www.cs.unc.edu/techreports/86-020.pdf), technical report, 1986 | partial read: the abstract, the opening of section 2, the first two paragraphs on invisibility | Software has no natural picture |
| Gregor Hohpe, [Thinking Like an Architect](https://www.infoq.com/presentations/architect-lessons/), talk published by InfoQ (InfoQ page tagged QCon London 2024, dated 15 August 2024; confirmed by the fact checker) | partial read: parts of the official transcript, including "Architects Sell Options"; not watched | A choice that can be deferred is worth more under uncertainty |
| AWS, [Summary of the Amazon Kinesis Event in the Northern Virginia Region](https://aws.amazon.com/message/11201/), 2020 | partial read: the event description, the root cause, the lessons for Kinesis | The Kinesis failure |
| Santosh Janardhan, Meta, [More details about the October 4 outage](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/), 2021 | full text read | The Facebook outage and the trade-off its author names |

**Our own reasoning, not taken from a source:**

- The handbook's definition of system design, its use of "architecture",
  and its definitions of requirement, constraint and load. No source we
  read defines "system design".
- That code signals its own errors and a structural decision does not, and
  the three places consequences show.
- That in both incidents the part that made the failure large worked as designed. Meta's
  account also reports a bug in an audit tool. AWS says
  the added capacity was the trigger and not the root cause; Meta describes
  the withdrawal as designed. The conclusion is ours.
- The one-sentence lesson after each incident: a cost that grows with the
  fleet against a fixed limit, and a rule that suited one site being cut
  off. Meta says only that the rule responds to a sign of an unhealthy
  connection.
- The table of qualities as a set, and the wrong-balance example under it. Durability is narrowed from AWS's
  definition to stored data. Security is our wording. Operability is our
  name for what Matsudaira calls manageability. Availability as a share
  of time follows step 2 of this handbook.
- That conflicting qualities are one reason there is no best design.
  Lampson and Matsudaira each make half of that point.
- The five stages and their order, and the reason given for each.
- The six questions as a set, and their order. Each draws on a source
  named beside it; the list is ours.
- That making a decision cheaper to undo is one answer to question 5. It
  is our reading of Fowler's example. The advice to ask whether a
  decision can wait is ours too; it applies Hohpe's point.
- "The design is the decisions; the document is how other people check
  them."
- The parcel tracker: every figure, target, limit and design question in
  it.
- How to notice each mistake under "Where it goes wrong", and the first
  two mistakes.
- The third self-check answer generalises from the Kinesis account.

**Things we did not verify and left out:** the Software Engineering
Institute's definition of architecture; Parnas's paper on dividing systems
into modules; the definitions in *Designing Data-Intensive Applications*;
the text of either ISO standard; the Ariane 5 inquiry report; any figure
for how much cheaper a design problem is to fix early; the length of any
of the outages described.

The research notes for this page are kept in the project repository.
