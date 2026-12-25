---
title: "How is traffic spread across machines?"
slug: load-balancing
type: building-block
stage: building-blocks
learned:
  - "Say where on a request's path a machine can be chosen, and what each place can and cannot see."
  - "Work out why the better of two random picks beats one pick, and why it beats the least loaded of all."
  - "Diagnose a balancer acting on wrong knowledge: a check that passes on a broken machine, or fails on working ones."
summary: "Something on a request's path chooses a machine for it, from checks and counts that are incomplete and a moment old; a load balancer's failures come from acting on that knowledge."
minutes: 14
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/load-balancing/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/load-balancing/comprehension-1.md
last_reviewed: 2026-12-25
---

# How is traffic spread across machines?

## The short version

**A load balancer decides with partial, slightly old knowledge.**

Sharing requests among several machines is called load balancing.
Something chooses a machine for each connection or each request: the name
lookup, a balancer on the path, or the client itself. It chooses from what
it believes about which machines are alive and how busy they are. That
belief comes from health checks and counts of work in progress, which
cover part of the truth and are a moment out of date.

When the belief is wrong, traffic goes to a broken machine, or working
machines are taken out of service.

## Before you read

- [What happens to one request?](one-request.md): the name lookup, and a
  proxy that ends the client's connection and opens its own.
- [What can one machine do?](one-machine.md): waiting grows steeply as a
  machine nears full.
- [What can go wrong between two machines?](unreliable-networks.md): a
  timeout is a guess, and a machine can be half working.

## In plain words

Google's book *Site Reliability Engineering* gives two separate reasons to
run a service on more than one machine. There is more work than one machine
can do. And even a machine big enough for all of it would be a single point
of failure: lose it and you lose the service.

The same book notes that users reach one shared address, which hides the
machines behind it. So you can upgrade machines, or add more,
without users noticing.

Once there are several machines, something must decide which one serves
each request. The book calls that decision **load balancing**. The thing
that makes it is a **load balancer**, here "the balancer", and the machines
it chooses among are its **pool**. The documentation of Amazon Web Services
(AWS) lists a balancer's jobs: accept incoming traffic, pass it to the
machines registered with it, and watch their health so that only healthy
ones receive any.

![Clients send every request to one shared address. A load balancer at that address passes each request to one of three machines. Machine C has failed its health check, so it receives nothing and machines A and B share the traffic.](../assets/load-balancing/one-address-many-machines.svg)

*One address, a pool of three, one machine out. Our own drawing.*

An even spread matters because waiting grows steeply as a machine nears
full. Google's book adds that a pool can take traffic only until its most
loaded machine is full. Whatever the others have spare is then wasted.

## How it works

### A machine can be chosen in four places

**At the name lookup.** The choice is shared: the service decides which
addresses its DNS answer lists, and each client picks one from the list.
Google's book names the limits. The server that answers sees the address
of a resolver, the intermediary that looks names up for many users, and
not the user's: one answer may serve one user or thousands. So it can hardly tell how much traffic follows an answer. Resolvers also cache an answer for its time to live, so
removing a dead machine takes effect only as caches expire.

**At a balancer that forwards connections without reading them.** It
receives the packets sent to the shared address and forwards each to one
machine. Every packet of a connection must reach the same machine, so the
choice is made once per connection, from the addresses and ports on the
packets. Products call this **layer 4**, after the transport layer of the
network, where connections live.

**At a balancer that reads each request.** This is the reverse proxy of the
step on one request. It ends the client's connection, reads each request,
and can choose a machine for every one, using its contents, such as a
cookie. Products call this **layer 7**, the application layer. A 2017 post
on the blog of gRPC, a framework for calls between services, gives the
trade: the connection kind does little processing and adds less delay,
and the request kind can spread single requests.

**In the client.** The client holds the list of machines and picks one per
request, with no extra hop. The same post lists the price: the client must
track the machines' health and load, the logic is written again for each
programming language, and the client must be trusted.

