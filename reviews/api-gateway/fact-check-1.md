# Fact check, round 1: api-gateway

**Verdict: FAIL**

Two things block a pass:

1. The Canva account could not be verified (the site answered 403) and the page
   states it with no label.
2. The ledger's "Our own reasoning, not taken from a source" list includes
   points that are in an Azure page the ledger already cites (rows 62 and 63).

Checked 2026-12-26 against the sources, fetched with the tool's default client.
Source names below: AzGW (Use API gateways), AzOff (Gateway Offloading),
AzAgg (Gateway Aggregation), AzBFF (Backends for Frontends).

## Count by verdict

| Verdict | Count |
|---|---|
| supported | 38 |
| supported with a wording fix | 13 |
| not supported (both in the ledger) | 2 |
| could not verify (Canva) | 5 |
| own inference | 12 |
| **Total** | **70** |

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Keep the balancer; add a gateway for caller rules two or more services would build, or keys and quotas | Short answer, summary, diagram 2 and its alt text | own inference (listed) | Holds with AzGW and AzOff | none |
| 2 | Each service still decides what a caller may do | Short answer, diagram 2 | own inference (see 62) | AzOff, identity propagation and business logic separation, bears on it | see 62 |
| 3 | Links: load balancer, reverse proxy, timeouts pages say this | Before you read | supported | Files exist and cover the topics | none |
| 4 | Gateway is a reverse proxy that outside requests pass through | In plain words | supported | AzGW, "What is an API gateway?" | none |
| 5 | Definition of API | In plain words | supported | General definition | none |
| 6 | Diagram 1: one entry point, checks who and how often, routes by path; if it fails nothing is reachable from outside | Figure, alt, SVG desc | supported | AzGW; AzAgg on single point of failure | none |
| 7 | Three jobs: routing, offloading, aggregation, per Azure | In plain words | supported | AzGW, "How to use" | none |
| 8 | Definitions of authentication, rate limiting, TLS | In plain words | supported | AzGW, AzOff | none |
| 9 | Balancer or plain reverse proxy does some of this | In plain words | supported | AzGW, options | none |
| 10 | Azure names routing, TLS, load balancing for nginx and HAProxy | Count the rules | supported | AzGW, reverse proxy server | none |
| 11 | Richardson presents the gateway as an answer to many small services | Count the rules | supported | microservices.io, context and related patterns | none |
| 12 | Without one, clients track many endpoints and each public service repeats auth, TLS, rate limiting | Count the rules | supported | AzGW, challenges list | none |
| 13 | Comparison table (balancer, gateway, library, mesh) | Table | own inference | Library row is close to AzOff "Context and problem" (updates must be deployed to every service) | Credit AzOff for that cell |
| 14 | A service mesh puts a proxy beside each service for calls between them | After table | supported with a wording fix | Azure Sidecar pattern (learn.microsoft.com/en-us/azure/architecture/patterns/sidecar): a sidecar per instance in the mesh data plane; the same page says some meshes are sidecar-less. Microsoft .NET "Service Mesh communication infrastructure" agrees | "usually puts a proxy beside each service". Add the source to the ledger (nothing cited supports it) |
| 15 | A mesh may offer an entry point of its own | After table | supported | AzGW, mesh ingress gateway | none |
| 16 | Azure says it is weaker at attack filtering, API products, rewriting | After table | supported with a wording fix | AzGW says *typically* weaker | "is usually weaker" |
| 17 | A library fits a few services in one language; counting across services needs a shared store | After table | own inference | Holds | none |
| 18 | Azure: use the built-in entry point; custom only if it lacks flexibility | Least you can run | supported with a wording fix | AzGW: built-in *whenever it meets your security and control requirements* | Add that condition |
| 19 | For publishing to outside users with keys and limits, Azure points to a managed gateway | Least you can run | supported with a wording fix | AzGW names API Management for publishing to external and internal customers, with rate limiting, IP restrictions, authentication. It does not mention keys | Replace "keys and limits" with "rate limits and sign-in checks" |
| 20 | Gateway per client kind is backends for frontends | Two relatives | supported | Richardson, variation; AzBFF | none |
| 21 | Fits when needs differ, not when much the same | Two relatives | supported | AzBFF, when to use | none |
| 22 | Aggregation saves round trips for far, slow clients; can sit in a service behind the gateway because resource needs differ | Two relatives | supported | AzAgg, considerations ("likely" differ) | none |
| 23 | Gateway can establish identity; permission depends on the order | Do not trust | own inference (listed) | Holds | none |
| 24 | A trusted identity header can be forged by direct access; admit only the gateway and authenticated callers | Do not trust | supported | AzOff, gateway bypass prevention and identity propagation | Credit it (see 62) |
| 25 | AWS calls its gateway's limits best-effort targets | Do not trust | supported with a wording fix | The page cited is about **REST** APIs; the figures table is about HTTP APIs | "its REST API limits" |
| 26 | Business rules belong in services | Do not trust | supported | AzOff; Thoughtworks | none |
| 27 | A hop; Richardson judges delay insignificant for most | Costs | supported | microservices.io, drawbacks | none |
| 28 | Each chore adds delay; measure | Costs | supported | AzOff, latency overhead | none |
| 29 | Must be built or bought, deployed, watched, upgraded | Costs | supported | Richardson; AzOff, operational complexity | none |
| 30 | New endpoint may need route or allow-list change; version and automate | Costs | supported | AzGW, manage changes | none |
| 31 | A queue between teams | Costs | supported | AzOff, last "not suitable" point (change-management bottleneck) | Credit it (see 63) |
| 32 | A request the service would accept can be cut off as too slow or large | Costs | own inference (not listed) | Follows from the AWS quota table | Add to the list |
| 33 | Size for peak; too small slows every service | Costs | supported | AzOff, capacity and scaling | none |
| 34 | Lock-in; library costs less to run, more to change; balancer costs least | Costs | own inference (lock-in listed) | Holds | none |
| 35 | HTTP API wait 30 s, not raisable | Rough numbers | supported | AWS HTTP API quotas | none |
| 36 | Largest body 10 MB | Rough numbers | supported | Same table, payload size | none |
| 37 | About $1.00 per million, first 300 million | Rough numbers | supported with a wording fix | Pricing example 1 (432 million, $418.8) implies it; the rate table did not render. Requests are metered in 512 KB steps | Add "per request of up to 512 KB" |
| 38 | AWS uptime promise 99.95% a month per region | Rough numbers, cost section | supported with a wording fix | SLA: "commercially reasonable efforts", remedy is credit | "AWS commits to making reasonable efforts for" or "uptime target, backed by credit" |
| 39 | 100/s gives about 259 million and $259 | Cost | supported | 259.2 million x $1 | none |
| 40 | 22 minutes; 99.90% in series; repaid in service credit | Availability | supported | 0.0005 x 43,200 = 21.6; 0.9995^2 = 0.99900; SLA. Independence is stated | none |
| 41 | Kong 142,800 and 4.26 ms; 104,500 and 8.05 ms; one dedicated AWS machine; vendor | Speed | supported with a wording fix | First table: 142,846.9 / 4.26 and 104,483.8 / 8.05, one route (one consumer), dedicated c5.4xlarge. Tables repeat per version; the first is presumably 3.17 | Add "one route, HTTPS" |
| 42 | Not the added delay alone; no neutral measure found | Speed | supported | True of the method; the search statement rests on the notes | none |
| 43 | Azure warns of single point of failure and bottleneck | Everything behind it | supported | AzAgg | none |
| 44 | Canva: 12 November 2024, CDN network fault held back one JavaScript file; queued, arrived, clients called together | Canva | could not verify | HTTP 403 | See fix A |
| 45 | 1.5 million requests a second, about three times peak | Canva | could not verify | HTTP 403 | A |
| 46 | Measurement-code change cut gateway throughput; memory grew; all tasks killed in about two minutes; new ones overwhelmed | Canva | could not verify | HTTP 403 | A |
| 47 | Recovered by blocking traffic, restarting, returning users by region | Canva | could not verify | HTTP 403 | A |
| 48 | Defences: instances, spare capacity, load tests, load shedding, rehearsed block; symptom line | Canva | could not verify (in part) | Instances and load testing are in AzOff and AzAgg. Shedding and the rehearsed block are credited only to Canva. The "how it shows" line is inference | A |
| 49 | Google, 12 June 2025: new quota/policy check code met blank fields; spread in seconds; crash; failures | A shared check | supported | Incident report, "What happened?" | none |
| 50 | Google will, where needed, make such checks fail open | A shared check | supported | "Approach moving forward": isolate so it fails open; fail open if need be | none |
| 51 | Choose open or closed check by check | A shared check | own inference (labelled, listed) | Holds | none |
| 52 | Netflix engineer, 2019: bad routing pushes caused incidents several times; route applies globally | Config change | supported | InfoQ transcript (Vlasov, 17 December 2019) | none. "Release gradually" is our advice; the talk describes estimating affected traffic instead, which is fine as the page does not attribute it |
| 53 | Retries at both layers multiply load; retry in one place | Retries | own inference (listed) | Timeouts page: retry in one layer | none |
| 54 | Thoughtworks warns against overambitious gateways; auth and limits fine, domain logic not | Logic collects | supported with a wording fix | Radar entry, Hold, last May 2018, marked not on the current edition | Date it ("in Radar entries of 2015 to 2018") |
| 55 | Lewis and Fowler 2014: ESB accumulated routing, transformation, business rules; prefer dumb pipes | Going deeper | supported with a wording fix | Article says ESB products *often include* facilities for these | "often came with facilities for..." |
| 56 | Richardson and the Azure overview list aggregation; Azure's pattern prefers considering a service behind | Aggregation is disputed | supported with a wording fix | All three present. AzAgg offers the pattern and also suggests the separate service, so "disputed" overstates | "Where it belongs is not settled" |
| 57 | One slow dependency delays the answer; time limit; partial answer; batch operation | Aggregation | supported | AzAgg, considerations, when to use (batch is for many calls to one service, as the page says) | none |
| 58 | SoundCloud: dozens of BFFs doing gateway work; fault hurts fewer clients; more services, repeated code | One gateway or several | supported with a wording fix | SoundCloud post of July 2021; AzBFF | "wrote in 2021 that it ran dozens" |
| 59 | Azure: GraphQL can remove the need for a backend per client | One gateway or several | supported | AzBFF, solution | none |
| 60 | Netflix talk: an edge collects extra domains and services; changing what clients call is the hard part | Take it out | supported | Transcript, splitting the edge application | none |
| 61 | Many platforms route and end TLS already; clients know address and errors; keep paths yours | Platform, take it out | own inference | Reasonable, but the platform sentence is unsourced and not listed (paths are listed) | Add to the list |
| 62 | Ledger: forged headers and direct access are our reasoning, "not taken from a source" | Own reasoning | **not supported** | AzOff states both: restrict backends to the gateway path; do not treat unverified forwarded headers as identity | Remove from the list and credit AzOff (ledger row and body). Keep per-object permission only |
| 63 | Ledger: "a queue between teams" is not taken from a source | Own reasoning | **not supported** | AzOff, "When to use": change-management bottleneck | Remove from the list; add to the AzOff row |
| 64 | Self-check 1 | Check yourself | supported | AzGW, reverse proxy features | none |
| 65 | Self-check 2 | Check yourself | own inference | Follows the page's rule | none |
| 66 | Self-check 3 | Check yourself | own inference | Follows 52 and the Canva-style symptom | none |
| 67 | Read-next titles, links and descriptions for Richardson and Azure | Read or watch next | supported | Both open and match | none |
| 68 | Read-next entry for Canva (title, description) | Read or watch next | supported with a wording fix | Not reachable by this check; description rests on the research log alone | Add "our fact check could not open it" |
| 69 | Ledger rows: titles, authors, years, links, access levels for the other 15 sources | Sources | supported | Match the pages and the research log | See ledger findings |
| 70 | Ledger preamble: no video watched, images not seen, pages as served December 2026 | Sources | supported | Research log | none |

