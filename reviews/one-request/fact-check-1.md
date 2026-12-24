# Fact check 1: one-request

Page: `content/blocks/one-request.md`. Date: 2026-12-24.

**Verdict: FAIL.**

Two claims are `not supported`, both small and both fixed by a few words:

- Claim 61: the Azure row "US east coast and west coast, 69 to 73 ms". The
  table has a 67 ms cell for the same pairs (West US to East US). The range
  is 67 to 73.
- Claim 103: the PostgreSQL wiki formula "dates from before solid-state
  drives". The wiki itself mentions SSDs: it says the formula was never
  analysed for them. The page was last edited in March 2014.

Everything else holds or needs a wording fix. Every fix below is exact
replacement text. Applied together the body fixes add 16 words (the page has
23 to spare); fixes inside "Sources" do not count towards the ceiling. Once
they are applied, a second round needs to look only at claims 61 and 103 and
the ledger findings, not the whole page.

| Verdict | Count |
|---|---|
| supported | 81 |
| supported with a wording fix | 10 |
| not supported | 2 |
| could not verify | 2 |
| own inference (11 labelled and sound, one of them with a wording fix; 2 need a label or a reword) | 13 |
| Total | 108 |

## How the check was done

All 28 addresses in the ledger were downloaded again today with a plain
request and read as extracted text (`w3m -dump`, `pdftotext -layout`, or the
plain text of the RFCs). Every one answered with HTTP 200; no site refused.
Passages were found in the source text, not in the research notes. Both SVG
files were read as text. All arithmetic was redone. Internal links were
checked against the files in `content/` and the order in `docs/topic-map.md`.
Two pages outside the ledger were also opened: the HikariCP README (to check
the phrase "a connection pool library") and the AWS page on Regions and
Availability Zones (claim 70). Nothing was watched or listened to. Charts and
pictures inside the sources were not seen.

## Claims

"Where" names the section. A fix gives the old text, then the new.

### Top of the page

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A request is a chain of hops; at each a machine waits for the next | Summary, short version | own inference | Labelled in "Our own reasoning". Holds: SRE ch. 2 "Life of a Request" gives the chain; the RPC paper says a parent's application time includes nested calls | none |
| 2 | Client finds an address, opens a connection, crosses a proxy, reaches code, which calls a database or services; the answer returns the same way | Short version | supported | SRE ch. 2, "Life of a Request", steps (1) to (5) and the paragraph after | none |
| 3 | Time is counted in round trips; distance sets a floor no code removes; every hop is a place to fail | Short version, self-check 1 | supported | HPBN ch. 1: "there is simply no way around the laws of physics: the speed of light places a hard limit on the minimum latency". SRE: "many potential points of failure" | none |
| 4 | Estimate-load page: times from nanoseconds in memory to about 100 ms across an ocean | Before you read | supported | `content/decisions/estimate-load.md`: 150 nanoseconds (memory), 100 milliseconds (across the Atlantic) | none |
| 5 | Choose-slos page: latency is how long an answer takes; targets on the slowest requests | Before you read | supported | `content/decisions/choose-slos.md`, the latency definition and "An average hides the slow requests" | none |
| 6 | Parcel tracker comes from step 1 | In plain words | supported | `content/foundations/what-is-system-design.md` | none |

### In plain words

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 7 | Google's SRE book follows one request through Google's production systems | In plain words | supported | SRE ch. 2, "Life of a Request" (the Shakespeare example) | none |
| 8 | The five steps, in that order | In plain words | supported | Same passage: DNS (1), GFE (2), frontend picked and sent an RPC (3), backend (4), Bigtable (5), answer returned | none |
| 9 | A reverse proxy accepts connections on behalf of machines behind it | In plain words | supported | SRE: "a reverse proxy that terminates the TCP connection". RFC 9110 section 3.7, the gateway paragraph | none |
| 10 | "The order it gives is the usual one" | In plain words | own inference | Not in the "Our own reasoning" list. Reasonable (HPBN ch. 10 names the same client-side stages) | Add to the list: `- That the order in Google's book is the usual one.` |
| 11 | The example runs in a few hundred milliseconds, has many potential points of failure, gives no measurement conditions | In plain words | supported | SRE: "just a few hundred milliseconds", "many potential points of failure". No conditions in the passage | none |
| 12 | Diagram 1 and its alt text: no trip if cached; a new connection 2 round trips, reused none; proxy on its own connection; application computes then waits; each call one more wait; answer returns through the same hops | `hop-by-hop.svg`, alt text | supported | 2 = 1 (TCP, HPBN ch. 2) + 1 (TLS 1.3, Sullivan). Text in the SVG matches the alt text and the page | none |
| 13 | Later building blocks: a machine, a network link, a database, a cache, a load balancer, a queue | In plain words | supported | `docs/topic-map.md`, steps 10 to 18 | none |