![The path of one request, top to bottom, with the four places a machine can be chosen. The client can choose for itself for each request, and sees only its own requests. The name lookup chooses once per lookup, the answer is then cached, and it sees a resolver and not the user. The connection balancer, layer 4, chooses once per connection and sees addresses and ports. The request balancer, layer 7, chooses for every request and sees the request itself. Below them are the machines.](../assets/load-balancing/where-the-choice-is-made.svg)

*Four places to choose, and what each sees. Our own drawing.*

The places stack. Google describes a name lookup, then connection
balancers. Facebook puts these before request balancers.

### A machine is chosen by turn, by count, by chance or by key

- **Round robin.** Each machine in turn. Google's book says why it falls
  short: requests differ in cost, machines differ, and clients send at
  different rates.
- **Fewest in progress.** Send to the machine with the fewest open
  connections (**least connections**) or the fewest requests awaiting an
  answer (**least outstanding requests**). A slow machine piles up work in
  progress, so it gets less.
- **Random.** Pick any machine. Or pick two at random and send to the less
  loaded: **the better of two random choices**.
- **A hash of a key.** Hash something in the request, such as the client's
  address or an item's name, into a number, and let the number pick the
  machine. The same key then reaches the same machine, which is how a
  client is kept on one server. The
  [partitioning step](partitioning.md) showed the catch: when the pool
  changes, a plain hash sends most keys to a different machine. The manual
  of the proxy nginx says so of its own, and offers a variant, which it
  calls consistent, that moves few.

### Two random choices beat one, and beat the best of all

Sending every request to the least loaded machine of all looks ideal. Marc
Brooker, an engineer at AWS, showed on his blog in 2012 why it is not. His
choosers work from a cached copy of the load. Until it is refreshed, every
request goes to the machine that was quietest at the last look, long after
that machine has filled up. He calls this herd behaviour.

In his simulation of ten servers, which he calls very simplistic,
choosing the best of all became the worst policy as the data aged. The
best of two stayed ahead over a wide range of data ages. Two random picks differ from
one request to the next, so no single machine draws the herd.

Against one random pick, the gain is arithmetic. Suppose 3 machines of 10
are busy. One random pick lands on a busy machine 3 times in 10: 30%. With
two independent picks, the request joins a busy machine only if both are
busy: 0.3 × 0.3 = 0.09, or 9%.

![A bar chart of the chance that a request lands on a busy machine. With 1 of 10 machines busy, one random pick gives 10% and the better of two picks gives 1%. With 3 of 10 busy, 30% against 9%. With 5 of 10 busy, 50% against 25%. The second figure is the first multiplied by itself.](../assets/load-balancing/two-choices-chance.svg)

*Our own arithmetic for one moment, not a measurement.*

### The balancer learns which machines are alive in two ways

**Active checks.** The balancer sends a probe of its own on a timer. The
proxies HAProxy and Envoy, and AWS, share four settings:
an interval, a time limit, failures in a row before a machine is removed,
and successes in a row before it returns. A probe can be shallow:
HAProxy's plain check confirms only that a connection opens.

**Passive checks.** The balancer watches real requests fail. Open-source
nginx avoids a server for 10 seconds after one failed attempt, by default,
then tries it again. Envoy removes a machine that returns a run of errors,
for a time that grows with each repeat.

Either way the verdict covers only what was tested, and is as old as the
last test.

### Balancing connections is not balancing requests

A balancer that chooses once per connection has nothing left to choose
while the connection lives. A 2018 post on the Kubernetes project's blog
explains what follows for HTTP/2, the version of HTTP that
carries many requests at once on one long-lived connection: all of them
reach the same machine.

The cure is to balance requests. Something that understands the protocol
keeps a connection to every machine and spreads requests over them: a
request-level balancer, or the client.

### A machine is drained before it is removed

Stopping a machine cuts off its requests in progress. Google's book
describes a **lame duck** state: the machine still listens and finishes
what it has begun, and tells its clients to send new requests elsewhere.
After a set interval it exits. AWS does it from the balancer, which stops
sending new requests to the machine and waits for those in flight. A
request that outlasts the wait is still cut.

## What it costs

- **A hop.** The gRPC post says a proxy balancer sits in the path of every
  request, adds delay, and can cap throughput. Brooker lists cost, delay
  and complexity for dedicated balancers, and adds that one may introduce
  a single point of failure.
