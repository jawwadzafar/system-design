# Research notes: "What happens to one request?" (written sources)

Researcher pass over written sources for step 9 of the path, the first building block page
(slug `one-request`). Talks, the one transcript and the first-party incident reports are in
`talks-and-incidents.md`; they are cross-referenced here as T-rows and I-rows. Date of access for
every URL: 2026-12-24.

**How sources were read.** Web access was available. Each page was downloaded with a plain request
and its text (converted with `w3m -dump`, or `pdftotext -layout` for the one PDF) was read
directly, not through a summarising tool. RFCs were fetched as plain text from the RFC Editor. Long
documents were read by section: the row says which sections. Images, figures and charts were not
seen. Where a site refused the request the source is logged `could not access` and nothing was
done to get round it.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple arithmetic or logic of my own from verified inputs.

Quotations are for the fact checker to locate passages. They are **for checking, not for the
page**. Each is under 25 words.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | High Performance Browser Networking, ch. 1 "Primer on Latency and Bandwidth" | Ilya Grigorik | page footer "Copyright © 2013"; the online text carries later updates (it cites figures from late 2015) | https://hpbn.co/primer-on-latency-and-bandwidth/ | 2 (free official book, published by the author) | full text read | Whole chapter. Figures 1-1 and 1-2 are images, not seen. Tables 1-1 and 1-2 are text and were read. |
| S2 | High Performance Browser Networking, ch. 2 "Building Blocks of TCP" | Ilya Grigorik | as S1 | https://hpbn.co/building-blocks-of-tcp/ | 2 | partial read | Sections "Three-Way Handshake", "TCP Fast Open", "Slow-Start" (to the start of "Slow-Start Restart"), "Head-of-Line Blocking", "Packet Loss Is OK", "Optimizing for TCP", "Tuning Server Configuration", "Tuning Application Behavior". Not read: flow control, congestion avoidance, bandwidth-delay product, the checklist. Two formulas are images, not seen. |
| S3 | High Performance Browser Networking, ch. 4 "Transport Layer Security (TLS)" | Ilya Grigorik | as S1 | https://hpbn.co/transport-layer-security-tls/ | 2 | partial read | Sections "TLS Handshake", "RSA, Diffie-Hellman and Forward Secrecy", "Performance of Public vs. Symmetric Key Cryptography", "Application Layer Protocol Negotiation", and from "Optimizing for TLS" through "Uncached Origin Fetch". Not read: session resumption detail, chain of trust, revocation, record protocol, HSTS. |
| S4 | High Performance Browser Networking, ch. 11 "HTTP/1.X" | Ilya Grigorik | as S1 | https://hpbn.co/http1x/ | 2 | partial read | Sections "Benefits of Keepalive Connections" and "Connection Reuse on the Client and Server" only. |
| S5 | High Performance Browser Networking, ch. 10 "Primer on Web Performance" | Ilya Grigorik | as S1 | https://hpbn.co/primer-on-web-performance/ | 2 | partial read | The first paragraphs of "Analyzing the Resource Waterfall", and the sections "More Bandwidth Doesn't Matter (Much)" and "Latency as a Performance Bottleneck". Figures 10-3 and 10-6 not seen. |
| S6 | RFC 9293, Transmission Control Protocol (TCP) | W. Eddy, ed. (IETF) | August 2022 | https://www.rfc-editor.org/rfc/rfc9293.txt | 1 | partial read | The opening of the section "Establishing a Connection" (three-way handshake), the sentence giving its principal reason, and the passage on retransmission thresholds R1 and R2 just before "TCP Keep-Alives". Nothing else. |
| S7 | RFC 8446, The Transport Layer Security (TLS) Protocol Version 1.3 | E. Rescorla (IETF) | August 2018 | https://www.rfc-editor.org/rfc/rfc8446.txt | 1 | partial read | The list of major differences from TLS 1.2 (the 0-RTT bullet), the text after Figure 1 in "Protocol Overview", the opening of "Incorrect DHE Share", and "0-RTT Data" with its important note. The message-flow figures are ASCII art and were seen. |
| S8 | RFC 1034, Domain Names: Concepts and Facilities | P. Mockapetris | November 1987 | https://www.rfc-editor.org/rfc/rfc1034.txt | 1 | partial read | The paragraph on the meaning of the TTL field, and the section "Stub resolvers". Keyword-matched; the rest not read. |
| S9 | RFC 1035, Domain Names: Implementation and Specification | P. Mockapetris | November 1987 | https://www.rfc-editor.org/rfc/rfc1035.txt | 1 | partial read | The sections "UDP usage" and the first lines of "TCP usage" under "Transport". |
| S10 | RFC 2308, Negative Caching of DNS Queries (DNS NCACHE) | M. Andrews | March 1998 | https://www.rfc-editor.org/rfc/rfc2308.txt | 1 | partial read | The last paragraph of the section on caching negative answers (limits on how long), and the first lines of "Server Failure" and "Dead / Unreachable Server". |
| S11 | RFC 9110, HTTP Semantics | R. Fielding, M. Nottingham, J. Reschke, eds. | June 2022 | https://www.rfc-editor.org/rfc/rfc9110.txt | 1 | partial read | The section "Intermediaries" (opening and the gateway definition) and the status codes 502, 503 and 504. |
| S12 | RFC 9112, HTTP/1.1 | R. Fielding, M. Nottingham, J. Reschke, eds. | June 2022 | https://www.rfc-editor.org/rfc/rfc9112.txt | 1 | partial read | Under "Connection Management": "Persistence" (opening), "Retrying Requests", "Concurrency", "Failures and Timeouts" (first four paragraphs). |
| S13 | "A Detailed Look at RFC 8446 (a.k.a. TLS 1.3)" | Nick Sullivan, Cloudflare blog | 10 August 2018 | https://blog.cloudflare.com/rfc-8446-aka-tls-1-3/ | 1 (first-party engineering article) | partial read | The byline and date, the opening paragraphs, and the "Performance", "1-RTT mode" and "0-RTT resumption" sections. Diagrams are images, not seen. |
| S14 | Cloudflare DNS docs, "Time to Live (TTL)" | Cloudflare | undated reference page | https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/ | 1 (official docs) | full text read | The whole short page. |
| S15 | Site Reliability Engineering, ch. 2 "The Production Environment at Google, from the Viewpoint of an SRE" | JC van Winkel, ed. Betsy Beyer | 2016 (book year from the library survey, itself from memory) | https://sre.google/sre-book/production-environment/ | 1 | partial read | The section "Life of a Request" in full, the lines on the Global Software Load Balancer above it, and the first lines of "Job and Data Organization". Figure 2-4 not seen. |
| S16 | "Azure network round-trip latency statistics" | Microsoft Learn | page states the dataset "dates from July 30, 2026" and the page was last updated 2026-08-20 | https://learn.microsoft.com/en-us/azure/networking/azure-network-latency | 1 (provider's own published measurements) | partial read | The method text in full, and selected rows of the region-pair tables (listed in section 3). The page presents the tables in tabs; the text dump showed them one after another. Not every cell was read. |
| S17 | AWS, "Regions and Availability Zones" | Amazon Web Services | undated marketing/reference page | https://aws.amazon.com/about-aws/global-infrastructure/regions_az/ | 1 | partial read | The "Availability Zones" paragraph only. |
| S18 | PostgreSQL documentation, "How Connections Are Established" (version 19, "current") | PostgreSQL Global Development Group | 2026 | https://www.postgresql.org/docs/current/connect-estab.html | 1 | full text read | The whole short section. |
| S19 | PostgreSQL documentation, "Connections and Authentication" settings | PostgreSQL Global Development Group | 2026 | https://www.postgresql.org/docs/current/runtime-config-connection.html | 1 | partial read | The `max_connections` entry only. |
| S20 | PostgreSQL wiki, "Number Of Database Connections" | PostgreSQL community wiki (authors not captured) | undated; refers to work "for version 9.2" | https://wiki.postgresql.org/wiki/Number_Of_Database_Connections | 2 (community wiki of the project, not the official manual) | full text read | Whole page. |
| S21 | HikariCP wiki, "About Pool Sizing" | Brett Wooldridge (repository owner; name from the URL) | undated | https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing (raw wiki text fetched) | 2 | full text read | Whole page as raw markdown. The embedded chart and the linked Oracle video were not seen or watched. |
| S22 | PgBouncer, "Features" and "Configuration" | PgBouncer project | pages list release 1.26.2 as latest | https://www.pgbouncer.org/features.html and https://www.pgbouncer.org/config.html | 1 | partial read | Features: the pooling-mode descriptions and the memory line. Configuration: the `max_client_conn` and `default_pool_size` entries only. |
| S23 | "A Cloud-Scale Characterization of Remote Procedure Calls" (SOSP '23) | Seemakhupt, Stephens, Khan, Liu, Wassel, Hassas Yeganeh, Snoeren, Krishnamurthy, Culler, Levy (Google and universities) | October 2023 | Copy read: https://foci.uw.edu/papers/sosp23-rpc.pdf (the research lab of co-author Arvind Krishnamurthy at the University of Washington, his employer). The copy on the same co-author's own university page was also fetched and its extracted text is the same length. The ACM page was not tried. | 1 | partial read | Abstract, the contributions list, the paragraphs on per-method latency, the list of latency components and the definition of the "RPC latency tax", the section "Fleet-Wide Latency Variation" (text only), and the paragraph on cross-cluster calls. Two-column extraction interleaves text; figures 10 to 19 are charts and were not seen. |
| S24 | "Off-CPU Analysis" | Brendan Gregg | undated page (not captured) | https://www.brendangregg.com/offcpuanalysis.html | 2 | partial read | The definition of on-CPU and off-CPU time near the top, the `tar` worked example, and the note on thread pools waiting for work. Keyword-matched. Flame graph images not seen. |
| S25 | Cloudflare Learning Center: "What is DNS?", "What happens in a TLS handshake?", "What is time-to-live (TTL)?" | Cloudflare | n/a | cloudflare.com learning pages (three addresses) | 1 | could not access | All three returned HTTP 403 with a block page. Not retried by any other route. Cloudflare's blog (S13) and developer docs (S14) on other hostnames served normally and stand in for them. |
| S26 | AWS Network Manager "Infrastructure Performance" docs; Google Cloud "Performance Dashboard" overview | AWS; Google Cloud | n/a | docs.aws.amazon.com and cloud.google.com documentation pages | 1 | partial read | Opening paragraphs only. Both describe a console tool that shows inter-region and inter-zone latency to a signed-in customer. Neither page publishes any figure, so neither supports a number. |
| S27 | Jeff Dean's and Peter Norvig's latency tables; napkin-math | Dean; Norvig; Simon Eskildsen | 2009; undated; late 2026 | Already logged for `estimate-load` (its S5, S8, T1, T2) | 1 to 2 | not re-read in this session | Reused from `research/estimate-load/written-sources.md`, section 3, which I read today. See "Numbers" below. Those notes record the access levels: slides read (Dean), partial read (Norvig), full text read (napkin-math). |
| S28 | Designing Data-Intensive Applications; Systems Performance (Gregg); Computer Networking: A Top-Down Approach | Kleppmann; Gregg; Kurose and Ross | n/a | paid books, not opened | 2 | model memory | Nothing opened. Supports no claim. |

Failed or refused fetches:

- Cloudflare Learning Center (S25): HTTP 403 on three pages. Logged `could not access`.
- `research.google` publication page for S23: HTTP 404 at the address tried. The paper was read
  from the co-author's lab site instead, which is a copy published by an author's employer.

Gate: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S24 (twenty-four rows,
fourteen distinct works). **Gate met.**

---

## 2. Findings

Grouped to match the building-block anatomy: what it is and why, how it works hop by hop, what it
costs, how it fails, going deeper.

### 2.1 In plain words: a request is a chain of hops, most of which are waiting

- Google's own description of one request lists the hops in order: the user's device resolves the
  name through DNS; the browser connects to a reverse proxy (the "Google Frontend") which
  "terminates the TCP connection"; the proxy picks a frontend server and sends it a remote
  procedure call (RPC); the frontend calls a backend; the backend reads from a storage server
  (Bigtable); the answer returns along the same chain. (S15) `[verified: read in source]`
  For checking: "This server (named the Google Frontend, or GFE) is a reverse proxy that
  terminates the TCP connection".
- The same passage gives the only whole-request figure in that source: the chain runs in "just a
  few hundred milliseconds", and "there are many potential points of failure". (S15)
  `[verified: read in source]` No measurement conditions are given; it is a teaching example (a
  fictional Shakespeare search service).
- HPBN names the stages of every HTTP request as seen from the client: DNS resolution, TCP
  handshake, TLS negotiation if required, sending the request, then downloading the content. (S5)
  `[verified: read in source]`
- HTTP itself defines the middle of the chain. A request may pass through a chain of
  "intermediaries"; a "gateway", also called a "reverse proxy", acts as the origin server to the
  client and forwards requests inward, and is used among other things for "load balancing of HTTP
  services across multiple machines". (S11) `[verified: read in source]`

### 2.2 How it works, hop by hop

**Name resolution (DNS).**

- A typical client does not resolve names itself. A "stub resolver" hands the question to a
  recursive name server, which does the work and can keep a shared cache for a whole network.
  (S8) `[verified: read in source]`
- Each DNS record carries a time to live (TTL): "a time limit on how long an RR can be kept in a
  cache". The administrator of the zone sets it. A TTL of zero forbids caching. The 1987 text
  advised values "on the order of days for the typical host" and says a TTL can be lowered ahead
  of a planned change. (S8) `[verified: read in source]`
- Modern practice is much shorter than "days". One large DNS provider documents a default TTL of
  300 seconds for records it proxies (not editable), and for other records a range from 30 or 60
  seconds up to one day. It states the trade plainly: longer TTLs speed up lookups by raising the
  chance of a cached answer, and make changes take longer to reach users. (S14)
  `[verified: read in source]`
- Standard queries go over UDP, where a query or its answer can simply be lost, so a resolver
  must retransmit; the recommended minimum retransmission interval is "2-5 seconds". (S9)
  `[verified: read in source]` This is the reason a lost DNS packet shows up as a delay of
  seconds, not milliseconds. `[derived]`
- "No such name" answers are cached too. RFC 2308 says a resolver should cap how long it caches a
  negative answer, and that one to three hours works well as a default. (S10)
  `[verified: read in source]`

**Connection set-up: TCP.**

- Every TCP connection starts with a three-way handshake (SYN, SYN-ACK, ACK). (S6, S2)
  `[verified: read in source]` RFC 9293 gives the reason: the principal purpose is "to prevent old
  duplicate connection initiations from causing confusion". `[verified: read in source]`
- Cost: the client can send data straight after its ACK, so a new connection costs "a full
  roundtrip of latency before any application data can be transferred". Bandwidth plays no part;
  only the latency between the two ends does. (S2) `[verified: read in source]`
- A new connection also starts slowly. The sender begins with a small congestion window (ten
  segments since RFC 6928 in April 2013, per S2) and doubles it each round trip, so a new
  connection cannot use the link's full capacity at once. HPBN's worked example: with a 56 ms
  round trip it takes three round trips, 168 ms, to reach a 64 KB window. (S2)
  `[verified: read in source]`

**Connection set-up: TLS.**

- TLS runs on top of TCP, so the TCP handshake comes first. The older full handshake (TLS 1.2
  and before) then needs two more round trips; with optimisations (False Start, resumption) one.
  (S3) `[verified: read in source]` Cloudflare's account of TLS 1.2 agrees: "two additional
  round-trips ... before encrypted data can be sent (or one when resuming a previous
  connection)". (S13) `[verified: read in source]`
- TLS 1.3 cuts the handshake "from two round-trips to only one round-trip" for a new connection,
  because the client guesses the key-agreement parameters and sends its key share in the first
  message. (S13) `[verified: read in source]` RFC 8446 calls this the "1-RTT handshake" and shows
  it in its Figure 1; the RFC text I read does not put the count in a plain sentence, so the page
  should cite S13 (or S3's closing line) for the wording and the RFC for the mechanism. (S7)
- If the client guesses the parameters wrong, the server sends a HelloRetryRequest and the client
  must "restart the handshake", which costs an extra round trip. (S7) `[verified: read in
  source]` for the restart; the "one extra round trip" count is `[derived]` from the figure.
- TLS 1.3 also has a zero round trip mode (0-RTT) for a client that has talked to the server
  before: it sends data in its first flight. The RFC says this saves "a round trip at connection
  setup for some application data, at the cost of certain security properties": the data is not
  forward secret and there are "no guarantees of non-replay between connections". (S7)
  `[verified: read in source]` Cloudflare explains the practical rule: only put requests that do
  not change server state into 0-RTT data. (S13) `[verified: read in source]`
- The certificate is checked during the handshake. (S3, S13) `[verified: read in source]` A
  first-party incident (I2 in the talks file) adds the operational consequence: the check happens
  when the connection is set up and is not repeated while the connection lives.

**Why connections are reused and pooled.**

- HTTP/1.1 connections are persistent by default: many requests and responses travel over one
  connection. (S12) `[verified: read in source]`
- HPBN's arithmetic: without reuse every request pays two round trips (handshake, then
  request and response); with reuse the first pays two and the rest pay one, saving
  (N minus 1) round trips over N requests. Reuse also avoids repeating slow-start. (S4)
  `[verified: read in source]`
- "The faster your server processing time, the higher the impact of the fixed latency overhead
  of every network request". (S4) `[verified: read in source]` (For checking.)
- A proxy near the user can hold a "warm connection pool" to the origin servers, so the user's
  handshakes are short-distance and the long-distance leg reuses open connections. (S3)
  `[verified: read in source]`
- Many HTTP libraries default to not reusing connections "mostly because it provides a 'simpler
  API'". (S4) `[verified: read in source]`

**The load balancer or reverse proxy.**

- The proxy ends the client's TCP (and TLS) connection and opens or reuses a separate connection
  inward. (S15, S11, S3) `[verified: read in source]`
- Google's frontend chooses a backend through a global load balancer that tracks load and
  capacity per location, and DNS itself is one level of that balancing (it picks which address to
  hand the user). (S15) `[verified: read in source]`
- When the proxy cannot get a good answer from the server behind it, HTTP has specific status
  codes: 502 (invalid response from the inner server), 504 (no timely response from it), and 503
  (the server is overloaded or down for maintenance, possibly with a Retry-After header). (S11)
  `[verified: read in source]`

**The application doing work: waiting on a thread or an event loop.**

- A thread's time splits into on-CPU (running) and off-CPU: "waiting while blocked on I/O, locks,
  timers, paging/swapping". (S24) `[verified: read in source]`
- While a thread is blocked on I/O the operating system can run another thread, which is why a
  server can usefully have more threads or connections than cores, and why more threads only help
  "when blocking creates opportunities for executing". (S21) `[verified: read in source]`
- Nothing I read describes the event-loop model itself from a primary source. S21 mentions in
  passing that a web server with four threads can beat one with a hundred processes, without
  evidence. `[verified: read in source]` that it says so; the claim itself is unsupported. See
  "Could not source".

**Calls to a database or other services.**

- PostgreSQL starts a new operating-system process for every client connection ("process per
  user"): a supervisor process "spawns a new backend process every time a connection is
  requested". (S18) `[verified: read in source]` So a database connection is far more expensive
  to open than a TCP connection alone, which is the first-principles reason drivers pool them.
  `[derived]`
- The default limit is "typically 100 connections", fixed at server start, and raising it
  increases memory allocation. (S19) `[verified: read in source]`
- Past a point, more connections make the database slower, not faster. The PostgreSQL wiki
  describes a "knee" in throughput against connection count, and gives the reasons: disk
  contention, memory per connection, lock contention, context switches, CPU cache contention.
  (S20) `[verified: read in source]`
- Its starting formula for active connections: about twice the core count plus the number of
  disks ("effective spindle count"), with the warning that it was not analysed for SSDs and must
  be tuned by measurement. (S20; repeated by S21) `[verified: read in source]`
- S21's advice follows: a small pool, with application threads waiting for a connection. It
  cites a vendor demonstration where shrinking the pool alone cut response time from about
  100 ms to about 2 ms; that figure comes from a video I could not watch and is not usable as a
  number. (S21) `[verified: read in source]` that the page says it.
- An external pooler sits between application and database. PgBouncer offers session, transaction
  and statement pooling; transaction pooling lends a server connection only for the length of a
  transaction and "breaks a few session-based features". Defaults: 100 client connections, 20
  server connections per user and database pair, about 2 kB of memory per connection. (S22)
  `[verified: read in source]`
- Calls between services inside Google go through an RPC layer whose latency the SOSP paper
  breaks into: client send queue, request processing and network stack, request on the wire,
  server receive queue, server application, server send queue, response on the wire, response
  processing, client receive queue. (S23) `[verified: read in source]` This is a ready-made list
  of "where time goes" for one internal hop.

### 2.3 What it costs: the share of time that is waiting

- **The only primary measurement found.** Across Google's fleet over 23 months and more than
  10,000 RPC methods, everything that is not the server application (queues, RPC processing,
  network) is called the "RPC latency tax". On average the tax is 2.0% of total completion time:
  network about 1.1%, RPC processing and network stack about 0.49%, queuing about 0.43%. For the
  method with the median ratio the tax is 8.6%. (S23) `[verified: read in source]`
- At the tail it reverses: for the 10% of methods with the highest overheads the median tax is
  38% and the 90th percentile is 96%. The authors conclude that most RPCs are bottlenecked by
  application processing, but at the tail latency can come "almost entirely from the RPC tax".
  (S23) `[verified: read in source]`
- **Important limit on what this measures.** The "server application" component "includes the
  time for the subsequent calls to complete". So the study separates transport overhead from
  application time; it does not separate computing from waiting. An application that spends its
  time waiting on its own downstream calls or on disk still counts as "application". (S23)
  `[verified: read in source]`
- So no source I read measures "what share of a request is waiting rather than computing" for a
  typical web request. S24 defines the split and shows one example (a `tar` command that spent
  38.2 seconds blocked off-CPU, which is not a web request). `[verified: read in source]`
  The page must not state a typical share. See "Could not source".
- HPBN reads one page load (a Yahoo! homepage test) as 683 ms in total with "over 200 ms" of it
  waiting on the network, about 30%. One sample, from a chart I could not see, date not stated.
  (S5) `[verified: read in source]` for the text; treat as an illustration only.

### 2.4 How it fails, by hop (from written sources; incidents are in the other file)

- **DNS:** the query is lost and retried after seconds (S9); a bad or missing answer is cached
  until its TTL runs out, including "no such name" (S8, S10); a name server that does not answer
  may be treated as dead after 120 seconds (S10). `[verified: read in source]`
- **TCP connect:** an attempt can fail by repeated SYN retransmission, a reset, or an ICMP
  "port unreachable". The standard requires SYN retransmission to continue for at least three
  minutes before giving up, though "the application can close the connection ... sooner". (S6)
  `[verified: read in source]` This is why a connect without an application timeout can hang for
  minutes. `[derived]`
- **TLS:** certificate validation fails at set-up (see I2); a wrong key-share guess costs a round
  trip (S7). `[verified: read in source]`
- **Reused connections:** either side "MAY close the transport connection at any time"; a client
  can be sending a request at the moment the server closes an idle connection, so the request
  fails on a connection the client thought was good. Clients must be ready to recover. (S12)
  `[verified: read in source]`
- **TCP under loss:** one lost packet holds back everything behind it until it is retransmitted
  (head-of-line blocking); the application only sees a delay. (S2) `[verified: read in source]`
- **Proxy:** 502, 503, 504 as above (S11).
- **Database:** connections beyond the limit are refused (S19: a hard maximum); too many active
  connections slow everything (S20); a thread that needs several connections at once can
  deadlock a pool, for which S21 gives a sizing formula (threads times (connections each minus
  one) plus one). `[verified: read in source]`

### 2.5 Going deeper

- Latency, not bandwidth, limits most web requests: a study by Mike Belshe quoted in HPBN found
  that beyond about 5 Mbps more bandwidth gave single-digit percent improvement in page load,
  while each 20 ms cut in round-trip time gave a linear improvement. (S5) `[verified: read in
  source]` The underlying chart was not seen and the study's date is not given in the passage.
- Fibre carries light at about two thirds of its speed in vacuum (HPBN's rule of thumb:
  200,000,000 metres a second), so distance sets a floor on round-trip time that no engineering
  removes; the only levers are fewer round trips and shorter distance. (S1)
  `[verified: read in source]`
- 0-RTT trades safety for speed (replay), which ties to the later page on idempotency. (S7, S13)
- Whether TLS is "expensive" in CPU: HPBN quotes Google (2010) that TLS was under 1% of CPU load
  on its frontends and under 10 KB of memory per connection. A quotation inside a secondary
  source, fourteen years old or more. (S3) `[verified: read in source]` that HPBN quotes it.

---

## 3. Numbers

Only numbers with a source, URL, date and conditions.

### 3.1 Round trips to set up a connection

| What | Round trips before the request can be sent | Source | Date | Conditions |
|---|---|---|---|---|
| TCP handshake | 1 | S2; mechanism S6 | book 2013; RFC 2022 | Every new TCP connection. |
| TLS 1.2 full handshake, on top of TCP | 2 more (1 when resuming, or with False Start) | S3, S13 | 2013; Aug 2018 | Unoptimised versus optimised deployments. |
| TLS 1.3 handshake, on top of TCP | 1 more | S13; S7 ("1-RTT") | Aug 2018 | New connection, client's key-share guess accepted. |
| TLS 1.3 after a HelloRetryRequest | 2 more | S7 | Aug 2018 | Derived from the RFC's figure: the handshake restarts. |
| TLS 1.3 0-RTT | 0 more | S7, S13 | Aug 2018 | Returning client with a pre-shared key; weaker security, replay possible. |
| Request on a reused connection | 0 set-up; the request itself is 1 | S4 | 2013 | Keep-alive. |

Derived, labelled as derived: a first HTTPS request on a new connection with TLS 1.3 needs
1 (TCP) + 1 (TLS) + 1 (request and response) = **3 round trips**, plus a DNS lookup if the name
is not cached; with TLS 1.2 unoptimised it is 4. A later request on the same connection needs
**1**. `[derived]` from S2, S4, S13.

HPBN's own worked timeline for TLS 1.2 between New York and London, using an optimistic 28 ms
one way: TCP done at 56 ms, tunnel ready at 168 ms. (S3) `[verified: read in source]`

### 3.2 How long one round trip is

| Path | Round-trip time | Source | Date | Conditions |
|---|---|---|---|---|
| Within one data centre | 0.5 ms (500,000 ns) | Dean slides, via `estimate-load` notes (T1, T2 there) | 2009 | No conditions stated on the slide. Reused, not re-read. |
| Same cloud zone | 250 μs | napkin-math, via `estimate-load` notes (S8 there) | late 2026 | p99, cloud VMs; reused, not re-read. |
| Across zones in one region | 1 ms | napkin-math, as above | late 2026 | p99; reused. |
| Zones of one AWS region | no figure; zones are "within 100 km (60 miles) of each other" | S17 | read 2026-12-24 | Provider's statement of distance, not latency. |
| Two regions in the same metro or country (East US to East US 2) | 8 to 9 ms | S16 | 30 days to 30 July 2026 | Median (P50), provider's backbone probes at one-minute intervals. |
| Within Europe (West Europe, North Europe, UK South, France Central) | 11 to 20 ms | S16 | as above | P50. Pairs read: West Europe to UK South 11, to North Europe 17, to France Central 13; North Europe to UK South 12 to 13; North Europe to France Central 20. |
| US east coast to US west coast (East US to West US or West US 2) | 69 to 73 ms | S16 | as above | P50. |
| US east coast to western Europe (East US to UK South, West Europe, North Europe) | 71 to 85 ms | S16 | as above | P50. Table cells differ slightly by direction (East US and West Europe: 83 and 85). |
| Western Europe to Southeast Asia | 167 to 176 ms | S16 | as above | P50. |
| US east coast to Southeast Asia | 224 ms | S16 | as above | P50. |
| US east coast to Australia East | 201 to 202 ms | S16 | as above | P50. |
| Western Europe to Australia East | 261 to 265 ms | S16 | as above | P50. The largest values I read. |
| New York to London, theoretical floor in fibre | 56 ms | S1, Table 1-1 | 2013 | Great-circle distance, light in fibre, no equipment delay. |
| New York to Sydney, floor and practice | 160 ms floor; "200–300 millisecond range" in practice | S1 | 2013 | Author's statement; no measurement cited. |
| US to Europe and back | 150 ms | Dean and Norvig tables, via `estimate-load` notes | 2009 and earlier | Older rule of thumb; today's provider median is about half (S16). |
| Last mile, US fixed broadband | fibre 10 to 20 ms, cable 15 to 40 ms, DSL 30 to 65 ms | S1, citing the FCC "Measuring Broadband America" reports | year of the report not given in the passage | Latency from the home to the nearest measuring node in the provider's network. |

Note on the provider figures: they are medians on the provider's private backbone between its
own data centres. A user's path over the public internet, and any tail percentile, will be
worse. S16 says so indirectly: P50 means half of measurements are above it.

Derived: with the East US to West Europe median of about 85 ms, a first HTTPS request (three
round trips) spends about 255 ms on the wire before any server work, and a request on a reused
connection about 85 ms. Inside one zone at 0.25 to 0.5 ms the same three round trips cost about
1 ms. `[derived]` from S16, S2, S13 and the reused data-centre figures.

### 3.3 Other numbers

| Number | Source | Date | Conditions |
|---|---|---|---|
| Speed of light in fibre about 200,000,000 m/s, refractive index about 1.5 | S1 | 2013 | Rule of thumb. |
| Initial congestion window 10 segments | S2, citing RFC 6928 | April 2013 | The RFC itself was not opened. |
| 64 KB window reached after 3 round trips (168 ms at 56 ms each) | S2 | 2013 | Worked example, initial window 10 segments. |
| DNS over UDP: minimum retransmission interval 2 to 5 seconds | S9 | 1987 | A recommendation; real resolvers' settings were not checked. |
| DNS messages over UDP limited to 512 bytes | S9 | 1987 | The original limit. Later extensions raise it; not read. |
| Negative DNS answers: cache cap of one to three hours recommended | S10 | 1998 | Recommendation to resolver implementers. |
| TTL default 300 seconds for proxied records; 30 or 60 seconds to 1 day otherwise | S14 | read 2026-12-24 | One provider's product limits. |
| TCP: SYN retransmission must continue at least 3 minutes; data at least 100 seconds | S6 | 2022 | Protocol requirement; an application may give up sooner. |
| PostgreSQL `max_connections` default "typically 100" | S19 | version 19, 2026 | |
| PgBouncer defaults: 100 client connections, pool of 20, about 2 kB per connection | S22 | release 1.26 series | |
| Pool-size starting point: (cores x 2) + effective spindle count | S20, S21 | pre-2012 benchmarks ("for version 9.2") | Not analysed for SSDs; a starting point to tune. |
| RPC latency tax 2.0% on average (network 1.1%, processing 0.49%, queuing 0.43%); 8.6% for the median method; 38% median and 96% at the 90th percentile for the top tenth of methods | S23 | data over 23 months, published October 2023 | Google internal RPCs, over 10,000 methods. "Application" time includes nested calls. |
| 90% of services have a median RPC latency of 10.7 ms or more; half of methods have a P99 of 225 ms or more | S23 | as above | The extraction prints "services" in one sentence and "methods" in the next; fact checker to confirm the wording. |
| Whole request "a few hundred milliseconds" | S15 | 2016 | Teaching example, no conditions. |

---

## 4. Disagreements and open questions

1. **"US to Europe is 150 ms" versus about 80 ms.** The Dean and Norvig tables (2009 and
   earlier) give 150 ms for California to the Netherlands and back; S16 gives 71 to 85 ms for
   the US east coast to western Europe and 130 to 146 ms from the US west coast (West US and
   West US 2 to North Europe, UK South and West Europe). The
   routes differ (California is the west coast), so these do not truly conflict. The page should
   name the endpoints whenever it gives a figure.
2. **TTL advice.** RFC 1034 (1987) says days; a current provider defaults to five minutes (S14).
   Not a conflict so much as forty years of change; the RFC's reasoning (cache more, change
   slower) still holds.
3. **How many round trips is "TLS"?** S3 (book text from 2013, partly updated) describes TLS 1.2
   in detail and mentions TLS 1.3 in one closing line. The page should take TLS 1.3 counts from
   S13 and S7, and use S3 for the idea and the worked timeline.
4. **Pool sizing.** S21 states its rule ("you want a small pool") as an axiom and leans on a
   video and a chart I could not see. S20 says the same formula "will need adjustment" and was
   never analysed for SSDs. The mechanism is sourced; the exact formula is a dated starting
   point.
5. **Application time versus waiting.** S23's headline (application processing dominates on
   average) could be misread as "computing dominates". It is not that claim; see 2.3.
