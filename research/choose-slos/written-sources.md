# Research notes: "What should you promise? Choosing targets for speed and uptime" (written sources)

Slug: `choose-slos`. Step 3 of the path. Format: decision. Researcher pass over written sources
(free official books, papers, first-party engineering articles, published contracts). Talks,
slides and incident reports are in `talks-and-incidents.md` in this folder. Date of access for
every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and converted to
plain text (`w3m`, `pdftotext`), and the text itself was read, not a summarising tool's digest.
Web search was used only to find addresses. Figures, charts and formula images were not seen;
where a formula is an image, only the surrounding prose was read. Nothing below is claimed as read
unless it was.

**Refusals.** ACM (both the Queue site and the CACM site) answered with a 403 error. In line with
`docs/sources.md` those two addresses are logged `could not access` and were not retried or
routed around. Two of the same works are also published at other official addresses by their
authors' employer or by an author (rows W6 and W7); those copies were read and the rows say so.
The orchestrator or owner should confirm that reading an author-hosted copy is acceptable under
the refusal rule; if not, W6 and W7 drop to `could not access` and the claims resting on them
need W1 to W3 alone (most survive; the fan-out numbers and the "extra nine" rule do not).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports no claim.
- `[derived]`: my own arithmetic or inference from verified passages.

Short quotations below are **for the fact checker, not for the page**. Each is under 25 words.

