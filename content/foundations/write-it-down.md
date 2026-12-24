---
title: "How do you write a design down?"
slug: write-it-down
type: foundation
stage: foundations
learned:
  - "Outline a design document in eight parts, and say what each part lets a reader check."
  - "Write a decision record with its context, options, decision, status and consequences, and supersede it instead of editing it."
  - "Run a design review with a named decider, a comment window and a meeting that starts with reading."
summary: "Write a short design document for review before the build, and keep one small, numbered record for each decision with the code; an accepted record is replaced, never edited."
minutes: 13
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/write-it-down/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/write-it-down/comprehension-1.md
last_reviewed: 2026-12-24
---

# How do you write a design down?

## The short version

**Write a design as two things.** A **design document**, written before the
build, sets out the problem, the goals with their numbers, the design, the
alternatives you rejected and why, the risks, the open questions and the
rollout. It exists to be reviewed, so keep it short.

A **decision record** is one page for one decision: its context, the
decision, its status and its consequences. Keep records with the code. Once
one is accepted, never edit it. Replace it.

People who work this way argue for it from experience. Nobody we read has
measured the benefit.

## Why this matters

[Step 6](design-method.md) left you with a framing, estimates, sketches and
a log of decisions. While those stay in your notebook, two things go
wrong. Writing them down has a cost too.

### People agree until it is written

Gergely Orosz, an engineer writing about Uber, where he then worked,
describes what happens when a team writes its plan down. Objections of the
kind "this is not what I meant when we talked" come out before the work is
half done. Uber sent each plan to every engineer. He reports reviewers in
one part of the organisation seeing that another team planned something
similar to what they had built, with a very different approach.

### The reason goes missing

[Step 1](what-is-system-design.md) gave Michael Nygard's point: without the
reason, a newcomer can only keep a decision blindly or change it blindly.
arc42, a published template for describing architecture, says why the
reason is the part that goes. A team knows the decision, since it is
visible in the code. The motivation is not.

Bryan Cantrill of Oxide, a computer company, adds in a short video that the
reason behind a decision sometimes stops being true. Only a written reason
lets someone see that.

### It is not free

Malte Ubl, an engineer writing on his own site about design documents at
Google, is blunt: "Writing design docs is overhead." His test is whether
the solution is ambiguous, which happens when the problem or the solution
is complex. If only one solution is sensible, the document adds little.

Every benefit above is a practitioner's report. We found no measurement
showing that design documents or decision records reduce defects, rework or
the time a newcomer needs. We found no incident report that names a missing
document as its cause.

## The idea

### You already write most of this, in scattered places

You explain a change in a pull request. You answer "why is it built this
way?" in a chat thread, and again a year later. Writing a design down puts
those explanations in two known places: one before the build, one kept
after it.

### A design document is a working paper for review

Ubl describes a design document as a fairly informal document written
before coding starts. It records the high-level approach and the key
decisions, with emphasis on the trade-offs.

It has four kinds of reader, in order of time:

- **You.** Cantrill says that writing his thinking down made it much more
  rigorous.
- **Your close colleagues**, while the design is still changing quickly.
- **Reviewers**, a wider and often more senior group.
- **Whoever maintains the system later.** Ubl says engineers meeting an
  unfamiliar system often ask first where its design document is.

A design document is allowed to change. Ubl says to update it when reality
differs, as long as the system has not shipped. In practice, he adds, changes often go into new documents; he advises linking to them.

### A decision record is a log entry

A long document goes stale. Nygard, in his 2011 post on recording
decisions, writes: "Large documents are never kept up to date." His answer
is a small document for each decision, describing a set of forces and one
decision made in response. It is known as an **architecture decision
record** (ADR). A project's records together are its **decision log**.

Nygard numbers the records in order and never reuses a number. A decision
that is later reversed stays in the log, marked **superseded**, with a
pointer to the record that replaced it. Martin Fowler, who writes on
software architecture, states the rule: once accepted, a record is never
reopened or changed. It is superseded.

![A design recorded in two forms, read from the top. First, one design document, written before the build: a working paper, updated until the system ships. Review turns its decisions into decision records, one for each decision, kept with the code. Record 1 is marked superseded by record 3. Record 2 is accepted. Record 3 is accepted and replaces record 1. Records are added and none is rewritten.](../assets/write-it-down/two-artefacts.svg)