### How it works

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 14 | DNS turns a name into an address; the program hands the question to a resolver, a server with a cache shared by a whole network | Finding the address | supported | RFC 1034 section 5.3.1: resolution moved "into a name server which supports recursive queries", which "can centralize the cache for a whole local network or organization". The RFC calls this one option | none |
| 15 | Every answer carries a TTL, how long a cache may keep it; the owner of the name sets it | Finding the address | supported | RFC 1034: "a time limit on how long an RR can be kept in a cache"; "assigned by the administrator for the zone where the data originates" | none |
| 16 | A long TTL: more lookups answered from cache, changes reach users later | Finding the address | supported | Cloudflare TTL page: "Longer TTLs speed up DNS lookups by increasing the chance of cached results, but ... updates to your records take longer to go into effect" | none |
| 17 | Cloudflare documents a default of 300 seconds for records it proxies | Finding the address | supported | Same page: "all proxied records have a TTL of Auto, which is set to 300 seconds" | none |
| 18 | "Finding the address is usually a cached answer"; "this hop usually costs nothing" | Heading and paragraph | own inference | No source read says how often a lookup is answered from a cache. Not in the "Our own reasoning" list. The conditional form needs no source | Heading: `### Finding the address is usually a cached answer` becomes `### Finding the address is free when it is cached`. Sentence: `So this hop usually costs nothing, since the answer is already cached.` becomes `So this hop costs nothing when the answer is already cached.` |
| 19 | A normal query travels over UDP (User Datagram Protocol), which does not guarantee delivery; a lost query or answer means the client hears nothing and asks again | Finding the address | supported | RFC 1035 section 4.2.1: UDP "is the recommended method for standard queries"; "Queries sent using UDP may be lost, and hence a retransmission strategy is required". The expansion is in the RFC's references: "User Datagram Protocol", RFC 768 | none |
| 20 | A round trip is one message out and its reply back | A new connection | supported | HPBN ch. 1 and 2 use it this way throughout | none |
| 21 | "HTTPS needs two layers under it" (TCP and TLS) | A new connection | supported with a wording fix | True of HTTP/1.1 and HTTP/2. RFC 9110 section 2: HTTP/3 uses "QUIC as a secure multiplexed transport over UDP instead of TCP" | `HTTPS needs two layers under it.` becomes `HTTPS before HTTP/3 has two layers under it.` |
| 22 | TCP gives a reliable connection; TLS encrypts it and proves who the server is; each starts with a handshake | A new connection | supported | HPBN ch. 4: TLS runs "on top of a reliable transport protocol such as TCP"; authentication lets the client "verify that the server is who it claims to be" | none |
| 23 | TCP's handshake has three messages; the client may send data straight after its confirmation; cost one round trip | A new connection | supported | HPBN ch. 2: "The client can send a data packet immediately after the ACK packet"; "each new connection will have a full roundtrip of latency before any application data can be transferred" | none |
| 24 | The TCP standard's main reason: an old duplicated attempt must not be mistaken for a new one | A new connection | supported | RFC 9293 section 3.5: "The principal reason for the three-way handshake is to prevent old duplicate connection initiations from causing confusion" | none |
| 25 | TLS comes second; TLS 1.3, standardised in 2018, costs one more round trip on a new connection | A new connection | supported | RFC 8446 header: August 2018. Sullivan: handshake latency drops "from two round-trips to only one round-trip". HPBN ch. 4: "1-RTT for new" | none |
| 26 | The client guesses the key-agreement method and sends its half of the key exchange in its first message | A new connection | supported | Sullivan, "1-RTT mode": parameters "are likely easy to guess"; the client can "send DH key shares in the first message" | none |
| 27 | The certificate is the document that proves the server's identity, and is checked during this handshake | A new connection | supported | Sullivan: "the server authenticates itself to the client using a digital certificate". HPBN ch. 4: "As part of the TLS handshake, the protocol also allows both peers to authenticate their identity" | none |
| 28 | First request on a new connection: 1 + 1 + 1 = three round trips | A new connection | own inference | Labelled. Arithmetic holds from claims 23 and 25 | none |
| 29 | Bandwidth plays no part; only the time between the two ends does | A new connection | supported | HPBN ch. 2: "Note that bandwidth of the connection plays no role here" | none |
| 30 | Diagram 2 and its alt text: round trip 1 TCP at 85 ms; round trip 2 TLS 1.3 at 170 ms; round trip 3 request and answer at 255 ms; reused connection one round trip, 85 ms; labels "confirm, send keys" and "keys, certificate" | `round-trips.svg`, alt text, caption | supported | Arithmetic redone: 85, 2 × 85 = 170, 3 × 85 = 255. The client's confirmation and first TLS message travel together (claim 23). The SVG says the times are derived | none |
| 31 | In HTTP/1.1 a connection stays open by default and many requests travel over it | A reused connection | supported | RFC 9112 section 9.3: "HTTP/1.1 defaults to the use of 'persistent connections', allowing multiple requests and responses to be carried over a single connection" | none |
| 32 | Every request after the first costs one round trip, not three | A reused connection | own inference | Covered by the labelled three-round-trip count. HPBN ch. 11 gives the same pattern without TLS (two, then one) | none |
| 33 | Slow start: the sender begins with a small amount of data and doubles it each round trip | A reused connection | supported | HPBN ch. 2: "we start with a small congestion window and double it for every roundtrip" | none |
| 34 | "A reused connection is already past it" | A reused connection | supported with a wording fix | Drops a condition. HPBN ch. 2, "Slow-Start Restart": the mechanism "resets the congestion window of a connection after it has been idle" | `A reused connection is already past it.` becomes `A busy reused connection is already past it.` |
| 35 | A connection pool is a set of open connections kept ready | A reused connection | supported | HPBN ch. 4 ("warm connection pool"); HikariCP page | none |
| 36 | Grigorik: many HTTP libraries do not reuse connections unless asked | A reused connection | supported | HPBN ch. 11: "many will often default to non-keepalive behavior, mostly because it provides a 'simpler API'" | none |
| 37 | The HTTP standard calls the reverse proxy a gateway: to the client it is the server, and it forwards requests inward | Crossing a proxy | supported | RFC 9110 section 3.7: "A 'gateway' (a.k.a. 'reverse proxy') is an intermediary that acts as an origin server for the outbound connection but ... forwards them inbound" | none |
| 38 | One use the standard names is spreading requests across machines | Crossing a proxy | supported | Same paragraph: "load balancing of HTTP services across multiple machines" | none |
| 39 | Choosing a machine is a later step in this stage; proxies near users is a later decision on content delivery networks | Crossing a proxy | supported | `docs/topic-map.md`, steps 17 and 31 | none |
| 40 | The proxy ends the client's connection and uses a separate one inward | Crossing a proxy | supported | SRE: the proxy "terminates the TCP connection" and "sends that server an RPC". HPBN ch. 4, early termination | none |
| 41 | A proxy near the user can hold a pool of open connections to distant servers; short handshakes, long leg reused | Crossing a proxy | supported | HPBN ch. 4: the nearby server "can maintain a 'warm connection pool' to relay the data to the origin servers" | none |
| 42 | Gregg splits a thread's time: on a processor, or off it, blocked on input or output, a lock or a timer | The application | supported | Gregg: "Off-CPU: where time is spent waiting while blocked on I/O, locks, timers, paging/swapping, etc." | none |
| 43 | While a thread is blocked the operating system runs another; so more threads than cores can be useful | The application | supported with a wording fix | True, but it is not Gregg's. The paragraph reads as his. The ledger rightly credits the HikariCP page: "the OS could put that CPU resource to better use by executing some more code for another thread ... a number of connections/threads that is greater than the number of physical computing cores" | `While a thread is blocked, the operating system runs another one.` becomes `HikariCP's guide (a connection pool library) adds: while a thread is blocked, the operating system runs another one.` Then in "Going deeper", `The page of HikariCP, a connection pool library, argues` becomes `That HikariCP guide argues` (net 2 words added) |
| 44 | Saranya Vedagiri, a staff engineer at eBay, gives a sizing rule in a conference talk | The application | supported | InfoQ page: "Saranya Vedagiri is a Staff Engineer at eBay"; recorded at QCon London | none |
| 45 | The rule cores × (1 + waiting time ÷ working time); the example of 8 cores, 80 ms waiting, 20 ms of work; 8 × 5 = 40; a speaker's example | The application | supported with a wording fix | Transcript: "if you are waiting for 80 milliseconds, and that particular downstream is capable of giving you a response in 20, the formula is the number of cores that you have times 1 plus 80 by 20, which nearly comes to about 40 threads". The 8 cores are in the sentence before ("an 8-core system"). She does not call the 20 ms work; that reading, and the names of the two terms, are ours. Arithmetic holds: 8 × (1 + 4) = 40 | `Her example has 8 cores and requests that wait 80 ms for every 20 ms of work:` becomes `Her example has 8 cores, an 80 ms wait and a 20 ms figure we read as work:` |
| 46 | Some servers serve many waiting requests from one thread, with an event loop | The application | could not verify | No listed source describes it. The page says so and leaves the model out, so the gap is labelled | none |
| 47 | The PostgreSQL manual: a new operating-system process for every connection | Each call onward | supported | Manual, "How Connections Are Established": a supervisor process "spawns a new backend process every time a connection is requested" | none |
| 48 | That is the reason applications pool database connections | Each call onward | own inference | Labelled. No listed source states this reason; the reasoning holds | none |
| 49 | A 2023 study of calls inside Google lists where time goes: caller queue, wire, server queue, server's work, then the same back | Each call onward | supported | Seemakhupt and others, section 3.1, the component list (client send queue to client receive queue). The page leaves out the two processing stages; "Going deeper" names them | none |
| 50 | The server's work in that list includes the full time of every onward call | Each call onward | supported | Same list, "Server Application": "If an RPC method calls another method, this latency includes the time for the subsequent calls to complete" | none |
| 51 | Each machine's time contains the time of every hop beneath it | Each call onward | own inference | Labelled. Holds; the study says it for one level ("the time of the nested calls is included in the application processing time of the parent RPC") | none |
| 52 | Vedagiri names response encoding as a cost teams forget | Each call onward | supported | Transcript: "some teams don't realize that there is a component for serialization when you send your response back" | none |

### What it costs

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 53 | Vedagiri: removing a hop saves more than rewriting code | What it costs | supported | Transcript: "removing one hop saves a lot of time than actually rewriting thousands of code" | none |
| 54 | A pool has a limit; when all connections are in use the next request waits | What it costs | supported | HikariCP page: "you want the rest of the application threads blocked on the pool awaiting connections" | none |
| 55 | A cached address cannot be recalled before its TTL ends; a reused connection was checked when opened and not since | What it costs | supported | Slack (claim 78) and Shopify (claim 87) | none |
| 56 | One more place to fail, with one more owner; reuse and caching describe the past | What it costs | own inference | Labelled (the list as a summary; "describe the past") | none |
| 57 | The choices are settled later; link to "How should a call fail?" | What it costs | supported | `docs/topic-map.md`; `content/decisions/timeouts-and-retries.md` exists with that title | none |

### Rough numbers

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 58 | Set-up in round trips: TCP 1; TLS 1.3 1 more; TLS 1.2 2 more, or 1 when resuming; reused 0; credited to Grigorik (2013) and Cloudflare (2018) | Rough numbers | supported | HPBN ch. 4: TCP "takes one full roundtrip"; "new TLS connections require two roundtrips for a 'full handshake'"; the abbreviated handshake "requires one roundtrip". Sullivan: "two additional round-trips ... (or one when resuming a previous connection)"; TLS 1.3 "only one round-trip" | none |
| 59 | Microsoft publishes medians for its own network between its regions, for the 30 days to 30 July 2026 | Rough numbers | supported | Azure page: probes on "the Azure backbone network"; "based on the 50th percentile (P50)"; "The current dataset dates from July 30, 2026 and covers the 30-day period ending on July 30, 2026" | none |
| 60 | Half of the measurements were slower | Rough numbers | supported | Same page: "half of the measured round-trip times are below this value" | none |
| 61 | US east coast and west coast: 69 to 73 ms | Table | not supported | Cells read today: East US to West US 69, East US to West US 2 71, West US 2 to East US 73, **West US to East US 67**. The page's top figure, 73, is from the return direction, so the 67 from the same direction belongs in the range | `69 to 73 ms` becomes `67 to 73 ms` |
| 62 | US east coast and western Europe: 71 to 85 ms | Table, "The floor" | supported | East US to North Europe 71, to UK South 78, to West Europe 83; back: 73, 78, 85. The range is for those three regions only: France Central, also in western Europe, is 87 to 88. See ledger finding 2 for where to name the regions | none in the body |
| 63 | Western Europe and Southeast Asia: 167 to 176 ms | Table | supported | Southeast Asia to UK South 167, West Europe 169, North Europe 176; the return cells are the same three values | none |
| 64 | Western Europe and eastern Australia: 261 to 265 ms | Table | supported | Australia East to UK South 261, North Europe 263, West Europe 264; back: 261, 263, 265 | none |
| 65 | A user's path over the public internet will be slower | Rough numbers | own inference | Labelled | none |
| 66 | Light in fibre covers about 200,000 km a second | The floor | supported | HPBN ch. 1: "around 200,000,000 meters per second" | none |
| 67 | Grigorik's table (2013) gives 56 ms as the least possible round trip between New York and London | The floor | supported | HPBN ch. 1, Table 1-1: New York to London, 5,585 km, round trip in fibre 56 ms. Footer: copyright 2013 | none |
| 68 | The measured 71 to 85 ms has other end points but is close | The floor | own inference | Labelled | none |
| 69 | At 85 ms a first request costs 3 × 85 = 255 ms "before the server does anything"; reused 85 ms | What it implies | own inference | Labelled; 3 × 85 = 255 holds. The wording is loose: 255 ms includes the answer's journey back, so the server has already worked by then. The diagram says it correctly (the answer arrives after 255 ms) | `before the server does anything` becomes `not counting the server's work` |
| 70 | No cloud provider we read publishes a figure for inside a data centre | Inside a data centre | could not verify | The claim is limited to what was read, so it is labelled. The research log names an AWS page and two console-tool pages; none is in the ledger. I opened the AWS page (HTTP 200): it gives "within 100 km" and "low-latency", no figure between zones. I did not open the other two; their addresses are not recorded | See ledger finding 6 |
| 71 | Jeff Dean's 2009 slides say 0.5 ms, with no conditions | Inside a data centre | supported | Re-read today. Slide "Numbers Everyone Should Know": "Round trip within same datacenter 500,000 ns". No conditions on the slide | none |
| 72 | napkin-math measured 250 microseconds in late 2026, with 99 in 100 faster | Inside a data centre | supported with a wording fix | Re-read today. README row "Network Same-Zone (32 KiB) 250 μs"; "Last measured in October-November 2026"; "Disk, network, blob storage and service latencies are p99". The figure is for one cloud zone, which the page does not say | `measured 250 microseconds in late 2026` becomes `measured 250 microseconds in one zone, late 2026` |
| 73 | PostgreSQL allows typically 100 connections by default (manual, 2026) | Connections | supported | Manual, `max_connections`: "The default is typically 100 connections" | none |
| 74 | No figure given for an uncached DNS lookup, or for the share of a request spent waiting | No trustworthy number | supported | The page gives neither. The 80 ms and 20 ms are marked as a speaker's example; the 38.2 seconds and 30% in the notes are not used | none |

