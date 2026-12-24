# Research notes: "How is traffic spread across machines?" (written sources)

Researcher pass over written sources for step 17 of the path (slug `load-balancing`, format
`building-block`). Talks and first-party incident reports are in `talks-and-incidents.md`. Date of
access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and its text
(converted with `w3m -dump` or `pdftotext`) was read directly, not through a summarising tool.
Where only the passages found by section heading or keyword were read, the level is `partial read`
and the passages are named. Images, diagrams and charts were not seen, so no value that lives only
inside a figure is cited. Web search was used only to find addresses. Nothing below is claimed as
read unless it was.

**Refusals and robots files.** The robots file of every host was read before fetching. Netflix's
technology blog is served by a platform whose robots file disallows named AI clients, so it was not
fetched (W27). The Envoy project blog is on the same platform and was not fetched (W28). GitHub's
robots file gives named AI clients a rule group that disallows some paths (raw, tree, commits) but
not a repository's front page, so only the front page of the Katran repository was read. Hosts
whose robots file is absent (a 404) or carries no rule against the path were fetched. No refusal
was worked around.

**Scope kept out.** Whether to use an API gateway and whether to use a CDN are later pages. Nothing
here argues either. Load shedding and retry budgets belong to the timeouts-and-retries page and are
touched only where they change how load spreads.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

