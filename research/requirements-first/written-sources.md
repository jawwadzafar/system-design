# Research notes: "What do you need to know before you design anything?" (written sources)

Slug: `requirements-first`. Area: method. Researcher pass over written sources (papers, free
official books, official docs, first-party engineering articles). Talks and incident reports are in
`talks-and-incidents.md` in this folder. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded and converted to plain text (`w3m`,
`pdftotext`), and the text itself was read, not a summarising tool's digest. Most sources were read
in part: the row says which part. Figures and diagrams were not seen. Nothing below is claimed as
read unless it was.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source. Supports no claim.
- `[derived]`: my own arithmetic or inference from verified passages.

Out of scope for this page and deliberately not researched: load estimation arithmetic
(`estimate-load`), how to set SLOs (`choose-slos`), project management method.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | The Site Reliability Workbook, ch. 12 "Introducing Non-Abstract Large System Design" | Salim Virji, James Youngman, Henry Robertson, Stephen Thorne, Dave Rensin, Zoltan Egyed, with Richard Bondi | 2018 (book year from memory; the page shows no date) | https://sre.google/workbook/non-abstract-design/ | 1 | full text read | Whole chapter body from the introduction to the conclusion. The last sentences of the conclusion were cut off in my view. Figures 12-1 to 12-4 not seen, only captions. |
| S2 | Site Reliability Engineering, ch. 3 "Embracing Risk" | Marc Alvidrez, ed. Kavita Guliani | 2016 (year from memory) | https://sre.google/sre-book/embracing-risk/ | 1 | partial read | Read the introduction, "Identifying the Risk Tolerance of Consumer Services" (target level of availability, types of failures, cost, start of other service metrics), and the Bigtable passages of the infrastructure section. Did not read "Managing Risk", "Measuring Service Risk" or the error budget section in full. |
| S3 | Dynamo: Amazon's Highly Available Key-value Store (SOSP '07) | DeCandia, Hastorun, Jampani, Kakulapati, Lakshman, Pilchin, Sivasubramanian, Vosshall, Vogels | 2007 | https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf | 1 | partial read | Read section 2 (background), 2.1 "System Assumptions and Requirements", 2.2 "Service Level Agreements" and most of 2.3 "Design Considerations". Two-column extraction interleaved text; passages were re-read from a second extraction. Sections 3 to 7 not read. |
| S4 | Hints for Computer System Design | Butler W. Lampson | 1983 | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf | 1 | partial read | Read the abstract, the opening of the introduction, the paragraph on interfaces in section 2, parts of 2.1 ("Keep it simple", "Get it right"), "Plan to throw one away" in 2.4 and "Handle normal and worst cases separately". Most examples not read. |
| S5 | Quality Attribute Workshops (QAWs), Third Edition, CMU/SEI-2003-TR-016 | Barbacci, Ellison, Lattanze, Stafford, Weinstock, Wood | 2003 | https://www.sei.cmu.edu/documents/716/2003_005_001_14249.pdf (record: https://www.sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/) | 1 | partial read | Read the abstract, the "Motivation" section (scenarios, stimulus, response, response measure, environment), the list of eight steps, and the six-part list in Step 8. Did not read steps 1 to 7 in detail or the appendices. Author list is from the search listing of the SEI record, not re-read on the PDF cover. |
| S6 | AWS Well-Architected, Reliability Pillar: "Availability" | AWS | page carries a notice that this whitepaper is "for historical reference only" and that current guidance lives in the Framework whitepaper | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html | 1 | partial read | Read from the definition of availability through the table of design goals, hard dependencies, redundant components, and the first half of "Costs for availability". The end of the page was not read. Formula images not seen. |
| S7 | Azure Architecture Center, design principle "Build for business needs" | Microsoft | page metadata: dated 2023-07-25, updated 2026-02-25 | https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/build-for-business | 1 | partial read | Read the opening and the first six recommendations (objectives, failure risks, SLAs and SLOs, domain modelling, functional and nonfunctional requirements, decomposing workloads). Later recommendations not read. |
| S8 | Design Docs at Google | Malte Ubl | 2020 (page: published 6 Jul 2020) | https://www.industrialempathy.com/posts/design-docs-at-google/ | 2 | partial read | Read the introduction, the list of functions, "Context and scope", "Goals and non-goals", the trade-off paragraph of "The actual design", and "Degree of constraint". Skimmed headings of the rest. A personal post by a then-Google engineer, not an official Google document. |
| S9 | How Discord Stores Billions of Messages | Stanislav Vishnevskiy (Discord) | 2017 (13 Jan) | https://discord.com/blog/how-discord-stores-billions-of-messages | 1 | partial read | Read the opening, "What we were doing", "Choosing the Right Database" (patterns and requirements list), "The big surprise", "The Future" and the conclusion. Did not read the data modelling, eventual consistency or migration sections. Charts not seen. |
| S10 | Scaling up the Prime Video audio/video monitoring service and reducing costs by 90% | Prime Video Tech | 2023 (from memory) | https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90 | 1 | could not access | The URL now redirects to a general Amazon "Entertainment" page; the article text was not there. No claim rests on it. |
| S11 | AWS Well-Architected Framework, "General design principles" | AWS | current docs | https://docs.aws.amazon.com/wellarchitected/latest/framework/general-design-principles.html | 1 | could not access | The fetch returned a 66-word stub with no body. Not retried. The "stop guessing your capacity needs" principle is therefore `[unverified: memory]`. |
| B1 | Designing Data-Intensive Applications (1st ed. ch. 1; 2nd ed. ch. 2 on nonfunctional requirements, chapter numbering from memory) | Martin Kleppmann (2nd ed. with Chris Riccomini) | 2017 / 2026 | https://dataintensive.net/ | 2 | model memory | Not opened. Paid book. Supports no claim. |
| B2 | Software Architecture in Practice | Len Bass, Paul Clements, Rick Kazman | 4th ed. 2021 (from memory) | (publisher page not fetched) | 2 | model memory | Not opened. Paid book. The quality attribute scenario idea is cited here only from S5, which is free and by the same institute. |
| B3 | No Silver Bullet: Essence and Accidents of Software Engineering | Frederick P. Brooks Jr. | 1986/1987 (from memory) | (not fetched; no confirmed legal free copy) | 2 | model memory | Not opened. Supports no claim. |

