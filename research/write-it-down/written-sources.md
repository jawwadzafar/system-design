# Research notes: "How do you write a design down?" (written sources)

Slug: `write-it-down`. Path step 7. Format: foundation. Researcher pass over written sources
(first-party engineering articles, official process documents and templates, one shareholder
letter). Talks, transcripts and first-party accounts are in `talks-and-incidents.md` in this
folder. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page was downloaded with a plain request and converted to plain
text (`w3m`); raw Markdown files were read as they are. I read the text itself, not a summarising
tool's digest. A web search tool was used only to find addresses. Figures and diagrams were not
seen. No site refused a request in this pass except where a row says so, and nothing was tried to
get round a failure.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source. Supports no claim.
- `[derived]`: my own inference from verified passages.

Short quotations below are **for the fact checker to match against the source, not for the page**.
Each is under 25 words.

**Not repeated here.** Earlier steps already read these; this file points to them and adds only
what this page needs:

- `research/what-is-system-design/written-sources.md` rows W6 (Software Engineering at Google,
  ch. 10), W7 (Ubl), W8 (Nygard). This pass re-read Ubl and Nygard in full, because this page
  rests on their detail; the rows below (W1, W2) record that fuller read.
- `research/design-method/written-sources.md` rows W9 and W10 (Rust RFC README and template),
  W11 (Oxide RFD 1), W12 (Squarespace, "Yes, if"), W13 and W14 (arc42), W7 and W8 (Amazon's
  "working backwards" press release and FAQ). This pass read the Rust template in full, RFD 1 in
  full, and the Squarespace review passages again; see W5 to W8 and W12 below.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Design Docs at Google | Malte Ubl | published 06 Jul 2020 (on the page) | https://www.industrialempathy.com/posts/design-docs-at-google/ | 1 | full text read | The whole article, opening to "Conclusions". The page states "11 minute read". Two images were not seen (their alt text was read). The reader comments under the article were skimmed and are not used. |
