# Research notes: "Call it now or queue it for later?" (talks and incidents)

Researcher pass over conference talks and first-party incident reports. Written sources are in
`written-sources.md` in this folder (same researcher, same session). Date of access for every URL:
2026-12-24.

**The honest limit.** No video or audio was watched or listened to. The strongest level reached for
a talk is `transcript read`. Every page below was downloaded with an ordinary request and its text
(converted with `w3m`) was read directly, not through a summarising tool, unless the row says
otherwise. Web search result digests were used only to find candidates and support no claim.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]` as in the written notes.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (if a fetched page states it) | Tier | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|--------------------------------------|------|--------------|-----------------|
| T1 | Microservices to Async Processing Migration at Scale | Sharma Podila (Netflix); Q&A host named only as "Anand" in the transcript | QCon Plus (InfoQ topic tag says November 2021) | 2021 | https://www.infoq.com/presentations/migration-microservices-scale/ | 43:27 | 2 | transcript read | Raw text of the full official InfoQ transcript, talk and Q&A. Video not watched. Slides not opened. |
| T2 | Are You Done Yet? Mastering Long-Running Processes in Modern Architectures | Bernd Ruecker (Camunda co-founder, as the article states) | InfoQ article, the speaker's own written version of his QCon London 2024 talk | 2024 (15 Jul) | https://www.infoq.com/articles/mastering-long-running-processes/ | page says "10 min read" | 2 | full text read | Raw text of the whole article. This is an article, not a transcript; the talk was not watched. Ten figures are images and were not seen. |
| T3 | Queueing Theory in Practice: Performance Modeling for the Working Engineer | Eben Freeman (Honeycomb) | USENIX LISA17, 1 Nov 2017, 2:30 to 3:00 pm slot | 2017 | https://www.usenix.org/conference/lisa17/conference-program/presentation/freeman | not stated beyond the 30-minute slot | 2 | abstract only | Raw text of the USENIX page: title, speaker, slot, abstract. The page offers video and audio; no slides or transcript were found on it. |
| I1 | Summary of the AWS Lambda Service Event in Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary | event 13 Jun 2023 | https://aws.amazon.com/message/061323/ | n/a | 1 | full text read | Raw text of the whole summary. |
| I2 | Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary | event 25 Nov 2020 | https://aws.amazon.com/message/11201/ | n/a | 1 | partial read | The passages on the trigger and timeline, and the whole section on dependent services (Cognito, CloudWatch, Lambda, EventBridge, ECS and EKS). The detailed root-cause explanation and the remediation list were skimmed, not read closely. |
| I3 | October 21 post-incident analysis | GitHub (author name not captured) | GitHub Blog, 30 Oct 2018 | event 21 to 22 Oct 2018 | https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | page says "14 minutes" reading time | 1 | partial read | The summary, the opening timeline entries, and every passage on webhooks, Pages builds, queued jobs and the backlog (found by keyword search), plus the final timeline entries. The database topology and replication detail in the middle was not read closely. |

Discarded candidates, cited nowhere:

- Bernd Ruecker, "3 Common Pitfalls in Microservice Integration" (QCon London 2018). Seen only in
  a search digest (`secondary summary`), which said the session was not recorded. No transcript
  found.
- Slack Engineering, "Slack's Outage on January 4th 2021"
  (https://slack.engineering/slacks-outage-on-january-4th-2021/). Downloaded, not read; the three
  incidents above already cover the page's mechanisms.
- InfoQ article "Migrating Netflix's Viewing History from Synchronous Request-Response to Async
  Events" (https://www.infoq.com/articles/microservices-async-migration/). Downloaded, not read;
  T1's transcript was read instead.

No site refused a request in this pass.

---

## 2. What each accessed source teaches

### T1. Podila, Netflix: moving a user-facing path from synchronous to asynchronous

- **The motivating failure.** Playback data flowed client, gateway, playback API, request
  processor, then storage and cache, all synchronously. When one request slowed (a network blip, a
  slow database node), the processing thread waited, which slowed the service above it, then the
  gateway, and finally the client on the device. The speaker calls this back-pressure and says it
  can show up as unavailability and as a retry queue building on the client, with data loss if that
  runs out. `[verified: read in source]`
- **The opening test.** Not every request needs to be processed right away; some need only an
  acknowledgement of receipt. `[verified: read in source]`
- **The change.** A durable queue (Kafka) between the playback API and the request processor. The
  request is put on the queue and acknowledged immediately. `[verified: read in source]`
- **"Can we call it done? Not quite."** The speaker lists the new problems: data loss, processing
  latency, out-of-order and duplicate records, intermittent processing failures, cross-region
  routing. `[verified: read in source]`
- **The queue itself is now the dependency.** With publishing set to wait for all replicas, one
  unavailable broker slowed publishing and, in the speaker's words, caused an even worse case of
  back-pressure, the thing the change was meant to remove. They moved to acknowledging from the
  leader only and to publishing asynchronously from an in-memory buffer, accepting a bounded amount
  of loss. He says plainly this is not recommended where no data may be lost.
  `[verified: read in source]`
- **Critical versus less critical data.** A standby queue cluster is paid for only for the critical
  category. `[verified: read in source]`
- **Lag is the cost of fewer consumers.** A synchronous system has to be sized for spikes or
  back-pressure reaches the clients; with a queue the consumers can be fewer and "experience a
  little lag" during a spike, as long as the lag is acceptable. `[verified: read in source]`
- **Scaling on lag is awkward.** Lag tells you when to add consumers but not when to remove them
  (at zero lag, remove one or fifty?). They scale on records per second instead, aggressively up and
  slowly down. `[verified: read in source]`
- **Duplicates are expected.** A consumer-group rebalance can hand in-flight items to another node,
  so some are processed twice; idempotent processing makes that harmless. Worst case duplicates per
  rebalance: number of consumers times the batch size each fetches. `[verified: read in source]`
- **One bad item must not block the queue.** After a simple retry the item is set aside to a delay
  queue and retried after a finite wait, so the rest of the queue keeps moving. He names the problem
  head-of-line blocking. `[verified: read in source]`
- **Rollout.** Dual-write to the old synchronous path and the new queue, a validator comparing the
  two, a shadow data store, then migration by user id from 1% to 100%. `[verified: read in source]`
- **Stated result.** Improved availability and data quality, and a smaller consumer footprint. No
  figure is given for the availability gain; the speaker says true availability will only be visible
  once all components have moved. `[verified: read in source]`

### T2. Ruecker: a synchronous acknowledgement followed by an asynchronous result

- **Two different things come back from a request.** The feedback ("we got your order") is not the
  result (the pizza). Many interactions have a synchronous first step and an asynchronous long
  process behind it. `[verified: read in source]`
- **Blocking on the result limits scale.** His bakery example: the customer and the server both
  wait while the coffee is made, which is tolerable for one order and blocks everyone for several.
  He credits Gregor Hohpe's "Starbucks Doesn't Use Two-Phase Commit" for the separation of ordering
  from preparation. `[verified: read in source]` (The Hohpe article itself was not opened.)
- **Waiting needs persistent state.** Once the system waits it must remember that it is waiting,
  know for what, escalate when the wait is too long, and survive version changes. He warns against
  home-grown engines that start as a status flag in a database. `[verified: read in source]`
- **A delayed result with clear communication can beat a synchronous error.** His airline check-in
  example: the check-in could be accepted while the failing boarding-pass step is retried and
  delivered later, instead of returning an error the user must retry by hand.
  `[verified: read in source]`
- **Ambiguous remote failures.** An exception from a remote payment call does not say whether the
  payment happened, and a blind retry can charge twice. `[verified: read in source]`
- **API design.** Design for both immediate and delayed outcomes and use a 202 response to signal
  that processing continues in the background. `[verified: read in source]`
- **Bias, declared by the author.** He co-founded a workflow-engine company and says so; the
  article's recommendation of a workflow engine should be read with that in mind.
  `[verified: read in source]`

### T3. Freeman, LISA17

- Only the abstract was read. It promises practical use of queueing theory and the Universal
  Scalability Law for capacity decisions, and argues for capturing the shape of the latency
  distribution. `[verified: read in source]` (abstract only; nothing about the talk's content beyond
  that is known to me)

---

## 3. Real incidents (first-party accounts)

### I1. AWS Lambda, US-EAST-1, 13 June 2023: the backlog outlasts the outage

- **What happened.** From 11:49 AM PDT, Lambda invocations in one cell saw increased errors and
  latency. `[verified: read in source]`
- **Mechanism.** A frontend fleet scaling up within normal daily traffic crossed a capacity
  threshold never before reached in a single cell, triggering a latent defect: execution
  environments were allocated but never fully used. Customers invoking through asynchronous or
  streaming sources saw their event backlog grow because events were not being processed.
  `[verified: read in source]`
- **Recovery, in two stages.** Synchronous invocations were fully recovered by 1:45 PM PDT. Lambda
  then spent from 1:45 PM to 3:37 PM working through the backlog of asynchronous events.
  `[verified: read in source]`
- **Knock-on.** Services that depend on Lambda were affected too (the report names STS, the
  Management Console, EKS, Connect, EventBridge among others). EventBridge delivery latency to
  Lambda reached up to 801 seconds. `[verified: read in source]`
- **Fix.** Scaled the frontend fleet back down below the threshold, disabled the scaling activity,
  then fixed the bug and addressed a gap in cell scaling. `[verified: read in source]`
- **Why it matters for this page.** It is a first-party, timed example of the claim in the
  Builders' Library article (S1 in the written notes): the synchronous path recovers when the fault
  is fixed; the asynchronous path recovers only after the accumulated work is drained.
  `[derived]` from the two sources.

### I2. Amazon Kinesis, US-EAST-1, 25 November 2020: a best-effort side dependency becomes a hard one

- **What happened.** A capacity addition to the Kinesis front-end fleet (2:44 to 3:47 AM PST)
  triggered failures; the first alarms fired at 5:15 AM PST and Kinesis returned to normal at
  10:23 PM PST. `[verified: read in source]` (The root-cause detail was only skimmed and is not
  summarised here.)
- **Mechanism relevant to this page: Cognito.** Cognito sends API usage data to Kinesis. The report
  says this streaming is designed to be best effort, with data buffered locally so Cognito can ride
  out latency or short unavailability. The prolonged outage triggered a latent bug in the buffering
  code, and Cognito web servers began to block on the backlogged buffers. Customers then could not
  authenticate. Adding capacity (more buffer) helped at first, then error rates rose sharply by
  7:01 AM PST. `[verified: read in source]`
- **Mechanism relevant to this page: Lambda.** Function invocations at the time required publishing
  metric data to CloudWatch (itself affected). Metric agents buffer locally when CloudWatch is
  unavailable; from 6:15 AM PST the buffered data grew until it caused memory contention on the
  invocation hosts and raised error rates. `[verified: read in source]`
- **Backlogs after recovery.** EventBridge delivered new events and "slowly" processed the backlog
  of older ones as Kinesis improved; CloudWatch back-filled delayed metrics and logs over the
  following hours. `[verified: read in source]`
- **Fix (Cognito).** A change to reduce the dependency on Kinesis was deployed from 10:15 AM PST;
  Cognito was normal by 2:18 PM PST. The web servers were modified to sustain Kinesis errors without
  exhausting their buffers. `[verified: read in source]`
- **Why it matters for this page.** Handing work to a local buffer is only asynchronous while the
  buffer has room. A bounded buffer that blocks when full turns a non-essential call back into a
  synchronous hard dependency; an unbounded one consumes the host's memory. Both happened in one
  event. `[derived]`

### I3. GitHub, 21 to 22 October 2018: queued work, stale messages and the cost of draining

- **What happened.** At 22:52 UTC on 21 October, maintenance on network equipment cut connectivity
  between two sites for 43 seconds. The resulting database topology problem led to 24 hours and 11
  minutes of degraded service. `[verified: read in source]`
- **Queued work was paused on purpose.** GitHub chose to pause webhook delivery and Pages builds to
  protect data integrity, and planned to resume processing queued jobs after the databases were
  consistent. `[verified: read in source]`
- **The backlog.** When processing resumed (timeline entry 16:45 UTC on 22 October) there were over
  five million webhook events and 80 thousand Pages builds queued. `[verified: read in source]`
- **Stale messages were dropped by an old rule.** About 200,000 webhook payloads had outlived an
  internal time-to-live and were dropped when processing restarted. GitHub paused processing and
  raised the TTL. `[verified: read in source]`
- **Draining had to be paced.** GitHub says it had to balance the extra load of the backlog and the
  risk of overloading partners receiving the notifications against restoring service quickly.
  `[verified: read in source]`
- **When it ended.** Status went green at 23:03 UTC on 22 October, once all pending webhooks and
  Pages builds were processed. `[verified: read in source]`
- **Estimates were hard.** GitHub notes that its public recovery estimates were based on the rate
  of processing the backlog. `[verified: read in source]` (I read only the start of that sentence;
  the conclusion it draws was not captured.)
- **Why it matters for this page.** A queue let work survive a day-long incident, which is the
  benefit. The costs appeared together: a TTL chosen for normal operation discarded work during
  recovery, the drain threatened downstream receivers, and the incident could not be closed until
  the backlog was gone. `[derived]`

---

## 4. Numbers

All read in the source text itself (none through a digest), so none needs digest re-checking; the
fact checker should still confirm each against the page.

| # | Number | Context and conditions | Source |
|---|--------|------------------------|--------|
| TN1 | Synchronous invocations recovered 1:45 PM PDT; asynchronous backlog finished 3:37 PM PDT; impact began 11:49 AM PDT | AWS Lambda, one cell in one region, 13 Jun 2023 | I1, https://aws.amazon.com/message/061323/ |
| TN2 | EventBridge delivery latency to Lambda up to 801 seconds | Same event, between 11:49 AM and 1:45 PM PDT | I1 |
| TN3 | Kinesis alarms from 5:15 AM PST, normal at 10:23 PM PST; Cognito errors rose sharply by 7:01 AM, normal by 2:18 PM | 25 Nov 2020, one region | I2, https://aws.amazon.com/message/11201/ |
| TN4 | 43 seconds of lost connectivity; 24 hours 11 minutes of degraded service | GitHub, 21 to 22 Oct 2018 | I3, https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ |
| TN5 | Over five million webhook events and 80 thousand Pages builds queued | GitHub, at the start of backlog processing, 22 Oct 2018 | I3 |
| TN6 | About 200,000 webhook payloads dropped for exceeding an internal TTL | GitHub, 22 Oct 2018. The TTL's value is not stated in the passages read. | I3 |
| TN7 | About 1 million events per second, "approximate order of magnitude" | Netflix playback data pipeline, as described in a 2021 talk | T1, https://www.infoq.com/presentations/migration-microservices-scale/ |
| TN8 | 5x change from peak to trough in traffic | Netflix, same talk, 2021 | T1 |
| TN9 | Data durability of "four or five nines" with asynchronous publishing and leader-only acknowledgement | Netflix's own monitoring, 2021; the measure is theirs | T1 |
| TN10 | Rollout slices 1%, 5%, up to 100% by user id | Netflix, 2021 | T1 |

Derived:

- I1: the fault impaired invocations for 1 hour 56 minutes (11:49 AM to 1:45 PM). Draining the
  asynchronous backlog took a further 1 hour 52 minutes (1:45 PM to 3:37 PM). So the asynchronous
  path was degraded for about twice as long as the synchronous path. `[derived]` Customer retry
  policies shaped the drain, as the report notes, so this is not a pure capacity figure.
- I3: from the 16:45 UTC timeline entry to green at 23:03 UTC is 6 hours 18 minutes. The report says
  backlog processing "began" in the 16:24 entry, so the drain took between about 6 hours 18 minutes
  and 6 hours 39 minutes. `[derived]`

---

## 5. Watch or read next

Nothing in this list was watched. Each recommendation rests on text that was read, as stated.

**Beginner friendly**

1. **Bernd Ruecker, "Are You Done Yet? Mastering Long-Running Processes in Modern Architectures"**
   (InfoQ article, stated as a 10 minute read; written version of a QCon London 2024 talk). Read in
   full. The pizza and coffee examples separate "we got your request" from "here is your result"
   better than any other source found. The author sells a workflow engine and says so.
   https://www.infoq.com/articles/mastering-long-running-processes/
2. **GitHub, "October 21 post-incident analysis"** (stated as a 14 minute read). Partly read. A
   clear, plainly written incident in which queued work, a message TTL and a paced drain all play a
   visible part.
   https://github.blog/news-insights/company-news/oct21-post-incident-analysis/

**Senior**

3. **Sharma Podila, "Microservices to Async Processing Migration at Scale"** (QCon Plus 2021, 43:27
   per the InfoQ page, with full transcript). Transcript read, video not watched. A real migration
   from a synchronous chain to a queue, honest about what got harder: loss, lag, duplicates,
   head-of-line blocking, and the queue becoming the new source of back-pressure.
   https://www.infoq.com/presentations/migration-microservices-scale/
4. **AWS, "Summary of the AWS Lambda Service Event" (June 2023)** (short; no length stated). Read in
   full. The cleanest timed example of synchronous traffic recovering first and the asynchronous
   backlog taking about as long again. https://aws.amazon.com/message/061323/
5. **Eben Freeman, "Queueing Theory in Practice"** (USENIX LISA17, a 30-minute slot). Abstract only;
   not watched, no transcript or slides read. Listed on the strength of the abstract for readers who
   want the modelling behind queue length and utilisation.
   https://www.usenix.org/conference/lisa17/conference-program/presentation/freeman

---

## 6. Open items for the fact checker

- Re-check every time and count in section 4 against the three incident pages; I read each once.
- I2 and I3 are partial reads. Do not let the page summarise the Kinesis root cause or GitHub's
  database failover from these notes; only the dependent-service and backlog passages were read.
- I3: the report's sentence about recovery estimates based on backlog processing rate was read only
  in part. Read the whole sentence before using it.
- I3: whether the roughly 200,000 dropped webhooks were later recovered or resent is not known from
  the passages read.
- T1: the event is recorded as QCon Plus, November 2021, from the InfoQ topic tags on the page, not
  from a dated line in the transcript. The host's full name was not on the page.
- T1: the Q&A contains a host's claim that a Kafka poll-interval default is about five minutes. It
  is an aside by the host, not the speaker, and is not used.
- T2 is an article, not a transcript; the talk may have said more or differently.
- The "why it matters" paragraphs under each incident are my inferences, tagged `[derived]`, not
  statements made by the organisations.
- No first-party incident report was read in which a long chain of synchronous calls (as distinct
  from one accidental hard dependency, I2) is named as the cause. T1 describes that mechanism at
  Netflix as motivation, without an incident report. The page should not claim a documented
  "synchronous chain outage" beyond these two.
