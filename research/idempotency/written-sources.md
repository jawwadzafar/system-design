# Research notes: "How do you make a retry safe? (idempotency)" (written sources)

Researcher pass over written sources only (standards, first-party engineering articles, official
docs). Date of access for every URL: 2026-12-24.

**How sources were read.** Each page was downloaded with an ordinary request and its text
(converted with `w3m`) was read directly, not through a summarising tool. Where only selected
sections or keyword-matched passages were read, the access level says `partial read` and the row
states which parts. Nothing below is claimed as read unless it was. Diagrams are images and were
not seen.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked against a source.
- `[derived]` means simple arithmetic or logic of my own, no source needed.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Access level | Notes on what was actually read |
|----|-------|-----------|------|-----|--------------|---------------------------------|
| S1 | Making retries safe with idempotent APIs (Amazon Builders' Library) | Malcolm Featonby | Publication date not shown in the fetched text (model memory says 2019 to 2020; unverified) | https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/ | full text read | Whole article, introduction to conclusion and author note. Three diagrams not seen. Tier 1. |
| S2 | Stripe API reference, "Idempotent requests" | Stripe | current docs | https://docs.stripe.com/api/idempotent_requests | full text read | The whole "Idempotent requests" section (the rest of the long API reference page was not read). Tier 1. |
| S3 | Stripe docs, "Low-level error handling" | Stripe | current docs | https://docs.stripe.com/error-low-level | partial read | Read content errors, network errors, server errors, the "Idempotency" section (GET/DELETE, POST, sending keys), the Stripe-Should-Retry header and the status code table. Skipped SDK code samples. Tier 1. |
| S4 | Designing robust and predictable APIs with idempotency (Stripe blog) | Brandur Leach | 2017 (22 Feb) | https://stripe.com/blog/idempotency | full text read | Whole post. One illustration not seen. Tier 1. |
| S5 | Implementing Stripe-like Idempotency Keys in Postgres | Brandur Leach (personal site; he worked at Stripe at the time) | 2017 (27 Oct) | https://brandur.org/idempotency-keys | partial read | Read the opening, "Foreign state mutations", "Atomic phases", the key table schema and its notes, the key upsert logic, "Other processes" (completer, reaper), "Murphy in action", "Complications", "Beyond APIs" and the closing. Some lines were dropped by my text filter and most Ruby code was skimmed, so the middle implementation sections are not fully read. Tier 2 (practitioner, not an official Stripe document). |
| S6 | RFC 9110: HTTP Semantics | Fielding, Nottingham, Reschke (eds.) | 2022 (June) | https://www.rfc-editor.org/rfc/rfc9110.txt | partial read | Read section 9.2.1 (safe methods), 9.2.2 (idempotent methods) in full, and the first two thirds of 13.1.1 (If-Match). Editor names are from memory; the date was read. Tier 1. |
| S7 | The Idempotency-Key HTTP Header Field, draft-ietf-httpapi-idempotency-key-header (versions 07 and 09) | J. Jena, S. Dalal (07); plus D. Tishkin (09) | 07 dated 15 Oct 2025; 09 dated 21 Nov 2026 | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ and https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.txt | partial read | Read sections 1 to 3 of both versions and the implementation-status list of 07. Only the first lines of the security section were read. Version 08 was not read. This is an Internet-Draft (a work in progress, not a standard). Tier 1 as a primary document, but its status must be stated. |
| S8 | Ensuring idempotency in Amazon EC2 API requests | AWS | current docs | https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html | partial read | Read the introduction, the two action lists, the client-token rules, "types of idempotency", the start of RunInstances idempotency, the examples and the retry table. Skimmed the zonal/regional detail. Tier 1. |
| S9 | DynamoDB developer guide, "Amazon DynamoDB Transactions: How it works" (TransactWriteItems) | AWS | current docs | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html | partial read | Read the TransactWriteItems opening paragraph, the "Idempotency" subsection and one best-practice bullet. Page title is from memory of the heading; check it. Tier 1. |
| S10 | DynamoDB developer guide, "Working with items and attributes" | AWS | current docs | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html | partial read | Read "Atomic counters" and "Conditional write idempotence" (keyword-matched). Tier 1. |
| S11 | Using the message deduplication ID in Amazon SQS | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html | full text read | Whole page (it is short). Its sub-pages were not read. Tier 1. |
| S12 | Exactly-once processing in Amazon SQS | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html | full text read | Whole page (short). Tier 1. |
| S13 | Amazon SQS at-least-once delivery | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html | full text read | Whole page (three sentences). Tier 1. |
| S14 | FIFO queue delivery logic in Amazon SQS | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html | partial read | Read sending, receiving, "Retrying multiple times" and the additional notes. Skipped most of the worked scenarios. Tier 1. |
| S15 | Apache Kafka 4.1 Javadoc, class `KafkaProducer` | Apache Kafka project | Kafka 4.1 docs | https://kafka.apache.org/41/javadoc/org/apache/kafka/clients/producer/KafkaProducer.html | partial read | Read the class description paragraphs on the idempotent and transactional producer and the error-handling note under `send`. Tier 1. |
| S16 | KIP-98: Exactly Once Delivery and Transactional Messaging | Apache Kafka project (authors not captured) | 2016 to 2017 (date not captured; it describes the 0.11 release work) | https://cwiki.apache.org/confluence/display/KAFKA/KIP-98+-+Exactly+Once+Delivery+and+Transactional+Messaging | partial read | Read "Motivation", "Idempotent Producer Guarantees" and the `enable.idempotence` configuration row. Did not read the transaction protocol. Tier 1. |
| S17 | Exactly-once Semantics Are Possible: Here's How Apache Kafka Does It (Confluent blog) | Neha Narkhede | 2017 (30 June); page says last updated March 2025 | https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/ | partial read | Read from the start through the stream-processing section, and the performance paragraph. Did not read the correctness-testing section or the end. Vendor blog. Tier 1 for what Kafka does; treat the performance figures as vendor claims. |
| S18 | Pub/Sub documentation, "Exactly-once delivery" | Google Cloud | current docs | https://cloud.google.com/pubsub/docs/exactly-once-delivery | partial read | Read the opening semantics list, "Redelivery versus duplicate", client-library notes and "Regional considerations". Skipped the how-to steps and code. Tier 1. |
| S19 | Powertools for AWS Lambda (Python), "Idempotency" utility | AWS (open-source project) | current docs | https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/ | partial read | Keyword-matched passages only: terminology, default expiry, expiry versus DynamoDB TTL, Lambda timeouts, "Handling exceptions", and the lines naming the in-progress and payload-validation errors. Tier 1 (official library docs). |
| S20 | PostgreSQL 19 documentation, `INSERT` | PostgreSQL Global Development Group | 2026 (page banner: PostgreSQL 19) | https://www.postgresql.org/docs/current/sql-insert.html | partial read | Read the `ON CONFLICT` description paragraphs. Tier 1. |
| S21 | Stripe docs, "API v2 overview" | Stripe | current docs | https://docs.stripe.com/api-v2-overview | partial read | Read the "Idempotency" section and "differences between API v1 and API v2". Tier 1. |
| X1 | Idempotence Is Not a Medical Condition (ACM Queue) | Pat Helland | 2012 (from memory) | https://queue.acm.org/detail.cfm?id=2187821 | could not access | The site answered 403. Not retried by other means. Supports no claim here. |
| X2 | Life beyond Distributed Transactions (ACM Queue version) | Pat Helland | 2016 (from the library survey) | https://queue.acm.org/detail.cfm?id=3025012 | could not access | 403, same as the library survey recorded. Supports no claim here. |
| X3 | Apache Kafka documentation, design section ("message delivery semantics") | Apache Kafka project | current docs | https://kafka.apache.org/documentation/ | could not access | The fetched page was a navigation shell with no body text (content appears to need scripts); a guessed sub-URL returned 404. S15 and S16 were used instead. |
| B1 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | model memory | Not opened. Supports no claim. |
| B2 | Enterprise Integration Patterns ("Idempotent Receiver") | Gregor Hohpe, Bobby Woolf | 2003 | https://www.enterpriseintegrationpatterns.com/ | model memory | Not opened this session. Supports no claim. |

One guessed SQS sub-page URL returned an empty error page and is not cited. No talks or videos
are covered in this file.

---

## 2. Findings

### 2.1 What it is and why duplicates cannot be avoided

- HTTP's definition: a method is idempotent if the intended effect on the server of several
  identical requests is the same as the effect of one. The property is about what the client
  asked for, so the server may still log each request or keep a revision history. (S6)
  `[verified: read in source]`
- The reason the property matters is stated in the same section: an idempotent request can be
  repeated automatically when a communication failure happens before the client reads the
  response. The client knows the repeat has the same intended effect even if the first attempt
  succeeded, "though the response might differ". (S6) `[verified: read in source]`
- Why the caller cannot tell: Stripe lists three ways a call between two machines fails. The
  connection may fail before the server is reached; the call may fail midway through the work;
  or the work may succeed and the connection break before the reply arrives. From the caller's
  side the last two look the same as a timeout. (S4) `[verified: read in source]`
- Stripe's current docs say it directly for network errors: restoring connectivity does not tell
  you whether the original request succeeded. They also say a 500 response should be treated as
  indeterminate, because the operation may have produced side effects. (S3)
  `[verified: read in source]`
- Amazon's example: a provisioning process asks EC2 to launch a workload that must run as a
  single instance, and gets no response. Retrying blindly may launch two; not retrying may
  launch none; checking first ("reconciliation") is heavy work for a rare case and can still be
  ambiguous if another process created the same kind of resource. (S1) `[verified: read in source]`
- The same shape appears inside a message broker: a Kafka broker can crash after writing a
  message and before acknowledging it, so the producer retries and the log holds the message
  twice. (S16, S17) `[verified: read in source]`
- And on the receiving side of a queue: SQS standard queues keep copies on several servers, and
  if one is unavailable during a delete, the message can be delivered again. The documentation's
  advice is to design the application so that processing a message more than once does no harm.
  (S13) `[verified: read in source]`
- The payoff Amazon names: once operations are idempotent, a client can treat every error that
  is not a validation error as "retry until it succeeds", which removes a lot of error-handling
  code, and lets SDKs retry automatically without the caller noticing. (S1)
  `[verified: read in source]`
- At scale these failures are routine, not exotic: Brandur's framing is that at thousands of API
  calls a day a few problems appear, and at millions a day they are happening all the time. No
  failure rate is given. (S5) `[verified: read in source]`

### 2.2 Which operations are naturally idempotent

- In HTTP, PUT, DELETE and the safe methods (GET, HEAD, OPTIONS, TRACE) are defined as
  idempotent. POST is not. (S6) `[verified: read in source]` The Idempotency-Key draft adds that
  PATCH is not idempotent either. (S7) `[verified: read in source]`
- A client should not automatically retry a non-idempotent method unless it has some way to know
  the request is in fact idempotent or that the first attempt was never applied; a proxy must
  not. (S6) `[verified: read in source]`
- Why PUT is naturally safe: the request carries the whole intended state ("create or replace
  this record with these contents"), so repeating it lands in the same place. Stripe's example
  is a PUT that creates a DNS record. (S4) `[verified: read in source]`
- Why "add" or "increment" is not: DynamoDB's docs state that an atomic counter update is not
  idempotent, since the value changes on every call, and a retried increment can overcount.
  They say this is acceptable for something like a visitor counter and not for a bank balance.
  (S10) `[verified: read in source]`
- "Create a new thing" is not naturally idempotent, and you cannot fix that by guessing. Amazon
  considered treating two requests with identical parameters from the same caller as duplicates
  and rejected it as a general rule: it might be right for creating a named table, and wrong for
  launching an instance, because the caller may really want two identical instances. (S1)
  `[verified: read in source]`
- Some real APIs are idempotent with no extra work; EC2 lists five such actions (for example
  terminating instances or associating an address), and a much longer list that need a client
  token. (S8) `[verified: read in source]`
- Brandur sorts calls to other systems into three groups: idempotent by nature, made idempotent
  by a key, and not idempotent at all because the other service gives no mechanism. (S5)
  `[verified: read in source]`

### 2.3 Idempotency keys: the design decisions

**Who generates the key.** The caller does.

- Amazon's preferred approach is a unique, caller-provided request identifier in the API
  contract; in many AWS APIs the field is called `ClientToken`. The AWS SDK and CLI generate one
  when the caller gives none and reuse it across their own retries. (S1)
  `[verified: read in source]`
- Stripe: the client generates the key; version 4 UUIDs or another random string with enough
  entropy are suggested; the key may be up to 255 characters; do not put sensitive data in it.
  (S2) `[verified: read in source]`
- Two key strategies in Stripe's docs: a random token, or a key derived from a business object
  such as a shopping cart ID, which also protects against double submission. If retries cross
  separate calls or process restarts, the key has to be saved and reused, not regenerated. (S3)
  `[verified: read in source]`
- The same trick works for web forms: put a key in a hidden field when the form is rendered, so
  a double click sends the same key twice. (S5) `[verified: read in source]`
- Side benefit named by Amazon: the token shows up in audit logs and on the created resource, so
  the caller can tell which request created what. (S1) `[verified: read in source]`

**Scope of the key.**

- Amazon keys the record on the customer identifier plus the client token. (S1) Brandur's table
  has a unique index on user plus key, so two accounts can use the same key value. (S5) Stripe's
  docs ask for keys unique within the account. (S3) `[verified: read in source]`
- EC2 scopes tokens per Region, and for some actions per Availability Zone, so the same token in
  another Region is a different request. (S8) `[verified: read in source]`
- Stripe API v2 counts two requests as the same only if they use the same key, on the same API,
  in the same account or sandbox. (S21) `[verified: read in source]`

**Where it is stored, and the one rule that matters.**

- Amazon: recording the token and performing all the changes for the request must together be
  one atomic, durable operation. Otherwise the service can record the token and fail to create
  the resource, or create the resource and fail to record the token. (S1)
  `[verified: read in source]`
- Brandur's design stores keys in the same Postgres database as the business data so that key
  state and data commit in one transaction. He says plainly that the approach does not work on a
  store without transactions. (S5) `[verified: read in source]`
- What the record holds in his schema: the key, the user, request method, path and parameters,
  a lock timestamp, a progress marker, and the response code and body once finished. (S5)
  `[verified: read in source]`
- Powertools for AWS Lambda stores records in DynamoDB or a Redis-compatible cache. (S19)
  `[verified: read in source]` A cache that can evict or lose records weakens the guarantee.
  `[derived]`

**For how long.**

- Stripe API v1: keys are removed once they are at least 24 hours old; a reused key after
  removal is treated as a new request. (S2, S3) Stripe API v2: 30 days. (S21)
  `[verified: read in source]`
- DynamoDB `TransactWriteItems`: a client token is valid for 10 minutes after the request that
  used it finishes. (S9) `[verified: read in source]`
- SQS FIFO: a 5-minute deduplication window. (S11, S12) `[verified: read in source]`
- Powertools for AWS Lambda: one hour by default, configurable. (S19) `[verified: read in source]`
- EC2: retention is tied to the lifetime of the resource plus an interval after which late
  requests are assumed to have arrived or to be no longer valid. No figure is given. (S1)
  `[verified: read in source]`
- Brandur suggests about 24 hours in one place and about 72 hours for the cleanup job in
  another, the second so that a bug shipped on a Friday can still be repaired on Monday with the
  records intact. (S5) `[verified: read in source]`
- Why not keep keys forever: storage, and Amazon's point that a much later request might collide
  with an old identifier and be wrongly treated as a repeat. (S1) `[verified: read in source]`
- The draft standard says only that a server may expire keys and should publish its policy. (S7)
  `[verified: read in source]`
- Consequence: the guarantee is "at most once within the window", not for ever. Stripe tells
  callers to stop retrying after 24 hours and reconcile by other means (look up the object, use
  webhooks), with neither the old key nor a new one. (S3) `[verified: read in source]`

**What to return on a repeat.**

- Stripe API v1 saves the status code and body of the first request and replays them, including
  500 errors, and marks the replay with an `Idempotent-Replayed: true` header. (S2, S3)
  `[verified: read in source]`
- Stripe saves the result only once the endpoint has begun executing. A request rejected earlier
  (failed validation, bad API key, rate limit, or a conflict with a concurrent request) leaves no
  saved result and may simply be retried. (S2, S3) `[verified: read in source]`
- Amazon returns a "semantically equivalent" response, not a byte-identical one: the repeat of a
  launch request returns the same instance, but its state field may now read running, or even
  terminated. (S1, S8) `[verified: read in source]`
- Amazon's argument against the lazy answer: replying "resource already exists" to a retry has
  no server-side effect, but it changes what the caller must do, because the caller now has to
  handle an "already exists" case for something that, from its point of view, did not exist
  before the call. That makes transparent retries in an SDK impossible. (S1)
  `[verified: read in source]`
- Stripe API v2 changed the rule: a repeat of a successful request makes no new changes and
  returns an updated response; a repeat of a failed or partly failed request re-executes the
  failed work. (S2, S21) `[verified: read in source]`
- DynamoDB: a repeated transaction with the same token returns success without making changes.
  (S9) `[verified: read in source]`

**Same key, different body.** Every source read treats it as a caller bug and rejects it.

- Amazon: assume the customer meant something different, return a validation error, and store
  the original parameters alongside the token so the comparison is possible. EC2 and DynamoDB
  name the error `IdempotentParameterMismatch`. (S1, S8, S9) `[verified: read in source]`
- Stripe compares incoming parameters to the original and returns an error if they differ. (S2)
  `[verified: read in source]`
- The draft standard suggests HTTP 422 and lets the server compare a "fingerprint" (a checksum
  of all or part of the payload). Version 09 adds two warnings: a server that keeps no
  fingerprint cannot detect the mismatch and will treat the request as a duplicate, and a
  fingerprint over part of the payload treats requests that differ elsewhere as the same. (S7)
  `[verified: read in source]`
- Brandur's sample returns 409 for the mismatch. (S5) `[verified: read in source]`

**Same key while the first request is still running.**

- Stripe returns 409 Conflict; the docs say to wait and retry with the same key and the same
  parameters, and warn that switching to a new key can start a second operation. (S3)
  `[verified: read in source]`
- The draft standard also says 409, with no correction needed by the client. (S7)
  `[verified: read in source]`
- Brandur's implementation: a unique constraint decides which of two simultaneous first requests
  wins; the row carries a lock timestamp; a second request finding a fresh lock gets 409; a lock
  older than a timeout may be taken over. (S5) `[verified: read in source]`
- Powertools raises an "already in progress" error that is safe to retry. If the first run died
  from a function timeout, the in-progress record carries its own expiry so a later invocation
  can run instead of being blocked for the full window. (S19) `[verified: read in source]`

**When the work touches another system.**

- Once a request has changed state in a system outside the local database, it cannot be rolled
  back locally. Brandur's method: commit local work in transactions ("atomic phases") between
  each outside call, record a named "recovery point" after each, and on retry resume from the
  last one. Pass your own idempotency key to the outside call where it accepts one. (S5)
  `[verified: read in source]`
- If the outside service is not idempotent and the call fails ambiguously (timeout, connection
  reset), the conservative choice is to mark the operation as permanently failed and not retry.
  (S5) `[verified: read in source]`
- He adds a background "completer" that finishes requests the client abandoned, and a "reaper"
  that deletes old keys. (S5) `[verified: read in source]`
- Writing to a message broker from inside a request counts as an outside call too, however
  reliable it feels. (S5) `[verified: read in source]`

### 2.4 Cheaper alternatives: conditional writes and unique constraints

- If the whole request is local changes in one transactional database, mapping the request to a
  transaction is simpler than an idempotency key table, and Brandur recommends it to anyone who
  can get away with it. (S5) `[verified: read in source]` (His separate article on this was not
  read.)
- Conditional write: DynamoDB's example is "raise the price by 3, but only if it is currently
  20". After a lost reply the same request can be resent, and it applies only if the first did
  not. The docs' condition for this to hold is that the check is on the same attribute being
  updated. (S10) `[verified: read in source]`
- HTTP's version is `If-Match` with an entity tag: the server must not perform the method if the
  current representation does not match. It exists to prevent lost updates. The RFC notes a
  server may answer a 2xx instead of 412 when the change appears to have been applied already,
  which is precisely the lost-reply retry case, and that this convenience carries some risk when
  several clients act at once. (S6) `[verified: read in source]` (The end of that paragraph was
  not read.)
- Unique constraint: let the database refuse the second insert. PostgreSQL's `INSERT ... ON
  CONFLICT DO NOTHING` skips the row, `DO UPDATE` gives an atomic insert-or-update "even under
  high concurrency", and the PostgreSQL 19 docs describe `DO SELECT` as an idempotent insert,
  or get-or-create. (S20) `[verified: read in source]` `DO SELECT` appears in the version 19
  page; whether older versions have it was not checked.
- Limits of both: they make one write safe, not a multi-step operation, and a conditional write
  that fails cannot by itself tell "my first attempt already did this" from "someone else changed
  it". `[derived]`, consistent with the caution in S6 and S1's "already exists" discussion.

### 2.5 Deduplication around a queue

**Producer side (the broker drops repeated sends).**

- SQS FIFO: each message carries a deduplication ID. If the queue has accepted a message with
  that ID, later sends with the same ID inside the 5-minute window are acknowledged and not
  delivered. Tracking continues even after the message has been received and deleted. (S11)
  `[verified: read in source]`
- The ID is either supplied by the sender or derived by SQS as a SHA-256 hash of the message
  body (not its attributes) when content-based deduplication is on. (S12)
  `[verified: read in source]`
- The producer's retries are safe only if it gets an acknowledgement before the deduplication
  interval ends. (S14) `[verified: read in source]` A producer that is still retrying after 5
  minutes can therefore insert a duplicate. `[derived]`
- Content-based deduplication is the "same parameters means duplicate" inference that Amazon
  warns about in S1: two messages that are legitimately identical and sent within the window are
  collapsed into one. `[derived]` from S12 and S1.
- Kafka's idempotent producer: each producer gets an ID, and each message a sequence number per
  partition. The broker accepts a message only if its sequence number is exactly one more than
  the last from that producer for that partition; lower numbers are reported as duplicates and
  ignored, higher ones are a fatal out-of-sequence error. (S16) `[verified: read in source]`
- Its limits, from the Javadoc: it covers the producer's own internal retries within one
  producer session. An application that sends the record again itself is not deduplicated, and a
  restarted producer gets a new identity. Crossing sessions needs a configured transactional ID.
  (S15, S16) `[verified: read in source]`
- It became the default: `enable.idempotence` defaults to true from Kafka 3.0 (it was off by
  default when introduced in 0.11). (S15, S16) `[verified: read in source]`

**Consumer side (the receiver ignores repeats).**

- SQS standard queues: at-least-once delivery, so the consumer must be idempotent. (S13)
  `[verified: read in source]`
- Google Pub/Sub's "exactly-once delivery" option separates two things. A redelivery (after a
  negative acknowledgement or an expired acknowledgement deadline) is expected behaviour and
  still happens; a duplicate (resent after a successful acknowledgement or before the deadline)
  is what the feature prevents. The docs still tell subscribers to keep track of processing
  progress so they can avoid repeating work when an acknowledgement fails. A redelivered message
  keeps the same message ID. (S18) `[verified: read in source]`
- Conditions on that guarantee: pull subscriptions only, and only when subscribers connect
  within a single cloud region. (S18) `[verified: read in source]`
- The standard consumer design, record each processed message ID in the same transaction as the
  effect of processing it, is the same atomicity rule as in 2.3. `[derived]` from S1 and S5. I
  did not read a primary source that spells out this "inbox table" pattern by name; B2's
  Idempotent Receiver is the usual citation and is `model memory` only.

### 2.6 What "exactly once" means in practice

- Kafka's own material uses the phrase for a bounded thing. The idempotent producer gives one
  copy of each message in one partition's log despite retries. Transactions extend that to
  atomic writes across partitions plus the consumer's position. Kafka Streams builds
  read-process-write on top. (S15, S16, S17) `[verified: read in source]`
- Narkhede's post states the boundary: the guarantee covers Kafka Streams' internal processing
  only. If the application calls a remote service or writes to an external store, those side
  effects are not exactly once. She also says exactly-once needs cooperation between the
  messaging system and the application. (S17) `[verified: read in source]`
- SQS titles its page "exactly-once processing" and what it describes is that a retried send
  inside 5 minutes adds no duplicate to the queue. (S12) `[verified: read in source]`
- Stripe's 2017 post uses "exactly once" as the goal and delivers it with a retrying client plus
  a server that recognises the repeat. (S4) `[verified: read in source]`
- Plain reading for the page: nobody delivers a message exactly once over an unreliable network.
  What systems actually provide is at-least-once delivery plus a receiver that recognises
  repeats, so the effect happens once, within a stated scope and time window. `[derived]` from
  S12, S15, S17, S18.

### 2.7 Costs

- Amazon closes its article by saying the approach has real cost and complexity and is not right
  for every service; sometimes a looser contract shipped sooner serves customers better. (S1)
  `[verified: read in source]`
- State: one record per mutating request for the whole retention window, including (for replay)
  the response body and (for mismatch detection) the request parameters or a fingerprint. (S1,
  S2, S5, S7) `[verified: read in source]`
- An extra write and a uniqueness check on every request, inside the request's transaction. (S5)
  `[verified: read in source]`
- Extra moving parts in the full design: lock timeouts, a cleanup job, optionally a completer.
  (S5) `[verified: read in source]`
- Kafka's idempotent producer is described as cheap, a few numeric fields per batch. Measured
  cost quoted for transactions is in section 3. (S17) `[verified: read in source]`
- Kafka's idempotent mode also forces other settings: acknowledgements from all in-sync replicas
  and retries effectively unlimited. (S15) `[verified: read in source]`

### 2.8 Failure modes

- **Token recorded, work not done (or the reverse).** The result of storing the key and doing
  the work in two separate steps. A retry is then either wrongly swallowed or wrongly repeated.
  (S1) `[verified: read in source]`
- **The retry arrives after the window.** The key is gone and the request runs again. (S2, S3,
  S9) `[verified: read in source]`
- **A cached failure.** Stripe v1 replays a saved 500 for as long as the key is retained, so
  retrying with the same key cannot succeed; the caller has to reconcile, not mint a new key
  blindly. Stripe v2 was changed to re-execute failed work. (S2, S3, S21)
  `[verified: read in source]`
- **A new key on every attempt.** This defeats the mechanism. Stripe warns against generating a
  new key for every 4xx, and that a new key during a 409 can start a second operation. (S3)
  `[verified: read in source]`
- **A late retry after someone else changed the resource.** A delayed retry of "create" arrives
  after another actor deleted the resource. EC2's choice is to honour the original contract and
  return the (now terminated) resource, not create a new one. Amazon says the best answer varies
  by service. (S1) `[verified: read in source]`
- **A stuck in-progress record.** If the first attempt dies holding the lock, repeats are
  refused until the lock expires. Hence lock timeouts (S5) and Powertools' separate in-progress
  expiry (S19). `[verified: read in source]`
- **Records that outlive or underlive their expiry.** Powertools does not trust DynamoDB's
  time-to-live deletion to enforce expiry, because that deletion can lag (the page says up to 48
  hours), and checks timestamps itself. (S19) `[verified: read in source]`
- **Exceptions that reopen the door.** In Powertools, an unhandled exception deletes the record
  so the next invocation runs the code again; a failure to save the response keeps the record.
  Code that made an outside change before throwing will repeat it. (S19)
  `[verified: read in source]` for the behaviour; last sentence `[derived]`.
- **Deduplicating too much.** Inferring duplicates from identical content suppresses a second
  request the caller really meant. (S1) `[verified: read in source]`
- **Deduplicating at the wrong layer.** A broker-level guarantee does not cover the
  application's own resend (S15) or side effects outside the broker (S17).
  `[verified: read in source]`
- **A dependency that offers no key.** An ambiguous failure there cannot be retried safely. (S5)
  `[verified: read in source]`
- **Guessable or unvalidated keys.** The draft's security section opens by warning that servers
  without strong keys or key validation are exposed to attacks from malicious clients. Only the
  opening lines were read. (S7) `[verified: read in source]`

### 2.9 Defences (checklist form)

| Defence | Source and status |
|---------|-------------------|
| Prefer naturally idempotent shapes: set-to-value, PUT of full state, delete, over add or increment | S4, S6, S10 `[verified: read in source]` |
| Caller-generated unique key on every non-idempotent mutation; SDK generates and reuses it on retry | S1, S2 `[verified: read in source]` |
| Save the key before the first attempt when retries can cross process restarts | S3 `[verified: read in source]` |
| Store key and effects atomically | S1, S5 `[verified: read in source]` |
| Store the request parameters or a fingerprint; reject a mismatch | S1, S2, S7, S8 `[verified: read in source]` |
| Return a conflict for a concurrent repeat; tell the client to retry with the same key | S3, S5, S7 `[verified: read in source]` |
| Return an equivalent response on a repeat, not "already exists" | S1 `[verified: read in source]` |
| Publish the retention window; tell callers what to do after it | S3, S7 `[verified: read in source]` |
| Do not store a result for requests rejected before execution began | S2 `[verified: read in source]` |
| Pass your own key down to dependencies that accept one | S5 `[verified: read in source]` |
| Give the in-progress lock its own, shorter expiry | S5, S19 `[verified: read in source]` |
| On the consumer side, assume at-least-once and deduplicate by message ID | S13, S18 `[verified: read in source]` |
| Provide a way to reconcile (look up by a caller-supplied identifier) for outcomes that stay unknown | S3 `[verified: read in source]` |

---

## 3. Numbers

### 3.1 Sourced numbers

All retention figures are the documented behaviour of one product on the access date
(2026-12-24). They are settings, not measurements, and they can change.

| # | Number | Context and conditions | Source |
|---|--------|------------------------|--------|
| N1 | Stripe API v1 removes idempotency keys once they are at least 24 hours old | Applies to POST requests on API v1. Docs wording is "at least 24 hours", so 24 hours is a floor, not an exact lifetime. Current docs, accessed 2026-12-24. | S2 https://docs.stripe.com/api/idempotent_requests ; S3 |
| N2 | Stripe API v2: replay window of 30 days | Same key, same API, same account or sandbox. Current docs. | S21 https://docs.stripe.com/api-v2-overview |
| N3 | Stripe idempotency keys: up to 255 characters | Current docs. | S2 |
| N4 | EC2 client token: up to 64 ASCII characters, case-sensitive | Current docs. | S8 https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html |
| N5 | DynamoDB `TransactWriteItems` client token valid for 10 minutes after the request finishes | Current docs. The window starts when the request finishes, not when it starts. | S9 https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html |
| N6 | SQS FIFO deduplication window: 5 minutes | Per deduplication ID, FIFO queues only. Current docs. The pages read do not say the window is configurable. | S11, S12 |
| N7 | SQS content-based deduplication uses a SHA-256 hash of the message body, excluding attributes | Current docs. | S12 |
| N8 | Powertools for AWS Lambda: idempotency records expire after 3,600 seconds (one hour) by default | Python library docs, current; configurable with no stated upper limit. | S19 https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/ |
| N9 | DynamoDB time-to-live deletion "may occur within 48 hours of expiration" | As stated on the Powertools page, not checked against the DynamoDB docs. | S19 |
| N10 | Kafka idempotent producer introduced in 0.11; `enable.idempotence` defaults to true from 3.0 | Kafka 4.1 Javadoc. KIP-98 shows the original default as false. | S15, S16 |
| N11 | Kafka transactions: producer throughput down 3% against an at-least-once, in-order producer, and 20% against an at-most-once producer with no ordering | Vendor-reported, 2017, first release of the feature (0.11); 1 KB messages, transactions lasting 100 ms. Hardware and cluster not stated in the passage read. This is the transactional producer, not the idempotent producer alone, for which the post says only "negligible". | S17 https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/ |
| N12 | Pub/Sub exactly-once: maximum acknowledgement extension 600 seconds | Client-library setting, current docs. | S18 https://cloud.google.com/pubsub/docs/exactly-once-delivery |
| N13 | Suggested retention in a build-it-yourself design: "24 hours or so", and about 72 hours for the cleanup job | One practitioner's suggestion, 2017, with the Friday-to-Monday reasoning. Not a measurement. | S5 https://brandur.org/idempotency-keys |
| N14 | Draft standard status codes: 400 (key missing where required), 422 (key reused with a different payload), 409 (original still in progress) | Internet-Draft version 09, 21 Nov 2026; "SHOULD" level; not a published RFC. | S7 |

### 3.2 Derived arithmetic (no source needed; inputs are illustrative, not sourced)

- **Records held:** mutating requests per second times retention in seconds. At 100 requests per
  second and 24 hours that is 100 x 86,400 = 8.64 million records; at 30 days it is 259.2
  million. Retention is the main cost lever.
- **Bytes held:** records times (key + parameters or fingerprint + saved response). At 1 KB per
  record the two cases above are about 8.6 GB and about 259 GB.
- **Window versus retry schedule:** the guarantee holds only if the last possible retry arrives
  inside the window. A client that keeps retrying for up to 15 minutes is not protected by a
  5-minute or 10-minute window (N5, N6). The window has to exceed the longest retry span of every
  caller, including queued or scheduled redelivery.
- **Range of published windows:** 5 minutes (N6) to 30 days (N2) is a factor of 8,640. There is
  no industry default.

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **What a repeat should return.** Stripe v1 replays the saved response byte for byte,
   including a saved 500 (S2). Amazon returns an equivalent response reflecting current state
   (S1). Stripe v2 moved to the Amazon-like position and re-executes failed work (S21). The
   draft standard moved the same way between versions: 07 says respond with the result of the
   previously completed operation; 09 says respond consistently with the request having been
   completed as the user intended (S7).
2. **Status code for "same key, different body".** Draft: 422 (S7). Brandur's sample: 409 (S5).
   AWS: a named validation error (S1, S8, S9). Stripe: "an error", with no code in the passages
   read (S2).
3. **Retention.** 5 minutes, 10 minutes, 1 hour, 24 hours, 72 hours, 30 days, or "lifetime of
   the resource plus an interval" (section 3). The sources do not argue with each other; they
   simply chose differently, and only S1 and S5 give reasons.
4. **Is POST the only method that needs a key?** Stripe v1 says DELETE needs none because it is
   idempotent by definition (S2). Stripe v2 accepts keys on DELETE too (S21). RFC 9110 defines
   DELETE as idempotent (S6). The draft names POST and PATCH as the non-idempotent methods (S7).
5. **Can duplicates be inferred from content?** Amazon says not in general (S1). SQS offers
   exactly that as a feature (S12), and Powertools' default key is a hash of the payload (S19).
   These fit together only if identical payloads really do mean the same request in that
   application.
6. **"Exactly once."** Kafka's Javadoc says the idempotent producer gives "exactly once
   delivery" (S15). The Confluent post narrows it to Kafka-internal processing and says side
   effects outside are not covered (S17). Pub/Sub's feature of the same name still expects
   redeliveries and subscriber-side tracking (S18).
7. **Should a failed attempt be replayed or re-run?** Stripe v1 caches errors once execution
   began (S2). Powertools deletes the record on an unhandled exception so the next call re-runs
   (S19). Brandur resumes from the last recovery point (S5).

**Could not verify this session**

- The publication date of S1 (not in the fetched text).
- Anything by Pat Helland (X1, X2: the site refused the request). The widely repeated framing
  that idempotence is what makes at-least-once messaging workable is his; it is not cited here.
- Kafka's own "message delivery semantics" documentation section (X3).
- The named "inbox" / "idempotent receiver" pattern and the "transactional outbox" from a
  primary source. `[unverified: memory]`
- Whether the SQS deduplication window is fixed or configurable (the pages read state 5 minutes
  and mention no setting).
- UUID collision probabilities. No source read gives one; none is quoted.
- Any published incident caused by a missing or broken idempotency check (double charges,
  duplicate orders). None was found in the written sources opened; this belongs to the talks and
  incidents pass.
- The rest of the draft's security considerations, and version 08 of the draft.
- What Stripe returns, by status code, for a parameter mismatch.
- Whether `ON CONFLICT DO SELECT` exists before PostgreSQL 19.

**What the non-free books are believed to cover (model memory, not opened)**

- B1 Kleppmann, DDIA: discusses exactly-once as "effectively once", idempotent operations in
  stream processing, and end-to-end request identifiers. `[unverified: memory]`
- B2 Hohpe and Woolf, EIP: the Idempotent Receiver pattern. `[unverified: memory]`

Neither should be cited on the page as if read.

**Open questions for the writer and fact checker**

- The page has to say that every figure in section 3 is a product setting that can change;
  re-check N1, N2, N5, N6 and N8 against the live pages before publishing.
- S7 is an Internet-Draft. It should be described as a draft, with its version and date, and the
  fact checker should confirm the current version on the datatracker page.
- S5 is a personal article by a then-Stripe engineer, not Stripe's description of its own
  implementation. Do not present its schema as "how Stripe does it".

---

## 5. Further reading picks

1. **Amazon Builders' Library, "Making retries safe with idempotent APIs"** (S1, about 15
   minutes). The clearest first-party account of the design choices: caller-supplied token,
   atomic recording, equivalent responses, late arrivals, parameter mismatch. Free.
   https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
2. **Stripe blog, "Designing robust and predictable APIs with idempotency"** (S4, about 8
   minutes). The gentlest introduction to why a timeout is ambiguous and what a key does. Free.
   https://stripe.com/blog/idempotency
3. **Brandur Leach, "Implementing Stripe-like Idempotency Keys in Postgres"** (S5, 30 to 40
   minutes). The only source here that shows the table, the locking and the multi-step recovery
   in working detail. Free.
   https://brandur.org/idempotency-keys
4. **RFC 9110, sections 9.2.1 and 9.2.2** (S6, 5 minutes). The definitions of safe and
   idempotent methods everyone else relies on. Free.
   https://www.rfc-editor.org/rfc/rfc9110.txt
5. **Stripe docs, "Low-level error handling"** (S3, 10 minutes). The caller's side: what to do
   on 409, on 500, and after the window closes. Free.
   https://docs.stripe.com/error-low-level
6. **Neha Narkhede, "Exactly-once Semantics Are Possible"** (S17, 19 minutes by the page's own
   estimate). What Kafka means by the phrase and where the guarantee stops. Vendor blog. Free.
   https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/