## Fix A (Canva)

My one request to
`https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/`
returned HTTP 403. Under `docs/sources.md` I did not retry with another client,
tool, search or archive copy. The research log records an ordinary request on
the same day that succeeded, and the page matches the notes, but notes are not
evidence. No one should work around the refusal.

The writer must either cut the account (and its link and ledger row), or keep it
with a plain label on the page saying that our researcher read the report and
the fact check could not reach it. Put the label in the section itself, and
mark the access in the ledger row. If cut, the Google account still carries the
failure section.

## Ledger findings

- Rows 62 and 63: the own-reasoning list under-credits AzOff.
- The mesh definition has no source in the ledger or the notes (row 14). The
  Azure Sidecar page supports it, with the sidecar-less caveat.
- Missing from the own-reasoning list: protecting a database by limit alone
  (the limit caveat is AWS's; the framing is ours), cut-off requests (32),
  platforms already doing edge work (61). The "business rules" bullet is
  sourced and needs no listing.
- Access levels can be raised, by the fact checker, 2026-12-26: AzGW, AzOff,
  AzAgg and AzBFF article bodies to `full text read`; SoundCloud part 1 to
  `full text read`; Richardson to `full text read` of the pattern article;
  Thoughtworks entry texts already covered.
- Google row: add "forward plan" to the parts read, since fail open rests on it.
- Canva row: currently implies an unqualified read; see fix A.
- No talk is implied to have been watched. No copied text or figures found. The
  Kong and AWS numbers carry their main conditions (see 37, 41).

## Link findings

- 15 of the 16 external source links returned 200 and point to what the page
  says. Canva returned 403 (a refusal, not shown to be dead).
- The internal page links resolve to existing files. "The push or poll step" is
  named without a link; that page is not yet published, so publish in path
  order or the reference points at nothing.

## What I could not check

- Everything that rests only on Canva (403).
- The AWS rate table (not in the served HTML); the price was inferred from a
  worked example, for an unconfirmed region.
- Which Kong version the first table is for.
- Diagrams and video in the sources.