*The document is edited until the system ships. The log only grows.*

Fowler's reason: the log then shows each decision and how long it governed the work. A 2022 podcast host adds that a record is dated and names who was involved, so a year later a team can judge a decision against its situation. An edited record no longer shows that situation. That last step is ours.

### Records live with the code, though not everywhere

Thoughtworks, in its published Technology Radar, recommended keeping
records in source control and not in a wiki, so that they stay in step with
the code. Fowler adds that they are then at hand for the people working on the code and, in plain markup, can be read and compared like code.

Nygard names the objection himself: people outside the team find a
repository harder to reach. Fowler adds that one repository cannot hold
decisions that span several codebases. And practice differs. Ubl reports
that most design documents at Google are written in a shared document
editor. Open GI, a company whose engineers described their records in a 2025 conference talk, moved them from wiki pages to work items in its work-tracking tool.

## How to do it

The steps and their order are ours.

1. **Decide whether to write one.** Use Ubl's test. If only one solution is
   sensible, write the code.
2. **Write the document in eight parts.** The table below gives them. Start
   with the conclusion: Rust, the programming language project, opens its
   proposal template with a one-paragraph summary, and the Go language
   project its template with an abstract.
3. **Cut it to a length that gets read.** Ubl puts a larger project's
   document at around 10 to 20 pages, and incremental work at 1 to 3. Past
   that, he says, split the problem. These are one engineer's figures for
   one company, not a rule.
4. **Name who decides, and by when.** Squarespace, a website-building
   company, lists approvers on each proposal: without their yes, the work
   does not start. Oxide, which keeps its documents in a repository,
   suggests three to five working days for comments, and says not to
   merge a document nobody else has read.
5. **Meet only to decide, and start by reading.** Amazon Web Services
   (AWS), in its guidance on decision records, opens the meeting with 10 to 15 minutes of reading. Squarespace gives a major proposal
   one hour: no presentation, 50 minutes of discussion, then 10 in which
   each person says whether they are comfortable or what would have to
   change. Its aim is rough consensus, not unanimity. The usual answer is
   a yes with a condition attached. In our version the approvers of step 4 give
   the answer; the room informs it.
6. **Write the outcome down.** AWS names three: accepted, needs rework, or
   rejected, with the reason recorded so the argument is not held again.
   Write it at the top of the document that was reviewed.
7. **Record each accepted decision.** One numbered file for each, in the
   repository. A decision is a change to the design
   that something forced: one entry of step 6's log. A rejected
   alternative is an option inside a record, not a record of its own. A
   later decision that needs no document is reviewed as a record, which
   is what the status "proposed" is for.

![A design review, read from the top. Name who decides: the approvers, on the document. Collect written comments for three to five working days. Meet to read, discuss and decide, with the reading first. Three outcomes follow. Accepted: write the decision records. Needs rework: revise, then collect comments again. Rejected: record the reason.](../assets/write-it-down/review-flow.svg)

*Steps 4 to 7 as one review, put together from three organisations' practices.*

### The eight parts of a design document

No single source gives this list. It is our synthesis of the templates we
read.

| Part | What a reader checks with it | Where it comes from |
|---|---|---|
| 1. Context | Whether they understand the problem. Facts only, and short | Ubl. Rust calls it motivation, Go background |
| 2. Goals and non-goals | What counts as success. A **non-goal** could reasonably be a goal and is ruled out on purpose | Ubl, and the Kubernetes project's template |
| 3. Requirements with numbers | Whether the design is big enough and good enough: the estimates and targets of steps 2 to 4 | Our placement. Ubl folds requirements into goals |
| 4. The design | What will be built: an overview, then detail, with the trade-offs made | All four outlines we compared |
| 5. Alternatives | Why this design and not another | Ubl, Rust, Kubernetes |
| 6. Risks | What could go wrong, and why not to do this at all | Kubernetes by name. Rust calls them drawbacks. Ubl has no such section |
| 7. Open questions | Where the author wants help | Rust and Go. Not in Ubl |
| 8. Rollout | How it goes into service, is tested and watched, and is undone | Kubernetes. Not in Ubl or Rust |