### How it fails

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 75 | A lost query shows as a delay, not an error | The name does not resolve | own inference | Labelled; follows from claim 76 | none |
| 76 | The 1987 standard recommends waiting at least 2 to 5 seconds before asking again; today's resolvers not checked | The name does not resolve | supported | RFC 1035 section 4.2.1: "the minimum retransmission interval should be 2-5 seconds" | none |
| 77 | A wrong answer lasts as long as its TTL | The name does not resolve | supported | Slack: errors ended "as the 24h TTL on the DS record at the '.com' zone expired" | none |
| 78 | Slack, 2021: turning on signed DNS answers it hit failures and rolled back, removing a record believed never cached; it was cached for 24 hours by a setting Slack could not change; resolvers holding it expected signed answers and failed every lookup | The name does not resolve | supported | Slack: "our understanding at the time was that DS records at the .com zone were never cached"; "cache the slack.com DS record for 24h by default (non modifiable by zone owners)"; resolvers "started returning a SERVFAIL on all slack.com lookups" | none |
| 79 | Under 1% of online users affected, for 24 hours | The name does not resolve | supported | Slack: "impacted less than 1% of our online user base, and lasted for 24 hours" | none |
| 80 | AWS, October 2025: a race in its own DNS automation left an empty record for a database service in one region | The name does not resolve | supported | AWS: "a latent race condition in the DynamoDB DNS management system that resulted in an incorrect empty DNS record for the service's regional endpoint" | none |
| 81 | Engineers restored it by 2:25 AM; customers recovered over the next 15 minutes as cached records expired | The name does not resolve | supported with a wording fix | AWS: "By 2:25 AM, all DNS information was restored ... Customers were able to resolve the DynamoDB endpoint and establish successful connections as cached DNS records expired between 2:25 AM and 2:40 AM". Times are Pacific (PDT). This ended the first of three periods only: the report says the event ended at 2:20 PM, with other services failing until then | `Engineers restored it by 2:25 AM. Customers recovered over the next 15` becomes `Engineers restored it by 2:25 AM Pacific. That service's customers recovered over the next 15` |
| 82 | The TCP standard has a client keep retrying a connection attempt for at least three minutes, unless the application gives up sooner | The connection never opens | supported | RFC 9293 section 3.8.3: "R2 for a SYN segment MUST be set large enough to provide retransmission of the segment for at least 3 minutes (MUST-23). The application can close the connection ... sooner" | none |
| 83 | A call with no time limit of its own can hang for minutes | The connection never opens | own inference | Labelled; follows from claim 82 | none |
| 84 | Shopify described a near miss in 2021; an old root certificate expired at 10:00 | The handshake fails | supported | Shopify: "almost led to a global outage"; "the root certificate was set to expire at 10:00 a.m. Eastern Standard Time" on 30 September 2021 | none |
| 85 | A root certificate is one of the certificates that others are trusted through | The handshake fails | supported | HPBN ch. 4, "Chain of Trust and Certificate Authorities" | none |
| 86 | A library many internal services used carried its own list of trusted roots, about six years old | The handshake fails | supported | Shopify: the library "is heavily used"; "the version of the root certificate store in the library is six years old" | none |
| 87 | New connections failed the check; existing ones kept working, since the check happens only at set-up | The handshake fails, self-check 3 | supported | Shopify: "TLS validation ... is only performed while initializing the connection, but the trust is maintained for the duration of that connection" | none |
| 88 | Errors appeared at 10:15, only where a deployment restarted servers; freezing deployments contained it | The handshake fails | supported | Shopify: "At 10:15 am that same day, our monitors started complaining"; connections broke only "because of Kubernetes pods being recreated"; locking deployments "allowed us to avoid cycling Kubernetes pods" | none |
| 89 | The HTTP standard lets either side close a connection at any time; a server can close an idle one as the client sends on it | A reused connection closes | supported | RFC 9112 section 9.5: "A client, server, or proxy MAY close the transport connection at any time. For example, a client might have started to send a new request at the same time that the server has decided to close the 'idle' connection". The idempotency page exists with the title given | none |
| 90 | 502: invalid response from the server behind; 504: none in time; 503: overloaded or down for maintenance | The proxy answers | supported | RFC 9110 sections 15.6.3 to 15.6.5 | none |
| 91 | If every thread waits on one slow dependency none is left; "Vedagiri calls this thread pool starvation" | The application runs out | supported with a wording fix | She names the term for one case: "thread pool starvation. Here, if an application is using just one thread pool for the entire journey, it has a good potential to bring the system down". The sentence about one slow dependency is our gloss | `Vedagiri calls this thread pool starvation.` becomes `Vedagiri calls this thread pool starvation, when one pool serves the whole request.` |
| 92 | A database refuses connections beyond its limit | The application runs out | supported | Manual: `max_connections` "Determines the maximum number of concurrent connections" | none |
| 93 | PostgreSQL wiki: past a point, more active connections make the database slower | The application runs out | supported | Wiki: "throughput starts to fall off due to the overhead from that contention" | none |

