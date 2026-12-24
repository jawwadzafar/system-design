# Research notes: "How should a call fail? Timeouts, retries and backoff" (talks and incidents)

Researcher pass over conference talks and first-party incident reports. Written sources are in
`written-sources.md` in the same folder. Date of access for every URL: 2026-12-24.

**The honest limit.** No video was watched or listened to. The one talk used was read as the
official transcript on InfoQ. Incident reports were downloaded with ordinary requests and their
text (converted with `w3m`) was read directly, not through a summarising tool. Charts in those
reports are images and were not seen.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|--------|------|--------------|-----------------|
| T1 | Timeouts, Retries and Idempotency In Distributed Systems | Sam Newman | QCon London 2025 (talk given Wednesday 9 April 2025 per the conference page; InfoQ page dated 20 Aug 2025) | 2025 | https://www.infoq.com/presentations/distributed-systems-resiliency/ | 50:50 (stated on the InfoQ page) | 2 | transcript read | Raw text of the official InfoQ transcript, whole talk and Q&A. Video not watched; slides not seen, so references to "this diagram" could not be checked. |
| T1a | Conference abstract for T1 | Sam Newman | QCon London | 2025 | https://qconlondon.com/presentation/apr2025/timeouts-retries-and-idempotency-distributed-systems | not stated | 2 | abstract only | Raw text of the abstract; used only to confirm title, speaker, event and date. |
| T2 | Try again: The tools and techniques behind resilient systems (ARC403) | Marc Brooker | AWS re:Invent 2024 | 2024 | Official URL not located. A web search returned only a third-party course listing and an unofficial slide summary. | not stated on any page I opened | 2 | secondary summary | Search-result digest only. Existence rests on the library survey's earlier confirmation and on that digest. Nothing from this talk supports a claim. |
| T3 | Metastable Failures in the Wild | Huang, Magnusson, Muralikrishna, Estyak and others | USENIX OSDI '22 | 2022 | https://www.usenix.org/conference/osdi22/presentation/huang-lexiang | not stated | 1 | abstract only | Raw text of the abstract on the USENIX page. The paper PDF, slides and video were not opened. |
| I1 | Incident Summary: 2017-03-16 | Square (author names not captured) | Square developer blog, post dated 17 March 2017 | 2017 | https://developer.squareup.com/blog/incident-summary-2017-03-16/ | n/a | 1 | partial read | Raw text: summary header, the timeline from 9:55 to about 12:00, and the action items. Not read: support-side entries in full, closing sections. One chart not seen. |
| I2 | Summary of the Amazon EC2 and Amazon RDS Service Disruption in the US East Region | AWS | AWS post-event summary, dated 29 April 2011 | 2011 | https://aws.amazon.com/message/65648/ | n/a | 1 | partial read | Raw text: the passages on the network change, the "re-mirroring storm", control-plane thread starvation, the two worsening factors, and the remediation paragraphs on retry and timeout logic. Not read: recovery narrative, RDS impact, customer credits. |
| I3 | Summary of the AWS Service Event in the Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary, dated 10 December 2021 | 2021 | https://aws.amazon.com/message/12721/ | n/a | 1 | partial read | Raw text: the whole "Issue Summary" (three paragraphs). Not read: the per-service impact sections. |
| I4 | A deep dive into Cloudflare's September 12, 2025 dashboard and API outage | Tom Lianza, Joaquin Madruga | Cloudflare blog | 2025 | https://blog.cloudflare.com/deep-dive-into-cloudflares-sept-12-dashboard-and-api-outage/ | "5 minute read" (stated on the page) | 1 | full text read | Raw text of the whole post. Three charts not seen. Title confirmed in the page text. |
| D1 | Summary of the Amazon DynamoDB Service Disruption (September 2015) | AWS | AWS post-event summary | 2015 | URL recalled from memory | n/a | 1 | could not access | The remembered URL returned 404 on three attempts. Not searched further. Supports no claim. |
| D2 | Summary of the Amazon Kinesis Event in the Northern Virginia Region | AWS | dated 25 November 2020 | 2020 | https://aws.amazon.com/message/11201/ | n/a | 1 | discarded | Fetched and keyword-searched for retry, backoff and timeout. No retry mechanism is described. Not used. |
| D3 | Slack's Outage on January 4th 2021 | Slack Engineering | Slack engineering blog | 2021 | https://slack.engineering/slacks-outage-on-january-4th-2021/ | n/a | 1 | discarded | Fetched and keyword-searched. Retries are mentioned once, as part of recovery, not as a cause. Not used. |
| D4 | AWS post-event summaries for June 2023 (Lambda) and October 2025 (DynamoDB) | AWS | AWS | 2023, 2025 | https://aws.amazon.com/message/061323/ and https://aws.amazon.com/message/101925/ | n/a | 1 | discarded | Fetched and keyword-searched only. The matches were not about client retry behaviour. Not read further, not used. |
| D5 | "5 Critical Lessons for Building Resilient Systems at Scale" (AWS re:Invent 2023) | three AWS operational leaders (names not captured) | AWS video page | 2023 | https://aws.amazon.com/video/watch/d9100b68abe/ | not captured | 2 | abstract only | Opened while looking for T2; it is a different talk. Its page description lists retries among five topics. Not used for any claim. |

