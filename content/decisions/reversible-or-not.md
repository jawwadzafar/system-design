---
title: "Which decisions are hard to reverse?"
slug: reversible-or-not
type: decision
stage: foundations
learned:
  - "Sort a decision as cheap or costly to reverse by asking what undoing it would change."
  - "Match the care to the cost: decide cheap ones now, and write down, review and record costly ones."
  - "Build a way back into a costly decision, and say when waiting is itself the costly choice."
summary: "Most design decisions are cheap to change and should be made quickly; the few that touch stored data or what other people depend on deserve written reasons, a second reader and a planned way back."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/reversible-or-not/fact-check-3.md
comprehension: pass       # round 1, 2026-12-24, reviews/reversible-or-not/comprehension-1.md
last_reviewed: 2026-12-24
---

# Which decisions are hard to reverse?

## The short answer

**Few are. Decide the rest quickly.** To sort a decision, ask what undoing
it would change. If the answer is only code you deploy yourself, it is
cheap: decide today and correct it later.

It is costly when undoing means moving data already stored, or changing
something other people hold: their code that calls yours, or names and
numbers you gave them. Give those written reasons, a second reader and a
planned way back.

Default to deciding now. Wait only if you will know more by a set date,
nobody is blocked, and nothing is being built on the gap.

## Before you read

- Step 1, on what system design is, said to spend your care on the
  decisions that are hard to undo. This page shows how to find them.
- [What must you know before you design?](requirements-first.md) said to
  spend longer on a fact only where a wrong guess is costly to undo.

## In plain words

Some doors open both ways. You walk through, dislike the room and walk
back. Others lock behind you.

Jeff Bezos, the founder of Amazon, used this picture in his letter to
shareholders for 2015. Some decisions are consequential and irreversible,
or nearly so. He calls them Type 1, or one-way doors, and says to make
them slowly and with consultation. The rest, Type 2, can be changed, and
one person or a small group should make them quickly. He says most
decisions are Type 2, and that the mistake large organisations make is to
put most decisions through the slow process.

He was writing about business decisions.

In software, very little is impossible to undo. What differs is the price.
So this page sorts decisions into **cheap to reverse** and **costly to
reverse**, and the price depends on what has been built on top.

