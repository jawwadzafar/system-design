---
title: "Where do you draw a service boundary?"
slug: service-boundaries
type: decision
stage: decisions
learned:
  - "Propose boundaries around business jobs, not around database nouns or technical layers."
  - "Test a proposed line against four questions, and move or remove it when one fails."
  - "Spot a wrong boundary from shared releases, chains of calls and changes that always cross it."
summary: "Cut around a business job that owns its rules and data, test the line four ways, and keep things together when in doubt."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/service-boundaries/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/service-boundaries/comprehension-1.md
last_reviewed: 2026-12-26
---

# Where do you draw a service boundary?

## The short answer

**Around a business job, with its rules and data.** Cut where a change, a
rule that must always hold, and a team's work all stay on one side.

Test each proposed line: no rule needs one transaction across it, most changes
stay on one side, common requests do not bounce across it, and one team can
own each side. If moving the disputed piece cannot fix
one of the first three, keep both together. A side too big for one team
needs a line inside it, not a merge. When unsure, cut less.

## Before you read

- A **transaction** makes several writes succeed or fail as one. See
  [What does a transaction promise?](../blocks/transactions.md)
- A service owns its tables; others ask it for data. See
  [One database or one per service?](shared-or-separate-database.md)

## In plain words

A parcel tracker records scans, bills senders and sends customers messages.
You want to divide it into parts that people can change without disturbing
each other. A **boundary** is the line between two parts: what is behind it is
private, and the other side may use only what the part offers.

The part may be a **module**, a section of one program, or a **service**, a
separate program that others call over the network. Where the line goes is one
question. Whether to make it a network line is another:
[One service or many?](monolith-or-services.md)

One common habit is to cut by technical layer: screens, business rules,
database. Then a small feature, such as a delivery note on a parcel, needs all
three parts. The other way is to cut by what the business does: tracking,
billing, notifications. The note now lives inside tracking.

![The same change under two cuts of a parcel tracker. Cut by layer into screens, rules and database, adding a delivery note changes all three parts. Cut by business job into tracking, billing and notifications, it changes only tracking.](../assets/service-boundaries/two-cuts.svg)

*A good cut keeps the usual change on one side.*

Chris Richardson, a software author, gives a useful test in a 2021
talk, as advice from David Parnas's work of 1972: have each module hide a
design decision that is likely to change.

## When to choose what

### Start from the business, not the tables

Write down the jobs the business does to create value, such as taking
bookings, tracking parcels and billing. These are **business capabilities**,
and they tend to be fairly stable.

Then watch the words. A "customer" to billing is someone who owes money; to
notifications it is a phone number and a language. Where the same word changes
meaning, you have probably crossed into another area. An area in which one set
of words keeps one meaning is a **bounded context**, a term from
**domain-driven design**, an approach that models software on the business.

Each job is a candidate. A service usually should not span two bounded
contexts, though one context may hold several services.

### Four tests for each line

Take two neighbouring candidates and ask in order. The same tests work for
modules and services.

**1. Is there a rule that must hold across both at every moment?** For
example: a parcel is never booked without its agreed price. If keeping it
needs one transaction touching both, they belong together. The same goes for a piece of data
that both sides would change. Each rule and each fact gets one owner. Between two
modules on one database we would allow a shared transaction, if each side
writes only its own data. Note it in case you split later.

**2. Do they change together?** Look at recent features or tickets. For each one, note which of the
two jobs it had to alter. Commits alone miss a feature that was committed in
two pieces. Take the side that
changed less often. If more than half of its changes also had to change the
other side, the line fails. Ignore renames and reformatting. A handful of
changes, or no history, settles nothing: count the changes you expect.

**3. Does a common request bounce across the line?** Calling back and forth,
or once for every item in a list, fails. If one call that asks for everything
at once fixes it, make that change and pass. A module line passes this test
when each call is cheap, but note it in case you split later.

**4. Can one team own each side?** One team may own several parts. A part that
needs two teams to change it is too big: look for a finer line inside it, and
run tests 1 to 3 on that.

The half in test 2 is our starting figure, not a measured one.

