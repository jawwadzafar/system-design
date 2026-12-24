# Talks, videos and incidents: "What do you need to know before you design anything?"

Slug: `requirements-first`. Area: method. Researcher pass over conference talks and published
incident reports. Written sources are in `written-sources.md` in this folder (its IDs S1 to S11
are referred to below). Date of access for every URL: 2026-12-24.

## How to read this file (honesty notes)

- **Nothing was watched or listened to.** No talk below is recorded as watched. Where a transcript
  exists, only the parts named in the log were read.
- **How text was read.** Pages and PDFs were downloaded and converted to plain text (`w3m`,
  `pdftotext`) and the text itself was read. Where only a search tool's digest was seen, the level
  is `secondary summary` and no claim rests on it.
- **Incident reports here are investigation-board reports, not service postmortems.** Published
  cases where a wrong or missing *requirement* is named as a cause are rare among web-service
  postmortems; the clearest ones are aerospace and government reports. I1 and I2 are by boards
  appointed by the organisations that had the failure. I3 is by an external government auditor and
  is flagged as not first-party.
- Tags: `[verified: read in source]`, `[unverified: memory]`, `[unverified: digest only]`,
  `[derived]`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (if a page states it) | Tier | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|------------------------------|------|--------------|-----------------|
| T1 | Architecture in the Lead: Scaling Today, Shaping Tomorrow | Ian Arundale, Matthew Clark (BBC) | QCon London 2025; InfoQ page published 3 Sep 2025 | 2025 | https://www.infoq.com/presentations/architecture-scale-change/ | 50:07 (stated on the page) | 2 | partial read | Raw text of the official InfoQ transcript. Read the summary, the opening election-night story, the section "Non-Functional Requirements (NFRs)" and the first part of the scale section. The rest of the transcript (about 80%) was not read. Video not watched. Slides not seen. |
| T2 | The Frugal Architect: "Laws of Frugal Architecture" (written version of a keynote) | Werner Vogels | Speaker's own site. The laws were presented in his AWS re:Invent 2023 keynote (event and year from `research/library-survey.md`, not stated in the text I read) | 2023 | https://thefrugalarchitect.com/laws/ | not stated | 2 | partial read | Raw text of the laws page. Read Law I, Law III and Law VII in full as shown there. Laws II, IV, V, VI not read. The keynote video was not watched. |
| T3 | Trainline architecture talk (exact title not captured) | speaker surname Nikolic per the search digest | QCon, via InfoQ | not captured | https://www.infoq.com/presentations/trainline-architecture/ | not captured | 2 | secondary summary | The page was downloaded but its text was not read. Only a search tool's one-line digest was seen. No claim rests on it and it is not recommended. |
| I1 | Ariane 5 Flight 501 Failure: Report by the Inquiry Board | Board chaired by Prof. J. L. Lions, appointed by ESA and CNES | ESA / CNES | 1996 (dated Paris, 19 July 1996) | Text read from a university-hosted copy: https://csapp.cs.cmu.edu/2e/docs/ariane5rep.html. ESA's own record: https://sci.esa.int/web/cluster/-/38889-ariane-501-report-by-board-of-inquiry | n/a | 1 | partial read | Raw text. Read the end of section 2.1 (chain of technical events), most of 2.2 (comments on the failure scenario), part of 2.3 on testing, findings n) to t) of section 3.1, section 3.2, and recommendations R1, R9 and R10. Sections 1 and 4 mostly not read. The copy is a mirror, not ESA-hosted; see open items. |
| I2 | Mars Climate Orbiter Mishap Investigation Board, Phase I Report | NASA board (chair's name not captured in what I read) | NASA | 1999 (10 Nov 1999) | https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf | n/a | 1 | partial read | Raw text. Read the executive summary's root cause passage, section 4 "MCO Root Cause", Contributing Cause No. 1, and the "Process" observation with its recommendation. Other contributing causes and the Mars Polar Lander sections not read. |
| I3 | Healthcare.gov: Ineffective Planning and Oversight Practices Underscore the Need for Improved Contract Management (GAO-14-694) | U.S. Government Accountability Office | GAO | 2014 (July) | https://www.gao.gov/assets/gao-14-694.pdf | n/a | 1 (official audit; **not first-party**) | partial read | Raw text. Read the "What GAO Found" summary, the section "Requirements for Developing the FFM System Were Not Well Defined When the Task Order Was Issued", and the section "New and Changing Requirements Drove Cost Increases". The rest of the report (contract types, oversight, recommendations) not read. |
| I4 | How Discord Stores Billions of Messages ("The big surprise") | Stanislav Vishnevskiy | Discord engineering blog | 2017 (13 Jan) | https://discord.com/blog/how-discord-stores-billions-of-messages | n/a | 1 | partial read | Same document as S9 in the written notes. The incident passage was read in full in raw text. |

### Fetches that failed

| What | URL | What happened |
|------|-----|---------------|
| Ariane 501 report, first mirror tried | a University of Minnesota course page found by search | The download produced no file. A second university mirror was used (I1). |
| Ariane 501 report on ESA's site | https://sci.esa.int/web/cluster/-/38889-ariane-501-report-by-board-of-inquiry | Page loaded, but the extracted text was site navigation only (about 480 words). The page title confirms the record exists. The report body was not read from ESA. |
| Frugal Architect, Law I on its own page | a guessed sub-page URL under thefrugalarchitect.com/laws/ | Returned "Access Denied". The law text was read from the laws index page instead (T2). |
| Prime Video monitoring-service article | see S10 in the written notes | Redirects to a general Amazon page. Not used. |

### Candidates considered and not used

- A QCon talk on timelines at a large social network (read/write shape driving fan-out choice):
  not searched for or confirmed this session, so not listed or recommended. `[unverified: memory]`
- A talk version of the NALSD chapter (S1): not searched for. `[unverified: memory]`
- General "system design interview" videos on educational channels: tier 3, and none was
  confirmed this session, so none is listed.

---

## 2. What each accessed source teaches

### T1. BBC, "Architecture in the Lead" (official transcript, parts read)

- The speakers separate functional requirements ("hopefully, your organization knows what it
  needs") from non-functional ones, and recommend a concrete, cheap exercise: sit down with a long
  catalogue of qualities (they point to the one on arc42.org and are unsure whether it lists 142
  or 151), accept that you want most of them, and pick the few to "really bake in" to the
  architecture. They say the list will differ for each organisation. `[verified: read in source]`
- Their three for big events such as general elections are elasticity, resilience and security.
  They chose "elasticity" over the broader "scalability" on purpose, because their load is spiky:
  very large audiences for short periods. `[verified: read in source]` This is a good example of a
  requirement made specific enough to steer a design. `[derived]`
- The reason given for resilience is a constraint peculiar to the event: on election night "you
  can't run the election again". `[verified: read in source]`
- The traffic shape is itself stated as a requirement input: one spike they knew would come (exit
  poll at 10 p.m.) but not how big, and later spikes from breaking-news alerts they could not
  predict. `[verified: read in source]`
- The opening story (election night, 12 December 2019): exit-poll results were ingested and
  visible through the API but did not appear on the website or apps; the servers were in data
  centres the team did not control and the people who ran them were not working. The speakers'
  own verdict: "We've effectively built something that is unmaintainable." The transcript then
  cuts away as a joke, and I did not read far enough to find the technical cause.
  `[verified: read in source]` for the story as told; the root cause is not known to me.
- Not read: the resilience and security sections, the technology detail, the soft-skills part.

### T2. Werner Vogels, The Frugal Architect (speaker's written version, three laws read)

- Law I, "Make Cost a Non-functional Requirement". It defines a non-functional requirement as
  criteria for judging the operation of a system, as distinct from specific features, lists
  accessibility, availability, scalability, security, portability, maintainability and compliance
  as examples, and says cost is the one that "often goes overlooked". It argues for considering
  cost early and continuously so that features, time to market and efficiency can be balanced.
  `[verified: read in source]`
- Law III, "Architecting is a Series of Trade-offs". Cost, resilience and performance are
  non-functional requirements "often at tension with each other", and the task is to find the
  balance that fits "your risk tolerance and budget". `[verified: read in source]`
- Law VII, "Unchallenged Success Leads to Assumptions". Teams assume that what worked will stay
  the best choice, which discourages questioning. `[verified: read in source]` Relevant to this
  page as the mechanism behind inherited requirements (compare I1). `[derived]`
- That these laws were delivered in the re:Invent 2023 keynote is from the library survey, not
  from the text read here.

### T3. Trainline talk

Not accessed beyond a search digest. No claims.

---

## 3. Real incidents

### I1. Ariane 5 Flight 501, 4 June 1996: an inherited requirement and a missing one

Board appointed by ESA and CNES; read in raw text from a university-hosted copy.

- **What happened.** The maiden flight of Ariane 5 failed about 40 seconds after lift-off. The
  board's stated cause: complete loss of guidance and attitude information 37 seconds after the
  start of the main engine ignition sequence (30 seconds after lift-off), "due to specification
  and design errors in the software of the inertial reference system". `[verified: read in source]`
- **Mechanism.** Both inertial reference systems (active and backup, running the same software)
  shut down when converting a 64-bit floating point value to a 16-bit signed integer raised an
  unhandled error. The value was a "horizontal bias" figure tied to horizontal velocity. It was
  far higher than expected because Ariane 5's early trajectory builds horizontal velocity much
  faster than Ariane 4's (finding p says five times more rapidly). `[verified: read in source]`
- **The inherited requirement.** The failing code was an alignment function that is only
  meaningful before lift-off. It kept running for about 40 seconds of flight because of a
  requirement written more than 10 years earlier for older Ariane models, to allow a quick
  restart after a late hold in the countdown. The board says the feature had been used once, in
  1989 on Flight 33, and that "the same requirement does not apply to Ariane 5"; it was kept for
  commonality. `[verified: read in source]`
- **The missing requirement.** The board says it was jointly agreed not to include Ariane 5
  trajectory data in the inertial system's requirements and specification, and that the
  specification "does not contain the Ariane 5 trajectory data as a functional requirement". So
  the function was never tested under simulated Ariane 5 flight conditions. `[verified: read in source]`
- **A competing requirement hid the risk.** Not all conversions were protected because a maximum
  workload target of 80% had been set for the computer. Seven variables were analysed, four were
  protected, three were left unprotected on reasoning that they were physically limited or had
  large margin. The board found no justification recorded in the source code.
  `[verified: read in source]`
- **A requirement that made it worse.** The system specification said that on any exception the
  processor should be shut down. The board calls this a bias towards handling random hardware
  failure; applied to a design error present in both units, it switched off two healthy pieces of
  equipment. `[verified: read in source]`
- **Fix (recommendations read).** R1: switch off the alignment function immediately after
  lift-off. R10: include trajectory data in specifications and test requirements. R9: include
  external participants when reviewing specifications, code and justification documents.
  `[verified: read in source]`
- **Lesson for the page.** `[derived]` Requirements have an environment. A component reused in a
  new environment carries the old environment's requirements unless someone restates them, and a
  requirement absent from the specification is also absent from the tests.

### I2. Mars Climate Orbiter, 23 September 1999: a requirement that existed and was not checked

NASA's own Mishap Investigation Board, Phase I report; read in raw text.

- **What happened.** The spacecraft was lost at Mars orbit insertion. At insertion its trajectory
  was about 170 kilometres lower than planned. `[verified: read in source]`
- **Mechanism.** A ground software file used in trajectory models reported thruster impulse in
  English units (pound-force seconds). The project's Software Interface Specification required
  metric (newton-seconds). The navigation software therefore underestimated the effect of each
  small thruster firing by a factor of 4.45. Those firings happened 10 to 14 times more often than
  the navigation team expected, because the spacecraft's solar array was asymmetric, so small
  errors accumulated over the nine-month cruise. `[verified: read in source]`
- **Why it was not caught.** The board: the interface specification "was developed but not
  properly used" in developing and testing the ground software; end-to-end testing against the
  specification "did not appear to be accomplished". The trajectory modellers assumed the data was
  in metric "per the requirements". `[verified: read in source]`
- **Fix.** For the following mission the board recommended a system verification matrix covering
  all project requirements, including all interface control documents, reviewed at each major
  review. `[verified: read in source]`
- **Lesson for the page.** `[derived]` This is the counter-case to I1: the requirement was written
  down correctly and still did nothing, because nothing verified it. A requirement is only useful
  if the design is checked back against it (compare the closing check in S1). Units and conditions
  are part of the requirement.

### I3. Healthcare.gov, launched October 2013: building before the sizing facts existed

U.S. GAO audit report GAO-14-694 (July 2014). **Not first-party**: GAO is an external auditor of
the agency (CMS) that ran the project. It is an official primary document, but the skill asks for
first-party incident accounts, so the writer should decide whether to use it and should say what
kind of source it is. Its scope is contracts and oversight, not architecture.

- **What was unknown.** CMS issued the development task orders "when key technical requirements
  were unknown, including the number and composition of states to be supported and, importantly,
  the number of potential enrollees". At that time it did not know how many states would run their
  own marketplaces, nor the size of their uninsured populations, and had not finished the
  rulemaking that defined key marketplace requirements. `[verified: read in source]`
- **How the gap was written down.** The statement of work said the system "must be sufficiently
  robust to provide support of state exchange requirements at any point in the life cycle", and
  asked for a solution that is "flexible, adaptable, and modular". `[verified: read in source]`
  That is a requirement with no number in it. `[derived]`
- **A contrast inside the same project.** Officials told GAO that requirements for the data hub
  were more clearly defined when its order was issued, and that CMS had been able to build a
  prototype and a clear technical framework for it, which it could not do for the marketplace
  system because requirements were still changing. `[verified: read in source]`
- **Outcome GAO attributes.** Cost increases, schedule slips and delayed functionality "due
  primarily to changing requirements that were exacerbated by oversight gaps". Marketplace system
  obligations rose from $56 million to more than $209 million between September 2011 and February
  2014; data hub obligations from $30 million to nearly $85 million. An additional $36 million and
  $23 million were obligated in 2012 "in large part" for requirements added in the first year,
  such as more infrastructure for testing and production and a transactional database. A readiness
  review was moved from March to September 2013, and the site launched "without verification that
  it met performance requirements". `[verified: read in source]`
- **Limits.** GAO does not, in the parts read, tie the launch-day failures to a specific technical
  cause. Do not use this report to explain why the site was slow or down. `[derived]`
- **Lesson for the page.** `[derived]` Some facts cannot be known in time (here they depended on
  decisions by states and on regulation). The honest alternatives are to state an assumed number
  and design to it, or to prototype; "robust enough for anything" is not a requirement.

### I4. Discord, about six months after its Cassandra cut-over (2016): an operation missing from the list

First-party engineering article (S9 in the written notes); incident passage read in full.

- **What happened.** Cassandra became unresponsive, running 10-second stop-the-world garbage
  collection pauses constantly. One channel took 20 seconds to load. `[verified: read in source]`
- **Mechanism.** A public server had deleted millions of messages through the API, leaving one
  message in the channel. Cassandra records deletes as tombstones; loading the channel meant
  scanning millions of them. `[verified: read in source]`
- **Fix.** Tombstone lifespan lowered from 10 days to 2 days (possible because repairs ran
  nightly), and query code changed to track empty buckets and skip them. `[verified: read in source]`
- **Tie to requirements.** The article's requirement list and workload analysis, written before
  choosing the database, cover random reads, a roughly 50/50 read/write ratio, scaling and
  operations. Bulk deletion does not appear in them. `[verified: read in source]` for the list;
  that the omission is why the team was surprised is `[derived]` (the article itself calls it
  "the big surprise").
- The exact date is not given; "about 6 months" after the cut-over, with the article written in
  January 2017 "just over a year" after the switch. `[verified: read in source]`

---

## 4. Numbers stated in these sources

All read in raw source text unless marked.

| Number | Source | Date | Context and conditions |
|--------|--------|------|------------------------|
| Peak of about 38,000 requests per second, about 10 times the usual level of around 4,000 | T1 | talk at QCon London 2025; refers to the UK general election "last year" (2024, inferred) | BBC web traffic as stated by the speakers on stage. Not independently published in what I read. |
| 100,000 to 200,000 requests per second during denial-of-service attacks | T1 | same | Speakers' statement; no period or method. |
| 142 (or 151) non-functional requirements in the arc42 catalogue | T1 | same | The speaker says he cannot remember which. **Do not cite a count.** The arc42 site was not opened. |
| Failure about 40 seconds after lift-off; loss of guidance 37 seconds after start of main engine ignition (30 seconds after lift-off) | I1 | report of 19 July 1996 | Ariane 5 Flight 501, 4 June 1996. |
| Alignment function runs for 50 seconds after start of flight mode, i.e. about 40 seconds of flight | I1 | same | Timing inherited from an Ariane 4 requirement. |
| Feature behind that requirement used once, in 1989, on Flight 33 | I1 | same | Board's statement. |
| Horizontal velocity builds up five times more rapidly than on Ariane 4 | I1 | same | Finding p. |
| Workload target of 80% for the inertial system computer; 7 variables at risk, 4 protected, 3 not | I1 | same | Board's account of the protection decision. |
| Factor of 4.45 (1 pound-force = 4.45 newtons) | I2 | report of 10 Nov 1999 | Underestimate of each small-force event. |
| Desaturation events 10 to 14 times more frequent than expected | I2 | same | Compared with the navigation team's expectation, attributed to the asymmetric solar array. |
| Trajectory about 170 km lower than planned at insertion | I2 | same | Mars orbit insertion, 23 Sep 1999. |
| $56 million to more than $209 million (marketplace system); $30 million to nearly $85 million (data hub) | I3 | report of July 2014 | Contract obligations, September 2011 to February 2014. Obligations, not final cost. |
| Additional $36 million and $23 million obligated in 2012, largely for added requirements | I3 | same | First year of development. |
| A separately added requirement initially expected to cost at least $2.5 million | I3 | same | A separate server for insurers' claims and enrollment data, added 2012. |
| 10-second garbage collection pauses; 20 seconds to load one channel; tombstone lifespan 10 days to 2 days | I4 | article of 13 Jan 2017 | One Cassandra message cluster; see written notes S9. |

No number in this file was taken from a tool's digest.

---

## 5. Watch or read next

**None of these was watched by the researcher.** Lengths are given only where a fetched page
states them.

### Beginner friendly

1. **I4 / S9, "How Discord Stores Billions of Messages"** (article, read in part). A short, plain
   account of a real requirement list and the one thing it missed.
2. **T1, BBC, "Architecture in the Lead", QCon London 2025** (video 50:07 per the InfoQ page, with
   an official transcript; about a fifth of the transcript was read). Recommended for the
   "pick your top three qualities" exercise, on the strength of the passages read. I cannot vouch
   for the unread four fifths.

### Senior

3. **I1, Ariane 501 Inquiry Board report** (report, read in part; roughly 6,000 words as
   extracted). The classic primary source on reused requirements. Sections 2.2 and 3.1 are the
   ones to read.
4. **I2, Mars Climate Orbiter Phase I report** (report, read in part; no length claimed). Read the root cause section and the
   "Process" observation.
5. **T2, The Frugal Architect laws** (web page, three of seven laws read). Short. For the argument
   that cost belongs in the requirement list from day one.

---

## Open items for the fact checker

1. **Ariane report provenance.** The text was read from a university-hosted copy, not from ESA.
   Compare the quoted passages (2.2, findings p and r, 3.2, R1 and R10) against an ESA-hosted copy
   before the page cites them, and cite ESA's record URL.
2. **I3 is not first-party.** Confirm the page describes GAO-14-694 as an audit, and that it makes
   no claim about the technical cause of the launch failures.
3. **T1 election dates.** "12th of December 2019" is stated in the transcript. The year of the
   38,000 requests-per-second peak is inferred as 2024 from "last year" at a 2025 conference.
   Confirm or drop the year.
4. **T1 root cause.** The 2019 story's cause was not found in the part read. Do not state one.
5. **T2 event.** That the laws come from the re:Invent 2023 keynote rests on the library survey,
   not on the text read here.
6. **MCO report length and chair.** Not captured. Do not state either without re-reading.
7. **I4 "omitted from the list" is my inference.** Re-read the requirement list in the article to
   confirm deletes are not mentioned in the sections I did not read (data modelling, eventual
   consistency, migration). The eventual consistency section, which I skipped, explains tombstones
   and may mention deletes as a known behaviour.
8. **Discord dates.** "July" and "December" message counts are taken to be 2016.
9. **Gate.** Tier 1 or 2 sources at `partial read` or better in this file: T1, T2, I1, I2, I3, I4.
   No talk reached `transcript read`, because no transcript was read in full.
