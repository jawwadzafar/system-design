# Research notes: "One service or many?" (written sources)

Researcher pass over written sources (papers, first-party engineering articles, essays by
practitioners). Talks, podcasts and incident-style accounts are in `talks-and-incidents.md`.
Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with an ordinary request and its
extracted text (`w3m` for HTML, `pdftotext` for the PDF) was read directly, not through a
summarising tool. For most pages I read the text with a filter that drops very short lines, to
strip navigation. That filter also drops headings and the short last line of some paragraphs, so
where it was used the level is `partial read` even though nearly the whole body was seen. Three
short Fowler notes were read unfiltered and are `full text read`. Diagrams and charts are images
and were not seen; nothing is cited from them.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source.
- `[derived]`: arithmetic or logic of my own.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Monolith First | Martin Fowler | 2015 (3 June) | https://martinfowler.com/bliki/MonolithFirst.html | 2 | full text read | Whole note including both footnotes and acknowledgements. One sketch not seen. |
| S2 | Microservice Prerequisites | Martin Fowler | 2014 (28 Aug) | https://martinfowler.com/bliki/MicroservicePrerequisites.html | 2 | full text read | Whole note. Sketch not seen. |
| S3 | Microservice Premium | Martin Fowler | 2015 (13 May) | https://martinfowler.com/bliki/MicroservicePremium.html | 2 | full text read | Whole note and footnotes. The productivity-versus-complexity sketch is an image and was not seen; it has no numbers to cite. |
| S4 | Microservice Trade-Offs | Martin Fowler | 2015 (1 July) | https://martinfowler.com/articles/microservice-trade-offs.html | 2 | partial read | Nearly all of the body, from the summary list through "technology diversity" (short lines filtered). The closing section ("secondary factors", summary) was not read. |
| S5 | Microservices: a definition of this new architectural term | James Lewis, Martin Fowler | 2014 (25 March) | https://martinfowler.com/articles/microservices.html | 2 | partial read | The definition paragraph, the monolith description, the passages on in-process versus remote calls, decentralised data and transactions, "design for failure", and the closing "are microservices the future?" paragraphs. Not read end to end. |
| S6 | Don't start with a monolith | Stefan Tilkov | 2015 (9 June) | https://martinfowler.com/articles/dont-start-monolith.html | 2 | partial read | Nearly the whole article (short lines filtered, so a few sentence endings were not seen). |
| S7 | Goodbye Microservices: From 100s of problem children to 1 superstar | Alexandra Noonan (Segment, now Twilio Segment) | 2018 (10 July) | https://segment.com/blog/goodbye-microservices/ | 1 | partial read | Nearly the whole post, start to acknowledgements (short lines filtered; code samples and diagrams not seen). The page as served today carries Twilio branding and a short bullet summary at the top that may be later additions. |
| S8 | Scaling up the Prime Video audio/video monitoring service and reducing costs by 90% | Marcin Kolny (Prime Video Tech) | 2023 (22 March) | Original: https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90 . Read from the Internet Archive snapshot of 2023-05-11: http://web.archive.org/web/20230511070257/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90 | 1 | partial read (archived copy) | Nearly the whole post in the archived copy (short lines filtered; the three architecture diagrams seen only as their text descriptions). **The original URL no longer serves the post**: on 2026-12-24 it answered 200 but redirected to a general company page. That is a removed page, not a refusal, so the archive is used as the record of what the page said on a past date. See open question Q1: the orchestrator should confirm this reading of the archive rule. |
| S9 | Deconstructing the Monolith: Designing Software that Maximizes Developer Productivity | Kirsten Westeinde (Shopify) | 2019 (21 Feb) | https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity | 1 | partial read | Nearly the whole post (short lines filtered; images not seen). |
| S10 | Under Deconstruction: The State of Shopify's Monolith | Philip Müller (Shopify) | 2020 (16 Sept) | https://shopify.engineering/shopify-monolith | 1 | partial read | Roughly the first half: goals, "what we learned" about people and change, the dependency-graph section. The later sections on tooling were not read. |
| S11 | Towards Modern Development of Cloud Applications (HotOS '23) | Ghemawat, Grandl, Petrovic, Whittaker, Patel, Posva, Vahdat (Google) | 2023 | https://sigops.org/s/conferences/hotos/2023/papers/ghemawat.pdf | 1 | partial read | Abstract, section 1, section 2, the opening of section 3, the evaluation (section 6.1 with Table 2), related work, most of section 8 and the conclusion. Sections 3 to 5 on the programming model and runtime were not read in detail. Two-column extraction broke the reading order in places. |
| S12 | Introducing istiod: simplifying the control plane | Craig Box (Google), Istio blog | 2020 (19 March) | https://istio.io/latest/blog/2020/istiod/ | 1 | partial read | Nearly the whole post (short lines filtered). |
| S13 | How Do Committees Invent? | Melvin E. Conway | 1968 (Datamation, April) | https://www.melconway.com/Home/Committees_Paper.html | 1 | partial read | Keyword-matched passages only: the thesis statement in the conclusion, the "homomorphism" passages, the three-step account of why large designs disintegrate, the communication-paths sentence. Not read end to end. |
| S14 | The Majestic Monolith | David Heinemeier Hansson (Basecamp), Signal v. Noise | 2016 (29 Feb) | https://signalvnoise.com/svn3/the-majestic-monolith/ | 2 | partial read | Only the Basecamp case-study passages (keyword-matched). The argument around them was not read. |
| S15 | Introducing Domain-Oriented Microservice Architecture | Adam Gluck (Uber); author and year (2020) from memory | 2020 (memory) | https://www.uber.com/blog/microservice-architecture/ | 1 | could not access | The site answered the request with HTTP 406 "Not Acceptable". Not retried by other means. Nothing in these notes rests on it except items tagged `[unverified: memory]`. |
| S16 | Building Microservices, 2nd ed. | Sam Newman | 2021 (memory) | https://samnewman.io/books/building_microservices_2nd_edition/ | 2 | model memory | Paid. Not opened. Supports no claim. Newman's views are taken instead from two free InfoQ transcripts logged in `talks-and-incidents.md`. |
| S17 | Monolith to Microservices | Sam Newman | 2019 (memory) | https://samnewman.io/books/monolith-to-microservices/ | 2 | model memory | Paid. Not opened. Supports no claim. |

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S14 (fourteen).
The gate of three is met.

---

## 2. Findings

### 2.1 What each thing is

- **Monolith.** Lewis and Fowler define a monolithic application as one built as a single unit:
  one logical executable, where any change means building and deploying a new version of the
  whole thing. All the logic for a request runs in one process, and you scale it by running more
  copies behind a load balancer. (S5) `[verified: read in source]`
- "Monolith" describes how the thing is **deployed**, not how tidy the code is. Fowler notes
  that most people in the field use the word purely for "an application built as a single
  unit", and that a well-structured monolith is possible. (S4, footnote 1) `[verified: read in
  source]`
- **Microservices.** Lewis and Fowler: one application built as a suite of small services, each
  in its own process, talking over lightweight mechanisms (often HTTP), built around business
  capabilities, independently deployable by automated machinery, possibly in different
  languages and with different data stores. (S5) `[verified: read in source]`
- **Independent deployment is the defining property.** Fowler: the ability to deploy services
  independently is part of the definition, so a set of services whose releases must be
  coordinated is arguably not a microservice architecture at all. (S4, footnote 2)
  `[verified: read in source]`
- **Modular monolith.** Shopify's definition: all the code powers a single application, with
  strictly enforced boundaries between domains. Their stated aim was more modularity without
  more deployment units. (S9) `[verified: read in source]`
- The Google paper names the underlying distinction: microservices tie together **logical
  boundaries** (how code is written) and **physical boundaries** (how code is deployed). A
  modular monolith separates them: modules in the code, one thing deployed. (S11)
  `[verified: read in source]`
- A monolith is already a small distributed system once it talks to a database on another
  machine. (Newman, talk transcript; see T2 in `talks-and-incidents.md`.)

### 2.2 What splitting buys

Four reasons developers give, from Google's internal survey of infrastructure teams (S11,
section 1) `[verified: read in source]`:

1. Performance: separate binaries scale independently.
2. Fault tolerance: a crash in one service does not take down the others.
3. Abstraction boundaries: explicit APIs make it harder for code to tangle.
4. Flexible rollouts: different binaries ship at different rates.

Fowler's list of three benefits (S4) `[verified: read in source]`:

- **Strong module boundaries.** In a monolith it is usually easy to sneak around a module
  boundary; putting modules in separate services makes the boundary firmer. He says this matters
  more as the team grows, and that discipline can achieve the same in a monolith, but discipline
  gets harder with size.
- **Independent deployment.** A change means testing and deploying one small service. A bad
  deploy should not bring down the whole system.
- **Technology diversity.** Different languages, libraries and data stores per service. Fowler
  says the more everyday benefit is library versioning: in a monolith there is one version of
  each library, so one part's upgrade can be blocked by another part.

Other points:

- **Team autonomy and parallel work.** Tilkov's main reason for services is fast, independent
  delivery of parts of a larger system: a boundary that is hard to cross stops teams coupling
  things that should not be coupled. (S6) `[verified: read in source]`
- **Fault isolation in practice.** Segment's first split was driven by this: with one queue for
  all destinations, one slow partner API delayed delivery for everyone; one service and queue per
  destination confined the damage. (S7) `[verified: read in source]`
- **Different security roles** are a further reason to separate. (S12) `[verified: read in
  source]`
- **Absorbing more people.** Fowler recounts a project that chose microservices wrongly, got
  into trouble, and then benefited when many developers were added, because the structure let
  them work in parallel. He still calls the result a net negative in staff-hours. (S4)
  `[verified: read in source]`

### 2.3 What splitting costs

- **Remote calls are slow and can fail.** An in-process call is fast and is expected to work; a
  remote call is slow and can fail at any time. A service that calls half a dozen services,
  each of which calls half a dozen more, adds up to bad latency. (S4) `[verified: read in
  source]`
- **Chatty conversion.** Turning in-memory method calls into remote calls one for one gives
  chatty communication that performs badly; the interfaces must become coarser. (S5)
  `[verified: read in source]` Lewis and Fowler add that a good in-process interface is usually
  not a good service interface, which weakens "build it modular, split later". (S5)
  `[verified: read in source]`
- **Partial failure.** Any call can fail because the other side is unavailable, and the caller
  must cope. Lewis and Fowler call this a disadvantage compared with a monolith. (S5)
  `[verified: read in source]`
- **Data split across services.** Each service managing its own data means an update that
  touched several things in one transaction now spans services. Distributed transactions are
  avoided, so developers live with eventual consistency and must detect when things are out of
  step. (S4, S5) `[verified: read in source]` Detail belongs to other pages.
- **Operational overhead.** Half a dozen applications become hundreds of small services;
  continuous delivery, monitoring and a close developer-operations relationship move from
  useful to necessary. (S4) `[verified: read in source]`
- **Harder debugging.** Complexity is not removed, it moves into the connections between
  services, and shows up as difficulty debugging behaviour that spans services. (S4)
  `[verified: read in source]`
- **Harder testing and management.** Google lists: n binaries to build, test and deploy on
  their own schedules; running an end-to-end test locally "becomes an engineering feat". (S11)
  `[verified: read in source]`
- **Version interactions.** With services released separately, every deployed version of each
  service must work with every deployed version of the others. Google cites a study in which
  two thirds of over 100 catastrophic failures in eight widely used systems came from
  interactions between versions. (S11, citing its reference 78, which I did not open)
  `[verified: read in source, second-hand]`
- **Frozen APIs.** Once a service publishes an API, it is hard to change without breaking
  consumers. (S11) `[verified: read in source]`
- **Slower cross-cutting change.** A change touching several services cannot be made and shipped
  as one step. (S11) `[verified: read in source]` Shopify gives the same reason for not
  splitting: large refactors across services need changes in every dependent service and
  coordinated deploys. (S9) `[verified: read in source]`
- **Wrong boundaries are expensive.** Moving functionality between services is much harder than
  moving it inside a monolith. (S1, S5) `[verified: read in source]` Tilkov agrees from the
  other side: with services, small refactoring gets easier and large refactoring much harder.
  (S6) `[verified: read in source]`
- **Shared-library drift.** Segment's per-service repositories ended up on different versions
  of the shared libraries, and a library fix meant testing and deploying dozens of services.
  (S7) `[verified: read in source]`

What a monolith costs, as it grows:

- Change cycles are tied together; a small change rebuilds and redeploys everything; scaling
  means scaling the whole application. (S5) `[verified: read in source]`
- Without enforced boundaries the code couples. Shopify's symptoms in 2016: innocuous changes
  set off unrelated test failures, tests were slow, and a new developer had to understand far
  more than their own area. (S9) `[verified: read in source]`
- A bug in one part can crash the process for all parts. Segment accepted this when merging
  back. (S7) `[verified: read in source]`

### 2.4 The usual advice, and the argument against it

**Start with one.**

- Fowler's observation (2015): nearly all the successful microservice stories he had heard
  started as a monolith that grew too big; nearly all the systems built as microservices from
  scratch ended in serious trouble. He labels this as anecdote and calls any advice on it
  tentative. (S1) `[verified: read in source]`
- Two reasons he gives. First, you do not yet know whether the product is useful, so speed of
  feedback matters most and the extra cost of services is a drag. Second, services only work
  with good, stable boundaries, and even experienced architects in familiar domains struggle to
  get boundaries right at the start. (S1) `[verified: read in source]`
- "Microservice premium": services add their own complexity (automated deployment, monitoring,
  handling failure, eventual consistency), so they pay off only for systems too complex to
  manage as a monolith. His guideline is not to consider them otherwise, and he says most
  software systems should be a single monolithic application with good internal modularity.
  (S3) `[verified: read in source]`
- Routes he describes: a carefully modular monolith that is later split; a monolith with
  services peeled off at the edges; a monolith built to be thrown away; or starting with a
  couple of coarse services and splitting further once boundaries settle. (S1)
  `[verified: read in source]`
- Shopify reaches the same view from practice: in a system's early days little architecture is
  often best, and the best time to re-architect is as late as possible, because you keep
  learning the domain. (S9) `[verified: read in source]`
- Google's paper argues for writing one binary and deciding later whether a split is really
  needed. (S11, section 8) `[verified: read in source]`

**The argument against.**

- Tilkov (2015): starting with a monolith is usually the wrong move **if** the system is going
  to be large. Parts of a monolith become tightly coupled almost by definition: they share
  libraries, domain objects, a persistence model and database transactions. Cutting an existing
  monolith apart is therefore very hard, often practically impossible. (S6) `[verified: read in
  source]`
- His twist on the usual argument: if you can build a well-structured monolith, you probably do
  not need microservices. (S6) `[verified: read in source]`
- His conditions: only if the system is large enough to warrant it, and only when you know the
  domain well. The units he has in mind are bigger than a typical microservice. (S6)
  `[verified: read in source]`
- Fowler concedes part of this: the modular-monolith-then-split route would be more convincing
  if he had heard more stories of it working, and most systems grow too many dependencies
  between modules to be split sensibly. (S1, footnote 1) `[verified: read in source]`
- Common ground between the two: know the domain before partitioning; do not add distribution
  without a strong reason; a team without microservice experience should not start with them.
  (S1, S6) `[verified: read in source]`

### 2.5 Team size and structure (Conway's law)

- Conway's 1968 thesis: an organisation that designs a system will produce a design whose
  structure copies the organisation's communication structure. (S13) `[verified: read in
  source]`
- He adds that the larger the organisation, the less flexible its communication structure and
  the stronger the effect. (S13) `[verified: read in source]`
- He notes the number of possible communication paths is about half the square of the number
  of people. (S13) `[verified: read in source]`
- Fowler ties this to services: with larger teams, especially in several locations,
  communication between teams is rarer and more formal, and services let each team look after
  a fairly independent unit that matches that pattern. (S4) `[verified: read in source]`
- Some organisations deliberately reorganise into small, loosely coupled groups to push the
  software toward a matching structure (the "inverse Conway manoeuvre"). (S3, footnote 2)
  `[verified: read in source]`
- Istio shows the law working against users: its control plane was split along the lines of
  the teams that built it, but nearly every installation was run by one team or one person, so
  the split helped developers and burdened operators. (S12) `[verified: read in source]`
- Google's paper accepts the organisational case: multiple binaries may be needed when an
  application exceeds what one team can handle or when parts need separate release cycles for
  organisational reasons. (S11, section 8) `[verified: read in source]`
- Service count does not track team size in any simple way: Fowler had seen 60 people with 20
  services and 4 people with 200. (S3) `[verified: read in source]`
- A small team as an argument for one application: Basecamp in 2016 reported about 12
  programmers serving six platforms from one application. (S14) `[verified: read in source]`

### 2.6 Prerequisites before splitting

Fowler's baseline, without which he says not to consider the style (S2) `[verified: read in
source]`:

- **Rapid provisioning**: a new server in hours, heavily automated.
- **Basic monitoring**: detect technical problems quickly, and ideally business ones (a drop in
  orders).
- **Rapid application deployment**: a pipeline that runs in no more than a couple of hours.
- These imply close developer-operations collaboration.

With those in place a team is ready for "a handful" of services. Beyond a handful: tracing
business transactions across services, fully automated delivery, product-centred teams. (S2)
`[verified: read in source]`

### 2.7 Signs it is time to split

- The monolith is "too big to modify and deploy": Fowler calls sheer size the biggest factor,
  ahead of large teams, multi-tenancy, many interaction models, independently evolving business
  functions and scaling. (S3) `[verified: read in source]`
- A specific isolation problem that structure inside one process cannot solve, as with
  Segment's shared queue in 2014. (S7) `[verified: read in source]`
- Istio's checklist, read in reverse, gives the tests: are the parts owned by different teams?
  released at different times? scaled differently? written in different languages? in
  different security roles? Its one-line rule: services fit when they map to separate teams, or
  when independent rollout and scaling are worth more than the cost of orchestration. (S12)
  `[verified: read in source]`
- Shopify's point that pain is the signal: each architecture fits a size of team and
  application, and the pain points tell you when you have outgrown one. Their first answer to
  monolith pain was boundaries inside the monolith, not services. (S9) `[verified: read in
  source]`

### 2.8 Signs a split went wrong

- **Coordinated releases.** Services that must be released together have failed at independent
  deployment. (S4) `[verified: read in source]` Newman names this the distributed monolith
  (T2 in `talks-and-incidents.md`).
- **Operational load growing with service count.** Segment: overhead rose linearly with each
  added destination; three engineers spent most of their time keeping the system alive. (S7)
  `[verified: read in source]`
- **None of the promised benefits is being used.** Istio's components were all in one language,
  always released together at one version, never tested in mixed versions, with cost dominated
  by one feature and near-equal permissions. (S12) `[verified: read in source]`
- **The split blocks scale or costs more than the work.** Prime Video's monitoring tool hit a
  hard limit at about 5% of expected load because of how the orchestration service was used,
  and paid per state transition and per storage call to pass video frames between components.
  (S8) `[verified: read in source]`
- **A change that should take hours takes days.** Segment: failing tests in neglected
  repositories turned small changes into a couple of days to a week. (S7) `[verified: read in
  source]`

### 2.9 First-party accounts, both directions

**Segment (2018): many services back to one.** Split in response to head-of-line blocking; one
service, queue and later repository per destination; grew to over 140 services; merged back
into one service and one repository, with a new queueing system (Centrifuge) replacing the
per-destination queues and a record-and-replay test tool making one test suite practical.
Stated trade-offs after merging: weaker fault isolation, less effective in-memory caching, and
dependency upgrades that can break several destinations. The post says microservices still work
well elsewhere in their infrastructure. (S7) `[verified: read in source]`

**Prime Video (2023): one tool's components into one process.** A video-quality monitoring tool
built from serverless components and an orchestration service, moved into a single process in
one container task, with data passed in memory. Same components, reused code. When one instance
ran out of capacity they ran several copies, each with a subset of detectors. The post states
the choice must be made case by case. Scope matters: this is one service inside Prime Video,
not the whole product. (S8) `[verified: read in source]`

**Shopify (2019, 2020): monolith to modular monolith.** Kept one codebase and one deployment,
reorganised code by business concept into components with public interfaces and data
ownership, and built tooling to track boundary violations. The 2020 follow-up says almost all
the details changed, that the work is largely a people problem, and that public interfaces
alone did little while the dependency graph stayed dense and cyclic. (S9, S10)
`[verified: read in source]`

**Istio (2020): control-plane services into one binary.** Described as a packaging change over
the same code and API contracts. Stated gains: easier installation, configuration, upgrade and
debugging; shorter start-up; lower resource use. The post says this does not make microservices
a mistake in general. (S12) `[verified: read in source]`

**Google (2023): a research proposal, not a migration story.** Write the application as one
program made of components, let a runtime decide which components share a process, deploy all
of it as one version. A prototype, measured on one demo application. (S11) `[verified: read in
source]`

**Uber (2020): many services, regrouped into domains.** Could not be accessed (S15). From
memory only: Uber kept its services and grouped them into domains with gateways, having grown
to a couple of thousand services. `[unverified: memory]` Not usable on the page as it stands.

---

## 3. Numbers

### 3.1 Sourced numbers

| Number | Source | Date | Conditions |
|---|---|---|---|
| Over 140 services (one per destination), each with its own queue and repository | S7 | post July 2018; state in 2017 | Segment's server-side destinations pipeline only |
| "3 full-time engineers" spending most of their time keeping the system alive | S7 | 2018 post | Same team, before the merge |
| About 3 new destinations added per month on average | S7 | 2018 post | Growth rate driving service count |
| 120 unique dependencies brought to one version each | S7 | 2018 post | During the move to one repository |
| Some destinations took up to 5 minutes to test; the full suite could take up to an hour | S7 | 2018 post | Tests that made real HTTP calls to partner APIs, before record-and-replay |
| 32 improvements to shared libraries under microservices; 46 "one year later" | S7 | 2018 post | The period covered by the 32 is not stated, so the two are not strictly comparable |
| Cache now spread across 3000+ processes | S7 | 2018 post | After the merge; cited as a cost |
| Pipeline ingests "hundreds of thousands of events per second"; over one hundred destination types | S7 | as the page reads today | Scale of the system described |
| Infrastructure cost reduced "by over 90%" | S8 | March 2023 | One monitoring service; compared with its own earlier serverless design; no absolute figures given |
| Hard scaling limit at around 5% of expected load | S8 | March 2023 | Earlier design; caused by account limits on orchestration state transitions |
| Target: thousands of concurrent streams | S8 | March 2023 | Design goal of the tool |
| Baseline: 78 CPU cores and 5.47 ms median latency. Prototype, components not co-located: 28 cores and 2.66 ms. Prototype, all eleven components in one process: 9 cores and 0.38 ms | S11, Table 2 and text | 2023 | One eleven-service demo web application, ported to Go for both sides, load of 10,000 requests per second from a load generator, autoscaling on, steady state. A prototype result from the system's own authors |
| "up to 15×" lower latency and "up to 9×" lower cost | S11, abstract | 2023 | Same experiment; cost here means CPU cores |
| Two thirds of over 100 catastrophic failures in eight systems were caused by interactions between versions | S11, citing another study | 2023 (study not opened) | Second-hand. The original study's scope was not checked |
| More than a thousand developers over more than a decade; outgrew the unstructured monolith in 2016; about 6000 Ruby classes sorted into components | S9 | Feb 2019 | Shopify's core Rails application |
| Over 2.8 million lines of Ruby and 500,000 commits; every component depended on over half of the others | S10 | Sept 2020 | Same application; the dependency figure is from when analysis began |
| Teams seen ranging from 60 people with 20 services to 4 people with 200 services | S3 | May 2015 | Fowler's own observation, anecdotal |
| New server in "a matter of hours"; deployment pipeline of "no more than a couple of hours" | S2 | Aug 2014 | Fowler's stated baseline; the figures reflect 2014 practice |
| About 12 programmers, 6 platforms, 200 controllers with 900 methods | S14 | Feb 2016 | Basecamp 3, as reported by its author |
| Possible communication paths are about half the square of the number of people | S13 | 1968 | Conway's own approximation |

### 3.2 Derived arithmetic

- From S11 Table 2: 78 / 28 = 2.8 times fewer cores and 5.47 / 2.66 = 2.1 times lower median
  latency without co-location; 78 / 9 = 8.7 times fewer cores and 5.47 / 0.38 = 14.4 times
  lower latency with everything in one process. These match the abstract's "up to 9×" and "up
  to 15×". `[derived]`
- The paper says most of the first step comes from a leaner serialisation format and
  transport, which are possible because every part runs the same version. Only the second step
  is the effect of removing network calls altogether. `[verified: read in source]`
- Communication paths, exact form n(n-1)/2: 5 people, 10 paths; 10 people, 45; 50 people,
  1225. `[derived]` Conway's "half the square" gives 12.5, 50 and 1250.
- Segment: at 3 new destinations a month, a one-service-per-destination design adds about 36
  services a year. `[derived]`

---

## 4. Disagreements and open questions

- **Start with one or not.** Fowler (S1, S3), Shopify (S9), Google (S11) and Newman (see talks
  file) say start with one. Tilkov (S6) says that for a system you know will be large, in a
  domain you know, splitting from the start is better because a monolith will not come apart
  later. Fowler himself says the evidence on both sides is anecdote. The two positions differ
  less than the titles suggest: both hinge on domain knowledge and system size.
- **Can a monolith stay modular?** Fowler: possible in theory, rare in practice (S3, S4).
  Tilkov: found only very rarely (S6). Shopify: achievable, but needs tooling, enforcement and
  years of work (S9, S10).
- **Is the Prime Video case about microservices at all?** The post itself uses "microservices"
  and "monolith". Many commentators said it was really about a serverless orchestration choice
  inside one service. `[unverified: memory]` The page should describe what was moved and keep
  the scope narrow.
- **Segment's 32 versus 46.** Unclear whether the two counts cover equal periods.
- **"Milliseconds" in S7.** The page as served today says the whole test suite ran in
  milliseconds after record-and-replay. Not used in the numbers table; the fact checker should
  confirm the wording if the page wants it.
- **Q1, the archived Prime Video post.** The original URL now redirects to a general page. I
  read an Internet Archive snapshot dated 2023-05-11. `docs/sources.md` allows an archive copy
  when the archive is the evidence of what a page said on a past date, and forbids it as a way
  around a refusal. I judged a removed page to be the first case. If the orchestrator
  disagrees, S8 drops to `could not access` and its claims must be cut or labelled.
- **Uber's account (S15) could not be accessed.** Nothing about Uber is verified.
- **Newman's books (S16, S17)** are at `model memory` and support nothing.
- **Dates from 2014 and 2015.** Fowler's prerequisite figures and the Lewis and Fowler article
  predate today's container and managed-platform tooling. Fowler said tooling was immature
  then (S4). Whether the "premium" is smaller today is not settled by any source read here.
- Not found in free primary form within budget: a first-party account of a split that went
  well with measured results, to balance the three consolidation stories.

---

## 5. Further reading picks

1. Martin Fowler, "Microservice Trade-Offs" (S4). About 3,000 words (my estimate from the
   text). The clearest single statement of both sides.
2. Alexandra Noonan, "Goodbye Microservices" (S7). About 2,500 words. A full cycle in one
   team: one service, many, one again, with the trade-offs listed honestly.
3. Stefan Tilkov, "Don't start with a monolith" (S6). About 1,300 words. The best short case
   against the usual advice.
4. Kirsten Westeinde, "Deconstructing the Monolith" (S9). About 2,500 words. The middle
   option, from a very large codebase.
5. Ghemawat et al., "Towards Modern Development of Cloud Applications" (S11). 8 pages. For
   seniors: separates how code is divided from how it is deployed.
6. Craig Box, "Introducing istiod" (S12). About 1,200 words. A short checklist of when
   services do not pay.

Word counts are my estimates from the extracted text, not figures stated by the sources.