Ubl calls the alternatives section one of the most important, since it
shows why the chosen design is best for the goals. His first rule,
though, is to write the document in whatever form suits the project. Part
4 needs a picture, which step 8, on drawing a system, teaches.

### The five parts of a decision record

Nygard's record has a **title**, a short numbered phrase; the **context**,
the forces in play, stated neutrally; the **decision**, in full sentences
that begin "We will"; a **status**, proposed, accepted, deprecated or superseded; and
the **consequences**, all of them, not only the welcome ones. He puts it
at one or two pages.

MADR, a published template for decision records, adds the **options
considered**. Fowler asks for them too, and adds the changes that should make the team look again.

## A worked example

Take the parcel tracker of [step 1](what-is-system-design.md), with the
three designs of [step 6](design-method.md). Every figure, target and limit below is our assumption, most carried over from those pages. The rollout, the review and the later load test are new, and assumed too.

### The design document, in outline

```text
PARCEL TRACKER: DESIGN

1. Context
A courier delivers 1 million parcels a day.
Staff scan each parcel at every handover,
10 times in all. Customers look up where a
parcel is, 20 times for each parcel.

2. Goals and non-goals
Goal: show a parcel's place and history.
Non-goal: planning routes; taking payment.
Non-goal: growth in parcels (assumed flat).

3. Requirements with numbers
Average: 116 scans/s, 231 lookups/s.
Peak: 3,470 requests/s (ten times).
99% of lookups answer within 1 second.
An accepted scan is never lost.
Stored: 200 bytes a scan, 730 GB a year.
Supposed, untested: one machine serves
3,000 requests/s and holds 4,000 GB.

4. The design
Machine 1 takes scans. Two copies of its
database answer lookups. A standby, a
further copy that answers no lookups,
stores each scan before the tracker
replies.

5. Alternatives
A larger machine. Rejected: a rush of
lookups could still block scans.
Splitting the data across machines.
Rejected: nothing forces it. One disk
holds 5.5 years of scans.
A nightly backup with no standby.
Rejected: a failure could lose up to a
day of scans, about 10,000,000.

6. Risks
The 3,000 requests/s is untested.
Standby unreachable: scans are refused,
and scanners must resend them.

7. Open questions
How old may a lookup's answer be?
What is shown when scans arrive out of
order?

8. Rollout
Load test one machine first. Add the
standby, then the copies, before the
holiday peak. Each can be removed again.
The tracking number format cannot.
```

On paper this is one to three pages, the size Ubl gives for small work.
Parts 1 and 3 let a reviewer redo the arithmetic. Part 6 tells them which number
to distrust.

### One decision record

Step 6 made two decisions. This is the first, in Nygard's five parts and
his order, plus the options. The file name follows a pattern Fowler
describes. The folder is MADR's. The three sources we read name three
different folders, and none is a standard.

```text
docs/decisions/0001-copies-for-lookups.md

1. Two copies answer lookups
============================

Context
-------
One machine is supposed to serve 3,000
requests a second. That limit is untested.
The holiday peak is 3,470 a second: 1,160
scans and 2,310 lookups. A rush of lookups
must not block scans.

Options considered
------------------
1. A larger machine. Lookups could still
   block scans.
2. Splitting the data across machines.
   Nothing forces it: the disk lasts 5.5
   years.
3. Copies of the database that answer
   lookups.

Decision
--------
We will run two copies of the database on
other machines. Lookups go to the copies.
Scans go to the first machine.

Status
------
Accepted. (Date, and who decided.)

Consequences
------------
- At the peak the first machine takes
  1,160 requests a second.
- A copy must apply every scan to stay
  current. So each copy takes 1,160
  scans plus half the 2,310 lookups:
  2,315 requests a second.
- An answer can be slightly old, since a
  copy runs a little behind.
- Two more machines to pay for and run.
- Look again when a copy's load nears
  3,000 a second, or a test moves that
  limit.
```

The context holds the number that forced the decision. The consequences
include two costs.

### The review

Suppose the courier's head of engineering is the named approver, who
answers after hearing the room. The
document is open for comments for four working days. One comment asks
where the peak of ten times comes from, and the author adds the courier's
holiday records to part 3. The meeting starts with ten minutes of reading.
The answer is yes, on condition that the load test runs before any machine
is bought. That condition goes into part 8, and the two decisions become
records 1 and 2.

