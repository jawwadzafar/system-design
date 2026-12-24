# Research notes: "How do you get from a blank page to a design?" (talks, slides, transcripts, first-party accounts)

Slug: `design-method`. Path step 6. Format: foundation. Companion to `written-sources.md` in this
folder. Date of access for every URL: 2026-12-24.

**The honest limit.** Nothing here was watched or listened to. The strongest level reached is
`transcript read`. Each page or PDF was downloaded with a plain request and converted to plain
text (`w3m`, `pdftotext`); I read the text, not a tool's digest. A web search tool was used only
to find addresses. Slide pictures and diagrams were not seen, only their text.

Short quotations are **for the fact checker to match against the source, not for the page**.
Each is under 25 words. Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event | Year | URL | Length (if a fetched page states it) | Access level | How it was read |
|----|-------|------------------|-------|------|-----|--------------------------------------|--------------|-----------------|
| T1 | SRE Classroom: Distributed PubSub, "Non-Abstract Large System Design" workshop slides | Google SRE (no speaker named in the text) | Google SRE Classroom (public workshop material) | undated in the PDF | https://static.googleusercontent.com/media/sre.google/en//static/pdf/nalsd-pubsub-slides.pdf (linked from https://sre.google/classroom/distributed-pubsub/) | 92 slides (PDF page count) | slides read (in part) | Raw text of the PDF. Read: the opening, agenda, problem statement, requirements and targets, the "Let's do it together: push()" walk-through as far as the store being split, the bill of materials and "Last thoughts". Not read: the breakout solutions for multiple datacentres and provisioning in the middle of the deck. Speaker notes are not in the PDF text. |
| T2 | SE Radio 520: John Ousterhout on A Philosophy of Software Design | John Ousterhout, host Jeff Doolittle | Software Engineering Radio (IEEE Software podcast) | July 2022 (from the address; date not read on the page) | https://se-radio.net/2022/07/episode-520-john-ousterhout-on-a-philosophy-of-software-design/ | not captured | partial read of the official transcript | Raw text of the publisher's transcript, which the page says "was automatically generated". Read: timestamps 00:02:53 to about 00:06:00 (when to design; how many tries a design takes). The rest was only keyword-searched. Audio not heard. |
| T3 | Scaling Slack - The Good, the Unexpected, and the Road Ahead | Mike Demmer (Slack) | QCon San Francisco 2018, published by InfoQ | 2018 | https://www.infoq.com/presentations/slack-scalability-2018/ | 37:53 | partial read of the official transcript | Raw text of InfoQ's transcript. Read: the opening, "Slack in 2016" (the five-box architecture and why it worked), the closing section "How Slack Works (2018)" and the list of work not yet done. The three middle sections on the specific changes were skimmed by keyword only. Video not watched. |
| T4 | The Philosophy of Software Design, with John Ousterhout | John Ousterhout, host Gergely Orosz | The Pragmatic Engineer podcast | date not captured | https://newsletter.pragmaticengineer.com/p/the-philosophy-of-software-design | not captured | abstract only | The episode description and the host's bullet summary. No transcript was read. The host's summary is a secondary description of what Ousterhout said. |
| T5 | A Philosophy of Software Design | John Ousterhout | Talks at Google | date not confirmed | https://www.youtube.com/watch?v=bmSAYlu0NcY | not stated | could not access | The video page returned no title, description or captions as text (same result as the `what-is-system-design` research). Existence of the talk at this address is not confirmed by anything I read. |
| T6 | Software design talk slides, Stanford Platform Lab retreat | John Ousterhout | Platform Lab retreat | 2017 (per a search listing) | platformlab.stanford.edu (PDF address from a search listing) | n/a | could not access | Connection failed, no response. Not retried another way. |
| T7 | Scaling Pinterest | Yashwanth Nelapati and Marty Weiner | QCon San Francisco 2012, published by InfoQ 26 Mar 2013 | 2012 | https://www.infoq.com/presentations/Pinterest/ | 48:40 | abstract only | Raw text of the InfoQ page: one-sentence summary. The page text I read carries no transcript. |
| T8 | Scaling Instagram Infrastructure | Lisa Guo | QCon London 2017, published by InfoQ | 2017 | https://www.infoq.com/presentations/instagram-scale-infrastructure/ | 51:11 | abstract only | Raw text of the InfoQ page: one-sentence summary. No transcript in the page text I read. |
| T9 | Non-Abstract Large System Design workshop | Google SRE | SREcon Europe 2018 (from memory) | 2018 (from memory) | a guessed usenix.org address returned "Page not found" | n/a | could not access | The address was my guess, so this shows nothing about the session. Discarded as a candidate; T1 is the same material published by Google. |
| I1 | Herding elephants: Lessons learned from sharding Postgres at Notion | Garrett Fidalgo (Notion, first party) | Notion blog | 6 Oct 2021 | https://www.notion.com/blog/sharding-postgres-at-notion | n/a | partial read | Same read as row W16 in `written-sources.md`. Used here as a first-party account of a near-miss. |
| I2 | Goodbye Microservices: From 100s of problem children to 1 superstar | Alexandra Noonan (Segment, first party) | Segment blog | 10 Jul 2018 | https://segment.com/blog/goodbye-microservices/ | n/a | partial read | Same read as row W18 in `written-sources.md`. |
| I3 | Scaling up the Prime Video audio/video monitoring service and reducing costs by 90% | Prime Video Tech (first party) | Prime Video Tech blog | 2023 (from memory) | original address on primevideotech.com | n/a | could not access | The address now redirects to a general Amazon page. See W23 in `written-sources.md`. |