Gate check: tier 1 or tier 2 sources at `full text read` or `partial read`: S1 to S9 (nine). The gate
of three is met on the written side alone.

---

## 2. Findings

### 2.1 What this decision is, and why it comes first

- A system has to satisfy two kinds of requirement. Functional ones say what it does. Quality
  attribute ones (also called non-functional) say how well: on time, available when needed, secure,
  modifiable. S5 argues that if getting the right answer were the only test, architecture would not
  matter and a single unstructured program would do. (S5, Motivation) `[verified: read in source]`
- Microsoft's wording of the same split: functional requirements decide whether the application
  performs its task, nonfunctional ones decide how well, and scalability, availability and latency
  are named as the ones that "influence design decisions and technology choices". (S7)
  `[verified: read in source]`
- S7 states the principle bluntly: every design decision must be justified by a business
  requirement. Its opening questions are a ready-made short list: millions of users or a few
  thousand, bursts or steady load, what level of outage is acceptable. (S7)
  `[verified: read in source]`
- Lampson says designing a system differs from designing an algorithm partly because the external
  interface, "that is, the requirement", is less precisely defined, more complex and more subject to
  change, and the measure of success is much less clear. (S4, introduction)
  `[verified: read in source]` So unclear requirements are the normal starting condition, not a
  sign of a bad project. `[derived]`
- Google's NALSD process starts in a fixed order: problem statement, then requirements, then
  designs that get more sophisticated until one is viable. (S1, "What Is NALSD?")
  `[verified: read in source]`

### 2.2 The facts to pin down (the options, and what each one decides later)

Each item below is a fact that a named source shows driving a concrete design choice.

- **Who uses it and for what, and what they care about.** S1's worked example begins with what
  advertisers need on a dashboard and what they care about (fast display, recent data), and turns
  those two cares into two measurable targets. (S1, "Initial Requirements")
  `[verified: read in source]`
- **Access pattern and data shape.** Dynamo's first listed requirement is its query model: reads
  and writes of one item by key, no operations across items, no relational schema, objects usually
  under 1 MB. The paper says this rests on the observation that a large share of Amazon's services
  need no more. (S3, 2.1) `[verified: read in source]` That single fact is what allowed a
  key-value store in place of a relational database. `[derived]`
- **Read/write shape, measured not guessed.** Before choosing a new database Discord examined its
  actual patterns: reads were "extremely random", the read/write ratio was about 50/50, and three
  kinds of server (voice heavy, private text heavy, large public) behaved differently. It also
  listed planned features that would add more random reads. (S9, "Choosing the Right Database")
  `[verified: read in source]`
