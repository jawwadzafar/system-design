# Talks, videos and incidents: "One service or many?"

Research notes. Scope: conference talks, podcasts and first-party accounts of things going
wrong. Papers and articles are in `written-sources.md` (IDs S1 to S17 refer to that file).
Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I cannot play media. Every talk below was
  reached through the official transcript published by the event's own site, or not at all.
- Pages were downloaded with an ordinary request and the extracted text read directly
  (**raw**). No summarising tool's digest is relied on for any claim. One web search returned a
  tool-written summary of results; it was used only to find URLs.
- Where a transcript was read in part, the level is `partial read` and the row says which part.
  `transcript read` is used only for a whole transcript, and no talk here reached it.
- Video length is given only where the fetched page states it.
- Short quotes are under 25 words.

## 1. Source access log

| # | Title | Speaker | Event or publisher | Year | URL | Length | Tier | Access level | How |
|---|-------|---------|--------------------|------|-----|--------|------|--------------|-----|
| T1 | To Microservices and Back Again | Alexandra Noonan (Segment) | QCon London 2020; transcript published by InfoQ 26 May 2020 | 2020 | https://www.infoq.com/presentations/microservices-monolith-antipatterns/ | 44:38 (stated on page) | 1 (first-party account) | partial read | raw. Official transcript: roughly the first half read in full (short lines filtered), from the opening to the 2017 state; the second half read as keyword-matched lines covering the migration, results and trade-offs. Q&A not read. Slides not opened. |
| T2 | Monolith Decomposition Patterns | Sam Newman | QCon London 2020; transcript published by InfoQ 5 May 2020 | 2020 | https://www.infoq.com/presentations/microservices-principles-patterns/ | 49:44 (stated on page) | 2 | partial read | raw. Official transcript: the opening section in full, through the kinds of monolith and the distributed monolith, plus the "monolith is not the enemy" line. The decomposition patterns that make up most of the talk were not read (they belong to other pages). |
| T3 | Do Microservices' Benefits Supersede Their Caveats? A Conversation with Sam Newman | Sam Newman, interviewed by Olimpiu Pop | InfoQ podcast, 16 June 2025 | 2025 | https://www.infoq.com/podcasts/microservices-benefits-supersede-caveats/ | not captured | 2 | partial read | raw. Official transcript: the definition of a microservice, the "is the cost worth the benefits" and "when not to implement" answers, and the "monolith first" answer. Rest not read. |
| R1 | Goodbye Microservices | Alexandra Noonan | Segment blog | 2018 | see S7 | n/a | 1 | partial read | The written version of T1. Logged as S7. |
| R2 | Scaling up the Prime Video audio/video monitoring service and reducing costs by 90% | Marcin Kolny | Prime Video Tech | 2023 | see S8 | n/a | 1 | partial read (archived copy) | Logged as S8, with the caveat about the archive. |
| R3 | Introducing istiod | Craig Box | Istio blog | 2020 | see S12 | n/a | 1 | partial read | Logged as S12. |

### Fetches that failed

| Source | URL | Result |
|---|---|---|
| Uber, "Introducing Domain-Oriented Microservice Architecture" | https://www.uber.com/blog/microservice-architecture/ | HTTP 406 "Not Acceptable". Logged `could not access` (S15). Not retried another way. |
| InfoQ, guessed URL for Newman's talk | https://www.infoq.com/presentations/monolith-decomposition-patterns/ | 404. My guess at the address was wrong; the real page is T2. |
| Prime Video Tech original post | see S8 | Redirects to a general company page. Read from an archive snapshot; see S8 and Q1 in the written notes. |

### Candidates not pursued or not confirmed (discarded)

These are from memory. None was opened, none is confirmed, none supports a claim, and none
should be recommended on the page without a check.

- Matt Ranney, "What I Wish I Had Known Before Scaling Uber to 1000 Services" (GOTO 2016).
  `not confirmed (model memory)`
- Kirsten Westeinde's conference talk version of "Deconstructing the Monolith".
  `not confirmed (model memory)`
- Simon Brown, "Modular Monoliths" (GOTO 2018). Shopify's post S9 mentions a GOTO18 talk by
  Simon Brown on modular monoliths, which confirms it exists; the talk page was not opened.
  `abstract only` at best; treat as unconfirmed.
- Stefan Tilkov's talk with Otto's tech lead, mentioned in S6. Not opened.