![Two decisions drawn as beams. Nothing rests on the first, so undoing it means changing your own code. Three things rest on the second: data already stored, other people's code, and IDs that users saved. Undoing it means moving all three first.](../assets/reversible-or-not/what-rests-on-it.svg)

*On the day you decide, nothing rests on the decision. The cost of going
back is everything that came to rest on it afterwards.*

Martin Fowler, a writer on software design, said the same of the word
"architecture" in a 2003 article. He suggests it could be defined as the
"things that people perceive as hard to change."

## When to choose what

### First: what would undoing change?

This test is our own summary of the cases the sources describe.

| Undoing changes | Examples | Cost |
|---|---|---|
| Only code you deploy | A function, a library, a page layout | Cheap: one code change |
| Data already stored | The shape of your records; which database holds them | Costly, and it grows with the data |
| What other people hold | An interface their code calls; an ID they saved | Costliest: their side is not yours to change |

The first row has a limit, by our reasoning. Code you deploy is cheap to
change only while little else rests on it. A framework, a language or
the way your services share code is used by most of your own files, so
treat it as the second row.

Stripe, a payments company, has written about the last two rows. Others
call its service through an **API (application programming interface)**:
the set of requests their code may send. Stripe writes that a provider
loses the freedom to change an API as soon as one user depends on it.

Stripe also describes a record whose shape suited one subscription per
customer and stopped suiting the product as features were added. Changing
it meant moving hundreds of millions of stored objects while the service
kept running.

### Then: how much care each deserves

**Cheap to reverse: decide now.** In his letter for 2016, Bezos suggests
making most decisions with about 70% of the information you wish you had. He attaches a
condition: you must be good at noticing a bad decision and correcting it.
The figure is his opinion about business decisions, not a measurement.

**Costly to reverse: do three things.**

1. **Write the case before you decide.** At Stripe, a proposed API change
   goes through a written review.
2. **Have someone else read it.** Dan McKinley, an engineer writing about
   his years at the marketplace Etsy, asks for a written case and a meeting
   before any new technology is adopted.
3. **Keep a record.** Michael Nygard, in a 2011 post, proposes a short note
   for each significant decision: title, context, decision, status and
   consequences. A later reader can then tell whether the reasons still
   apply.

### Then: build a way back

Ask what would make the costly choice cheaper to undo. Some of the
answer you put in place when you decide:

- **Versions.** Stripe keeps each account on the API version it first
  used, so a change that would break callers does not reach existing
  users.
- **A trial reversal.** Fowler suggests a throwaway attempt at a future
  change, to learn how hard it would be before you need it.

The rest is how the reversal is carried out later, so plan for it:

- **Your own interface in front.** Callers use an interface you define, so
  a replacement can be built behind it and switched in gradually. Fowler
  calls this branch by abstraction.
- **Old and new side by side.** Add the new form, move users across, then
  remove the old one. For stored data, write every change to both the old
  store and the new one, which is called **dual writes**, then move the
  reads. The records already stored must be copied across too; Stripe
  calls that step a backfill.

### When to wait

Waiting helps only if you will know more later. Two writers quote one
definition from the book *Lean Software Development*, which we did not
open. The **last responsible moment** is "the moment at which failing to
make a decision eliminates an important alternative."

Our reading: wait if you will know more by a set date, nobody is blocked,
and nothing is being built on the gap. Otherwise decide. Rebecca Wirfs-Brock, a software designer, gives the reason. Code
written for one feature can set the pattern for the next, so the decision
gets made without anyone making it.

### The decision in one picture

![Two questions in order. Would undoing it change only code you deploy? If yes, it is cheap: decide now, and change it if it proves wrong. If no, it is costly. Then: will you know more by a set date, with nobody blocked and nothing built on the gap? If yes, wait until that date and write the date down. If no, decide now with care: write the case, have it read, record it and build a way back.](../assets/reversible-or-not/two-questions.svg)

## What it costs

- **A way back is extra machinery.** Fowler quotes Ralph Johnson, a
  computer scientist: any one aspect of software can be made easy to
  change, but making everything easy to change makes the whole system very
  complex.
- **Flexibility for a need you only predict costs three times.** Fowler
  lists the cost of building it, the delay to other work, and the cost of
  carrying the extra complexity in everything built afterwards. He excepts
  effort that makes the code easier to modify.
- **Compatibility has a running cost.** Stripe writes that every version
  it keeps alive is more code to understand and maintain.
- **Temporary switches stay.** A **feature flag** is a setting that turns
  a code path on or off without a code change, which lets old and new run side
  by side. Pete Hodgson, writing on Fowler's site, calls flags inventory
  with a carrying cost. Remove each one when its job is done.
- **Care costs speed.** Bezos: being slow is certain to be expensive; if
  you correct course well, being wrong may cost less than you think.

## Rough numbers

We found no first-party figure for the engineering effort of any reversal.
The sources give counts and elapsed time only.

**An interface.** In August 2017 Stripe wrote that it still served every
API version since 2011, across almost a hundred breaking changes in six
years. Almost 100 ÷ 6 is about 16 a year, each one kept compatible.

**Stored data.** Stripe's own illustration: at one second per object, 100
million objects take over three years to move one after another. The
arithmetic: 100,000,000 seconds ÷ 86,400 seconds in a day is about 1,157
days, and 1,157 ÷ 365 is about 3.2 years.

**An ID format.** In February 2021 GitHub, the code hosting service, said
the format of the IDs in one of its public APIs would not support its
projected growth. It planned three phases over nine months. Phase one
alone was declared complete nine months later. Warnings about old IDs
began after 21 months. GitHub's guide, read on 24 December 2026, about 70
months after the announcement, still said both formats were supported.

![Bar chart of GitHub's change of ID format, in months from the announcement in February 2021. The whole change was planned to take 9 months. Phase one alone was complete at 9 months. Warnings about old IDs began at 21 months. At 70 months the old format was still supported.](../assets/reversible-or-not/github-id-months.svg)

*Months run from the announcement to the dates on GitHub's posts and the
day we read its guide. The plan's nine months had no start date.*

## How it fails

### A cheap change was left until it was forced

In November 2018 the web application Basecamp 3 could not accept changes
for almost five hours. By the company's own account, an ID column on a
large table was a 32-bit integer and reached its largest value,
2,147,483,647. The fix was to widen the column, a change estimated at
about one hour and forty minutes for that table.

The account says the limit was a known problem among users of its
framework, and that the framework's default had moved to larger integers
two years before. Our reading: on any earlier day the change was cheap.
Forced, it was an outage.

*Defence:* a known limit on stored data gets a date, not a wish.

### A private detail became a promise

Hyrum Wright, then an engineer at Google, observed that with enough users every
observable behaviour of a system is depended on by somebody, whatever the
documentation promises. GitHub's old IDs carried encoded data. GitHub says
IDs are not meant to be decoded, yet its guide warns clients that decode
them to learn an object's type, or that stored them, that they must
change.

*How to spot it:* a change you thought was internal breaks someone else.
*Defence, ours:* treat anything users can see or store as an interface.

### The way back can close by itself

In a 2023 account, GitHub describes upgrading its MySQL databases from
version 5.7 to 8.0. To be
able to go back without losing data, it kept servers on the old version,
fed every change from the new one. On a few clusters used by several
kinds of client, that feed broke within hours, shortening the time GitHub
had to go back. It never needed to after a break.

Our reading: a way back has an expiry. Once new writes use something the
old system cannot represent, the door closes. Check that the way back
still works for as long as you rely on it.

### Heavy process on cheap decisions

This is the failure Bezos names. *How to spot it:* choices that touch only
your own code wait for a meeting. *Defence:* apply the test first.

## Going deeper

For readers with more experience.

**Is the cost a property of the decision or of the team?** Bezos writes as
if a decision has a type. Fowler describes a project where a method for
changing the database schema (the declared shape of its tables) and
migrating the data made the schema, in his words, no longer architectural.
So the
sorting is not fixed: tooling moves a decision from one column to the
other.

**Last responsible moment, or most responsible moment.** Jeff Atwood, a
programmer and blogger, argues for deciding late: early decisions often
produce work that is thrown away, and, quoting Jeremy Miller, you know
most at the end. Wirfs-Brock
answers that the phrase tempts you to believe there will always be time to
change your mind. She proposes the "most responsible moment". Neither gives a test for
finding it. Fowler, who favours putting decisions off, still says to use a
database from the first day where large data and several users are evident.

**An interface in front of everything.** No source we read recommends it.
The nearest comes from Suudhan Rangarajan of Netflix, in a 2018 conference
talk: if you will not give a data source its own service now, at least put
a layer of abstraction in front of it.

**Which decisions one team treated as one-way.** In the same talk
Rangarajan names three: how tightly services are coupled through shared
libraries, whether a request waits for its answer or is handled
asynchronously (see [Call it now or queue it for
later?](sync-or-async.md)), and the data architecture. His advice is to
spend 80% of the debating time on such choices: guidance, not a
measurement.

**What we could not source.** We found no first-party account of
reversing the promised freshness of reads, the way customers' data is kept
apart, or the choice of regions. By our test they are costly, since each
is held in stored data or in what users rely on. That is our reasoning
only.

## Check yourself

<details>
<summary>1. What one question sorts a decision as cheap or costly to reverse?</summary>

What would undoing it change? Only code you deploy: cheap, decide now.
Stored data, or something other people hold: costly, so write the case,
have it read, record it and build a way back.

</details>

<details>
<summary>2. You must choose the format of the order number printed on customers' invoices, and a logging library. Which gets a written case?</summary>

The order number. Customers and their systems will store it, so undoing it
means changing what other people hold. The logging library touches only
code you deploy: pick one today.

</details>

<details>
<summary>3. A team says "we never chose how services share code; it grew". What went wrong, and when was the decision made?</summary>

The team waited past the moment. Each feature copied the pattern of the one
before, so the decision was made by default, without anyone making it.
Something was being built on the gap, which is the sign to decide.

</details>

## Read or watch next

- **Martin Fowler, "Who Needs an Architect?"** (three pages, about 10
  minutes). Where "hard to change" comes from, and why the job is to make
  less of it.
  [Read](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf)
- **Michael Nygard, "Documenting Architecture Decisions"** (about 5
  minutes). The decision record, written as an example of itself.
  [Read](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Brandur Leach, "APIs as infrastructure"** (about 12 minutes). How
  Stripe kept every old version of its API working for six years.
  [Read](https://stripe.com/blog/api-versioning)
- **Basecamp's account of 8 November 2018** (about 5 minutes). A small
  decision that became an outage.
  [Read](https://signalvnoise.com/svn3/update-on-basecamp-3-being-stuck-in-read-only-as-of-nov-8-922am-cst/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. The 2016 Bezos letter was read on Amazon's own site and the 2015
letter on an investor-relations file host, at the addresses below; the copies filed with the United States regulator
refused our request.

| Source | Access | Used for |
|---|---|---|
| Jeff Bezos, Amazon, [2015 Letter to Shareholders](https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF), on an investor-relations file host (q4cdn.com), not an Amazon address | partial read: the two paragraphs on Type 1 and Type 2 decisions | The two types; most are Type 2; heavy process on everything |
| Jeff Bezos, Amazon, [2016 Letter to Shareholders](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders), on Amazon's own site, published 17 April 2017 | partial read: the section on high-velocity decision making | The 70% advice and its condition; slow is certain to be expensive |
| Martin Fowler, [Who Needs an Architect?](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf), IEEE Software, 2003 | full text read | Architecture as what is hard to change; the schema that stopped being architectural; Ralph Johnson on flexibility and complexity |
| Martin Fowler, [Is Design Dead?](https://martinfowler.com/articles/designDead.html), 2000, revised 2004 | partial read: the "Reversibility" section and passages found by keyword | The trial reversal; putting decisions off; a database from the first day |
| Martin Fowler, [Yagni](https://martinfowler.com/bliki/Yagni.html), 2015 | partial read: the passages on the three costs and on what yagni does not cover | The three costs of building for a predicted need, and the exception |
| Michael Nygard, [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011 | full text read | The decision record |
| Dan McKinley, [Choose Boring Technology](https://mcfunley.com/choose-boring-technology), 2015 | full text read; images not seen | A written case and a meeting for new technology |
| Hyrum Wright, [Hyrum's Law](https://www.hyrumslaw.com/), undated | full text read | Every observable behaviour is depended on |
| *Software Engineering at Google*, [chapter 1](https://abseil.io/resources/swe-book/html/ch01.html) | partial read: the Hyrum's Law section and its examples | Support for Hyrum's Law |
| Brandur Leach, Stripe, [APIs as infrastructure: future-proofing Stripe with versioning](https://stripe.com/blog/api-versioning), 2017 | full text read; two images not seen | Losing freedom at the first user; the written review; versions per account; the cost of compatibility; every version since 2011 and almost a hundred changes |
| Jacqueline Xu, Stripe, [Online migrations at scale](https://stripe.com/blog/online-migrations), 2017 | partial read: the opening to the start of part 2, and lines of part 4 and the conclusion found by keyword | The subscriptions record; hundreds of millions of objects; dual writes and the backfill of existing records; the one second per object illustration |
| Jeff Atwood, [The Last Responsible Moment](https://blog.codinghorror.com/the-last-responsible-moment/), 2006 | full text read | The quoted definition; the case for deciding late |
| Rebecca Wirfs-Brock, [Agile Architecture Myths #2](https://wirfs-brock.com/rebecca/blog/2011/01/18/agile-architecture-myths-2-architecture-decisions-should-be-made-at-the-last-responsible-moment/), 2011 | full text read | The quoted definition; decisions made by default; the most responsible moment |
| Mary and Tom Poppendieck, *Lean Software Development* | model memory: the book was not opened. Its one sentence on this page is known only as Atwood and Wirfs-Brock quote it | Nothing rests on the book itself |
| Danilo Sato, [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html), 2014 | partial read: the definition and the first phase of the example | Old and new side by side |
| Martin Fowler, [Branch By Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html), 2014 | partial read: the five-step description; diagrams not seen | Your own interface in front; flags letting two implementations run together |
| Pete Hodgson, [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) | partial read: two passages on long-lived toggles and carrying cost, found by keyword | Flags as inventory with a carrying cost |
| Suudhan Rangarajan, [Netflix Play API: An Evolutionary Architecture](https://www.infoq.com/presentations/netflix-play-api/), QCon San Francisco 2018 | partial read of the official transcript: the opening, "Identity", "Type 1/2 Decisions", the start of "Evolvability", the summary. Slides not seen | The three decisions treated as one-way; a layer in front of a data source; the 80% advice |
| GitHub, [New global ID format coming to GraphQL](https://github.blog/news-insights/product-news/new-global-id-format-coming-to-graphql), 2021; [migration update](https://github.blog/news-insights/product-news/graphql-global-id-migration-update), 2021; [deprecation message](https://github.blog/changelog/2022-11-10-graphql-legacy-global-id-deprecation-message/), 2022; [migration guide](https://docs.github.com/en/graphql/guides/migrating-graphql-global-node-ids) | partial read: the first post and the 2022 entry in full; passages of the update and the guide found by keyword | The ID format change and its dates; GitHub's warning to clients that decode or store IDs |
| GitHub, [Upgrading GitHub.com to MySQL 8.0](https://github.blog/engineering/infrastructure/upgrading-github-com-to-mysql-8-0/), 2023 | partial read: passages on the plan and on the ability to roll back, found by keyword | The way back that broke within hours |
| David Heinemeier Hansson, Basecamp, [Update on Basecamp 3 being stuck in read-only](https://signalvnoise.com/svn3/update-on-basecamp-3-being-stuck-in-read-only-as-of-nov-8-922am-cst/), 2018 | full text read | The Basecamp incident |

**Our own reasoning, not taken from a source:**

- The test "what would undoing change?", its three rows and their order
  of cost. The sources supply the cases; the sorting is ours.
- The terms "cheap to reverse" and "costly to reverse", and the picture of
  things resting on a decision.
- That code much of your own system rests on belongs in the second row.
- The split of the four ways back into those put in place at the decision
  and those used at the reversal.
- "Have someone else read it" as a general step. McKinley and Stripe
  describe their own review practices.
- The three conditions for waiting as one test (each comes from
  Wirfs-Brock; the set date is ours), and "default to deciding now".
- All arithmetic in "Rough numbers", and the months in the chart, which
  are counted from the dates on the posts.
- "A known limit on stored data gets a date", that Basecamp's change was
  cheap on any earlier day, and "treat anything users
  can see or store as an interface".
- "A way back has an expiry", drawn from GitHub's account of its upgrade.
- That tooling moves a decision from costly to cheap, as a general
  statement. Fowler reports one project and says an architect should look
  for ways to remove irreversibility.
- That freshness of reads, the separation of customers' data and the
  choice of regions are costly to reverse. No source we read says so.
- The examples in the self-check.

Not established: the date the 2015 letter was published, and the year and
event of McKinley's talk version, which this page does not use. The
research notes for this page are kept in the project repository.