### Replacing it later

Suppose a load test then shows that a copy serves only 2,200 requests a
second. Each of two copies carries 2,315 at the peak, so the decision no
longer stands. With three copies, each carries all 1,160 scans and a third
of the lookups: 1,160 + 2,310 ÷ 3 = 1,160 + 770 = 1,930, which is under
2,200.

You do not rewrite record 1. You write record 3, "Three copies answer
lookups", with the test result in its context. In record 1 you change one
line, the status, to "Superseded by 3". Record 2, the standby, is
untouched. A reader a year on sees what was believed, what was learned and
when.

## Where it goes wrong

How to notice each mistake is our own advice. The mistakes are warnings the
sources give. None gives a rate for any of them.

- **Non-goals that are goals turned round.** Ubl's example is "The system shouldn't crash". You notice it when no reader could have wanted the
  opposite.
- **Schemas and interface definitions pasted in.** Ubl says they are
  verbose, carry needless detail and go out of date quickly. You notice it
  when the document repeats what the code will say.
- **Too long to be read.** Nygard says nobody reads large documents. You notice it when review comments stop after the first pages.
- **Only the welcome consequences.** Nygard asks for all of them. The Rust
  process notes that proposals that are not candid about drawbacks tend to
  be received poorly. You notice it when a record lists nothing given up.
- **An accepted record edited in place.** You notice it when the log shows
  no superseded records after a year of change.
- **Nobody is named to decide.** Squarespace added approvers for this
  reason. You notice it when a proposal collects comments and no answer.
- **Review that stalls the work.** Ubl warns that waiting for a formal
  review can slow development a great deal. You notice it when authors
  start building before the answer.
- **Merged unread.** Oxide's rule covers it: a document nobody else has
  read is not ready.
- **The writing time is underestimated.** Jeff Bezos, in Amazon's letter to
  shareholders for 2017, says people expect a six-page memo to take a day
  or two when a good one may take a week or more. He is describing
  Amazon's meeting memos in general, not design documents.

## Check yourself

<details>
<summary>1. What are the two written forms of a design, and how does each change over time?</summary>

A design document, written for review before the build: context, goals,
non-goals, requirements with numbers, the design, alternatives, risks, open
questions, rollout. It is updated until the system ships. A decision
record for each decision, kept with the code: context, decision, status,
consequences. An accepted record is never edited, only superseded.

</details>

<details>
<summary>2. A colleague wants a ten-page design document for adding one field to an internal report. What do you say?</summary>

Apply Ubl's test. If one sensible way exists, write the code. If it carries a real decision, such as a format
other systems will depend on, a one-page decision record is enough.

</details>

<details>
<summary>3. A team's records sit in the repository. A new engineer finds that record 4 says "use three copies", yet the history of the file shows it once said "two". Nobody recalls why it changed. What went wrong?</summary>

An accepted record was edited in place, so what was believed then, and
what changed it, is gone. The change should have been a new record
with its own context, and record 4 marked superseded.

</details>

## Read or watch next