## 2. What each accessed source teaches

All claims below are `[verified: read in transcript]` unless marked otherwise.

### T1. Noonan, "To Microservices and Back Again"

The same story as S7, with dates and context the post lacks.

- Segment launched in 2013 as a monolith, chosen for low operational overhead when the company
  was its founders.
- After about a year, the shared queue's head-of-line blocking drove a move to one worker and
  queue per destination in 2014. A customer not using a failing partner was still delayed by
  it; splitting fixed that.
- What the split gave them: isolation between destinations; test isolation once repositories
  were split; and visibility for free, because per-service metrics showed at once which
  destination was leaking memory or backing up. She notes a monolith can give the same
  visibility, but not for free.
- In 2015 the cost was acceptable: few engineers, about 20 destinations.
- By 2017: over 140 services, queues and repositories. A one-line fix to a shared library
  could be shipped to one service in about an hour, but rolling it across all of them was at
  least a week of one person's work.
- The split had not removed head-of-line blocking; it had moved it down a level, to one
  customer's rate-limited traffic delaying other customers of the same destination.
- They moved back in two steps: one repository with one version of each dependency (finished
  summer 2017), then one worker fed by a new queueing system (finished early 2018).
- Costs of moving back: isolation was the most frequent and least foreseen problem, since an
  uncaught error in one destination's code could now crash a worker serving all of them;
  visibility had to be rebuilt by hand.
- Her lesson is about timing, not a winner: had they started with microservices in 2013, the
  overhead might have sunk them; the choice should fit the team at the time.

### T2. Newman, "Monolith Decomposition Patterns" (opening section only)

- The property he keeps returning to is **independent deployability**: change one service and
  release it without changing the rest.
- "Monolith" for him is a unit of deployment. He lists kinds: the single-process monolith; the
  **modular monolith** (one deployment, code divided into modules that teams can work on
  separately), which he calls "a highly underrated option"; and the **distributed monolith**.
- **Distributed monolith**: code runs in separate processes that talk over a network, yet the
  whole system has to be deployed together in a lockstep release. It carries the difficulties
  of a distributed system and those of a single deployment unit at once.
- Causes he names: service boundaries in the wrong place, so one piece of business logic is
  spread across many services and changes cut across teams; and release practices that ship
  everything together for so long that the architecture settles around them.
- A tell: an organisation with a full-time release coordination role.
- Sometimes the right fix is to merge back into a single process.
- He says the word monolith has become a stand-in for "legacy", and argues that is unfair:
  "The monolith is not the enemy."
- A single-process monolith with a separate database is already a simple distributed system.

### T3. Newman, InfoQ podcast (2025)

- His definition: a service is a program that exposes interfaces over a network; a
  microservice is one that is independently deployable. Avoiding shared databases exists to
  serve that property.
- He calls microservices an "architecture of last resort" because of the complexity a more
  distributed system adds, and says many users would be better off without them.
- A modular monolith does not give the same organisational autonomy as microservices, but may
  give enough for less cost.
- When not to: when you cannot state the outcome you want. If the reason is load, he asks
  whether a bigger machine or several copies of the monolith behind a load balancer were tried.
- Three cases he singles out as worse fits: early-stage startups; new or poorly understood
  domains, where module boundaries are hard to find; and software shipped to customers to
  install and run themselves.
- He says his advice for over a decade has been to start with a monolith, and that he needs to
  be convinced before splitting off a service.

### Not accessed (no claims made)

Uber's domain-oriented architecture post and every item in the discarded list.

## 3. Real incidents

No classic outage postmortem was found that turns on this decision, within the budget. The
first-party accounts below are slow-burning operational failures, which is how this decision
usually goes wrong.

### I1. Segment, 2014 to 2018 (first-party; S7 and T1, raw)

- **What happened.** A pipeline forwarding events to partner APIs grew from one worker to over
  140 services, one per partner. The team ended up with three engineers mostly keeping it
  running, on-call pages for load spikes on tiny services, and no time for new work.
- **Mechanism.** One service, queue and repository per destination made operational work grow
  in step with the number of destinations. Shared libraries drifted to different versions in
  each repository, so a fix meant testing and deploying many services. Each service had its own
  load pattern, which made autoscaling hard to tune.