| W2 | Documenting Architecture Decisions | Michael Nygard | 15 Nov 2011 (on the page) | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions | 2 | full text read | The whole post, including "Experience Report". About 1,000 words of body text. |
| W3 | Architectural Decision Records (home page of the ADR GitHub organisation) and its "ADR Templates" page | the `adr` GitHub organisation (maintainers not named in the text read) | living pages | https://adr.github.io/ and https://adr.github.io/adr-templates/ | 2 | full text read (home page); partial read (templates page: the MADR, Nygard, Y-statement and "Other ADR templates" entries, not the rest) | Definitions, aims, background list; the template comparison. |
| W4 | MADR: Markdown Architectural Decision Records (project page) and the MADR template file | MADR project (the page credits a 2018 scientific publication; authors not captured) | page news runs 2018 to 2024; MADR 4.0.0 released 2024-09-17 (on the page) | https://adr.github.io/madr/ and https://github.com/adr/madr/blob/develop/template/adr-template.md | 2 | partial read (project page: opening, News, Overview, Example, start of "Applying MADR"); full text read (template file, development version) | The template was read as raw Markdown, every heading and prompt. It is the version under development, not the 4.0.0 release. |
| W5 | RFD 1: Requests for Discussion | Jess Frazelle, Bryan Cantrill (Oxide Computer Company) | undated on the page; its references are dated 2020 and 2024 | https://rfd.shared.oxide.computer/rfd/0001 | 1 | full text read | The whole document, including life-cycle, tooling and labels. Raises the `design-method` W11 partial read. |
| W6 | Rust RFC template, `0000-template.md` | The Rust project | living document | https://github.com/rust-lang/rfcs/blob/master/0000-template.md | 1 | full text read | Every heading and all prose under it (the earlier step read headings and bullets only). |
| W7 | Rust RFCs: README of `rust-lang/rfcs` | The Rust project | living document | https://github.com/rust-lang/rfcs (raw README) | 1 | partial read | Opening, "When you need to follow this process", "Before creating an RFC", "What the process is" in full (including the final comment period), start of "The RFC life-cycle". Not read: reviewing, implementing, postponement, licence. |
| W8 | 2017 Letter to Shareholders | Jeff Bezos (Amazon) | page says "Published: April 18, 2018" | https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders | 1 | partial read | The sections "Six-Page Narratives", "Skill" and "Benefits of High Standards" in full. Not read: the rest of the letter (business results). |
| W9 | arc42 overview and arc42 docs, section 9 "Architecture Decisions" | arc42 (Gernot Starke, Peter Hruschka) | footer 2003 to 2026 | https://arc42.org/overview and https://docs.arc42.org/section-9/ | 2 | full text read (overview; same page as `design-method` W14); partial read (section 9: Content, Motivation, Form, Background, the Nygard table; not the tips below it) | The twelve sections with their one-line purposes; the decision section. |
| W10 | Companies Using RFCs or Design Docs and Examples of These | Gergely Orosz | page metadata: published 2022-06-21; shown date 2024-02-07 | https://blog.pragmaticengineer.com/rfcs-and-design-docs/ | 2 (a collector of first-party templates; his Uber account is first party) | partial read | Opening, and the entries for Google, Uber, Sourcegraph, HashiCorp, SoundCloud, RazorPay, Monzo, Couchbase, incident.io, RiskLedger, start of Stedi. Not read: the remaining company list. One image (a company chart) was not seen. |
| W11 | Scaling Engineering Teams via RFCs: Writing Things Down | Gergely Orosz (writing about Uber, where he then worked) | page metadata: published 2018-10-03; shown date 2022-09-21 | https://blog.pragmaticengineer.com/scaling-engineering-teams-via-writing-things-down-rfcs/ | 1 for his own account of Uber | partial read | From the opening to the start of the "Backend" template list: the five steps, "The power of writing things down", "Reviewers and spreading knowledge", "Tailoring the process via iteration". Not read: the template lists (they are repeated in W10) and the closing. |
| W12 | The Power of "Yes, if": Iterating on our RFC Process | Tanya Reilly (Squarespace) | 11 Sep 2019 (day and month on the page; year from the URL) | https://engineering.squarespace.com/blog/2019/the-power-of-yes-if | 1 | partial read | Opening, "Opinionated RFC template" (start), "Architecture Review" in full. Same source as `design-method` W12; this pass read the review section in full. |
| W13 | Lightweight Architecture Decision Records (Technology Radar entry) | Thoughtworks | entry published 07 Nov 2016; last updated 15 May 2018 (on the page) | https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records | 2 | full text read | All four dated assessments on the entry and the "not on the current edition" notice. |
| W14 | Architecture Decision Record (bliki entry) | Martin Fowler | 24 March 2026 (on the page) | https://martinfowler.com/bliki/ArchitectureDecisionRecord.html | 2 | full text read | The whole entry down to "Further Reading". The further-reading list itself was not read. |
| W15 | Architectural decision record process (AWS Prescriptive Guidance) | Amazon Web Services (authors not captured) | undated in what I read | https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html | 1 (official guidance) | partial read | "ADR contents" and "ADR adoption process" in full; the start of "ADR review process". Two process diagrams were not seen. |
| W16 | Proposing Changes to Go (README of `golang/proposal`) and the design document template | The Go project | living documents | https://github.com/golang/proposal (README) and https://github.com/golang/proposal/blob/master/design/TEMPLATE.md | 1 | partial read (README: Introduction, "The Proposal Process", Goals, Definitions, Scope, "Design Documents"); full text read (template) | The four-step process and the rules for design docs; the whole template. |
| W17 | Kubernetes Enhancement Proposal (KEP) template | Kubernetes project | living document | https://github.com/kubernetes/enhancements/blob/master/keps/NNNN-kep-template/README.md | 1 | partial read | The heading outline only (every heading to the end of the file). The guidance prose under the headings was not read. |
| W18 | PEP 1: PEP Purpose and Guidelines | Python project (authors not captured) | living document | https://peps.python.org/pep-0001/ | 1 | partial read | Only the list "What belongs in a successful PEP?", items 1 to 9. |
| W19 | Scaling the Practice of Architecture, Conversationally | Andrew Harmel-Law (on martinfowler.com) | 15 December 2021 (on the page) | https://martinfowler.com/articles/scaling-architecture-conversationally.html | 2 | partial read | Only the two paragraphs on lightweight ADRs as a thinking checklist and on recording advice, plus the list of the four supporting elements. |
| W20 | Model documents: Rust RFC 2094 "Non-lexical lifetimes"; Go proposal 12914 "Monotonic Elapsed Time Measurements in Go" | Rust project; Go project (authors not captured) | not captured | https://github.com/rust-lang/rfcs/blob/master/text/2094-nll.md and https://github.com/golang/proposal/blob/master/design/12914-monotonic.md | 1 | abstract only (heading outlines) | Only the heading structure of each, to confirm they exist, are public and follow their templates. Their content was not read, so they are suggestions for a reader and support no claim. |
| W21 | A Tool for Discussion | Ben Leonard (Oxide) | 2 Feb 2023 (on the page) | https://oxide.computer/blog/a-tool-for-discussion | 1 | partial read | The opening five paragraphs and the "Inline PR discussion" section. Not read: the rest of the feature tour. |
| W22 | Love Unrequited: The Story of Architecture, Agile, and How Architecture Decision Records Brought Them Together | Michael Keeling | IEEE Software vol. 39 no. 4, 2022 (as listed on W3) | https://ieeexplore.ieee.org/document/9801811 | 2 | could not access | The publisher's page returned an empty body (status 202, no text). Not retried another way. No author-hosted copy was looked for beyond the link on W3, which goes to the same publisher. |
| W23 | Painless Functional Specifications, Part 2: What's a Spec? | Joel Spolsky | 2000 (from memory) | joelonsoftware.com (address guessed from memory) | 2 | could not access | "Page not found" at the address I guessed, so this shows nothing about the article. Dropped. |
| W24 | Working Backwards (book) | Colin Bryar, Bill Carr | 2021 | not fetched | 2 | model memory | Nothing opened in this pass. The Amazon-republished excerpt is `design-method` W8. The book's chapter on narratives supports no claim here. |