### Going deeper, self-checks, further reading

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 94 | TLS 1.3 lets a returning client send data in its first message | Going deeper | supported | RFC 8446 section 2.3; Sullivan, "0-RTT resumption" | none |
| 95 | The standard says this gives up some security: a copied first message can be sent again | Going deeper | supported | RFC 8446 section 1.2: "saving a round trip at connection setup for some application data, at the cost of certain security properties"; section 2.3 on replay | none |
| 96 | "Cloudflare's rule" is to put only requests that change nothing on the server into it | Going deeper | supported with a wording fix | Sullivan gives it as advice to a client, not as a rule of the company: "As a client, you can try to protect against this by only putting 'safe' requests into the 0-RTT data" | `Cloudflare's rule is` becomes `Cloudflare's advice is` |
| 97 | Grigorik quotes Mike Belshe: above about 5 Mbps more bandwidth gave single-digit percentage gains; each 20 ms off the round trip improved load time in a straight line; chart not seen | Going deeper | supported | HPBN ch. 10: "once the available bandwidth exceeds 5 Mbps, we are looking at single-digit percent improvements"; "for every 20 millisecond improvement in latency, we have a linear improvement" | none |
| 98 | The Google study covers more than 10,000 kinds of call over 23 months | Going deeper | supported | Paper, section 1: "collected over a period of 23 months"; "over 10,000 different unique RPC methods" | none |
| 99 | Everything outside the server's own work averaged 2.0% of the total | Going deeper | supported | Section 3.2: "the average tax is only 2.0% of the total completion time" | none |
| 100 | For the tenth of methods with the highest overhead, the median was 38% | Going deeper | supported | Section 3.2: "For the 10% of methods with the highest overheads, the median RPC tax is 38%" | none |
| 101 | The server's work includes waiting for onward calls; the study separates transport from application, not computing from waiting | Going deeper | supported | Section 2: "waiting for application processing and waiting for the responses from nested RPCs are the same, as the nesting is invisible to the caller" | none |
| 102 | The wiki's starting point: twice the core count plus the number of disks | Going deeper | supported | Wiki: "((core_count * 2) + effective_spindle_count)" | none |
| 103 | "It dates from before solid-state drives and says it needs tuning" | Going deeper | not supported | The wiki mentions SSDs: "There hasn't been any analysis so far regarding how well the formula works with SSDs". The page was last edited on 14 March 2014. The tuning half is right: "you should probably try incremental adjustments with your production system" | `It dates from before solid-state drives and says it needs tuning.` becomes `It was not analysed for solid-state drives and needs tuning.` |
| 104 | HikariCP is a connection pool library; its page argues for a small pool with threads waiting for a connection | Going deeper | supported | HikariCP README: "a 'zero-overhead' production ready JDBC connection pool". Pool-sizing page: "You want a small pool, saturated with threads waiting for connections" | none (see claim 43 for the reworded opening) |
| 105 | "Its evidence is a video we could not watch" | Going deeper | supported with a wording fix | The page also rests on a PostgreSQL benchmark chart ("You can see in the above PostgreSQL benchmark that TPS rates start to flatten out at around 50 connections"). The ledger row already says both were not seen | `Its evidence is a video we could not watch.` becomes `Its evidence: a video and a chart, neither seen.` |
| 106 | Self-check 1 | Check yourself | supported | Matches claim 3 | none |
| 107 | Self-check 2: about 170 ms; 3 × 170 = 510 ms; 170 ms when reused | Check yourself | supported with a wording fix | Azure: 167 to 176 between Southeast Asia and western Europe. 3 × 170 = 510 holds. Same loose wording as claim 69 | `510 ms before the server does any work` becomes `510 ms, not counting the server's work` |
| 108 | Self-check 3: checks happen only at set-up; a deployment forced new connections; stop restarting, then fix the certificate or the trusted roots | Check yourself | supported | Shopify, as claims 87 and 88. The fix is Shopify's own response, not ours: see ledger finding 4 | none in the body |