No transcript was found for T2. The owner can raise T2's level by watching it.

---

## 2. What each accessed source teaches

### T1. Sam Newman, QCon London 2025 (transcript read)

A beginner-level talk. It is tier 2: a practitioner's teaching, not primary evidence.

- Frames the whole subject as three ideas: timeouts ("giving up"), retries ("trying again") and
  idempotency (making the retry safe). `[verified: read in source]`
- Why not wait forever: waiting holds resources (connections, threads, CPU), even with
  non-blocking I/O, and someone upstream, often a person, is waiting too. A timeout is mostly a
  way to control resource use. `[verified: read in source]`
- Too short a timeout gives up on calls that would have worked, wasting the work, and it compounds
  if followed by a retry. Too long raises resource contention and makes the system feel slow.
  `[verified: read in source]`
- His method for choosing a timeout: (1) measure normal behaviour as a histogram of successful
  response times, since averages are useless for this; (2) overlay what users will tolerate, and
  let user patience override a more generous technical limit; (3) keep timeouts in configuration
  so they can be changed without a redeploy. `[verified: read in source]`
- Rule of thumb he offers: if all calls normally finish within 250 ms and the timeout is 1 s, cut
  it in half. `[verified: read in source]` This is a speaker's heuristic with no data behind it.
- He questions using the 99th percentile for timeouts by default, because the tail is often real
  users. `[verified: read in source]`
- A timeout puts the health of the whole system above the success of one request.
  `[verified: read in source]`
- A wide spread of normal latency forces long timeouts; if one endpoint mixes cheap and expensive
  operations, split it so each can have its own timeout. `[verified: read in source]`
- In the Q&A he says a client-side timeout does not show that the server is unhealthy, since the
  cause can be local to the client, and that a team's published 99th-percentile SLO is a fair
  starting point for a caller's timeout. `[verified: read in source]`
- Retries make sense because many faults are transient: his example is a request routed to an
  instance that was just killed for running out of memory while healthy instances remain.
  `[verified: read in source]`
- Limit the number of retries, and keep that limit in configuration too. A client's retry limit is
  a simple form of rate limiting; servers still need their own load shedding.
  `[verified: read in source]`
- Fixed delays make clients return in waves that push each spike higher. Adding randomness
  ("jitter") spaces the retries out. `[verified: read in source]` He describes two graphs I could
  not see.
- A caution on plain exponential backoff: starting at 500 ms it reaches multi-second gaps quickly
  and can exceed the overall time budget, so growth is often made gentler. `[verified: read in
  source]`