Not used as support: `cockroachdb` RFC README (the file at the address I tried is a 19-word
pointer; nothing learned).

---

## 2. Findings

Grouped to the foundation anatomy: why this matters, the idea, how to do it, a worked example
(material only), where it goes wrong.

### 2.1 Why write a design down at all

1. **Writing is where the design gets tested, before code makes changes dear.** Ubl lists what a
   design doc does beyond recording: "Early identification of design issues when making changes is
   still cheap", consensus, cross-cutting concerns, spreading senior engineers' knowledge,
   organisational memory. (W1) `[verified: read in source]`
2. **Writing exposes disagreement that talk hides.** Orosz on Uber: when a team writes the plan
   down, objections such as "This is not what I meant when we talked" surface before the work is
   half done. (W11) `[verified: read in source]` Fowler makes the same point for decision records:
   writing "often surfaces different points of view". (W14) `[verified: read in source]`
3. **The reason for a decision is the thing that gets lost.** Nygard: "One of the hardest things to
   track during the life of a project is the motivation behind certain decisions." A newcomer who
   lacks the reason can only "Blindly accept the decision" or "Blindly change it", and both can
   hurt. (W2) `[verified: read in source]` arc42 repeats it: teams know the decision because it is
   visible in code but "miss the motivation behind that decision". (W9)
   `[verified: read in source]`
4. **Large documents are neither read nor kept up to date.** Nygard: "Large documents are never
   kept up to date. Small, modular documents have at least a chance at being updated." (W2)
   `[verified: read in source]` This is the argument for the small record as the unit.
5. **Writing has a real cost, so it is a choice.** Ubl: "Writing design docs is overhead." The test
   is whether the solution is ambiguous, through problem or solution complexity; if it is not,
   there is little value. A doc that is really an implementation manual, with no trade-offs,
   should have been code. (W1) `[verified: read in source]` His closing checklist has five
   questions and says a doc is probably right "If you answer yes to 3 or more". (W1)
   `[verified: read in source]`

### 2.2 The idea: two artefacts, one long and one short

6. **A design document** is, in Ubl's words, a "relatively informal" document the authors write
   "before they embark on the coding project", recording "the high level implementation strategy
   and key design decisions with emphasis on the trade-offs". (W1) `[verified: read in source]`
7. **A decision record** captures one decision. Nygard: "Each record describes a set of forces and
   a single decision in response to those forces." (W2) The ADR organisation: an ADR "captures a
   single AD and its rationale", and a project's collection of them is its "decision log". (W3)
   `[verified: read in source]`
8. **Which decisions earn a record.** Nygard: those that "affect the structure, non-functional
   characteristics, dependencies, interfaces, or construction techniques". (W2) arc42 and AWS
   repeat that list nearly word for word, crediting Nygard. (W9, W15)
   `[verified: read in source]` MADR is looser: "Do not take the term 'architecture' too
   seriously"; any important decision can be captured. (W4) `[verified: read in source]`
9. **The two fit together.** `[derived]` A design doc is written once, before the build, for a
   whole change; decision records accumulate, one per decision, for the life of the system. Ubl
   notes design docs in practice end up like a constitution "with a bunch of amendments" (W1);
   decision records make that amendment pattern the rule: an accepted record is not edited, it is
   superseded (W2, W14). Nygard adds that the consequences of one record "are very likely to
   become the context for subsequent ADRs". (W2) `[verified: read in source]`

