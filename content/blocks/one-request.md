---
title: "What happens to one request?"
slug: one-request
type: building-block
stage: building-blocks
learned:
  - "Trace one request hop by hop, and say what each hop costs in time and how it fails."
  - "Count the round trips a new connection needs, and price them for the distance between two named places."
  - "Place a delay or an error at its hop: name lookup, connection set-up, proxy, application or dependency."
summary: "One request is a chain of hops in which each machine waits for the next; its time is counted in round trips, distance sets a floor under each one, and every hop has its own way of failing."
minutes: 14
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/one-request/fact-check-3.md
comprehension: pass       # round 1, 2026-12-24, reviews/one-request/comprehension-1.md
last_reviewed: 2026-12-24
---

# What happens to one request?

## The short version

**One request is a chain of hops, and at each hop a machine waits for the
next one.** The client finds an address, opens a connection, crosses a
proxy and reaches your code. Your code calls a database or other services.
The answer returns the same way.

Three properties to keep. Time is counted in **round trips**: a message out
and its reply back. Distance sets a floor under every round trip, and no
code removes it. And every hop is a place to fail, each in its own way.

## Before you read

- [How big is it? Estimating load](../decisions/estimate-load.md): every
  operation has a rough known time, from nanoseconds in memory to about
  100 ms across an ocean.
- [What should you promise?](../decisions/choose-slos.md): **latency** is
  how long an answer takes, and targets are set on the slowest requests.

## In plain words

From the caller's side a request looks like one thing: send, wait, receive.
On the inside it is a relay. Suppose a customer opens the parcel tracker
from [step 1](../foundations/what-is-system-design.md) to see where a parcel
is.

Google's book *Site Reliability Engineering* follows one request through
Google's own production systems. The order it gives is the usual one:

1. The device looks up the service's name to get an address.
2. It opens a connection to that address. What answers is a **reverse
   proxy**: a server that accepts connections on behalf of the machines
   behind it.
3. The proxy picks an application server and passes the request on.
4. That server calls a second service, which reads from a storage system.
5. The answer returns along the same chain.

Each step from one machine to the next is a **hop**. The book says its
teaching example runs in a few hundred milliseconds and has many potential
points of failure. It gives no measurement conditions.

![One request, hop by hop. Find the address: no trip if the answer is cached. Open a connection: two round trips if new, none if reused. The proxy or load balancer passes the request on over its own connection. Your application computes, then waits. The database and other services: each call is one more wait. The answer returns through the same hops.](../assets/one-request/hop-by-hop.svg)

*The path of one request, and what each hop costs in time.*

This page is the map for the rest of this stage. Each later building block
(a machine, a network link, a database, a cache, a load balancer, a queue)
sits at one of these hops. For every hop this page asks what it costs in
time, and how it fails.

## How it works

### Finding the address is free when it is cached

The client knows a name and needs an address. The **DNS (Domain Name
System)** turns one into the other. Your program does not do that work
itself. It hands the question to a **resolver**: a server that finds the
answer and keeps a cache of answers shared by a whole network.

Every DNS answer carries a **TTL (time to live)**: how long a cache may
keep it. The owner of the name sets it. A long TTL means more lookups are
answered from a cache, and a change of address takes longer to reach users.
Cloudflare, a large DNS provider, documents a default of 300 seconds for
records it proxies.

So this hop costs nothing when the answer is already cached.
When it is not, a lookup crosses the network before anything else can
start.

One detail matters later. A normal DNS query travels over UDP (User
Datagram Protocol), which does not guarantee delivery. If the query or its
answer is lost, the client hears nothing and must ask again.

### A new connection costs round trips before the request can go

A **round trip** is one message to the other machine and its reply back.
It is the unit of time for the rest of this page.

HTTPS before HTTP/3 has two layers under it. **TCP (Transmission Control Protocol)**
gives the two machines a reliable connection. **TLS (Transport Layer
Security)** encrypts it and proves who the server is. Each starts with an
exchange of messages called a **handshake**.

TCP's handshake has three messages: the client asks, the server agrees,
the client confirms. The client may send data straight after its
confirmation, so the cost is one round trip.
TLS runs on top, so it comes second. The older TLS 1.2 took two round
trips. TLS 1.3 takes one, because the client no longer waits to hear which
method of agreeing encryption keys the server accepts. It guesses, and
sends its half of the exchange in its first message. The server's
certificate, the document that proves its identity, is checked during this
handshake.

Add it up. The first request on a new connection costs one round trip for
TCP, one for TLS 1.3 and one for the request and its answer: three round
trips. Bandwidth plays no part in this. Only the time between the two ends
does.

