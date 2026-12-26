---
title: "REST, gRPC or GraphQL?"
slug: api-style
type: decision
stage: decisions
learned:
  - "Choose an API style for each caller, by who writes it and what it needs."
  - "Name what gRPC and GraphQL each make you build before they are safe to run."
  - "Spot requests stuck on one server, a reused field number and errors hidden behind success codes."
summary: "Default to HTTP and JSON. Use gRPC between your own services for streams, shared deadlines or measured encoding cost, and GraphQL when screens or outside callers need mixes of data you cannot build endpoints for."
minutes: 10
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/api-style/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/api-style/comprehension-1.md
last_reviewed: 2026-12-26
---

# REST, gRPC or GraphQL?

## The short answer

**Default to HTTP and JSON, the style most people call REST.** Decide for
each kind of caller, not once for the whole system.

- **A service you can require to use your interface file:** use gRPC if it needs
  streaming, a deadline shared down a chain of calls, or cheaper encoding
  that you have measured a need for.
- **Screens, or outside callers:** use GraphQL if they need differing mixes
  of related data, you cannot build an endpoint for each, and you will batch
  its lookups and limit what one query may cost.

## Before you read

- [How does a load balancer decide?](../blocks/load-balancing.md) Spreading
  connections or spreading requests.
- [Timeouts and retries](timeouts-and-retries.md): why a call needs a time
  limit.
- [Idempotency](idempotency.md): making a repeated request safe.

## In plain words

An **API** (application programming interface) is what your program offers
other programs to call. The program that calls is the **caller**. The three
styles differ in what the caller names.

The parcel tracker's caller wants to know where parcel 81 is.

- **REST:** the caller names a thing, at an address called an **endpoint**,
  and says what to do with it: `GET /parcels/81`. The reply is usually JSON,
  a plain text format. Strictly, REST asks for more than this (replies that
  link to related things by URL), and most APIs that use the name skip it.
- **gRPC:** the caller calls a function, `GetParcel`. You describe functions
  and messages in an interface file, usually in **Protocol Buffers**
  (protobuf), a compact binary format. A tool **generates** the code both
  sides use, and it travels over HTTP/2.
- **GraphQL:** you publish a **schema**, a typed list of the data on offer.
  The caller sends a **query** naming the fields it wants, and the reply has
  the same shape.

![Three ways to ask where parcel 81 is. REST names a thing: GET /parcels/81, and the server decides what comes back. gRPC calls a function: GetParcel with id 81, built from an interface file. GraphQL names the fields: a query for parcel 81 asking only for its status and last place, and the caller decides what comes back.](../assets/api-style/three-ways-to-ask.svg)

*The same question three ways. Our own drawing.*

## When to choose what

This page is about a request that waits for a reply. Work that can wait was
[settled earlier](sync-or-async.md). How a server tells a client something
changed is the next step on the path, and large files
[have their own page](blob-storage.md).

### First: who is calling?

Put each caller in one of two groups.

1. **A service you can require to use your interface file**, and ship again when
   you change it: your own services, or a partner's that agrees to this.
2. **Everyone else:** web pages, third parties, callers you do not know yet,
   and your mobile apps, because old installs linger.

A browser is always in the second group, because it cannot speak native gRPC.
It needs a variant, gRPC-Web, with a proxy to translate.

### A service: HTTP and JSON, or gRPC

Choose gRPC when at least one of these is true:

- A call must **stream**: send many messages over one call, in either or both
  directions.
- A request passes through a chain of services that must all give up at the
  same moment. HTTP services can pass the remaining time themselves; many gRPC
  libraries can pass the **deadline** on for you (in some you switch it on).
- You have measured encoding or message size to be a real cost.

With gRPC, plan two things: spread requests, not only connections, across
servers, and set a deadline on every call that is meant to finish. "How it
fails" shows why.

With none of the three, stay with HTTP and JSON. You can still describe it in
a file (the common one is **OpenAPI**) and generate callers from that.

### Everyone else: HTTP and JSON, or GraphQL

HTTP and JSON needs only general tools: a browser, `curl`, any HTTP library.
That matters most when strangers call you.

Choose GraphQL when all three are true:

- Different screens or callers need **different mixes of related data**: one
  wants a parcel and its last scan, another wants a customer, their parcels
  and every scan.
- **You cannot build an endpoint for each**: the callers belong to other
  teams or companies, or there are too many shapes to keep up with.
- You will **batch backend lookups and limit query cost**, both explained
  below.

If you write both the screen and the server, try an endpoint shaped for that
screen first. It costs one endpoint, not a new layer.

### The decision in one picture