### 2.3 What a design document contains, and in what order

10. **Ubl's anatomy, in his order** (W1) `[verified: read in source]`:
    - *Context and scope*: a rough overview of the landscape and what is being built. "This isn't
      a requirements doc. Keep it succinct!" Objective background facts only.
    - *Goals and non-goals*: a short bullet list. Non-goals are not negated goals; they are "things
      that could reasonably be goals, but are explicitly chosen not to be goals". His example is
      ACID compliance for a database.
    - *The actual design*: overview first, then detail. Recurring parts: a system-context diagram,
      APIs (sketched, not pasted), data storage (rough form, not full schemas), and code or
      pseudo-code only "where novel algorithms are described". "The design doc is the place to
      write down the trade-offs you made".
    - *Alternatives considered*: "one of the most important ones", because it shows why the
      selected solution is best given the goals.
    - *Cross-cutting concerns*: security, privacy, observability; the organisation standardises
      the list.
    He states "Rule #1": write the doc "in whatever form makes the most sense for the particular
    project". The structure is a habit, not a rule.
11. **Other public templates agree on the core and differ at the edges.** `[verified: read in
    source]` for each list; the comparison is `[derived]`.
    - Rust RFC (W6): Summary, Motivation, Guide-level explanation, Reference-level explanation,
      Drawbacks, Rationale and alternatives, Prior art, Unresolved questions, Future
      possibilities. Motivation "is one of the most important sections of any RFC". Drawbacks is
      one line: "Why should we *not* do this?"
    - Go design doc (W16): Abstract, Background, Proposal, Rationale, Compatibility,
      Implementation, Open issues.
    - Kubernetes KEP (W17, headings only): Summary, Motivation with Goals and Non-Goals, Proposal
      with Risks and Mitigations, Design Details with Test Plan and Graduation Criteria, a
      Production Readiness Review Questionnaire (feature enablement and rollback; rollout, upgrade
      and rollback planning; monitoring; dependencies; scalability; troubleshooting), Drawbacks,
      Alternatives.
    - PEP 1 (W18): Preamble, Abstract ("~200 word"), Motivation, Specification, Rationale,
      Backwards Compatibility, Security Implications, How to Teach This, Reference Implementation.
    - Uber's backend template as Orosz reports it (W10): approvers, abstract, architecture
      changes, service SLAs, service dependencies, load and performance testing, multi data-centre
      concerns, security, testing and rollout, metrics and monitoring, customer support.
    - Monzo, as Orosz reports it (W10): why now, goals and non-goals, client API, internal
      tooling, legal and privacy, "Risks (must have!)", observability and graceful degradation,
      "What we still do not know".
    - RazorPay, as Orosz reports it (W10): Summary, Motivation, Detailed design,
      Drawbacks/constraints, Alternatives, Adoption strategy, Open questions.
    - Oxide RFD 1 (W5) prescribes no section list; it asks an RFD to document the viable options
      with benefits and drawbacks, the reasoning "including data and references wherever
      possible", and the determination.
12. **The common spine** `[derived]` from items 10 and 11: (a) summary; (b) context or background
    or motivation; (c) goals and non-goals; (d) the design itself; (e) alternatives and why they
    lost; (f) drawbacks or risks; (g) open questions; (h) rollout, testing and operation. Every
    template read has (b), (d) and (e) in some form. Non-goals appear by name in Ubl, the KEP and
    Monzo. Risks appear by name in the KEP and Monzo, as "Drawbacks" in Rust and RazorPay, and
    are absent as a named section in Ubl. Open questions appear in Rust, Go, RazorPay and Monzo,
    and not in Ubl. Rollout appears in the KEP, Uber and RazorPay, and not in Ubl or Rust. So the
    eight-part order in this page's brief is a fair synthesis, but no single source gives exactly
    that list, and the page must not attribute the full list to Google or to Ubl.
13. **Requirements and numbers.** `[derived]` No template read has a section called "requirements
    and numbers". Ubl folds requirements into goals and non-goals: "given the context (facts),
    goals and non-goals (requirements)". (W1) `[verified: read in source]` Uber's template has
    "Service SLAs" and "Load & performance testing" (W10); the KEP questionnaire asks "What are
    the reasonable SLOs" (W17, heading read). The page can place the estimates and targets from
    steps 2 to 4 under goals or in their own short section, and should say that placement is this
    handbook's choice.
14. **Write the alternatives honestly.** Rust's process notes that RFCs that "are disingenuous
    about the drawbacks or alternatives tend to be poorly-received". (W7)
    `[verified: read in source]`