Quotations are for the fact checker to match against the source. They are not for the page.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL (the copy read) | Tier | Access level | What was actually read |
|----|-------|-----------|------|---------------------|------|--------------|------------------------|
| W1 | *Site Reliability Engineering*, chapter 19, "Load Balancing at the Frontend" | Piotr Lewandowski, ed. Sarah Chavis (Google) | book 2016; page footer says "Copyright © 2017 Google, Inc." | https://sre.google/sre-book/load-balancing-frontend/ | 1 | full text read | Whole chapter body including footnotes. No figures in the text read. |
| W2 | *Site Reliability Engineering*, chapter 20, "Load Balancing in the Datacenter" | Alejandro Forero Cuervo, ed. Sarah Chavis (Google) | same | https://sre.google/sre-book/load-balancing-datacenter/ | 1 | full text read | Whole chapter body. Figures 20-1 to 20-6 not seen; numbers cited are those stated in the prose. |
| W3 | *Site Reliability Engineering*, chapter 22, "Addressing Cascading Failures" | Mike Ulrich (Google) | same | https://sre.google/sre-book/addressing-cascading-failures/ | 1 | partial read | Only the paragraphs that mention health checks and load balancing: "servers can appear unhealthy to the load balancing layer", and "Stop Health Check Failures/Deaths". Found by keyword. |
| W4 | Maglev: A Fast and Reliable Software Network Load Balancer | Eisenbud, Yi, Contavalli, Smith, Kononov, Mann-Hielscher, Cilingiroglu, Cheyney, Shang, Hosein (Google) | NSDI 2016 | https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf (Google's own copy; Google Research's publication page for the paper was also opened to confirm venue and pages 523 to 535) | 1 | partial read | Abstract; section 1; 2.1 and 2.2; 3.1; opening of 3.2; 3.3 as far as the first limitation of connection tracking (the rest of that passage was lost in the two-column extraction); 3.4 in full; 4.1.1; 5.1 first two paragraphs; 5.3. Figures not seen. |
| W5 | Open-sourcing Katran, a scalable network load balancer | Nikita Shirokov, Ranjeeth Dasineni (Facebook) | 2018-05-22 | https://engineering.fb.com/2018/05/22/open-source/open-sourcing-katran-a-scalable-network-load-balancer/ | 1 | full text read | Whole post body. Figures not seen. |
| W6 | Katran repository front page (README) | Facebook Incubator | as served 2026-12-24 | https://github.com/facebookincubator/katran | 1 | partial read | Only the README lines found by keyword: DSR-only mode, consistent selection across balancers without shared state, LRU connection table, "Modified Maglev hashing". Used to confirm W5, adds nothing new. |
| W7 | The Power of Two Choices in Randomized Load Balancing | Michael Mitzenmacher | IEEE TPDS vol. 12 no. 10, October 2001 | https://www.eecs.harvard.edu/~michaelm/postscripts/tpds2001.pdf (copy on the author's own Harvard page) | 1 | partial read | Abstract; section 1 including Theorem 1 and the rule-of-thumb paragraph; the fixed-point sentences in section 3; section 4 "Simulation results" prose. Mathematical symbols were damaged in extraction. Tables 1 to 3 and Fig. 2 are images and their values were not seen. Proofs not read. |
| W8 | The Power of Two Random Choices: A Survey of Techniques and Results | Mitzenmacher, Richa, Sitaraman | 2001 (handbook chapter; year from the file name, not printed in the passages read) | https://www.eecs.harvard.edu/~michaelm/postscripts/handbook2001.pdf (author's own page) | 1 | partial read | Section 1 opening (the balls-and-bins statement), 1.3, and section 2 as far as Theorem 1 and the start of the intuition sketch. Symbols partly damaged. |
| W9 | Using nginx as HTTP load balancer | nginx.org | as served 2026-12-24 | https://nginx.org/en/docs/http/load_balancing.html | 1 | full text read | Whole page. Configuration examples skimmed. |
| W10 | Module ngx_http_upstream_module | nginx.org | as served 2026-12-24 | https://nginx.org/en/docs/http/ngx_http_upstream_module.html | 1 | partial read | The `upstream` description; `max_fails`, `fail_timeout`, `backup`, `drain`, `slow_start`; `hash`, `ip_hash`, `least_conn`, `random`. |
| W11 | NGINX Plus admin guide, "HTTP Health Checks" | F5 NGINX | as served 2026-12-24 | https://docs.nginx.com/nginx/admin-guide/load-balancer/http-health-check/ (redirects to the same path on docs.f5.com) | 1 | partial read | Prerequisites, "Passive Health Checks", "Server Slow Start", "Active Health Checks" through the `interval`, `fails`, `passes` paragraph. The rest (match blocks, mandatory checks) only skimmed by keyword. |
| W12 | HAProxy Configuration Manual, version 3.2.31 | HAProxy | as served 2026-12-24 | https://docs.haproxy.org/3.2/configuration.html | 1 | partial read | Under `balance`: `roundrobin`, `static-rr`, `leastconn`, `source`, `random`. Under server options: `check`, `fall`, `inter`, `observe`, `rise`, `slowstart`. The manual is about 35,000 lines; nothing else was read. |
| W13 | Envoy docs, "Supported load balancers" | Envoy Project Authors | page title says "envoy 1.41.0-dev" | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancers | 1 | full text read | Whole page body. |
| W14 | Envoy docs, "Panic threshold" | same | same | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/panic_threshold | 1 | partial read | First three paragraphs and the first sentences on priorities. The worked priority tables not read. |
| W15 | Envoy docs, "Outlier detection" | same | same | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/outlier | 1 | partial read | Introduction, the ejection algorithm and its note, "Consecutive 5xx". Success-rate and failure-percentage detectors not read. |
| W16 | Envoy docs, "Zone aware routing" | same | same | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/zone_aware | 1 | full text read | Whole page body (short). |
| W17 | Envoy docs, "Health checking" | same | same | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/health_checking | 1 | partial read | Opening, "New hosts", "Health check identity", "Degraded health" first sentences, first modes of the health checking filter. |
| W18 | Elastic Load Balancing user guide, "How Elastic Load Balancing works" | AWS | as served 2026-12-24 | https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html | 1 | partial read | Opening; "Request routing"; "Routing algorithm"; "HTTP connections" first paragraphs; the cross-zone defaults. Diagrams not seen. |
| W19 | Application Load Balancers: "What is an Application Load Balancer?", "Health checks for target groups", "Edit target group attributes" | AWS | as served 2026-12-24 | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html, .../application/target-group-health-checks.html, .../application/edit-target-group-attributes.html | 1 | partial read | Introduction: the layer sentence only. Health checks: opening, the fail-open paragraph, the settings table rows for timeout, interval and thresholds. Attributes: "Deregistration delay", "Routing algorithm" (round robin, least outstanding requests, weighted random), "Slow start mode" opening. |
| W20 | Network Load Balancers: "What is a Network Load Balancer?", "Health checks for target groups" | AWS | as served 2026-12-24 | https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html, .../network/target-group-health-checks.html | 1 | partial read | Introduction: the layer paragraph. Health checks: the reset-on-unhealthy sentence and the fail-open paragraph. |
| W21 | Implementing health checks (Amazon Builders' Library) | David Yanacek (AWS) | published 2019-12-05 | https://aws.amazon.com/builders-library/implementing-health-checks/ (redirects to builder.aws.com/content/.../implementing-health-checks) | 1 | partial read | From the top through "Disks filling up" in "Real things that have gone wrong". Not read: "Zombies" and the conclusion. The byline on the served page shows only "David"; the surname is from memory. |
| W22 | Unimog: Cloudflare's edge load balancer | David Wragg (Cloudflare) | 2020-09-09 | https://blog.cloudflare.com/unimog-cloudflares-edge-load-balancer/ | 1 | partial read | The role of Unimog; the chart paragraph; long-lived connections; "Forwarding packets" (ECMP); the forwarding table and bucket scheme; "Maintaining established connections" (first and second hop); the conductor control loop and the overload oscillation paragraph. Not read: XDP detail, UDP support, the rest. Charts not seen. |
| W23 | GLB: GitHub's open source load balancer | Theo Julienne (GitHub) | 2018-08-08 | https://github.blog/engineering/infrastructure/glb-director-open-source-load-balancer/ (served from blog.github.com after redirect) | 1 | partial read | Introduction; "Scaling an IP using ECMP" tail; "Split director/proxy load balancer design"; "Removing all state from the director tier"; "Healthchecking of proxies for auto-failover". Not read: rendezvous hashing detail, DPDK, test sections. |
| W24 | gRPC Load Balancing | "makdharma (Google)" as bylined | 2017-06-15 | https://grpc.io/blog/grpc-load-balancing/ | 1 | partial read | From the top through "Lookaside Load Balancing". The recommendations table at the end not read. Pictures not seen. |
| W25 | gRPC Load Balancing on Kubernetes without Tears | William Morgan (Buoyant) | 2018-11-07 | https://kubernetes.io/blog/2018/11/07/grpc-load-balancing-on-kubernetes-without-tears/ | 1 (published on the Kubernetes project blog; author's employer sells a product named in the post) | partial read | Opening, "Why does gRPC need special load balancing?", "Why doesn't this affect HTTP/1.1?", first paragraph of "So how do we load balance gRPC?". The Linkerd walkthrough not read. |
| W26 | The power of two random choices | Marc Brooker (personal blog; AWS engineer) | 2012-01-17 (date from the address) | https://brooker.co.za/blog/2012/01/17/two-random.html | 2 | full text read | Whole post. The chart was not seen; the crossover values cited are those stated in the prose. Site has no robots file. |
| W27 | Netflix Edge Load Balancing (the post on least loaded and choice-of-two) | Netflix | 2018, from memory | netflixtechblog.com | 1 | could not access | Not fetched. The site's robots file disallows named AI clients (it lists several, with `Disallow: /`). Supports no claim. |
| W28 | Introduction to modern network load balancing and proxying | Matt Klein | 2017, from memory | Envoy project blog, same hosting platform as W27 | 2 | could not access | Not fetched, same robots refusal. Supports no claim. |
| W29 | *Designing Data-Intensive Applications*; *System Design Interview* and similar paid books | Kleppmann; Xu | n/a | n/a | 2 | model memory | Nothing opened. Supports no claim. |

Opened and read (full or partial): 26 rows across 14 distinct publishers. Could not access: 2. Model memory: 1.

---

## 2. Findings

### 2.1 What it is and why (for "The short version" and "In plain words")

- Google gives two separate reasons for more than one machine: capacity, and avoiding a single point
  of failure. Even an imagined machine big enough for all traffic would not be used alone. W1
  `[verified: read in source]`. Check quote: "we still wouldn't employ a strategy that relied upon a
  single point of failure".
- Load balancing is the decision of which machine serves a given request. W1 `[verified: read in
  source]`. Check quote: "Traffic load balancing is how we decide which of the many, many machines in
  our datacenters will serve a particular request."
- A shared address hides the machines behind it, which is what allows upgrades and added machines
  without the user noticing. W1 `[verified: read in source]`. Check quote: "we can schedule upgrades
  or add more machines to the pool without the user knowing."
- "Best" spreading depends on the traffic. Google contrasts a search request (wants lowest latency,
  so nearest datacentre) with a video upload (wants throughput, so a less used link). Inside one
  datacentre the goal narrows to using resources well and protecting single servers from overload.
  W1 `[verified: read in source]`.
- What uneven spreading costs: a datacentre can only take traffic until its most loaded task is
  full, so the idle capacity of every other task is wasted. The chapter's illustration is reserving
  1,000 CPUs and being able to use about 700. W2 `[verified: read in source]`. Check quote: "you may
  be reserving 1,000 CPUs ... but be unable to actually use more than, say, 700 CPUs." (That figure
  is an illustration in the text, introduced with "say", not a measurement.)