- **Or complexity in every client.** Choosing in the client removes the
  hop and moves the work into each client, once per language.
- **Spare capacity.** A pool is sized for its most loaded member, so every
  unevenness is paid for in idle machines. Google's illustration: reserve
  1,000 processors and be able to use, say, 700.
- **A choice that sticks.** A balancer can tie a client to one machine,
  with a cookie or a hash of its address. AWS's documentation says that
  later requests from that client then bypass the routing algorithm. So
  the balancer has stopped spreading that client's requests: all of them
  go to one machine, however busy it is. We found no trustworthy figure
  for what that costs.

Whether to put an API gateway or a content delivery network in front is
settled on later pages.

## Rough numbers

| What | Figure | Where and when |
|---|---|---|
| Round robin: processor use of the most loaded machine against the least loaded | up to 2 times as much | Google's book, 2016; its experience, not one experiment |
| Active check defaults: interval, failures to remove | 30 s, 2 (AWS); 2 s, 3 (HAProxy) | AWS Application Load Balancer and HAProxy 3.2 manuals, December 2026 |
| Wait for requests in flight when draining | 300 s by default | AWS, December 2026 |

**How old the knowledge is.** With AWS's defaults a dead machine must fail
two checks 30 seconds apart, so it can receive traffic for about 2 × 30 =
60 seconds. With HAProxy's: 3 × 2 = 6 seconds.

**What two choices buy, in a model.** Michael Mitzenmacher's 2001 paper
counts a request's time in the system as a multiple of the mean time to serve one request. For one random choice it gives a mean of
1 ÷ (1 − load), the formula of the step on one machine. At 90% load that
is 1 ÷ 0.1 = 10. For two choices it gives an upper limit on the mean:
1 + load² + load⁶ + load¹⁴ + load³⁰ and so on, each exponent twice the
one before plus 2. We did not read the proof. At 0.9: 1 + 0.81 + 0.53 +
0.23 + 0.04 = about 2.6, against 10. This is a formula for very many
servers, not a measurement.

**No measured comparison.** No passage we read measures the better of two
against round robin on a real service.

## How it fails

### The check passes on a broken machine

An undated account in the Amazon Builders' Library, a set of articles by
Amazon's engineers, recalls a bug that left a few web servers returning
blank error pages for every request. The health
check confirmed that the process answered, not that it answered correctly.
The broken servers answered faster than healthy ones, the balancer of the
time favoured fast servers, and they drew more than their share of traffic.

This is the half-working machine of the
[networks step](unreliable-networks.md) meeting a policy that goes by load.
Google's book calls it **sinkholing**: a machine that fails quickly has few
requests in progress, so it looks idle. Google's fix is to count recent
errors as if they were requests in progress.

*How it shows:* errors concentrated on one machine that looks the least
busy.

### The check fails on machines that work

A check tests one path. Netlify, a web host, reported that in March 2021
an operating system update removed, on one machine after another, a
network setting that its balancer's check needed. The balancer stopped
sending to each in turn. Netlify's own checks took another path,
calling each machine at its own address, and reported them healthy. When the last machine failed, about
5% of Netlify's global traffic, the share that balancer carried, went
unserved for about four hours.

AWS reported that in October 2025, during a wider outage in one of its
regions, its Network Load Balancer's checks failed on healthy machines
and passed again, by turns. Capacity was removed and
returned repeatedly, and automatic failover between zones (separate
locations in the region) took capacity out. Failover moves traffic away
from a zone that looks unhealthy. AWS turned it off to recover, and said
it would limit how much capacity failing checks may remove.

*How it shows:* machines the balancer calls unhealthy that answer when
reached directly, or that leave and return by turns.

### Every machine fails its check at once

A check that tests a shared dependency fails everywhere when the
dependency has trouble. A balancer that obeyed would send traffic nowhere.
So some ignore health when too few machines pass, which is called
**failing open**. AWS's balancers do it when every machine, in every zone
they serve, fails at the same time. Envoy does it below a **panic
threshold**, 50% healthy by default.