- His closing guide for how many retries: the overall budget of how long the user will wait.
  `[verified: read in source]`
- On safety: when no response arrives, "not processed" and "processed but the reply was lost" look
  identical to the client, which is why a retry can pay twice. `[verified: read in source]`
  Mechanics (request IDs, fingerprinting) belong to the `idempotency` page.
- He names, without covering, the next topics: flaws of circuit breakers, client-side rate
  limiting, load shedding and backpressure. `[verified: read in source]`
- He retells the Square incident (I1). His retelling matches the first-party report on the key
  facts (500 retries, no gap, restarts did not help). `[verified: read in source]`

### T3. Metastable Failures in the Wild, OSDI '22 (abstract only)

- The abstract says the authors studied public incident reports and present 22 metastable failures
  from 11 organisations, and that at least 4 of 15 major AWS outages in the preceding decade were
  metastable failures. `[verified: read in source]` (abstract text only; the paper's method and
  list were not read, so these counts must not be used for more than "the authors report").

### T2. Marc Brooker, re:Invent 2024 (secondary summary)

- Nothing verified. A search digest says the session covers retries, circuit breakers, tail
  latency and simulation. `[unverified: memory]` plus digest. It is listed in section 5 only as an
  unwatched pointer.

---

## 3. Real incidents

All four are first-party accounts.

### I1. Square, 16 March 2017: retries with a high limit and no backoff

- **What happened.** A service outage for all merchants from 10:02 to 11:55 Pacific time, with
  two-factor authentication out until 13:12. `[verified: read in source]`
- **Mechanism.** A deployment to the identity service ("Roster") in one datacentre began at 9:55.
  At 10:02 the authentication service ("Multipass") began timing out. Its Redis database had hit
  capacity. Engineers traced the load to a code path in Multipass that retried a Redis optimistic
  transaction; the retries "had a high upper bound (500) and no backoff causing a harmful feedback
  loop". Turning Multipass off and on at 10:25 did not help. `[verified: read in source]`
- **Fix.** A change giving the ability to reduce retries on Redis transactions was written,
  reviewed and tested by 11:45 and deployed from 11:48; the Redis instance recovered immediately
  as it rolled out. `[verified: read in source]`
- **Follow-up actions.** Audit other retry logic for the same flaw; check whether the single
  datacentre Roster problem made the retries worse. `[verified: read in source]`
- **Why it matters for the page.** A retry loop with no backoff and a large cap turned a trigger
  in a neighbouring service into a 113-minute outage (10:02 to 11:55, `[derived]`), and restarting
  did not clear it. The limit was in code, so changing it needed a deploy (the point about
  configuration is Newman's in T1, not Square's).

### I2. AWS, 21 April 2011 (EC2 and EBS, US East): insufficient backoff and a long timeout

- **What happened.** A network change at 00:47 PDT shifted traffic onto a lower-capacity network,
  isolating many storage nodes in one availability zone from their replicas.
  `[verified: read in source]`
- **Mechanism, part 1 (retries).** When connectivity returned, the nodes all searched for space to
  re-mirror their data at once, used up the free capacity, and were left searching in a loop: a
  "re-mirroring storm", with about 13% of volumes in the zone stuck. AWS says the nodes "did not
  back off aggressively enough" when they found no space and kept searching.
  `[verified: read in source]`
- **Mechanism, part 2 (timeouts).** The control plane's create-volume API had a long timeout.
  Slow calls to the degraded cluster backed up and used all the threads in a pool shared across
  the region, so API calls for other availability zones failed too. `[verified: read in source]`
- **Mitigation.** At 02:40 new create-volume requests for the affected zone were disabled, and by
  02:50 other API latencies and error rates recovered. Later the load of retried negotiations
  browned out the control plane again, and at 08:20 communication between the degraded cluster
  and the control plane was cut. `[verified: read in source]`
