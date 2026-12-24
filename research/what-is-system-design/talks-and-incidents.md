# Research notes: "What is system design, and what is a design for?" (talks and incidents)

Slug: `what-is-system-design`. Path step 1. Format: foundation. Written sources are in
`written-sources.md` in this folder. Date of access for every URL: 2026-12-24.

**The honest limit.** No video or audio was watched or listened to. Nothing here is recorded as
watched. Pages were downloaded with a plain request and read as raw text (`w3m`), not through a
summarising tool, except where a row says a web search listing was the only evidence. Where a site
refused the request, the source is `could not access` and nothing was tried to get round it.

Short quotations are **for the fact checker to match against the source, not for the page**. Each
is under 25 words.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (only if a fetched page states it) | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|-------------------------------------------|--------------|-----------------|
| T1 | Thinking Like an Architect | Gregor Hohpe | InfoQ presentation page; QCon London 2024 according to a web search listing, not confirmed on the page text I read | 2024 (per search listing) | https://www.infoq.com/presentations/architect-lessons/ | 49:33 (stated on the page) | partial read | Raw text of the official transcript on the page. Read: the opening on the architect's role, "Architects Sell Options", and scattered lines on trade-offs and sketches. Not read end to end, so not `transcript read`. |
| T2 | Simple Made Easy | Rich Hickey | Strange Loop 2011, InfoQ page dated Oct 20, 2011 | 2011 | https://www.infoq.com/presentations/Simple-Made-Easy/ | 01:01:26 (stated on the page) | abstract only | Raw text of the page: summary and bio. No transcript text was found on the page. |
| T3 | A Philosophy of Software Design | John Ousterhout | Talks at Google | date not confirmed | https://www.youtube.com/watch?v=bmSAYlu0NcY | not stated on any page I fetched | could not access | The video page returned no title or description in the fetched text. Existence and video id are supported only by a web search listing of third-party pages, which I did not open. |
| T4 | The Frugal Architect: "Laws of Frugal Architecture" | Werner Vogels | thefrugalarchitect.com (written companion to his re:Invent 2023 keynote; the keynote link is from memory) | 2023 (from memory) | https://thefrugalarchitect.com/laws/ | n/a | abstract only | Raw text of the index page: the seven law titles only. The page for law III returned HTTP 403 and was not pursued. |
| I1 | Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region | AWS (first party) | AWS post-event summary | event 25 Nov 2020 | https://aws.amazon.com/message/11201/ | n/a | partial read | Raw text. Read the event description, root cause, and the "learnings" for Kinesis. The sections on Cognito, CloudWatch and other dependent services were read only at their openings. |
| I2 | More details about the October 4 outage | Santosh Janardhan (Meta, first party) | Engineering at Meta | posted 5 Oct 2021 | https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/ | n/a | full text read | Raw text of the whole post. |
| I3 | Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region | AWS (first party) | AWS post-event summary | event 28 Feb 2017 | https://aws.amazon.com/message/41926/ | n/a | partial read | Raw text. Read the cause, the restart paragraphs and the changes being made. The paragraph on the status dashboard was not read. |
| I4 | N° 33-1996: Ariane 501 - Presentation of Inquiry Board report | European Space Agency (first party press release) | ESA | 23 Jul 1996 | https://www.esa.int/Newsroom/Press_Releases/Ariane_501_-_Presentation_of_Inquiry_Board_report | n/a | full text read | Raw text of the press release, which quotes the report's conclusion. **The Inquiry Board report itself was not opened**: for the report the level is `secondary summary` (first-party). |

Discarded candidates: Knight Capital (the regulator's order; not fetched, and from memory the
cause is a deployment and process failure more than a design decision). Roblox October 2021
post-mortem (not fetched; four sources were enough). Conference talks on design docs: none
confirmed with a transcript, so none listed.

---

## 2. What each accessed source teaches

### T1 Hohpe, "Thinking Like an Architect" (transcript, read in part)

- The architect should not be the smartest person in the room who decides for everyone; the job
  is to help others reach better decisions by seeing impacts and trade-offs.
  `[verified: read in transcript]`
  - Quote for checking: "You're an IQ amplifier for everyone else."
- "Architecture is the business of tradeoffs" appears in the transcript in a passage on layering
  and replaceability. `[verified: read in transcript]`
- **Options.** Standardising some things (interfaces, protocols) gives up some options in order
  to gain others (language choice, moving provider, scaling up). Being able to defer a decision
  has value, and that value rises with uncertainty; he ties this to option pricing.
  `[verified: read in transcript]` This is the best source found for "design under uncertainty":
  the more unpredictable the future load or need, the more a kept-open choice is worth.
  - Quote for checking: "The more uncertainty there is, the more volatility there is, the more
    valuable these options become."
