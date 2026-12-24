# Research notes: "How is traffic spread across machines?" (talks and incidents)

Researcher pass for step 17 of the path (slug `load-balancing`, format `building-block`). Papers,
documentation and design posts are in `written-sources.md`; IDs beginning with W refer to its log.
Date of access for every URL: 2026-12-24.

**The honest limit.** No video was watched or listened to. A talk is at most `transcript read`. No
talk in this file reached that level: none of the talk pages found carried a transcript.

**How sources were read.** Each page was downloaded with a plain request and its text (converted
with `w3m -dump`) was read directly, not through a summarising tool. Where only the passages found
by keyword were read, the level is `partial read` and the passages are named. Images and charts
were not seen. Web search results were used only to find addresses; nothing is cited from a search
digest.

**Refusals and robots files.** The robots file of every host was read before fetching. The
platform that serves Netflix's technology blog disallows named AI clients, so Netflix's written
post was not fetched (W27 in the written notes). InfoQ, USENIX, Slack's engineering blog, AWS and
Netlify carry no rule against the paths read (Netlify's file explicitly allows AI clients). No
refusal was worked around.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Quotations are for the fact checker. They are not for the page.

---

## 1. Source access log

| ID | Title | Speaker or author | Event or site | Year | URL | Length (if the page states it) | Access level | How it was read |
|----|-------|-------------------|---------------|------|-----|-------|--------------|-----------------|
| T1 | Load Balancing is Impossible | Tyler McMullen (CTO, Fastly, per the page) | QCon (the page names the conference only as QCon), published by InfoQ | page dated 2016-12-31 | https://www.infoq.com/presentations/load-balancing/ | 30:19 | abstract only | Raw text of the page: summary and speaker bio. The served page carries no transcript. Slides are offered as a download and were not fetched. Video not watched. |
| T2 | Scaling Push Messaging for Millions of Devices @Netflix | Susheel Aroskar (Netflix) | QCon, published by InfoQ | page dated 2018-08-14 | https://www.infoq.com/presentations/neflix-push-messaging-scale/ | 49:09 | abstract only | Raw text of the page: summary and speaker bio. No transcript in the served page; a keyword search of the page for "reconnect" and "thundering" found nothing. Video not watched. |
| T3 | Maglev: A Fast and Reliable Software Network Load Balancer (conference presentation) | Eisenbud and others (Google) | USENIX NSDI '16 | 2016 | https://www.usenix.org/conference/nsdi16/technical-sessions/presentation/eisenbud | not stated | abstract only | Raw text of the presentation page: abstract and the list of attachments (paper PDF, an updated PDF, slides). The paper itself is W4. Slides not fetched. Video not watched. |
| I1 | Slack's Outage on January 4th 2021 | Laura Nolan (Slack) | Slack Engineering | 2021-02-01, updated 2021-02-03 | https://slack.engineering/slacks-outage-on-january-4th-2021/ | n/a | partial read | Raw text. Read: from the 7am saturation paragraph through the recovery at about 9:15am (instances marked unhealthy, downscaling, provision-service, panic mode). Not read closely: the root cause section on the network gateway and the closing lessons, apart from one sentence found by keyword. |
| I2 | Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summaries | event of 2025-10-19 and 20 | https://aws.amazon.com/message/101925/ | n/a | partial read | Raw text. Read: the summary sentence on Network Load Balancer, the whole "Network Load Balancer (NLB)" section, and the NLB sentence in the closing list of changes. Not read: the DynamoDB and EC2 sections. |
| I3 | Load Balancer Service Degradation, March 25, 2021 | Kaya Winn (Netlify) | Netlify blog | 2021-04-02 | https://www.netlify.com/blog/2021/04/02/load-balancer-service-degradation-march-25-2021/ | n/a | partial read | Raw text. Read: the opening summary, the first timeline paragraph, the cause section (direct server return and the route table), and the first two fixes. Not read: the rest of the timeline. |
| I4 | Unimog: Cloudflare's edge load balancer (the overload oscillation paragraph) | David Wragg (Cloudflare) | Cloudflare blog | 2020-09-09 | https://blog.cloudflare.com/unimog-cloudflares-edge-load-balancer/ | n/a | partial read | Same download as W22. The paragraph beginning "Unimog also forms a complex system with feedback loops" was read in full. It is an operational account inside a design post, not a dated incident report. |
| I5 | Implementing health checks (the opening anecdote) | David Yanacek (AWS) | Amazon Builders' Library | 2019-12-05 | same address as W21 | n/a | partial read | Same download as W21. "Small failures with outsized impact" read in full. An undated first-person account, not an incident report. |
| X1 | Netflix Edge Load Balancing (written post) | Netflix | Netflix technology blog | n/a | netflixtechblog.com | n/a | could not access | Not fetched: robots file disallows named AI clients. |
| X2 | Zuul's Journey to Non-Blocking; Lyft's Envoy (two InfoQ addresses guessed from memory) | n/a | InfoQ | n/a | not recorded | n/a | could not access | Both guessed addresses returned 404. Discarded: existence at InfoQ not confirmed. |

Opened and read: T1 to T3 at `abstract only`; I1 to I5 at `partial read`. Failed or refused: X1, X2.

**Discarded candidates.** A third-party wiki page describing an "AWS availability zone degradation"
postmortem appeared in search results; its origin could not be confirmed as first-party and it was
not opened. News coverage of the Slack outage was not used; the first-party post is I1.

---

## 2. What each accessed source teaches

**T1, McMullen.** The page's own summary says the talk covers randomised least-connections,
join-idle-queue and "load interpretation", and argues that perfect balancing may be impossible but
one can do better than random, round robin and naive least-connections. `[verified: read in
source]` for the summary only. Nothing about the talk's arguments is known beyond that sentence.
Check quote: "we can do better than 'random,' 'round-robin,' and naive 'least-conns'".

**T2, Aroskar.** The summary says the talk is about a push service holding "millions of
'always-on' persistent connections". `[verified: read in source]` for the summary only. That the
talk discusses reconnect storms and how a balancer treats long-lived connections is
`[unverified: memory]` and must not be stated on the page.

**T3, Maglev presentation.** The abstract matches the paper's. `[verified: read in source]`. Adds
nothing beyond W4.

---

## 3. Real incidents

### I1. Slack, 4 January 2021: health checks failing for a shared reason, and panic mode

- **What happened.** Network packet loss between Slack's web tier and its backends raised latency
  and saturated the web tier; Slack became unavailable around 7am PST. `[verified: read in source]`
- **Mechanism relevant to this page.** Two automated reactions made capacity worse. Instances were
  marked unhealthy "because they couldn't reach the backends that they depended on" (a dependency
  health check failing for a reason shared by many instances), and automation tried to replace
  them. Separately, autoscaling removed instances, because threads waiting on the network lowered
  CPU use. `[verified: read in source]`. Check quote: "Some of our instances were marked unhealthy by
  our automation because they couldn't reach the backends that they depended on."
- **What kept it serving.** With the network still degraded, the balancing tier showed "an
  extremely high rate of health check failures" to web instances, and the balancers' panic mode
  spread requests across all instances anyway. `[verified: read in source]`. Check quote: "our load
  balancers have a feature called 'panic mode' which balances requests across all instances when
  many are failing health checks."
- **Outcome.** By about 9:15am PST Slack was "degraded, not down"; it took about another hour to
  provision enough instances to bring error rates low. `[verified: read in source]`
- **Fix named.** Among the follow-ups, Slack said it would re-evaluate its health-checking and
  autoscaling configurations. `[verified: read in source]` for that one sentence, found by keyword.
- **Use on the page.** A sourced case of "all machines look unhealthy at once" where failing open
  was what restored service. The post does not name the balancer product. That it was Envoy is
  `[unverified: memory]`; the term "panic mode" matches Envoy's documentation (W14) but the post
  read does not say so.

### I2. AWS, 20 October 2025: a health check that failed on healthy machines

- **What happened.** During a wider event, customers saw increased connection errors on Network
  Load Balancers in one region, between 5:30 AM and 2:09 PM PDT on 20 October 2025. `[verified: read
  in source]`
- **Mechanism.** The balancer's separate health-checking subsystem brought new instances into
  service before their network state had fully propagated. Checks then failed "even though the
  underlying NLB node and backend targets were healthy", and results alternated between failing and
  passing. Nodes and targets were removed from DNS and returned on the next success. The flapping
  raised the load on the health-check subsystem itself, delaying checks and triggering automatic
  failover away from whole zones, which took capacity out of service. `[verified: read in source]`.
  Check quote: "This resulted in health checks alternating between failing and healthy."
- **Who was hurt.** Applications whose remaining healthy capacity could not carry the load.
  `[verified: read in source]`
- **Mitigation.** At 9:36 AM engineers disabled automatic health-check failover, which returned all
  available healthy nodes and targets to service; it was re-enabled at 2:09 PM. `[verified: read in
  source]`
- **Fix named.** A "velocity control mechanism to limit the capacity a single NLB can remove when
  health check failures cause AZ failover". `[verified: read in source]`
- **Use on the page.** The clearest dated first-party case of a health check lying in the "fails
  on a working machine" direction, with the defence being a limit on how much capacity health
  checking may remove.

### I3. Netlify, 25 March 2021: two health checks that disagreed

- **What happened.** For about four hours (14:39 to 18:46 UTC) around 5% of Netlify's global
  traffic, the share served through one cloud TCP load balancer, was not served. `[verified: read in
  source]`
- **Mechanism.** The balancer used direct server return, which needs each backend to hold the
  balancer's address in its local route table. An unattended operating system update restarted a
  network service on each backend, which removed that entry, and the agent meant to restore it did
  not watch for that restart. The balancer's own health check, which tests whether a backend can
  answer as the balancer's address, began failing node by node over several hours, and the balancer
  stopped sending to each. Netlify's own checks contacted backends at their own addresses and kept
  reporting them healthy. Requests were dropped only when the last backend failed. `[verified: read
  in source]`. Check quote: "our own health checks contacted the backends via their own IPs and so
  reported them as healthy."
- **Fix named.** Patch the agent's configuration; add the balancer's backend health status to
  alerting. `[verified: read in source]`
- **Use on the page.** A health check tests one path. Two checkers that test different paths can
  both be right and still disagree, and the balancer acts only on its own. Also shows a slow loss
  of capacity that is invisible until the last machine goes.

### I4. Cloudflare Unimog: servers oscillating between healthy and degraded (undated)

- **What happened.** "Not long after" Unimog was deployed, overloaded datacentres behaved
  unexpectedly. `[verified: read in source]`
- **Mechanism.** In a sufficiently overloaded datacentre, health information marked many servers
  degraded and Unimog stopped sending them new connections. The diverted connections degraded the
  other servers while the first group recovered, so the datacentre could "get stuck in a state
  where servers oscillated between healthy and degraded, even after the level of demand ... had
  returned to normal". `[verified: read in source]`
- **Fix named.** The control plane now distinguishes isolated degraded servers from
  datacentre-wide problems. `[verified: read in source]`
- **Use on the page.** A first-party description of the shrinking-pool failure in its oscillating
  form. No date, duration or customer impact is given, so it must not be dressed as a dated
  incident.

### I5. Amazon retail website: the check passed and the broken servers drew extra traffic (undated)

- **What happened.** A rarely triggered bug left a few web servers returning blank error pages on
  every request until restarted. `[verified: read in source]`
- **Mechanism.** The servers did not know they were unhealthy and could not report to monitoring.
  They answered faster than healthy servers, and the balancer of the time favoured fast servers, so
  they received a disproportionate share. The health check confirmed the process was responding,
  not that it was responding correctly. `[verified: read in source]`. Check quote: "it directed a
  disproportionate amount of traffic to the unhealthy servers".
- **Use on the page.** The half-working machine of step 11 meeting a load-aware policy. Author's
  recollection from early in his career; no date or figures.

---

## 4. Numbers

| Number | What it measures | Source, date | Context |
|--------|------------------|--------------|---------|
| 1,200 servers | Web tier instances Slack tried to add between 7:01am and 7:15am PST | I1, incident of 2021-01-04 | Autoscaling reacting to thread saturation. Read in the raw text. |
| About 7am to about 9:15am PST down, then about an hour degraded | Duration of the Slack outage as the post describes it | I1 | Read in the raw text. |
| "usually over 99.999%" | Slack's normal success rate for message sending | I1 | Read in the raw text; context sentence only partly read. |
| 5:30 AM to 2:09 PM PDT | Period of increased NLB connection errors | I2, 2025-10-20 | Read in the raw text. |
| 6:52 AM detected; 9:36 AM failover disabled | Times in the NLB section | I2 | Read in the raw text. |
| About 5% of global traffic, 14:39 to 18:46 UTC | Scope and duration of Netlify's outage | I3, 2021-03-25 | Read in the raw text. |
| 30:19 and 49:09 | Lengths of T1 and T2 | InfoQ pages | Stated on the pages. |

No number in this file was read only through a digest.

---

## 5. Watch or read next

None of the talks below was watched, and none has a transcript that was read. Recommendations
rest on the pages' own summaries.

**Beginner friendly**

- **I1, Slack's outage write-up.** Read, about 2,000 words (my estimate). A whole incident told in
  order, with health checks, autoscaling and panic mode each playing a part.
- **I3, Netlify's write-up.** Read, short. One clear lesson about what a health check does and does
  not test.

**Senior**

- **T1, McMullen, "Load Balancing is Impossible"**, 30:19 per the page. Not watched. Recommended
  only on the strength of InfoQ's summary, which promises algorithms beyond the standard three.
  The ledger must say `abstract only`.
- **I2, AWS's post-event summary**, the NLB section. Read. A large-scale case of health checking
  removing healthy capacity, and the vendor's chosen limit on it.
- **T2, Aroskar, "Scaling Push Messaging"**, 49:09 per the page. Not watched. Listed as a lead on
  long-lived connections only; the summary does not confirm it covers balancing, so it is the
  weakest pick and can be dropped.

---

## 6. Open items for the fact checker

- Re-read I1 for the exact wording on panic mode and confirm the post does not name the balancer
  product. Do not let the page say "Envoy" on this source.
- Re-read I2's NLB section for the times and for "velocity control". The event summary is long and
  only that section was read; the wider cause (a DNS fault in another service) is outside this
  page and was not read here.
- I4 and I5 are undated accounts inside articles. Check the page does not present them as incident
  reports with dates.
- T1 to T3 support no claim on the page. Check that any ledger row for them says `abstract only`.
- The speaker names, dates and lengths for T1 and T2 are as shown on InfoQ's pages. InfoQ's date
  is the publication date, not the date the talk was given.

---

## 7. Could not source

- **Any talk at `transcript read`.** The InfoQ pages found serve no transcript text. No slides were
  fetched.
- **A first-party incident report of a thundering reconnect** (many clients reconnecting at once
  after a balancer or backend loss, overloading what remains). Not found. T2 may discuss the
  problem but was not accessible beyond its summary.
- **Netflix's account of its own balancer** (least loaded with choice-of-two). Refused by robots
  file, in both written and talk form; no transcript-bearing talk was found.
- **A dated first-party report where a passing health check kept a broken machine in service.** I5
  is the nearest and is an undated recollection. I3 is the reverse direction on one checker and the
  same direction on the other.
- **An incident in which fail-open or panic mode made things worse** by sending traffic to
  machines that really were down. Not looked for beyond the searches recorded; none found.
