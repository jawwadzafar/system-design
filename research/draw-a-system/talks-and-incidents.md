# Research notes: "How do you draw a system?" (talks, transcripts, first-party accounts)

Slug: `draw-a-system`. Path step 8. Format: foundation. Companion to `written-sources.md` in this
folder. Date of access for every URL: 2026-12-24.

**The honest limit.** Nothing here was watched or listened to, and no slide or diagram was seen.
The strongest level reached is `transcript read`. Each page was downloaded with a plain request
and converted to plain text (`w3m`); I read the text, not a tool's digest, except where a row
says a search listing was the only evidence. A web search tool was used to find addresses. For a
page about drawing this limit is severe: talks on this subject are mostly pictures, and I have
only the words.

Short quotations are **for the fact checker to match against the source, not for the page**.
Each is under 25 words. Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (only if a fetched page states it) | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|-------------------------------------------|--------------|-----------------|
| T1 | SE Radio 228: Software Architecture Sketches with Simon Brown | Simon Brown, host Sven Johann | Software Engineering Radio (IEEE Software podcast) | 11 June 2015 (on the page) | https://se-radio.net/2015/06/episode-228-software-architecture-sketches-with-simon-brown/ | not captured | partial read of the publisher's transcript | Raw text of the transcript on the episode page, headed "Transcript brought to you by innoQ". It reads as an edited, condensed transcript, not a word-for-word one; I could not tell how much of the audio it covers. Read: from the first question to the exchange on technology choices, then the passages on what goes in a box, on arrows, and the closing advice on legends. Skimmed: the middle section on why code does not match diagrams. |
| T2 | Simon Brown on the Role of the Software Architect in a Continuous Delivery Environment | Simon Brown | The InfoQ Podcast | 23 Sep 2017 (on the page) | https://www.infoq.com/podcasts/simon-brown-architecture/ | not captured | secondary summary | InfoQ's timestamped show notes, which paraphrase what was said point by point. The page text I read has no word-for-word transcript. Read: the notes from 02:55 to about 18:30. These are the publisher's summary of the speaker, so nothing rests on them alone. |
| T3 | Visualising software architecture with the C4 model | Simon Brown | Agile on the Beach 2019 | July 2019 (as captioned on c4model.com) | embedded on https://c4model.com/ | not stated | abstract only | Only the caption on the C4 home page: title, event, month. No description, transcript or slides were read. Existence rests on the author's own site naming it. |
| T4 | The C4 Model: Visualizing Software Architecture (book-club conversation) | Simon Brown with Susanne Kaiser | GOTO (gotopia.tech) | 2026 (per a search listing) | https://gotopia.tech/episodes/449/c4-model | n/a | could not access | The request timed out with no response. Not retried another way. Title, participants and date are from a search listing only. |
| T5 | "C4 models as code" | Simon Brown | Devoxx Belgium, October 2023 (per a search listing of c4model.com) | 2023 | not fetched | n/a | could not access | Seen only in a search digest; the page it was said to be on was not found at the address I tried (`/more` returned "not found"). Not confirmed. Discarded as a pick. |
| A1 | Software Visualization: Challenge, Accepted | Spotify Engineering (first party) | Spotify Engineering blog | July 2022 (from the address) | https://engineering.atspotify.com/2022/07/software-visualization-challenge-accepted/ | n/a | partial read | Same read as W16 in `written-sources.md`. Used here as a first-party account of diagrams failing to communicate. |

Discarded without fetching: tool vendors' product demonstration videos; third-party "how to draw
architecture diagrams" videos (tier 3, and none with an official transcript was found). No
university lecture on architecture diagrams with a transcript was found in the time spent.

---

## 2. What each accessed source teaches

### T1. Brown on SE Radio (edited transcript, partial)

- **Most unguided sketches fail.** Brown has groups design a solution and draw it without
  guidance: "Probably upward of 90 percent of those sketches are ineffective", through invented
  notation, mixed abstractions and mixed levels of detail, and unclear relations between
  several sketches. `[verified: read in source]` This is his impression from workshops, not a
  measured result.
- **Few people use UML.** When he asks audiences, "it's about one in 10 people", and recently
  some audiences with none. He still uses a small number of UML diagrams for specific jobs,
  among them "sequence and collaboration diagrams to show interactions between things", and not
  for architecture pictures. `[verified: read in source]` An informal show of hands, 2015.
- **Overview first, then zoom.** He ties C4 to Ben Shneiderman's mantra: get an overview, "zoom
  and filter", then details on demand. `[verified: read in source]` Shneiderman's own paper was
  not opened; this is Brown's paraphrase.