- **Scale, stated as an assumption.** S1 says "let's assume" 500,000 search queries and 10,000 ad
  clicks per second and millions of advertisers, then tests each design against those numbers.
  (S1) `[verified: read in source]` Dynamo states its own bound: an initial design target of up to
  hundreds of storage hosts per instance. (S3, 2.1 "Other Assumptions")
  `[verified: read in source]`
- **Latency target, with a percentile and a load.** Dynamo's example of a simple SLA: respond
  within 300 ms for 99.9% of requests at a peak client load of 500 requests per second. Amazon
  states and measures at the 99.9th percentile because a mean or median hides the customers with
  the longest histories. (S3, 2.2) `[verified: read in source]` A latency number without its
  percentile and its load is incomplete. `[derived]`
- **Freshness.** S1's second target is about staleness, not speed: 99.9% of the time the data
  shown is under 5 minutes old. That one requirement rules out the batch (MapReduce) design, which
  scales but cannot join logs inside 5 minutes. (S1, "MapReduce", Evaluation)
  `[verified: read in source]`
- **Availability target.** A product decision before it is an engineering one. S2 lists the
  questions: what level users expect, whether the service ties directly to revenue, paid or free,
  what competitors offer, consumers or enterprises. (S2, "Target level of availability")
  `[verified: read in source]` S6 says the same from the cost side: higher availability usually
  costs more, "so it's appropriate to identify the true availability needs before embarking on
  your application design". (S6, "Costs for availability") `[verified: read in source]`
- **Which failures are tolerable.** S2 asks whether a constant low error rate or an occasional
  full outage is worse for the business, and contrasts a profile picture failing to load with one
  user's private contacts shown to another: for the second, taking the service down is the right
  response. It also notes that planned maintenance windows were once acceptable for an ads
  frontend used in business hours. (S2, "Types of failures") `[verified: read in source]`
- **Consistency need.** Dynamo's requirement list says it targets applications that can run with
  weaker consistency if that buys availability, gives no isolation guarantees and allows only
  single-key updates. The stated business reason: rejecting a customer's update (the shopping cart
  must accept adds and removes during failures) is a poor experience, so the store must be
  "always writeable", and that "forces" conflict resolution onto reads. (S3, 2.1 and 2.3)
  `[verified: read in source]`
- **Retention and data growth.** Discord "decided early on to store all chat history forever".
  (S9, opening) `[verified: read in source]` With steady growth that makes the data set unbounded,
  which is why "linear scalability" heads its requirement list. `[derived]`
- **Recovery objectives.** S7 asks for recovery time objective, recovery point objective and
  maximum tolerable outage as numbers that "should inform decisions about the architecture", and
  gives the direction of the trade: very low RTO and RPO may justify a zone-redundant design; a
  business that tolerates more would pay for redundancy with no benefit. (S7)
  `[verified: read in source]`
- **Constraints: cost, hardware, people, trust.** Dynamo's list includes running on commodity
  hardware, and an explicit environmental assumption: internal use only, a non-hostile
  environment, no authentication or authorisation requirement. It also argues a relational
  database's extra functionality needs expensive hardware and highly skilled staff. (S3, 2 and
  2.1) `[verified: read in source]` Discord's list includes team constraints stated as
  requirements: automatic failover, low maintenance, "proven to work" technology, open source.
  (S9) `[verified: read in source]` NALSD's "Is it feasible?" question is asked "given constraints
  on money, hardware, and so on". (S1) `[verified: read in source]`
- **Dependencies.** A system's availability cannot exceed what its hard dependencies allow, so
  their targets are an input. (S6, "Calculating availability with hard dependencies")
  `[verified: read in source]`
- **What it will not do.** Ubl describes a "Goals and non-goals" section in Google design docs.
  Non-goals are not negated goals such as "should not crash"; they are things that could
  reasonably be goals and are explicitly chosen not to be. His example is ACID compliance for a
  database. (S8) `[verified: read in source]` Dynamo's "no security requirements" and "no
  isolation" lines are non-goals in exactly this sense. `[derived]`

### 2.3 How to get them cheaply

- **Assume, write the assumption down, and move on.** S1: sound reasoning and assumption-making
  matter more than final values; "making perfect assumptions isn't a requirement"; the value is in
  combining many imperfect but reasonable results. At one point the chapter says it will "simply
  acknowledge this assumption and move forward". (S1, "Why Non-Abstract?" and "One Machine")
  `[verified: read in source]`
- **Round up on purpose.** S1 rounds a log entry up to 2 KB "to make sure we don't prematurely hit
  a limit". (S1, "Calculations") `[verified: read in source]`