![A timeline between client and server. Round trip 1 is the TCP handshake. Round trip 2 is the TLS 1.3 handshake. Round trip 3 is the request and its answer, which arrives after 255 ms when one round trip takes 85 ms. On a reused connection the request and answer take one round trip, 85 ms.](../assets/one-request/round-trips.svg)

*Three round trips on a new connection, one on a reused one. The times are
derived, using 85 ms a round trip.*

### A reused connection skips the set-up

Nothing requires a connection to close after one request. In HTTP/1.1 a
connection stays open by default, and many requests travel over it. Every
request after the first costs one round trip, not three.

Reuse helps a second way. A new TCP connection starts cautiously: the
sender begins with a small amount of data and doubles it each round trip.
This is **slow start**. A busy reused connection is already past it.

A **connection pool** is a set of open connections kept ready, so that a
request borrows one and hands it back. Ilya Grigorik's book *High
Performance Browser Networking* notes that many HTTP libraries do not
reuse connections unless asked, so check what yours does.

### Crossing a proxy means two connections, not one

The HTTP standard calls the reverse proxy a gateway: to the client it is
the server, and it forwards requests inward. One use the standard names is
spreading requests across several machines, which is **load balancing**.
How a balancer chooses a machine is a later step in this stage.

The proxy ends the client's connection and uses a separate connection
inward. So a proxy close to the user can hold a pool of open connections
to distant servers. The user's handshakes then cover a short distance, and
the long leg reuses what is already open. Whether to put proxies near your
users is a later decision, about content delivery networks.

### The application computes, then waits

Brendan Gregg, in his guide to off-processor analysis, splits a thread's
time in two. It is either running on a processor, or it is off it: blocked
waiting for input or output, a lock or a timer. HikariCP's guide (a connection pool library) adds: while a thread is blocked, the operating system runs another one. That is why a server can usefully
run more threads than it has processor cores.

Saranya Vedagiri, a staff engineer at eBay, gives a sizing rule in a
conference talk: cores × (1 + waiting time ÷ working time). Her example has 8 cores, an 80 ms wait and a 20 ms figure we read as work:
8 × (1 + 80 ÷ 20) = 8 × 5 = 40 threads. The reason, in our words: a request that works 20 ms in every 100 uses a fifth of a core, so five threads keep one core busy.

Some servers serve many waiting requests from one thread, with an event
loop. We read no primary source on that model, so we leave it out.

### Each call onward repeats the pattern

A call from your code to a database or another service is itself a
request: an address, a connection, a wait, a reply. The distance is short,
so each round trip is cheap. The set-up may not be. The PostgreSQL manual
says the database starts a new operating-system process for every
connection. That is the reason applications keep a pool of database
connections and do not open one per request.

A 2023 study of calls between services inside Google lists where the time
of one such call goes: a queue at the caller, the wire, a queue at the
server, the server's work, then the same stages back. The server's work in
that list includes the full time of every call it makes onward.

So each machine's time contains the time of every hop beneath it. Then the
replies unwind, the application encodes its response, and the answer
returns through the proxy. Vedagiri names that encoding as a cost teams
forget.

## What it costs

A hop is never free. Whatever sits at it, adding one gives you:

- **A round trip of waiting**, sized by the distance. Vedagiri's advice is
  that removing a hop saves more than rewriting code.
- **Connections to look after.** A pool has a limit. When every connection
  in it is in use, the next request waits for one.
- **Something that can be out of date.** A cached address cannot be
  recalled before its TTL ends. A reused connection was checked when it
  was opened, and not since.
- **One more place to fail**, with one more owner.

Reuse and caching make the path fast, and its surprises come from them
too. A cached address and an open connection both describe the past.

The choices this raises are settled later on the path: whether to add a
cache, a content delivery network or a queue, and how long to wait at each
hop. For the last, see
[How should a call fail?](../decisions/timeouts-and-retries.md)

## Rough numbers

