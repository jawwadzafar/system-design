# Research notes: "How do you make a retry safe? (idempotency)" (talks, video and incidents)

Researcher pass over conference talks and first-party incident reports. Companion to
`written-sources.md`, which is not repeated here. Date of access for every URL: 2026-12-24.

**The honest limit.** Nothing was watched or listened to. Talks were read as the transcript
InfoQ publishes on the talk's own page. No slides were opened.

**How sources were read.** Each page was downloaded with one ordinary request and converted to
text with `w3m`; the text was read directly, not through a summarising tool. Web search was used
only to find candidates, and nothing known only from a search digest supports a claim below.
Diagrams and slides embedded as images were not seen. Where a site refused the request it is
logged `could not access` and was not retried by any other route.

Tags:

- `[verified: read in source]` I read the passage in the cited source during this session.
- `[unverified: search digest]` seen only in a search tool's summary; the source was not read.
- `[unverified: memory]` from model memory, not checked.
- `[derived]` my own logic, no source needed.

---

## 1. Source access log

### Accessed

| ID | Title | Speaker or author | Event or publisher, year | URL | Length (if the page states it) | Access level | How it was read |
|----|-------|-------------------|--------------------------|-----|--------------------------------|--------------|-----------------|
| T1 | Timeouts, Retries and Idempotency In Distributed Systems | Sam Newman | QCon London 2025; published on InfoQ 20 Aug 2025 | https://www.infoq.com/presentations/distributed-systems-resiliency/ | 50:50 | partial read (official transcript) | Raw text. Read in full: the "3. Idempotency" section, the paragraph leading into it, the Square retry anecdote in the retries section, the closing recap, and the two audience questions on hash collisions. The timeouts section and most of the retries section were not read. Video not watched; slides not opened. Tier 2. |
| T2 | Building a Reliable Cloud-Based Bank in Java | Jason Maude (Starling Bank) | QCon San Francisco 2018; published on InfoQ 30 Mar 2019 | https://www.infoq.com/presentations/starling-bank/ | 54:29 | partial read (official transcript) | Raw text. Read in full: the passage introducing "DITTO architecture", the worked payment example, "Catch-up Processing" (first two paragraphs) and the race-condition paragraph under the drawbacks. The Java, release-process and question sections were not read. Video not watched; slides not opened. Tier 1 for what Starling says it built; it is a first-party account. |
| E1 | Building Resilient GraphQL APIs Using Idempotency | Todd Jefferson (Shopify) | Shopify Engineering blog, 27 Aug 2019 | https://shopify.engineering/blogs/engineering/building-resilient-graphql-apis-using-idempotency | not stated | full text read | Raw text, whole article. Two diagrams and the embedded code samples did not come through as text and were not seen. Tier 1. Not a talk and not an incident; a first-party engineering post the written pass did not cover. |
| I1 | Workflow "Wait until condition" steps silently failing (public post-mortem) | PostHog | PostHog handbook, 27 Apr 2026 | https://posthog.com/handbook/company/post-mortems/2026-04-27-workflow-wait-until-condition | n/a | full text read | Raw text, whole post-mortem. Tier 1, first party. |
| I2 | Duplicate Notifications for Users (Internal Roadmap weekly roundup email), incident write-up | LaunchNotes | LaunchNotes status page. The visible text says "July 19th" with no year; timestamps in the page markup are dated 2024-07-19 | https://status.launchnotes.com/incidents/01J364YWJ9TXQVSV95FG1MSDE0/write-up | n/a | full text read | Raw text, whole write-up (it is about 150 words). Tier 1, first party. |
| I3 | Duplicate sends: public postmortem for Incident #0021 | Justin Duke (Buttondown) | Buttondown blog, 17 Oct 2025 | https://buttondown.com/blog/incident-0021 | n/a | full text read | Raw text, whole post. Tier 1, first party. Relevant only in part: see section 3. |

### Failed fetches

| ID | Title | Author | Year | URL | Access level | What happened |
|----|-------|--------|------|-----|--------------|---------------|
| X1 | Avoiding Double Payments in a Distributed Payments System | Jon Chew (Airbnb), per search results | 2019, per search results | https://medium.com/airbnb-engineering/avoiding-double-payments-in-a-distributed-payments-system-2981f6b070bb | could not access | The site answered 403. Not retried by other means. Existence, author and date are from search results only. Supports no claim here. |
| X2 | Surviving Retry Storms: Investigating Webhooks Queue Latency Issues | Gusto Embedded | not captured | https://embedded.gusto.com/blog/retry-storms-webhook-queue-latency/ | could not access | 403 with a challenge page. Not retried. Supports no claim here. |