6. **Dates.** RFC publication months were read from each document's header. HPBN's online text
   has no revision date; its footer says 2013 and its content cites figures from 2015.

---

## 5. Further reading picks

1. Ilya Grigorik, *High Performance Browser Networking*, chapters 1, 2 and 4 (free at hpbn.co;
   about 3,500, 6,800 and 11,300 words). The best single explanation of why round trips, not
   bandwidth, set the pace. Read in part; see the log.
2. Google, *Site Reliability Engineering*, chapter 2, section "Life of a Request" (free; the
   section is about 300 words, the chapter about 3,400). One request through a real production
   stack in one page.
3. Nick Sullivan, "A Detailed Look at RFC 8446 (a.k.a. TLS 1.3)", Cloudflare, 2018 (about 7,000
   words). Why the handshake went from two round trips to one, and what 0-RTT gives up.
4. PostgreSQL wiki, "Number Of Database Connections" (about 1,400 words). Why more connections
   make a database slower. Old but the reasoning is first-principles.
5. Seemakhupt and others, "A Cloud-Scale Characterization of Remote Procedure Calls", SOSP 2023
   (17 pages per the proceedings listing in a search result; about 14,000 words). The only fleet
   measurement found of where time goes in service-to-service calls. Senior.
6. Microsoft, "Azure network round-trip latency statistics" (reference tables). Real medians
   between regions, updated periodically; look up your own pair.