A line needed for security, for load, or to stop one part's crash taking down
another is judged in
[One service or many?](monolith-or-services.md). Failing test 2 does
not by itself cancel such a line.

### What to do with the result

| Result | What you do |
|---|---|
| All four pass | Draw the line |
| Test 1, 2 or 3 fails | Move the rule or data causing the failure to the other side and retest. Still failing: one part |
| Only test 4 fails | Keep this line. Look for a finer one inside the big side. None passes: leave that side whole, and name the teams that share it |

Reading the other side's data does not fail a test by itself. The owner
answers, or the reader keeps a copy that may be slightly old. If it may never
be old when a rule is checked, that is test 1.

![Four tests in order for a proposed line. One: does a rule need one transaction across it? Two: do the sides usually change together? Three: does a common request bounce across it? A yes to one or two means move the disputed piece and retest, or merge; a yes to three means batch, move or merge. Four: can one team own each side? If no, keep the line and cut the big side. If it passes all four, draw the line.](../assets/service-boundaries/four-tests.svg)

### Try it on the parcel tracker

Test a line between tracking and billing. Billing needs to know a parcel was
delivered, but no rule needs both written at one moment. Suppose billing had
20 changes, fewer than tracking, and 3 also touched tracking: that is 15%,
well under half. The
monthly invoice asks once for all of a sender's deliveries. One team can own
each. **Draw it.**

Now test a line between booking and pricing, where the booking must record the
price agreed at that moment. If that needs one transaction over
both, test 1 fails. First move the recording of the agreed price into
booking, let pricing only quote, and retest. If booking can now record it
without that shared transaction, test 1 passes and you go on to test 2. If
it still fails, keep them together.

## What it costs

- **Knowledge first.** Cutting by business jobs needs people who know the
  business. Code alone will not tell you what a word means.
- **Duplicate models.** Each side may keep its own version of "customer", with
  translation where they meet.
- **References, not joins.** Data that sat in two neighbouring tables becomes
  an identifier on one side and a call or copy to resolve it.
- **A contract to keep.** Whatever a part exposes, others come to depend on.
  Expose little.
- **Possible slowness.** If each crossing is a real call, more crossings mean
  more waiting.
- **A line that may be wrong.** Moving function between services is harder
  than splitting one service later. So Microsoft's guidance says: when in
  doubt, start with fewer, larger parts.

A service line also turns some single database transactions into work across two owners.
Test 1 keeps the rules that cannot wait on one side; what is left still needs
a plan for when one side succeeds and the other fails. See
[A change spans two services. Now what?](cross-service-transactions.md)

## Rough numbers

**Availability through a chain.** Suppose one request needs every one of
several services, each up 99.9% of the time and failing independently.
Multiply 0.999 once per service:

| Services needed | Request succeeds |
|---|---|
| 1 | 99.9% |
| 5 | about 99.5% |
| 10 | about 99.0% |

So a line that makes one request need more services makes it fail more often.
Modules inside one running program do not multiply this way.

**Calls in a loop.** Suppose a page lists 50 parcels and asks another service
about each, one after another, at 2 ms a call: 50 × 2 = 100 ms. One call for
all 50 might take a few milliseconds. These inputs are illustrative.

**Team size.** A common guideline, in Chris Richardson's pattern catalogue, is
6 to 10 people for a team that owns services. It is a rule of thumb, not a
measurement.

**Assigning code.** Shopify, an online-shop platform, listed about 6,000 Ruby
classes by hand to sort its single application into business components. Plan
for that work in an old codebase.

We found no controlled study comparing ways of drawing boundaries.

## How it fails

### One service per noun

A customer service, an order service, a parcel service, each only creating,
reading, updating and deleting its records. Michael Nygard, a software author,
calls these **entity services** and argues against them: most features need
several, changes ripple through them, and a single request depends on several
of them.

*Spot it:* the service has no rule of its own, and a new feature changes three
of them.

*Defence:* give each service behaviour. Ask what it does first, then what it
must know.

### Cut by technical layer

James Lewis and Martin Fowler, writing on microservices in 2014, describe
teams split into interface, logic and database: a simple change becomes a
cross-team project, and logic ends up wherever a team can reach.

