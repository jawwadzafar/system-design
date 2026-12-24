# Research notes: "How do you get from a blank page to a design?" (written sources)

Slug: `design-method`. Path step 6. Format: foundation. Researcher pass over written sources
(free official books, a technical report, first-party engineering articles, official process
documents). Talks, slides, transcripts and first-party accounts of trouble are in
`talks-and-incidents.md` in this folder. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and converted to
plain text (`w3m`, `pdftotext`); the text itself was read, not a summarising tool's digest. A web
search tool was used only to find addresses; nothing below rests on a search digest unless the
row says `secondary summary`. Figures and diagrams were not seen. Most sources were read in part:
the row says which part. Where a request failed or a page no longer served the article, the
source is logged `could not access` and nothing was tried to get round it.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source. Supports no claim.
- `[derived]`: my own inference from verified passages.

Short quotations below are **for the fact checker to match against the source, not for the page**.
Each is under 25 words.

Not repeated here (already researched for earlier steps, see those folders): how to gather
requirements (`requirements-first`), the estimation arithmetic itself (`estimate-load`), choosing
targets (`choose-slos`), reversibility (`reversible-or-not`), and what a design document and an
ADR are (`what-is-system-design`, rows W6 to W8 there: Software Engineering at Google ch. 10,
Ubl's "Design Docs at Google", Nygard's ADR post). This page needs the *sequence* that ties them
together and the argument for iterating from a simple design.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | The Site Reliability Workbook, ch. 12 "Introducing Non-Abstract Large System Design" | Salim Virji, James Youngman, Henry Robertson, Stephen Thorne, Dave Rensin, Zoltan Egyed, with Richard Bondi (as printed on the page) | 2018 (book year from memory; not on the page) | https://sre.google/workbook/non-abstract-design/ | 1 | full text read | The whole chapter text, opening to "Conclusion". The four figures were not seen (captions only). Earlier steps logged this chapter as a partial read for its requirements; this pass read all of it for the method. |
| W2 | "Non-Abstract Large Scale Design Workbook" (companion handout to Google's SRE Classroom "Distributed PubSub" workshop; the PDF's own title says "Scale", the chapter says "System") | Google SRE (no author named in the PDF) | undated in the PDF | https://static.googleusercontent.com/media/sre.google/en//static/pdf/nalsd-workbook-a4.pdf (linked from https://sre.google/classroom/distributed-pubsub/) | 1 | full text read | All 7 pages of text. |
| W3 | SRE Classroom: Distributed PubSub (workshop landing page) | Google SRE | undated | https://sre.google/classroom/distributed-pubsub/ | 1 | partial read | The description of the workshop's goals and structure and the list of materials. |
| W4 | Site Reliability Engineering, ch. 9 "Simplicity" (chapter number from memory) | Max Luebbe (from memory), ed. Tim Harvey (from memory) | 2016 (from memory) | https://sre.google/sre-book/simplicity/ | 1 | partial read | From the opening to the start of "Modularity": "System Stability Versus Agility", "The Virtue of Boring", "I Won't Give Up My Code!", "The Negative Lines of Code Metric", "Minimal APIs". Not read: the rest of "Modularity", "Release Simplicity", "A Simple Conclusion". |
| W5 | Site Reliability Engineering, ch. 27 "Reliable Product Launches at Scale" (chapter number from memory) | Rhandeev Singh, Sebastian Kirsch with Vivek Rau (from memory), ed. Betsy Beyer (from memory) | 2016 (from memory) | https://sre.google/sre-book/reliable-product-launches/ | 1 | partial read | "The Launch Checklist" and, under "Developing a Launch Checklist", the themes "Architecture and Dependencies", "Integration" and "Capacity Planning". Not read: the remaining themes, the history sections, the NORAD case. |
| W6 | No Silver Bullet: Essence and Accidents of Software Engineering, technical report TR86-020 | Frederick P. Brooks, Jr. | September 1986 (as logged by `what-is-system-design`; date not re-read) | https://www.cs.unc.edu/techreports/86-020.pdf | 1 | partial read | Sections 5.2 "Requirements Refinement and Rapid Prototyping" and 5.3 "Incremental Development - Grow, not Build, Software", in full, from the copy hosted by the author's university department. The scan's text layer has small OCR slips ("tum" for "turn"). Not read this pass: sections 1 to 5.1 and 5.4. |
| W7 | Working Backwards | Werner Vogels (Amazon CTO) | 1 Nov 2006 | https://www.allthingsdistributed.com/2006/11/working_backwards.html | 1 | full text read | The whole post (the page states 579 words). |
| W8 | An insider look at Amazon's culture and processes (excerpt from *Working Backwards* by Colin Bryar and Bill Carr, republished by Amazon) | Amazon Staff; excerpt by Colin Bryar and Bill Carr | page dated 9 Feb 2021; book copyright 2021 | https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes | 1 for what Amazon chose to publish; the book itself is tier 2 | full text read (of the excerpt page) | The whole excerpt as published by Amazon: "Working Backwards", "The Features and Benefits of the PR/FAQ", "Go Ahead?". The book was not opened. |
| W9 | Rust RFCs: README of the `rust-lang/rfcs` repository | The Rust project | living document, read as of the access date | https://github.com/rust-lang/rfcs (raw README) | 1 | partial read | Opening, "When you need to follow this process", "Before creating an RFC", "What the process is", "The RFC life-cycle", start of "Reviewing RFCs". Not read: implementing, postponement, licence sections. |
| W10 | Rust RFC template, `0000-template.md` | The Rust project | living document | https://github.com/rust-lang/rfcs/blob/master/0000-template.md | 1 | partial read | All section headings and the bullet prompts under them (read by filtering to headings and list lines); the connecting prose paragraphs were not read. |
| W11 | RFD 1: Requests for Discussion | Oxide Computer Company (authors not captured from the page) | undated in what I read | https://rfd.shared.oxide.computer/rfd/0001 | 1 | partial read | The opening rationale, "RFD Metadata and State" with the six states and their definitions, and the start of the workflow steps. Not read: tooling details, the remainder of the workflow. |
| W12 | The Power of "Yes, if": Iterating on our RFC Process | Tanya Reilly (Squarespace) | 11 Sep 2019 (day and month on the page; year from the URL) | https://engineering.squarespace.com/blog/2019/the-power-of-yes-if | 1 | partial read | Opening, the list of problems, "Opinionated RFC template", most of "Architecture Review". Read by keyword-filtered lines plus the template passage in full; "Infrastructure Council" only in part. |
| W13 | arc42 "Method" page | arc42 (Gernot Starke, Peter Hruschka) | page footer 2003 to 2026 | https://arc42.org/method | 2 | partial read | The introduction, the description of the six-activity figure (as its text alternative), and "Two principles run through everything". Not read: the six activity descriptions in detail. |
| W14 | arc42 overview (the twelve template sections) | arc42 | as above | https://arc42.org/overview | 2 | full text read | The whole page (a list of the twelve sections with one line each). |
| W15 | C4 model FAQ | Simon Brown | undated | https://c4model.com/faq | 2 | partial read | Only the entry "Does the C4 model imply a design process or team structure?" and the entry on UML. The home page (https://c4model.com/) was also read in full; it is a five-line summary. |
| W16 | Herding elephants: Lessons learned from sharding Postgres at Notion | Garrett Fidalgo (Notion) | 6 Oct 2021 | https://www.notion.com/blog/sharding-postgres-at-notion | 1 | partial read | "Deciding when to shard", the start of the design section, "Difficult lessons learned" (first two bullets), footnote 1. Read by keyword-filtered lines and those passages; the migration mechanics were only skimmed. |
| W17 | How Figma's databases team lived to tell the scale | Figma (author name not captured) | 14 Mar 2024 | https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/ | 1 | partial read | The introduction, "Scaffolding for scale" passages on limits and runway, the goals list, the passages on de-risking and incremental rollout, the closing. Read by keyword-filtered lines; the query-engine internals were not read. |
| W18 | Goodbye Microservices: From 100s of problem children to 1 superstar | Alexandra Noonan (Segment, now Twilio Segment) | 10 Jul 2018 | https://segment.com/blog/goodbye-microservices/ | 1 | partial read | The opening, the description of the first simple design, the points where the direction reversed, "Trade Offs", the conclusion. Read by keyword-filtered lines. The page now carries an AI-generated summary box, which was ignored. |
| W19 | Stack Overflow: The Architecture - 2016 Edition | Nick Craver (Stack Overflow) | 17 Feb 2016 | https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/ | 1 | partial read | The day-of-statistics list and the top-level hardware list. Not read: the tier-by-tier walk-through beyond a skim. |
| W20 | John Gall, *Systemantics* (1975; later editions *The Systems Bible*): "Gall's law" | John Gall | 1975 | Wikipedia articles read instead: https://en.wikipedia.org/wiki/John_Gall_(author) and https://en.wikipedia.org/wiki/Systemantics | book: 2; Wikipedia: 3 | secondary summary | The "Gall's law" section of the author article and the list of principles in the book article. The book is paid and was not opened. |
| W21 | A Philosophy of Software Design ("Design it Twice" chapter) | John Ousterhout | 2018; 2nd ed. 2021 | author's book page: https://web.stanford.edu/~ouster/cgi-bin/book.php | 2 | model memory (book); abstract only (author's page) | The author's page was read in full: it describes the second edition and does not contain the chapter. A CS 190 (Winter 2021) lecture-notes page by Ousterhout lists "Design it twice" as a topic with no content. See `talks-and-incidents.md` for his interview transcript. |
| W22 | The Mythical Man-Month ("plan to throw one away", conceptual integrity) | Frederick P. Brooks, Jr. | 1975; anniversary ed. 1995 | not fetched; no legitimate free copy known | 2 | model memory | Nothing opened. Supports no claim. |
| W23 | Scaling up the Prime Video audio/video monitoring service and reducing costs by 90% | Prime Video Tech | 2023 (from memory) | https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90 | 1 | could not access | The address now redirects to a general Amazon entertainment page; the article was not served. No archive copy was tried in this pass (the sources rule would allow one, since the publisher moved the page; left for a later pass if the page wants it). |
| W24 | What Powers Instagram: Hundreds of Instances, Dozens of Technologies | Instagram Engineering | 2011 (from memory) | https://instagram-engineering.com/ (article address) | 1 | could not access | The connection failed (no response). Not retried by another route. |
| W25 | Ousterhout, slides for a 2017 Stanford Platform Lab retreat talk on software design | John Ousterhout | 2017 | platformlab.stanford.edu (PDF address found by search) | 2 | could not access | The connection failed (no response). |