Discarded without fetching: Rich Hickey, "Hammock Driven Development" (no official transcript
known; educational value only); any third-party "system design interview" video (tier 3, and the
page is not about interviews).

---

## 2. What each accessed source teaches

### T1: Google's NALSD workshop slides

- The workshop's agenda is itself the method in order: problem statement; requirements; a first
  design done together; design for a single datacentre; then for multiple datacentres; then
  "Provision the system", meaning count the machines `[verified: read in source]`.
- "Non-abstract" is defined on a slide by two verbs: "Crunch numbers" and "Provision the system"
  `[verified: read in source]`.
- The deck opens the design from one sentence of problem statement, then splits requirements
  into what exists ("What we have") and what is needed ("What we need"), then states targets for
  availability, latency and correctness before any component is drawn `[verified: read in
  source]`.
- The first design is built one box at a time from a single API call: "Start by storing the
  messages...", then add an ID service, then discover from an estimate that the store is "too
  big for one machine" and split it `[verified: read in source]`. The slide names the reason for
  each addition ("Address storage size bottlenecks") `[verified: read in source]`.
- The exercise ends in a concrete bill of materials: 24 machines per datacentre, times 3
  datacentres, times 1.25 for load spikes, equals 90 machines `[verified: read in source]`.
- "Last thoughts" slide, in full as bullets: "Start simple and iterate"; "See the big picture";
  "Details, details, details!"; "But also, be reasonably pragmatic"; "Flexible vs. premature
  future-proofing"; "Cultivate discipline in problem solving approach"; "Make data-driven
  decisions" `[verified: read in source]`.
- A reassurance slide tells participants that designs "will be different, with different
  abstractions: that's okay!" `[verified: read in source]`. Supports the page saying the method
  yields a good design, not the one right design `[derived]`.

### T2: Ousterhout on when to design (SE Radio transcript)

- Against all-up-front: "You simply cannot design a computer system up front — a system with any
  size — and get it right." `[verified: read in source]`. His reason: systems are complicated
  enough "that no human can visualize all of the consequences of a design decision" `[verified:
  read in source]`.