15. **Put the important thing first.** Fowler recommends an "inverted pyramid" for decision
    records: most important material at the start, details later. (W14)
    `[verified: read in source]` Rust's template starts with a one-paragraph summary (W6); Go's
    with an abstract (W16).

### 2.4 How long, who reads it, and when

16. **Length.** Ubl: docs should be "short enough to actually be read by busy people"; for a
    larger project "around 10-20ish pages"; and "a 1-3 page 'mini design doc'" is fine for
    incremental work. Beyond that, split the problem. (W1) `[verified: read in source]` Amazon's
    narrative memos are six pages. (W8) `[verified: read in source]` A decision record: Nygard
    "one or two pages" (W2); Fowler "typically a single page" (W14). `[verified: read in source]`
17. **How long it takes.** Bezos: people wrongly believe a six-page memo "can be written in one or
    two days or even a few hours, when really it might take a week or more". Great memos are
    rewritten, shared with colleagues, set aside and edited again. (W8)
    `[verified: read in source]` Orosz says the opposite for a plan a team already agrees on:
    someone "should be able to do this in a few hours". (W11) `[verified: read in source]` The
    two are about different documents; see section 4.
18. **Readers, by time.** `[derived]` from W1, W2, W11: (a) the author, while writing; (b) close
    teammates during rapid iteration; (c) a wider or more senior group at review; (d) the future
    maintainer. Ubl: engineers meeting an unfamiliar system often first ask "Where is the design
    doc?" (W1) Nygard: write each ADR "as if it is a conversation with a future developer". (W2)
    `[verified: read in source]`
19. **Amazon's reading practice.** "We silently read one at the beginning of each meeting in a
    kind of 'study hall.'" No slide presentations. Memos carry no author names: "the memo is from
    the whole team." (W8) `[verified: read in source]` This is a narrative for business and
    product decisions in general, not a technical design template; the letter gives no section
    list.
20. **Prose over fragments.** Nygard asks for "full sentences organized into paragraphs"; bullets
    are for visual style only. (W2) Bezos: "narratively structured" memos in place of slides.
    (W8) `[verified: read in source]`
21. **Lifecycle of a design doc.** Ubl's four steps: creation and rapid iteration; review (maybe
    several rounds); implementation and iteration; maintenance and learning. During
    implementation, update the doc when reality differs: "If the designed system hasn't shipped
    yet, then definitely update the doc." Afterwards, changes tend to go into new linked
    documents. He advises authors to re-read their own docs "a year or 2 later". (W1)
    `[verified: read in source]`

### 2.5 The decision record as the unit

22. **Nygard's five parts** (W2) `[verified: read in source]`:
    - *Title*: a short noun phrase, numbered, such as "ADR 9: LDAP for Multitenant Integration".
    - *Context*: the forces at play, "technological, political, social, and project local",
      probably in tension, in value-neutral language.
    - *Decision*: full sentences, active voice: "We will …"
    - *Status*: proposed, accepted, or later deprecated or superseded with a reference to the
      replacement.
    - *Consequences*: the resulting context. "All consequences should be listed here, not just
      the 'positive' ones."
    His post lists them in the order title, context, decision, status, consequences, and is itself
    written as an ADR in that order.
23. **Records are numbered and never rewritten.** Nygard: "ADRs will be numbered sequentially and
    monotonically. Numbers will not be reused." A reversed decision is kept and marked superseded.
    (W2) Fowler: once accepted, a record "should never be reopened or changed - instead it should
    be superseded". (W14) `[verified: read in source]`
24. **MADR adds the options.** Its template: Context and Problem Statement; Decision Drivers
    (optional); Considered Options; Decision Outcome with Consequences and an optional
    Confirmation; Pros and Cons of the Options (optional); More Information (optional). Metadata
    holds status, date, decision-makers, consulted, informed. (W4) `[verified: read in source]`
    The ADR organisation's reason: "the considered options with their pros and cons are crucial
    to understand the reasons for choosing a particular design". (W3)
    `[verified: read in source]` MADR's own example record is eight lines: a question, three
    options, and the outcome with a one-clause reason. (W4) `[verified: read in source]`
25. **The one-sentence form.** The Y-statement: "In the context of <use case/user story>, facing
    <concern> we decided for <option> to achieve <quality>, accepting <downside>." (W3)
    `[verified: read in source]` Useful on the page as the smallest honest record.
