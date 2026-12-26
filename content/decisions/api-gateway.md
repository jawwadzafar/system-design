---
title: "Do you need an API gateway?"
slug: api-gateway
type: decision
stage: decisions
learned:
  - "Decide between a load balancer and a gateway by listing the rules each outside caller needs."
  - "Say which checks must stay in the services even when a gateway sits in front."
  - "Plan for the gateway failing, since everything behind it fails with it."
summary: "Add an API gateway when several services would each build the same rules for outside callers, or to publish an API with keys and quotas. Keep permission and business decisions in services, and remember that a gateway can take everything down."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/api-gateway/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/api-gateway/comprehension-1.md
last_reviewed: 2026-12-26
---

# Do you need an API gateway?

## The short answer

**Not until a load balancer leaves you building the same thing twice.**

Keep your load balancer while all you need at the front is spreading,
encryption and sending each path to the right place. Add a gateway when
outside callers must be identified or limited, and two or more services
would each need their own copy of that, unless a shared library will do.
Publishing your API with keys and quotas is the other good reason.

Even then, each service still decides what a caller may do. Plan for the
gateway failing.

## Before you read

- [How is traffic spread?](../blocks/load-balancing.md): a load balancer
  shares requests among machines.
- [What happens to one request?](../blocks/one-request.md): a reverse proxy
  takes requests on a server's behalf and forwards them.
- [How should a call fail?](timeouts-and-retries.md): timeouts and retries.

## In plain words

An office building can have one reception desk. Visitors show who they are
once, are told where to go, and are turned away if they come too often. The
offices behind it do not each need their own desk. But if the desk closes,
nobody gets in.

An **API gateway** is that desk for your services. An API (application
programming interface) is the set of requests a program accepts from other
programs. The gateway is a reverse proxy that all outside requests pass
through.

![Outside clients send every request to one gateway. The gateway checks who is calling and how often, then forwards each request to the orders, search or accounts service according to its path.](../assets/api-gateway/one-front-door.svg)

*One entry point in front of three services. Our own drawing.*

The word covers three different jobs, described this way in Microsoft's
Azure architecture guidance:

- **Routing.** Send each request to the right service, say by its path.
- **Offloading.** Do a shared chore once, at the front: check who is
  calling (**authentication**), limit how many requests one caller may send
  (**rate limiting**), or handle the encryption of HTTPS, called TLS
  (Transport Layer Security).
- **Aggregation.** Take one request from a client, call several services,
  and return one combined answer.

A load balancer or plain reverse proxy already does some of this.

## When to choose what

### Count the rules your load balancer cannot apply

Write down everything you want to happen at the front door. Cross off what
your load balancer or reverse proxy already does: the Azure guidance names
routing, TLS and load balancing for tools such as nginx and HAProxy. Then
ask two questions about what is left.

1. **Is there a rule to apply to each outside caller,** such as who they are
   or how much they may send?
2. **Would two or more services need their own copy,** or are you
   publishing the API to outsiders with keys and quotas?

On question 2, one shared library is enough, with no gateway, if one team
writes the services in one language and the rule needs no shared count.