*Spot it:* most features need every team.

*Defence:* cut by business job, with each team holding its layers.

### Services that move in step

Two services are usually released together. Richardson reads this as a sign
the boundary is wrong. A shared library of changing business rules does the
same, forcing every user to upgrade at once.

*Spot it:* count the releases that needed both.

*Defence:* merge them, or move each rule to one owner.

### Many parts, one tangle

In a 2021 talk, Jessica Tai of Airbnb described a single application split
quickly into hundreds of services. Four types of service were agreed, by
technical role. Under delivery pressure services mixed the roles. She also
reports circular dependencies and duplicated code, and features that needed
several teams. Airbnb was then grouping services into blocks, each behind one
entry interface and owned by a team.

*Spot it:* follow who calls whom and look for loops.

*Defence:* give each business area one owner and one front door.

### Too small to work alone

Holly Cummins, a software engineer, warns against cutting small and along
technical rather than domain lines. You pay for distribution, the parts stay
coupled, and the compiler no longer catches mismatches between them.

*Spot it:* one user action is a long back-and-forth between services.

*Defence:* merge until the conversation is inside one part.

## Going deeper

For readers with more experience.

**The smallest unit.** Domain-driven design has a smaller unit, the
**aggregate**. Microsoft's [tactical design guide](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design)
describes it as a boundary for rules that need one transaction: other
aggregates are referred to by identifier and brought up to date later. It says
a service should be no smaller than an aggregate and no larger than a bounded
context. Sam Newman, a software author, notes that
one service may hold many.

**What one transaction can reach.** Pat Helland, writing on very large
systems, calls the data a single transaction can cover an entity (not the
entity services above). Entities
talk by messages, which may arrive more than once, so whatever receives a
message must cope with a repeat.

**Shared nouns.** Customer and order appear everywhere. Cummins suggests that
some only look shared and should be modelled separately; where truly shared,
expect a rigid, carefully kept contract. Richardson adds, in his 2021
talk, that services must not share tables.

**Teams or domain first?** Melvin Conway observed in 1968 that designs copy
the communication structure of the organisation that makes them. Microsoft's
guidance says to derive boundaries from the domain, then align teams.
Following Microsoft works only if the organisation can change. Conway argued
that one which cannot will stamp its own shape on the design. If yours cannot,
count that in test 4.

**Stages as owners.** Nygard suggests another cut: by stage of a process. A
draft loan request and a request under review become different things with
different owners, not one record with a status flag.

**Boundaries without a network.** A 2023 paper from Google engineers argues
that how code is divided and how it is deployed are separate choices. We
suggest drawing the line as a module, enforcing it, and moving it while that is
still cheap.

## Check yourself

<details>
<summary>1. What makes you keep two candidate parts together?</summary>

A rule that needs one transaction across them, usually changing together, or
a common request bouncing between them, when moving the disputed piece does
not cure it. Also when doubt remains.

</details>

<details>
<summary>2. A library wants "loans" and "members" as two services. A member may hold at most five loans, and the loan count is stored on the member. Where is the line?</summary>

The rule needs the count and the new loan written together. Move the count to
the loans side, which then owns the limit; members keeps name and contact
details. Retest: loans reads membership status and may use a copy, if the
library accepts that it can be slightly old. If it does not (a suspended
member must never borrow), that is test 1 again: move the status that governs
borrowing to loans.

</details>

<details>
<summary>3. Every new feature changes the product service, the price service and the stock service, released in order. What went wrong?</summary>

The line was likely drawn around nouns. The services change together and have
to ship together. Regroup by what the business does, or merge them.

</details>

## Read or watch next