**Set-up, in round trips.** TCP: 1. TLS 1.3 on top: 1 more. TLS 1.2: 2 more, or 1 when resuming. A reused
connection: 0. (Grigorik, 2013; Cloudflare's account of TLS 1.3, 2018.)

**One round trip between data centres.** Microsoft publishes medians for
its own network between its cloud regions (groups of data centres in one
area), here for the 30 days to 30 July 2026.

| Between | Median round trip |
|---|---|
| US east coast and west coast | 67 to 73 ms |
| US east coast and western Europe | 71 to 85 ms |
| Western Europe and Southeast Asia | 167 to 176 ms |
| Western Europe and eastern Australia | 261 to 265 ms |

A user's path over the public internet will be slower.

**The floor.** Light in fibre covers about 200,000 km a second. Grigorik's
table (2013) gives 56 ms as the least possible round trip between New York
and London. The measured 71 to 85 ms has other end points, but is close.

**What it implies (our arithmetic).** At 85 ms, a first request costs
3 × 85 = 255 ms not counting the server's work. A reused connection
costs 85 ms.

**Inside a data centre.** The Amazon Web Services page we read gives no figure.
Jeff Dean's 2009 slides say 0.5 ms, with no conditions. The napkin-math
project measured 250 microseconds in one zone, late 2026, with 99 in 100 faster.

**No trustworthy number.** We found none for an uncached DNS lookup, or for the share of a request spent waiting.

## How it fails

### The name does not resolve, or resolves to an old answer

A lost query shows as a delay, not an error. The 1987 standard recommends
waiting at least 2 to 5 seconds before asking again.

A wrong answer lasts as long as its TTL. Slack's own account, from 2021: while turning on signed DNS answers it hit failures and rolled back. It removed the record at its registrar that leads resolvers to expect signed answers, believing that record was never cached.

It was cached for 24 hours, by a setting Slack could not change. Resolvers that had cached it still expected signatures, received unsigned answers and failed every lookup. Slack says under 1% of its online users were affected, for
24 hours.

Amazon Web Services reported that in October 2025 a race in its DNS automation left an empty record for a database service in one region.
Engineers restored it by 2:25 AM Pacific. That service's customers recovered over the next 15
minutes, as cached records expired.

### The connection never opens

The TCP standard has a client keep retrying a connection attempt for at
least three minutes, unless the application gives up sooner. So a call
with no time limit of its own can hang for minutes.

### The handshake fails, but only on new connections

Shopify described a near miss in 2021. An old root certificate, one of the
certificates that others are trusted through, expired at 10:00. A library
that many of its internal services used carried its own list of trusted
roots, about six years old. New connections between those services failed
the certificate check.

Existing connections kept working, since the check happens only at set-up.
Errors appeared at 10:15, only where a deployment restarted servers and
forced new handshakes. Freezing deployments contained it.

### A reused connection closes under you

The HTTP standard lets either side close a connection at any time. A
server can close an idle connection at the moment the client sends a
request on it. Whether repeating that request is safe is settled in
[How do you make a retry safe?](../decisions/idempotency.md)

### The proxy answers for a server that cannot

502 means the proxy got an invalid
response from the server behind it. 504 means it got none in time. 503
means the server is overloaded or down for maintenance.

### The application or the database runs out

If every thread is waiting on one slow dependency, none is left to serve
anything else. Vedagiri calls this thread pool starvation, when one pool serves the whole request. A database refuses connections beyond its limit, typically 100 by default in PostgreSQL (manual, 2026). Past a certain point, says the PostgreSQL wiki, more active connections make it slower.

## Going deeper

**Zero round trips, at a price.** TLS 1.3 lets a returning client send
data in its very first message. The standard says this gives up some
security: an attacker who copies that first message can send it again.
Cloudflare's advice is to put only requests that change nothing on the
server into it.

**Latency, not bandwidth.** Grigorik quotes a study by Mike Belshe. Above
about 5 Mbps, more bandwidth improved page load time by single-digit
percentages. Each 20 ms off the round-trip time improved it in a straight
line. We did not see the chart.

**"The application dominates" can be misread.** The Google study
covers more than 10,000 kinds of call over 23 months. Everything outside
the server's own work (queues, wire, processing of the call) averaged
2.0% of the total. For the tenth of methods with the highest overhead, the
median was 38%. But the server's own work includes waiting for its calls
onward. The study separates transport from application. It does not
separate computing from waiting.

**Pool size is argued.** The PostgreSQL wiki's starting point for active
connections is twice the core count plus the number of disks. It was not analysed for solid-state drives and needs tuning. That HikariCP guide argues for a small pool with
threads waiting for a connection. Its evidence: a video and a chart, neither seen.

## Check yourself

<details>
<summary>1. What are the three properties of a request to remember?</summary>

Its time is counted in round trips. Distance sets a floor under each round
trip that no code removes. Every hop is a place to fail, in its own way.

</details>

<details>
<summary>2. A client in Southeast Asia calls a server in western Europe, about 170 ms a round trip. It opens a new TLS 1.3 connection for every call. What does each call cost on the wire, and what would change that?</summary>

Three round trips: 3 × 170 = 510 ms, not counting the server's work.
Reusing the connection makes every later call one round trip, 170 ms.
Faster server code changes neither figure. Only fewer round trips or a
shorter distance do.

</details>

<details>
<summary>3. Straight after a routine deployment, calls between two internal services fail with certificate errors. Servers that were not restarted are fine. What is happening?</summary>

Certificates are checked only when a connection is set up. Something in
the set-up had already gone wrong, such as an expired or untrusted
certificate, and the open connections hid it. The deployment forced new
connections. Stop restarting servers, then fix the certificate or the list
of trusted roots.

</details>

## Read or watch next

- **Ilya Grigorik, *High Performance Browser Networking***, chapters 1, 2
  and 4 (free; an hour or more). Why round trips set the pace. We read
  chapter 1 in full and the others in part.
  [Read](https://hpbn.co/primer-on-latency-and-bandwidth/)
- **Google, *Site Reliability Engineering*, chapter 2**, section "Life of
  a Request" (about 2 minutes). One request through a production stack.
  [Read](https://sre.google/sre-book/production-environment/)
- **Shopify, "That Old Certificate Expired and Started an Outage"**
  (about 10 minutes). What connection reuse hides.
  [Read](https://shopify.engineering/that-old-certificate-expired-and-started-an-outage-this-is-what-happened-next)
- **Nick Sullivan, "A Detailed Look at RFC 8446"** (about 35 minutes). How
  the TLS handshake went from two round trips to one. We read the
  performance sections.
  [Read](https://blog.cloudflare.com/rfc-8446-aka-tls-1-3/)
- **Saranya Vedagiri, "From Fan-Out to Fast"** (talk, 50 minutes). A
  request as hops with a time budget each. We read part of the transcript
  and did not watch it.
  [Watch](https://www.infoq.com/presentations/sub-100ms-latency-distributed-systems/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Ilya Grigorik, *High Performance Browser Networking*, [ch. 1, Primer on Latency and Bandwidth](https://hpbn.co/primer-on-latency-and-bandwidth/), 2013 with later updates | full text read | Speed of light in fibre; the 56 ms floor; distance as a floor that engineering does not remove |
| Grigorik, same book, [ch. 2, Building Blocks of TCP](https://hpbn.co/building-blocks-of-tcp/) | partial read: handshake, slow start, head-of-line blocking and tuning sections | One round trip for TCP; bandwidth plays no part; slow start |
| Grigorik, same book, [ch. 4, Transport Layer Security](https://hpbn.co/transport-layer-security-tls/) | partial read: handshake and optimisation sections | TLS on top of TCP; TLS 1.2 round trips; certificate checked in the handshake; a nearby proxy with a pool of open connections |
| Grigorik, same book, [ch. 11, HTTP/1.X](https://hpbn.co/http1x/) and [ch. 10, Primer on Web Performance](https://hpbn.co/primer-on-web-performance/) | partial read: the keep-alive and connection reuse sections; the bandwidth and latency sections | Reuse saves round trips and slow start; libraries that do not reuse by default; the Belshe study |
| IETF, [RFC 9293, Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.txt), 2022 | partial read: the handshake passage and the retransmission thresholds | The three messages; retrying for at least three minutes |
| IETF, [RFC 8446, TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.txt), 2018 | partial read: differences from TLS 1.2, protocol overview, the retry passage, early data | Zero round trip data and what it gives up |
| Nick Sullivan, Cloudflare, [A Detailed Look at RFC 8446](https://blog.cloudflare.com/rfc-8446-aka-tls-1-3/), 2018 | partial read: opening and the performance sections | One round trip for TLS 1.3 and why; two for TLS 1.2, one when resuming; the advice for zero round trip data |
| P. Mockapetris, [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.txt) and [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.txt), 1987 | partial read: the TTL paragraph and stub resolvers; UDP and TCP usage | Resolvers and their shared cache; TTL and who sets it; queries over UDP; the 2 to 5 second wait |
| Cloudflare, [Time to Live (TTL)](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/), DNS documentation, read December 2026 | full text read | The 300 second default; the trade a TTL makes |
| IETF, [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.txt), 2022 | partial read: intermediaries; status codes 502, 503, 504 | Gateway and reverse proxy; load balancing as a use; the three status codes |
| IETF, [RFC 9112, HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.txt), 2022 | partial read: parts of connection management | Connections stay open by default; either side may close at any time |
| Google, *Site Reliability Engineering*, [ch. 2, The Production Environment at Google](https://sre.google/sre-book/production-environment/), 2016 (the online edition says 2017) | partial read: "Life of a Request" and the lines above it | The order of hops; "a few hundred milliseconds"; many points of failure; the proxy ends the client's connection |
| Microsoft, [Azure network round-trip latency statistics](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency), data to 30 July 2026 | partial read: the method and selected region pairs | The table of medians, both directions, for East US; West US and West US 2; West Europe, North Europe and UK South; Southeast Asia; Australia East |
| PostgreSQL, [How Connections Are Established](https://www.postgresql.org/docs/current/connect-estab.html), manual, 2026 | full text read | A process for every connection |
| PostgreSQL, [Connections and Authentication](https://www.postgresql.org/docs/current/runtime-config-connection.html), manual, 2026 | partial read: the `max_connections` entry | The default of typically 100; a hard limit |
| PostgreSQL wiki, [Number Of Database Connections](https://wiki.postgresql.org/wiki/Number_Of_Database_Connections), last edited March 2014 | full text read | More connections make queries slower; the starting formula and its limits |
| HikariCP wiki (repository of Brett Wooldridge), [About Pool Sizing](https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing), undated | full text read; chart and linked video not seen | A blocked thread lets another run; a small pool with threads waiting |
| Seemakhupt and others, [A Cloud-Scale Characterization of Remote Procedure Calls](https://foci.uw.edu/papers/sosp23-rpc.pdf), SOSP 2023 | partial read: abstract, latency components, fleet-wide variation; charts not seen | Where time goes in one call; 2.0% and 38%; application time includes calls onward |
| Brendan Gregg, [Off-CPU Analysis](https://www.brendangregg.com/offcpuanalysis.html), last updated December 2017 | partial read: the definition and one worked example | On-processor and off-processor time |
| Saranya Vedagiri, [From Fan-Out to Fast](https://www.infoq.com/presentations/sub-100ms-latency-distributed-systems/), QCon London, page dated November 2026 | partial read: parts of the official transcript; video not watched | The thread sizing rule and example; encoding the response; removing a hop; thread pool starvation |
| Slack Engineering, [The Case of the Recursive Resolvers](https://slack.engineering/what-happened-during-slacks-dnssec-rollout/), 2021 | partial read: summary, rollout, rollback and recovery | The Slack incident |
| Raphaël Beamonte, Shopify Engineering, [That Old Certificate Expired and Started an Outage](https://shopify.engineering/that-old-certificate-expired-and-started-an-outage-this-is-what-happened-next), 2022 | full text read | The Shopify near miss; the check happens only at set-up |
| Amazon Web Services, [Summary of the Amazon DynamoDB Service Disruption](https://aws.amazon.com/message/101925/), 2025 | partial read: the summary and the DynamoDB section | The empty record and recovery as caches expired |
| Jeff Dean, [Designs, Lessons and Advice from Building Large Distributed Systems](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf), slides, 2009 | slides read; re-read by the fact checker on 2026-12-24 | 0.5 ms within a data centre |
| Simon Eskildsen, [napkin-math](https://github.com/sirupsen/napkin-math), README, measured late 2026 | partial read by the fact checker on 2026-12-24: the numbers table and its notes; full text read for the earlier page | 250 microseconds within one zone |
| Amazon Web Services, [Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/), undated | partial read: the Availability Zones paragraph | No published figure inside a region |
| Suriar and Nolan, [Keeping the Balance: Load Balancing Demystified](https://www.usenix.org/conference/lisa18/presentation/suriar), LISA18, 2018 | abstract only | Nothing on the page. A lead for the later step on load balancing |

**Our own reasoning, not taken from a source:**

- "At each hop a machine waits for the next one", and that each machine's
  time contains the time of every hop beneath it. We read these off the
  chain in Google's book and the Google study's definition of application
  time. Neither source states them this way.
- The count of three round trips for a first request, and the arithmetic
  at 85 ms and 170 ms.
- That a lost DNS query shows as a delay of seconds, and that a
  connection attempt with no time limit can hang for minutes. Both follow
  from the standards' figures.
- That a process for every connection is the reason database connections
  are pooled.
- That a reused connection and a cached address both describe the past.
  The Shopify and Slack accounts each show one half.
- The comparison of the measured medians with the 56 ms floor, and that a
  user's path over the public internet is slower than a provider's own
  network.
- The list in "What it costs" as a summary. Its items come from the
  sources named beside them or in "How it fails".
- The third self-check question. Its answer follows what Shopify did.
- That the order in Google's book is the usual one.
- The reading of Vedagiri's 20 ms as working time, the names of the two
  terms in her rule, and the one-clause reason given for it.

We tried and could not open Cloudflare's learning pages on DNS and TLS, or
the certificate incident reports from Epic Games and Ericsson. Nothing on
the page rests on them. The research notes and review reports for this
page are kept in the project repository.