- Against no design: iterating can be "taken to the extreme where you essentially do no design
  at all", which he calls "design by debugging", and "that's wrong also" `[verified: read in
  source]`.
- His rule of thumb for how far to go before building: design "up to the point where you really
  can't visualize what's going to happen anymore", then build and see the consequences
  `[verified: read in source]`.
- How many tries: "it typically takes about three tries before I get the design, right" (the
  transcript's punctuation). The first design "falls apart very quickly on implementation"; the
  second "looks pretty good"; the third is fine tuning `[verified: read in source]`.
- "design is a continuous thing that happens throughout" a project's life `[verified: read in
  source]` (wording lightly garbled in the automatic transcript; match the sense, not the
  letters).
- Scope note: he speaks of designing classes and modules, not distributed systems. Carrying it
  to system design is an inference `[derived]`.
- The phrase "design it twice" was **not** found in the part of the transcript read. The
  transcript supports "the first design is rarely the one you keep"; it does not support the
  book's specific advice to draft two alternatives before choosing `[verified: by keyword search
  of the whole transcript text for "twice"]`.

### T4: Pragmatic Engineer episode page (abstract only)

- The host's summary lists "Design it twice" as a principle Ousterhout advocates and says that
  for the Tk toolkit's API "the second design proved superior". This is the host's summary, not
  Ousterhout's words, and no transcript was read. A lead only `[unverified: digest-level]`.

### T3: Slack's architecture, 2016 to 2018 (InfoQ transcript)

- In 2016 the whole service "can be drawn up in five really simple boxes": clients, a PHP
  monolith, a MySQL tier, an asynchronous job queue and a real-time message service `[verified:
  read in source]`.
- Scale that simple design carried, per the speaker: "about 4 million daily active users" in
  2016, with peak connected users of "about 2.5 million" `[verified: read in source]`.
- Why the simple design was right for its time: a small team, and "five boxes is a pretty simple
  model to keep in your head"; when something broke there were "only … three places to look"
  `[verified: read in source]`.
- What forced change was named and specific: larger single organisations and channels shared
  between organisations broke the assumption that everything lived inside one workspace
  `[verified: read in source, opening and summary; the detail sections were only skimmed]`.
- The talk's summary lists three changes, each answering one pressure: splitting the real-time
  message service, lazy loading on the client through an edge cache, and fine-grained sharding
  of the main database `[verified: read in the page summary]`.
- In 2018 the picture is "more complicated for sure", and the speaker lists things still not
  done, including "We do still have a giant PHP monolith" `[verified: read in source]`. A design
  is never finished; steps are taken when forced `[derived]`.
- Alongside the big changes, small ones mattered: "adding additional caching, removing expensive
  database queries" `[verified: read in source]`.

### T7, T8: abstracts only

- T7's page summary says the speakers "share lessons learned growing Pinterest: sharding MySQL,
  caching, server management, all on Amazon EC2." T8's says the talk covers Instagram's
  infrastructure "history" and multi-datacentre support. Neither supports a claim. They are
  listed as watch options only, on the strength of the official abstract.

---

## 3. Real accounts of trouble (first party)

No outage report was found whose stated cause is "the design method was skipped", and none
should be invented. Two first-party accounts show the method's failure modes from the inside.

**I1. Notion, 2020 to 2021: the next step taken late.**
- What happened: Notion's single Postgres database, in use for five years, began to strain; by
  mid-2020 engineers on call were often woken by database alarms `[verified: read in source,
  second half of that sentence only partly read]`.
- Mechanism: the VACUUM process "began to stall consistently", so disk space was not reclaimed,
  and the team faced the prospect of transaction ID wraparound, where Postgres "would stop
  processing all writes" `[verified: read in source]`. The post calls this "an existential
  threat to the product". It was a near-miss, not an outage: the post reports five minutes of
  scheduled maintenance for the final switch `[verified: read in source]`.
- Fix: split the data into a fleet of databases by workspace, with 480 logical shards; a
  prepared way to switch back was built and not needed `[verified: read in source]`.
- Lesson in their words: "Shard earlier." Waiting until the database was heavily strained "meant
  we had to be very frugal with migrations" `[verified: read in source]`.
- For this page: the method's "find what breaks first" step has a time dimension. The estimate
  must say how long until the limit, so the change is made with room to spare `[derived]`.

**I2. Segment, about 2015 to 2018: a step that was not forced, later reversed.**
- What happened: a simple design (an API feeding a queue) was split into one service per
  destination to isolate failures. It "worked for a time" `[verified: read in source]`.
- Mechanism of the trouble: the number of services grew past 140; shared libraries drifted
  between versions; operating them consumed "3 full-time engineers" `[verified: read in
  source]`.
- Fix: consolidation into a single service, with the trade-offs listed (weaker fault isolation,
  for one) `[verified: read in source]`.
- For this page: each change should remove one named bottleneck or failure, and be re-examined
  for the operating cost it adds `[derived]`. Dates before the 2018 post are not in the part
  read.

**I3. Prime Video (could not access).** Remembered as a first-party account of a design built
from many small serverless pieces that hit a scaling limit at a small fraction of expected load
and was rebuilt as one process `[unverified: memory]`. The article was not served. Supports no
claim; the `requirements-first` research logged it earlier (row S10 there), and its access level
there should be checked before reuse.

---

## 4. Numbers

| Number | Source | Date | Context | Verified? |
|---|---|---|---|---|
| 24 machines per datacentre × 3 × 1.25 = 90 machines | T1 | undated | Result of a teaching exercise for a publish-subscribe service across three datacentres | Read in the slide text |
| 25 TB for 100 days of messages, "too big for one machine" | T1 | undated | Same exercise; the per-day input was elided in the slide text I read ("100 days * …") | Read in slide text; the multiplicand was not seen |
| Targets: 99% of calls within 500 ms; 99% of messages available anywhere within 1 s; 100-day retention | T1 | undated | The exercise's stated targets | Read in the slide text |
| About 4 million daily active users; about 2.5 million peak connected | T3 | Slack in 2016, said in a 2018 talk | Speaker's recollection, as transcribed | Read in transcript |
| Sessions "10 hours a day"; largest organisations "around 10,000+ users" | T3 | 2016 | As above | Read in transcript |
| "about three tries" to get a design right | T2 | 2022 | One designer's personal experience; modules, not systems | Read in (automatic) transcript |
| Over 140 services; 3 engineers | I2 | post 2018 | Segment destinations pipeline | Read in source |
| 480 logical shards; five minutes of scheduled maintenance | I1 | 2021 | Notion's migration | Read in source |

No number was taken from a tool's digest.

---

## 5. Watch or read next

None of these was watched. Recommendations rest on the transcript, slides or official abstract.

Beginner friendly:

1. **Google SRE Classroom, Distributed PubSub slides** (T1). 92 slides. A design built one
   forced step at a time, ending in a machine count. Slides read in part.
2. **Mike Demmer, "Scaling Slack"** (T3). 37:53. A five-box design, what broke it, and three
   changes. Official transcript on the page, read in part.

Senior:

3. **SE Radio 520, John Ousterhout** (T2). Length not captured. When to design and how many
   attempts a design takes. Transcript read in part.
4. **Lisa Guo, "Scaling Instagram Infrastructure"** (T8). 51:11. Listed on its official abstract
   only: history of an infrastructure growing to several datacentres. Not read beyond the
   abstract.

---

## 6. Open items for the fact checker

- T1: confirm the "Last thoughts" bullets and the 90-machine arithmetic against the PDF; the
  middle of the deck was not read, so any claim about its multi-datacentre solution is unsupported.
- T2: the transcript is automatically generated. Match meaning; do not put a quotation from it
  on the page without hearing or a corrected transcript. The episode date is from the address.
- T2/T4: "design it twice" is not verified in Ousterhout's own words anywhere I read. The book
  is `model memory`.
- T3: user figures are a speaker's recollection of 2016. The middle three sections were skimmed.
- T5, T6, T9: nothing confirmed. Do not list T5 as a watch pick unless its page is confirmed.
- I1: the sentence about engineers being woken was read only in part.
- I3: not accessible; do not use.

## Could not source

- Ousterhout's Talks at Google video (T5) and his 2017 slides (T6).
- A first-party talk transcript on Amazon's "working backwards" (the written sources W7 and W8
  cover it).
- An SREcon session page for the NALSD workshop (T9; my guessed address was wrong).
- Transcripts for T7 and T8 (abstracts only).
- The Prime Video account (I3).
- Any first-party incident report that attributes an outage to skipping design steps.