Opened and read at some level: W1 to W21 (21 rows, of which W20 is a secondary summary and W21's
readable part is an abstract). Not opened: W22. Failed: W23, W24, W25.

---

## 2. Findings

### 2.1 What the method is and why (for "The short version", "Why this matters", "The idea")

**Google names the method and states it as a loop.** The chapter describes its approach as: "we
begin with the problem statement, gather requirements, and iterate through designs that become
increasingly sophisticated until we reach a viable solution" (W1) `[verified: read in source]`.
Each pass has a fixed shape: "Each iteration defines a potential design and examines its
strengths and weaknesses." The analysis either feeds the next iteration or shows the design is
good enough to recommend (W1) `[verified: read in source]`.

**The design questions, in two phases.** (W1) `[verified: read in source]`

- Basic design phase, "a design that works in principle": **Is it possible?** (ignoring RAM,
  CPU and bandwidth limits, what would satisfy the requirements?) and **Can we do better?**
  (faster, smaller, more efficient; a better algorithmic order).
- Scale-up phase: **Is it feasible?** (can it scale "given constraints on money, hardware, and
  so on"; if needed, what distributed design would do?), **Is it resilient?** ("Can the design
  fail gracefully? What happens when this component fails?" and what if a whole datacentre
  fails?), and **Can we do better?** again.
