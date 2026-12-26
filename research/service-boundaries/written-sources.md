# Research notes: "Where do you draw a service boundary?" (written sources)

Scope: where to cut, once a split is on the table (or when cutting modules inside one
program). Whether to split is step 44; see `../monolith-or-services/`, not repeated here.
Out of scope: how to migrate, cross-service transactions, API style.
Talks and accounts are in `talks-and-incidents.md`. Date of access for every URL: 2026-12-26.

**How sources were read.** Pages and PDFs were downloaded with an ordinary request and the
extracted text (`w3m`, `pdftotext`) read directly. Long documents were read by section or by
matched passage, and are marked `partial read` with the part named. Figures were not seen.
One search tool returned written summaries; they were used only to find URLs.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`.

## 1. Source access log

| ID | Title, author | Year | URL | Tier | Access level | What was read |
|----|---------------|------|-----|------|--------------|---------------|
| B1 | D.L. Parnas, On the Criteria To Be Used in Decomposing Systems into Modules (CACM 15(12)) | 1972 | https://wstomv.win.tue.nl/edu/2ip30/references/criteria_for_modularization.pdf (university course copy) | 1 | partial read | Opening through the efficiency discussion: both decompositions, changeability, criteria. Closing sections not read. Scan text has OCR errors. |
| B2 | Eric Evans, Domain-Driven Design Reference (author's free summary) | 2015 | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | 1 | partial read | "Bounded Context" and "Aggregates" patterns only. |
| B3 | Martin Fowler, Bounded Context | 2014 | https://martinfowler.com/bliki/BoundedContext.html | 2 | full text read | Whole note; sketch not seen. |
| B4 | James Lewis, Martin Fowler, Microservices | 2014 | https://martinfowler.com/articles/microservices.html | 2 | partial read | "Organized around Business Capabilities", "How big is a microservice?", "Decentralized Data Management", the replaceability passage of "Evolutionary Design". |
| B5 | Microsoft Azure Architecture Center, Use domain analysis to model microservices | page date 2026 | https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis | 2 | partial read | Introduction through the start of "Define bounded contexts". |
| B6 | Microsoft Azure Architecture Center, Identify microservice boundaries | page date 2022 | https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries | 2 | full text read | Whole article text; diagrams not seen. |
| B7 | Chris Richardson, Decompose by business capability; Decompose by subdomain (two pages) | undated on the text read | https://microservices.io/patterns/decomposition/decompose-by-business-capability.html and .../decompose-by-subdomain.html | 2 | partial read | Context through Issues on both pages. |
| B8 | AWS Prescriptive Guidance, Decompose by business capability | undated | https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-decomposing-monoliths/decompose-business-capability.html | 2 | full text read | Whole page; diagram not seen. |
| B9 | Melvin Conway, How Do Committees Invent? (author's site) | 1968 | https://www.melconway.com/Home/Committees_Paper.html | 1 | partial read | The design-stages list, the passage on organisational flexibility, and the Conclusion. |
| B10 | Michael Nygard, The Entity Service Antipattern | 5 Dec 2017 | https://www.michaelnygard.com/blog/2017/12/the-entity-service-antipattern/ | 2 | full text read | Whole post; diagrams not seen. |
| B11 | Michael Nygard, Services By Lifecycle | 5 Jan 2018 | https://www.michaelnygard.com/blog/2018/01/services-by-lifecycle/ | 2 | partial read | Opening through the lending-process example; the end (trade-offs) not read. |
| B12 | Pat Helland, Life beyond Distributed Transactions (CIDR 2007) | 2007 | https://ics.uci.edu/~cs223/papers/cidr07p15.pdf (course copy) | 1 | partial read | Passages defining "entity" and scale-agnostic messaging. |
| B13 | Pat Helland, Data on the Outside versus Data on the Inside (CIDR 2005) | 2005 | https://www.cidrdb.org/cidr2005/papers/P12.pdf | 1 | partial read | Abstract and the start of the introduction. |
| B14 | Kirsten Westeinde (Shopify), Deconstructing the Monolith | 2019 (year from memory) | https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity | 1 | partial read | "Code Organization" through "Enforcing Boundaries". Also logged in step 44. |
| B15 | Ghemawat and others, Towards Modern Development of Cloud Applications (HotOS '23) | 2023 | https://sigops.org/s/conferences/hotos/2023/papers/ghemawat.pdf | 1 | partial read | Abstract, introduction, proposal, start of programming model. |
| B16 | CodeScene docs, Change Coupling | undated | https://codescene.io/docs/guides/technical/change-coupling.html | 3 (vendor) | full text read | Whole page; figures not seen. |
| B17 | Team Topologies, Key concepts | undated | https://teamtopologies.com/key-concepts | 2 | partial read | Team types and the cognitive-load and team-boundary points (matched passages). The book was not opened. |
| B18 | Uber, Domain-Oriented Microservice Architecture | from memory 2020 | https://www.uber.com/blog/microservice-architecture/ | 1 | could not access | HTTP 406. Not retried another way. |
| B19 | Werner Vogels interview, ACM Queue | from memory 2006 | https://queue.acm.org/detail.cfm?id=1142065 | 2 | could not access | HTTP 403. Not retried. |
| B20 | Evans, Domain-Driven Design (book); Newman, Building Microservices 2e; Skelton and Pais, Team Topologies (book); Khononov, Learning DDD | various | n/a | 2 | model memory | Paid books, not opened. Support no claim. |

## 2. Findings

### What a boundary is for

- Parnas: splitting by processing steps (a flowchart) is the common habit; better is to give each
  module a design decision likely to change, hidden from the others. Both versions work; they
  differ in how far a change spreads. (B1) `[verified: read in source]`
- In his example, a change to how lines are stored touches every module in the step-based cut and
  one module in the other. (B1) `[verified: read in source]`
- Stated benefits of modules: independent work by separate groups, changeability, and being
  understandable one at a time. (B1) `[verified: read in source]`
- His warning: the better cut can be less efficient if every module crossing is a real call. (B1)
  `[verified: read in source]` For services the crossing is a network call. `[derived]`
- Logical boundaries (how code is written) and physical boundaries (how it is deployed) are
  separate choices; microservices tie them together, which makes splits hard to undo. (B15)
  `[verified: read in source]`

### Ways to find the cut

- **Business capability**: something the business does to create value (order management,
  inventory). Claimed benefit: capabilities are relatively stable. Cost: needs real business
  knowledge. (B7, B8) `[verified: read in source]`
- **Subdomain (DDD)**: core, supporting, generic. Generic ones are candidates for buying rather
  than building. (B5, B7) `[verified: read in source]`
- **Bounded context**: the area in which one model and its words stay consistent. The same word
  means different things in different parts of a business; Fowler's example is "meter" at a
  utility. (B3) Evans says to set the boundary explicitly, in team organisation, parts of the
  application, code bases and database schemas. (B2) `[verified: read in source]`
- **Aggregate**: a cluster of objects changed together under its own invariants. Apply rules
  synchronously inside, update asynchronously across, keep one aggregate on one server. (B2)
  `[verified: read in source]`
- **Helland's entity**: data that lives within one scope of serialisability; a transaction can
  touch only one, and entities talk by messages that can arrive more than once. (B12)
  `[verified: read in source]`
- Microsoft's procedure: a service should not span more than one bounded context; aggregates and
  domain services are candidates; then split or merge for non-functional needs (team size, data,
  scale, availability, security). A service therefore sits between an aggregate and a context in
  size. (B6; last sentence `[derived]`) `[verified: read in source]`
- Microsoft's checks: one responsibility; no chatty calls; small enough for one small team; no two
  services that must deploy together; boundaries that do not break data consistency. When unsure,
  start coarse, because splitting one service is easier than moving function across several. (B6)
  `[verified: read in source]`
- **Change together, live together**: apply the Common Closure Principle so most changes touch one
  service. (B7) `[verified: read in source]` It can be measured from version history: files
  changed in the same commit, ticket or short period by one author. It is neither good nor bad
  alone; check whether it crosses a boundary or a team. (B16) `[verified: read in source]`
- **Teams**: Conway: organisations produce designs that copy their communication structures, and
  the first design is rarely the best, so the organisation needs to stay flexible. (B9) Microsoft
  says to derive boundaries from the domain and then align teams; one team holding unrelated
  contexts, or one context needing many teams, is a signal to revisit either. (B5)
  `[verified: read in source]`
- **Stage of a business process**: treat each state of a thing (draft loan request, request under
  review) as its owner's own object, not one record with status flags. (B11)
  `[verified: read in source]`
- **Behaviour first**: ask what the service does, then what it needs to know; slowly changing data
  it holds, request data it is told. (B11) `[verified: read in source]`

### Failure modes

- **Entity services** (one CRUD service per noun): most features need several, so one request
  activates many services; changes ripple; the nouns become heavily loaded and availability is
  tied to all of them. (B10) Nygard's argument, not a measurement. Note he says some vendor
  guidance itself shows entity services; and B7 says capabilities "often" match business objects,
  which can be read as encouraging it. (B10, B7) `[verified: read in source]`
- **Layer split** (UI, logic, database teams): a simple change becomes a cross-team project, and
  logic leaks into whatever a team can reach. (B4) `[verified: read in source]`
- **One company-wide model**: Evans and Fowler hold that unifying it is not feasible or worth it
  for a large system. (B3) `[verified: read in source]`
- **Too fine**: chatty calls, which suggests the pieces belong together. (B6)
- **Code organised by technical type**: Shopify regrouped from models, views and controllers to
  orders, shipping, inventory, billing, then gave each component a public interface and sole
  ownership of its data, and measured violations. Listing about 6000 classes by hand was needed
  to assign them. Isolation was not finished at time of writing. (B14)
  `[verified: read in source]`

### Defences

- Draw boundaries inside one code base first and enforce them (public API, no cross-component
  data access), then extract. (B14 verified; "then extract" is `[derived]`)
- Keep the boundary cheap to move: coarse first (B6); logical before physical (B15).
- Review change coupling from history. (B16)

## 3. Numbers

- Team size 6 to 10 people ("two pizza") per service-owning team: a guideline, not measured. (B7,
  https://microservices.io/patterns/decomposition/decompose-by-business-capability.html, 2026-12-26)
  `[verified: read in source]` B4 gives "no more than a dozen" for the largest sizes it heard of,
  and also reports half a dozen people running half a dozen services.
- Shopify: about 6000 Ruby classes assigned to components (B14, its own code base, around 2017).
- `[derived]` Arithmetic for availability when a request needs all of N services in series, each
  99.9% and failing independently: N=1 gives 99.9%, N=5 about 99.5%, N=10 about 99.0%.
  Independence is an assumption.

## 4. Disagreements and open questions

- Domain first or team first? B5 says domain, then align teams; B9 says designs will copy the
  organisation regardless. Compatible only if the organisation can change.
- Nouns: B7 says capabilities often correspond to business objects; B10 says one service per
  entity is an antipattern. The difference is whether the service owns behaviour and rules or only
  stores and returns a record. `[derived]`
- One service per aggregate (B6 "good candidates") or many aggregates per service (Newman, T3 in
  the other file). Not a contradiction: aggregate is the floor. `[derived]`
- No controlled evidence found comparing decomposition methods. Nothing here is measured.
- Not verified: Uber's and Amazon's own accounts (B18, B19); anything from the paid books.

## 5. Further reading picks

1. Parnas 1972 (B1), six pages: the underlying test, what decision does this hide.
2. Fowler, Bounded Context (B3), two minutes.
3. Microsoft, Identify microservice boundaries (B6): a usable checklist.
4. Nygard, The Entity Service Antipattern (B10): the commonest wrong cut.
5. Shopify, Deconstructing the Monolith (B14): boundaries without a network.
