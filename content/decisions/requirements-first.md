---
title: "What must you know before you design?"
slug: requirements-first
type: decision
stage: foundations
learned:
  - "List the eight facts to pin down before designing."
  - "Write a requirement as a number with its conditions."
  - "Assume, mark and move on when a fact cannot be found."
summary: "Before you draw a design, put a short list of facts on one page, each as a number with its conditions; where you cannot find a number, assume one and say so."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/requirements-first/fact-check-2.md
comprehension: pass       # round 2, 2026-12-24, reviews/requirements-first/comprehension-2.md
last_reviewed: 2026-12-24
---

# What must you know before you design?

## The short answer

**Less than you fear, written more exactly than you expect.** Before designing, put
eight facts on one page: who uses it, what they do most, how
much, how fast, how fresh, how much failure is acceptable, how long data is
kept, and what limits you.

Most are numbers. Write each number with its conditions, such as how often
it must be met. If you cannot find one, by default **assume it, mark it as
an assumption, and move on.**

Spend longer only where a wrong guess is costly to undo. If it is all new,
build a throwaway version first.

## Before you read

- You know what a request is, and that a database stores data. That is
  all. Sizing a system and setting reliability targets have their own pages.

## In plain words

Someone asks you for a bridge. Before you choose between rope and steel, you
ask what will cross it: walkers or lorries, ten a day or ten a minute. The
answers choose the bridge.

Software is the same. A **requirement** is a fact the finished system must
satisfy. Some requirements say what it does: "a user can send a message".
Others say how well it does it: how quickly, for how many people, how often
it may be out of service. This second kind are called **quality
requirements**, or non-functional requirements.

Many designs can send a message. Far fewer can send one to a million people
in under a second. So it is mostly the second kind that chooses between
designs. Microsoft's architecture guidance says requirements of this kind
influence design decisions and technology choices.

A quality word alone decides nothing. "Fast" becomes a requirement when it
has three parts: a measure, how often the measure must be met, and the
**load** it must be met under, meaning how many requests arrive each second.

![A wish, "it should be fast", gives a design nothing to test. It becomes a requirement with three parts: answer within 300 milliseconds (the measure), for 99.9% of requests (how often), at a peak of 500 requests a second (the load). A design can now pass or fail it.](../assets/requirements-first/wish-to-requirement.svg)

*The numbers are the example of a simple target in a 2007 paper on Dynamo,
a data store Amazon built for its own services. "ms" is milliseconds,
thousandths of a second.*

The target says 99.9% and not every request because making the last few
fast costs far more. Amazon chose that figure after weighing cost against
benefit.

## When to choose what

### First: how much to pin down

Enough to rule designs out, and no more. A fact belongs on the page if a
different answer would give a different design.

Do not aim for a complete specification. Google publishes a worked example of
this method: the design of a screen that shows advertisers how often their
adverts are clicked. It reports that every round of design revealed new
requirements.

### The eight facts

| Fact | Ask | It decides |
|---|---|---|
| **Users** | Who uses it, for what, and what do they care about? | Which rows below matter |
| **Shape of use** | Mostly reading data or changing it? One item at a time, or many together? | What kind of database fits |
| **Size** | How many requests a second? How much data? | Whether one machine is enough |
| **Speed** | How long may an answer take, for what share of requests, at what load? | How much work can happen while the user waits |
| **Freshness** | How old may an answer be? | Whether work can wait and be done in bulk |
| **Failure** | How much time out of service is acceptable? What would be worse? | How much spare equipment and automation you pay for |
| **Retention** | How long is data kept? | Whether storage must keep growing |
| **Limits** | What money, people, skills and other systems are you bound by? | Which designs you can afford to run |

Users, shape of use and limits are answered in words. The rest are
numbers. Under failure, ask what would be worse than being out of service.
Showing one user's private data to another usually is.

Add one more list: what the system will **not** do. These **non-goals** are
things it could reasonably do and you have chosen to leave out.

Two examples of one fact choosing a design:

- **Shape of use.** The Dynamo paper starts from the observation that many
  of Amazon's services only read and write one item at a time, by its name.
  That allowed a much simpler kind of database than a general-purpose one.
- **Freshness.** In Google's worked example, a design that collects the
  data and processes it in bulk copes with the size, but its results arrive
  too late. It is ruled out by one line: the data shown must be under 5
  minutes old, 99.9% of the time.

### How to get each fact cheaply

Try the cheapest source first.