![For each caller, first ask: is it a service you can require to use your interface file? If yes, ask whether it needs streams, a shared deadline down a chain, or cheaper encoding you measured: yes means gRPC, no means HTTP and JSON. If it is not such a service (screens, outsiders), ask whether callers need differing mixes of related data, you cannot build an endpoint for each, and you will batch lookups and limit query cost: yes to all means GraphQL, otherwise HTTP and JSON.](../assets/api-style/which-style.svg)

*Our rule. It draws on several sources, and no one of them states it.*

Two callers can get two answers: HTTP and JSON outside, gRPC between your
services. Each extra style is another contract to keep. If an API already
works, keep it; this rule is for new ones.

## What it costs

**HTTP and JSON.**

- The server fixes each reply's shape, so a screen may need several calls, or
  receive fields it throws away.
- Keeping old callers working is your job. Stripe wrote in 2017 that it adds
  compatible changes freely and puts breaking ones behind dated versions, each
  of which is more code to maintain.

**gRPC.**

- Generated code goes into every caller's build.
- Proxies and API management tools can do much less with it, a Google Cloud
  article noted in 2020. It also has no standard equivalent of HTTP's ETag
  (a version tag that lets a caller say: update only if nobody else has).
- You operate what surrounds it. Dropbox described in 2019 how much it built
  around gRPC when moving to it.

**GraphQL.**

- Caching stops being free. Queries are usually sent as POST, which HTTP
  caches and content delivery networks (CDNs) do not normally reuse. Sending
  them as GET, with cache headers, can win that back. **Persisted queries**
  (the server stores the query; the caller sends its identifier) keep such
  requests short.
- You must write limits, and watch errors in a new way.

## Rough numbers

We found no comparison of speed or message size that we trust, so this page
gives no multiplier. Measure your own.

What drives the GraphQL cost is how one query multiplies. Suppose a query asks
for 100 repositories, 50 issues in each, and the labels of every issue, and
the server looks up each list separately. GitHub's documentation works this
example to price a query:

- 1 lookup for the repositories;
- 100 lookups for their issues;
- 100 × 50 = 5,000 lookups for labels.

That is 1 + 100 + 5,000 = **5,101**. GitHub counts these as requests when
scoring; reading them as your server's lookups is our step. This is
the **N+1 problem**: one lookup for a list, then one more per item.
**Batching**, collecting the keys and fetching them together, cuts it to
about one lookup per level.

So counting requests does not limit load. GitHub's GraphQL API, as its
documentation read in December 2026, scores each query in points, allows a
user 5,000 points an hour, asks for between 1 and 100 items per list, allows
at most 500,000 items per call, and ends requests that run over 10 seconds.
Those are one service's choices, not targets.

## How it fails

### gRPC: all requests go to one server

An HTTP/2 connection is long-lived and carries many requests. A balancer that
spreads connections picks a server once, and every request follows. Any client
that reuses connections can do this, HTTP and JSON included; gRPC makes it
normal.

We tried it with plain HTTP/2 in Node.js 24, not gRPC, with three servers and
a balancer handing out connections in turn. One client connection put all 300
requests on one server. Three connections put 100 on each.

*Spot it* by comparing request rates per server. Databricks reported in 2026
that identical servers sometimes differed 3 to 5 times. *Defence:* a
balancer that chooses per request, or balancing in the client. Datadog also
closes connections after 5 minutes so that new servers get traffic.

### gRPC: client settings break a rollout

Datadog's engineering blog describes rollouts that caused errors from 2021.
Clients kept calling removed servers.
An old, aggressive reconnect setting, plus a switch to a balancing policy that
reconnects on its own, produced a flood of connection attempts. That filled a cloud
network table, and name lookups (DNS) then failed. Restoring the default
reconnect delay was part of the fix.

*Defence:* treat client connection settings as part of server rollouts.

### gRPC: waiting almost for ever

By default the deadline is effectively very large. *Defence:* set one on every
call that is meant to finish. Even then the two ends can disagree on whether
it succeeded, so make writes safe to repeat.

A long-lived stream instead needs keepalive (periodic pings, no more often
than the server allows) to notice that its connection is dead. Deploys, and age
limits once their grace period runs out, end streams, so callers must reconnect
and recover what they missed.

### Protobuf: a reused field number

The binary form carries field numbers, not names. We encoded `price_cents = 4999` as
field 2, then decoded it with a newer file that gave field 2 to `quantity`.
It read `quantity: 4999`, without error.

*Defence:* never change or reuse a number. Mark removed ones `reserved`.

### GraphQL: a success that failed

A reply that contains some data gets a success status code even when it also
lists errors. A dashboard that counts status codes shows green.