- **Ask the product owner; if there is none, notice that you are it.** S2: the product team is
  usually the best resource for reliability requirements, and without one "the engineers building
  the system often play this role either knowingly or unknowingly". (S2)
  `[verified: read in source]`
- **Measure the system you already have.** Discord read its patterns off the running system
  before choosing a replacement. (S9) `[verified: read in source]`
- **Turn each vague quality into a scenario with a measure.** S5: quality goals alone "are not
  definitive enough either for design or for evaluation". Asked whether a system is "modifiable",
  the honest answer is that it depends which modifications are expected. A scenario needs at least
  a stimulus and a response, and the response needs a measure (its example: swap a component in
  under two person-weeks). The environment is a useful third part, because a response that is easy
  under normal load may be hard at peak. (S5, Motivation) `[verified: read in source]` A refined
  scenario names six things: stimulus, response, source of stimulus, environment, artifact
  stimulated, response measure. (S5, Step 8) `[verified: read in source]`
- **Prioritise, do not collect everything.** The QAW refines only the top four or five scenarios
  after stakeholders rank them. (S5, Step 8) `[verified: read in source]`
- **Write a page, not a requirements document.** Ubl's "Context and scope" section is explicitly
  "not a requirements doc" and should be succinct; the goals and non-goals are "a short list of
  bullet points". He lists "early identification of design issues when making changes is still
  cheap" among the reasons to write the doc at all. (S8) `[verified: read in source]`
- **Expect the design to reveal more.** S1's conclusion: every design iteration satisfied the
  original problem statement, yet "each iteration revealed new requirements", which were met by
  extending earlier work. (S1, Conclusion) `[verified: read in source]`
- **Check the finished design back against the list.** S1 ends by walking the four stated numbers
  one by one against the final design. (S1, Multidatacenter, Evaluation)
  `[verified: read in source]`

### 2.4 Costs of asking for too much (and of over-collecting)

- **Each extra nine is expensive, and users may not notice.** S2: reliability cost is not linear;
  one more increment "may cost 100x more than the previous increment", and a user on a 99%
  reliable phone cannot tell 99.99% from 99.999%. (S2, introduction) `[verified: read in source]`
  The 100x is the chapter's illustration, not a measurement. `[derived]`
- **Targets are ceilings as well as floors.** S2: when a target is 99.99% the aim is to exceed it
  "but not by much", since more would waste the chance to add features or cut cost.
  `[verified: read in source]`
- **One ultra-reliable design for every user is the expensive default.** S2's Bigtable example:
  a low-latency user wants request queues nearly always empty; an offline-analysis user wants them
  never empty. Serving both from one ultra-reliable tier is costly, so Google runs separate
  low-latency and throughput clusters. (S2, infrastructure section) `[verified: read in source]`
- **Even the percentile is a cost decision.** Amazon chose the 99.9th percentile over a higher one
  after a cost-benefit analysis showed a significant cost increase for the extra improvement.
  (S3, 2.2) `[verified: read in source]`
- **Higher availability raises process cost, not only hardware cost.** S6: it imposes stricter
  testing under exhaustive failure scenarios, automated recovery, and the same standard for
  deployments, capacity changes and data migrations. (S6) `[verified: read in source]`
- **Promising for the few penalises the many.** Lampson: an interface should not promise features
  needed by only a few clients unless they can be provided without penalising the others; and
  "Don't generalize; generalizations are generally wrong." (S4, 2.1) `[verified: read in source]`
- **Requirement gathering itself has a cost.** Ubl treats the design doc as overhead to be weighed
  against its benefit, and says a doc that only describes the implementation, with no trade-offs,
  should have been code. (S8, "When not to write a design doc", read only in passing)
  `[verified: read in source]`

### 2.5 Failure modes when a requirement is missing or wrong

Cases are detailed in `talks-and-incidents.md`. From written sources:

- **A requirement that scales but misses a different axis.** In S1 the batch design passes on
  scale and fails on freshness. Had "under 5 minutes old" not been written down, the batch design
  would have looked finished. (S1) `[verified: read in source]` for the facts; the counterfactual
  is `[derived]`.
- **An operation nobody listed.** Discord's requirement list covered reads, writes, scaling and
  operations. It did not cover mass deletion. About six months after cut-over a public server
  deleted millions of messages through the API, leaving one; loading that channel made Cassandra
  scan millions of tombstones, with 10-second stop-the-world garbage collection pauses and a
  channel taking 20 seconds to load. (S9, "The big surprise") `[verified: read in source]` That
  the list omitted deletes is my reading of the list as printed. `[derived]`