![For each fact, three steps in order. If a system like it is already running where you can look, measure it. If not, and it is someone's job to decide this, ask them. If neither, assume a number, round up, mark it as an assumption and say who could correct it. Whichever way you got it, write it with its conditions, then check the design against it.](../assets/requirements-first/how-to-get-a-fact.svg)

1. **Measure.** Before choosing a new database, Discord, a chat service,
   looked at its running one. It found that reads and writes were about equal in number.
2. **Ask.** How reliable the system must be is a question for the people
   who decide what the product does, before it is one for engineers.
   Google's reliability book says that where no product team exists, the
   engineers building the system often make this decision, whether they
   know it or not.
3. **Assume.** Google's worked example takes 500,000 searches a second as
   a stated assumption and carries on. It argues that sound reasoning from stated
   assumptions matters more than exact inputs. It also rounds up on purpose,
   to avoid hitting a limit early.

### Then check the design against the list

When the design is drawn, test it against each line. A requirement nobody
checks does nothing.

### When to do more first

If something about the system is new to you, expect to redo the first
version. Butler Lampson's advice from 1983 is to plan for that and build a
prototype, because planning for it costs much less. Taking your requirements
from what the prototype teaches you is our addition.

## What it costs

- **Time before anything is built.** For a small change with no real
  trade-off, a page of requirements is overhead. Skip it and write the code.
- **False confidence.** An assumed number written down looks like a measured
  one a month later.
- **The price of asking for too much.** Each step up in reliability can cost
  many times more than the step before. Google's reliability book also
  points out that a user on a phone that works 99% of the time cannot tell
  a 99.99% service from a 99.999% one.
- **Stricter working practices.** Amazon Web Services' guidance says a
  higher target for time in service also means more thorough testing,
  recovery that needs no person, and the same care every time the software
  or its data is changed.
- **Promises for the few.** Lampson warns against promising what only a few
  users need, unless the others pay no penalty for it. Suppose a few users
  want answers ten times faster: everyone pays for the bigger machines.
- **Upkeep.** The page goes out of date as the system and its users change.

## Rough numbers

All figures here are derived or illustrative. The method is the point.

**A target becomes a time budget.** **Availability** is the share of time a
system is working. A year has 365 × 24 = 8,760 hours, so each target allows
this much time out of service:

| Target | Allowed in a year | Arithmetic |
|---|---|---|
| 99% | 3.65 days | 1% of 365 days |
| 99.9% | 8.76 hours | 0.1% of 8,760 hours |
| 99.99% | 53 minutes | 0.01% of 8,760 hours |
| 99.999% | 5 minutes | 0.001% of 8,760 hours |

At 99.9% a person can be called, find the fault and repair it, several times
a year. At 99.99% one slow repair spends the whole year's allowance, so
recovery has to be automatic.

**What you depend on sets a ceiling.** Suppose every request needs three
other services, each working 99.99% of the time and failing independently.
All three work together 0.9999 × 0.9999 × 0.9999 = 99.97% of the time. You
cannot promise 99.99% on top of them.

**A target has a price.** Google's reliability book gives this illustration.
A service earns $1 million. Raising its target from 99.9% to 99.99% saves
0.09% of requests: 0.0009 × $1,000,000 = $900, if every request is worth the
same. If the extra reliability costs more than $900 over the same period,
leave it out.

## How it fails

### A fact nobody listed

Discord described this in 2017. Its study of the running system and its
list of requirements covered reads, writes and growth. Then one public group
deleted millions of messages from a conversation, leaving one. The database
kept a marker for every deleted message, and loading that conversation meant
reading past millions of markers. It took 20 seconds to load, and the
database stalled for 10 seconds at a time. That deleting in bulk was missing
from the list is our conclusion, not the article's.

*Defence:* for each kind of data, ask what happens when it is created,
read, changed and deleted, in the usual case and the worst.

### An old requirement in a new setting

The first Ariane 5 rocket was lost in 1996, about 40 seconds after its flight
sequence began.
The inquiry board, appointed by the European and French space agencies,
found that a piece of software useful only before lift-off was still running
in flight. A requirement written more than ten years earlier, for older
rockets, kept it running. Ariane 5 gained sideways speed five times faster
than its predecessor, and a number grew too large for the space the software
gave it. The new rocket's flight path had been left out of the requirements
for that part, so no test covered it.

*Defence:* write assumptions next to the requirements. When you reuse a
part, read its assumptions against the new setting.

### A requirement written down and never checked

NASA, the United States space agency, lost its Mars Climate Orbiter in 1999.
Its investigation board found that the agreed specification required metric
units. One program supplied figures in English units, too small by a factor
of 4.45. The board found the specification had not been properly used in
building and testing that program.

*Defence:* test the finished design, and the finished system, against every
line on the page.

### A wish in place of a number

This account is a government auditor's, the United States Government
Accountability Office, and not the project's own. Its 2014 report covers
Healthcare.gov, a government website where people enrol for health
insurance. Work was ordered while key facts were unknown, including how many
people might enrol and how many states the site would serve. In place of
numbers, the order asked for a system able to support the states' needs at
any point in its life. The auditor attributes later cost rises and delays
mainly to changing requirements, made worse by gaps in oversight. Money
committed to the main system rose from $56 million to more than $209
million between 2011 and 2014.

*Defence:* when a fact cannot be known in time, assume a number and design
to it.

## Going deeper

For readers with more experience.

**How much up front is argued, not settled.** Google's worked example and
Lampson both expect requirements to keep appearing as you design. The
Software Engineering Institute describes a workshop held before any
architecture exists. The gap is smaller than it looks: the workshop refines
only the top four or five scenarios its participants rank.

**A scenario is the full form of a requirement.** The same institute says
quality goals alone are too vague to design or evaluate against. Asked
whether a system is "modifiable", the honest reply is that it depends which
changes you expect. Its fuller form names six things: the event, where it
comes from, the part affected, the conditions, the response and the measure.
A response that is cheap at normal load can be hard at peak.

**Why a share and not an average.** Dynamo's targets are stated for 99.9%
of requests because an average hides the customers with the longest
histories.

**A target is a ceiling too.** Google's reliability book says to exceed a
target only slightly, since the surplus could have bought features or
savings. It describes running separate fast and bulk-processing clusters of
one storage system, because one very reliable service for both kinds of
user is the expensive default.

**Is cost a requirement?** Werner Vogels of Amazon argues it is one, and
often overlooked. Google's example treats it as a limit. The Dynamo paper
lists running on ordinary hardware among its requirements, and names cost as
one of the things its users trade against speed and availability.

## Check yourself

<details>
<summary>1. What goes on the page before you design, and what do you do when a number is unknown?</summary>

Eight facts: users, shape of use, size, speed, freshness, acceptable
failure, retention and limits. Numbers carry their conditions. When a
number is unknown, assume one, mark it as an assumption, and move on.

</details>

<details>
<summary>2. You are asked for a reporting screen that is "fast and always up". What do you ask?</summary>

Fast for what share of requests, and at what load. How old the figures may
be. How much time out of service in a year is acceptable. If nobody can
say, write down assumed numbers and show them to whoever decides what the
product does.

</details>

<details>
<summary>3. A part that worked for years fails as soon as it is reused in a new product. Where do you look first?</summary>

At the requirements and assumptions it was built to, which described the old
setting. Check each against the new one, as the Ariane 5 inquiry recommended
for flight path data.

</details>

## Read or watch next

- **Google, *The Site Reliability Workbook*, chapter 12** (about 25
  minutes). One design taken from stated requirements to a checked result.
  [Read](https://sre.google/workbook/non-abstract-design/)
- **"Dynamo: Amazon's Highly Available Key-value Store", section 2 only**
  (about 15 minutes). Requirements and assumptions written before the design.
  We read section 2 and no further.
  [Paper](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
- **Google, *Site Reliability Engineering*, chapter 3, "Embracing Risk"**
  (about 20 minutes). Why the most reliable service you can build is the wrong
  target. Read in part.
  [Read](https://sre.google/sre-book/embracing-risk/)
- **Discord, "How Discord Stores Billions of Messages"** (short article). A
  real requirement list and the thing it missed. Read in part.
  [Read](https://discord.com/blog/how-discord-stores-billions-of-messages)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Nothing was
watched or listened to. A talk by BBC architects was read in part during
research and is not used on the page. Figures and charts in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Google, *The Site Reliability Workbook*, ch. 12, [Introducing Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) (no publication date on the page; its footer carries a 2018 copyright line) | full text read; the figures were not seen | What the example designs; requirements before design; stated assumptions; rounding up; the 5-minute freshness target ruling out the batch design; new requirements appearing each round; checking the final design against the numbers |
| Google, *Site Reliability Engineering*, ch. 3, [Embracing Risk](https://sre.google/sre-book/embracing-risk/) (no publication date on the page; its footer carries a 2017 copyright line) | partial read: the introduction, the consumer-service risk tolerance section, the Bigtable passages | Availability as a product decision; engineers deciding by default; private data shown to another user as worse than an outage; the cost of each step in reliability; the 99% phone; the $900 example; exceeding a target only slightly; separate clusters |
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf), SOSP 2007 | partial read: section 2 to most of 2.3 | The 300 ms, 99.9%, 500 requests a second example; one item at a time by key; why 99.9% and not higher; ordinary hardware as a listed requirement; cost as something traded off |
| Butler Lampson, [Hints for Computer System Design](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf), 1983 | partial read: abstract, start of the introduction, parts of sections 2.1 and 2.4 | The requirement being less exactly defined, and more likely to change, than for an algorithm; plan to throw one away; promises for the few |
| Barbacci and others, Software Engineering Institute, [Quality Attribute Workshops, Third Edition](https://www.sei.cmu.edu/documents/716/2003_005_001_14249.pdf), 2003 | partial read: abstract, motivation, the list of steps, step 8 | Quality goals too vague alone; the "modifiable" example; the six-part scenario; the top four or five |
| AWS, Well-Architected Reliability Pillar, [Availability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html) (marked by AWS as historical reference) | partial read: from the definition to the first half of "Costs for availability" | Dependencies as a ceiling; stricter practices at higher targets. Its downtime table agrees with our arithmetic to rounding |
| Microsoft, Azure Architecture Center, [Build for business needs](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/build-for-business), 2023, updated 2026 | partial read: the opening and first six recommendations | The two kinds of requirement; which kind shapes design |
| Malte Ubl, [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), 2020. One engineer's account on his own site, not an official Google document | partial read: introduction, context and scope, goals and non-goals, the trade-off paragraph, degree of constraint | Non-goals; a short list, not a requirements document; a write-up with no trade-off as overhead |
| Stanislav Vishnevskiy, Discord, [How Discord Stores Billions of Messages](https://discord.com/blog/how-discord-stores-billions-of-messages), 2017 | partial read: opening, "What we were doing", "Choosing the Right Database", "The big surprise", "The Future", conclusion | Measuring the running system; the requirement list; the deletion incident |
| Inquiry Board chaired by J. L. Lions, appointed by ESA and CNES, [Ariane 5 Flight 501 Failure](https://sci.esa.int/web/cluster/-/38889-ariane-501-report-by-board-of-inquiry), 1996 | full text read: the board's report (foreword and sections 1 to 4), by the fact checker from ESA's scanned copy; the presentation slides that follow it in the same file were not read; first read in part from [a university-hosted copy](https://csapp.cs.cmu.edu/2e/docs/ariane5rep.html) | The Ariane 5 failure |
| NASA, [Mars Climate Orbiter Mishap Investigation Board, Phase I Report](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf), 1999 | partial read: the root cause passages, contributing cause 1, the "Process" observation | The Mars Climate Orbiter loss |
| U.S. Government Accountability Office, [GAO-14-694](https://www.gao.gov/assets/gao-14-694.pdf), 2014. A government auditor's account, not the project's own | partial read: the summary and the two sections on requirements | The Healthcare.gov case, as the auditor's account, including the $56 million and $209 million figures (contract obligations, September 2011 to February 2014) |
| Werner Vogels, [The Frugal Architect: laws](https://thefrugalarchitect.com/laws/) | partial read: laws I, III and VII | Cost as a requirement |

**Our own reasoning, not taken from a source:**

- The list of eight facts as a set, and the "It decides" column. Each row
  draws on the sources above, but the wording of what each fact decides is
  ours.
- "A fact belongs on the page if a different answer would give a different
  design", and "spend longer only where a wrong guess would be costly to
  undo".
- The order measure, ask, assume. The sources describe each step, not the
  order.
- The downtime table, computed on the page, and the conclusion that 99.99%
  needs automatic recovery. AWS says higher targets call for automated
  recovery; the reasoning from 53 minutes is ours.
- That Dynamo's one-item-by-name observation is what allowed a simpler
  store.
- That bulk deletion was missing from Discord's list. The fact checker read
  the eventual consistency section and searched the whole article: deletion
  appears there as a known behaviour of the database, and nowhere as a
  requirement.
- The three parts of a requirement (a measure, how often, under what load),
  which we read off the Dynamo example, and the illustration of a message
  sent to a million people.
- Taking your requirements from what a prototype teaches you. Lampson says
  only to plan for a prototype.
- The supposed example under "Promises for the few", and which of the eight
  facts are answered in words.
- The defences under "How it fails", which generalise from each report's
  own recommendations.
- False confidence and upkeep under "What it costs".
- "Reading data" and "changing it" for reads and writes, and the plain
  descriptions of Dynamo, Discord and Healthcare.gov.

**Things we did not verify and left out:** any figure for how much more a
requirements mistake costs to fix late; a count of entries in any catalogue
of quality requirements; the technical cause of any Healthcare.gov failure;
any case of a legal or compliance rule driving a design choice, which is why
the table has no such row.

The research notes for this page are kept in the project repository.