Slack's account of its January 2021 outage has both the cause and the
response. Some machines were marked unhealthy because they could not reach
systems they depended on. And its balancers' "panic mode" spread requests
across all machines while many were failing checks.

*How it shows:* most of the pool failing its check at the same moment.

### The pool shrinks under load

A probe has a
[time limit like any call](../decisions/timeouts-and-retries.md). The
Builders' Library article describes an overloaded server answering too
late. It is removed, its traffic lands on the rest, and they fail in turn:
a downward spiral. What to do under overload is a later page.

## Going deeper

**The balancer must not be the single point of failure.** The older answer
was a pair, one active and one idle. The paper on Maglev, Google's
connection balancer, lists the drawbacks: half the machines idle, and an
address that can carry no more than one machine can. Maglev, Facebook's
Katran and Cloudflare's Unimog run many identical balancers instead. A
router in front hashes each packet to one of them. The router may move a
connection from one balancer to another, so all of them map a connection the
same way, and make the same choice with no shared connection state.

**How far to trust the least loaded.** Google's book reports that for
large services choosing in the client, the least loaded policy did about
as poorly as round robin. Each client sees only its own requests. Google's
remedy has machines report their load in every response.

**Whether to rely on failing open.** AWS's balancers do it. The Builders'
Library article, also from Amazon, is wary: a flaky dependency can make
servers flap without ever crossing the threshold, and its teams have no
general proof that failing open triggers as expected under every kind of
partial failure. Amazon's teams tend to keep fast balancer checks
to what is local to the server.

## Check yourself

<details>
<summary>1. What does a balancer know when it chooses a machine, and why can it be wrong?</summary>

What its checks and counts last told it: which machines passed a probe,
and how many requests each had in progress. A probe tests one path, and
the picture is as old as the last check.

</details>

<details>
<summary>2. A service moves its callers to HTTP/2 behind a balancer that forwards connections. One machine is now far busier than the rest. What do you change?</summary>

The balancer chooses once per connection, and each long-lived connection
now carries all of a caller's requests to one machine. Balance requests:
add a request-level balancer, or have callers hold a connection to every
machine and choose per request.

</details>

<details>
<summary>3. Errors jump from 1% to 30%. The balancer sends to the machine with the fewest requests in progress, and one machine now receives most of the traffic. What happened?</summary>

That machine is failing fast. Its requests end at once, so it always has
the fewest in progress and attracts more. Its health check passes because
the process still answers.

</details>

## Read or watch next