---

## 6. Could not source

- **A measured share of a typical request's time spent waiting rather than computing.** No
  primary source read gives one. S23 measures transport overhead against "application" time,
  where application time includes waiting on nested calls. S24 defines on-CPU and off-CPU time
  without a typical ratio. The page should explain the split and say plainly that the share
  varies and that we found no fleet-wide measurement of it.
- **A published latency figure for within one data centre or between zones from a cloud
  provider.** AWS states distance (within 100 km) and "low-latency", no number (S17). AWS and
  Google Cloud publish these only inside console tools (S26). The page has to rest on Dean's
  2009 slide and the napkin-math measurements, both already in the `estimate-load` ledger.
- **Inter-region figures from a second provider.** Only Microsoft publishes a table that could
  be read. The numbers are one provider's backbone medians.
- **The event-loop model from a primary source** (why one thread can serve many waiting
  requests). Nothing read covers it beyond S21's aside. Needs a source if the page explains it
  in any depth; the classic reference (Dan Kegel's "The C10K problem") was not opened.
- **Typical DNS lookup time, uncached.** No source read gives a figure.
- **Time to open a PostgreSQL connection in milliseconds.** The manual gives the mechanism (a
  new process per connection), no duration. The napkin-math table has service latencies but no
  connection set-up row.
- **Cloudflare Learning Center pages** (S25): refused with HTTP 403.
- **HPBN figures and the Belshe chart**: images, not seen; only the text around them is cited.
- **RFC 6928** (initial window of ten) and the FCC broadband reports: cited by HPBN, not opened.
- **Paid books** (S28): not opened; support nothing.

## 7. For the fact checker to re-check first

1. The Azure table cells in 3.2: the page presents tabs; confirm each quoted pair and the dataset
   date line ("dates from July 30, 2026").
2. S23's percentages (2.0, 1.1, 0.49, 0.43, 8.6, 38, 96) and the sentence that application time
   includes nested calls. The two-column extraction is easy to misread.
3. That RFC 8446 nowhere contradicts "one round trip" for the basic handshake, and the exact
   wording of the 0-RTT warning.
4. RFC 9293: "at least 3 minutes" for SYN and "at least 100 seconds" for R2.
5. S14's "300 seconds" and "30 seconds (Enterprise) or 60 seconds".
