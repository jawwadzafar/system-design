---
title: "One service or many?"
slug: monolith-or-services
type: decision
stage: decisions
learned:
  - "Say what problem would justify moving one part into its own service."
  - "Try the fixes that keep one deployment, including enforced modules, before splitting."
  - "Spot services that have to ship together, and decide whether to merge or repair them."
summary: "Keep one deployment with clear modules; move one part out only for a problem you can name, that one deployment cannot fix, when the part can stand alone and be run by a team."
minutes: 11
status: published
fact_check: pass          # round 1, 2026-12-26, reviews/monolith-or-services/fact-check-1.md
comprehension: pass       # round 1, 2026-12-26, reviews/monolith-or-services/comprehension-1.md
last_reviewed: 2026-12-26
---

# One service or many?

## The short answer

**One, until you can name what it breaks.** Build one application, deployed as
one thing, with clear parts inside.

Move a part into its own service only if keeping one deployment causes a real
problem, you cannot fix it without splitting, and the part can stand alone: it
owns its data, its callers cope without it, it can be released by itself and a
team can run it.

Split that part only. If services you already have must be released together,
repair that or merge them.

## Before you read

- **Latency** is delay. More copies of a program can share its requests. See
  [A bigger machine or more machines?](scale-up-or-out.md)
- A service should own its tables, so others ask it instead of reading them.
  See [One database or one per service?](shared-or-separate-database.md)

## In plain words

A parcel tracker records scans, shows customers where parcels are and bills
the senders. All of that code can be built and released together, as one
program. This is a **monolith**. The word describes how the thing is
deployed, not how tidy the code is. You can still run many copies of it behind
a load balancer.

