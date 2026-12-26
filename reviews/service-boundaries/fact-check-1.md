# Fact check, round 1: service-boundaries

**Verdict: FAIL**

Page and both SVGs checked on 2026-12-26. Most claims hold against the sources.
The fail comes from three sources that `docs/sources.md` does not let us use as
the page uses them.

Counts (51 claims): supported 33, supported with a wording fix 7, not supported 1,
could not verify 5, own inference 5.

## Fixes that matter most

1. **Evans: the site refuses AI clients.** `www.domainlanguage.com/robots.txt`
   disallows `ClaudeBot` and `anthropic-ai` for the whole site. By the robots
   rule this is `could not access`; it supports nothing. I did not open the PDF.
   Remove the ledger row and the link. Replace the aggregate paragraph with
   Microsoft, [tactical DDD](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design)
   (read by me): an aggregate is a consistency boundary for transactional rules;
   other aggregates are referenced by identity and made consistent later; a
   microservice should be no smaller than an aggregate and no larger than a
   bounded context. That also supports "the floor", so it leaves the "ours"
   list. Drop "keep each on one server". Bounded contexts rest on Fowler and
   Microsoft.
2. **Parnas: third-party course copy.** `wstomv.win.tue.nl` is a course page,
   which "is not used". I did not open it. DTIC (the 1971 CMU report) answered
   403. Carnegie Mellon's repository, KiltHub, lists the paper
   (record 6607958), but its robots request returned an empty 202, apparently a
   bot challenge. I queried the figshare metadata API for the record and did not
   download the file. So: cut the storage example (claim 5) and the efficiency
   warning (claim 27). The principle (hide likely-to-change decisions) can stay
   if credited as Richardson's account of Parnas in his
   [2021 talk](https://www.infoq.com/presentations/microservices-design-time-coupling),
   whose transcript states it. Remove the Parnas row and link.
3. **Helland: wrong copy.** `ics.uci.edu/robots.txt` disallows `ClaudeBot`, and
   the file is a course copy. Cite the conference's own copy,
   <https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf>, already used by
   `cross-service-transactions`. I read the entity and messaging passages there:
   claims 41 and 42 hold. Change the ledger URL and access note, and the
   research log.
4. Airbnb wording (claims 34, 35) and the talk's title in the ledger.
5. Label the inferences in claims 24, 44 and 47.

## Claims

S = supported, W = supported with a wording fix, N = not supported,
CV = could not verify, OI = own inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Cut around a business job; four tests; doubt cuts less | Short answer, summary | OI | Ledger lists the procedure; "start coarse" is Microsoft, boundaries | None |
| 2 | Boundary, module, service; splitting is a later question | In plain words | S | Definitions | None |
| 3 | Layer cut makes a small feature touch all parts; job cut keeps it in one | In plain words, two-cuts.svg and alt | S | Lewis and Fowler, "Organized around Business Capabilities"; the parcel example is ours and listed | None |
| 4 | Parnas 1972: hide a likely-to-change decision | In plain words | CV | Permitted copy not reached. Richardson's talk gives the same principle | Fix 2 |
| 5 | His storage example: all modules against one | In plain words | CV | Same | Cut |
| 6 | Capabilities are business jobs; change more slowly than code | Start from the business | W | Richardson pattern: capabilities are "relatively stable"; no comparison with code | "tend to be fairly stable" |
| 7 | Same word, different meanings; bounded context; DDD | Start from the business | S | Fowler, Bounded Context; Microsoft, domain analysis | None |
| 8 | Service should not span two contexts; a context may hold several | Start from the business | S | Microsoft, boundaries, step 1; tactical DDD | None |
| 9 | Tests apply to modules and services | Four tests | OI | Listed | None |
| 10 | Rule needing one transaction keeps sides together; one owner per rule and fact | Test 1 | S | Microsoft, data consistency; Richardson talk, one representation per concept. "Fact both would change" is a fair extension | None |
| 11 | Change together: history check | Test 2 | S | Richardson pattern (common closure); CodeScene | None |
| 12 | Half threshold, smaller side, ignore renames, expected changes | Test 2 | OI | Labelled ("our starting figure") and listed | None |
| 13 | Bouncing requests fail; batching cures | Test 3 | S | Microsoft, no chatty calls; the form and cure are listed as ours | None |
| 14 | One team per side; a team may own several | Test 4 | S | Richardson pattern; Airbnb ownership passage | None |
| 15 | Result table and four-tests.svg, alt, desc | What to do | OI | Matches the text; listed | None |
| 16 | Reads may use an old copy unless a rule needs fresh data | After table | S | Listed as ours; consistent with Microsoft tactical DDD | None |
| 17 | Tracking/billing: 3 of 20 is 15%; booking/pricing | Try it | S | Arithmetic redone | None |
| 18 | Cutting by business needs business knowledge | Costs | S | Richardson pattern, Issues | None |
| 19 | Each side keeps its own "customer", translated | Costs | S | Fowler; panel transcript (Farley) | None |
| 20 | Joins become identifiers and calls or copies | Costs | S | Newman podcast, aggregate relationships; Microsoft tactical DDD | None |
| 21 | Exposed things become a contract | Costs | S | Newman podcast | None |
| 22 | Moving function between services is harder than splitting one | Costs | S | Microsoft, boundaries | None |
| 23 | A service line turns one commit into work across two owners | Costs | S | Microsoft tactical DDD; Ghemawat C5 | None |
| 24 | When unsure, cut less; doubt favours fewer, larger parts | Short answer, Costs | S | Microsoft, boundaries: when in doubt start coarse | None |
| 25 | 99.9% in series: 99.9, 99.5, 99.0 | Rough numbers | S | 0.999^5 = 0.99501, 0.999^10 = 0.99004; condition stated | None |
| 26 | 50 calls at 2 ms = 100 ms | Rough numbers | S | Labelled illustrative | None |
| 27 | Parnas warned the better cut can run less efficiently | Costs | CV | As claim 4 | Cut, or state as ours |
| 28 | 6 to 10 people, Richardson, rule of thumb | Rough numbers | S | Pattern, Forces | None |
| 29 | Shopify listed about 6,000 Ruby classes by hand | Rough numbers | S | Westeinde, code organisation | None |
| 30 | No controlled study found | Rough numbers | S | Statement about our search; matches notes | None |
| 31 | Entity services: need several, ripple, requests depend on all | One per noun | W | Nygard: entity services are hit by the majority of requests; one example activates four of five. "All" is too strong | "a single request depends on several of them" |
| 32 | Lewis and Fowler 2014: layer teams, cross-team project, logic anywhere | Layer | S | Article | None |
| 33 | Released together is a sign of wrong boundaries (Richardson); shared business library forces joint upgrade | Move in step | S | Panel: Engstrand raises it, Richardson agrees; Richardson talk, DRY passage | None |
| 34 | Airbnb: split quickly into hundreds; four types by technical role; roles mixed; loops and duplication followed; features needed several teams | Tangle | W | Tai transcript. Mixing is tied to delivery pressure. Loops and duplication are listed alongside, and duplication is put down to services being hard to discover, not to mixing. Cross-team features are reported as arriving with the move itself | "Under delivery pressure services mixed the roles. She also reports circular dependencies and duplicated code, and features that needed several teams." |
| 35 | Airbnb then grouped services into blocks | Tangle | W | Same: presented as work under way ("building") in 2021 | "Airbnb was then grouping" |
| 36 | Cummins: small technical slices; distribution cost, coupling, no compiler check | Too small | S | Transcript, Distributed Monolith sections | None |
| 37 | Spot-it checks and defences | How it fails | S | Listed as ours where not sourced | None |
| 38 | Aggregate: changes together under its own rules | Smallest unit | CV | Evans refused | Source to Microsoft (fix 1) |
| 39 | Evans: one server, immediate inside, later across | Smallest unit | CV | Evans refused | Cut "one server"; rest from Microsoft |
| 40 | One service may hold many aggregates | Smallest unit | S | Newman podcast | None |
| 41 | Helland: one transaction covers an entity | What one transaction can reach | S | CIDR copy, "Atomic Transactions Cannot Span Entities" | Change the link |
| 42 | Entities message; repeats possible; receivers must take a repeat | Same | S | CIDR copy: under the at-least-once assumption the recipient must be ready for redundant messages. The inference is Helland's own for entities. "A line between two of them" is a line between entities, not necessarily between services | Optional: "so whatever receives across that line must cope with a repeat" |
| 43 | Cummins: some nouns only look shared; else a rigid contract | Shared nouns | S | Panel | None |
| 44 | Sharing database tables is not that contract | Shared nouns | W | Not said by Cummins. Richardson podcast says services do not share databases | Credit Richardson or add "we" |
| 45 | Conway 1968; Microsoft: domain first, then align teams | Teams or domain | S | Conway paper; Microsoft domain analysis, Conway tip | None |
| 46 | "Both work only if the organisation can change"; drift toward team chart | Teams or domain | W | Conway: an organisation that is not fully flexible stamps its image on its designs, so the drift follows from him. "Both work" is wrong: Conway's observation is not a method | "Following Microsoft works only if the organisation can change. Conway argued that one which cannot will stamp its own shape on the design." "Count that in test 4" is ours and listed |
| 47 | Draw as a module, enforce, move cheaply | No network | W | Ghemawat supports the separation; this advice is ours (Shopify gives enforcement, not "move cheaply") and is not in the list | Say "we suggest", or add to the list |
| 48 | Nygard: stages of a process as separate owners | Stages | S | Services By Lifecycle, lending example | None |
| 49 | 2023 Google paper: code division and deployment are separate | No network | S | Ghemawat, abstract and proposal | None |
| 50 | Self-check answers | Check yourself | OI | Follow the tests; listed | None |
| 51 | Ledger title "Airbnb's microservice architecture" | Sources | N | Page title is "The Human Side of Airbnb's Microservice Architecture" | Use the real title |

## Ledger findings

- Evans, Parnas and Helland rows rest on copies the source rules exclude (fixes
  1 to 3). The research log records all three as `partial read` and needs the
  same correction.
- Aggregates rest on Evans alone on the page; Helland's copy is replaceable.
- Other access levels match the log. No video is implied to have been watched.
- "Ours" list: add claim 47. If Microsoft's tactical page is cited, remove "the
  aggregate as the floor".
- New row needed: Microsoft, tactical DDD, partial read: opening and aggregates
  (read by the fact checker, round 1).

## Link findings

- Resolve (200) and match: Fowler, Lewis and Fowler, both Microsoft pages,
  Richardson pattern, Conway, both Nygard posts, Shopify, Ghemawat, CodeScene,
  all six InfoQ pages, and the four read-next links.
- Internal links and both SVG paths exist.
- Not opened: Evans (refused), Helland `ics.uci.edu` (refused), Parnas course
  copy (not usable). All three are to be removed or replaced.
- InfoQ and the other hosts cited have no robots rule against AI clients.

## Not checked

- Parnas and Evans, for the reasons above.
- Reading times (labelled as estimates). Figures in sources.
- No long quotations or copied figures found on the page; sources not compared
  line by line for copied phrasing.