Further reading picks were checked with the ledger: titles, authors, links,
"50 minutes" (the page states 49:52) and the statements of what was read all
match. Reading times are marked as estimates and are consistent with the
word counts of the texts.

## Word budget of the fixes

Body fixes, in words: claim 18, 0 (heading plus 1, sentence minus 1);
claim 21, plus 2; claim 34, plus 1; claim 43, plus 2; claim 45, plus 2;
claims 61, 69, 96, 105, 0; claim 72, plus 2; claim 81, plus 3; claim 91,
plus 6; claim 103, minus 1; claim 107, minus 1. Net: plus 16, inside the
23 available. No cut is needed.

## Ledger findings

1. **Access levels match the research log** for every row. Nothing on the
   page rests on `model memory` or `secondary summary` alone. No talk is
   implied to have been watched: the Vedagiri pick says "did not watch it"
   under a "Watch" link, and the Sources section says no video was watched.
2. **Azure row: name the regions.** The four ranges hold only for East US;
   West US and West US 2; West Europe, North Europe and UK South; Southeast
   Asia; Australia East. Other regions in the same areas differ (France
   Central to East US is 87). Change "Used for" from `The table of medians`
   to `The table of medians, both directions, for East US; West US and West
   US 2; West Europe, North Europe and UK South; Southeast Asia; Australia
   East`.