Inside, the code can be divided into **modules**: tracking, billing,
notifications. If each module may use another only through the functions that
one offers, and a tool or a review enforces it (say, a build check that fails
when billing reaches into tracking's internal code), you have a **modular
monolith**. Still one release, but with walls inside.

Or each part can become a **service**: a separate program, released on its own,
that the others call over the network. An application built as many small ones
is said to use **microservices**. The property that matters is **independent
deployment**: you can change one and release it without releasing the rest.

![Three shapes of the parcel tracker. A monolith is one release holding tracking, billing and notification code with nothing between them. A modular monolith is one release with a wall between each part. Services are three releases, each a separate program, calling one another over the network.](../assets/monolith-or-services/three-shapes.svg)

*Walls in the code and separate releases are two different choices.*

That is the useful split in the question. Dividing the code and dividing the
deployment are separate decisions, a point made by a 2023 paper from
engineers at Google. You can have the first without the second.

## When to choose what

### Three shapes

| Shape | Choose it when | What you give up |
|---|---|---|
| **Monolith** | One small team, changes rarely break unrelated things. Still keep clear modules | Separate releases and languages, crash isolation and enforced walls |
| **Modular monolith** | People get in each other's way, or the code tangles | Separate releases and languages; a crash still takes every part down |
| **Services** | A part passes the three questions below | Simple calls, simple transactions, and much operating effort |

Martin Fowler, a software author, argued in 2015 that most systems should be a
single application with good modules inside. Sam Newman, who writes about
microservices, said in a 2025 interview that a modular monolith gives teams
less independence, but maybe enough, for less cost.

### Question 1: what does one deployment break?

Write the problem as a sentence with a part in it, such as "billing cannot
release its fix until tracking is ready to release". These count:

- Teams must release on different schedules, and one release train (a shared,
  scheduled release) blocks them.
- Changes in one part keep breaking others, or releases are slow or risky.
- One part needs very different hardware or far more copies than the rest.
- One part's crashes or memory use must not take the others down.
- One part needs a different security role (different access rights from the
  rest), or a language the rest cannot use.

"We will need to scale" and "services are cleaner" do not count. The problem
must exist now, or follow from a fact you already have, such as five teams
with separate schedules starting on day one.

No such sentence? Stay as one.

### Question 2: can you fix it and stay one?

Try the cheaper fix that matches the problem:

- **Load:** a bigger application machine, or more copies of the
  whole application. Newman
  asks whether these were tried. Neither helps if the database is the limit.
- **Tangled code:** enforce module boundaries.
- **Slow or risky releases:** speed up tests and the release pipeline.
- **One kind of work starving another:** run the same build as two groups of
  processes, say web requests and background jobs, on separate machines or
  containers with their own memory and processor limits. Still one release,
  and still one database.

If a fix is enough, use it. If no fix here matches your problem, as with a
different language, go to question 3.

### Question 3: can this part stand alone?

All of these:

- It can own its data. If a rule needs one transaction with another part, the
  two stay together.
- Its callers cope when it is slow or down, even if only by failing quickly
  and cleanly.
- A new version works with the old versions of its neighbours.
- A team can run it: create a server quickly, see failures quickly and deploy
  quickly.
  Fowler gave these as the minimum in 2014: a new server in hours, and a
  release pipeline usually a couple of hours at most.

A "no" means do that work first and stay as one meanwhile. If all four are
true, move that one part out, then look again before moving another.

![Three questions in order. One: can you name a problem one deployment causes? If no, keep one deployment. Two: can you fix it without splitting? If yes, apply that fix. Three: can this part stand alone? That means it owns its data, callers cope when it is down, old and new versions work together, and a team can run it. If no, do that work first. If yes, move that one part into its own service.](../assets/monolith-or-services/three-questions.svg)

### If you already have services

Ask question 1 of each. A service that solves no problem you can name is a
candidate to merge. So is one that can only be released with another. Where to
draw the line between two services is a later step.

## What it costs

Splitting a part out costs you:

- **Calls that can fail.** A function call becomes a network request that is
  slower and can fail at any time. Deadlines and retries are now your job:
  see [How long do you wait, and do you retry?](timeouts-and-retries.md)
- **Transactions.** A change that was one commit now spans two owners. See
  [A change spans two services. Now what?](cross-service-transactions.md)
- **Operating work.** Each service needs releases, monitoring and someone
  on call.
- **Harder debugging.** One request now crosses several programs and their logs.
- **Versions.** Versions that run at the same time must work with each other.
- **Hard reversal.** Moving code between services is much harder than moving
  it between modules.

Staying as one costs you a single release schedule, one set of library
versions, a bug that can crash everything in the process, and discipline to
keep the walls up. Enforcing walls in a large codebase takes tooling and
time.

## Rough numbers

**What the network adds.** The Google paper measured one demonstration shop of
eleven parts, at 10,000 requests a second, using the authors' own prototype:

| Arrangement of the prototype | Processor cores | Median latency |
|---|---|---|
| Parts in separate processes | 28 | 2.66 ms |
| All parts in one process | 9 | 0.38 ms |

So here, putting everything in one process used about a third of the cores
(28 ÷ 9 = 3.1) and was 7 times faster (2.66 ÷ 0.38). This is one small
application, measured by people arguing for their design. Do not carry the
ratios to your system.

**Chains of calls.** Suppose a request needs five services, each available
99.9% of the time, failing independently. All five are up
0.999 × 0.999 × 0.999 × 0.999 × 0.999 = 99.5% of the time. These inputs are
illustrative, and assume no retry or fallback. One program of the same
reliability, serving the request alone, would be up 99.9% of the time.

**Services that multiply.** Segment, a company that forwards customer data to
other companies' systems, made one service per destination. It added about
three destinations a month, so about 36 services a year (3 × 12). It passed
140.

**No team-size rule.** Fowler reported teams from 60 people with 20 services to
4 people with 200. We found no trustworthy threshold for when to split.

## How it fails

### Services that must ship together

Newman calls a system of services that must all be deployed together a
**distributed monolith**. A change to one service that needs two others
released in order is the same problem in smaller form: you pay for the network
and still share a release.

*Spot it:* count how often a change needs more than one service released. A
full-time release coordinator is one sign he names.

*Defence:* make versions compatible so each can ship alone, or merge the
services.

### Upkeep grows with the number of services

Segment's first split worked: one slow destination stopped delaying the
others. By its 2018 account, each new service then added upkeep. Shared
libraries drifted to different versions in different repositories, and three
full-time engineers spent most of their time keeping the system alive.

Segment merged the destination services back into one. The price was that one
destination's bug could now crash the worker serving all of them, and its
in-memory cache became less effective.

*Defence:* before splitting by some list, ask how long the list will grow.

### The boundary traffic is the cost

In 2023 Amazon's Prime Video team described a tool that checks video streams
for defects. Built from separate managed components, it hit a hard limit at
about 5% of its expected load. It paid for every coordination step and for
passing video frames through storage.

They moved the components into one process, passing frames in memory, and
reported infrastructure cost down by over 90%. This was one tool, not all of
Prime Video.

*Defence:* before splitting, estimate what will cross the new line: how many
calls and how many bytes.

### The split helps the builders, not the operators

Istio, software for managing traffic between services, had its own control plane
(the part that configures and manages the rest) split into several services along team lines. Yet one team or person usually
ran them all, and they were released together. In 2020 the project merged them
into one program, to make installing and debugging easier.

*Defence:* ask question 1 of each service. If it solves none of those
problems, merge.

### The single application tangles

Shopify, an online-shop platform, wrote in 2019 that its large application had
reached a point where harmless-looking changes broke unrelated tests and new
developers had to understand far more than their own area. It chose walls
inside one deployment. A 2020 follow-up said changing the architecture was in
large part a people problem, and that in much of the codebase public
interfaces only added a layer while dependencies stayed tangled.

*Defence:* enforce boundaries with tooling, and remove dependencies, not only
hide them.

## Going deeper

For readers with more experience.

**Should you ever start with services?** Fowler's 2015 observation was that almost all the successful microservice stories he had heard began as a monolith, and that
systems built as services from the start mostly ran into serious trouble. He
calls this anecdote. Stefan Tilkov, a consultant, replied that a system you
know will be large should not start as a monolith, because its parts grow
together through shared code, data and transactions and usually cannot,
without great difficulty, be pulled apart later. His condition is that you know the domain well. Fowler grants that he
has heard few stories of a modular monolith being split cleanly.

Our rule takes a middle line: a large organisation that exists today counts as
a problem today; a hoped-for one does not. If Tilkov is right about your
system, waiting will cost you. Walls with owned data are insurance only if
enforced, and may not be enough: Tilkov has rarely seen the discipline hold.

**Interfaces do not carry over.** James Lewis and Fowler warn that a good
interface inside a process is usually not a good one over a network. Calls that
were cheap and frequent must become fewer and larger. Modules make a later split
easier, not free.

**Organisation shapes design.** Melvin Conway wrote in 1968 that a system's
structure copies the communication structure of the organisation that designs
it. Fowler adds that larger, spread-out teams suit separate services. Istio
shows the other side: a shape that suits the builders may not suit whoever
runs it.

**Where services fit badly.** Newman singles out early-stage start-ups, domains
nobody understands yet, and software that customers install and run
themselves.

## Check yourself

<details>
<summary>1. Report generation uses so much memory that the web pages slow down. Do you need a new service?</summary>

Not yet. Run the same build as a second group of processes that only makes
reports, on its own machines or with its own limits. If reports then need their own release schedule or language, ask the
three questions again.

</details>

<details>
<summary>2. A team wants billing as a separate service, but creating an order and its charge must happen in one transaction. What do you say?</summary>

Question 3 fails: the two cannot be separated while that rule needs one
transaction. Keep them together, or change the rule first and accept what
that costs.

</details>

<details>
<summary>3. You have twelve services, and every release ships all twelve. What have you got, and what are your options?</summary>

A distributed monolith. Make versions compatible so services can ship alone
where a real problem calls for it, and merge the ones that solve none.

</details>

## Read or watch next

- **Martin Fowler, "Microservice Trade-Offs"** (about 15 minutes). Both sides
  in one place. [Read](https://martinfowler.com/articles/microservice-trade-offs.html)
- **Alexandra Noonan, "Goodbye Microservices"** (about 12 minutes). One team,
  there and back. [Read](https://segment.com/blog/goodbye-microservices/)
- **Stefan Tilkov, "Don't start with a monolith"** (about 7 minutes). The case
  against the usual advice.
  [Read](https://martinfowler.com/articles/dont-start-monolith.html)
- **Kirsten Westeinde, "Deconstructing the Monolith"** (about 12 minutes). The
  modular option in a large codebase.
  [Read](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We did not watch any
video; talks were read as transcripts.

| Source | Access | Used for |
|---|---|---|
| Fowler, [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html), 2015 | full text read | Start with one, labelled anecdote; hard boundaries; few stories of clean splits |
| Fowler, [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html), 2015 | full text read | Most systems one modular application; team and service counts |
| Fowler, [Microservice Prerequisites](https://martinfowler.com/bliki/MicroservicePrerequisites.html), 2014 | full text read | The minimum for running services |
| Fowler, [Microservice Trade-Offs](https://martinfowler.com/articles/microservice-trade-offs.html), 2015 | partial read: nearly all of the body, not the closing section | Meaning of monolith; independent deployment; failing calls; operating and debugging costs; library versions; larger teams |
| Lewis and Fowler, [Microservices](https://martinfowler.com/articles/microservices.html), 2014 | partial read: definition, remote calls, data and failure passages, closing | Definitions; callers coping with failure; interfaces over a network; hard moves between services |
| Tilkov, [Don't start with a monolith](https://martinfowler.com/articles/dont-start-monolith.html), 2015 | partial read: nearly all | The case against starting with one |
| Ghemawat and others, [Towards Modern Development of Cloud Applications](https://sigops.org/s/conferences/hotos/2023/papers/ghemawat.pdf), HotOS 2023 | partial read: introduction, evaluation, discussion | Code and deployment as separate choices; version interactions; the measurements |
| Noonan, [Goodbye Microservices](https://segment.com/blog/goodbye-microservices/), Segment, 2018 | partial read: nearly all | The Segment account and its figures |
| Kolny, [Scaling up the Prime Video monitoring service](https://web.archive.org/web/20230511070257/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90), 2023 | partial read: archived copy, the original address now redirects elsewhere | The Prime Video account |
| Box, [Introducing istiod](https://istio.io/latest/blog/2020/istiod/), 2020 | partial read: nearly all | The Istio merge; which benefits to check; security roles |
| Westeinde, [Deconstructing the Monolith](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity), Shopify, 2019 | partial read: nearly all | Modular monolith; Shopify's symptoms |
| Müller, [The State of Shopify's Monolith](https://shopify.engineering/shopify-monolith), 2020 | partial read: first half | What the walls did and did not do |
| Conway, [How Do Committees Invent?](https://www.melconway.com/Home/Committees_Paper.html), 1968 | partial read: matched passages only | Conway's observation |
| Newman, [Monolith Decomposition Patterns](https://www.infoq.com/presentations/microservices-principles-patterns/), QCon 2020 | partial read: transcript, opening section | Distributed monolith and its sign |
| Newman, [InfoQ podcast](https://www.infoq.com/podcasts/microservices-benefits-supersede-caveats/), 2025 | partial read: transcript, three answers | Modular monolith trade-off; try bigger or more copies; poor fits |

**Our own reasoning, not taken from a source:**

- The three questions as an ordered rule, and the test that a problem exists now
  or follows from a fact you have.
- The sorting of what counts and does not count in question 1, the fixes in
  question 2 other than trying a bigger machine or more copies, the
  one-transaction rule, the "Spot it" check and the self-check answers.
- "When to choose" and "What you give up" in the table of shapes.
- Running one build as separate groups of processes. The Google paper proposes
  a related idea, a runtime that decides which parts share a process.
- Applying question 1 to services you already have.
- The five-service availability sum, the ratios taken from the two rows of the
  paper's results, and the 36 services a year.
- The defences under "How it fails", and our middle line between Fowler and
  Tilkov.