![Two questions in order. Is there a rule to apply to each outside caller? If no, keep the load balancer. If yes: would two or more services need their own copy, or do you publish the API with keys and quotas? If no, keep one copy of the rule, in a service or a shared library. If yes, add a gateway, using the platform's own or a managed one first. In every case the service still decides what the caller may do.](../assets/api-gateway/do-you-need-one.svg)

*The rule in one picture. Our own drawing.*

Chris
Richardson's catalogue of patterns presents the gateway as an answer to a
problem of many small services. Without one, the Azure guidance says,
clients must track many endpoints and every public service repeats
authentication, TLS and rate limiting.

### Compare it with what else could do the job

| Choice | Good at | Weak at |
|---|---|---|
| **Load balancer or reverse proxy** | Spreading, TLS, routing by path | Rules about callers, unless it has them built in or added |
| **Gateway** | One place for caller rules and for measuring all traffic | One more thing to run, and shared by everything |
| **Shared library** in each service | No extra hop, no shared process to lose | Written per language; a fix waits for every service to deploy (a drawback Azure names) |
| **Service mesh** | Calls between your own services | A lot to add for the front door alone |

A **service mesh** usually puts a proxy beside each service to handle the
calls between them. If you
already run one, it may offer an entry point of its own. The Azure guidance
says such an entry point is typically weaker at filtering attacks, at publishing APIs
as products and at rewriting requests.

Library copies that each count alone never see a caller's total, so they
need a store they all use. Several gateway instances need that too, or a
divided limit.

### If you add one, take the least you can run

The Azure guidance advises using your platform's built-in entry point
whenever it meets your security and control needs. For publishing APIs to
outside users with rate limits and sign-in checks, it points to a managed
gateway, one a provider runs for you. Such a product may still need a load
balancer behind it, to spread requests over service instances.

Two relatives of the choice:

- **A gateway per kind of client** is called **backends for frontends**.
  Azure's description says it fits when, say, a phone app and a website need
  quite different things, and not when their needs are much the same.
- **Aggregation is not a reason on its own.** It saves round trips for
  clients far away on slow networks. It can live in an ordinary service
  behind the gateway, which the Azure guidance suggests because its resource
  needs differ.

### Do not trust the gateway with these

- **Permission for a particular thing.** The gateway can establish that the
  caller is Asha. Whether Asha may cancel order 812 depends on the order, so
  the orders service must check it.
- **A header saying who the caller is.** A gateway may tell services this way. Azure says not to trust an unverified one.
  So let only the gateway, and callers you have authenticated, reach the
  service (for example with network rules). The gateway must also delete any
  such header a client sends, on every route, before setting its own.
- **Protecting your database with the gateway's rate limit alone.** Amazon
  Web Services (AWS) describes its REST API limits as targets applied on a best-effort basis,
  not guaranteed ceilings.
- **Business rules.** Price, eligibility and order of steps belong in
  services.

## What it costs

- **A hop.** Every request passes through one more program. Richardson
  judges the extra delay insignificant for most applications. Each chore you
  move to the gateway adds some delay, so measure yours.
- **A thing to run.** It must be built or bought, deployed, watched and
  upgraded.
- **Changes in two places.** A new endpoint may need a route or an allow
  list entry as well as code. Keep that configuration in version control and
  apply it automatically.
- **A queue between teams.** If one team owns the gateway, every other team
  waits for it to publish a change.
- **Its limits become yours.** A request your service would accept can be
  cut off at the front for being too slow or too large. A slow write may
  still finish after the client got an error, so make
  [retries safe](idempotency.md).
- **Capacity for every burst.** It must be sized for the peak of all the
  traffic together. Too small, it slows every service behind it.
- **Lock-in.** Rules written in one product's configuration must be written
  again to move.

A load balancer alone adds nothing new to run, and leaves caller rules to
your code.

## Rough numbers

| What | Figure |
|---|---|
| AWS HTTP API (one of its gateway products): longest wait for your service | 30 seconds, cannot be raised |
| Same: largest request body | 10 MB (megabytes) |
| Price of that product | about $1.00 per million requests of up to 512 KB, first 300 million |
| AWS uptime target per region, backed by credit | 99.95% a month |

These are AWS's published defaults, examples and terms, read in December 2026. The price excludes data transfer and we did not confirm the region.
If you hold requests open to push updates, keep the hold comfortably under
the wait limit, and check that streaming and WebSockets pass at all.

**Cost.** Suppose 100 requests a second all month. That is 100 × 86,400 ×
30 = about 259 million requests, or about $259.

**Availability.** 99.95% of 30 days still allows 0.0005 × 43,200 = about
22 minutes down. If the gateway and your service each managed exactly
99.95%, and failed independently, a request would need both: 0.9995 ×
0.9995 = about 99.90%. The AWS promise covers only the gateway's own errors and is
repaid in service credit, not in your lost requests.

**Speed.** Kong, which sells a gateway, reports about 142,800 requests a
second over HTTPS on one route with no plugins, and a 99th percentile (99 in 100 were faster) of 4.26
milliseconds. With rate limiting and key checks: about 104,500 and 8.05.
This was one dedicated AWS machine. Neither time is the delay a gateway adds. We found no neutral measurement of that.

## How it fails

### Everything behind it goes at once

One failed gateway looks to users like every service failing. The Azure
guidance warns of a single point of failure and a bottleneck.

Canva reported that on 12 November 2024 a network fault in its content
delivery network (file servers near users) held back one
JavaScript file. Requests for it
piled up, the file then arrived, and the waiting clients all called the API
together: 1.5 million requests a second, about three times the usual peak.

A recent change to measurement code had also cut how much each gateway
process could handle. Memory grew, and within about two minutes the system
had killed every gateway task, faster than new ones could be added. New
tasks were overwhelmed as they started. Canva recovered by blocking all
traffic, letting the gateway start, and letting users back region by region.

Our fact check could not open Canva's report.

*How it shows:* healthy services with almost no requests arriving, while
users see errors.

*Defence:* several instances with spare capacity, load tests, and refusing
some requests early when overloaded (**load shedding**). Have a rehearsed way
to block traffic and let it back slowly. These draw on Canva's report and the
Azure guidance.

### A shared check breaks

A check that every request passes can stop every request. Google reported
that on 12 June 2025 new code in the component that checks quota and policy
for its API requests met a policy change with blank fields. The change
spread worldwide within seconds, the code crashed, and requests failed.
Google said it would, where needed, make such checks **fail open**: let the
request through when the check itself is broken.

Our advice is to choose that in advance, check by check. A broken usage
counter might let requests pass. A broken identity check should not.

### A configuration change goes everywhere

Routes are configuration, and a route applies to all traffic. A Netflix
engineer said in a 2019 talk that bad routing pushes had caused incidents
there several times. Release configuration gradually, as you would code.

### Calls are retried twice over

A gateway that retries while clients also retry multiplies the load on a
struggling service. [Retry in one place](timeouts-and-retries.md).

### Logic collects in it

A small rewrite here, a price rule there, and releases now need the gateway
team, with tests nobody can run alone. Thoughtworks, a consultancy, warns
against overambitious gateways: generic concerns such as authentication and
rate limiting are fine, domain logic belongs in the services. (Entries of 2015 to 2018.)

## Going deeper

For readers with more experience.

**An old argument in new clothes.** Lewis and Fowler's 2014 article on
microservices describes an earlier kind of shared middle layer, the
enterprise service bus, whose products often came with routing,
transformation and business-rule facilities. They prefer "dumb pipes": keep the intelligence in the
services at each end. A gateway with a plugin system invites the same drift,
so the line to hold is whether a rule needs to know what an order or an
account means.

**Where aggregation belongs is not settled.** Richardson and the Azure overview list combining
calls as a gateway job. Azure's own aggregation pattern says it may be
better in a service behind the gateway. If you do combine calls there, one
slow dependency delays the whole answer, so give each call a time limit
and decide what a partial answer looks like. If many calls go to one
service, a batch operation on that service may be better still.

**One gateway or several.** SoundCloud wrote in 2021 that it ran dozens of
backends for frontends, which also do gateway work. More of them means a
fault in one hurts fewer clients, and more services to keep, with code
repeated between them. Which [style of API](api-style.md) you offer also
matters: Azure notes that GraphQL can remove the need for a backend per
client.

**The platform may have decided for you.** Many hosting platforms route and
terminate TLS at the edge already. Check what yours does before adding a
second layer that does the same.

**Can you take it out again?** The same Netflix talk notes that an edge collects extra domains and
services over time, and that changing what clients call is the hard part.
Keep the public paths yours, so the machinery behind them can change.

## Check yourself

<details>
<summary>1. You run one service behind a load balancer and want HTTPS and two copies of it. Do you need a gateway?</summary>

No. The load balancer or reverse proxy handles TLS and spreading, and no
rule is being built twice.

</details>

<details>
<summary>2. Four services, outside partners with API keys and monthly quotas. Where do the key check, the quota and "may this partner see this invoice?" go?</summary>

Key check and quota at a gateway, preferably managed. The invoice question
stays in the invoice service, because it depends on the invoice.

</details>

<details>
<summary>3. All services look healthy and idle, yet every user gets errors. A route change went out ten minutes ago. What do you suspect and do?</summary>

The gateway: a bad route applies to all traffic. Roll the configuration
back, then release such changes gradually.

</details>

## Read or watch next

- **Chris Richardson, "Pattern: API Gateway / Backends for Frontends"**
  (about 5 minutes). Benefits and drawbacks side by side.
  [Read](https://microservices.io/patterns/apigateway.html)
- **Azure Architecture Center, "Use API gateways in microservices"** (about
  10 minutes). The options compared.
  [Read](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway)
- **Canva, "Incident report: API Gateway outage"** (about 10 minutes). A
  shared front door failing, and coming back. Our fact check could not open it.
  [Read](https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/)

Reading times are estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and diagrams in the sources were not seen. Pages are as
served in December 2026.

| Source | Access | Used for |
|---|---|---|
| Chris Richardson, [Pattern: API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html) | full text read (the pattern article) | The gateway as an answer for microservices; the extra hop; aggregation as a gateway job |
| Microsoft, [Use API gateways in microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway) | full text read (article body) | The three jobs; what clients face without one; plain proxies; mesh entry points; built-in and managed options; configuration as code; a balancer beside a managed gateway |
| Microsoft, [Gateway Offloading](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading) | full text read (article body) | Added delay; sizing for peaks; several instances; no business logic; bypass and forwarded headers; updates to every service; change-management bottleneck |
| Microsoft, [Gateway Aggregation](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation) | full text read (article body) | Single point of failure and bottleneck; far-away clients; a separate aggregation service; time limits and partial answers; batch operations |
| Microsoft, [Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) | full text read (article body) | When a backend per client fits; duplicated code; GraphQL |
| Thoughtworks Technology Radar, [Overambitious API gateways](https://www.thoughtworks.com/radar/platforms/overambitious-api-gateways) | partial read: the entry texts | Generic concerns fine, domain logic not |
| Lewis and Fowler, [Microservices](https://martinfowler.com/articles/microservices.html), 2014 | partial read: passages on smart endpoints and dumb pipes | The enterprise service bus and dumb pipes |
| SoundCloud, [Service Architecture at SoundCloud, part 1](https://developers.soundcloud.com/blog/service-architecture-1/), 2021 | full text read | Dozens of backends for frontends |
| Microsoft, [Sidecar pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) | partial read: service mesh passage, by the fact check | A mesh usually puts a proxy beside each service |
| AWS, [Quotas for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html) | full text read | The 30 second and 10 MB limits |
| AWS, [API Gateway pricing](https://aws.amazon.com/api-gateway/pricing/) | partial read: free tier and worked examples | The price per million |
| AWS, [API Gateway SLA](https://aws.amazon.com/api-gateway/sla/) | partial read: commitment, credits, definition | 99.95% and service credit |
| AWS, [Throttle requests to REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html) | partial read: introduction and throttle types | Limits as best-effort targets |
| Kong, [Performance benchmarks](https://developer.konghq.com/gateway/performance/benchmarks/) (vendor) | partial read: method summary and first result table | The request rates and percentiles |
| Vasily Vlasov, Netflix, [Evolution of Edge](https://www.infoq.com/presentations/netflix-edge-gateway/), InfoQ, 2019 | partial read: passages of the official transcript | Measuring all traffic; routing mistakes; extra domains over time |
| Brendan Humphreys, Canva, [Incident report: API Gateway outage](https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/), 2024 | partial read by our researcher: nearly the whole report. The fact check was refused (403) and did not verify it | The November 2024 incident; load shedding, load tests, spare capacity, blocking traffic |
| Google Cloud, [Incident report, 12 June 2025](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | partial read: cause, timeline, recovery, forward plan | The policy check failure and failing open |

**Our own reasoning, not taken from a source:**

- The rule in "Count the rules": crossing off what the load balancer does and
  asking whether two or more services would build the rest. The repeated work
  itself is named in the Azure guidance.
- The comparison with a shared library, and the mesh being a lot to add for
  the front door alone.
- The limit on trusting the gateway with per-object permission, deleting
  client-sent identity headers, and not protecting a database by its limit
  alone.
- Counting limits across gateway instances, slow writes finishing after a
  cut-off, held connections, and platforms already routing at the edge.
- Choosing which checks may fail open, check by check.
- Lock-in, and keeping public paths portable.
- Retries at both gateway and client multiplying load applies the timeouts
  step to this case.
- The arithmetic for cost and availability.