- **A known limit, accepted on purpose.** Discord started on one MongoDB replica set
  "intentionally", planned for easy migration, and reports the "expected issues" appearing at
  about 100 million stored messages in November 2015, when data and index no longer fit in RAM.
  (S9) `[verified: read in source]` This is the healthy version: a requirement deferred knowingly,
  with an exit. `[derived]`
- **Assumptions that silently stop being true.** Dynamo's "non-hostile, internal only" and
  "hundreds of storage hosts" lines are safe because they are written where a later reader will
  find them. (S3) `[verified: read in source]` for the lines; the judgement is `[derived]`.
- **The first version gets redone.** Lampson: if anything about a system's function is new, the
  first implementation will have to be redone completely, and "it costs a lot less if you plan to
  have a prototype". He adds that optimisations tuned to particular properties of the load or
  environment often become far from optimal as the system evolves. (S4, 2.4)
  `[verified: read in source]`

### 2.6 Defences

- Write requirements as numbers with their conditions: percentile, load, time window. (S1, S3)
  `[verified: read in source]`
- State assumptions and non-goals next to the goals. (S3, S8) `[verified: read in source]`
- Treat normal case and worst case as two requirements: "The normal case must be fast. The worst
  case must make some progress." (S4) `[verified: read in source]`
- Offer explicitly different service levels where users differ, so each can choose the cheapest
  level that still meets its need. (S2, Bigtable) `[verified: read in source]`