*Defence:* count the errors inside replies, by operation.

### GraphQL: a query reaches someone else's data

A caller allowed to read parcel 81 may follow its links to other records.
*Defence:* check permission in the business logic, for every object and field a
query can reach, not only where the query enters.

### GraphQL: one query takes the service down

*Defence:* paginate every list; limit depth, breadth, repeated fields and
batched operations; estimate cost before running. If only your own apps call,
accept only queries on an approved list.

## Going deeper

**GraphQL moves work to the server team.** In 2019 the freight company sennder
described dropping it after about three years: database queries were hard to
make fast, and permissions on each relationship were hard to control. It moved
to one endpoint per use case. That is one company's account. Netflix, by
contrast, has many teams each serving part of one graph behind a gateway. A
2022 talk describes the price (inconsistent schemas, no standard error shape,
a steep learning curve) while Netflix still used gRPC for backend calls.

**Streams are not free.** The gRPC performance guide warns that a stream,
once started, cannot be moved to another server and is harder to debug. Use
one for data that really is a sequence.

**How much should you trust "resource" style?** HTTP gives some methods
defined meanings: GET is **safe** (it only reads), and GET, PUT and DELETE
are idempotent. You get retries and caching from those meanings only if your
server honours them. A Google Cloud article suggests that the common
OpenAPI style is best seen as remote function calls with their own mapping onto
HTTP. Its author prefers the linking style, and calls it the minority.

**Evolving a contract.** All three let you add things without breaking old
callers if you are careful, and none removes the problem of the caller that
never updates. A mobile app of your own counts: old versions stay installed,
so treat your own app like a stranger when you remove or rename anything.

**The front door.** Where versioning, limits and translation between styles
should live belongs to the API gateway step, later on the path.

## Check yourself

<details>
<summary>1. Your web page shows one parcel and its last scan. You write both ends. Which style?</summary>

HTTP and JSON. A browser is not a gRPC service caller, and you can build the
one endpoint the page needs, so GraphQL fails its second condition.

</details>

<details>
<summary>2. Your dispatch service needs driver positions from your tracking service as they arrive, continuously. Which style, and what two things must you set up?</summary>

gRPC, for the stream, since both are your services. Set up balancing that
accounts for long-lived streams and requests, and keepalive or a heartbeat,
with reconnection, rather than a deadline. A stream cannot be moved once
started.

</details>

<details>
<summary>3. After adding servers to a gRPC service, the new ones sit idle and the old ones stay busy. Why?</summary>

Callers still hold connections to the old servers, and requests follow the
connection. Balance per request, or close connections after a set age.

</details>

## Read or watch next