- The smallest services at Google typically run at least three backend processes, because with
  fewer, losing one machine loses half or more of capacity. W2 `[verified: read in source]`.
- AWS states the three jobs in one paragraph: accept traffic, route to registered targets, monitor
  their health and route only to healthy ones. W18 `[verified: read in source]`.

### 2.2 Where the spreading can happen (for "How it works")

**At the name lookup (DNS).**

- Simplest form: return several address records and let the client pick. Google's listed problems:
  little control over what clients do; the client cannot tell which address is closest; a recursive
  resolver sits between users and the authoritative server, so the server sees the resolver's
  address and not the user's, and one reply may reach one user or many thousands; resolvers cache
  replies for the record's TTL, which bounds how fast a change takes effect; and a reply has limited
  room for addresses. W1 `[verified: read in source]`.
- Footnote in W1: not all resolvers respect the TTL. `[verified: read in source]`.
- Google's conclusion: DNS is still the simplest way to balance before a connection starts, and is
  not enough on its own. W1 `[verified: read in source]`. Check quote: "load balancing with DNS on
  its own is not sufficient."
- AWS's load balancers are themselves reached through DNS: the name resolves to the addresses of
  the balancer's nodes, and the record's TTL is 60 seconds so addresses can be remapped as the
  balancer scales. W18 `[verified: read in source]`. Check quote: "The DNS entry also specifies the
  time-to-live (TTL) of 60 seconds."

**At the transport layer (connections or packets, "layer 4").**

- A network load balancer receives packets for a shared address (a virtual IP, VIP) and forwards
  each to one of the machines behind it. It must send every packet of one connection to the same
  machine. W1, W4, W5 `[verified: read in source]`.
- Two ways to keep a connection on one machine: remember every connection in a table, or compute
  the machine from a hash of the packet's connection identifiers. `hash mod N` needs no memory, but
  when N changes almost every connection maps elsewhere and is reset. Consistent hashing keeps the
  mapping mostly stable when the pool changes. W1 `[verified: read in source]`. Check quote: "Almost
  every packet suddenly maps to a different backend!"