- Revisit old decisions as the system evolves. (S4) `[verified: read in source]`
- Re-check the final design against every stated requirement. (S1) `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

| Number | Source | Date | Conditions |
|--------|--------|------|------------|
| 99.9% of dashboard queries in under 1 second; data under 5 minutes old 99.9% of the time | S1 | book 2018 (year from memory) | Targets chosen for a teaching example (AdWords click-through dashboard). Not a published Google SLO. |
| 500,000 search queries per second, 10,000 ad clicks per second, millions of advertisers | S1 | same | Assumed inputs for the example. The chapter says the numbers are large on purpose. |
| 86.4 TB of query log per day, rounded up to 100 TB | S1 | same | Follows from the assumed 500,000 queries/s and an assumed 2 KB per log entry. Arithmetic belongs to `estimate-load`; listed only to show assumption driving design. |
| About 25 ms per Paxos operation, so 40 sequential operations per second | S1 | same | The chapter's stated assumption for fault-isolated datacentres at least a few hundred kilometres apart. |
| 300 ms for 99.9% of requests at a peak client load of 500 requests per second | S3 | 2007 | The paper's example of "a simple SLA". Illustrative, not a specific service's contract. |
| A page request "typically" fans out to over 150 services | S3 | 2007 | Amazon e-commerce page rendering, as described in 2007. |
| Objects "usually less than 1 MB"; design target "up to hundreds of storage hosts" | S3 | 2007 | Dynamo's stated assumptions. |
| An increment of reliability "may cost 100x more than the previous" | S2 | 2016 (year from memory) | Qualitative illustration. No measurement given. |
| Typical ISP background error rate between 0.01% and 1% | S2 | 2016 | "We've measured"; method, period and networks not stated. |
| External quarterly availability target of 99.9% for a typical Google Apps for Work service | S2 | 2016 | Phrased as "we might set". Hypothetical. |
| $1M revenue, 99.9% to 99.99%: improvement worth $900 | S2 | 2016 | Worked example assuming every request has equal value. |
| A throughput cluster might cost "as little as 10–50%" of a low-latency cluster | S2 | 2016 | Bigtable, phrased "perhaps". Estimate, no method. |
| Maximum unavailability per year: 99% = 3 days 15 hours; 99.9% = 8 hours 45 minutes; 99.95% = 4 hours 22 minutes; 99.99% = 52 minutes; 99.999% = 5 minutes | S6 | page is a historical-reference whitepaper; date not captured | AWS's table, with example application classes per tier. Rounded. |
| Three components each at 99.99% in a hard-dependency chain give 99.97% | S6 | same | Assumes independent failures. |
| 40 million messages a day (July 2016, month per the post), 100 million (December), "well past 120 million" at time of writing | S9 | Jan 2017 | Discord's own statement. The years of "July" and "December" are inferred as 2016. |
| About 100 million stored messages when data and index stopped fitting in RAM | S9 | Nov 2015 event, written Jan 2017 | Single MongoDB replica set; hardware size not stated. |
| Alert when API response time 95th percentile exceeds 80 ms | S9 | Jan 2017 | Discord's own alert threshold. |
| Per-server message volumes: under 1,000 a year (voice heavy); 100 thousand to 1 million a year (private text heavy); millions a year (large public) | S9 | Jan 2017 | Discord's characterisation of its own workload. |
| 12 Cassandra nodes, replication factor 3, nearly 1 TB compressed per node | S9 | Jan 2017 | Messages cluster only. |
| Tombstone lifespan lowered from 10 days to 2 days | S9 | Jan 2017 | Possible because repairs ran nightly on that cluster. |
| A top-four-or-five cut of scenarios for refinement | S5 | 2003 | QAW method guidance, "depending on the amount of time remaining". |

### 3.2 Derived arithmetic

- 99.99% minus 99.9% is 0.09 percentage points; 0.0009 × $1,000,000 = $900. This matches S2.
  `[derived]`
- 0.9999 × 0.9999 × 0.9999 = 0.99970, i.e. 99.97%. Matches S6. `[derived]`
- 10,000 clicks ÷ 500,000 queries = 2%. Matches S1. `[derived]`

---

## 4. Disagreements and open questions

1. **How much up front?** S1 says requirements keep emerging as designs iterate, and Lampson says
   the first version of anything new gets redone. S5 describes a facilitated workshop held "before
   the software architecture has been created". These are not contradictory (S5 still prioritises
   to four or five scenarios) but they differ in weight. The page should present "enough to rule
   designs out, written as assumptions" and not a complete specification. `[derived]`
2. **"Non-functional" versus "quality attribute".** S7 and the BBC talk (T1 in the talks file) say
   non-functional; S5 says quality attribute. I did not open a source that argues the naming
   point. The claim that the SEI authors consider "non-functional" a poor term is
   `[unverified: memory]` (B2).
3. **Is cost a requirement or a constraint?** Vogels calls cost a non-functional requirement (see
   the talks file). S1 and S3 treat cost and hardware as constraints. S2 uses cost to *choose* the
   availability target. The page can say all three without picking a taxonomy. `[derived]`
4. **Cost of fixing a requirement error late.** The widely repeated claim that a requirements
   error costs 10x to 100x more to fix after release is `[unverified: memory]` and is contested.
   No source for it was opened. Do not put a multiplier on the page. Ubl's unquantified "when
   making changes is still cheap" (S8) is the most that is supported.
5. **S6 status.** The AWS page read is flagged by AWS as historical reference. The current
   Framework whitepaper probably carries the same table; not checked. The fact checker should
   confirm the table against the current page before it is cited.
6. **S10 and S11 failed.** The Prime Video article (a cost and scaling limit that forced a
   redesign) could not be opened and must not be used. The "stop guessing capacity" principle is
   unverified.
7. **Dates from memory.** Publication years for S1 (2018) and S2 (2016) were not shown on the
   fetched pages.
8. **S8 is one engineer's account** of Google practice on his personal site; it is not an
   official Google statement.
9. **Compliance as a requirement.** The brief lists compliance among the constraints. Only S7
   (cross-cutting, not read that far) and Ubl's "cross-cutting concerns such as security, privacy"
   section heading (S8) touch it. No opened source shows compliance driving a specific design
   choice. A gap.

---

## 5. Further reading picks

1. **S1, SRE Workbook ch. 12, "Introducing Non-Abstract Large System Design".** About 5,000 words.
   The best free worked example of requirements stated first and a design checked against them at
   each step. Intermediate.
2. **S3, Dynamo paper, section 2 only.** About three pages. The clearest published example of
   requirements, assumptions and non-goals written before a design, with each later choice traced
   to them. Senior.
3. **S2, SRE book ch. 3, "Embracing Risk".** About 4,500 words. Why "as reliable as possible" is
   the wrong requirement, and the questions that find the right one. Beginner reachable.
4. **S8, Malte Ubl, "Design Docs at Google".** A short article (length not measured). Goals, non-goals and how short
   the write-up can be. Beginner reachable.
5. **S5, SEI Quality Attribute Workshops, sections 1 and 2.** The opening pages of a 38-page
   PDF. How to turn "fast" or "modifiable" into something testable. Senior.
6. **S9, "How Discord Stores Billions of Messages".** A short article (length not measured). A short real case that
   shows a requirement list, the choice it produced and the one thing the list missed. Beginner
   reachable.