- Sketches should emphasise the trade-off at hand; a blueprint that shows everything is not the
  architect's contribution. `[verified: one passage read]`
- Not verified: the event and date (from a search listing only).

### T2 Hickey, "Simple Made Easy" (abstract only)

- The page summary says the talk sets simplicity against easiness and argues that choosing
  easiness can end in complexity. `[verified: summary read; talk not read or watched]`
- Supports no claim on the page. A watch-next lead only.

### T3 Ousterhout at Talks at Google (could not access)

- Nothing read. See `written-sources.md` W19 and W20 for the author's own free written material.

### T4 Vogels, The Frugal Architect (index only)

- The index lists seven laws. Two titles are relevant: "Make Cost a Non-functional Requirement"
  and "Architecting is a Series of Trade-offs". `[verified: titles read; bodies not read]`
- Supports at most the statement that the site names those laws.

---

## 3. Real incidents where the cause was a design decision

### I1 Amazon Kinesis, US-EAST-1, 25 November 2020 (partial read)

- **What happened.** A "relatively small addition of capacity" to the Kinesis front-end fleet,
  made between 2:44 AM and 3:47 AM PST, was the trigger. AWS says in so many words that it was
  the trigger, "though not root cause". Other AWS services that use Kinesis were affected.
  `[verified]`
- **Mechanism.** Each front-end server keeps a cache (membership and shard ownership) and, to
  talk to its peers, creates operating system threads for each of the other servers in the
  front-end fleet. So the threads each server needs are directly proportional to the number of
  servers. The added capacity took every server in the fleet over the maximum number of threads
  the operating system configuration allowed. Cache construction then failed, and servers were
  left with useless shard maps and could not route requests. Root cause was confirmed at 9:39 AM
  PST; it had first looked like memory pressure. `[verified]`
- **Why it is a design decision, not a coding bug.** The code did what it was written to do. The
  structure (every server holds a thread per peer) had a cost that grows with fleet size and
  meets a fixed limit. Nothing was wrong at smaller sizes. `[derived]` from the verified
  mechanism.
- **Fix.** Short term: move to larger servers so there are fewer of them and fewer threads each;
  add fine-grained alarms on thread consumption; finish testing a higher thread limit. Also move
  some large internal users to a separate, partitioned front-end fleet. Medium term: speed up
  "cellularization" of the front-end fleet, which AWS describes as an approach to isolate the
  effects of failure within a service. `[verified]`
- **Use on the page.** A strong case for "consequences that appear only at scale". Explain a
  thread in a few words; do not use the word shard without explaining it, or leave it out.

### I2 Facebook (Meta), 4 October 2021 (full text read)

- **What happened.** During routine maintenance, a command meant to assess the availability of
  global backbone capacity "unintentionally took down all the connections in our backbone
  network", disconnecting the company's data centres from each other. `[verified]`
- **Mechanism, part 1.** An audit tool was designed to stop commands like this; a bug in that
  tool let it through. `[verified]` This part is a coding bug.
- **Mechanism, part 2, the design decision.** To keep operation reliable, the DNS servers were
  designed to withdraw their BGP route advertisements if they could not reach the data centres,
  since that normally indicates an unhealthy network connection. With the whole backbone gone,
  every location declared itself unhealthy and withdrew, so the DNS servers became unreachable
  from the internet although they were still running. `[verified]` A rule that is sensible for
  one site failing made a total failure worse. `[derived]`
- **Mechanism, part 3.** The loss of DNS also broke many of the internal tools normally used to
  investigate and fix outages. Data centres are designed to be hard to get into and the hardware
  hard to modify even with physical access, so sending people on site took extra time.
  `[verified]`
- **The author names the trade-off himself.** Hardening against unauthorised access slowed
  recovery, and he judges it worth it: greatly increased day-to-day security against slower
  recovery from a hopefully rare event. `[verified]`
  - Quote for checking: "I believe a tradeoff like this is worth it".
- **Recovery.** Services were brought back gradually, because turning everything on at once
  risked a new round of crashes from the traffic surge; the post mentions dips in power use "in
  the range of tens of megawatts" and credits earlier "storm" drills. `[verified]`
- **Use on the page.** The best single case found: a first-party account in which a design choice
  made for reliability, and another made for security, each had a cost that showed only under an
  unusual failure, and the author states the trade-off was deliberate. Explain DNS and BGP in a
  sentence each, or describe them by function (the directory that turns names into addresses;
  the announcements that tell the internet how to reach it).

### I3 Amazon S3, US-EAST-1, 28 February 2017 (partial read)

- **What happened.** A command entered incorrectly removed a larger set of servers than intended.
  The removed servers supported two S3 subsystems, the index subsystem and the placement
  subsystem, which then needed a full restart. `[verified]`