Already covered by `research/requirements-first/` and not repeated: the Dynamo 300 ms at 99.9%
example, the one-nine revenue example as used on that page, the yearly downtime table. This file
goes further into the same Embracing Risk chapter (now read whole) and adds the rest.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Site Reliability Engineering, ch. 4 "Service Level Objectives" | Chris Jones, John Wilkes, Niall Murphy with Cody Smith; ed. Betsy Beyer | page footer: copyright 2017 | https://sre.google/sre-book/service-level-objectives/ | 1 | full text read | Whole chapter including footnotes 16 to 18 and the Chubby sidebar. Figure 4-1 not seen, only its caption and the prose about it. |
| W2 | Site Reliability Engineering, ch. 3 "Embracing Risk" | Marc Alvidrez; error budget section by Mark Roth; eds. Kavita Guliani, Carmela Quinito | 2017 footer | https://sre.google/sre-book/embracing-risk/ | 1 | full text read | Whole chapter, including "Managing Risk", "Measuring Service Risk", both risk tolerance sections and "Motivation for Error Budgets". The two availability formulas are images and were not seen. (The requirements-first notes had this at partial read; this pass read all of it.) |
| W3 | The Site Reliability Workbook, ch. 2 "Implementing SLOs" | Steven Thurgood, David Ferguson with Alex Hidalgo and Betsy Beyer | 2018 (year from memory; not shown on page) | https://sre.google/workbook/implementing-slos/ | 1 | full text read | Whole chapter and footnotes 1 to 8. Figures 2-1 to 2-5 not seen. |
| W4 | The Site Reliability Workbook, ch. 5 "Alerting on SLOs" | Steven Thurgood with Jess Frame, Anthony Lenton, Carmela Quinito, Anton Tolchanov, Nejc Trdin | 2018 (from memory) | https://sre.google/workbook/alerting-on-slos/ | 1 | partial read | Read from the start through approach 5 (multiple burn rates), including Tables 5-1 to 5-7. Did not read approach 6 (multiwindow), low-traffic services, or "Alerting at Scale". Formula images not seen. |
| W5 | The Site Reliability Workbook, Appendix B "Example Error Budget Policy" | Steven Thurgood | policy dated 2018-02-19 on the page | https://sre.google/workbook/error-budget-policy/ | 1 | full text read | Whole appendix. |
| W6 | The Calculus of Service Availability | Ben Treynor, Mike Dahlin, Vivek Rau, Betsy Beyer | ACM Queue, March-April 2017 (stated in the PDF footer) | https://sre.google/static/pdf/calculus_of.pdf | 1 | partial read | Google's own hosted PDF of the Queue article, 19 pages. Read pages 1 to 9: introduction, the observations and implications, the worked 99.99% example, the levers, and the nested dependency clarification. Pages 10 to 19 (strategies for minimising dependencies) not read. Figures not seen. |
| W6a | same article at ACM Queue | as above | 2017 | https://queue.acm.org/detail.cfm?id=3096459 | 1 | could not access | HTTP 403. Not retried. |
| W7 | The Tail at Scale | Jeffrey Dean, Luiz André Barroso | CACM 56(2), February 2013 | https://www.barroso.org/publications/TheTailAtScale.pdf | 1 | partial read | Copy hosted on co-author Barroso's own site, 7 pages. Read the introduction, "Why Variability Exists", "Component-Level Variability Amplified By Scale" with Table 1, and the hedged requests passage. Two-column extraction interleaved text, so passages were located by search and read in context. The figure was not seen; its two marked values (0.63 and 0.18) appear in the prose. Remaining sections not read. |
| W7a | same paper at CACM | as above | 2013 | https://cacm.acm.org/research/the-tail-at-scale/ | 1 | could not access | HTTP 403. Not retried. The Google Research record page (https://research.google/pubs/the-tail-at-scale/) opened but holds only the abstract. |
| W8 | SRE book, Appendix A "Availability Table" | Google | 2017 footer | https://sre.google/sre-book/availability-table/ | 1 | full text read | Whole page: Table 1-1 and the two paragraphs around it. |
| W9 | The Site Reliability Workbook, ch. 3 "SLO Engineering Case Studies" | Evernote and Home Depot engineers (bylines not read) | 2018 (from memory) | https://sre.google/workbook/slo-engineering-case-studies/ | 1 | partial read | Read the introduction, most of the Evernote story (first SLO document, how measured, review cycle, the provider wall), and the Home Depot story from "The SLO Culture Project" through the VALET list. Did not read Home Depot's automation, results or "future" sections. First-party accounts written by the two companies, published by Google. |
| W10 | Instrumenting distributed systems for operational visibility (Amazon Builders' Library) | David Yanacek | 2019 (from memory; no date read on page) | https://aws.amazon.com/builders-library/instrumenting-distributed-systems-for-operational-visibility/ | 1 | partial read | Read the opening section on why Amazon watches high percentiles, and the bullets on emitting a 1 or 0 per request for an availability metric and logging dependency latency. The rest (logging practice) not read; it is out of scope. |
| W11 | Tail Latency Might Matter More Than You Think | Marc Brooker (AWS engineer, personal blog; "All opinions are my own") | 2021 (19 Apr, from the URL) | https://brooker.co.za/blog/2021/04/19/latency/ | 2 | full text read | Whole post. Charts not seen. |
| W12 | Frequency Trails: What the Mean Really Means | Brendan Gregg | 2014 (from memory; no date read) | https://www.brendangregg.com/FrequencyTrails/mean.html | 2 | partial read | Read the opening, "Summary Statistic", "Guessing" and the start of "Averages". Plots not seen. |
| W13 | Frequency Trails: Detecting Outliers | Brendan Gregg | 2013 or 2014 (from memory) | https://www.brendangregg.com/FrequencyTrails/outliers.html | 2 | partial read | Opening paragraphs only. No claim rests on it beyond what W12 restates. |
| W14 | Amazon Compute Service Level Agreement | AWS | page says "Last Updated: May 25, 2022" | https://aws.amazon.com/compute/sla/ | 1 | partial read | Read the two commitments, both credit tables, the six-minute note, the claim procedure headings, the "sole and exclusive" remedy sentence, and the definitions of uptime percentage and "Unavailable". Exclusions skimmed. |
| W15 | Amazon S3 Service Level Agreement | AWS | page says "Last Updated: November 28, 2023" | https://aws.amazon.com/s3/sla/ | 1 | partial read | Read the service commitment, both credit tables, the remedy sentence and the definitions of Error Rate and Monthly Uptime Percentage. |
| W16 | Compute Engine Service Level Agreement | Google Cloud | page shows "Previous versions (Last modified December 20, 2026)" | https://cloud.google.com/compute/sla | 1 | partial read | Read the SLO tables for both network tiers, the definitions of Downtime, Downtime Period, Financial Credit (multi-zone and load balancing rows) and Monthly Uptime Percentage, the request and maximum credit clauses. |
| W17 | Cloud Storage Service Level Agreement | Google Cloud | "Last modified December 20, 2026" | https://cloud.google.com/storage/sla | 1 | partial read | Read the SLO table, Error Rate, Financial Credit tables, Monthly Uptime Percentage, request and maximum credit clauses. Turbo replication terms skimmed. |
| W18 | SRE fundamentals: SLIs, SLAs and SLOs (Google Cloud blog) | Google Cloud (byline not read) | 20 July 2018 on page | https://cloud.google.com/blog/products/devops-sre/sre-fundamentals-slis-slas-and-slos | 1 | partial read | Read the SLA section. The page carries a note that an updated 2021 version exists; that version was not opened. |
| W19 | SRE book, ch. 6 "Monitoring Distributed Systems" | Rob Ewaschuk; ed. Betsy Beyer | 2017 footer | https://sre.google/sre-book/monitoring-distributed-systems/ | 1 | partial read | Only the latency paragraph of "The Four Golden Signals". |
| W20 | Challenges with Implementing SLOs | Danyel Fisher (Honeycomb) | page: updated 26 March 2020 | https://www.honeycomb.io/blog/challenges-with-implementing-slos | 1 | partial read | Read the opening, "Expressing SLOs", the burn-down passage and the closing lessons list. Middle sections on caching and UI not read. Screenshots not seen. |
| B1 | Implementing Service Level Objectives | Alex Hidalgo | O'Reilly, 2020 (from memory) | not fetched | 2 | model memory | Paid book. Not opened. Supports no claim. |
| B2 | Designing Data-Intensive Applications, ch. 1 on percentiles and SLAs | Martin Kleppmann | 2017 | https://dataintensive.net/ | 2 | model memory | Paid book. Not opened. Supports no claim. |
| B3 | Speed Matters (the [Bru09] reference in W1) | Jake Brutlag, Google | 2009 | not fetched | 1 | model memory | Cited by W1 for "latency drives users away". Not opened; the page should cite W1's wording, not this. |

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: W1 to W20 except the two
refused addresses (twenty rows, of which six are full text). Gate of three met.

---

## 2. Findings

### 2.1 What the thing is and why it exists (In plain words)

- Three terms, defined by W1. An indicator (SLI) is "a carefully defined quantitative measure of
  some aspect of the level of service". An objective (SLO) is a target value or range for an
  indicator. An agreement (SLA) is a contract with users that includes consequences for meeting or
  missing objectives. (W1, "Service Level Terminology") `[verified: read in source]`
- The test W1 gives for telling them apart: ask what happens if the objective is missed. No
  explicit consequence means it is an objective, not an agreement. Footnote 16 adds that most
  people who say "SLA" mean an objective, and that a real breach "might trigger a court case".
  (W1) `[verified: read in source]`
- Why bother writing a target at all: without a published one, users form their own beliefs about
  how the service behaves, which leads either to leaning on it too hard or to avoiding it. (W1,
  "Objectives") `[verified: read in source]`
- A target is the input to a control loop: measure, compare with the target, decide whether to
  act, act. Without the target "you wouldn't know whether (or when) to take action". (W1,
  "Control Measures") `[verified: read in source]`
- The workbook's framing of where the threshold sits: above the target almost all users should be
  happy; below it they start complaining or leaving. (W3, "Reliability Targets and Error Budgets")
  `[verified: read in source]`

### 2.2 Which few measurements to promise on (When to choose what, part 1)

- Pick few. W1: "a handful of representative indicators are enough"; too many dilutes attention,
  too few leaves behaviour unexamined. W3 recommends "five or fewer" indicator types. W1's test
  for whether a target earns its place: if quoting it never wins an argument about priorities, drop
  it. (W1 "What Do You and Your Users Care About?", "Choosing Targets"; W3 "A Worked Example")
  `[verified: read in source]`
- By kind of system (W1): user-facing serving systems care about availability, latency and
  throughput; storage about latency, availability and durability; pipelines about throughput and
  end-to-end latency; all should care about correctness. W3's Table 2-1 gives a parallel list:
  request-driven (availability, latency, quality), pipeline (freshness, correctness, coverage),
  storage (durability). `[verified: read in source]`
- Start from what users care about, not from what is easy to measure; working backward from the
  desired objective to the indicator tends to work better. (W1, "Objectives in Practice")
  `[verified: read in source]`
- Not everything measurable should carry a target. Home Depot chose targets for availability and
  latency of calls between services, and decided against one for infrastructure utilisation
  because users do not care about it as long as requests are served. (W9, "Our First Set of SLOs")
  `[verified: read in source]`
- You cannot set a target on something users control: incoming request rate is "essentially
  determined by the desires of your users". (W1) Home Depot debated this and set a volume target
  as expected peak capacity instead. (W9) `[verified: read in source]`
- Write user-facing targets around the tasks users do (search, add to cart, buy), called critical
  user journeys in W3, even though these map badly onto per-server metrics. (W3, "Modeling User
  Journeys") `[verified: read in source]`
- Where to measure changes the answer. W3 lists four places (application server logs, load
  balancer, black-box probes, client instrumentation) and notes server logs miss requests that
  never arrived. W1 gives the example of backend latency missing slowness caused by page
  JavaScript. Evernote's first measure was an outside prober hitting a status page every minute
  from two continents, with a second prober confirming before a node counts as down. (W3, W1, W9)
  `[verified: read in source]`

### 2.3 How to state a target (When to choose what, part 2)

- **Good events over total events.** W3 recommends every indicator be a ratio: good events
  divided by all events, giving 0% to 100%. The target is then a percentage and the error budget
  is 100% minus the target. Examples it gives include "successful HTTP requests / total HTTP
  requests" and calls that completed "in < 100 ms / total gRPC requests". (W3, "What to Measure")
  `[verified: read in source]`
- This makes latency a count, not a statistic: "the proportion of requests that were faster than
  some threshold" (W3 Table 2-1). W3 adds that it is "better to count the slow requests than to
  approximate them with a histogram" when the data allows. `[verified: read in source]`
- **What counts as good must be written down.** W3's example counts 5XX responses against the
  target and everything else as success. Home Depot tracked 4xx and 5xx but set targets on 5xx
  only, and required that errors never be reported inside a 2xx body. Honeycomb found its early
  "status code >= 400" indicator wrongly counted client mistakes. W18 advises excluding, for
  example, over-quota responses from contract accounting. (W3, W9, W20, W18)
  `[verified: read in source]`
- A slow error is not a fast success. W19 warns that failed requests can be very fast and distort
  latency figures, so failed-request latency should be tracked separately and not simply filtered
  out. (W19) `[verified: read in source]`
- **Why not averages.** W1: averaging latencies "obscures an important detail": most requests can
  be fast while a long tail is far slower. Its Figure 4-1 prose: a typical request about 50 ms
  while 5% are 20 times slower, with the average showing no change through the day. Latency data
  is skewed (nothing below 0 ms, a timeout caps the top), so mean and median need not be close.
  (W1, "Aggregation", "A Note on Statistical Fallacies") `[verified: read in source]`
- Gregg's survey supports the shape claim: of latency distributions from hundreds of production
  servers, "over 95% had six-sigma outliers, and at least 20% had multiple modes". Given only an
  average, all one can do is guess the distribution. (W12) `[verified: read in source]`
- **Which percentile.** W1: a high percentile such as the 99th or 99.9th shows a plausible worst
  case; the median shows the typical case. W1 reports that user studies found people prefer a
  slightly slower system to one with high variance, which is why some teams watch only high
  percentiles. Amazon states it focuses on the 99.9th and 99.99th because one slow request in
  1,000 or 10,000 "is still a poor experience", and that fixing the high percentile tends to
  improve the median while the reverse happens less often. (W1; W10) `[verified: read in source]`
- **More than one threshold.** W3: if 90% of requests return in 100 ms and the other 10% take 10
  seconds, many users are unhappy; state two grades, for example 90% under 100 ms and 99% under
  400 ms. W1 gives a three-step version (90% under 1 ms, 99% under 10 ms, 99.9% under 100 ms).
  Home Depot required at least a 90th percentile target, with 95th or 99th preferred for
  user-facing services. (W3, W1, W9) `[verified: read in source]`
- **Different classes, different targets.** W1 separates throughput clients from latency clients;
  W3 buckets by customer tier (premium 99.99%, free 99.9% in its example table) and by expected
  responsiveness (interactive: 90% in 100 ms; a file download: 90% start within 5 s). (W1, W3)
  `[verified: read in source]`
- **The window.** W3 compares rolling windows (closer to how users remember an outage) with
  calendar windows (closer to planning), recommends a whole number of weeks so every window holds
  the same number of weekends, and names four weeks rolling as "a good general-purpose interval",
  with weekly summaries and quarterly reports. W2 describes quarterly targets tracked weekly or
  daily. Evernote deliberately chose a calendar month to organise its reviews. Contracts use the
  calendar month or billing cycle (W14 to W17). (W3 "Choosing an Appropriate Time Window"; W2; W9)
  `[verified: read in source]`
- **State the conditions.** W1: a target should say how it is measured and where it applies, as in
  "99% (averaged over 1 minute) of Get RPC calls will complete in less than 100 ms (measured
  across all the backend servers)". W1 suggests standard templates so each target need not repeat
  them. `[verified: read in source]`
- A complete statement therefore has: the event, what makes it good, the share, the window, and
  where it is measured. `[derived]` from W1 and W3. (The Fong-Jones talk in the other file states
  the same three-part shape.)

### 2.4 How high to set availability

- **Not 100%.** Four reasons in W3: components fail together sometimes; the chain between you and
  the user is less reliable than you; a service that may never fail may never change; and a 100%
  target leaves time only to react. W2: "100% is probably never the right reliability target".
  W6 names the exceptions it has in mind: antilock brake controllers and pacemakers.
  `[verified: read in source]`
- **Users cannot notice past a point.** W2: a user on a 99% reliable phone "cannot tell the
  difference between 99.99% and 99.999%". W6 lists the systems in the path (laptop, home WiFi,
  ISP, power grid). W2 reports Google measured the "typical background error rate for ISPs as
  falling between 0.01% and 1%" and suggests errors driven below that rate fall within the noise
  of the user's own connection. (W2 "Cost"; W6 p. 2) `[verified: read in source]` No date or
  method is given for the ISP figure; it is at least as old as the book (2016 or 2017).