26. **Fowler's additions.** List "all the serious alternatives that were considered, together with
    their pros and cons"; record the confidence level; name the changes that should make the team
    re-evaluate. (W14) `[verified: read in source]`
27. **A record is also a thinking tool.** Harmel-Law: the template's elements "operate like a
    thinking checklist". (W19) Fowler: the act of writing clarifies thinking, "particularly with
    groups of people". (W14) `[verified: read in source]`

### 2.6 Keeping records with the code

28. **Where.** Nygard: "We will keep ADRs in the project repository under doc/arch/adr-NNN.md", in
    a lightweight markup such as Markdown. (W2) Fowler: a common location is `doc/adr`, one file
    per record, numbered, named for the decision, for example "0001-HTMX-for-active-web-pages".
    (W14) MADR: a folder `docs/decisions`. (W4) `[verified: read in source]` The three sources
    name three different folders; none is a standard.
29. **Why.** Thoughtworks recommends source control "instead of a wiki or website", because the
    records then "provide a record that remains in sync with the code itself". (W13) Fowler: they are then "easily available to those working on the code base" and
    can be "read and diffed just like any code". (W14) `[verified: read in source]`
30. **The objection.** Nygard names it himself: version control makes records "less accessible
    for project managers, client stakeholders, and others"; his answer is that the repository
    host renders Markdown and links can be shared. (W2) Fowler adds two limits: repository
    storage "won't work for ADRs that cover a broader ecosystem than a single code base", and
    some find git too hard for non-developers. (W14) `[verified: read in source]`
31. **Review through the same tool as code.** Oxide keeps RFDs as documents in a repository; each
    is drafted on a branch and discussed "as part of a pull request to be merged". (W5, W21) Rust
    RFCs are submitted and discussed as pull requests. (W7) Go design docs are checked in to the
    proposal repository, and the project asks for one sentence per line "so that comments can be
    made accurately and the diff kept shorter". (W16) `[verified: read in source]` Google does
    the opposite: most design docs are written in a shared document editor with comments. (W1)
    `[verified: read in source]`
32. **Records used at code review.** AWS: when a reviewer finds a change that violates a record,
    the reviewer "asks the author of the code change to update the code, and shares a link to the
    ADR". (W15) `[verified: read in source]`
33. **Thoughtworks' assessment over time.** Trial in Nov 2016 and Mar 2017; Adopt in Nov 2017 and
    May 2018: "For most projects, we see no reason why you wouldn't want to use this technique."
    The entry is marked as no longer on the current edition, which the page says may mean it is
    simply no longer reviewed. (W13) `[verified: read in source]`
34. **State on the document.** Oxide RFDs carry a state: prediscussion, ideation, discussion,
    published, committed, abandoned. "Once an idea has been entirely implemented, it should be in
    the committed state." (W5) `[verified: read in source]` Nygard's status field and MADR's
    status metadata do the same job. (W2, W4)

### 2.7 How a design review works

35. **Two weights of review.** Ubl: the light form is sending the doc to the wider team list, with
    discussion in comment threads; the heavy form is a formal meeting where the author presents
    to senior engineers. Waiting for the heavy form "can significantly slow down the development
    process"; authors can seek the most crucial feedback directly. (W1)
    `[verified: read in source]`
36. **What review is for.** Ubl: the chance "for the combined experience of the organization to be
    incorporated into a design", and its value is that issues surface "relatively early in the
    development lifecycle when it is still relatively cheap to make changes". He also warns:
    reviews are "a dangerous trap of overhead". (W1) `[verified: read in source]`
37. **Name who decides.** Squarespace's template has an "approvers" section: "if the approvers
    don't say yes, we won't start implementing." (W12) Uber's template starts with a list of
    approvers. (W10) Orosz: specify who must read the document and have them confirm in writing.
    (W11) MADR metadata separates decision-makers, consulted and informed. (W4)
    `[verified: read in source]`
38. **A worked review meeting: Squarespace.** A twice-weekly Architecture Review; each major RFC
    gets one hour; no presentation, because attendees are expected to have read the RFC; 50
    minutes of discussion with notes on objections and risks; the final 10 minutes for the
    decision, each person saying whether they are comfortable or what would have to change. "The
    most common response is 'Yes, if you make sure that…'". They aim for rough consensus, not
    unanimity. The notes are linked from the RFC. (W12) `[verified: read in source]`
39. **A worked review meeting: AWS guidance.** The meeting "should start with a dedicated time
    slot to read the ADR"; "On average, 10 to 15 minutes should be enough"; then the owner reads
    out and discusses each comment. Outcomes: accepted, needs rework (stays Proposed), or
    rejected with the reason recorded "to prevent future discussions on the same topic". (W15)
    `[verified: read in source]`