### Candidates found and discarded

| Candidate | Why discarded |
|-----------|---------------|
| InfoQ news item, "Lessons on How to Get Timeouts, Retries and Idempotency Right from Sam Newman at QCon London" (https://www.infoq.com/news/2025/04/resilient-distributed-systems/) | Downloaded but not read; it is a secondary summary of T1 and the transcript itself was available. Supports nothing. |
| "Demystifying DynamoDB Streams" (InfoQ article on a QCon SF 2016 talk) | Not opened; budget. Known only from a search digest. |
| "Event-Driven Patterns for Cloud-Native Banking" (InfoQ presentation) | Not opened; budget. A search digest says it mentions the inbox pattern. A lead for the fact checker, see section 6. |
| Several posts on community blogging sites titled as "postmortems" of double charges (one quoting 847 customers and about 127,000 US dollars; one quoting "100 duplicate payments") | Not first-party incident reports from a named organisation, and a search digest judged some to be illustrative. Not opened, not used. Those numbers must not appear on the page. |
| Zoho community thread on duplicate notification e-mails | A support forum thread, not an incident report. Not opened. |
| Confluent or Kafka Summit talks on exactly-once semantics | No candidate with an official transcript was confirmed inside the budget. The written pass already covers the Confluent article and KIP-98. |
| Any Stripe conference talk on idempotency keys | None confirmed. Not recommended. |

---

## 2. What each accessed source teaches

### T1. Sam Newman, QCon London 2025 (transcript, idempotency section)

- From the caller's side, "request lost", "server failed midway" and "reply lost" look the same,
  and the caller cannot tell which happened without more information. His running example is
  "pay Sam 100 pounds", retried, ending with 200 pounds paid. `[verified: read in source]`
- He names two ways to make the retry safe: a **request ID** sent by the client, or
  **server-side fingerprinting** of the request. His advice is to use request IDs wherever the
  client can be changed. `[verified: read in source]`
- The cost he stresses is timing, not machinery: a request ID is cheap if it is designed in from
  the start and painful to retrofit, because adding it changes the client-server protocol and may
  be a backwards-incompatible change. `[verified: read in source]`
- If the ID is optional, you get idempotency only from the callers who send it. He argues it
  should be a required field on write operations, while allowing that optional may be acceptable
  during a migration. `[verified: read in source]`
- The server may still log and count the repeated request; the rule is only that the effect is
  not applied twice. `[verified: read in source]` (This matches RFC 9110 as read in the written
  pass.)
- Fingerprinting is the fallback for older systems whose clients you do not control: hash the
  request body (his example uses MD5), store the hash with the response, and replay the response
  when the same hash arrives. `[verified: read in source]`
- Three ways he says fingerprinting breaks. `[verified: read in source]`
  1. The body changes between attempts, for example a client that stamps the send time into the
     body. The hashes differ and the retry is not recognised. The workaround is a mask that
     hashes only chosen fields, which is fiddly without a schema.
  2. A genuinely new, identical request (the same payment a week later) is wrongly treated as a
     duplicate.
  3. A validity window does not rescue it. A window of a minute fails when a disaster-recovery
     replay resends a day of events; a window of a day forbids two identical payments in one day;
     and some callers legitimately send identical requests in quick succession, such as a loop
     that starts many identical virtual machines.
- What to return on a repeat: the original response, not "you already did that". His reasoning is
  that a client asking again is, by definition, a client that never got the first reply.
  `[verified: read in source]` (Same position as the Amazon article in the written pass.)
- He suggests the repeat response can carry metadata saying it is a repeat, and how many times it
  has been asked for, which helps people diagnose a client that retries too much.
  `[verified: read in source]`
- On errors: if the server tried to process the request and it failed for a reason in the request
  (bad data, not permitted, no money), replay that same error. He excepts the case where the
  server could not process the request at all. `[verified: read in source]`
- Using both together: keep the request ID and also store a hash of the body beside it, so a
  retry that reuses the ID with a changed body can be rejected. He notes that once the hash hangs
  off a request ID, the validity-window problems disappear. `[verified: read in source]`
- He says the public APIs of Stripe, AWS and Azure carry request IDs on write operations, and
  that AWS APIs reject a changed body under the same ID. `[verified: read in source]` as his
  statement. The written pass verified this for Stripe and AWS from their own docs; nothing read
  in either pass verifies it for Azure.
- Asked about hash collisions, his answer is that if a collision would be a disaster, use request
  IDs. No probability is given. `[verified: read in source]`
- He says he could point to "multiple case studies" of peer-to-peer payment systems draining
  accounts because acknowledgements were lost. He names none in the passage read, so this
  supports no incident claim. `[verified: read in source]` that he says it; the incidents
  themselves are unverified.

### T2. Jason Maude, Starling Bank, QCon San Francisco 2018 (transcript, DITTO section)

- Starling's stated rule is that every command is run "at least once and at most once". He
  splits the phrase deliberately: "at least once" is the retry problem, "at most once" is the
  idempotency problem, and each needs its own mechanism. `[verified: read in source]`
- The name is "DITTO architecture", short for "Do Idempotent Things To Others".
  `[verified: read in source]`
- At-least-once: each service writes an incoming instruction to its own database first, then a
  background "catch-up processor" keeps retrying unfinished work items on a schedule until they
  succeed. `[verified: read in source]`
- At-most-once: every item carries a unique identifier that travels with it between services. A
  receiving service checks whether it has already handled that identifier, and marks the item as
  processed in its database once it has. `[verified: read in source]`
- On a repeat the receiver does not raise an error. In his example the ledger service finds the
  entry already written and answers with success. `[verified: read in source]`
- The worked failure is the lost reply: the ledger service records a payment, the reply is lost,
  the payment service retries five minutes later, and the ledger service recognises the
  identifier. `[verified: read in source]`
- Design stance: the retry and duplicate detection live in the services, not in the connections
  between them. In the question section (keyword-matched lines only) he says they chose not to
  use message queues. `[verified: read in source]`
- A limit he admits: if two instances pick up the same work item at the same moment, both
  idempotency checks pass, because neither has finished, and a duplicate is possible. He says
  that at the time of the talk they did not yet have a good fix. `[verified: read in source]`
  This is the "check, then act" race that a unique constraint or a lock closes (written pass,
  section 2.3). `[derived]`
- No incident is described in the passages read. He states the risk, not an occurrence.

### E1. Shopify, "Building Resilient GraphQL APIs Using Idempotency" (2019)

- The failure is stated from the payment side: if a charge request errors or times out, the
  client cannot tell what state the payment is in. Not retrying risks an unpaid merchant;
  retrying without a link to the first attempt risks a double charge. `[verified: read in source]`
- Shopify lists the alternatives it weighed: repairing data by hand, which does not scale, and
  automatic reconciliation, which needs new work for every new payment method and forces API
  clients to react to corrections. It chose idempotency at the API. `[verified: read in source]`
- The key is a required field of the mutation's input, not an HTTP header, so a missing key is
  caught by ordinary input validation. Keys are random UUIDs. `[verified: read in source]`
- A lock on client plus key rejects a retry that arrives while the first attempt is still
  running, with HTTP 409. `[verified: read in source]`
- Each request is stored as a record identified by client plus key. Loading an existing record
  means the request is a retry; if the earlier attempt finished, the stored response is returned.
  `[verified: read in source]`
- Progress is recorded as named steps ("recovery points"). Code is sorted by side effect: none,
  local (database writes wrapped in a transaction), and remote (calls to providers). A retry of
  an unfinished request recovers the completed steps and continues. `[verified: read in source]`
  This is the same design as Brandur Leach's article in the written pass; the Shopify post is
  independent first-party confirmation that a second payments team adopted it. `[derived]`
- Stated costs: extra database writes on every call; a coding style developers have to learn;
  and a maintenance hazard, because changing a handler can change its recovery points, and the
  new code must still be able to resume requests stored under the old ones. Shopify says it
  keeps a test suite per handler covering each step and each recovery case.
  `[verified: read in source]`
- A precondition it states plainly: if the remote provider's API is not idempotent, building an
  idempotent API on top is very hard. `[verified: read in source]`
- No incident and no figures are given.

---

## 3. Real incidents

All three are first-party accounts, read in full. None involves money. **No first-party report
of a double charge or duplicate order was found in this pass either.**

### I1. PostHog, March to April 2026: a deduplication check that blocked legitimate work

- **Before.** PostHog says an earlier incident had "ghost" workflow runs sending customers
  duplicate e-mails and notifications. That earlier incident has no published post-mortem that I
  found; it is known only from this one's summary. `[verified: read in source]`
- **The fix that caused the incident.** On 30 March 2026 a deduplication check was deployed. It
  compared the invocation ID a workflow had when it entered a step with the ID it carried when it
  resumed; a mismatch was treated as a duplicate. `[verified: read in source]`
- **Mechanism.** The engine created IDs in one UUID format. One job-queue path validated IDs with
  a library check that rejected that format and silently substituted a fresh ID in another
  format. A "wait until condition" step that paused and was re-queued through that path came back
  with a different ID, was judged a duplicate, and was silently ended.
  `[verified: read in source]`
- **Harm.** Workflows showed as completed but never ran their later actions, such as sending
  e-mails or chat notifications. Figures in section 4. `[verified: read in source]`
- **Why it lasted.** The deduplication path had no metric for how many invocations it filtered.
  Each side was unit-tested alone, the queue tests with a different ID generator from the one
  production used, so no test made the full round trip. Detection came from a customer's support
  ticket. `[verified: read in source]`
- **Fix.** The team rolled back the whole deduplication path instead of patching forward, added
  alerting, contacted affected customers, and gave them a way to review and replay the blocked
  runs. PostHog says it is building a replacement design. `[verified: read in source]`
- **Lesson for the page.** A duplicate check can fail in two directions. Letting a duplicate
  through is the visible failure; swallowing real work is the silent one. The identifier must
  survive every hop unchanged, and the "dropped as duplicate" count needs to be measured.
  `[derived]` from the account.
- One point to keep straight: this was duplicate detection inside a workflow engine, not an
  HTTP idempotency key. The lesson carries over; the mechanism is not identical. `[derived]`

### I2. LaunchNotes, July 2024: a retried batch job re-sent to everyone

- **What happened.** A scheduled background job that sends a weekly roadmap report e-mail sent
  duplicates. Only users of the internal management portal who subscribed to the report were
  affected; page subscribers were not. `[verified: read in source]`
- **Mechanism.** The job hit a rare edge case partway through, errored, and was retried. The job
  did not filter out the recipients already sent to, so the retry ran the whole original batch
  again. `[verified: read in source]`
- **Fix.** A change to handle the edge case and to stop retries from re-sending successful
  e-mails, plus more logging. `[verified: read in source]`
- **Lesson for the page.** A retry repeats the whole unit that is retried. If the unit is "send
  to 500 people" and it fails at person 300, the first 299 get it twice unless each send is
  recorded and skipped. The idempotency has to be at the level of the single effect, not the
  job. `[derived]`; the 500 and 300 are illustrative, not from the source.
- The write-up gives no counts, and its visible text gives no year (see the access log).

### I3. Buttondown, 16 October 2025: duplicate sends, but not from a retry

- **What happened.** For eight minutes a very large number of duplicate e-mails went out for five
  newsletters. `[verified: read in source]`
- **Mechanism.** A bug in rate-limiting logic. The pipeline batches subscribers into groups, then
  filters each group down; the bug let the filtered group come out larger than the batch it was
  filtered from. `[verified: read in source]` The post does not describe a retry or a missing
  idempotency key, so it must not be cited as a retry incident.
- **Why it is still useful.** Detection. Two alerts fired: one for an address recorded as
  receiving the same e-mail more than once, and one for an e-mail whose event count far exceeded
  its subscriber count. Mitigation was a flag to switch the feature off, a rollback, and a pause
  in sending. The lasting fix was an explicit check of the invariant, plus tests.
  `[verified: read in source]`
- **Lesson for the page.** Whatever prevents duplicates, also watch for them: an alert on "the
  same recipient got the same message twice" caught this within minutes, where I1, which had no
  such signal, ran for weeks. `[derived]`

### Incidents mentioned by a speaker but not used

- T1 recounts a 2017 Square outage in which an authentication service retried a cache 500 times
  with no gap. That is a retry storm, which belongs to the retries page, not this one. It is the
  speaker's retelling; Square's own report was not opened. `[verified: read in source]` only as
  something Newman says.

---

## 4. Numbers

Every figure below was read in the raw text of the source, not in a digest.

| # | Number | Context and conditions | Source |
|---|--------|------------------------|--------|
| N1 | 48 workflows across 33 customer organisations affected; 11,920 invocations silently blocked | PostHog's own count for its workflow product, 30 March to 22 April 2026. A count of blocked runs, not of duplicate messages. | I1, 2026 |
| N2 | 99.7% of workflows triggered in that period ran normally | PostHog's own figure, same period. The base it is a percentage of is not stated. | I1, 2026 |
| N3 | 23 days from the faulty deployment to resolution | Stated by PostHog as a "23-day detection gap" (30 March to 22 April 2026). The first customer ticket is dated 20 April, so the time to first report was 21 days. | I1, 2026; the 21 is `[derived]` |
| N4 | 5 newsletters received duplicate sends over 8 minutes (10:39 to 10:47); sending paused until 11:00; fix deployed 11:02 | Buttondown, 16 October 2025. Time zone not stated. The number of duplicate e-mails is not given, only "extremely high". | I3, 2025 |
| N5 | Retry interval of five minutes in the worked example; catch-up processors run "every five minutes or one minute or 10 minutes" | Starling Bank as described in a 2018 talk. An illustration of a design, not a measurement, and it may no longer describe the system. | T2, 2018 |
| N6 | Talk lengths: T1 50:50, T2 54:29 | As shown on each InfoQ page. | T1, T2 |

Seen only in a search digest, not read, **not to be used without re-checking the source**:

- The publication date (16 April 2019) and author of the Airbnb post X1.
  `[unverified: search digest]`
- The description of Airbnb's "Orpheus" library and its three phases.
  `[unverified: search digest]`

No source read in this pass gives a rate of duplicate requests, a cost of a double charge, or a
measured overhead of an idempotency check. None is quoted.

---

## 5. Watch or read next

None of these was watched. Each recommendation rests on the transcript or text read, as stated.

**Beginner friendly**

1. **Sam Newman, "Timeouts, Retries and Idempotency In Distributed Systems"**, QCon London 2025
   (50:50 on the page; transcript on the same page).
   https://www.infoq.com/presentations/distributed-systems-resiliency/
   Reason: the idempotency section explains the lost-reply problem with one payment example and
   compares request IDs with fingerprinting in plain language. Not watched; the idempotency
   section of the transcript was read, the first two thirds were not.
2. **Shopify, "Building Resilient GraphQL APIs Using Idempotency"**, 2019 (article; length not
   stated, it is short).
   https://shopify.engineering/blogs/engineering/building-resilient-graphql-apis-using-idempotency
   Reason: a compact first-party account of key, lock, stored request and recovery points, with
   the drawbacks listed. Read in full; diagrams and code not seen.

**Senior**

3. **PostHog, post-mortem of 27 April 2026**.
   https://posthog.com/handbook/company/post-mortems/2026-04-27-workflow-wait-until-condition
   Reason: the only account found of a duplicate check that itself caused harm, with the test gap
   and the missing metric spelled out. Read in full.
4. **Jason Maude, "Building a Reliable Cloud-Based Bank in Java"**, QCon San Francisco 2018
   (54:29 on the page; transcript on the same page).
   https://www.infoq.com/presentations/starling-bank/
   Reason: a bank describing retry-until-done plus an identifier on everything, without message
   queues, and admitting the concurrent-pickup race it had not solved. Not watched; only the
   DITTO section of the transcript was read.

Not recommended, because it could not be opened: the Airbnb post X1. The written pass or the
owner may be able to read it; until then it is known here by title only.

---

## 6. Open items for the fact checker

1. **No double-charge incident.** Neither research pass found a first-party report of a double
   charge or duplicate order. The page must not imply a named company charged customers twice.
   Shopify (E1) and Newman (T1) describe the risk, not an occurrence.
2. **I2's year.** The LaunchNotes write-up's visible text says "July 19th" only. The year 2024
   comes from timestamps in the page markup. Confirm on the incident page before printing a year.
3. **I1 is a workflow-engine deduplication check**, not an idempotency key on an API. Word any
   use of it accordingly.
4. **I3 is not a retry incident.** Use it only for detection and invariant checks, or leave it
   out.
5. **T1 and T2 are `partial read`**, not `transcript read`: only the sections named in the access
   log were read. Anyone who reads the whole transcript may raise the level and should say so.
6. **T2 describes Starling in 2018.** Whether the concurrent-pickup race was later fixed, and
   whether the design still holds, was not checked.
7. **Newman's claim about Azure request IDs** is his statement; no Azure document was read in
   either pass.
8. **Newman's unnamed "case studies"** of payment systems draining accounts support nothing.
9. **Airbnb (X1) and Gusto (X2)** refused the request. Any claim about Airbnb's design is
   `could not verify` from this pass.
10. **The earlier PostHog duplicate-notification incident** is known only from one sentence in
    I1. Do not describe its cause.
11. **Lead, not evidence:** a search digest says the InfoQ talk "Event-Driven Patterns for
    Cloud-Native Banking" names the inbox pattern. The written pass lacks a primary source for
    that pattern; this talk was not opened and might supply one.
12. All figures in section 4 are each organisation's own count of its own incident, with no
    independent check.
