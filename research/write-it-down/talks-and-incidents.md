# Research notes: "How do you write a design down?" (talks, transcripts, first-party accounts)

Slug: `write-it-down`. Path step 7. Format: foundation. Companion to `written-sources.md` in this
folder. Date of access for every URL: 2026-12-24.

**The honest limit.** Nothing here was watched or listened to. The strongest level reached is
`transcript read`. Each page was downloaded with a plain request and converted to plain text
(`w3m`); I read the text, not a tool's digest, except where a row says a web search listing was
the only evidence. A web search tool was used to find addresses. Slides and pictures were not
seen.

Short quotations are **for the fact checker to match against the source, not for the page**.
Each is under 25 words. Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`.

Not repeated: the talks and podcasts already logged in
`research/what-is-system-design/talks-and-incidents.md` and
`research/design-method/talks-and-incidents.md`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (only if a fetched page states it) | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|-------------------------------------------|--------------|-----------------|
| T1 | Empowering Teams: Decentralizing Architectural Decision-Making | Peter Hunter and Elena Stojmilova (Open GI) | QCon London 2025, published by InfoQ | 2025 | https://www.infoq.com/presentations/teams-decision-making/ | 49:40 | partial read of the official transcript | Raw text of InfoQ's transcript. Read: the section "Architectural Decision Records (ADRs)" in full, the start of "The Architectural Advisory Forum (AAF)", and the first half of "The First ADR, and AAF (Open GI)". Not read: the opening on the monolith and team structure, the later sections and the questions. |
| T2 | How Does Oxide Make Decisions? (FAQ Friday) | Bryan Cantrill (Oxide) | Oxide's own site, short video with text | 5 Sep 2025 (on the page) | https://oxide.computer/faq-friday/how-does-oxide-make-decisions | not stated | transcript read | The full text published under the video on Oxide's page (about 400 words). |
| T3 | What Are Oxide's RFDs? (FAQ Friday) | Bryan Cantrill (Oxide) | Oxide's own site, short video with text | 11 Dec 2026 (on the page) | https://oxide.computer/faq-friday/what-are-oxides-rfds | not stated | transcript read | The full text published under the video (about 250 words). |
| T4 | The Architecture Advice Process with Andrew Harmel-Law | Andrew Harmel-Law, host Thomas Betts | The InfoQ Podcast | 14 Feb 2022 (on the page) | https://www.infoq.com/podcasts/architecture-advice-process/ | not captured | partial read of the official transcript | Raw text of InfoQ's transcript. Read: the key takeaways and the passages on decision records (why the template helps, the Nygard form, the date and people on a record). Not read: most of the conversation on the advisory forum, principles and tech radar. |
| T5 | RFDs: The Backbone of Oxide | Bryan Cantrill, Adam Leventhal and Oxide colleagues | Oxide and Friends podcast | 2024 (a search listing gave 30 Aug 2024, season 4 episode 23; another listing gave a different day) | https://oxide.computer/podcasts/oxide-and-friends/2065190 (address from a search listing) | not captured | abstract only, through a search listing | The address served the podcast's home page, not the episode, in the text I read. The episode's existence is supported by T2 and T3, which both name it. No transcript was read. The date is from a search digest and is not verified. |
| T6 | Architecture Decision Records in Action | Michael Keeling and Joe Runde (IBM) | a conference talk; the ADR organisation's page links a video and says it "includes empirical numbers" | not captured | https://www.youtube.com/watch?v=41NVge3_cYo | not stated | could not access | The video page returned no title, description or captions as text. Event and year not confirmed by anything I read. The "empirical numbers" were not seen and support nothing. |
| T7 | Love Unrequited: The Story of Architecture, Agile, and How Architecture Decision Records Brought Them Together (column, listed here as the written version of T6's subject) | Michael Keeling | IEEE Software 39(4), 2022 | 2022 | https://ieeexplore.ieee.org/document/9801811 | n/a | could not access | Empty response from the publisher. See W22 in `written-sources.md`. |
| A1 | The Power of "Yes, if": Iterating on our RFC Process | Tanya Reilly (Squarespace, first party) | Squarespace Engineering blog | 11 Sep 2019 | https://engineering.squarespace.com/blog/2019/the-power-of-yes-if | n/a | partial read | Same read as W12 in `written-sources.md`. Used here as a first-party account of a review process that went wrong and was changed. |
| A2 | Scaling Engineering Teams via RFCs: Writing Things Down | Gergely Orosz (on Uber, first party) | The Pragmatic Engineer blog | 3 Oct 2018 | https://blog.pragmaticengineer.com/scaling-engineering-teams-via-writing-things-down-rfcs/ | n/a | partial read | Same read as W11 in `written-sources.md`. |

Discarded without fetching: the QCon San Francisco 2025 keynote by Shawna Martell and Dan Fike
on undocumented decisions (seen only as a search listing; not confirmed); Mark Richards's video
series on ADRs (educational channel, tier 3); any "how to write a design doc" video without a
transcript.

---

## 2. What each accessed source teaches

### T1. Hunter and Stojmilova, QCon London 2025 (transcript, partial)

- Open GI's record has: a unique identifier and a title that is the decision; the author; a
  status from five (new, draft, proposed, adopted, superseded); the decision in "one or three
  sentences"; the relevant architectural principles; context; alternatives considered with pros
  and cons; consequences, positive and negative; and the advice received, with who gave it and
  when. `[verified: read in source]`
- The record is used to make the decision, not only to file it. Stojmilova: when she does not
  know where to start, "I start by drafting an ADR", beginning with why the decision is needed.
  `[verified: read in source]`
- An adopted record is immutable; to change the decision, mark the old one superseded and write
  a new one. `[verified: read in source]`
- They began on wiki pages and "moved to work items for better management". They do not describe
  keeping records in the code repository. `[verified: read in source]` This is a counter-example
  to "records with the code".
- Records are shared at a weekly advisory forum open to anyone, with a set agenda.
  `[verified: read in source]`
- A notification when a record is created or changed keeps people informed.
  `[verified: read in source]`

### T2 and T3. Cantrill, FAQ Friday (transcripts, full)

- Writing is a check on the author first: "when I would write down my thinking, my thinking would
  become much more rigorous." (T2) `[verified: read in source]`
- An RFD lets people write down "how they're thinking about the problem, what is the problem that
  we're solving", the options looked at, "and what is the determination at the end". (T2)
  `[verified: read in source]`
- Written reasoning serves newcomers and remote colleagues: they can see why a decision was made,
  "because sometimes the reason a decision was made doesn't continue to hold". (T2)
  `[verified: read in source]`
- RFDs are "very much inspired by IETF RFCs", are internal documents that Oxide often makes
  public, and cover everything from hiring to deep technical detail. (T3)
  `[verified: read in source]`

### T4. Harmel-Law, InfoQ Podcast (transcript, partial)

- The record's value is its structure: it makes the author state the context, "the options you
  considered" and the consequences, a framework an architect would use anyway. `[verified: read
  in source]`
- He returns to "the standard Michael Nygard stuff" because the records are small: "They're not
  an onerous thing." `[verified: read in source]`
- The host's point: a record is dated and names who was involved, so a year later a team can
  re-evaluate a decision against the situation it was made in. `[verified: read in source]`
- The advisory forum is "a time and place for conversations"; the page's takeaways say it "should
  not be used to make decisions". `[verified: read in source]`

### T5. Oxide and Friends (not read)

Nothing learned beyond its existence and that Oxide points listeners to it for the history of
the RFD system. `[verified: read in source]` for that pointer (T2, T3).

---

## 3. Real accounts of trouble (first party)

No outage report was found whose stated cause is a missing or poor design document, and I did
not go looking for one to bend into that shape. What follows are first-party accounts of the
*process* going wrong.

### A1. Squarespace: review that discouraged authors (partial read)

- **What happened.** Squarespace's RFC process had problems that led them to change it in three
  steps: an opinionated template, an Infrastructure Council, and Architecture Review.
  `[verified: read in source]` The list of problems itself was read by the `design-method`
  research (row W12 there), not re-read in this pass.
- **Mechanism.** Discussing an RFC before the whole organisation "had felt too public"; a closed
  group of five reviewers felt like decisions made "in a smoky room". `[verified: read in
  source]`
- **Fix.** Named approvers on the template; a one-hour review with no presentation; a decision
  round in the last ten minutes; "Yes, if" as the usual answer; notes linked from the RFC.
  `[verified: read in source]`
- **Result as they report it.** "Architecture Review has been a success"; they used it for
  decisions such as adopting Go for infrastructure and gRPC between services. `[verified: read
  in source]` Self-reported, no measure given.

### A2. Uber: unseen duplication (partial read)

- **What happened.** Orosz describes two problems at earlier employers that the RFC process
  addressed: not knowing that others had built or were building the same thing, and debt from
  teams building things very differently. `[verified: read in source]`
- **Mechanism at Uber.** Plans went to every engineer by email; anyone could comment. He reports
  cases where one side of the organisation saw another planning "something similar to what they
  have done, but with a very different approach". `[verified: read in source]`
- **Cost named.** Noise: "The noise levels will definitely increase." Mitigated by filters and,
  later, per-domain lists and templates. `[verified: read in source]`

### T1 as an account: the first record at Open GI (partial read)

Stojmilova describes writing the company's first decision record, for moving one part of a
legacy system to its own service and datastore. She says the choice was hers to make and that
the architect she asked did not pick an option for her; they went through the options together.
`[verified: read in source]` I did not read far enough to say how the decision turned out.

---

## 4. Numbers

| Number | Source | Date | Context |
|--------|--------|------|---------|
| "In almost 5 years now, we have created more than 200 ADRs." | T1 (transcript, read as raw text) | talk given 2025 | One company, Open GI; self-reported. |
| Five statuses (new, draft, proposed, adopted, superseded); decision stated in "one or three sentences" | T1 | 2025 | Open GI's own format. |
| Talk length 49:40 | InfoQ page for T1 | n/a | Stated on the page. |
| Weekly advisory forum | T1 | 2025 | Open GI. |

No number here was seen only through a digest. The "empirical numbers" in T6 were not seen.

---

## 5. Watch or read next

None of these was watched or listened to.

**Beginner friendly**

1. **Bryan Cantrill, "How Does Oxide Make Decisions?"** (T2). A short video with its full text on
   the page; length not stated. Why: the case for writing decisions down, in about 400 words.
   Transcript read.
2. **Hunter and Stojmilova, "Empowering Teams: Decentralizing Architectural Decision-Making"**
   (T1). 49:40, with an official transcript. Why: a real record format, shown and explained by
   the people who use it. Transcript read in part.

**Senior**

3. **The InfoQ Podcast, "The Architecture Advice Process with Andrew Harmel-Law"** (T4). Length
   not captured; official transcript. Why: how decision records work when teams, not a central
   architect, make the decisions. Transcript read in part.
4. **Oxide and Friends, "RFDs: The Backbone of Oxide"** (T5). Length not captured. Why: Oxide's
   own FAQ pages recommend it for the history of their system. Not accessed; recommended only on
   the strength of that first-party pointer.

---

## 6. Open items for the fact checker

- T1: confirm the "more than 200 ADRs" sentence and the five statuses in the InfoQ transcript.
- T1: speakers' roles are from the InfoQ bio text (Head of R&D and Tech Architect; Technical
  Lead). Not otherwise checked.
- T5: the episode date and number come from a search listing only. Either open the episode page
  or leave the date off the page.
- T6: event, year and content are unconfirmed. Do not cite.
- A1: the list of problems that started Squarespace's changes rests on the earlier research's
  read; this pass re-read only the template and review sections.
- T2 and T3 are counted as `transcript read` on the assumption that the text under each video is
  what is spoken. The page presents it as the video's text; I could not compare it with the
  audio.

---

## Could not source

- **A conference talk specifically about writing design documents or RFCs with an official
  transcript.** The talks found are about decision records and the advice process.
- **Keeling and Runde's talk and Keeling's IEEE Software column**: both `could not access`.
- **A first-party incident report that names a missing or wrong design document as a cause.**
  None found; none is claimed.
- **A transcript of the Oxide and Friends RFD episode.** A third-party site carries fragments of
  an automatic transcript; it is not an official source and was not used.
