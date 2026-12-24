# Research notes: "What happens to one request?" (talks, videos and incidents)

Researcher pass over conference talks and first-party incident reports for step 9 of the path
(slug `one-request`). Written sources are in `written-sources.md` and are cross-referenced here
as S-rows. Date of access for every URL: 2026-12-24.

**The honest limit.** No video or audio was watched or listened to. The strongest level reached
for a talk here is a partial read of an official transcript.

**How sources were read.** Each page was downloaded with a plain request and its text (converted
with `w3m -dump`) was read directly, not through a summarising tool. Two web searches were used
only to find candidates; nothing is cited from a search digest. Where a site refused the request
the source is logged `could not access` and no other route was tried.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Quotations are **for the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "From Fan-Out to Fast: Sub-100ms API Design in Distributed Systems" | Saranya Vedagiri (staff engineer, eBay, per the page's bio) | "Recorded at" QCon London; the page is dated 27 Nov 2026; the conference year is not stated beside the talk | https://www.infoq.com/presentations/sub-100ms-latency-distributed-systems/ | 49:52 (stated on the page) | partial read | Raw text of InfoQ's official transcript. Read: the summary and bio, the opening, "Chapter 1: Latency Budgets", the start of "Chapter 2: The Request Journey", the passage on thread-pool sizing and Little's Law, and one answer from the questions. The rest of the transcript (caching, circuit breakers, most of the questions) was not read. Video not watched; slides not opened. |
| T2 | "Keeping the Balance: Load Balancing Demystified" | Murali Suriar (Google) and Laura Nolan | USENIX LISA18, 31 Oct 2018, Nashville | https://www.usenix.org/conference/lisa18/presentation/suriar | 45-minute slot (11:00 to 11:45 on the programme) | abstract only | Raw text of the USENIX presentation page: title, speakers, time slot, abstract, speaker bios. The page offers a download; neither slides nor video were opened. |
| T3 | "Designs, Lessons and Advice from Building Large Distributed Systems" and "Software Engineering Advice from Building Large-Scale Distributed Systems" | Jeff Dean | LADIS 2009 keynote; Stanford talk 2009 | Logged in `research/estimate-load/talks-and-incidents.md` | not stated | slides read (by the earlier researcher) | Not re-opened in this session. I read that page's notes today and reuse its figures: 0.5 ms round trip within a data centre, 150 ms California to the Netherlands and back. |
| T4 | Oracle Real-World Performance group demonstration of connection pool size | not captured | not captured | Linked from the HikariCP pool-sizing page (S21 in the written notes) as a video of about ten minutes | about 10 minutes per S21 | secondary summary | Only S21's two-sentence description of it was read. Existence, title and speaker were not confirmed on an official page. **Discarded as a source**; kept here as a lead only. |

### Incident reports (first-party)

| ID | Title | Author, organisation | Date of post | URL | Access level | How it was read |
|----|-------|----------------------|--------------|-----|--------------|-----------------|
| I1 | "The Case of the Recursive Resolvers" (Slack's DNSSEC rollout outage of 30 Sep 2021) | Slack Engineering (authors not captured) | 29 Nov 2021 | https://slack.engineering/what-happened-during-slacks-dnssec-rollout/ | partial read | Raw text, about 3,800 words. Read: the summary, the three rollout attempts, the rollback and its effect, the recovery decisions, and the opening of the root-cause section (the wildcard record finding). Not read line by line: the later debugging detail and the closing lessons. Screenshots and diagrams not seen. |
| I2 | "That Old Certificate Expired and Started an Outage. This is What Happened Next" | Raphaël Beamonte, Shopify Engineering | 12 Jan 2022 (incident 30 Sep 2021) | https://shopify.engineering/that-old-certificate-expired-and-started-an-outage-this-is-what-happened-next | full text read | Raw text of the whole article, about 1,900 words with page furniture. Code snippets shown as images were not seen. |
| I3 | "More details about the October 4 outage" | Santosh Janardhan, Facebook (Meta) Engineering | 5 Oct 2021 | https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/ | full text read | Raw text of the whole post, a short article. |
| I4 | "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region" (event of 19 and 20 Oct 2025) | Amazon Web Services | undated on the page beyond the event dates | https://aws.amazon.com/message/101925/ | partial read | Raw text. Read: the opening summary and the whole DynamoDB section (DNS management design, the race, recovery times). The EC2 and Network Load Balancer sections were only skimmed for times. |
| I5 | "Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region" (event of 25 Nov 2020) | Amazon Web Services | undated beyond the event date | https://aws.amazon.com/message/11201/ | partial read | Raw text. Read: the first half, from the opening to the restart and the first lessons for Kinesis. The sections on other affected services were not read. |

### Failed fetches and discarded candidates

| Candidate | Why it was wanted | Outcome |
|---|---|---|
| Epic Games, incident report of 6 April 2021 (an expired certificate) | The best-known first-party certificate-expiry report | `could not access`: HTTP 403 on the page tried. A second Epic postmortem page also returned 403. Not retried by any other route. Nothing about it is stated here. |
| Ericsson press release, December 2018 (software issue with an expired certificate affecting mobile networks) | First-party statement of a certificate expiry taking networks down | `could not access`: HTTP 403. |
| Cloudflare blog, incident of 14 July 2025 on its public resolver | A DNS-resolver outage | Fetched (HTTP 200) but not read; not used. |
| GitLab runbooks, "Life of a Web Request" | A first-party walk through one request | Fetched, but the text dump was dominated by site navigation and the body was not read. Not used. A lead for the writer if a second request-path source is wanted. |
| Third-party analyses of certificate and DNS outages (monitoring vendors, personal blogs) that appeared in search results | n/a | Not opened: not first-party. |
| A conference talk for the SOSP 2023 RPC paper (S23) | Would pair with the paper | Not searched for. The paper itself was read in part. |

Gate note: two incident reports at `full text read`, three at `partial read`; one talk at
`partial read` of its transcript, one at `abstract only`. Talks are thin for this page. The
subject is covered far better by written sources (the free book and the RFCs) than by any talk
I could reach.

---

## 2. What each accessed source teaches

### T1, Vedagiri at QCon London (transcript, read in part)

- The talk treats a request as a route with a budget per hop: edge, gateway (authentication and
  throttling), application logic, data access, and a buffer. The speaker's example split for a
  target under 100 ms is 10 ms for the edge, 5 ms for the gateway, 30 ms for application logic,
  and 10 to 15 ms of buffer; the data-access figure is on a slide and not in the lines I read.
  `[verified: read in source]` These are one practitioner's example allocation, not measurements.
- Where latency hides: in the network hop, which carries "the TLS handshake, the connection
  pools, we have DNS lookups". Her advice is that removing a hop saves more than rewriting code.
  `[verified: read in source]`
- Serialisation on the way back is a cost teams forget: the application logic is fast but the
  response still has to be encoded. `[verified: read in source]`
- Thread pools: for CPU-bound work, about as many threads as cores; for work that waits on
  input and output, more, by the rule cores times (1 plus wait time over service time). Her
  example: 8 cores, 80 ms waiting and 20 ms of work gives about 40 threads.
  `[verified: read in source]`
- Little's Law for concurrency: 50 ms latency at 500 requests a second means about 25 requests in
  flight. `[verified: read in source]`
- She names "thread pool starvation" as a way one slow dependency takes down a service when one
  pool serves the whole request path. `[verified: read in source]`
- This is a tier 2 practitioner talk. It supports the shape of the page (hops, budgets, waiting)
  and gives a beginner-friendly watch option. Its numbers are illustrations.

### T2, Suriar and Nolan at LISA18 (abstract only)

- The abstract opens by asking whether you can explain "the entire path that an IP packet takes
  from your users to your binary", and says the talk covers three kinds of load balancing:
  network, naming (DNS) and application. `[verified: read in source]` (abstract only).
- Nothing about the talk's content beyond the abstract is known to me. It can be listed as a
  watch-next pick on the strength of the abstract and the venue, and the ledger must say
  "abstract only, not watched".

### T3, Dean's slides (reused)

- See the `estimate-load` notes. Reused figures: 0.5 ms for a round trip within a data centre and
  150 ms for California to the Netherlands and back, both from 2009 slides with no measurement
  conditions. Not re-read today.

---

## 3. Real incidents

Each is a case where one hop on the path of a request took a system down or nearly did.

### I1. Slack, 30 September 2021: a DNS record cached for a day (name resolution)

- **What happened.** While turning on DNSSEC (signed DNS answers) for its main domain, Slack saw
  resolution failures, rolled back, and made things much worse. The outage "impacted less than 1%
  of our online user base, and lasted for 24 hours". `[verified: read in source]`
- **Mechanism.** The team first removed the delegation-signer (DS) record at the registrar,
  believing that record was never cached. It was: the parent zone tells resolvers to cache it
  "for 24h by default (non modifiable by zone owners)". They then removed the signing keys from
  their own zone. Resolvers that still held the cached DS record expected signed answers, got
  unsigned ones, and returned failure (SERVFAIL) for every lookup of the domain.
  `[verified: read in source]`
- **Why recovery was slow.** Nothing could shorten the cached record's life. Slack asked large
  resolver operators to flush their caches by hand; one large public resolver capped that TTL at
  6 hours; a long tail of smaller resolvers had to wait it out. `[verified: read in source]`
- **Original trigger.** A bug in how their DNS provider answered signed queries for a wildcard
  record whose type did not exist, which they had not tested because no other domain of theirs
  had a wildcard. `[verified: read in source]` (opening of the root-cause section only).
- **Fix and lesson for the page.** A TTL is a promise you cannot take back: a wrong answer, once
  cached, lives until it expires, and some TTLs are set by a party you do not control.
  `[derived]` from the account.

### I2. Shopify, 30 September 2021: an expired root certificate, hidden by connection reuse (TLS set-up and keep-alive)

- **What happened.** Let's Encrypt's old root certificate expired at 10:00 that morning. Shopify's
  public edge was ready. At 10:15 monitors reported certificate errors between Shopify's own
  internal services. The author calls it a near miss that "almost led to a global outage of our
  platform". `[verified: read in source]`
- **Mechanism.** An HTTP client library used indirectly by many services carried its own bundled
  list of trusted root certificates, about six years out of date. It trusted neither the expired
  old root nor the new one, so new connections failed certificate validation.
  `[verified: read in source]`
- **Why it took fifteen minutes to appear, and why only some servers broke.** For checking: "TLS
  validation ... is only performed while initializing the connection, but the trust is maintained
  for the duration of that connection". Existing keep-alive connections kept working. Failures
  began only where a deployment recreated containers, which forced new connections and new
  handshakes. `[verified: read in source]`
- **What contained it.** The first response was to freeze deployments, which stopped containers
  being recycled; only the canary servers of the main application were affected. Side effects
  elsewhere: product recommendations not shown, order confirmations delayed for a short period.
  `[verified: read in source]`
- **Fix.** A fork of the library with a current certificate bundle, rolled out by automated pull
  requests, and tracking of root-certificate changes afterwards. `[verified: read in source]`
- **Lesson for the page.** This single incident shows three facts about the path at once: the
  certificate is checked at connection set-up only; a reused connection skips that check and so
  can hide a fault; and anything that forces new connections (a deploy, a restart) reveals it
  all at once. `[derived]`

### I3. Facebook, 4 October 2021: the name servers withdrew themselves (name resolution and routing)

- **What happened.** A maintenance command meant to assess backbone capacity "unintentionally
  took down all the connections in our backbone network"; an audit tool that should have stopped
  it had a bug. `[verified: read in source]`
- **Mechanism at the DNS hop.** Facebook's authoritative DNS servers are designed to stop
  announcing their network routes when they cannot reach the data centres, as a health signal.
  With the whole backbone gone they all withdrew at once. For checking: "our DNS servers became
  unreachable even though they were still operational". The rest of the internet could not look
  up Facebook's names. `[verified: read in source]`
- **Why recovery was slow.** The loss of DNS also broke internal tools, and remote access was
  down, so engineers had to go on site through physical security. Services were then brought
  back gradually to avoid a surge. `[verified: read in source]` The post gives no duration.
- **Lesson for the page.** The first hop is shared by everything, including your own tooling; a
  safety mechanism at that hop (withdraw when unhealthy) turned a partial fault into a total one.
  `[derived]`

### I4. AWS DynamoDB, 19 to 20 October 2025: an empty DNS record (name resolution)

- **What happened.** From 11:48 PM to 2:40 AM (Pacific) DynamoDB's API in one region returned
  errors; later knock-on failures in other services lasted until the afternoon.
  `[verified: read in source]`
- **Mechanism.** A "latent race condition" in the automation that manages DynamoDB's DNS records:
  a delayed worker applied an old plan over a newer one, and a clean-up step then deleted that
  old plan as stale, which removed every address for the regional endpoint and left the system
  unable to repair itself. Result: "an incorrect empty DNS record for the service's regional
  endpoint". Every client that needed to connect "immediately began experiencing DNS failures".
  `[verified: read in source]`
- **Recovery and caching.** Operators fixed the record by hand; DNS information was restored by
  2:25 AM, and customers recovered "as cached DNS records expired between 2:25 AM and 2:40 AM".
  `[verified: read in source]` So the tail of the outage was set by resolver caches, the same
  TTL effect as I1 at a much shorter scale. `[derived]`

### I5. AWS Kinesis, 25 November 2020: an operating-system thread limit (the application waiting on threads)

- **What happened.** Adding a small amount of capacity to the front-end fleet of the Kinesis
  streaming service led to hours of errors in one region; first alarms at 5:15 AM, back to
  normal at 10:23 PM (Pacific). `[verified: read in source]`
- **Mechanism.** Each front-end server keeps one operating-system thread for every other server
  in the fleet. The added servers pushed every server over "the maximum number of threads allowed
  by an operating system configuration", so servers could not finish building the routing data
  they need and could not route requests. `[verified: read in source]`
- **Why recovery was slow.** The fix needed a restart of a fleet of "many thousands of servers",
  which could only be brought back "at the rate of a few hundred per hour" because start-up work
  competes with serving requests. `[verified: read in source]`
- **Fix stated.** Larger servers so that fewer are needed (fewer threads each), and alarms on
  thread use, and testing a higher operating-system thread limit. `[verified: read in source]`
- **Lesson for the page.** Threads are a finite resource with a hard limit set outside the
  application; a design where thread count grows with fleet size fails at a size nobody chose.
  `[derived]` A weaker fit to "one request" than I1 to I3: it is about a server's own resources,
  not a hop the request crosses. Use only if the page needs an example for thread limits.

---

## 4. Numbers

| Number | Source | Date | Context |
|---|---|---|---|
| Outage of 24 hours affecting under 1% of online users | I1 | incident 30 Sep 2021 | Slack's own summary. |
| DS record cached 24 hours by the parent zone; one public resolver caps it at 6 hours | I1 | 2021 | As Slack found during the incident. |
| Three-hour "soak time" before publishing the DS record | I1 | 2021 | |
| Root certificate expiry 10:00, first internal errors 10:15 | I2 | 30 Sep 2021 | Times as the article gives them. |
| Bundled root list in the client library about six years old | I2 | 2021 | |
| Let's Encrypt certificates "expire after three months" | I2 | 2021 | As stated then; the current lifetime was not checked. |
| DynamoDB API errors 11:48 PM to 2:40 AM; DNS restored 2:25 AM; caches expired 2:25 to 2:40 AM | I4 | 19 to 20 Oct 2025 | Pacific time, one region. |
| Kinesis: alarms 5:15 AM, root cause confirmed 9:39 AM, normal 10:23 PM; fleet restarted at a few hundred servers an hour | I5 | 25 Nov 2020 | Pacific time, one region. |
| Example budget for a 100 ms request: edge 10 ms, gateway 5 ms, application 30 ms, buffer 10 to 15 ms | T1 | talk page dated 27 Nov 2026 | A speaker's illustration, not a measurement. Data-access share not in the lines read. |
| Thread-count rule: cores x (1 + wait time / service time); 8 cores, 80 ms and 20 ms gives about 40 | T1 | 2026 | Spoken example. |
| 0.5 ms within a data centre; 150 ms California to the Netherlands and back | T3 | 2009 | Reused from the `estimate-load` notes; not re-read. |

No number in this file was read only through a tool's digest.

---

## 5. Watch or read next

Nothing here was watched. Say so on the page.

**Beginner friendly**

1. Shopify Engineering, "That Old Certificate Expired and Started an Outage" (I2), a short
   article of under 2,000 words. One incident that shows where the certificate check sits and
   what connection reuse hides. Read in full.
2. Saranya Vedagiri, "From Fan-Out to Fast: Sub-100ms API Design in Distributed Systems" (T1),
   49:52 with a transcript. A request as a chain of hops each with a time budget. Transcript read
   in part; video not watched.
3. Murali Suriar and Laura Nolan, "Keeping the Balance: Load Balancing Demystified" (T2), a
   45-minute slot at LISA18. The path from user to server through every layer of load balancing.
   Abstract only; not watched.

**Senior**

4. Slack Engineering, "The Case of the Recursive Resolvers" (I1), about 3,800 words. How DNS
   caching turns a rollback into a day-long outage. Read in part.
5. AWS, summary of the DynamoDB disruption of October 2025 (I4), a long report; the DynamoDB
   section is the part to read. A race in DNS automation and recovery paced by cache expiry.
   Read in part.

---

## 6. Open items for the fact checker

1. I1: confirm "less than 1%" and "24 hours", the 24-hour DS TTL and the 6-hour cap, and that the
   wildcard-record bug is the stated root cause (I read only the opening of that section).
2. I2: confirm the 10:00 and 10:15 times and the sentence on when TLS validation happens.
3. I3: the post gives no outage duration; the page must not state one from memory.
4. I4: confirm the event times and the sentence on cached DNS records expiring.
5. I5: confirm the event times (5:15 AM, 9:39 AM, 10:23 PM) and the thread-limit sentence.
6. T1: the conference year is not stated beside the talk; the page date is 27 Nov 2026. The
   data-access budget figure was not in the lines read.
7. T2: abstract only. Any claim about what the talk says beyond the abstract is unsupported.

## 7. Could not source

- **A first-party report of a public outage caused purely by an expired serving certificate.**
  The two best-known candidates (Epic Games, April 2021; Ericsson, December 2018) refused the
  request with HTTP 403. I2 is a near miss caused by an expired root in a stale trust store,
  which is first-party and read in full, and is the certificate case available to the page.
- **A first-party incident where a database connection limit or pool exhaustion took a system
  down.** Not found in the time available. I5 (a thread limit) is the nearest and is a loose fit.
- **A first-party incident at the TCP connection set-up hop** (for example port or connection
  table exhaustion at a load balancer). Not looked for beyond the searches above.
- **Any talk at `transcript read`.** One transcript was read in part; no talk was read in full.
- **A talk by Ilya Grigorik** to pair with the book. Not searched for; the book is free and was
  read directly.
- **The Oracle pool-sizing demonstration** (T4): not confirmed, not watched.