- **Martin Nally, "gRPC vs REST"** (about 15 minutes). The clearest
  comparison of the models we found. Read in full.
  [Read](https://cloud.google.com/blog/products/api-management/understanding-grpc-openapi-and-rest-and-when-to-use-them)
- **"gRPC Load Balancing"** (8 minutes). The first operating surprise. Read in
  full. [Read](https://grpc.io/blog/grpc-load-balancing/)
- **GraphQL, "Security"** (10 minutes). What a public schema requires. Read in
  full. [Read](https://graphql.org/learn/security/)
- **Datadog, "It's always DNS... except when it's not"** (20 minutes). A gRPC
  rollout failure traced step by step. Read in part.
  [Read](https://www.datadoghq.com/blog/engineering/grpc-dns-and-load-balancing-incident/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Web pages are as read in December 2026.

| Source | Access | Used for |
|---|---|---|
| IETF, [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.txt), 2022 | partial read: sections 9.2.1 to 9.2.3 and the start of 9.3.1 | Safe and idempotent methods |
| gRPC, [Core concepts](https://grpc.io/docs/what-is-grpc/core-concepts/) | partial read: the opening | Interface file, generated code, the call types |
| Sheerin, [gRPC and Deadlines](https://grpc.io/blog/deadlines/), 2018 | full text read | The very large default; the two ends disagreeing |
| gRPC blog, [gRPC Load Balancing](https://grpc.io/blog/grpc-load-balancing/), 2017 | full text read; pictures not seen | Connection against request balancing; the two defences |
| Brandhorst, [The state of gRPC in the browser](https://grpc.io/blog/state-of-grpc-web/), 2019 | full text read | gRPC-Web and the translating proxy |
| gRPC, [Deadlines](https://grpc.io/docs/guides/deadlines/), read December 2026 | full text read, by fact check 1 | Propagation, on by default only in some languages |
| GraphQL, [Authorization](https://graphql.org/learn/authorization/) | partial read, by staff review 1: the advice used | Permission checks in the business logic |
| gRPC, [Keepalive](https://grpc.io/docs/guides/keepalive/), read December 2026 | full text read, by fact check 2 | Keepalive pings, broken connections, the server's limit |
| gRPC, [Performance Best Practices](https://grpc.io/docs/guides/performance/), 2024 revision | full text read for the general, C++, Java and Python parts | Streams cannot be rebalanced and are harder to debug |
| Protocol Buffers, [proto3 guide](https://protobuf.dev/programming-guides/proto3/) | partial read: field numbers, reserved fields, start of unsafe changes | Never reuse a number; `reserved` |
| GraphQL, [Performance](https://graphql.org/learn/performance/), [Security](https://graphql.org/learn/security/) | full text read | GET and persisted queries; N+1 and batching; the limits; approved query lists |
| GraphQL, [Serving over HTTP](https://graphql.org/learn/serving-over-http/) | partial read: passages on GET, caching and status codes | POST as the default; success status with errors |
| GitHub, [rate and query limits](https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api) | partial read: primary and secondary limits, node limit, timeouts | The limits; the example query and its sum of 5,101 |
| Nally, [gRPC vs REST](https://cloud.google.com/blog/products/api-management/understanding-grpc-openapi-and-rest-and-when-to-use-them), Google Cloud, 2020 | full text read; a few lines cut off | Most REST being otherwise; internal and public APIs differing; general tools for public APIs; gRPC's costs; no ETag equivalent; OpenAPI |
| Byron, [GraphQL: A data query language](https://engineering.fb.com/2015/09/14/core-infra/graphql-a-data-query-language/), 2015 | full text read | Queries naming fields; built for screens needing different shapes |
| Stripe, [API versioning](https://stripe.com/blog/api-versioning), 2017 | partial read: the first part | Compatible changes and dated versions |
| Garrett, McLarty, Borysov, [API Showdown](https://www.infoq.com/podcasts/api-showdown-rest-graphql-grpc/), InfoQ podcast, 2022 | transcript read, one long paragraph cut short | gRPC for service fleets (streams, deadlines, compactness), not browsers; GraphQL for many clients, not server to server; REST for unknown consumers; splitting callers by whether they can use generated clients |
| Shikhare, [Scaling GraphQL Adoption at Netflix](https://www.infoq.com/presentations/netflix-scaling-graphql/), 2022 | partial read: transcript paragraphs chosen by keyword | The Netflix account |
| Datadog, [It's always DNS... except when it's not](https://www.datadoghq.com/blog/engineering/grpc-dns-and-load-balancing-incident/), 2022 | partial read: prose paragraphs | The rollout failure |
| Datadog, [Lessons from a large gRPC mesh](https://www.datadoghq.com/blog/grpc-at-datadog/), 2024 | partial read: prose paragraphs | Idle new servers; closing connections after 5 minutes |
| Nanda, Cheng, [Intelligent Load Balancing in Kubernetes](https://www.usenix.org/system/files/sre26amer_slides_nanda.pdf), SREcon 2026 | slides read | The 3 to 5 times difference |
| Dropbox, [Courier: migration to gRPC](https://dropbox.tech/infrastructure/courier-dropbox-migration-to-grpc), 2019 | partial read: opening through the start of the migration steps | How much was built around gRPC |
| sennder, [The rise and fall of GraphQL](https://www.sennder.com/blog/the-rise-and-fall-of-graphql-at-sennder), 2019 | full text read | The company's account of dropping it |

**Our own reasoning, not taken from a source:**

- The rule as a whole: the order of questions and the picture. Several of its
  parts are others' advice, credited above: splitting internal from public
  callers follows Nally, McLarty and Borysov; the three
  reasons for gRPC follow Borysov, and keeping GraphQL away from calls between
  services follows Garrett.
- Asking that encoding cost be measured; "you cannot build an endpoint for
  each", and trying a screen-shaped endpoint first; keeping a working API.
- The parcel examples, reading GitHub's 5,101 as server lookups, and "about
  one lookup per level" for batching.
- That all three styles allow additive change, and treating your own app like
  a stranger.
- The two experiments: the connection test (plain HTTP/2 through a small
  forwarder we wrote) and the field-number test (the protobufjs library).
  Both ran on one machine, and neither used the gRPC library.
- Counting errors by operation, treating client settings as part of a
  rollout, and the answers under "Check yourself".

**Left out because we could not verify it:** any speed or size comparison;
current streaming support in gRPC-Web; browser limits on HTTP/2; figures from
a secondhand report of LinkedIn's move to gRPC. Fielding's description of REST
was not read, because the site refuses AI readers.