- **Each nine costs more than the last.** W2: cost does not rise linearly; "an incremental
  improvement in reliability may cost 100x more than the previous increment". W3: each extra nine
  costs more "but the marginal utility to your customers steadily approaches zero". The 100x is
  stated as "may", with no measurement behind it in the text. `[verified: read in source]`
- **A target is a ceiling as well as a floor.** W2: "we view the availability target as both a
  minimum and a maximum"; beating a 99.99% target by much wastes the chance to ship or cut cost.
  `[verified: read in source]`
- **Questions that locate the target** (W2, "Target level of availability"): what users expect;
  whether the service ties to revenue; paid or free; what competitors offer; consumers or
  enterprises. W2 contrasts Google's enterprise suite (external quarterly target of 99.9%, a
  stronger internal one, and a contract with penalties) with YouTube in 2006, given a lower target
  because fast feature work mattered more. `[verified: read in source]`
- **Planned downtime can be a legitimate choice.** W2's example: an advertiser-facing frontend
  used in business hours, where scheduled maintenance windows were accepted and counted as
  planned. Counter-example from W9: Evernote decided maintenance windows must count against its
  target because most of its users would not know about them. `[verified: read in source]`
- **Dependencies cap you.** W6, Implication 1: "A service cannot be more available than the
  intersection of all its critical dependencies." Google's internal rule of thumb is that each
  critical dependency should offer one more nine than the service ("rule of the extra 9"). If a
  dependency lacks the nines, add mitigation (W6 lists a cache, failing open, graceful
  degradation) or lower the published figure, which W6 says is "often" the correct choice.
  (W6 pp. 4 to 5) `[verified: read in source]`
