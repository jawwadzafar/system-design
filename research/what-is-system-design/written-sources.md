# Research notes: "What is system design, and what is a design for?" (written sources)

Slug: `what-is-system-design`. Path step 1. Format: foundation. Researcher pass over written
sources (papers, free official books, standards summaries, official docs, first-party engineering
articles). Talks and incident reports are in `talks-and-incidents.md` in this folder. Date of
access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and converted to
plain text (`w3m`, `pdftotext`); the text itself was read, not a summarising tool's digest. One
PDF with no text layer (W19) was read as page images. Most sources were read in part: the row says
which part. Figures and diagrams were not seen. Where a site refused the request, the source is
logged `could not access` and nothing was tried to get round it.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source. Supports no claim.
- `[derived]`: my own inference from verified passages.

Short quotations below are **for the fact checker to match against the source, not for the page**.
Each is under 25 words.

Out of scope and not researched here: how to gather requirements (step 2), estimation, how to
write a design document in detail and how to draw one (later foundation steps). This page only
needs to say that those artefacts exist and why.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Who Needs an Architect? (IEEE Software, Design column) | Martin Fowler | 2003 (July/August issue) | https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf | 2 | full text read | All three pages of the author-hosted PDF, as extracted text. Columns interleave in the extraction; the Ralph Johnson quotations, "The architect's role" and "Getting rid of software architecture" were read. |
| W2 | Software Architecture Guide | Martin Fowler | page dated 1 Aug 2019 | https://martinfowler.com/architecture/ | 2 | partial read | Opening, "What is architecture?", and the first two paragraphs of "Why does architecture matter?". The rest (links to other articles) not read. |
| W3 | "Defining architecture", ISO/IEC/IEEE 42010 website | the 42010 site maintainers (no author named on page) | page undated; standard edition not stated on the page read | http://www.iso-architecture.org/ieee-1471/defining-architecture.html | 1 for what the page says; the standard itself not opened | partial read | The definition 3.2, the phrase-by-phrase commentary, "Other definitions", and the older IEEE 1471:2000 wording. The standard is a paid document and was not opened: the definition is cited as quoted on this page. |
| W4 | ISO/IEC 25010 product quality model, as presented on the ISO 25000 portal | iso25000.com (portal, not ISO itself) | page footer 2024; edition of the standard not stated on the page | https://iso25000.com/index.php/en/iso-25000-standards/iso-25010 and the same address with `?start=5` | 2 (a portal's rendering of a paid standard) | partial read | Both parts of the page: definitions of Functional Suitability, Performance Efficiency, Compatibility, Interaction Capability, Reliability, Security, Maintainability, Flexibility, and the start of Safety. The standard itself was not opened. The page has typos, so it is a transcription, not the official text. |
| W5 | Software Engineering at Google, ch. 1 "What Is Software Engineering?" | Titus Winters (chapter author from memory; book eds. Winters, Manshreck, Wright) | 2020 (year from memory) | https://abseil.io/resources/swe-book/html/ch01.html | 2 | partial read | The opening (three differences), "Time and Change" up to and including Hyrum's Law, the "clever" saying, the start of "Shifting Left" and of "Trade-offs and Costs". The worked examples later in the chapter were not read. |
| W6 | Software Engineering at Google, ch. 10 "Documentation" | Tom Manshreck (from memory) | 2020 (from memory) | https://abseil.io/resources/swe-book/html/ch10.html | 2 | partial read | Only the "Design Docs" subsection and two sentences on audiences. |
| W7 | Design Docs at Google | Malte Ubl | 2020 (published date from the earlier research on `requirements-first`; this pass saw "11 minute read" but did not re-read the date) | https://www.industrialempathy.com/posts/design-docs-at-google/ | 2 | partial read | Introduction, the list of functions, the trade-off paragraph of "The actual design", "Alternatives considered", "When not to write a design doc", and the closing checklist. Reader comments ignored. |
| W8 | Documenting Architecture Decisions | Michael Nygard | 15 Nov 2011 | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions | 2 | partial read | "Context" and "Decision" sections. "Status" and "Consequences" were skimmed, not read closely. |
| W9 | Hints for Computer System Design | Butler W. Lampson | 1983 (SOSP; "slightly revised" version) | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/acrobat-17.pdf | 1 | partial read | Abstract, all of section 1 (introduction) including the disclaimer. The hints themselves were not re-read in this pass. |
| W10 | No Silver Bullet: Essence and Accidents of Software Engineering, technical report TR86-020 | Frederick P. Brooks, Jr. | September 1986 | https://www.cs.unc.edu/techreports/86-020.pdf | 1 | partial read | The report hosted by the author's own department. Read: the abstract, section 2 opening (essence and accidents), 2.1 Complexity, 2.3 Changeability, 2.4 Invisibility (first two paragraphs), and the first paragraph of 5.2. The scan's text layer has small OCR errors. |
| W11 | The Site Reliability Workbook, ch. 12 "Introducing Non-Abstract Large System Design" | Virji, Youngman, Robertson, Thorne, Rensin, Egyed, with Bondi (authors as logged by the earlier `requirements-first` research) | 2018 (from memory) | https://sre.google/workbook/non-abstract-design/ | 1 | partial read | The introduction, "What Is NALSD?", "Why 'Non-Abstract'?", and the design-process questions. The worked AdWords example was not re-read. |
| W12 | Site Reliability Engineering, ch. 1 "Introduction" | Benjamin Treynor Sloss (from memory), ed. Betsy Beyer | 2016 (from memory) | https://sre.google/sre-book/introduction/ | 1 | partial read | The definition of SRE, the paragraph on the tension between development and operations, and the error-budget paragraph. |
| W13 | 2015 Letter to Shareholders | Jeffrey P. Bezos (Amazon) | letter for 2015, issued 2016 (issue year from memory) | https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF | 1 | partial read | Only the passage on "one-size-fits-all" decision making, Type 1 and Type 2 decisions. Hosted on the company's investor-relations file host. |
| W14 | AWS Well-Architected Framework, "Definitions" | AWS | current docs, undated | https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html | 1 | full text read | The whole page: the six pillars table, the definitions list, the closing paragraph on trade-offs between pillars. |
| W15 | Azure Well-Architected Framework pillars | Microsoft | current docs | https://learn.microsoft.com/en-us/azure/well-architected/pillars | 1 | partial read | The table of five pillars only. |
| W16 | "Scalable Web Architecture and Distributed Systems", The Architecture of Open Source Applications, vol. 2 | Kate Matsudaira | 2012 (year from memory) | https://aosabook.org/en/v2/distsys.html | 2 | partial read | The introduction and section 1.1 (the six principles and the paragraph on their conflict), plus the first paragraph of 1.2. |
| W17 | On Designing and Deploying Internet-Scale Services | James Hamilton | LISA 2007 | https://www.usenix.org/legacy/event/lisa07/tech/full_papers/hamilton/hamilton.pdf | 1 | partial read | Abstract, introduction, the three tenets, and the opening of "Overall Application Design". |
| W18 | How Do Committees Invent? (author's web copy) | Melvin E. Conway | 1968 (Datamation; year from memory), with a later author's note | https://www.melconway.com/Home/Committees_Paper.html | 1 | partial read | The author's note at the top and scattered paragraphs on why large designs disintegrate. Not read end to end. |
| W19 | A Philosophy of Software Design, 2nd ed., free "book extract" | John Ousterhout | July 2021 | https://web.stanford.edu/~ouster/cgi-bin/aposd2ndEdExtract.pdf (linked from https://web.stanford.edu/~ouster/cgi-bin/aposd.php) | 2 | partial read | A 20-page scanned PDF with no text layer. Pages 1 to 6 and 11 to 14 were read as page images: title, copyright, ch. 6 sections 6.1 to 6.3 and 6.7 to 6.9, and section 9.8 to 9.9. The "Decide What Matters" chapter the author's page mentions was not reached. The rest of the book: not opened. |
| W20 | CS 190 lecture notes, "Managing Complexity" | John Ousterhout | Spring 2015 | https://web.stanford.edu/~ouster/cgi-bin/cs190-spring15/lecture.php?topic=complexity | 2 | partial read | "Fundamental Philosophy", "Modular Design", "Abstraction", "Parnas paper", "Information Hiding". Outline notes, not prose. |
| W21 | Designing Data-Intensive Applications (landing page) | Martin Kleppmann | page undated | https://dataintensive.net/ | 2 | abstract only | The book's own landing page. It carries the phrase "reliable, scalable and maintainable" and a statement that the book explains trade-offs. No chapter text. No free excerpt was found on this page. |
| F1 | "What Is Your Definition of Software Architecture?" | Software Engineering Institute, CMU | n/a | https://www.sei.cmu.edu/library/what-is-your-definition-of-software-architecture/ | 1 | could not access | The server answered "The requested URL was rejected". Not retried, not routed round. |
| F2 | On the Criteria To Be Used in Decomposing Systems into Modules | D. L. Parnas | 1972 (CACM) | https://dl.acm.org/doi/pdf/10.1145/361598.361623 | 1 | could not access | HTTP 403 from the publisher. No author-hosted copy is known to me; third-party course copies were not used. W20 mentions the paper and states its idea in one line. |
| F3 | AWS Well-Architected Framework, "The pillars of the framework" | AWS | n/a | https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html | 1 | could not access | HTTP 404 at the address I tried. W14 on the same site carries the pillar table, so nothing is lost. |
| F4 | 2015 Letter to Shareholders (news-site copy) | Amazon | n/a | https://www.aboutamazon.com/news/company-news/2015-letter-to-shareholders | 1 | could not access | HTTP 404 (my guess at the address was wrong). W13 is the same letter from the investor-relations host. |
| F5 | DDIA 2nd edition announcement | Martin Kleppmann | 2026 | address in `research/library-survey.md` (I tried a guessed completion of it) | 2 | could not access | HTTP 404 on the guessed address. Not pursued. |
| F6 | The Frugal Architect, law III page | Werner Vogels | n/a | https://thefrugalarchitect.com/laws/architecting-is-a-series-of-trade-offs.html | 2 | could not access | HTTP 403. See `talks-and-incidents.md` T4 for the index page that did load. |
| B1 | Designing Data-Intensive Applications, ch. 1 (1st ed.) / chs. 1 and 2 (2nd ed.; numbering from memory) | Kleppmann (2nd ed. with Riccomini) | 2017 / 2026 | https://dataintensive.net/ | 2 | model memory | Not opened. Paid. No legitimately free chapter excerpt was found. Supports no claim. |
| B2 | Software Architecture in Practice | Bass, Clements, Kazman | 4th ed. 2021 (from memory) | not fetched | 2 | model memory | Not opened. Supports no claim. |
| B3 | A Philosophy of Software Design (the book beyond the free extract) | John Ousterhout | 2018 / 2021 | https://web.stanford.edu/~ouster/cgi-bin/aposd.php | 2 | model memory | Only W19 and W20 were read. The book's definition of complexity is not verified here. |

---

## 2. Findings, grouped to the foundation anatomy

### 2.1 What system design is (for "The short version" and "The idea")

1. **There is no agreed one-line definition, and recognised sources say so.** Fowler reports that
   "architecture" is an overloaded word and that reviewers of his own book were uncomfortable
   defining it (W1). His guide calls it a "hazily defined notion" of the most important aspects
   of a system's internal design (W2). `[verified: read in source]`
   - Quote for checking (W2): "a hazily defined notion of the most important aspects of the
     internal design of a software system".

2. **Definition family A: structure.** The standard's definition is about what is fundamental to a
   system in its environment: its elements, their relationships, and the principles of its design
   and evolution (W3). `[verified: read in source, as quoted on the standard's website]`
   - Quote for checking (W3): "fundamental concepts or properties of a system in its environment
     embodied in its elements, relationships, and in the principles of its design and evolution".
   - The same page says an architecture is abstract, "not an artifact", and that the standard uses
     a separate term, *architecture description*, for the artefacts that express it (W3).
     `[verified: read in source]` This is the cleanest source for the page's distinction between
     *a design* (the decisions) and *the design document* (what is written down).
   - The same page reports an "often-cited" distinction: architecture looks outward at the system
     in its environment, design looks inward once the boundary is set (W3). `[verified]` It
     presents this as something often said, not as the standard's rule.
   - AWS's working definition is in the same family: how components work together in a workload,
     and how they communicate and interact (W14). `[verified: read in source]`

3. **Definition family B: shared understanding and "the important stuff".** Ralph Johnson, quoted
   in full by Fowler, rejects the "highest level concept" wording and proposes that architecture
   is the shared understanding the expert developers have of the system design, including how it
   is divided into components and how those interact through interfaces (W1). He concludes that
   architecture is about the important stuff, whatever that is (W1, W2). `[verified]`
   - Quote for checking (W1): "Architecture is about the important stuff. Whatever that is."
   - Fowler's gloss in the guide: thinking architecturally means deciding what is important and
     spending effort to keep those elements in good condition (W2). `[verified]`

4. **Definition family C: decisions that are hard to change.** Johnson's second definition, via
   Fowler: the decisions you wish you could get right early in a project. Fowler adds that people
   want them right early because they perceive them as hard to change, so one can define
   architecture as "things that people perceive as hard to change" (W1). `[verified]`
   - Fowler's worked example: a database schema is usually treated as architectural because it is
     hard to change once live; a colleague built a way to change and migrate it easily, and it
     stopped being architectural (W1). `[verified]`
   - Fowler: an architect's important task is to "remove architecture by finding ways to eliminate
     irreversibility" (W1). `[verified]` Quote for checking: "irreversibility was one of the prime
     drivers of complexity" (he attributes this to Enrico Zaninotto's XP 2002 talk).
   - Johnson, in the same column: nothing in software is hard to change in principle, any one
     aspect can be made easy to change, but making everything easy to change makes the whole
     system very complex (W1). `[verified]`

5. **Design is choosing under uncertainty with no best answer.** Lampson: designing a system
   differs from designing an algorithm because the requirement is less precisely defined, more
   complex and more subject to change; the system has much more internal structure; and the
   measure of success is much less clear. There is probably no best way to build it; what matters
   more is avoiding a terrible way and having a clear division of responsibilities among the parts
   (W9). `[verified: read in source]`
   - Quote for checking (W9): "There probably isn't a 'best' way to build the system, or even any
     major part of it".
   - Software Engineering at Google: engineers are "regularly forced to evaluate the trade-offs
     between several paths forward", often with high stakes and imperfect measures (W5).
     `[verified]`
   - AWS states that you make trade-offs between its pillars according to business context, and
     gives examples in both directions (W14). `[verified]`
   - Matsudaira: the principles "can be at odds with one another", so that meeting one comes at
     the cost of another; her example is that adding servers for capacity costs manageability
     (W16). `[verified]`

6. **The hard part is the conceptual structure, not the typing.** Brooks separates *essence*
   (difficulties inherent in the nature of software) from *accidents* (difficulties of producing
   it that are not inherent), and says the hard part is the specification, design and testing of
   the conceptual construct, not the labour of representing it (W10). `[verified]`
   - Quote for checking (W10): "The hardest single part of building a software system is deciding
     precisely what to build."
   - He names four inherent properties: complexity, conformity, changeability, invisibility (W10).
     `[verified]` Invisibility is directly useful for the page: software has no natural geometric
     picture, and diagrams of it are several graphs laid over one another (W10). `[verified]`

### 2.2 What makes it different from writing code (for "Why this matters" and "The idea")

7. **Time, scale and trade-offs.** Software Engineering at Google names "three critical
   differences between programming and software engineering: time, scale, and the trade-offs at
   play" (W5). `[verified]`
   - Quote for checking (W5): "Software engineering is programming integrated over time."
   - It says decisions are higher-stakes and "often based on imprecise estimates of time and
     growth" (W5). `[verified]`
   - Sustainability, as defined there: for the expected life span of the software, you are able to
     react to whatever valuable change comes along (W5). `[verified]`
   - Hyrum's Law, as worded there: with enough users of an interface, every observable behaviour
     will be depended on by somebody, whatever the contract promises (W5). `[verified]` This
     supports "consequences that appear only at scale and over years".
   - The "clever" saying is there too: a compliment in programming, an accusation in software
     engineering (W5). `[verified]`

8. **Problems are cheaper the earlier they are found.** W5 calls this one of the broad truths the
   authors have seen: finding problems earlier in the developer workflow usually reduces cost, on
   a timeline that starts at "conception and design" (W5). `[verified]` W7 lists as the first
   function of a design doc "Early identification of design issues when making changes is still
   cheap". `[verified]` Neither gives a multiplier. **No number is available for how much cheaper;
   the page must not state one.**

9. **Reversibility decides how much care a decision deserves.** Bezos distinguishes decisions that
   are consequential and irreversible or nearly so ("one-way doors", Type 1), which deserve slow,
   careful deliberation, from most decisions, which are changeable and reversible ("two-way
   doors", Type 2) and should be made quickly by individuals or small groups. He warns that large
   organisations tend to use the heavy process for everything, and gets slowness as a result
   (W13). `[verified: read in source]` This is a business letter, not an engineering text; it is
   the primary source for a phrase the industry uses. Pair it with Fowler (finding 4) for the
   engineering form of the same idea.

10. **Most operational trouble starts in design.** Hamilton: "We have long believed that 80% of
    operations issues originate in design and development" (W17). `[verified]` This is stated as
    a belief from experience running large services, not a measurement. If the page uses it, it
    must be attributed as Hamilton's stated belief, with the year 2007.
    - His three tenets, credited to Bill Hoffman: expect failures; keep things simple; automate
      everything (W17). `[verified]`

11. **Complexity accretes and is hard to remove.** Ousterhout's lecture notes: programs evolve
    continuously, "Can't get the architecture right the first time", the goal of design is to
    allow changes to be made easily over a 10 to 20 year lifetime by people who were not there at
    the start, and complexity is an accumulation of many small things (W20). `[verified]` These
    are outline notes for a class about code-level design; they support the general point only.

12. **The organisation shapes the design.** Conway's own summary of his thesis: an organisation
    that designs a system will produce a design whose structure copies the organisation's
    communication structure (W18). `[verified: author's note read]` Useful as one sentence on why
    design is not purely technical. Fowler says the same from another side: architecture is a
    "social construct" (W1). `[verified]`

### 2.3 What a design is for, and the artefact (for "How to do it")

13. **A design doc records the strategy and the key decisions, with the trade-offs.** Ubl: design
    docs are "relatively informal documents" written before coding that document "the high level
    implementation strategy and key design decisions with emphasis on the trade-offs that were
    considered" (W7). `[verified]`
    - Its five functions, in his list: early identification of design issues while change is
      cheap; consensus in the organisation; ensuring cross-cutting concerns are considered;
      scaling senior engineers' knowledge; organisational memory of design decisions (W7).
      `[verified]`
    - "Alternatives considered" is a named section whose job is to show the trade-offs each
      alternative makes and why the chosen design won (W7). `[verified]`
    - When not to write one: if the doc would only be an implementation manual with no trade-offs
      or alternatives, write the code instead; the doc is overhead and the test is whether the
      solution is ambiguous (W7). `[verified]`

14. **Google's own book confirms the practice and frames review as its purpose.** Most teams there
    require an approved design document before starting a major project; the discussions "act as
    a form of code review before any code is written"; templates make engineers consider
    security, internationalisation, storage and privacy (W6). `[verified]`

15. **A decision record keeps the reason.** Nygard: the hardest thing to track over a project's
    life is the motivation behind decisions. Without it a newcomer can only blindly accept a
    decision or blindly change it, and both are harmful (W8). `[verified]`
    - His unit is the "architecturally significant" decision: one that affects structure,
      non-functional characteristics, dependencies, interfaces or construction techniques (W8).
      `[verified]` A superseded record is kept, not deleted (W8). `[verified]`

16. **The description is not the design.** See finding 2: the standard separates architecture (abstract)
    from architecture description (artefact) (W3). `[verified]` `[derived]`: a page can say "the
    design is the set of decisions; the document is how others get to check them".

17. **A method exists and is iterative.** The SRE workbook describes design as: start from the
    problem statement, gather requirements, iterate through increasingly sophisticated designs
    until one is viable. Each iteration asks: is it possible; can we do better; is it feasible
    given money and hardware; is it resilient; can we do better again (W11). `[verified for the
    first three questions; the resilience question was read in the earlier `requirements-first`
    research and not re-read now]` It calls design a skill: to "assess, design, and evaluate
    large systems" (W11). `[verified]` The page only needs to point forward to this; step 2
    onward teaches it.

### 2.4 The qualities a design is judged by (for "The idea")

Three independent lists were read. They overlap but do not agree on names or on scope. The page
should define each quality it uses and say which list the wording follows.

18. **ISO/IEC 25010 as shown on the ISO 25000 portal (W4): nine characteristics.** Functional
    suitability, performance efficiency, compatibility, interaction capability, reliability,
    security, maintainability, flexibility, safety. `[verified: read on the portal; the standard
    itself not opened]` Definitions read there:
    - **Reliability**: degree to which a system performs specified functions under specified
      conditions for a specified period of time. Sub-characteristics: faultlessness, availability,
      fault tolerance, recoverability.
    - **Availability** (a sub-characteristic of reliability here): degree to which a system is
      operational and accessible when required for use.
    - **Fault tolerance**: operates as intended despite hardware or software faults.
    - **Performance efficiency**: performs its functions within specified time and throughput
      parameters and is efficient in its use of resources. Sub-characteristics: time behaviour,
      resource utilisation, capacity.
    - **Maintainability**: effectiveness and efficiency with which a system can be modified to
      improve it, correct it or adapt it. Sub-characteristics: modularity, reusability,
      analysability, modifiability, testability.
    - **Scalability** appears only as a sub-characteristic of *flexibility*: degree to which a
      product can handle growing or shrinking workloads.
    - **Security**: includes confidentiality, integrity, non-repudiation, accountability,
      authenticity, resistance.
    - The portal defines quality itself as the degree to which the system satisfies the stated
      and implied needs of its stakeholders.

19. **AWS Well-Architected (W14): six pillars.** Operational excellence, security, reliability,
    performance efficiency, cost optimisation, sustainability. `[verified]`
    - **Reliability**: the ability of a workload "to perform its intended function correctly and
      consistently when it's expected to".
    - **Availability** (in its definitions list, separate from reliability): a measurement of a
      system's ability to provide its designed functionality at a given point in time.
    - **Scalability**: "A measurement of a system's ability to grow to accommodate an increase in
      demand."
    - **Durability**: the ability to remain functional over time even when unexpected events
      occur; the example given is storage that does not lose data.
    - **Cost optimisation**: running systems to deliver business value at the lowest price point.
    - It says security and operational excellence are "generally not traded-off against the other
      pillars" (W14). `[verified]`

20. **Azure Well-Architected (W15): five pillars.** Reliability, security, cost optimisation,
    operational excellence, performance efficiency, each with a "Tradeoffs" entry. `[verified:
    table only]`

21. **Matsudaira (W16): six principles for web systems.** Availability, performance, reliability,
    scalability, manageability, cost. `[verified]`
    - Her **scalability** is about effort: how hard it is to add capacity to handle more load, not
      only size. Her **manageability** is ease of operating, diagnosing and updating. Her **cost**
      is total cost of ownership including developer and operator time.
    - Her **reliability** is defined differently from the other lists: a request for data
      consistently returns the same data, and what is written persists. That is closer to what
      other sources call consistency and durability. `[verified]` See section 4.

22. **The trio "reliable, scalable and maintainable"** appears on the DDIA landing page as the aim
    for applications (W21). `[verified: landing page only]` The book's definitions of the three
    are **not verified** (B1). The page can use the three words, but must define them from W4,
    W14 and W16, not from the book.

23. **100% is the wrong reliability target.** The SRE book: for basically everything, 100% is the
    wrong target, because users cannot tell the difference at the extreme and other systems on
    the path are less reliable (W12). `[verified]` Useful to show a quality is a chosen level,
    not a maximum. Taught fully at a later step.

### 2.5 Where it goes wrong

24. **Deciding everything up front, or one person deciding everything.** Fowler contrasts the
    architect who makes all the important decisions with one who collaborates, mentors and
    removes irreversibility, and gives the rule of thumb that an architect's value is inversely
    proportional to the number of decisions he or she makes (W1). `[verified]`
25. **Heavy process for reversible decisions.** W13, finding 9. `[verified]`
26. **A document with no trade-offs.** W7, finding 13. `[verified]`
27. **Losing the reason.** W8, finding 15. `[verified]`
28. **Scaling before it is needed.** Matsudaira: investing in scaling before it is needed is
    generally not a smart business proposition, but some forethought saves substantial time later
    (W16). `[verified]`
29. **Trusting the picture.** Brooks on invisibility (W10): any single diagram of software shows
    one of several superimposed structures. `[verified]` `[derived]`: one diagram is never the
    whole design.

### 2.6 The shape of the discipline

No single source read gives a map of the whole field. `[derived]` from the sources above, a
defensible outline is: requirements and constraints first (W10 finding 6, W11); qualities and
their levels (W4, W14, W12); structure, meaning parts and interfaces (W3, W1); trade-offs between
qualities (W14, W16, W5); writing it down for review (W7, W6, W8); expecting failure (W17);
evolving it over years (W5, W20). This ordering is the handbook's own and should be presented as
such, not attributed.

---

## 3. Numbers

Few, by the nature of the topic. None should carry weight on the page.

| Number | Source | Date | Conditions |
|---|---|---|---|
| Expected life span of code varies "by roughly a factor of 100,000" (minutes to decades) | W5 | book, 2020 (year from memory) | The authors' framing, not a measurement |
| "80% of operations issues originate in design and development" | W17 | 2007 | Stated as a long-held belief of the author's teams at one company; not measured in the paper |
| A 10 to 20 year lifetime as the horizon design should serve | W20 | 2015 lecture notes | A teaching assumption |
| "Investment to reduce complexity pays for itself relatively quickly (6-12 months?)" | W20 | 2015 | The author's own question mark; do not cite as a figure |
| Nine quality characteristics | W4 | portal page, footer 2024 | Count on the portal's rendering; edition of the standard not confirmed |
| Six pillars (AWS), five pillars (Azure) | W14, W15 | read 2026-12-24 | Vendor frameworks; counts have changed over time (AWS older material said five, per a search result I did not open) |

No derived arithmetic.

---

## 4. Disagreements and open questions

1. **"Architecture" versus "design".** W3 reports an outward/inward distinction as often cited;
   Fowler (W1) treats architecture as the important part of design and distrusts the split. The
   handbook's term "system design" is defined by none of the sources read. The page should say
   plainly that it uses "system design" for the activity and treats "architecture" as the
   important, hard-to-change part of the result, and that this is a choice of words.
2. **Is architecture the hard-to-change part, or should nothing be hard to change?** Fowler wants
   irreversibility removed (W1); Johnson warns that making everything changeable makes the system
   very complex (W1); Bezos accepts that some decisions are one-way and says to treat them
   differently (W13). These are compatible but pull in different directions.
3. **Reliability is defined three ways.** W4: specified functions, under specified conditions, for
   a specified time. W14: intended function, correctly and consistently, when expected. W16: the
   same data comes back and writes persist. The page must pick one and say so. W4 puts
   availability under reliability; W14 lists it separately.
4. **Scalability is defined two ways.** W14 and W4: ability to handle growth in demand. W16: the
   effort needed to add capacity. Both are worth one sentence.
5. **Where scalability sits.** W4 files it under flexibility, not performance. Vendor frameworks
   file it under performance efficiency (W15 names "Scalability, load testing" as that pillar's
   concern). `[verified]`
6. **Up-front design versus evolution.** W6 and W7 describe a document before coding; W8 says not
   all decisions are made at once or at the start; W20 says the architecture cannot be got right
   the first time. The reconciliation (decide the hard-to-reverse things carefully, leave the
   rest open) is `[derived]`.
7. **Not verified:** the edition and year of the standard behind W3 and W4; the DDIA definitions
   (B1); the SEI definition (F1); Parnas's own wording (F2); the "Decide What Matters" chapter
   (W19); chapter
   authors and years marked "from memory" in the log.

---

## 5. Further reading picks

| Pick | Length | Why |
|---|---|---|
| Fowler, "Who Needs an Architect?" (W1) | 3 pages | The shortest good account of why design is "the important, hard-to-change stuff". Free from the author. |
| Lampson, "Hints for Computer System Design" (W9) | 27 pages in the PDF read | The classic on how system design differs from algorithm design. Only the introduction was read here. |
| Ubl, "Design Docs at Google" (W7) | the page states "11 minute read" | What the artefact is and when not to write one. |
| Software Engineering at Google, ch. 1 (W5) | one long chapter, about 9,000 words in the extracted text | Time, scale and trade-offs as the difference from programming. Free online. |
| Brooks, "No Silver Bullet" (W10) | about 8,000 words in the extracted text | Why the conceptual design is the hard part. Free as the author's department report. |
| Nygard, "Documenting Architecture Decisions" (W8) | short post, about 1,400 words in the extracted text | The smallest useful artefact: one decision, its context and its consequences. |

---

## 6. Could not source

- **The SEI's definition of software architecture.** The SEI library page refused the request
  (F1). Nothing from the SEI is cited for this page.
- **Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules".** The publisher
  returned 403 (F2). Only a one-line mention in Ousterhout's notes (W20) was read.
- **DDIA chapter 1 (reliability, scalability, maintainability definitions).** No legitimately free
  excerpt found; landing page only (W21). The book is at `model memory` and supports no claim.
- **The text of ISO/IEC/IEEE 42010 and ISO/IEC 25010 themselves.** Paid standards. Only the
  42010 website's page and a portal's rendering of 25010 were read; editions not confirmed.
- **"A Philosophy of Software Design" beyond the free extract and lecture notes.** In particular
  its definition of complexity and the "Decide What Matters" chapter.
- **Any measured figure for how much cheaper a design problem is to fix early.** Sources assert
  the direction only (W5, W7).
- **A single authoritative map of the discipline.** None of the sources read offers one; the
  outline in 2.6 is derived.
- **Software Architecture in Practice** and any definition from it.