- The order is approximate: "in practice, we bounce around between the questions and phases."
- Note for the writer: the chapter says each phase has "two to three questions"; the brief's
  "four questions" is a fair summary (possible, better, feasible, resilient), with "can we do
  better" asked in both phases.

**Why "non-abstract".** Designs must run on real machines, so the designer turns "a whiteboard
design into concrete estimates of resources at multiple steps in the process"; without that it is
"too tempting to create systems that don't quite translate in the real world" (W1) `[verified:
read in source]`. The numbers are a means: "examples of sound reasoning and assumption making are
more important than any final values" (W1) `[verified: read in source]`.

**Start on one machine.** "The simplest starting point is to consider running our entire
application on a single computer." (W1) `[verified: read in source]`. The one-machine design is
then tested against the estimates and fails on disk operations and memory; the chapter's verdict:
the design "once again looks unfeasible, but this step hasn't been a waste of time", because it
showed which constraint binds (W1) `[verified: read in source]`.

**Iteration extends, it does not restart.** "The practice of NALSD allows us to improve our
design without starting anew for each iteration." Also: "each iteration revealed new requirements,
which we could meet by extending our previous work" (W1) `[verified: read in source]`. This is the
chapter's own claim about its worked example, not a measured result `[derived]`.

**Why not design the final system first: three independent arguments.**