- **Fix promised.** Retry logic that backs off more aggressively and tries first to reconnect to
  previous replicas; more spare capacity; improved timeout logic to prevent thread exhaustion when
  one zone's cluster is slow, which AWS says would have prevented the API impact from 00:50 to
  02:40. `[verified: read in source]`
- **Why it matters for the page.** One report shows both halves of this decision failing: retries
  without enough backoff sustained the storm, and a too-long timeout spread one zone's problem to
  a region through a shared thread pool.

### I3. AWS, 7 December 2021 (US-EAST-1): clients that failed to back off

- **What happened.** At 07:30 PST an automated scaling activity triggered unexpected behaviour in
  a large number of clients on AWS's internal network, causing a surge of connections that
  overwhelmed the devices linking the internal and main networks. `[verified: read in source]`
- **Mechanism.** The delays raised latency and errors for services crossing those devices,
  "resulting in even more connection attempts and retries", which kept the devices congested.
  AWS states that its networking clients have well-tested back-off behaviour meant for exactly
  this, but "a latent issue prevented these clients from adequately backing off during this
  event". `[verified: read in source]`
- **Duration.** Congestion improved significantly by 13:34 PST and all network devices recovered
  by 14:22 PST. `[verified: read in source]` About 6 hours 52 minutes from trigger to full
  recovery. `[derived]`
- **Made worse by.** The congestion also cut operators off from real-time monitoring data and
  affected internal deployment systems, slowing the response. `[verified: read in source]`
- **Fix.** The scaling activity was disabled; a fix for the back-off issue was to be deployed
  within two weeks; network configuration was added to protect the devices.
  `[verified: read in source]`
- **Why it matters for the page.** Backoff code that exists and is tested can still fail on a
  path nobody has exercised. The report gives no retry multiplier.

### I4. Cloudflare, 12 September 2025: a client bug, retries and a thundering herd on recovery

- **What happened.** The Cloudflare dashboard and many APIs were out. Impact started at 17:57 UTC
  and ended at 19:12 UTC. `[verified: read in source]`
- **Mechanism.** A dashboard release at 16:32 contained a bug that made it call an internal API
  (the Tenant Service) many times per page render instead of once, "including retries in the
  event of failure". A Tenant Service deployment at 17:50 coincided with this, and the service
  was overwhelmed and did not recover. The service sits in the authorisation path for API
  requests, so its failure returned errors across the API. `[verified: read in source]`
- **Response.** A global rate limit on the service and more pods helped the API (98% availability
  at 18:17) but not the dashboard. A patch at 18:58 made things worse and was reverted by 19:12.
  `[verified: read in source]`
- **On recovery.** When the service restarted, every open dashboard re-authenticated at once and
  made it unstable again; Cloudflare names this a "Thundering Herd" and says it will add random
  delays to spread out the dashboard's retries. `[verified: read in source]`
- **Visibility lesson.** Operators could not tell retries from new requests. Cloudflare is adding
  information to the dashboard's API calls saying whether a request is a retry.
  `[verified: read in source]`
- **Why it matters for the page.** A recent, small-scale-relevant example: the client was a web
  front end, the defence promised is jitter, and marking retries in the request (the idea the SRE
  book describes as an attempt counter) would have shortened diagnosis.

---

## 4. Numbers