3. **Two reused figures: now re-read.** The Dean slides and the napkin-math
   README were opened again today by the fact checker and both figures
   hold (claims 71 and 72). The rows may now read: Dean, `slides read;
   re-read by the fact checker on 2026-12-24`; napkin-math, `partial read
   by the fact checker on 2026-12-24: the numbers table and its notes;
   full text read for the earlier page`. The current wording is honest as
   it stands.
4. **"Our own reasoning", item listed as ours but stated by a source.**
   "The fix suggested in the third self-check answer" is what Shopify did:
   it locked deployments, then replaced the bundle of root certificates.
   Replace the item with `- The third self-check question. Its answer
   follows what Shopify did.`
5. **"Our own reasoning", items missing.** Add: `- That the order in
   Google's book is the usual one.` (claim 10) and `- The reading of
   Vedagiri's 20 ms as working time, and the names of the two terms in her
   rule.` (claim 45). If the reword in claim 18 is not taken, also add
   `- That the address is usually already cached. No source we read
   measures how often.` All other items in the list were checked in both
   directions and hold: no listed source states them, and nothing credited
   to a source on the page is ours, apart from claims 43, 45, 91 and 96,
   which have fixes above.
6. **A claim rests on pages not in the ledger.** "No cloud provider we
   read publishes a figure" depends on an AWS page and two console-tool
   pages that the research log records and the ledger omits. Add a row:
   `Amazon Web Services, Regions and Availability Zones
   (https://aws.amazon.com/about-aws/global-infrastructure/regions_az/),
   undated; partial read: the Availability Zones paragraph; used for: no
   published figure inside a region`. Either add the two console-tool pages
   from the research log as well, or narrow the sentence to the pages
   listed.