- **Design aspects AWS names.** The tool "allowed too much capacity to be removed too quickly";
  AWS changed it to remove capacity more slowly and to refuse to take a subsystem below its
  minimum required capacity. The index and placement subsystems had not been completely restarted
  in the larger regions "for many years", S3 had grown massively, and restart with its safety
  checks took longer than expected. AWS describes splitting services into small partitions it
  calls cells, to reduce "blast radius" and make recovery testable, and says further partitioning
  of the index subsystem was moved forward. `[verified]`
- **Use on the page.** A second, shorter case for "over years": a recovery path that nobody had
  exercised at the current size. The trigger was a human slip; the length of the outage was a
  property of the design. `[derived]`

### I4 Ariane 5 flight 501, 4 June 1996 (press release read in full; inquiry report not opened)

- **What happened.** About 40 seconds after the start of the flight sequence, at about 3700 m,
  the launcher veered off its path, broke up and exploded. `[verified: press release]`
- **Cause, as the press release quotes the Inquiry Board.** Complete loss of guidance and
  attitude information 37 seconds after the start of the main engine ignition sequence, "due to
  specification and design errors in the software of the inertial reference system".
  `[verified: quoted in the press release]`
- **Detail in the release.** The alignment function of the inertial reference system served a
  purpose only before lift-off but remained operative afterwards, and was not taken into account
  in the simulations; tests were not representative enough. The release also says the report
  makes its recommendations "without implicating the system architecture". `[verified]`
- **Not verified.** The commonly told detail (a numeric conversion overflow in software reused
  from Ariane 4) is `[unverified: memory]`; it is in the report, which was not opened. Do not
  put it on the page unless the fact checker reads the report.
- **Use on the page.** An inquiry that names "specification and design errors" in so many words.
  Use only what the press release says. Note the tension with "without implicating the system
  architecture": the inquiry's "design" is the design of one subsystem's software.

---

## 4. Numbers

| Number | Source | Date | Context | Verified? |
|---|---|---|---|---|
| Capacity added 2:44 AM to 3:47 AM PST; root cause confirmed 9:39 AM PST | I1 | 25 Nov 2020 | Times in the first-party summary | Read in raw text |
| Threads per front-end server proportional to fleet size | I1 | 2020 | Stated relation, no figure given | Read in raw text |
| Power dips "in the range of tens of megawatts" per data centre | I2 | 4 Oct 2021 | During the outage | Read in raw text |
| About 40 seconds; about 3700 m; 37 seconds after start of main engine ignition sequence (30 seconds after lift-off) | I4 | 4 Jun 1996 | Press release wording | Read in raw text |
| Talk lengths 49:33 (T1) and 01:01:26 (T2) | InfoQ pages | read 2026-12-24 | Shown on the pages | Read in raw text |

No outage duration is given here for I1, I2 or I3: I did not read a stated total in the passages
I read, and none should be put on the page from memory.

---

## 5. Watch or read next

None of these was watched.

Beginner friendly:

- **I2, "More details about the October 4 outage"** (short post; length not stated on the page).
  Read in full. Plain language, and the author names the trade-off.
- **T1, Gregor Hohpe, "Thinking Like an Architect"** (49:33, with a transcript on the page).
  Transcript read in part. Good on the role being about trade-offs and kept-open options.

Senior:

- **I1, the Kinesis event summary.** Read in part. A structure whose cost grows with fleet size.
- **T2, Rich Hickey, "Simple Made Easy"** (01:01:26). Abstract only: recommended on the strength
  of the page summary and the library survey's entry, and the ledger must say it was not read.
- **T3, Ousterhout at Talks at Google.** Could not access. List only if the owner watches it, or
  with a plain note that nothing was read; the author's lecture notes (W20 in the written notes)
  are the safer pick.

---

## 6. Open items for the fact checker

1. T1: confirm event and year on the InfoQ page (I have them from a search listing only).
2. I1: re-read the sentence "The trigger, though not root cause" and the thread paragraph; check
   that "directly proportional" is the source's wording (it is in the text I read).
3. I2: confirm the page's claim that the DNS servers withdrew advertisements by design, in the
   paragraph beginning "To ensure reliable operation".
4. I4: the page may quote only the press release. If the page wants the overflow detail, someone
   must open the Inquiry Board report.
5. I3: confirm "for many years" and the tool change.
6. T2, T3, T4 support no claim.

---

## 7. Could not source

- **Any talk at `transcript read`.** T1's transcript was read in part only.
- **Ousterhout's Talks at Google talk** (T3): page gave no content; no official transcript found.
- **The Ariane 501 Inquiry Board report itself**: only ESA's press release was read.
- **The Frugal Architect law pages**: the law III page refused the request (403).
- **A first-party talk on design-doc practice with a transcript**: none confirmed.
- **Total outage durations** for I1, I2 and I3: not read in the passages covered.