- **Fix.** One repository with one version of each of 120 dependencies; recorded test traffic
  so the suite no longer called partner APIs; one worker service; a new queueing layer in place
  of per-destination queues.
- **Cost of the fix.** Weaker fault isolation (one destination's bug can crash the shared
  worker), a thinner in-memory cache, and dependency upgrades that touch every destination.

### I2. Prime Video monitoring tool, 2023 (first-party; S8, raw from archived copy)

- **What happened.** A stream-monitoring tool built from serverless components could not get
  past about 5% of its expected load and was too expensive to run at scale.
- **Mechanism.** The orchestration service made several state transitions per second of each
  stream, which hit account limits and was billed per transition. Video frames were passed
  between components through object storage, and the volume of storage calls was costly.
- **Fix.** All components in one process inside one container task; frames passed in memory;
  orchestration inside the instance. When one instance was full, several copies were run, each
  with a subset of detectors, behind a light routing layer.
- **Result as stated.** Infrastructure cost down by over 90%, and capacity for thousands of
  streams.

### I3. Istio control plane, 2020 (first-party; S12, raw)

- **What happened.** Users found installing, configuring, upgrading and debugging a control
  plane made of several services needlessly hard.
- **Mechanism.** The split followed the development teams' boundaries, but the components
  shared one language, one release schedule and near-equal permissions, and were run by one
  team per installation.
- **Fix.** One binary (istiod) built from the same code and contracts, the default from
  Istio 1.5.

## 4. Numbers stated in these sources

All read in raw text. Each is the speaker's or author's own figure, with no independent check.

| Number | Source | Date | Context |
|---|---|---|---|
| Launched 2013 as a monolith; moved to microservices 2014; back to one repository summer 2017; one worker by early 2018 | T1 | talk 2020 | Segment's destinations pipeline |
| About 10% of requests to destinations fail with a retryable error | T1 | talk 2020, describing about 2014 | Why a shared queue hurt |
| Retries usually 2 to 10 attempts | T1 | talk 2020 | Retry policy at the time |
| About 10 engineers in total in 2015; about 20 destinations then | T1 | talk 2020 | When the overhead was still tolerable |
| Over 140 services, queues and repositories in 2017 | T1, S7 | 2020, 2018 | The breaking point |
| A one-line shared-library fix: about an hour for one service, at least a week across 50-plus destinations | T1 | talk 2020 | Cost of drifted shared code |
| Some destinations accept only about 10 requests a minute | T1 | talk 2020 | Why rate limits caused blocking |
| Destinations team of about 12 | T1 | talk 2020 | Team that did the merge |
| About 2000 to 4000 workers in production | T1 | talk 2020 | After the merge; S7 says 3000+ processes |
| Talk lengths 44:38 (T1) and 49:44 (T2) | InfoQ pages | 2020 | As printed on the pages |
| Cost down over 90%; limit at about 5% of expected load | S8 | March 2023 | See written notes for conditions |

## 5. Watch or read next

None of these was watched. Each recommendation rests on the transcript text read.

### Beginner friendly

- **Alexandra Noonan, "To Microservices and Back Again"** (T1), 44:38. One team's whole
  journey told year by year, with the reasons for each move. The transcript is on the same
  page.
- **Sam Newman, InfoQ podcast, June 2025** (T3). Length not captured. Plain answers to "what
  is a microservice" and "when should I not use them". Transcript on the page.

### Senior

- **Sam Newman, "Monolith Decomposition Patterns"** (T2), 49:44. The opening minutes define
  the kinds of monolith, including the distributed monolith; the rest covers how to split
  incrementally, which I did not read.

Not recommended yet: the discarded candidates, until someone confirms them.

## Open items for the fact checker

1. T1, T2 and T3 are `partial read`. Anyone citing a passage outside the parts listed in the
   log should read it first.
2. T1's dates (2013, 2014, 2017, 2018) and the "about 10%" retryable-error figure appear only
   in the talk, not in the post S7. Re-check them in the transcript.
3. S7 says "3000+ processes" and T1 says "2000 to 4000 workers". Consistent, but different
   wording; use one and cite it.
4. The Prime Video figures rest on an archived copy (see Q1 in the written notes).
5. Simon Brown's GOTO 2018 talk is confirmed only by a mention in S9.
6. Uber's account is not accessed and must not appear as a sourced claim.
7. No first-party outage postmortem was found for this decision. If the page wants one, it
   needs more research.