1. *You cannot specify or foresee it.* Brooks: it is "really impossible" for a client, even with
   an engineer, to specify a modern software product completely and correctly "before having
   built and tried some versions" (W6 s. 5.2) `[verified: read in source]`. He calls the
   assumption that one can specify a satisfactory system in advance "fundamentally wrong" (W6)
   `[verified: read in source]`.
2. *Grow, do not build.* Brooks, crediting Harlan Mills: a system "should first be made to run",
   even doing nothing useful, then "bit by bit it is fleshed out" (W6 s. 5.3) `[verified: read in
   source]`. Benefits he lists: it "allows easy backtracking", "lends itself to early
   prototypes", and "One always has, at every stage in the process, a working system" (W6)
   `[verified: read in source]`. His evidence is his own teaching laboratory: teams "can grow
   much more complex entities in four months than they can build" (W6) `[verified: read in
   source]`. This is an observation from a class, not a study `[derived]`.
3. *Gall's law.* As quoted on Wikipedia: "A complex system that works is invariably found to have
   evolved from a simple system that worked." and a complex system designed from scratch "never
   works and cannot be patched up" (W20) `[verified: read in the secondary source only]`.
   Wikipedia attributes it to *Systemantics* (1975), p. 71, notes the name "Gall's law" is not in
   the book, and says the passage is preceded on p. 70 by "A simple system may or may not work"
   (that last note carries a "full citation needed" flag on Wikipedia). **The book was not
   opened. Treat the wording and page as unverified against the primary source**; the two
   Wikipedia articles even differ slightly ("worked" vs "works"). It is an aphorism from a
   humorous book on systems, not an empirical finding `[unverified: memory]` for that
   characterisation.

**Simplicity as a reliability argument.** The SRE book's simplicity chapter separates essential
from accidental complexity (citing Brooks) and says SRE teams should "Push back when accidental
complexity is introduced" (W4) `[verified: read in source]`. Also: "every new line of code
written is a liability" for a service expected to be available around the clock (W4) `[verified:
read in source]`. Useful for why each step of the method adds only what an estimate or a failure
question forces.

**Start from the user, not the technology.** Vogels (2006): Amazon's "Working Backwards" starts
with the customer and works back "until you get to the minimum set of technology requirements"
(W7) `[verified: read in source]`. Four steps, in order: write the press release; write the FAQ;
define the customer experience (mock-ups, or for web services use cases with code snippets);
write the user manual (W7) `[verified: read in source]`. The stated goal is "to drive simplicity
through a continuous, explicit customer focus" (W7). The 2021 excerpt Amazon republished calls
the main artefact the PR/FAQ, with the press release under one page and the FAQ five pages or
fewer, typically revised through many drafts, and says most PR/FAQs are never approved, which the
authors call "a feature, not a bug" (W8) `[verified: read in source]`. Scope note: this is a
product-definition method. It supports step one of the page's method (frame the problem from the
user's side before any boxes), not the technical design loop `[derived]`.

### 2.2 The steps, as published methods state them (for "How to do it")

**Google's classroom handout gives an ordered checklist.** Its section order is a usable
skeleton (W2) `[verified: read in source]`:

1. Assumptions, constraints and SLOs. "Before you start designing, take a careful look at the
   constraints and non-functional requirements". Minimum to know: what the system does; targets
   for performance, errors and data loss; where it runs and the budget; expected workload.
2. The API: what operations exist, what goes in and out, which change state. The handout calls
   this "fundamental".
3. "Follow the data": for each operation, what state is read or written.
4. Classify the data: critical state that needs strong consistency versus the bulk that needs
   only replication or backup; then how data is stored and split.
5. "Scaling and Performance": "Do some back of the envelope calculations" for disk, memory,
   bandwidth, processor and requests in flight, to find "any scaling limits created by
   bottlenecks".
6. "Iterating and refining": once there is a complete design, look again. Its review questions:
   does it work correctly; does it meet its targets and constraints; "Is it as simple as it could
   be?"; is it reliable enough; is it efficient; what assumptions were made and what are the
   risks. "If you're not happy with any aspect then refine and iterate."
7. Monitoring, which "should be included in the design phase".
8. "What could go wrong?": "What is the scariest thing that can happen to your system?", how the
   system defends against it, whether it still meets its targets, what a fix would cost.

The handout is explicit about the limit of step 5: "These calculations are a sanity check. Use
them to validate a design, but load testing is still a necessity." and they ignore peaks and
queueing (W2) `[verified: read in source]`. It calls itself "just a high-level methodology for
attacking a large-scale design problem", not an exhaustive guide (W2).

**The workbook chapter is the same loop shown worked** (W1) `[verified: read in source]`:
requirements stated as targets, then one machine, then calculations against that machine's
limits, an evaluation, the next design, calculations again, evaluation again. Each named
iteration ends with a section titled "Evaluation". The sequence of designs: one machine; a batch
job (rejected: cannot meet the five-minute freshness target); a streaming join with a lookup
store; the same, split into shards with a duplicate of each shard; then several datacentres with
a consensus-backed store. Each move is forced by one named failure of the previous design
(input/output rate, memory, a single point of failure, loss of a datacentre) `[derived]` from
the chapter's section sequence.

**arc42 states a position on process: activities, not a fixed order.** Its method page lists six
core activities (clarify requirements; design structures; design cross-cutting concepts;
communicate and document; accompany the implementation; analyse and evaluate) "with no fixed
order and highly interrelated" (W13) `[verified: read in source]`. It does take one ordering
stance: "clarify the most important quality requirements before anything else" (W13). And:
"None of the six activities is ever truly 'finished'. Every result is provisional" (W13)
`[verified: read in source]`. The twelve template sections (W14) are where results are written
down; that belongs to the next step of the path (writing a design down), not this one.

**C4 disclaims being a process.** The FAQ says the model "implies nothing about the process of
delivering software" and that following its levels as a design sequence is "a common
misconception" (W15) `[verified: read in source]`. So the page must not present C4's four levels
as design steps; they are a way to draw (a later step) `[derived]`.

**Record the decision and what was rejected: what published processes require.**

- Rust's RFC template has, in order: Summary, Motivation, Guide-level explanation,
  Reference-level explanation, Drawbacks, Rationale and alternatives, Prior art, Unresolved
  questions, Future possibilities (W10) `[verified: read in source]`. Its prompts include "Why
  should we *not* do this?" and "What other designs have been considered and what is the
  rationale for not choosing them?" (W10). The README warns that RFCs "disingenuous about the
  drawbacks or alternatives tend to be poorly-received" and that "RFCs rarely go through this
  process unchanged" (W9) `[verified: read in source]`. The process: draft from the template,
  open a pull request, revise in response to feedback, then a final comment period of ten
  calendar days before a decision (W9).
- Oxide's RFD 1 gives a design document a life with six states: prediscussion, ideation,
  discussion, published, committed, abandoned (W11) `[verified: read in source]`. It describes
  the early state as "essentially a collaborative extension of an engineer's notebook" and keeps
  an "abandoned" state for ideas found non-viable, so rejected designs stay on record (W11). It
  borrows the IETF's intent to promote discussion of "considerably less than authoritative
  ideas" (quoted in W11 from RFC 3; RFC 3 itself not opened).
- Squarespace added to its template an "Alternatives Considered/Prior Art" section ("List the
  other approaches you considered and why they didn't work"), plus "Dependencies" and
  "Operational work" (who does the manual work the design adds) (W12) `[verified: read in
  source]`. The post's reason for writing at all: "it's hard to write an RFC unless you're sure
  about what problem you're trying to solve, and why" (W12). It also uses a free-text status
  field so an author can ask for an early "is this even a good idea" review before polishing
  (W12) `[verified: read in source]`.

**Examine operations before launch: Google's launch checklist themes.** The SRE book's launch
chapter structures review questions around themes including architecture and dependencies,
integration, and capacity planning (W5) `[verified: read in source]`. Example questions: "What is
your request flow from user to frontend to backend?" and an action item to "Validate request
volume assumptions. One page view can turn into many requests." (W5). Useful for the page's later
steps (failure, operations, cost) as evidence that an organisation asks these as a fixed list
`[derived]`.

**Design it twice (Ousterhout).** The idea, that one should sketch at least two substantially
different designs and compare before committing, is from the book `[unverified: memory]`. No
free first-party text of the chapter was found. What is verified is in the talks file: his own
account, in an interview transcript, that his first design usually fails and the second is the
real one. The page may name "design it twice" only with the ledger saying `model memory` for the
book, or use the interview instead.

### 2.3 A worked example the sources already give (for "A worked example"; the page's own example is the parcel tracker)

The chapter's worked example is a pattern for the parcel-tracker walk-through, not content to
copy. Its numbers, for the fact checker (all W1) `[verified: read in source]`:

- Given: 500,000 search queries a second and 10,000 ad clicks a second (assumed in the text).
  Targets: 99.9% of dashboard queries under 1 second; data less than 5 minutes old 99.9% of the
  time.
- Estimate: each log entry rounded up to 2 KB; one day of query logs = 86.4 TB, rounded to 100 TB.
- Compare with one machine's limits: a 4 TB hard disk at about 200 operations a second gives
  2,500 disks for the write rate; a machine with 64 GB of memory gives 1,563 machines to hold
  100 TB in memory. Verdict: not one machine.
- After the redesigns: the per-ad maps come to about 4 TB of memory per datacentre, served "from
  just 64 machines".

### 2.4 Evidence that real systems were reached step by step (for "Why this matters" and "Where it goes wrong")

**Stack Overflow, 2016: a large site on a short hardware list.** On 9 Feb 2016 the network took
209,420,973 HTTP requests at its load balancer in the day, of which 66,294,789 were page loads
(W19) `[verified: read in source]`. The hardware list then: 4 SQL Server machines, 11 web
servers, 2 Redis servers, 3 tag-engine servers, 3 Elasticsearch servers, 4 load balancers (W19)
`[verified: read in source]`. Shows that "what the estimates force" can be far less than a
reader expects `[derived]`. (209 million a day is about 2,400 a second on average `[derived]`;
the post gives no peak figure in the part read.)

**Notion: one database for five years, then a forced step.** The single Postgres database had
served "through five years and four orders of magnitude of growth" (W16) `[verified: read in
source]`. The trigger to split it was specific and observed: the VACUUM process stalling, with
the risk of transaction ID wraparound, which would stop all writes (W16) `[verified: read in
source]`. The team's own lesson cuts the other way too: "Shard earlier", because waiting until
the database was heavily strained removed migration options (W16) `[verified: read in source]`.
A footnote gives the case against doing it early: premature sharding "can constrain the product
model before it has been well-defined" (W16) `[verified: read in source]`.

**Figma: each step bought time for the next.** In 2020 Figma ran "a single Postgres database
hosted on AWS's largest physical instance"; by the end of 2022 it had caching, read replicas and
"a dozen vertically partitioned databases" (W17) `[verified: read in source]`. The database stack
grew "almost 100x since 2020" (W17). The method in their words: they used "historical data and
load-testing to quantify database scaling limits", which was "crucial to predicting how much
runway we had" (W17) `[verified: read in source]`. Splitting tables into separate databases was
"a stepping stone on the path to horizontal sharding" (W17). The first horizontally sharded table
shipped in September 2023 and took "roughly nine months" (W17) `[verified: read in source]`.

**Segment: a step taken, then reversed.** The first architecture "was simple": an API that
took events and forwarded them to a queue (W18) `[verified: read in source]`. The move to one
service per destination "worked for a time" but the team ended with over 140 services and "3
full-time engineers spending most of their time just keeping the system alive"; they
consolidated into one service and listed the costs of that honestly (fault isolation is harder)
(W18) `[verified: read in source]`. Supports "change one thing, then re-examine", and that a
step can be undone `[derived]`.

### 2.5 Where it goes wrong (for "Where it goes wrong")

- **Designing on the whiteboard without numbers.** The chapter's reason for the method: without
  concrete estimates at each step it is "too tempting to create systems that don't quite
  translate in the real world" (W1) `[verified: read in source]`.
- **Treating the estimate as proof.** "load testing is still a necessity" (W2) `[verified: read
  in source]`.
- **Polishing before asking.** Squarespace found engineers would not bring designs for review
  "until they were very polished… by which time the author was invested in the idea and major
  changes weren't welcome" (W12, on its organisation-wide review meeting) `[verified: read in
  source]`.
- **Skipping the alternatives.** Rust says such RFCs are poorly received (W9); Squarespace added
  the section because reviewers could not tell what had been considered (W12) `[verified: read
  in source]`.
- **Iterating with no design at all.** See Ousterhout's interview in the talks file: the opposite
  extreme from all-up-front is also wrong.
- **Waiting too long to take the next step.** Notion's "Shard earlier" (W16) `[verified: read in
  source]`.
- **Taking a step the estimates did not force.** Segment (W18); Notion's footnote on premature
  sharding (W16) `[verified: read in source]`.

---

## 3. Numbers

Only numbers read in a source. Conditions are stated.

| Number | Source | Date | Conditions |
|---|---|---|---|
| 500,000 queries/s and 10,000 clicks/s | W1 | book 2018 (year from memory) | Assumed inputs of a teaching example, chosen large on purpose ("they're supposed to be") |
| 2 KB per log entry; 86.4 TB a day, rounded to 100 TB | W1 | as above | The chapter's own arithmetic with rounding up |
| 200 operations a second for "a common 4 TB HDD"; 2,500 disks | W1 | as above | One disk write per log entry assumed; a rule-of-thumb disk figure, not a measurement |
| 64 GB of memory per machine; 1,563 machines for 100 TB in memory | W1 | as above | The chapter's "standard machine footprint" (16 cores, 64 GB, 1 Gbps) |
| 25 ms per consensus operation, so 40 sequential operations a second | W1 | as above | Datacentres "at least a few hundred kilometers apart"; an assumption in the text |
| 64 machines per datacentre for the final maps | W1 | as above | Result of the chapter's arithmetic |
| 209,420,973 HTTP requests and 66,294,789 page loads in one day | W19 | 9 Feb 2016 | One named day, all Stack Exchange sites, at the load balancer |
| 4 SQL servers, 11 web servers, 2 Redis, 3 tag engine, 3 Elasticsearch, 4 load balancers | W19 | Feb 2016 | Primary datacentre hardware list as the post gives it |
| Five years and "four orders of magnitude" of growth on one database | W16 | post Oct 2021 | Notion's own characterisation; no absolute figures in the part read |
| "at least 60K total IOPS" needed for existing demand | W16 | 2021 | Notion's sizing of its new fleet |
| Database stack "almost 100x" since 2020; first sharded table took about nine months, shipped Sept 2023 | W17 | post Mar 2024 | Figma's own figures |
| Over 140 services; 3 engineers mostly keeping it running | W18 | post Jul 2018 | Segment's destinations pipeline |
| Press release under one page; FAQ five pages or fewer | W8 | 2021 | Amazon's document convention as described by two former employees |
| Final comment period of ten calendar days | W9 | README as of access date | Rust RFC process |

Derived: 209,420,973 requests / 86,400 seconds ≈ 2,424 requests a second on average `[derived]`.
The average hides the peak; the source gives no peak in the part read.

No number above measures the *benefit* of iterating over designing up front. None was found. Any
sentence on the page claiming iteration is "faster" or "cheaper" by some amount would be invented.

---

## 4. Disagreements and open questions

- **How fixed is the order?** The NALSD chapter gives phases "in this approximate order" and says
  designers "bounce around". arc42 says its activities have "no fixed order" but still puts
  quality requirements first. C4 says it implies no process. The page can teach one sequence
  honestly only as a default path through a loop, not as a waterfall.
- **Start small versus act early.** Gall, Brooks and the NALSD one-machine start argue for the
  simplest working design. Notion's first lesson is "Shard earlier". Both hold: the method needs
  the comparison of estimates with limits to say *when* the next step is due. Figma's "runway"
  framing is the reconciliation.
- **"Can we do better" is under-defined** in W1: it is asked in both phases with one example
  (algorithmic order). The writer should not over-read it.
- **Gall's law is not verified against the book.** Wording, page number and the qualifying
  sentence come from Wikipedia only.
- **"Design it twice" and "plan to throw one away" are model memory.** Do not attribute a
  quotation to either book.
- **Authors, chapter numbers and years marked "from memory"** in the log (W1 year, W4, W5) need
  a look at the book's table of contents before they go in a ledger.
- **W12:** the year 2019 comes from the address; the page text read shows "Sep 11".
- **W11:** authorship and date of RFD 1 were not captured.
- **The claim "iteration extends rather than restarts"** is the NALSD authors' statement about
  their own example. In their example the batch design was in fact discarded, not extended; the
  page should say "mostly extends" or show the discard `[derived]`.
- The name differs between Google's own documents: "Non-Abstract Large **System** Design"
  (chapter, slides) and "Non Abstract Large **Scale** Design" (handout title).

---

## 5. Further reading picks

1. **SRE Workbook ch. 12, "Introducing Non-Abstract Large System Design"** (W1). About 5,400
   words of page text by my count. The method worked end to end with arithmetic at each step.
   The single best companion to this page.
2. **Google's NALSD workbook handout** (W2). 7 pages. The same method as a checklist; good to
   keep beside you while doing a design.
3. **Brooks, "No Silver Bullet", sections 5.2 and 5.3** (W6). About two pages. The classic
   argument for growing a system. Free from the author's department.
4. **Tanya Reilly, "The Power of 'Yes, if'"** (W12). About 2,500 words of page text. How a real
   organisation reviews designs and why the alternatives section exists.
5. **Figma, "How Figma's databases team lived to tell the scale"** (W17). Long (about 5,000
   words of page text including navigation). A design evolved in forced steps, with the reasoning
   for each.
6. **Vogels, "Working Backwards"** (W7). 579 words. Start from what the user will see.

---

## Could not source

- **Gall's law, primary text.** *Systemantics* is a paid book; only Wikipedia's quotation and
  page reference were read (`secondary summary`).
- **Ousterhout, "Design it Twice" chapter.** Paid book (`model memory`). His slides (W25) did not
  load; his course page lists the topic with no content.
- **Brooks, *The Mythical Man-Month*** ("plan to throw one away", conceptual integrity). No
  legitimate free copy found (`model memory`).
- **Prime Video monitoring article** (W23): address now redirects elsewhere.
- **"What Powers Instagram"** (W24): connection failed.
- **Uber's RFC process, first party.** Not searched to a first-party page; the well-known account
  is a former employee's blog, not Uber's own. Not used.
- **Any measurement that iterative design beats up-front design.** None found; the support is
  argument and practitioner testimony (W1, W6, W20 and the talks file).
- **RFC 3** (quoted inside W11) was not opened.