| # | Number | Source, date, context | Status |
|---|--------|-----------------------|--------|
| TN1 | Retry upper bound of 500 with no backoff | I1, Square, incident of 16 March 2017; one code path retrying a Redis optimistic transaction | read in raw source text |
| TN2 | Merchant-facing outage 10:02 to 11:55 Pacific; 2FA until 13:12 | I1, as above | read in raw source text |
| TN3 | Over 250 production deployments a day | I1; Square's stated normal practice in 2017, context only | read in raw source text |
| TN4 | About 13% of volumes in the affected zone stuck | I2, AWS, incident of 21 April 2011, at the early stage of the event | read in raw source text |
| TN5 | API impact 00:50 to 02:40 PDT attributed to the long timeout and thread exhaustion | I2, as above | read in raw source text |
| TN6 | Trigger 07:30 PST, congestion much improved 13:34, devices recovered 14:22 | I3, AWS, incident of 7 December 2021 | read in raw source text |
| TN7 | Impact 17:57 to 19:12 UTC; API at 98% availability at 18:17 | I4, Cloudflare, incident of 12 September 2025 | read in raw source text |
| TN8 | 22 metastable failures from 11 organisations; at least 4 of 15 major AWS outages in a decade | T3, OSDI 2022 abstract; the authors' own classification of public reports | read in the abstract only; the paper was not opened. Re-check against the paper before use |
| TN9 | Talk length 50:50 | T1, InfoQ page | read in raw source text |
| TN10 | "250 ms normal, 1 s timeout, cut it in half" | T1; a speaker's heuristic, not a measurement | read in raw transcript. Not evidence for any threshold |

No number in this file was seen only through a tool's digest.

Derived: I1 lasted 113 minutes for merchants (10:02 to 11:55). I4 lasted 75 minutes (17:57 to
19:12). I3 ran about 6 hours 52 minutes from trigger to device recovery. `[derived]`

---

## 5. Watch or read next

None of the talks below was watched by the researcher.

**Beginner friendly**

1. **Sam Newman, "Timeouts, Retries and Idempotency In Distributed Systems"**, QCon London 2025,
   50:50, with a full transcript. Not watched; transcript read. A plain-language walk through why
   to give up, when to try again and how to make that safe, with the Square incident as its story.
   https://www.infoq.com/presentations/distributed-systems-resiliency/
2. **Square, "Incident Summary: 2017-03-16"**, a short read. The clearest small postmortem of a
   retry loop: 500 retries, no backoff, fixed by turning the retries down.
   https://developer.squareup.com/blog/incident-summary-2017-03-16/
3. **Cloudflare, September 12, 2025 dashboard and API outage post**, stated as a 5 minute read. A
   front-end client overloading its own backend, and a thundering herd on recovery.
   https://blog.cloudflare.com/deep-dive-into-cloudflares-sept-12-dashboard-and-api-outage/

**Senior**

4. **AWS, summary of the April 2011 EC2 and EBS disruption**, a long read. Retries without enough
   backoff and a long timeout exhausting a shared thread pool, in one event.
   https://aws.amazon.com/message/65648/
5. **Marc Brooker, "Try again: The tools and techniques behind resilient systems" (ARC403)**, AWS
   re:Invent 2024. Not watched, no transcript found, official URL not located; recommended only on
   the strength of the speaker's written work on the same topics (see `written-sources.md`, S11 to
   S13). The ledger must say so if it is listed.

---

## 6. Open items for the fact checker

- I1: the author names were not captured. The page shows the post dated March 17, 2017.
- I2 and I3 were read in part. If the page claims anything about recovery steps or customer
  impact beyond the passages listed in the access log, those sections need reading.
- T3's counts come from the abstract. Open the paper before using "4 of 15" or "22 from 11".
- T2: confirm the official video URL and length, or drop it from the page's watch list.
- D1 (AWS DynamoDB, September 2015) could not be reached at the remembered URL. It is commonly
  cited as a retry-related outage; that is `[unverified: memory]` and must not appear on the page
  unless someone reads the report.
- T1's description of two load graphs (with and without jitter) could not be checked against the
  slides.
- Newman's statement that the Square retry settings were hardcoded is his wording; Square's report
  says the fix provided "the ability to reduce retries", which is consistent but not identical.
- No incident report read gives a measured retry amplification factor. Any multiplier on the page
  must come from the worked examples in the written sources and be labelled as an example.