- **Martin Fowler, "Bounded Context"** (about 3 minutes). Why one word needs
  several models. [Read](https://martinfowler.com/bliki/BoundedContext.html)
- **Microsoft, "Identify microservice boundaries"** (about 12 minutes). A
  checklist to run.
  [Read](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries)
- **Michael Nygard, "The Entity Service Antipattern"** (about 6 minutes). The
  noun cut, taken apart.
  [Read](https://www.michaelnygard.com/blog/2017/12/the-entity-service-antipattern/)
- **Kirsten Westeinde, "Deconstructing the Monolith"** (about 12 minutes).
  Boundaries inside one application.
  [Read](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We did not watch any
video; talks were read as transcripts.

| Source | Access | Used for |
|---|---|---|
| Fowler, [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html), 2014 | full text read | Words that change meaning between areas |
| Lewis and Fowler, [Microservices](https://martinfowler.com/articles/microservices.html), 2014 | partial read: four sections | The layer split |
| Microsoft, [Domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis) | partial read: first part | Subdomains and contexts; boundaries from the domain, then teams |
| Microsoft, [Identify microservice boundaries](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries) | full text read | Context as upper size; chatty calls; small team; no joint deploys; data consistency; start coarse |
| Microsoft, [Tactical domain-driven design](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design) | partial read: opening and aggregates, read by the fact checker | Aggregates; size of a service between aggregate and context |
| Richardson, [Decompose by business capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) | partial read: context to issues | Capabilities and their stability; business knowledge needed; change together, live together; team size |
| Conway, [How Do Committees Invent?](https://www.melconway.com/Home/Committees_Paper.html), 1968 | partial read: matched passages | Designs copy communication structures |
| Nygard, [The Entity Service Antipattern](https://www.michaelnygard.com/blog/2017/12/the-entity-service-antipattern/), 2017 | full text read | Entity services and their effects |
| Nygard, [Services By Lifecycle](https://www.michaelnygard.com/blog/2018/01/services-by-lifecycle/), 2018 | partial read: opening and example | Behaviour first; stages of a process as owners |
| Helland, [Life beyond Distributed Transactions](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf), 2007 | partial read: entity and messaging passages, the conference's copy, read by the fact checker | Entities, transaction scope, repeated messages |
| Westeinde, [Deconstructing the Monolith](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity), Shopify, 2019 | partial read: code organisation to enforcement | The 6,000 classes; enforced components |
| Ghemawat and others, [Towards Modern Development of Cloud Applications](https://sigops.org/s/conferences/hotos/2023/papers/ghemawat.pdf), 2023 | partial read: introduction and proposal | Code and deployment as separate choices |
| CodeScene, [Change Coupling](https://codescene.io/docs/guides/technical/change-coupling.html) | full text read (vendor) | Measuring what changes together from history |
| Richardson, [Design-time coupling](https://www.infoq.com/presentations/microservices-design-time-coupling), 2021 | partial read: transcript passages | Hide a likely-to-change decision, as his account of Parnas; one owner per rule; shared libraries; small interfaces; do not share tables |
| Newman, [podcast on information hiding](https://www.infoq.com/podcasts/sam-newman-ddd-microservices), 2021 | partial read: transcript passages | Expose little; one service may hold many aggregates; ID references |
| Tai, [The Human Side of Airbnb's Microservice Architecture](https://www.infoq.com/presentations/airbnb-culture-soa), 2021 | partial read: transcript passages | The Airbnb account |
| Cummins, [Seven ways to fail](https://www.infoq.com/presentations/7-microservices-anti-patterns), 2021 | partial read: transcript passages | Cutting small along technical lines |
| Richardson, Cummins and others, [panel](https://www.infoq.com/presentations/present-future-microservices-architecture), 2021 | partial read: transcript passages | Releases in step; shared business objects |

**Our own reasoning, not taken from a source:**

- The four tests as an ordered procedure, the table of results, and moving the
  disputed piece before merging.
- The half threshold in test 2, ignoring renames, and using expected changes.
- "Back and forth or once per item" as the form of test 3, batching as the
  cure, and the treatment of module lines.
- Old copies being acceptable for reads but not for rule checks.
- The parcel tracker, the two sums, the "Spot it" checks, the defences for
  layers, the Airbnb account and merging, and the self-check answers.
- The module exception in test 1, and the slowness cost.
- Drawing a line as a module first, and counting a fixed team chart in test 4.
- The security, load and crash-isolation exception, and "Following Microsoft
  works only if the organisation can change".