- W6 corrects a misreading: the extra nine does not compound with depth. With N unique critical
  dependencies each contributes 1/N of the dependency share of unavailability, wherever it sits in
  the tree, and each is counted once. It says typical services have "about 5 to 10" critical
  dependencies. (W6 pp. 7 to 9) `[verified: read in source]`
- **Repair speed caps you too.** W6, Implication 2: three complete outages a year of 20 minutes
  each total 60 minutes, which already exceeds the 53 minutes a year that 99.99% allows.
  `[verified: read in source]`
- **Redundancy arithmetic is optimistic.** W3: two zones at 99.9% each do not really give
  99.9999%, because the copies share dependencies, failure domains and control planes; unless
  those are enumerated "any such calculations will be deceptive". (W3, "Modeling Dependencies")
  `[verified: read in source]`
- **Starting value.** W1 says do not pick a target from current performance; W3 softens this:
  current performance is a fair starting point if nothing else is known and the target will be
  revised, rounding measured values down. W1: start loose and tighten, since a strict target that
  must later be relaxed is worse. (W1 "Choosing Targets"; W3) `[verified: read in source]`
- For what Google itself aims at: W6 says most Google services aim for 99.99% for users, some
  commit to less by contract while holding 99.99% internally, and some global cloud services
  target 99.999% internally. This is one very large operator in 2017, not a general
  recommendation. (W6 pp. 2 to 3) `[verified: read in source]`