- **Google, *Site Reliability Engineering*, chapter 20, "Load Balancing in
  the Datacenter"** (about 5,000 words, our estimate). Why round robin and
  least loaded disappoint, with lame duck. Read in full.
  [Read](https://sre.google/sre-book/load-balancing-datacenter/)
- **Amazon Builders' Library, "Implementing health checks"** (about 5,000
  words, our estimate). Kinds of check, and how a check turns a small
  fault into an outage. We read it as far as "Disks filling up".
  [Read](https://aws.amazon.com/builders-library/implementing-health-checks/)
- **Marc Brooker, "The power of two random choices"** (about 900 words).
  Old load data, herding, and two choices. Read in full.
  [Read](https://brooker.co.za/blog/2012/01/17/two-random.html)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen. Manuals are
as the sites served them in December 2026.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [ch. 19, Load Balancing at the Frontend](https://sre.google/sre-book/load-balancing-frontend/), 2016 (the online edition says 2017) | full text read | Two reasons for more than one machine; the shared address hiding upgrades and added machines; load balancing as the decision of which machine serves a request; the limits of balancing by DNS; every packet of a connection to one machine; the stack of name lookup and connection balancers |
| Same book, [ch. 20, Load Balancing in the Datacenter](https://sre.google/sre-book/load-balancing-datacenter/) | full text read; its figures not seen | A pool limited by its most loaded machine, and the 1,000 and 700 illustration; why round robin falls short, and up to 2 times; a slow machine piling up requests and getting less; sinkholing and counting errors as requests; lame duck; least loaded doing as poorly as round robin, each client seeing only its own requests, and machines reporting load |
| Eisenbud and others, [Maglev: A Fast and Reliable Software Network Load Balancer](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf), NSDI 2016, Google's own copy | partial read: the abstract, sections 1, 2.1, 2.2, 3.1, 3.4, 4.1.1 and 5.3, the openings of 3.2 and 5.1, and 3.3 through its second limitation (that part read by fact check 1); figures not seen | The stack of layers; the active and idle pair and its drawbacks; many balancers behind a router; the same hash on each |
| Shirokov and Dasineni, Facebook, [Open-sourcing Katran](https://engineering.fb.com/2018/05/22/open-source/open-sourcing-katran-a-scalable-network-load-balancer/), 2018 | full text read; figures not seen | The stack of layers; many balancers with one hash and no shared state |
| David Wragg, Cloudflare, [Unimog: Cloudflare's edge load balancer](https://blog.cloudflare.com/unimog-cloudflares-edge-load-balancer/), 2020 | partial read: the role of Unimog, long-lived connections, forwarding packets, the forwarding table, maintaining connections, the control loop and the overload paragraph; charts not seen | Many balancers behind a router that hashes packets |
| Michael Mitzenmacher, [The Power of Two Choices in Randomized Load Balancing](https://www.eecs.harvard.edu/~michaelm/postscripts/tpds2001.pdf), IEEE TPDS, 2001, the author's own copy | partial read: the abstract, section 1 with Theorem 1, sentences of section 2, the prose of section 4. Symbols were damaged in the text we extracted; fact check 1 confirmed the exponents on a rendered page 1. Tables 1 to 3 and Fig. 2 are images and were not seen. Proofs not read | 1 ÷ (1 − load) and the bound for two choices |
| Marc Brooker, [The power of two random choices](https://brooker.co.za/blog/2012/01/17/two-random.html), personal blog, 2012 | full text read; the chart not seen | Old load data and herding; the simulation of ten servers, simplistic in his words; best of all becoming the worst and best of two staying ahead; the costs of dedicated balancers |
| nginx, [Using nginx as HTTP load balancer](https://nginx.org/en/docs/http/load_balancing.html) | full text read | Hashing a client's address to keep it on one server |
| nginx, [Module ngx_http_upstream_module](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | partial read: the `upstream` description and the entries for `max_fails`, `fail_timeout`, `backup`, `drain`, `slow_start`, `hash`, `ip_hash`, `least_conn` and `random` | One failure and 10 seconds; the hash by key, its remapping and the consistent variant |
| F5 NGINX, [HTTP Health Checks](https://docs.nginx.com/nginx/admin-guide/load-balancer/http-health-check/), NGINX Plus admin guide | partial read: prerequisites, passive checks, slow start, and active checks through the interval, fails and passes paragraph | Passive checks in open-source nginx |
| HAProxy, [Configuration Manual](https://docs.haproxy.org/3.2/configuration.html), version 3.2.31 | partial read: under `balance`, five algorithms; under server options, `check`, `fall`, `inter`, `observe`, `rise`, `slowstart`. Nothing else of about 35,000 lines | The plain check confirming a connection; the shape of active check settings; the 2 second interval and 3 failures |
| Envoy, [Panic threshold](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/panic_threshold) | partial read: the first three paragraphs and the first sentences on priorities | The panic threshold and its 50% default |
| Envoy, [Outlier detection](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/outlier) and [Health checking](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/health_checking) | partial read: of the first, the introduction, the ejection algorithm and "Consecutive 5xx"; of the second, the opening and four short parts | Removal after a run of errors, for a growing time; the shape of active check settings |
| AWS, Elastic Load Balancing user guide, [How Elastic Load Balancing works](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html) | partial read: the opening, request routing, routing algorithm, the first paragraphs of HTTP connections, cross-zone defaults | The three jobs of a balancer |
| AWS, Application Load Balancer guide, [Health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html) and [target group attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html) | partial read: of the first, the opening, the fail-open paragraph and four rows of the settings table; of the second, deregistration delay, routing algorithm and the opening of slow start mode | The 30 s interval and 2 failures; the shape of active check settings; failing open; draining and its 300 s; later requests bypassing the algorithm |
| AWS, Network Load Balancer guide, [Health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-health-checks.html) | partial read: one sentence on resets and the fail-open paragraph | Failing open |
| Amazon Builders' Library, [Implementing health checks](https://aws.amazon.com/builders-library/implementing-health-checks/), 2019. The served page's byline gives only a first name, David | partial read: from the top through "Disks filling up"; "Zombies" and the conclusion not read | The blank error pages; a shared dependency failing every check; the late answer to a probe and the downward spiral; wariness about failing open; checks that test only what is local |
| "makdharma (Google)" as bylined, [gRPC Load Balancing](https://grpc.io/blog/grpc-load-balancing/), gRPC blog, 2017 | full text read, the closing table by fact check 1; pictures not seen | The request-level balancer ending the connection and choosing per request, by contents such as a cookie; the trade between the two kinds; the costs of a proxy and of choosing in the client; balancing requests as the cure |
| William Morgan, Buoyant, [gRPC Load Balancing on Kubernetes without Tears](https://kubernetes.io/blog/2018/11/07/grpc-load-balancing-on-kubernetes-without-tears/), Kubernetes blog, 2018. The post recommends one product, Linkerd | partial read: the opening, the two "why" sections and the first paragraph of the next; the product walkthrough not read | One choice per connection; HTTP/2; balancing requests as the cure |
| Laura Nolan, Slack, [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/), 2021 | partial read: from the 7am saturation paragraph to the recovery at about 9:15am; the root cause section and closing lessons not read closely | Instances marked unhealthy; panic mode |
| AWS, [Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/101925/), 2025 | partial read: the summary sentence on Network Load Balancer, the whole Network Load Balancer section and one sentence of the closing list; the other sections not read | The October 2025 incident |
| Kaya Winn, Netlify, [Load Balancer Service Degradation, March 25, 2021](https://www.netlify.com/blog/2021/04/02/load-balancer-service-degradation-march-25-2021/), 2021 | partial read: the opening summary, the first timeline paragraph, the cause section and the first two fixes | The March 2021 incident |

**Our own reasoning, not taken from a source:**

- The wording of the short version. Google's chapter 20 has clients deciding on
  "partial and/or stale" state. Saying it of health checks is ours.
- Grouping the places to choose into four, and the lines saying what each
  sees. The gRPC post compares the two balancers and the client; Google's
  book covers the name lookup. That the answering server can hardly tell how much traffic follows an answer is the book's point in our words.
- "By turn, by count, by chance or by key" as a grouping.
- The sentence that two random picks differ from request to request, so no
  machine draws the herd. Brooker shows the effect by simulation and says the best of two rejects
  herding more strongly. His post gives no mechanism (fact check 1 read it
  in full).
- The arithmetic with 1, 3 and 5 busy machines of 10, and its chart. It
  treats a machine as busy or not, and the picks as independent.
  Mitzenmacher's proof, and the intuition sketch in his survey with Richa
  and Sitaraman, were not read and may argue the same way.
- The sums 2 × 30 = 60 and 3 × 2 = 6, and the sum to 2.6. The formula is
  the paper's; "twice the one before plus 2" is our description of its
  exponents.
- That a verdict covers only what was tested and is as old as the last
  test, and that a request outlasting the drain is cut. AWS's
  documentation says a client gets an error if the machine closes the
  connection first.
- That a client tied to one machine sends it every request however busy
  it is. AWS says only that the algorithm is bypassed.
- Linking the Builders' Library anecdote to the half-working machine, and
  to Google's sinkholing. Each source describes its own case.
- "A check tests one path", and reading Slack's unhealthy machines as a
  shared dependency failing a check.
- The three pictures, the three "how it shows" lines, and the three self-check
  questions and answers.

We did not open Netflix's post on its edge balancer or Matt Klein's
overview of load balancing: both sites refuse automated readers, and
nothing here rests on them. No talk was watched or read. We have no
trustworthy source for the costs of sticky sessions or for a reconnect
storm, so the page states neither. The research notes for this page are
kept in the project repository.