- **Malte Ubl, "Design Docs at Google"** (the page says 11 minutes). What
  goes in a design document, and when not to write one. Read in full.
  [Read](https://www.industrialempathy.com/posts/design-docs-at-google/)
- **Michael Nygard, "Documenting Architecture Decisions"** (about 1,000
  words). The original decision record, written as one. Read in full.
  [Read](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Tanya Reilly, "The Power of 'Yes, if'"** (a long post). A review
  process that authors do not dread. Read in part.
  [Read](https://engineering.squarespace.com/blog/2019/the-power-of-yes-if)
- **Oxide, "RFD 1: Requests for Discussion"** (about 3,000 words). A whole
  process, published by the company that uses it. Read in full.
  [Read](https://rfd.shared.oxide.computer/rfd/0001)
- **Martin Fowler, "Architecture Decision Record"** (under 1,000 words).
  The practice today, with the limits of keeping records in a repository.
  Read in full.
  [Read](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html)

## Sources

What each source was used for, and how much of it we read. Nothing was
watched or listened to. Figures and diagrams in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Malte Ubl, [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), 2020. One engineer's account on his own site, not an official Google document | full text read; two images were not seen | What a design document is; writing as overhead, quoted, and the ambiguity test; engineers asking where the design document is; updating the document until the system ships, with later changes in new linked documents; context, goals and non-goals, the design and alternatives as parts, and the absence of named risks, open questions and rollout sections; what a non-goal is, and the negated-goal mistake; requirements folded into goals; alternatives as one of the most important sections; his first rule on form; 10 to 20 pages and 1 to 3 pages; splitting the problem past that; pasted schemas; formal review slowing development; a shared document editor at Google |
| Michael Nygard, [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011 | full text read | Blind acceptance or blind change; large documents never kept up to date, quoted; nobody reading large documents; a record as a set of forces and one decision; the five parts and their order; "We will"; all consequences listed; one or two pages; sequential numbers never reused; a reversed decision kept and marked superseded; the objection that a repository is harder to reach for people outside the team; one of the three folders |
| Martin Fowler, [Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html), 2026 | full text read; the further-reading list was not read | An accepted record never reopened or changed, only superseded; his reason for the rule, a clear log of decisions and how long each governed the work; the status "proposed" while a record is under discussion; records at hand for those working on the code, read and compared like code; the limit for decisions that span codebases; listing the serious alternatives; naming the changes that should prompt re-evaluation; the file-naming pattern and one of the three folders |
| The `adr` GitHub organisation, [Architectural Decision Records](https://adr.github.io/) (living page) | full text read of the home page | A project's collection of records as its decision log; the name ADR |
| MADR project, [decision record template](https://github.com/adr/madr/blob/develop/template/adr-template.md) and [project page](https://adr.github.io/madr/) (development version of the template, not the 4.0.0 release of 2024) | full text read of the template; partial read of the project page: opening, news, overview, example | Considered options as a part of a record; the `docs/decisions` folder |
| arc42, [section 9, Architecture Decisions](https://docs.arc42.org/section-9/) (undated) | partial read: content, motivation, form, background | Teams knowing a decision from the code and missing its motivation |
| Gergely Orosz, [Scaling Engineering Teams via RFCs: Writing Things Down](https://blog.pragmaticengineer.com/scaling-engineering-teams-via-writing-things-down-rfcs/), 2018. His own account of Uber | partial read: from the opening to the start of the template lists | Objections surfacing when a plan is written; plans sent to every engineer; reviewers seeing another team plan something similar with a different approach |
| Bryan Cantrill, Oxide, [How Does Oxide Make Decisions?](https://oxide.computer/faq-friday/how-does-oxide-make-decisions), 2025. A short video with its text on the page | transcript read: the text published under the video, assumed to be what is spoken; not watched | Writing making his thinking more rigorous; the reason for a decision sometimes ceasing to hold |
| Jess Frazelle and Bryan Cantrill, Oxide, [RFD 1: Requests for Discussion](https://rfd.shared.oxide.computer/rfd/0001) (undated) | full text read | Documents kept in a repository and merged; three to five working days for comments; not merging a document nobody else has read or commented on |
| Tanya Reilly, Squarespace, [The Power of "Yes, if"](https://engineering.squarespace.com/blog/2019/the-power-of-yes-if), 2019 | partial read: the opening, the start of the template section, "Architecture Review" in full | Named approvers; the one-hour review with no presentation, 50 minutes of discussion and 10 for the decision; rough consensus; a conditional yes as the usual answer |
| AWS Prescriptive Guidance, [Architectural decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) (undated) | full text read of this page of the guide (by the fact checker); the appendix is a separate page and was not read; two diagrams not seen | A reading slot of 10 to 15 minutes at the start of the meeting; the three outcomes, with the reason for a rejection recorded |
| The Rust project, [RFC template](https://github.com/rust-lang/rfcs/blob/main/0000-template.md) and [README](https://github.com/rust-lang/rfcs) (living documents, read 2026-12-24) | full text read of the template; partial read of the README: the opening and the process sections | The summary first; motivation, drawbacks, alternatives and unresolved questions as sections, and no rollout section; proposals not candid about drawbacks being poorly received |
| The Go project, [design document template](https://github.com/golang/proposal/blob/master/design/TEMPLATE.md) (living document) | full text read | Abstract, background and open issues as sections |
| The Kubernetes project, [enhancement proposal template](https://github.com/kubernetes/enhancements/blob/master/keps/NNNN-kep-template/README.md) (living document) | partial read: the heading outline; the guidance under the motivation, goals, non-goals, risks, design details, drawbacks and alternatives headings was read by the fact checker | Goals and non-goals, risks, alternatives and rollout as named headings |
| Thoughtworks, Technology Radar, [Lightweight Architecture Decision Records](https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records), 2016 to 2018 (the entry is no longer on the current edition) | full text read | Source control in place of a wiki, so records stay in step with the code |
| Peter Hunter and Elena Stojmilova, Open GI, [Empowering Teams: Decentralizing Architectural Decision-Making](https://www.infoq.com/presentations/teams-decision-making/), QCon London 2025, published by InfoQ | partial read of the official transcript: the section on decision records in full, the start of the two sections after it, and the first answer in the questions (read by the fact checker); not watched | Records moved from wiki pages to work items |
| Andrew Harmel-Law interviewed by Thomas Betts, [The Architecture Advice Process](https://www.infoq.com/podcasts/architecture-advice-process/), The InfoQ Podcast, 2022 | partial read of the official transcript: the takeaways and the passages on decision records; not listened to | The host's point that a record is dated and names who was involved, so a team can later judge a decision against its situation |
| Jeff Bezos, Amazon, [2017 Letter to Shareholders](https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders), published 2018 | partial read: "Six-Page Narratives", "Skill" and "Benefits of High Standards" | The time a six-page memo takes. The letter describes memos in general; it gives no structure for a technical design |

The parcel tracker's set-up, numbers and three designs come from this
handbook's own [step 1](what-is-system-design.md) and
[step 6](design-method.md).

**Our own reasoning, not taken from a source:**

- The eight parts as a list and their order. Each part is in at least one
  template we read; no source gives all eight. The framing of the middle column, as what a reader checks, is ours. Its wording follows the sources: Ubl for context, non-goals, the design and alternatives; Rust and Kubernetes for "why not to do this"; Go for open questions; the Kubernetes headings for rollout.
- Placing requirements with numbers in a part of their own.
- That all four outlines we compared have a part describing the design itself. It is our comparison, not a statement by any of them.
- The seven steps of "How to do it" and their order, "meet only to
  decide", and the review drawn as one flow. Squarespace, Oxide and AWS
  each describe their own process; joining them is ours.
- The four readers as one list. Cantrill supplies the first; Ubl's lifecycle supplies the other three, in that order.
- That you already write most of a design in scattered places.
- That a design document may be edited and a decision record may not, as
  one consistent rule. Ubl speaks of design documents, Nygard and Fowler
  of records; none of them compares the two.
- That an edited record no longer shows the situation a decision was made in. Fowler says superseding leaves a clear log of decisions and how long each governed the work; the host's point is about dates and names; the step to editing is ours.
- What counts as a decision worth a record: one entry of step 6's log,
  with rejected alternatives inside it. Nygard gives a different test, which we do not use.
- That the outcome is written on the reviewed document, that records follow acceptance, and that a later decision can be reviewed as a record with no document. Fowler and AWS both say a record is "proposed" while it is under discussion, and AWS reviews records directly; applying its outcomes to a design document is ours.
- That the named approvers give the answer and the room informs them. Squarespace's review reaches rough consensus in the room and is then added to the proposal as an approver; keeping the answer with the approvers of step 4 is our simplification.
- The parcel tracker's documents: the outline, the record, the file name,
  the rollout, the review with its approver, comment and condition, the
  later load test of 2,200 requests a second and the third copy. The page count of the outline is our estimate.
- How to notice each mistake. "Too long to be read" is the sources': Nygard says nobody reads large documents, and Ubl that a document should be short enough for busy people to read.
- That we found no incident report naming a missing document as its cause.
- That nobody has measured the benefit. We found no measurement; we cannot
  show that none exists.

**Things we did not verify and left out:** how Amazon structures a
technical design narrative; Michael Keeling's column and talk on decision
records, including the figures the talk is said to contain; any measured
benefit of writing designs down; any public design document for a
networked service, read in full; Google's own template, which we know only
through Ubl; the templates of Uber, Monzo and RazorPay, which we know only
through a summary by Orosz and did not use; the book *Working Backwards*.

The research notes for this page are kept in the project repository.