### 2.5 Error budgets and what to do when one is spent

- Definition: the budget is 100% minus the target, expressed as allowed bad events in the window.
  (W3; W5 "An error budget is 1 minus the SLO") `[verified: read in source]`
- Purpose: an agreed, measured number that settles how much risk to take, replacing negotiation
  between those who want to ship and those who want stability. While budget remains, releases
  proceed; when it is spent, they slow or stop and effort moves to reliability. (W2, "Motivation
  for Error Budgets", "Benefits") `[verified: read in source]`
- W2 notes on/off is the crude form; slowing releases or rolling back as the budget nears zero is
  subtler. It also states the mechanism depends on someone having authority to stop launches.
  `[verified: read in source]`
- Outside causes still spend the budget: a network outage or datacentre failure counts. (W2)
  W3 describes "two schools of thought" on whether to freeze when another team's dependency caused
  the miss, and says freezing regardless "will make your users happier". W5's example policy takes
  a middle line: halt releases either way, but reliability work is mandatory only when the
  service's own bug or process caused it. `[verified: read in source]`
- A written policy is the test of whether the target is real. W3 lists preconditions: the target
  is approved by stakeholders, those who must meet it agree it is achievable, and the organisation
  has committed to act on the budget; otherwise compliance is "simply another KPI". Typical
  actions it lists: reliability bugs get top priority; the team works only on reliability until
  back within target; a production freeze. (W3, "Establishing an Error Budget Policy")
  `[verified: read in source]`
- W5's concrete policy: budget exceeded over the preceding four weeks means all changes halt
  except top-priority and security fixes; a single incident consuming more than 20% of the
  four-week budget requires a postmortem; disputes escalate to a named executive. It states the
  policy is not a punishment. `[verified: read in source]`
- If the team cannot ship because the target is too tight, loosening the target is a legitimate
  outcome. (W2, final paragraph of "Benefits"; W3 Table 2-5 "Missed / Low toil / High
  satisfaction: Loosen SLO") `[verified: read in source]`
- An aspirational target can be tracked beside the enforced one when the product cannot yet meet
  what users need, so the team is not in a permanent emergency. (W3) `[verified: read in source]`
- The budget also ranks work: W3's example compares a bad release (13% of budget) with a database
  server failure (65%) and concludes from their frequencies that release safety deserves the
  investment. `[verified: read in source]`
- Limit of the idea, from W3 footnote 8: the budget treats one four-hour outage, four one-hour
  outages and a constant 0.5% error rate as equal, though users would not. `[verified: read in source]`
- Alerting follows from the budget: page on the rate at which budget is being burned, not on the
  raw error rate. W4's suggested starting points: page at 2% of the budget consumed in one hour or
  5% in six hours; open a ticket at 10% in three days. (W4, Table 5-6) `[verified: read in source]`
  Full treatment belongs to a later page; one sentence is enough here.

### 2.6 Internal objective versus contractual agreement

- The contract's figure is normally looser than the internal one. W1 ("Keep a safety margin");
  W2 (external 99.9% backed by a stronger internal target); W6 (contract lower, 99.99% internal);
  W18 gives a numeric illustration, 99.9% in the contract against 99.95% internally.
  `[verified: read in source]`
- Why: users become unhappy "well before a contract violation occurs" (W6 p. 3), and a public
  promise is hard to withdraw; W1 advises being conservative in what is advertised.
  `[verified: read in source]`
- A contract is set by business and legal staff; engineering's part is to say how likely and how
  hard the objective is to meet and to make sure there is an objective way to measure it. (W1,
  "Agreements in Practice") `[verified: read in source]`
- A service can have objectives and no contract: Google Search has no public agreement, yet
  missing its objectives still costs reputation and revenue. (W1) `[verified: read in source]`
- What real contracts look like, read 2026-12-24 (figures in section 3): a stated monthly uptime
  percentage; a precise definition of what counts as down; a tiered credit against the bill; the
  credit as the only remedy; the customer must claim it. `[verified: read in source]` (W14 to W17)
- The definitions matter more than the headline. AWS counts an instance as unavailable only when
  it "has no external connectivity", and a region only when all of a customer's instances across
  two or more zones lose connectivity at once (W14). Google counts only downtime periods of one or
  more consecutive minutes; shorter or intermittent loss "will not count" (W16). Storage contracts
  on both clouds define uptime as 100% minus the average of error rates over five-minute
  intervals (W15, W17), and AWS treats an interval with no requests as 0% errors (W15).
  `[verified: read in source]`
- The remedy is a credit, not compensation for the customer's loss: both EC2 and S3 pages call
  service credits the "sole and exclusive" remedy; Google's pages say the SLA states the
  customer's "sole and exclusive remedy". Google caps Cloud Storage credits at 50% of the month's
  bill for that service. (W14 to W17) `[verified: read in source]`
- Design consequence `[derived]`: a provider's contract figure tells you when you get money back.
  It is not a measurement of what the provider delivers and not a figure to multiply into your own
  target without thought. Evernote makes the related point that a provider's global figure can be
  green while one customer's region is not. (W9, "Breaking Down the SLO Wall")
  `[verified: read in source]` for the Evernote statement.

### 2.7 What it costs (trade-offs of having targets at all)

- Redundant capacity and opportunity cost are the two costs of reliability W2 names.
  `[verified: read in source]`
- A looser latency target buys cheaper provisioning: W2's AdSense example, where ads may be served
  "hundreds of milliseconds slower" than search ads, allowed serving from fewer locations. W2 also
  says throughput-tuned Bigtable clusters may cost "as little as 10–50%" of low-latency ones
  ("perhaps", no measurement given). `[verified: read in source]`
- Measurement has its own cost and its own reliability needs: client-side telemetry needs code
  changes and a recording service. (W3, "SLI implementation") `[verified: read in source]`
- Agreement takes effort: product, developers and operators must each sign up to the target and
  the policy. (W3, "Getting Stakeholder Agreement") `[verified: read in source]`
- A target needs traffic to mean anything. Honeycomb's lesson: a budget that two or three failures
  can exhaust is better served by an ordinary alert; a 99.9% target needs "a few tens of thousands
  of events a day". (W20) W3 notes per-customer figures swing wildly for low-volume customers.
  `[verified: read in source]`

### 2.8 How it fails (see also incidents in the other file)

- **Over-delivery creates dependence.** Chubby, Google's lock service, failed so rarely that other
  teams built on it as if it never would, and its rare failures then caused user-visible outages.
  The fix: if a quarter passes without enough real failure, the team takes it down deliberately so
  it "meets, but does not significantly exceed" its target. (W1 sidebar, written by Marc Alvidrez)
  `[verified: read in source]`
- **A target with no teeth.** W3 names "an SLO without teeth": a number exists but nobody uses it
  to decide anything. Defence: the written, approved policy. `[verified: read in source]`
- **A target copied from current performance** can lock the team into "heroic efforts". (W1)
  `[verified: read in source]`
- **A target tighter than a dependency can bear.** Home Depot before its programme: a team
  building a "three and a half 9s" service could not find out whether a hard dependency offered
  four. (W9) W6's rule and corollary are the defence. `[verified: read in source]`
- **The indicator does not match user pain.** W3: outages or ticket spikes with no dip in the
  indicator, or dips with no user effect, mean poor coverage; check that budget loss correlates
  with tickets and known incidents. `[verified: read in source]`
- **Averages and tails hide slowness** (2.3 above). `[verified: read in source]`
- **Fan-out turns a rare slow call into a common slow page.** W7: with servers whose 99th
  percentile is one second, a request that needs 100 of them in parallel is slower than one second
  63% of the time. So a per-service target cannot simply be copied from the user-facing one.
  W11 makes the same point by simulation for parallel calls and serial chains.
  `[verified: read in source]`
- **A relaxed target tested by experiment can mislead.** W3: slowing pages by 50 ms and seeing no
  lost sales may only mean users have no alternative yet. `[verified: read in source]`

### 2.9 Going deeper (what seniors argue about)

- Mean or percentile. Brooker, an AWS engineer, argues tails matter more than they look, then
  still says: "if you're going to measure just one thing, make it the mean. However, you probably
  want to measure more than one thing." (W11) Gregg and W1 argue the mean hides what matters.
  Tene (slides, other file) argues even percentiles are routinely mis-measured.
  `[verified: read in source]`
- Trimmed means, which cut the slow end off, are gaining use and can hide exactly the effect that
  fan-out makes dominant. (W11) `[verified: read in source]`
- Request-based or time-based availability. W2 explains Google prefers request success rate
  because a global service is rarely wholly down; W8 says the aggregate measure is more useful for
  partially available services and for load that varies by hour. Contracts for compute still use
  minutes (W14, W16); contracts for storage use request error rates (W15, W17).
  `[verified: read in source]`
- Whether to freeze on a dependency's outage (2.5). `[verified: read in source]`
- Whether to deliberately fail a service that is doing too well (2.8, Chubby), or throttle, or
  avoid being faster under light load (W1 "Don't overachieve"). `[verified: read in source]`
- Per-customer targets: W3 allows tracking how many customers are within target; Honeycomb advises
  against per-customer targets and for targets on paths through the system. (W3, W20)
  `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers (all read 2026-12-24)

| Number | Source | Conditions |
|---|---|---|
| 99.99% over a year allows 52.56 minutes down | W2 "Time-based availability"; W8 gives 52.6 | 365-day year, no planned downtime |
| 2.5M requests a day at 99.99% allows 250 errors that day | W2 | worked example |
| 3 million requests in four weeks at 99.9%: 3,000 errors allowed; one outage of 1,500 errors is 50% of budget | W3 | worked example |
| 3,663,253 requests, 3,557,865 successful (97.123%); proposed 97% target allows 109,897 failures in four weeks | W3 Tables 2-3, 2-4 | worked example, invented service |
| 14,066 errors is 13% of that budget; 72,000 errors is 65% | W3 | same example |
| Typical ISP background error rate between 0.01% and 1% | W2 "Cost" | Google's own measurement, no date or method given |
| One nine more: 99.9% to 99.99% on $1M revenue is worth $900 | W2 | worked example; already used on requirements-first |
| A reliability increment "may cost 100x more than the previous" | W2 | assertion, not a measurement |
| Rule of thumb: dependencies one nine above the service | W6 p. 4 | Google internal practice, 2017 |
| 99.99% target; five dependencies at 99.999% use 26 of the 53 yearly minutes, leaving 27; with four expected outages weighted 1.6, that leaves 17 minutes each to detect and fix (2 to detect, 5 to start, 10 to mitigate) | W6 pp. 5 to 7 | worked example |
| Typical services have about 5 to 10 critical dependencies | W6 p. 9 | authors' statement |
| Most Google services aim at 99.99%; some global cloud services at 99.999% internally | W6 pp. 2 to 3 | 2017 |
| 10 ms typical, 99th percentile 1 s; fan-out to 100 servers: 63% of requests exceed 1 s. One in 10,000 slow, 2,000 servers: almost one in five | W7 | idealised model in the paper |
| Real Google service, measured at root: one random leaf finishes 1 ms (50th), 5 ms (95th), 10 ms (99th); all leaves finish 40 ms, 87 ms, 140 ms; 95% of leaves finish 12 ms, 32 ms, 70 ms | W7 Table 1 | one unnamed service, by 2013; the table text was extracted, layout not seen |
| "over 95% had six-sigma outliers, and at least 20% had multiple modes" | W12 | hundreds of production servers, Gregg's own survey |
| Paging at 2% of budget in 1 hour (burn rate 14.4) or 5% in 6 hours (burn rate 6); ticket at 10% in 3 days (burn rate 1) | W4 Table 5-6 | 30-day window, "reasonable starting numbers" |
| At a 99.9% target over 30 days, a 100% error rate exhausts the budget in 43 minutes | W4 Table 5-4 | |
| Changes are "roughly 70% of our outages" | W5 "Background" | Google, boilerplate in an example policy |
| Evernote first target: 99.95% uptime over a calendar month, probed every minute | W9 | about 2017 to 2018 |
| Home Depot: 90th percentile minimum, 95th or 99th preferred for user-facing | W9 | |
| Honeycomb: a 99.9% target needs a few tens of thousands of events a day | W20 | rule of thumb, 2020 |

### 3.2 Contract figures, exact as read on 2026-12-24

**AWS, Amazon Compute SLA** (page "Last Updated: May 25, 2022"), W14:

| Commitment | Uptime in a monthly billing cycle | Credit |
|---|---|---|
| Region-level (instances across two or more zones) | at least 99.99% | below 99.99% down to 99.0%: 10%; below 99.0% down to 95.0%: 30%; below 95.0%: 100% |
| Instance-level (single instance) | at least 99.5% | below 99.5% down to 99.0%: 10%; below 99.0% down to 95.0%: 30%; below 95.0%: 100% |

Also on the page: no charge for a single instance unavailable for more than six minutes of a clock
hour. Wording is "commercially reasonable efforts".

**AWS, Amazon S3 SLA** (page "Last Updated: November 28, 2023"), W15:

| Storage classes | Credit tiers by monthly uptime |
|---|---|
| S3 Standard, Express One Zone, Glacier Flexible Retrieval, Glacier Deep Archive and others not listed | below 99.9% down to 99.0%: 10%; below 99.0% down to 95.0%: 25%; below 95.0%: 100% |
| Intelligent-Tiering, Standard-IA, One Zone-IA, Glacier Instant Retrieval | below 99.0% down to 98.0%: 10%; below 98.0% down to 95.0%: 25%; below 95.0%: 100% |

**Google Cloud, Compute Engine SLA** (page "Last modified December 20, 2026"), W16:

| Covered service | Premium network tier | Standard network tier |
|---|---|---|
| Instances in multiple zones | >= 99.99% | >= 99.9% |
| Single instance, memory-optimised family | >= 99.95% | not listed |
| Single instance, all other families | >= 99.9% | not listed |
| Load balancing | >= 99.99% | >= 99.9% |

Credits for multi-zone and load balancing: 99.00% to below the target: 10%; 95.00% to below
99.00%: 25%; below 95.00%: 100%. Claim within 60 days with log files. Calendar month.

**Google Cloud, Cloud Storage SLA** (page "Last modified December 20, 2026"), W17: Standard class
in a multi-region or dual-region: >= 99.95%. Standard class in a region, or Nearline, Coldline or
Archive in a multi-region or dual-region: >= 99.9%. Nearline, Coldline or Archive in a region:
>= 99.0%. Credits for the first tier: 99.0% to below 99.95%: 10%; 95.0% to below 99.0%: 25%
; below 95.0%: 50%. Maximum credit 50% of the month's
bill for the service. Claim within 30 days.

These pages change. The page must print the date read. Older sources show the drift: W1 calls the
Compute Engine target "three and a half nines", 99.95%, and W9 repeats 99.95%; the page now shows
99.99% for multiple zones.

### 3.3 Derived arithmetic `[derived]`

Allowed downtime = (1 minus target) x window. Minutes: year 525,600 (365 days); 30 days 43,200;
28 days 40,320; week 10,080.

| Target | Per 365-day year | Per 30 days | Per 28 days | Per week |
|---|---|---|---|---|
| 99% | 3.65 days | 7.2 hours | 6.72 hours | 1.68 hours |
| 99.5% | 1.83 days | 3.6 hours | 3.36 hours | 50.4 minutes |
| 99.9% | 8.76 hours | 43.2 minutes | 40.3 minutes | 10.1 minutes |
| 99.95% | 4.38 hours | 21.6 minutes | 20.2 minutes | 5.04 minutes |
| 99.99% | 52.6 minutes | 4.32 minutes | 4.03 minutes | 60.5 seconds |
| 99.999% | 5.26 minutes | 25.9 seconds | 24.2 seconds | 6.05 seconds |

The year, 30-day ("per month") and week columns agree with W8's table; the 28-day column is mine.

- Each extra nine divides the allowance by ten. `[derived]`
- What a nine allows in practice: at 99.9% over 30 days, 43 minutes covers one incident where a
  person is paged, wakes and fixes it. At 99.99%, 4.3 minutes does not cover a human response at
  all: W6 budgets 2 minutes to detect plus 5 for a person to start. So four nines over a month
  requires automatic recovery or outages that hit only part of the traffic. `[derived]` from W6's
  figures; the conclusion is mine.
- In requests: at 1,000,000 requests in the window, 99.9% allows 1,000 bad and 99.99% allows 100.
  (W5 gives the first.) `[derived]`
- Burn rate check: 2% of a 30-day budget in 1 hour is 0.02 x 720 = 14.4; 5% in 6 hours is
  0.05 x 720 / 6 = 6; 10% in 72 hours is 1. Agrees with W4. `[derived]`
- Fan-out check: 1 minus 0.99^100 = 0.634; 1 minus 0.9999^2000 = 0.181. Agrees with W7. `[derived]`
- Dependencies in series: five at 99.99%, independent: 0.9999^5 = 99.95%. Five at 99.999%:
  99.995%, which spends half of a 99.99% budget, matching W6's 26 of 53 minutes. `[derived]`
- Contract arithmetic: 99.99% of a 30-day month is 4.32 minutes; 99.5% (single EC2 instance) is
  3.6 hours; 99.9% is 43.2 minutes. `[derived]`
- Honeycomb's rule: at 99.9%, 30,000 events a day allow 30 bad ones a day, "dozens". `[derived]`

---

## 4. Disagreements and open questions

- **Base the first target on current performance?** W1 says no; W3 says it is acceptable as a
  start with iteration. The page should give W3's softer rule and W1's warning.
- **Mean versus percentile** (2.9). Brooker's position is a minority one among these sources but
  comes from a senior practitioner; keep it in "Going deeper".
- **Rolling or calendar window.** W3 prefers four weeks rolling; Evernote and all four contracts
  use the calendar month. Not a contradiction: operating versus billing.
- **Freeze on someone else's outage?** W3 presents both views; W5 takes a middle position.
- **Maintenance windows:** counted (Evernote) or excluded (Google's old ads frontend). Depends on
  whether users know about them.
- **"User studies have shown" people prefer slower to more variable** (W1): the studies are not
  named in the text. Usable only as "the SRE book reports".
- **The 100x cost per increment** (W2) is illustrative, not measured.
- **ISP error rate 0.01% to 1%**: old, undated, no method. Use with that label or leave out.
- **Coordinated omission and how percentiles are computed** (histograms, averaging percentiles
  across hosts): only the Tene slides cover it (other file). W3 touches it in one sentence.
  Probably one sentence in "Going deeper", since measurement mechanics belong to a later page.
- Not verified: publication years of the two Google books (footer says copyright 2017 for the
  online SRE book; workbook year from memory); bylines of the two W9 case studies and of W18;
  dates of the Gregg pages and of W10.
- The single-instance credit rows of W16 were not fully read.

## 5. Further reading picks

1. SRE Workbook ch. 2, "Implementing SLOs" (W3). About 7,000 words, perhaps 35 minutes. The most
   practical single text: the ratio form, the window, the policy, a worked example.
2. SRE book ch. 4, "Service Level Objectives" (W1). About 4,000 words, 20 minutes. Definitions and
   the Chubby story.
3. SRE book ch. 3, "Embracing Risk" (W2). About 4,500 words, 22 minutes. Why not 100%, and where
   error budgets come from.
4. "The Calculus of Service Availability" (W6). 19 short pages. The dependency arithmetic and the
   17-minute response budget. Only the first nine pages were read here.
5. "The Tail at Scale" (W7). 7 pages. Why a rare slow call becomes a common slow page. Senior.
6. A real contract, for example the Amazon Compute SLA (W14). 5 minutes. Read the definitions,
   not the headline.

## 6. Could not source

- The ACM Queue and CACM pages themselves (403 on both). Author-hosted or employer-hosted copies
  were read instead; see the note at the top.
- Any measured figure for what an extra nine costs in money or engineering time. Only W2's
  illustrative "may cost 100x" and its $900 worked example exist in what was read.
- The user studies W1 refers to on variance versus speed, and the "Speed Matters" study it cites.
- A current, dated measurement of the background unreliability of home or mobile networks.
- Hidalgo's *Implementing Service Level Objectives* and Kleppmann's chapter on percentiles: paid,
  not opened, `model memory` only.
- A Builders' Library article specifically on choosing availability targets or on percentiles as
  a topic of its own. Only the short passage in W10 was found.
- A first-party account of a company paying out under its contract after a named outage.
- The current Google "SRE fundamentals 2021" update of W18 was not opened.