- **The tree behind the levels.** System, containers, components, classes; "you can then draw a
  diagram at each level". In 2015 the fourth level was still called classes. `[verified: read in
  source]`
- **Container, in his 2015 words.** "something that can host code or data", "a separately
  deployable thing", such as a web server, application server, standalone application, browser
  or mobile client. Asked whether it is a Docker container, he answers "possibly". `[verified:
  read in source]` The current site is firmer ("Not Docker!"); see `written-sources.md` item 10.
- **Put technology on the picture, and options if undecided.** During up-front design "maybe the
  technology choice has not been decided, so maybe we just list our options"; for an existing
  system there is no reason to leave it off. His reason: it brings the picture "back down to
  Earth". `[verified: read in source]`
- **What a box says.** A name, optionally the technology, and a short list of responsibilities,
  to give "a quick at-a-glance view". `[verified: read in source]`
- **What an arrow says.** One line, one arrowhead, pointing from the thing that depends to the
  thing depended on, with a small annotation. His arrows "all pretty much point one way, and
  they're all annotated on the line". `[verified: read in source]`
- **The closing rules.** "Don't leave arrows unannotated; make sure arrows go one way only", and
  if you use different shapes or colours, "make sure you have a legend explaining them". His
  comparison is two maps of one city that use different colours for the same things.
  `[verified: read in source]`
- **Precision at the top, not at the bottom.** He wants preciseness at the high levels of
  abstraction and questions teams sketching class diagrams. `[verified: read in source]`

### T2. Brown on the InfoQ Podcast (publisher's show notes only)

Everything here is InfoQ's paraphrase and is tagged accordingly; use only as a lead.

- The static structure diagram shows single instances; a separate deployment view maps
  containers onto infrastructure, and may differ by environment. `[unverified: publisher's
  summary]`
- Code cannot tell you the reasons behind decisions; he would document "the things you can't get
  from the code". `[unverified: publisher's summary]`
- In his workshops people draw on paper, and "A lot of architecture diagrams are just named
  boxes", so he asks for more text in the boxes. `[unverified: publisher's summary]`
- He describes building libraries that describe architecture using code, "in a similar way to
  PlantUML". `[unverified: publisher's summary]`
- "Risk storming": people mark perceived risks on a diagram with sticky notes in a ten-minute
  time box. `[unverified: publisher's summary]` A use of a diagram at review, relevant to step 7.

---

## 3. Real accounts of trouble (first party)

No incident report was found in which a wrong or misleading diagram is a stated cause, and none
is claimed. One first-party account describes the everyday failure.

### A1. Spotify: whiteboards that needed a guide (partial read)

- **What happened.** Whiteboards full of boxes and arrows could not be understood without asking
  the team that drew them. `[verified: read in source]`
- **Mechanism.** No shared convention: unclear what boxes stood for, whether they all meant the
  same kind of thing, and whether arrows meant dependency or information flow. The move to
  digital tools kept the problem, "without conventions on how to visualize our software".
  `[verified: read in source]`
- **Fix.** They kept C4's notation and practices and defined three core diagrams: system
  landscape, system context, and system components (C4's container diagram). The diagrams are
  generated from software metadata in their developer portal, so there is "no questioning
  whether the visualization is outdated". `[verified: read in source]`
- **Result as they report it.** Helpful for discovery, onboarding and cross-team collaboration.
  `[verified: read in source]` No figures given.
- **Their own caution.** One large diagram of everything "would be very hard to understand and
  navigate"; they need to look at "different abstraction levels". `[verified: read in source]`

---

## 4. Numbers

| Number | Source | Date | Context |
|--------|--------|------|---------|
| "upward of 90 percent" of unguided workshop sketches are ineffective | T1 (edited transcript, raw text) | 2015 | Brown's impression of his own workshops. Not a study. If used, the page must say whose impression it is. |
| About "one in 10" of his audiences use UML; some recent audiences none | T1 | 2015 | Informal shows of hands at his talks. Dated and unsystematic. |
| Ten-minute time box for risk storming | T2 (show notes only) | 2017 | Seen only in the publisher's summary. **Re-check before use.** |
| "thousands of interlinked software systems owned by hundreds of teams" | A1 | 2022 | Spotify's description of itself. Round words, not counts. |

---

## 5. Watch or read next

None of these was watched or listened to.

**Beginner friendly**

1. **SE Radio 228, "Software Architecture Sketches with Simon Brown"** (T1). Length not
   captured; an edited transcript is on the page. Why: the rules for boxes, arrows and legends
   in conversation, with no pictures needed. Transcript read in part.
2. **Simon Brown, "Visualising software architecture with the C4 model", Agile on the Beach
   2019** (T3). Length not stated. Why: it is the talk the model's author puts on the front
   page of the model's site. Not accessed beyond that caption; recommended on the strength of
   the author's own placement of it, and the ledger should say so.

**Senior**

3. **Spotify Engineering, "Software Visualization: Challenge, Accepted"** (A1). A blog post, not
   a talk; about 1,700 words in the extracted text. Why: what applying these levels looks like
   across thousands of systems, with diagrams generated and not drawn. Read in part.
4. **The InfoQ Podcast, Simon Brown on the role of the architect** (T2). Length not captured. Why:
   diagrams placed in the wider job, including using a diagram to find risks. Only the
   publisher's notes were read.

---

## 6. Open items for the fact checker

- T1: confirm the "90 percent" and "one in 10" sentences in the transcript text on the SE Radio
  page, and note that the transcript appears edited. Both are impressions.
- T1: the transcript's coverage of the audio is unknown. Do not write "in the episode he says"
  for anything not in the page text.
- T2: every point is from InfoQ's show notes. If the page wants any of them, find Brown saying
  it in a source read as text, or drop it.
- T3 and T4: not accessed. If listed as watch-next picks, the ledger must record `abstract only`
  and `could not access`.
- A1: the July 2022 date is from the address, not from the page text.
- The remark tying C4 to Shneiderman is Brown's; Shneiderman was not read.

---

## Could not source

- **A talk on architecture diagrams with a full, word-for-word official transcript.** The best
  found is an edited podcast transcript from 2015.
- **Simon Brown's conference talks themselves** (Agile on the Beach 2019, Devoxx 2023, GOTO):
  no transcript or slides were read. One request timed out; the others were not found as text.
- **A first-party incident report in which a diagram misled an operator or a reviewer.** None
  found; none is claimed.
- **Edward Tufte's lectures or any free official text of his.** Not found; not used.
- **A university lecture on views and diagrams with notes or a transcript.** The C4 FAQ names a
  Carnegie Mellon course (Spring 2026) that references the model; it was not opened.