- Maglev does both: a consistent hash chooses the backend, and a per-machine connection table
  remembers the choice. The table alone is not enough because the router in front may send a
  connection's later packets to a different Maglev machine, which has no entry for it. W4 `[verified:
  read in source]` for the two-part strategy and for "it assumes all packets with the same 5-tuple
  are always sent to the same Maglev machine"; the sentence after that was not recovered from the
  extraction.
- An AWS Network Load Balancer picks a target with a flow hash over protocol, source address and
  port, destination address and port, and TCP sequence number, and keeps each TCP connection on one
  target for its life. W18 `[verified: read in source]`.
- How the packet reaches the chosen machine. Three options in W1: rewrite addresses (needs a table
  entry per connection); rewrite only the link-layer address so the backend can reply straight to
  the user (direct server return, needs all machines on one link-layer network); or wrap the packet
  in another packet (encapsulation), which removes that restriction and costs 24 bytes of overhead
  for IPv4 with GRE. `[verified: read in source]`.
- Direct server return matters because requests are small and replies large: only inbound packets
  cross the balancer. W1, W4, W5 `[verified: read in source]`. Katran works only in this mode (W5,
  W6).
- A layer 4 balancer does not serve requests; it sits in front of the proxies that do. W5 and W23
  both say so. Check quote (W23): "GLB Director does not replace services like haproxy and nginx,
  but rather is a layer in front of these services".

**At the application layer (requests, "layer 7").**

- The balancer terminates the client's connection, parses the protocol, and can choose a backend
  per request, using request contents such as a cookie. It opens its own connections to backends.
  W24 `[verified: read in source]`. Check quote: "The LB can inspect each request and assign a
  backend based on the request contents."
- W24's trade: transport-level balancing does little work per byte, adds less latency and is
  cheaper; application-level balancing can spread individual requests and route on content.
  `[verified: read in source]`.
- AWS: an Application Load Balancer evaluates listener rules, then picks a target with the target
  group's routing algorithm; it reuses backend connections for requests from many clients
  ("connection multiplexing"). W18, W19 `[verified: read in source]`.

**In the client.**

- The client knows the backend list and picks one per request, with no extra hop. W24's stated
  costs: a more complex client that must track server health and load, an implementation per
  language, and the client must be trusted. Its stated costs of a proxy: it is in the data path,
  adds latency, and its throughput may limit scale. `[verified: read in source]`.
- A middle form, "lookaside": the client asks a separate balancer service which server to use, then
  calls the server directly. W24 `[verified: read in source]`.
- Google's datacentre chapter (W2) is entirely about client-side balancing: client tasks hold
  long-lived connections to a subset of backends and choose among them per request. `[verified: read
  in source]`.
- With many clients and many backends, each client connects to a subset (typically 20 to 100
  backends at Google). Choosing subsets at random spreads connections badly; W2 gives a computed
  example and a deterministic scheme that fixes it. `[verified: read in source]`. See Numbers.

**Layers stack.** Google and Facebook both describe DNS, then routers spreading packets over
balancer machines (ECMP), then the layer 4 balancer, then proxies. W1, W4, W5 `[verified: read in
source]`.

### 2.3 How a machine is chosen (for "How it works")

**Round robin.** Each backend in turn. Default in nginx (weighted), in AWS Application Load
Balancer target groups, and described by HAProxy as fairest when processing time is evenly
distributed. W9, W10, W12, W19 `[verified: read in source]`.

- Why it falls short, from W2: clients send at different rates; requests differ in cost (the most
  expensive can use 1000 times or more the CPU of the cheapest); machines differ; and unpredictable
  factors such as noisy neighbours and restarts. Google reports a spread of up to 2x in CPU between
  the least and most loaded task under round robin. `[verified: read in source]`. Check quote:
  "Round Robin can result in a spread of up to 2x in CPU consumption from the least to the most
  loaded task."
- W2 also says round robin performs "significantly better than just selecting backend tasks
  randomly". Envoy's docs say the opposite holds in one case: random "generally performs better
  than round robin if no health checking policy is configured", because it avoids bias toward the
  host that follows a failed one. W13 `[verified: read in source]`. See Disagreements.

**Least connections, or least outstanding requests.** Send to the backend with the fewest
requests in progress.

- nginx: suited to requests that take differing times to finish. HAProxy: recommended for very long
  sessions, "not very well suited" to short ones such as HTTP. AWS: least outstanding requests for
  requests that vary in complexity or targets that vary in capability. W9, W12, W19 `[verified: read
  in source]`.
- Its trap (W2): a broken backend that fails requests quickly has few requests in progress, so it
  looks idle and attracts more traffic. Google's name for this is sinkholing; its fix is to count
  recent errors as if they were active requests. `[verified: read in source]`. Check quote: "clients
  might start sending a very large amount of traffic to the unhealthy task".
- Two limits (W2): the count of active requests is a poor proxy for capacity when requests mostly
  wait on the network, and each client sees only its own requests to a backend. Google reports that
  large services on this policy saw the most loaded backend use twice the CPU of the least loaded,
  about as poor as round robin. `[verified: read in source]`.
- Google's improvement (W2): backends report their own utilisation, query rate and error rate in
  each response, and clients weight their choices by it ("Weighted Round Robin"). The chapter says
  the spread "decreased drastically"; the size of the change is only in a figure not seen. Envoy
  ships the same idea as "client-side weighted round robin" (W13). `[verified: read in source]`.

**Random.** Pick any backend. Needs no state. HAProxy says it suits large or fast-changing farms
because it avoids the "hammering effect" round robin or least connections can cause when a server
is added. W12 `[verified: read in source]`.

**The better of two random choices.** Pick two backends at random, send to the less loaded.

- The mathematical result (W8): throw n balls into n bins at random and the fullest bin holds about
  log n / log log n balls. If each ball instead goes to the less full of two random bins, the
  fullest holds about log log n / log 2. More choices beyond two improve this only by a constant
  factor. `[verified: read in source]`. Check quote: "having just two random choices ... yields a
  large reduction in the maximum load over having one choice".
- The queueing result (W7): in a model with random arrivals and service times, two choices give an
  exponential improvement in the expected time a customer spends in the system over one choice, and
  three choices are only a constant factor better than two. `[verified: read in source]`. Check
  quote: "Having d = 2 choices leads to exponential improvements in the expected time a customer
  spends in the system over d = 1".
- Why, in the paper's terms: with one choice the fraction of queues with at least i customers falls
  geometrically in i; with two it falls doubly exponentially. W7 `[verified: read in source]`. Check
  quote: "for d ≥ 2 the tails s_i decrease doubly exponentially at the fixed point while for d = 1
  the tails decrease only geometrically". An intuition for the page: a queue becomes the k-th
  longest only if both sampled queues were already long, and the chance of two long samples is the
  square of the chance of one. `[derived]` from that statement; the paper's own proof was not read.
- Mitzenmacher's own design rule (W7): systems with two choices "can perform almost as well as a
  perfect load balancing system with global load knowledge". `[verified: read in source]`.
- The theory holds in the limit of many servers; the paper says simulations show large gains "even
  in small systems", and that predictions match simulations of 100 queues within a few percent up
  to 95 percent load. W7 `[verified: read in source]`.
- The practical reason it beats "pick the least loaded of all": load information is always a little
  stale, and when every chooser sees the same stale minimum they all send to it at once. Brooker
  (W26) calls this herd behaviour and shows by simulation that best-of-all becomes the worst policy
  as the data ages, while best-of-two stays ahead over a wide range. `[verified: read in source]`.
  Check quote: "requests will herd toward a previously quiet host for much longer than it takes to
  make that host very busy indeed."
- Products: Envoy's least-request balancer picks 2 random hosts by default and cites Mitzenmacher,
  noting resistance to herding. nginx has `random two` (default comparison: least connections).
  HAProxy has `random(<draws>)`. W13, W10, W12 `[verified: read in source]`. Check quote (W13): "P2C
  selection is particularly useful for load balancer implementations due to its resistance to
  herding behavior."

**Hashing a key.** The same key reaches the same machine.

- Uses: keep a connection's packets together (layer 4, above); keep a client on one server (nginx
  `ip_hash`, HAProxy `source`); raise cache hit rates by sending the same item to the same cache
  server (nginx `hash ... consistent`). W9, W10, W12 `[verified: read in source]`.
- Plain hashing remaps most keys when a server is added or removed; consistent hashing remaps few.
  nginx says so of its own two modes; HAProxy says of `source` that when the server count changes
  "many clients will be directed to a different server". W10, W12 `[verified: read in source]`.
- Envoy on its ring hash: with the ring well partitioned, adding or removing one host of N affects
  only 1/N of requests. W13 `[verified: read in source]`.
- Consistent hashing trades evenness against stability. Maglev's hash fills a lookup table by
  letting backends take turns claiming preferred slots, so each backend gets an almost equal share;
  the authors chose evenness over minimal disruption because uneven load forces overprovisioning.
  W4 `[verified: read in source]`. Envoy's docs agree on the direction of the trade: Maglev is faster
  to build and look up than ring hash but about twice as many keys move when hosts change. W13
  `[verified: read in source]`.
- Hashing ignores load. Cloudflare's Unimog keeps hashing but lets a control loop change how many
  table buckets point at each server, using measured CPU. W22 `[verified: read in source]`.
- nginx notes that slow start and backup servers cannot be combined with its hash, `ip_hash` and
  random methods. W10 `[verified: read in source]`.

**Weights.** nginx, HAProxy, Envoy, Maglev and Katran all let a backend take a larger share.
Katran's post gives the reason: newer hardware can be absorbed by setting weights. W5, W10, W12,
W13 `[verified: read in source]`.

### 2.4 How the balancer knows a machine is alive (for "How it works")

**Active checks.** The balancer sends its own probe on a timer.

- Parameters are the same shape everywhere: an interval, a timeout, a count of consecutive failures
  before removal and a count of consecutive successes before return. Defaults are in Numbers. W11,
  W12, W17, W19 `[verified: read in source]`.
- The probe can be shallow or deep. HAProxy's plain `check` only confirms that a connection can be
  established; an application-level check exchanges a request. W12 `[verified: read in source]`.
- The Builders' Library sorts checks into four kinds: liveness (port open, basic 200 response),
  local (things on this server only, such as its disk and its own processes), dependency (can it
  reach the systems it calls), and anomaly detection (is this server behaving unlike its peers).
  W21 `[verified: read in source]`.
- Without any check configured, both HAProxy and Envoy treat every server as available. W12, W13
  `[verified: read in source]`.

**Passive checks.** The balancer watches real traffic.

- nginx open source: after `max_fails` failed attempts within `fail_timeout`, the server is avoided
  for `fail_timeout`, then tried again. Active checks are in the commercial product only. W9, W10,
  W11 `[verified: read in source]`.
- Envoy calls it outlier detection: a host that returns a run of errors, or whose success rate
  stands out from its peers, is ejected for a time that grows with each repeat ejection, then
  returned automatically. A cap, `max_ejection_percent`, stops it ejecting too many hosts. W15
  `[verified: read in source]`.
- HAProxy's `observe` does the same from layer 4 or layer 7 results and is off by default. W12
  `[verified: read in source]`.
- Envoy recommends using both kinds together. W15 `[verified: read in source]`.

**Why a health check can lie.**

- It can pass on a broken machine. The Builders' Library anecdote: a bug made some web servers
  return blank error pages on every request; the existing check confirmed the process was running
  and responding "but not deep enough to ensure it was responding correctly". The broken servers
  were faster than healthy ones and the balancer of the time favoured fast servers, so they drew
  extra traffic. W21 `[verified: read in source]`. This is the half-working machine of step 11.
- It can pass on the wrong machine: a host goes away and another service comes up on the same
  address. Envoy can verify a service name in the check's reply for this reason. W17 `[verified:
  read in source]`.
- It can fail on a working machine. A deep check that tests a shared dependency fails on every
  server at once when the dependency has trouble, though each server could still do useful work.
  W21 `[verified: read in source]`. Check quote: "trouble arises when the health check fails for a
  non-critical reason and when that failure is correlated across servers."
- It can fail because the machine is busy, not broken. Under overload the server answers the probe
  too slowly; the probe has a timeout like any call. W21 `[verified: read in source]`. Check quote:
  "It's that servers don't respond to the load balancer ping request in time."
- Active and passive checks can disagree, and Envoy warns of one consequence: if an active check
  that does not exercise real traffic passes while traffic is failing, the host is returned to
  service too early. W15 `[verified: read in source]`.
- Two questions are easily confused (W3): "is this binary responding at all?" (for the scheduler
  that restarts processes) and "is this binary able to respond to this class of requests right
  now?" (for the balancer). `[verified: read in source]`.
- Amazon's stated practice (W21): fast-acting balancer checks test only what is local to the
  server; deeper dependency checks are handled by slower central systems with thresholds and rate
  limits. `[verified: read in source]`.

### 2.5 What state makes this harder (for "How it works" and "What it costs")

**Long-lived connections.**

- A connection-level balancer decides once per connection. HTTP/2 carries many requests at once on
  one long-lived connection, so every request on it goes to the same backend and connection-level
  balancing stops helping. W25 `[verified: read in source]`. Check quote: "Once the connection is
  established, there's no more balancing to be done."
- Why HTTP/1.1 mostly escapes this: one request at a time per connection forces clients to open
  several connections, and connections are closed after a while, so requests cycle across
  connections. W25 `[verified: read in source]`.
- The fix is to balance requests, not connections: something that understands the protocol holds a
  connection to each backend and spreads requests over them, either a layer 7 proxy or the client
  itself. W24, W25 `[verified: read in source]`.
- AWS notes a related effect for WebSockets: the target is chosen once, then all messages use that
  connection. W19 `[verified: read in source]`.
- Long-lived connections also make any change to the pool visible. Cloudflare says some of its
  connections stay up for hours or days and that Unimog is built to keep them. W22 `[verified: read
  in source]`.
- Google's clients keep connections open for the life of the client because opening one per
  request costs too much; that is what makes subsetting necessary. W2 `[verified: read in source]`.

**Sticky sessions.**

- Tying a client to one server is done by hashing its address (nginx `ip_hash`, HAProxy `source`)
  or by a cookie the layer 7 balancer reads. W9, W12, W24 `[verified: read in source]`.
- Once a client is stuck, the balancing algorithm no longer applies to its later requests. AWS says
  so directly. W19 `[verified: read in source]`. Check quote: "Future requests from the same client
  will be forwarded to the same target, bypassing the selected routing algorithm."
- Address hashing is only best-effort: HAProxy's wording is that the same client reaches the same
  server "as long as no server goes down or up". W12 `[verified: read in source]`.
- AWS's weighted random algorithm cannot be combined with sticky sessions. W19 `[verified: read in
  source]`.
- That stickiness concentrates load from heavy clients, and loses session state when the server
  dies, is `[unverified: memory]`; no source read states it in those words.

**Draining before removal.**

- Google's "lame duck" state: the backend still listens and finishes work in progress but tells
  clients to send new requests elsewhere. Sequence in W2: the scheduler signals the task; the task
  enters lame duck; requests in progress run to completion; after a configured interval the task
  exits or is killed. `[verified: read in source]`.
- AWS's name is deregistration delay: the balancer stops sending new requests to the target and
  waits (300 seconds by default) for requests in flight; the target's state is "draining". If the
  target closes the connection first, the client gets a 500-level error. W19 `[verified: read in
  source]`.
- nginx has a `drain` parameter: only requests already bound to the server still go to it. W10
  `[verified: read in source]`.
- At layer 4 with stateless hashing, draining needs a trick, because changing the table breaks
  connections that hashed to the changed entries. Unimog and GLB both keep a second server per
  table entry: a packet that arrives at the new server without a matching connection is forwarded
  on to the previous one. W22, W23 `[verified: read in source]`. Check quote (W23): "this gives
  packets a 'second chance' at arriving at the expected server that holds their state."
- The mirror image when adding a machine is slow start: ramp a new or recovered server's share up
  over a set time so it is not flooded while cold. nginx (commercial), HAProxy and AWS all have it.
  W2 explains why: a restarted task "often requires significantly more resources for a few
  minutes". W2, W10, W11, W12, W19 `[verified: read in source]`.

### 2.6 What it costs (for "What it costs")

- A proxy balancer is in the data path: an extra hop, added latency, and a throughput ceiling. W24
  `[verified: read in source]`. Brooker's list for dedicated balancers: "cost, latency, complexity,
  and may introduce a single point of failure". W26 `[verified: read in source]`.
- Client-side balancing removes the hop and moves the complexity into every client, once per
  language. W24 `[verified: read in source]`.
- Health checks cost resources on both ends, per connection; at Google's scale this is one reason
  for subsetting. W2 `[verified: read in source]`.
- Imperfect spreading is paid for in spare capacity: the whole pool must be sized for its most
  loaded member. W2 (if subsetting overloads one backend by 10%, the whole set must be
  overprovisioned by 10%) and W4 (the "overprovision factor"). `[verified: read in source]`.
- Encapsulation adds bytes to every packet and can force fragmentation. W1 `[verified: read in
  source]`. Katran cannot forward fragmented packets at all. W5 `[verified: read in source]`.

### 2.7 How it fails (for "How it fails"; incidents are in the talks file)

**The balancer as a single point of failure.**

- The older answer was a pair, one active and one passive. Google ran Maglev that way at first and
  lists the drawbacks: half the machines idle, no service address could grow past one machine's
  capacity, and coordination between the pair was complex. W4 `[verified: read in source]`.
- The current answer is many identical balancer machines, with the router in front spreading
  packets across them by ECMP (the router hashes each packet to one of several equal-cost next
  hops). Each balancer announces the service address to the router and withdraws it when its own
  health check fails. W4, W5, W22, W23 `[verified: read in source]`.
- This works only if any balancer makes the same choice for the same connection, since the router
  may move a connection between balancers when the set changes. Hence the consistent hash shared by
  all of them, with no state exchanged. W4, W5, W22 `[verified: read in source]`. Check quote (W5):
  "This removes the need for any state synchronization across multiple L4LBs."
- Why not let the router's ECMP spread straight to servers: a change in the server set rehashes and
  breaks connections, routers cap the group size, and there is no way to adjust shares by load.
  W22, W23 `[verified: read in source]`.
- In a cloud, the provider runs several balancer nodes per zone behind one DNS name. W18 `[verified:
  read in source]`.

**All machines marked unhealthy at once.**

- If a check fails everywhere for a shared reason, a balancer that obeys it sends traffic nowhere.
  The defence is to fail open: when all, or too many, backends look unhealthy, ignore health and
  spread across all of them. AWS Application and Network Load Balancers do this when every target
  fails. W19, W20, W21 `[verified: read in source]`. Check quote (W19): "if all targets fail health
  checks at the same time in all enabled Availability Zones, the load balancer fails open."
- Envoy generalises it as the panic threshold, 50% by default: below that share of available
  hosts, it disregards health status. It can be set to send to all hosts or to none. W14 `[verified:
  read in source]`. Check quote: "The panic threshold is used to avoid a situation in which host
  failures cascade throughout the cluster as load increases."
- Amazon's caution about relying on it: a slow or flaky dependency makes servers flap in and out
  without ever crossing the fail-open threshold, and they say they have no general proof that fail
  open triggers as expected under every kind of partial failure. W21 `[verified: read in source]`.
- Outlier ejection has its own cap for the same reason. W15 `[verified: read in source]`.

**The shrinking pool.**

- Under overload, removing a slow machine pushes its traffic onto the rest, which then also fail
  their checks. W21 calls it a downward spiral; W3 describes the same snowball and adds that
  policies avoiding servers that served errors make it worse. `[verified: read in source]`. Check
  quote (W21): "Taking servers out of service during an overload can cause a downward spiral."
- Amazon's defences in W21: keep capacity aside so health checks are answered on time (extra worker
  threads beyond the proxy's connection limit; a server-side limit on concurrent requests that
  always admits the health check); compute deep checks in a background thread and have the probe
  read a flag. `[verified: read in source]`.
- Cloudflare observed the oscillating form: in an overloaded datacentre, degraded servers stopped
  getting new connections, which degraded the others while the first group recovered, and the state
  persisted after demand fell. W22 `[verified: read in source]`. Details in the talks file.

**A slow machine attracting or shedding load.**

- Attracting: a machine that fails fast looks least loaded to a least-requests policy and to any
  latency-favouring policy. Named sinkholing by Google (W2) and a black hole by Amazon (W21).
  Defences read: count recent errors as active requests (W2); slow failed responses down to the
  average latency of successes (W21); passive ejection on errors (W15). `[verified: read in source]`.
- Shedding: a machine that is slow but not failing accumulates requests in progress, so a
  least-requests policy steers away from it, which is the intended effect. W2 `[verified: read in
  source]`. With round robin it keeps receiving its full share regardless. `[derived]` from the
  definition of round robin.
- Google's first attempt at this, a fixed cap of 100 active requests per client per backend, both
  missed overloads below the cap and, in some cases, cut off every backend. W2 `[verified: read in
  source]`. Check quote: "this default limit has backfired, causing all backend tasks to become
  unreachable".
- A new or restarted machine with zero requests in progress attracts a burst under least-requests;
  slow start is the stated remedy, and AWS does not allow slow start together with least
  outstanding requests. W11, W19 `[verified: read in source]` for both facts; the causal link between
  them is `[derived]`.

**Retries and uneven load.**

- nginx passes a failed request to the next server by default and keeps trying until the working
  servers are exhausted. W10 `[verified: read in source]`. So one bad backend's traffic lands on its
  neighbours as extra load. `[derived]`.
- Envoy notes that random selection avoids bias toward the host that comes after a failed host in
  round-robin order. W13 `[verified: read in source]`.
- A closed HTTP/2 or HTTP/3 connection resets every request on it, and by default each reset
  counts as a separate error against the host. W15 `[verified: read in source]`.
- A thundering reconnect (many clients reconnecting at once when a machine or balancer goes away)
  was not found described in any written source read here. See the talks file and "Could not
  source".

**Stale or herded load data.** Covered under best-of-two above (W26).

### 2.8 Going deeper (for "Going deeper")

- Subsetting. W2's deterministic subsetting gives each backend the same number of client
  connections where random subsetting does not. `[verified: read in source]`.
- Zone-aware routing: prefer backends in the caller's own zone while keeping requests per backend
  roughly equal; Envoy turns it off in panic mode. W16 `[verified: read in source]`. AWS's
  equivalent switch is cross-zone balancing, on for Application Load Balancers and off by default
  for Network Load Balancers. W18 `[verified: read in source]`.
- Balancing on reported load is a feedback loop and can oscillate. Cloudflare says so of Unimog.
  W22 `[verified: read in source]`. Check quote: "This can lead to behaviours of the overall system
  that are hard to anticipate or test for."
- Which consistent hash: ring (ketama), rendezvous, Maglev. W4, W13, W23 `[verified: read in
  source]`.
- Kernel bypass and in-kernel packet programs (XDP) are how software layer 4 balancers reach
  hardware-like packet rates. W4, W5, W22 `[verified: read in source]`. Likely too deep for the page.

---

## 3. Numbers

Every number below was read in the source text on 2026-12-24. Conditions are given as the source
gives them.

| Number | What it measures | Source, date | Conditions |
|--------|------------------|--------------|------------|
| Up to 2x | Spread in CPU use between least and most loaded task under round robin | W2, book 2016 | Google's experience across services; "actual numbers depend on many factors". Not one experiment. |
| 2x | Most loaded backend's CPU against least loaded under least-loaded round robin | W2, 2016 | "large services", Google's experience. |
| 1000x or more | CPU used by the most expensive requests against the cheapest | W2, 2016 | "many services in Google". |
| 15 ms average, up to 10 s | CPU per query for one Java backend | W2, 2016 | One named example. |
| Up to 20% | Performance difference caused by other processes on the same machine | W2, 2016 | "We've seen differences ... of up to 20%". |
| 100 | Default per-client limit of active requests to one backend before it is treated as unhealthy | W2, 2016 | Google's RPC system; described as a simple approach with known failures. |
| 10 s to 150 s | Rule of thumb for the lame duck (drain) interval | W2, 2016 | "depending on client complexity". |
| 20 to 100 | Typical subset size (backends per client) | W2, 2016 | Google. |
| 3; 100 to 1,000; more than 10,000 | Backend processes per service: smallest, typical, largest | W2, 2016 | Google datacentres. |
| 63% and 121% of average (57 and 109 connections against 90) | Least and most loaded backend under random subsetting | W2, 2016 | Calculated, not measured: 300 clients, 300 backends, subset of 30%. Text says the result varies run to run. |
| 50% and 150% of average (15 and 45 connections) | Same, subset of 10% | W2, 2016 | Calculated: 300 clients, 300 backends, 30 backends each. |
| 24 bytes | Overhead of IPv4 plus GRE encapsulation | W1, 2016 | Stated as exact. |
| 512 bytes | Size limit of a DNS reply cited as bounding the number of addresses | W1, 2016 | Cites RFC 1035. The chapter does not discuss later extensions. |
| "many millions of requests every second" | Google's request rate | W1, 2016 | No figure given. |
| Since 2008 | How long Maglev had served Google's traffic | W4, 2016 | |
| 65537 | Maglev's default lookup table size | W4, 2016; Envoy uses the same fixed size (W13) | Chosen because concurrent backend failures are expected to be rare. |
| More than 100 times the backend count | Table size chosen so shares differ by at most 1% | W4, 2016 | Design rule. |
| 6% to 7% | Coefficient of variation of load across endpoints "most of the time" | W4, 2016 | 458 endpoints in one European cluster, connections per second in 5-minute buckets, one typical day. |
| Less than 1.2, over 60% of the time | Overprovision factor (maximum endpoint load over average) | W4, 2016 | Same data. Higher off-peak. |
| 29.7% and 49.5% | Overprovisioning needed by Karger and rendezvous hashing | W4, 2016 | Experiment: 1000 backends, table size 65537. |
| 10.3% and 12.3% | Same, table size 655373 | W4, 2016 | Same experiment. The setup sentence prints the larger size as "6553733"; the results sentences and a figure caption print "655373". |
| 1.8 ms to 22.9 ms | Time to generate the lookup table as its size grows from 65537 to 655373 | W4, 2016 | Microbenchmark. |
| 9.06 Mpps | Packet rate needed to fill a 10 Gbps link | W4, 2016 | Assuming 100-byte IP packets on average. |
| Slightly higher than 15 Mpps | Upper bound of one Maglev machine's throughput | W4, 2016 | One CPU of a two-CPU 8-core server, with the faster NIC so the NIC is not the limit. |
| "well over four years" | Life of Facebook's first-generation IPVS balancer | W5, 2018 | |
| 3.5 KB | Katran's maximum packet size | W5, 2018 | |
| 10x and 5x | Maglev against ring hash in Envoy: table build and host selection speed | W13, as served 2026-12 | "approximately", with a ring of 256K entries. |
| About double | Keys that move with Maglev against ring hash when hosts are removed | W13 | "simulations show approximately double". |
| 2 | Default number of random choices in Envoy's least-request balancer | W13 | |
| 50% | Envoy's default panic threshold | W14 | |
| 1 failure, 10 seconds | nginx passive check defaults (`max_fails`, `fail_timeout`) | W10 | |
| Every 5 seconds; 1 fail; 1 pass | NGINX Plus active check defaults | W11 | |
| 2000 ms; 3; 2 | HAProxy check defaults: `inter`, `fall`, `rise` | W12, version 3.2.31 | |
| 4095 | Maximum active servers per backend for HAProxy `roundrobin` | W12 | "limited by design". |
| 30 s; 5 s; 5; 2 | AWS Application Load Balancer defaults: interval, timeout, healthy threshold, unhealthy threshold | W19, as served 2026-12 | For target type instance or ip. Ranges: interval 5 to 300 s, timeout 2 to 120 s, thresholds 2 to 10. |
| 300 seconds | AWS default deregistration delay | W19 | |
| 60 seconds | TTL of an AWS load balancer's DNS record | W18 | |
| Up to 128 | Parallel requests on one HTTP/2 connection to an Application Load Balancer | W18 | |
| "millions of requests per second" | What a Network Load Balancer "can handle" | W20 | Vendor statement, no conditions. |
| Within five minutes | Clock tolerance for signed AWS requests | W21, 2019 | Given as an example of failure a server cannot see in itself. |
| 90% or less | Availability of a fleet of ten with one bad server left in service | W21, 2019 | Illustration. |
| "200+ cities" | Cloudflare's datacentre locations | W22, 2020-09 | |
| More than 100 times the server count; "tens of thousands" | Buckets in a Unimog forwarding table | W22, 2020 | Datacentres of hundreds of servers. |
| Less than 1% | Processor cost of Unimog | W22, 2020 | "compared to a scenario where no load balancing is in use". Unimog runs on the serving machines themselves. The same post says packets taking the second hop are "usually less than 1%". |
| "tens of thousands of requests every second" | GitHub's edge request rate | W23, 2018-08 | |
| Within a few percent up to 95% load; within 10% at 99% load | Accuracy of the paper's prediction against simulation, two choices | W7, 2001 | 100 queues, average of 10 runs of 100,000 time steps. |
| Refresh interval 10 to 70 | Range over which best-of-two led in Brooker's simulation | W26, 2012 | 10 servers, one arrival per second, one departure per server every 8 seconds, cached queue lengths. A toy model by its author's description. |

**Numbers that exist but were not seen.** The simulated average times in Tables 1 and 2 of W7 are
images in the PDF and were not extracted. The size of the improvement from Weighted Round Robin in
W2 is only in Figure 20-6. Maglev's kernel-bypass throughput comparison (section 5.2.1) was not
read. The page should not say these are unmeasured.

**Derived arithmetic (labelled `[derived]`, to be re-done by the fact checker).**

- W7 gives the expected time in the system with one random choice as 1/(1 − λ), where λ is the
  load as a fraction of capacity, and bounds it with two choices by the sum over i ≥ 1 of
  λ^(2^i − 2). The exponent was read from a damaged extraction of Theorem 1 and must be checked
  against the PDF. Taking it as read: at λ = 0.9, one choice gives 10 and two choices about 2.6; at
  λ = 0.95, 20 against about 3.4; at λ = 0.99, 100 against about 5.4. Units are mean service times.
  These are values of the paper's limiting formula for very many servers, not measurements.
- Balls and bins from W8, ignoring the constants the theorem hides: for n = 1,000,000, log n / log
  log n is about 5.3 and log log n / log 2 is about 3.8 (natural logarithms). The hidden constants
  make these indicative of shape only; they should not be printed as predicted maximum loads.
- Time to remove a dead target with AWS defaults: 2 consecutive failures at a 30-second interval,
  so roughly 30 to 60 seconds plus the timeout. With HAProxy defaults: 3 failures at 2 seconds,
  about 6 seconds. With NGINX Plus defaults: one failure, up to 5 seconds.
- `hash mod N` going from 4 backends to 3: a key keeps its backend only when its hash gives the
  same remainder under both, which is 3 values in every 12, so three quarters of keys move.
  Consistent hashing would move about one quarter (the removed backend's share).

---

## 4. Disagreements and open questions

- **Round robin against random.** W2 says round robin does "significantly better" than random
  selection. W13 says random "generally performs better than round robin if no health checking
  policy is configured". These are different settings (evenness of load in W2; behaviour around a
  failed host in W13), and the page should not flatten them into one ranking.
- **Is least connections good for HTTP?** HAProxy's manual calls it "not very well suited" to short
  sessions such as HTTP. nginx and AWS recommend the least-loaded choice exactly when request cost
  varies. HAProxy counts connections; AWS counts requests in progress. The difference in what is
  counted probably explains it. `[derived]`
- **How much to trust least-loaded at all.** W2 reports it "performing about as poorly as Round
  Robin" for large client-side deployments, because each client sees only its own requests. A
  central proxy sees all requests to a backend, so the result need not carry over. W26 makes the
  central-against-distributed distinction explicitly. The page should say which setting it means.
- **Fail open.** AWS products and Envoy do it; the Builders' Library (also AWS) says its teams are
  wary of depending on it. Not a contradiction, but the page should carry both.
- **Evenness against stability in hashing.** W4 chose evenness; ring hash chooses stability; W13
  gives the cost each way.
- **Not verified.** Whether cloud balancers other than AWS's fail open (Google Cloud's
  documentation was not read). Whether HTTP/2 itself says anything about balancing; no HTTP/2
  specification text was read, only W24 and W25. The claim that W7's result was first in
  Mitzenmacher's 1996 thesis appeared only in a search digest and was not read in a source.
- **Dates of documentation.** nginx, HAProxy, Envoy and AWS pages are living documents read as
  served on 2026-12-24. Defaults can change; the fact checker should re-read each default.
- **Author name.** W21's served page shows only the first name in the byline.

---

## 5. Further reading picks

1. **Google SRE book, chapter 20, "Load Balancing in the Datacenter"** (W2). About 5,000 words.
   The best single account of why round robin and least-loaded disappoint, with lame duck and
   subsetting. Free.
2. **David Yanacek, "Implementing health checks"** (W21). About 5,000 words. The four kinds of
   check, fail open, and how a check turns a small fault into an outage. Free.
3. **Marc Brooker, "The power of two random choices"** (W26). About 700 words. The shortest
   explanation of why stale load data causes herding and why two choices resist it. Free.
4. **Cloudflare, "Unimog"** (W22). Long (not counted). A readable walk from "why not just ECMP" to
   a full layer 4 design, including keeping connections alive through changes. Free.
5. **Eisenbud et al., "Maglev"** (W4). 13 pages. For the reader who wants the consistent hash and
   the reasoning for many balancers behind a router. Free.
6. **Google SRE book, chapter 19, "Load Balancing at the Frontend"** (W1). About 2,500 words. DNS
   balancing and its limits, then virtual addresses. Free.

Lengths in words are my estimates from the text read, except where a page count is given.

---

## 6. Could not source

- **Netflix's post on least loaded and choice-of-two** (W27). Not fetched: the hosting platform's
  robots file disallows AI clients. Nothing about Netflix's balancer may be stated from this file.
- **Matt Klein's overview of load balancing and proxying** (W28). Same refusal.
- **A measured comparison of best-of-two against round robin or least connections on a real
  service.** Only theory (W7, W8), a toy simulation (W26) and product documentation were read. W7's
  simulation tables were not legible.
- **A first-party written account of a thundering reconnect** after a balancer or backend loss. Not
  found in the written sources. See the talks file.
- **A written source stating the costs of sticky sessions** (uneven load, lost session on failure)
  in plain terms. The mechanism is sourced; the costs are from memory only.
- **The second and later limitations of per-machine connection tracking in Maglev section 3.3.**
  The text was lost in extraction; only the first limitation was read.
- **Any text of the HTTP/2 specification** on connection reuse. The claim rests on W24 and W25.
- **Paid books.** `model memory` only. They support no claim.
- **An Amazon Builders' Library article specifically on load balancers.** None was identified; the
  health checks article (W21) is the one read.
