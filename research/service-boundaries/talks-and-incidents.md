# Talks, videos and incidents: "Where do you draw a service boundary?"

Scope: where to cut. Whether to split is in `../monolith-or-services/`. Written sources are in
`written-sources.md` (IDs B1 to B20). Research date: 2026-12-26.

## Honesty notes

- **No video or audio was watched or listened to.** Official InfoQ transcripts were downloaded
  and their extracted text read directly.
- All transcripts were read by section and matched passage, so all are `partial read`.
- Video length was not captured reliably; none is given.
- **No first-party incident report was found whose stated cause is a badly drawn service
  boundary.** Section 3 has first-party experience accounts, not outages. Do not call them
  incidents.

## 1. Source access log

| # | Title | Speaker | Event, year | URL | Access level | Part read |
|---|-------|---------|-------------|-----|--------------|-----------|
| T1 | Minimizing Design Time Coupling in a Microservice Architecture | Chris Richardson | QCon Plus May 2021 (InfoQ, Oct 2021) | https://www.infoq.com/presentations/microservices-design-time-coupling | partial read | Intro, "don't repeat yourself", "iceberg" and summary passages |
| T2 | Chris Richardson on Design-Time Coupling in Microservices | Richardson, host Thomas Betts | InfoQ podcast, Jun 2021 | https://www.infoq.com/podcasts/design-time-coupling-microservices | partial read | Definitions, Conway, shared-data anti-pattern, lockstep metric |
| T3 | Sam Newman on Information Hiding, Ubiquitous Language, UI Decomposition and Building Microservices | Newman, host Charles Humble | InfoQ podcast, Sep 2021 | https://www.infoq.com/podcasts/sam-newman-ddd-microservices | partial read | Information hiding, aggregates, bounded contexts, other decomposition inputs (to 17:43 heading and a little after) |
| T4 | The Human Side of Airbnb's Microservice Architecture | Jessica Tai | QCon Plus May 2021 (InfoQ, Nov 2021) | https://www.infoq.com/presentations/airbnb-culture-soa | partial read | Monolith history, the four service types, the dependency-graph retrospective, service blocks |
| T5 | Seven Ways to Fail at Microservices | Holly Cummins | QCon Plus Nov 2021 (InfoQ, Mar 2022) | https://www.infoq.com/presentations/7-microservices-anti-patterns | partial read | Distributed monolith and fragmentation passages |
| T6 | Present and Future of the Microservice Architecture (panel) | Richardson, Cummins, Dave Farley, Glenn Engstrand | QCon Plus Nov 2021 (InfoQ, May 2022) | https://www.infoq.com/presentations/present-future-microservices-architecture | partial read | Lockstep and boundaries, core business objects, service clusters |

### Failed or discarded

| Item | URL | Result |
|---|---|---|
| Eric Evans, DDD and Microservices: At Last, Some Boundaries! (QCon London 2016) | https://www.infoq.com/presentations/ddd-microservices-2016 | abstract only: a tool's digest of show notes and summary; no transcript. Supports no claim. |
| Vlad Khononov, coupling talk (guessed InfoQ URL) | https://www.infoq.com/presentations/coupling-balance-architecture | 404, my guess. Not confirmed. |
| DoorDash, monolith to microservices | https://careersatdoordash.com/blog/how-doordash-transitioned-from-a-monolith-to-microservices/ | HTTP 403. could not access. |
| Uber, DOMA | see B18 | could not access (406). |
| Monzo, network isolation for 1,500 services | https://monzo.com/blog/we-built-network-isolation-for-1-500-services | Fetched, off topic, not used. |
| Udi Dahan, "Finding service boundaries" | none confirmed | Only a slide-share link seen in search results; not opened, not recommended. |

## 2. What each source teaches

- **T1, T2 (Richardson).** Design-time coupling is how far a change in one service forces changes
  in its clients; across teams that means meetings. If two services keep changing in lockstep for
  the same reason, they should probably be one. Each business rule should live in one service; a
  shared library of changing business logic forces all users to upgrade together. Keep the API
  much smaller than what is behind it. Do not share database tables. A service that only exposes
  another's data is not independent of it. `[verified: read in transcript]`
- **T3 (Newman).** Expose nothing by default: anything exposed becomes a contract. A bounded
  context is a form of information hiding. Keep one aggregate's management inside one service;
  one service may hold many aggregates, and the count says little. Domain modelling is his main
  method, with organisation structure laid over it because boundaries are partly subjective.
  Relations between aggregates in different services become ID references resolved by calls.
  `[verified: read in transcript]`
- **T5 (Cummins).** The bad case is fragmenting small, along technical rather than domain lines:
  distribution cost stays and coupling stays, and the compiler no longer catches the mismatch.
  `[verified: read in transcript]`
- **T6 (panel).** Richardson calls lockstep release a sign of wrong boundaries. On objects used
  everywhere (customer, order): Cummins says some only look the same and are used differently,
  so model them separately; where truly shared, expect a rigid, carefully kept contract. Farley
  adds that crossing a context means translating. A panellist suggests not drawing lines until
  the domain model splits cleanly. `[verified: read in transcript]`

## 3. First-party accounts (not incidents)

### Airbnb: many services, tangled graph (T4)

- What happened: a monolith with slow deploys was split quickly, in parallel, into hundreds of
  services. Four service types were agreed (data, business logic or derived, write workflow, UI
  aggregation).
- Mechanism: under delivery pressure services mixed the roles; circular dependencies and
  duplicated code followed, and features needed several teams.
- Response: ownership tooling, then grouping into "service blocks" behind facade APIs, each owned
  by a team, over larger domains, on a shared data layer.
- Open in the talk: where a derived field such as a host's completed-reservation count belongs
  (user block or reservation block).
- `[verified: read in transcript]`. First-party, partial read.
- Reading for the page: a split by technical role did not by itself keep domains separate.
  `[derived]`

### Already covered in step 44

Segment's one-service-per-destination cut and its reversal (`../monolith-or-services/`, T1 and
S7) is also a boundary lesson: the cut followed the failure problem, then shared code tied the
pieces together. Re-read those rows before reusing any detail here.

## 4. Numbers

- Airbnb: deploys taking "hours, sometimes over a day" at worst, and hundreds of services after
  the split. Speaker's account, 2021 talk, read in the transcript. Not load-bearing for this
  page.

## 5. Watch or read next

Not watched; chosen from transcripts.

Beginner friendly
- Newman podcast (T3, transcript): plain account of information hiding and aggregates.
- Cummins, Seven Ways to Fail (T5): why small technical slices hurt.

Senior
- Richardson, design-time coupling (T1): concrete techniques for reducing lockstep change.
- Tai, Airbnb (T4): what hundreds of services did to the dependency graph.

## 6. Open items for the fact checker

- Re-open T1 to T6 and check every attributed point; all are partial reads.
- Confirm speaker attribution inside the T6 panel.
- Publication dates are InfoQ's; event names are as the pages state.
- Do not describe anything here as an incident or an outage.