7. **Dates in three rows.** The PostgreSQL wiki page is not undated: it
   says "last edited on 14 March 2014". Gregg's page is not undated: it
   says "Last updated: 27-Dec-2017". The SRE book page shows "Copyright
   2017 Google"; the row's 2016 is the print year and is not on the page.
   Suggested: `last edited March 2014`; `last updated December 2017`;
   `2016 (the online edition says 2017)`.
8. **HikariCP author.** The wiki page shows only the account name
   "brettwooldridge"; the research log says the name was taken from the
   address. Harmless, but the row could say `HikariCP wiki (repository of
   Brett Wooldridge)`.
9. **Sources tried and not opened** (Cloudflare's learning pages, Epic
   Games, Ericsson): as the log records. I did not try them again, and
   nothing on the page rests on them.

## Honesty rules

- No copied text beyond short marked phrases ("The application dominates",
  "a few hundred milliseconds"). No copied figures: both diagrams are the
  project's own.
- No invented numbers. The page gives no figure for an uncached DNS lookup,
  for the waiting share of a request, for opening a database connection, or
  for the event-loop model, all of which it says it could not source.
- Numbers carry their conditions except where a fix above adds one
  (claims 34, 61, 72, 81, and the regions in ledger finding 2).
- All three incidents are first-party accounts.

## Link findings

All 28 external addresses in "Read or watch next" and "Sources" answered
HTTP 200 today and show the title, author and date the page gives, with the
date corrections in ledger finding 7. Internal links resolve:
`../decisions/estimate-load.md`, `../decisions/choose-slos.md`,
`../decisions/timeouts-and-retries.md`, `../decisions/idempotency.md`,
`../foundations/what-is-system-design.md`, and both SVG files under
`content/assets/one-request/`. Link text matches each target's title (the
choose-slos and timeouts titles are shortened to their question).

## What I could not check, and why

- Charts and pictures in the sources (the Belshe chart, the paper's
  figures 10 to 13, the HikariCP chart, Slack's diagrams) and all video:
  not seen. The page says so.
- The spoken talk behind the Vedagiri transcript, and her slides. The
  terms of her rule may be named on a slide; the transcript does not name
  them (claim 45).
- The two console-tool documentation pages behind claim 70: their
  addresses are not recorded.
- Whether today's resolvers wait 2 to 5 seconds: the page says it did not
  check, and neither did I.
- How the site renders the SVG files: they were read as text only.