40. **Asynchronous review with a deadline.** Oxide: "As a guideline, 3-5 business days to comment
    on your RFD before merging seems reasonable"; and an RFD should not be merged "if no one else
    has read or commented on it". The author decides when to merge. (W5)
    `[verified: read in source]` Rust: a team member proposes a final comment period with a
    stated disposition (merge, close or postpone); it "lasts ten calendar days"; consensus of all
    participants is not required, but the argument for the disposition must already be clearly
    made. (W7) `[verified: read in source]`
41. **Open to everyone.** Orosz on Uber: plans were sent to all engineers; as the company grew
    this became mailing lists per domain. He reports reviewers on one side of the organisation
    spotting that another team planned to build something similar with a different approach.
    (W11) `[verified: read in source]`
42. **Tone.** Oxide: feedback must be constructive; the author owns which comments to accept.
    (W5) Squarespace introduced its review so the author does not "feel under attack". (W12)
    `[verified: read in source]`
43. **Triage before a full doc.** Go: a brief issue first; discussion ends in accept, decline, or
    "ask for a design doc". "There is no need for a design document at this point." (W16)
    `[verified: read in source]` Rust: talk the idea over before writing; "A hastily-proposed
    RFC can hurt its chances of acceptance." (W7) `[verified: read in source]`

### 2.8 Where it goes wrong (sourced warnings)

44. **The implementation manual.** A doc with no trade-offs or alternatives. (W1)
45. **Pasting schemas and interface definitions.** They are "verbose, contain unnecessary detail
    and quickly get out of date". (W1)
46. **Non-goals written as negated goals**, such as "The system shouldn't crash". (W1)
47. **Too long to be read.** (W1, W2)
48. **Only the good consequences listed.** (W2)
49. **Editing an accepted record** in place, so the log no longer shows what governed the work
    and when. (W14)
50. **Review as a gate that stalls work.** (W1) **Unclear approver.** (W12)
51. **Merged unread.** (W5)
52. **Underestimating the writing time** for a document that must stand on its own. (W8)

All of items 44 to 52 `[verified: read in source]` as warnings the sources give. None of the
sources gives a measured rate for any of them.

### 2.9 Material for the worked example

The page carries the parcel tracker through. No source supplies that example; these are sourced
shapes it can follow. `[derived]`

- A mini design doc of one to three pages (W1) with Ubl's sections plus risks, open questions and
  rollout (item 12).
- One decision record in Nygard's five parts (item 22), optionally with MADR's considered options
  (item 24), stored as a numbered Markdown file in the repository (item 28).
- A review modelled on items 38 to 40: named approvers, a comment window of a few working days,
  one meeting that starts with silent reading.

---

## 3. Numbers

Only numbers a source states. Each is a practice or guideline of the named organisation, not a
measurement.

| Number | Source | Date | Conditions |
|--------|--------|------|------------|
| "around 10-20ish pages" for a larger project's design doc; "1-3 page" mini design doc | Ubl (W1) | 2020 | His description of practice at Google; a sweet spot, not a rule. |
| "yes to 3 or more" of five questions means a design doc is probably worth writing | Ubl (W1) | 2020 | His own heuristic. |
| Six-page narrative memos; a great one "probably should take a week or more" | Bezos (W8) | letter for 2017, published 18 Apr 2018 | Amazon's meeting memos in general, not technical designs specifically. |
| An ADR is "one or two pages long" | Nygard (W2) | 2011 | His proposal. |
| An ADR is "typically a single page" | Fowler (W14) | 2026 | His advice. |
| "six to ten developers" rotated through projects using ADRs since "early August" | Nygard (W2) | Nov 2011 | His firm's experience over about three months; a small sample, self-reported. |
| "3-5 business days" to comment before merging | Oxide RFD 1 (W5) | undated | A guideline; the author may choose otherwise. |
| Final comment period "lasts ten calendar days" | Rust README (W7) | living document | Chosen so that it is "open for at least 5 business days". |
| Twice-weekly review; one hour per major RFC; 50 minutes discussion and 10 minutes decision | Squarespace (W12) | 2019 | Their Architecture Review as described then. |
| Reading slot of "10 to 15 minutes" at the start of an ADR review | AWS Prescriptive Guidance (W15) | undated | Guidance, stated as an average. |
| Abstract of "~200 word" | PEP 1 (W18) | living document | For Python enhancement proposals. |
| Radar ring: Trial (Nov 2016, Mar 2017), Adopt (Nov 2017, May 2018) | Thoughtworks (W13) | 2016 to 2018 | Their published opinion; entry no longer reviewed. |

Derived arithmetic: none needed. The page's own example may state a page count for the parcel
tracker document; that would be the handbook's choice, labelled as such.

---

## 4. Disagreements and open questions

- **How long.** Ubl's 10 to 20 pages, Amazon's six, Nygard's one or two per decision. These are
  different artefacts (a system design, a meeting memo, one decision), so they do not truly
  conflict, but the page should not quote one number as "the" length.
- **How long to write.** Bezos says a week or more; Orosz says a few hours when the team already
  agrees. Different documents and different bars. Unresolved by any source that compares them.
- **Shared editor or repository.** Google mostly uses a shared document editor (W1). Nygard,
  Thoughtworks, Fowler, Oxide, Rust and Go keep the text in version control (W2, W13, W14, W5,
  W7, W16). Nygard and Fowler both record the cost to non-developers. The brief asks the page to
  teach "records with the code"; it should present the other practice as real.
- **Edit or supersede.** Ubl advises updating a design doc while the system has not shipped (W1).
  Nygard and Fowler say an accepted decision record is never edited, only superseded (W2, W14).
  Oxide allows changes to a published RFD through new pull requests (W5). Consistent if read as:
  a design doc is a working paper until shipping, a decision record is a log entry.
- **Are alternatives part of the minimum record?** Nygard's five parts have no "options" section;
  MADR and Fowler say the options are essential (W3, W4, W14).
- **Who decides.** Named approvers (Squarespace, Uber); the author after a comment window
  (Oxide); a team by rough consensus with a formal comment period (Rust). No source ranks these.
- **Where "requirements and numbers" go.** No template read has that section by that name (see
  item 13).
- **Status of the Thoughtworks recommendation.** The last assessment is from May 2018. Whether
  Thoughtworks holds the same view now was not established.
- **Not verified:** the publication year of RFD 1 (the companion blog post address appeared in a
  search listing dated 24 Jul 2020, which I did not open as its own source); the authorship of
  the MADR paper; anything about how Amazon structures a technical design narrative, since the
  letter describes memos only in general.

---

## 5. Further reading picks

1. **Malte Ubl, "Design Docs at Google"** (W1). The page states an 11 minute read. The single
   best description of what goes in a design document and when not to write one.
2. **Michael Nygard, "Documenting Architecture Decisions"** (W2). About 1,000 words. The original
   decision record, written as one.
3. **Tanya Reilly, "The Power of 'Yes, if'"** (W12). About 2,000 words in the extracted text. The
   clearest first-party account of running a design review that authors do not dread.
4. **Oxide, "RFD 1: Requests for Discussion"** (W5). About 3,000 words. A whole process, with
   states and a comment window, published by the company that uses it. Many of Oxide's later RFDs
   are public on the same site and serve as worked models; I did not read any of them.
5. **The Rust RFC template** (W6). About 900 words. A template whose prompts teach: "Why should
   we *not* do this?"
6. **Martin Fowler, "Architecture Decision Record"** (W14). Under 1,000 words. A current summary
   of the practice, including the limits of keeping records in a repository.

Model documents a reader can open (existence and outline confirmed, content not read): Rust RFC
2094 on non-lexical lifetimes and Go proposal 12914 on monotonic time (W20).

---

## Could not source

- **A first-party description of how Amazon structures a technical design narrative** (sections,
  appendices). The shareholder letter covers the six-page memo and silent reading only.
- **Keeling, "Love Unrequited" (IEEE Software, 2022)**: the publisher's page returned no text.
  Logged `could not access`; not worked around.
- **Any measurement** that design docs or decision records reduce defects, rework or onboarding
  time. Every benefit above is a practitioner's report. Nygard's "six to ten developers" is the
  only count found, and it is anecdotal.
- **A real, public design document for a networked service** (as opposed to a language or
  toolchain change) read in full. The Rust and Go examples were confirmed by outline only, and
  the public Oxide RFDs were not opened.
- **Google's internal design doc template itself.** Only Ubl's description of it was read.
- **Uber's, Monzo's and RazorPay's templates first hand.** They are reported by Orosz (W10), who
  worked at Uber; the Monzo and RazorPay lists are his summary of documents I did not open.
- **Spolsky's functional specification articles**: the guessed address did not serve the page.
- **Bryar and Carr, *Working Backwards*** (paid book): not opened; `model memory` only.
