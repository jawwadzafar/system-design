---
title: "How do you make a retry safe?"
slug: idempotency
type: decision
area: consistency
summary: "A caller that gets no reply cannot know whether the work was done, so make repeats harmless: word requests as an end result where you can, and where you cannot, have the caller send a unique ID that the server saves together with the work."
minutes: 11
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# How do you make a retry safe?

## The short answer

**Make the second attempt harmless. You cannot prevent it.** When a
request gets no reply, the caller cannot tell whether the work was done, and
sending it again may do it twice.

A request that states the end result, such as "set the price to 12", is
safe to repeat. For one that creates or adds, like a payment, the caller
sends the same unique ID on every attempt. The server saves the ID
and the work in one step, and answers a repeat with the first result.

Where callers cannot be changed, compare request contents, which is
less reliable.

## Before you read

- You know what a client, a server and a request are.
- A database can apply several changes as one all-or-nothing step, called a
  transaction: see [Which database should you start with?](which-database.md)
- When to retry, and how long to wait first, belongs to the page on retries
  and timeouts, which is not published yet.

## In plain words

A **retry** is sending a request again because the first attempt got no
answer.

Suppose you tap "Pay" and the screen hangs. One of three things has happened.
The request never reached the server. The server failed partway through the
work. Or the server took the payment and the reply was lost on the way back.

![Three cases. In the first the request is lost and nothing is done. In the second the server fails midway and the work may be half done. In the third the work is done and the reply is lost. Each time, the caller sees the same thing: no reply.](../assets/idempotency/no-reply-three-ways.svg)

The caller sees the same thing each time: no reply. If it gives up, there may
be no payment. If it tries again, there may be two.

An operation is **idempotent** when doing it several times has the same
intended effect as doing it once. "Set the price to 12" is idempotent: send
it five times and the price is 12. "Add 3 to the price" is not. The server
may still record every attempt in its logs. What must not repeat is the
effect.

Making an operation idempotent is what makes a retry safe. The most general
tool is an **idempotency key**: a unique ID that the caller makes up for one
piece of work and sends with every attempt at it. The server remembers the
IDs it has dealt with.

## When to choose what

### First: is the request safe already?

Some requests are idempotent by their shape. Take HTTP (Hypertext Transfer
Protocol), the set of rules that web requests follow. Its standard defines
the request types that fetch (GET), replace (PUT) and delete (DELETE) as
idempotent. POST, a type often used to create something, is not.

What matters is whether a request states the end result or a change to make.
The documentation for DynamoDB, a database service from Amazon, says a
retried "add one" can count too high. It calls that acceptable for a visitor
counter and not for a bank balance.

So the cheapest fix is to reword the request: "set the quantity to 3", not
"add one more". Where you can do that, you need nothing else.

Do not assume that two identical requests are one request sent twice. Amazon
considered that as a general rule and rejected it, because a caller may
really want two identical machines.

### Then: which kind

| Approach | What happens | Choose it when |
|---|---|---|
| **State the end result** | The request says what should be true afterwards | You can word it that way. The default |
| **Let the database refuse** | A rule in the database rejects the second copy | It is one change in one database |
| **Idempotency key** | The caller sends an ID, and the server saves it with the work | The request creates or adds, or takes several steps |
| **Fingerprint** | The server compares the contents of requests | You cannot change the callers |

**Letting the database refuse** has two forms. A **conditional write** is a
change with a condition attached: "raise the price by 3, but only if it is
20 now". Sent twice, it applies once. A **unique constraint** is a rule that
no two rows may share a value, such as an order number, so the database
rejects the second insert.

**A fingerprint** is a short value worked out from a request's contents,
called a hash. The server stores it with the response, and replays that
response when the same fingerprint arrives. Sam Newman, in a 2025 conference
talk, calls this the fallback for callers you cannot change, and names ways
it breaks. A caller that stamps the time into each attempt is never
recognised. And a new, identical request, such as the same payment a week
later, is treated as a repeat.

### How an idempotency key works

```mermaid
flowchart TD
    A["A request arrives<br/>with a key"] --> Q(["Has the server<br/>saved this key?"])
    Q -- "no: first time" --> W["Do the work and<br/>save the key,<br/>in one step"]
    W --> R["Return the result"]
    Q -- "yes: a repeat" --> S["Return the<br/>saved result"]
```

Five rules make it work:

- **The caller makes the key, once.** A long random ID will do. Stripe, a
  payments company, suggests a UUID (universally unique identifier). Every
  attempt carries the same key.
- **The key and the work are saved in one step**, in one transaction. If
  they are saved separately, a failure in between leaves a key with no work,
  or work with no key.
- **A repeat gets the first answer**, not an "already exists" error. A
  caller that asks again never received the first reply.
- **The same key with different contents is refused.** It is a bug in the
  caller. To notice it, the server stores the request's contents with the
  key.
- **A repeat that arrives while the first attempt is still running is told
  to wait**, and to try again with the same key.

### The decision in one picture

![Three questions in order. Does the request state the end result, as set, replace and delete do? If yes, it is safe already: retry it as it is. If no, is it one change in one database and nothing else? If yes, the database refuses the repeat. If no, can you change the callers so that they send an ID? If yes, use an idempotency key: the caller sends an ID and the server remembers it. If no, fingerprint the request by comparing contents, at the risk that it misjudges.](../assets/idempotency/which-approach.svg)

## What it costs

- **Storage.** One record for every request that changes something, kept
  for as long as you promise to recognise repeats. Each record holds the key,
  the request's contents or a fingerprint of them, and the saved response.
- **Work on every request.** One more write and one uniqueness check, inside
  the request's transaction.
- **More parts.** A way to release a key whose first attempt died while
  running, and a job that deletes old keys.
- **A change to every caller.** Newman's point is that an ID is cheap when
  it is designed in from the start and painful to add later, because adding
  it changes what callers must send. If the ID is optional, only the callers
  who send it are protected.
- **A promise with an end date.** Keys are deleted after a time, so the
  guarantee is "at most once within that time", not for ever.

Amazon ends its own article on the subject by saying the approach has real
cost and is not right for every service.

## Rough numbers

**How long keys are kept.** Each figure is a product's documented setting,
read on 24 December 2026. They are choices, not measurements, and they can
change.

| Product | Repeats recognised for |
|---|---|
| Amazon SQS, a service that passes messages between programs (its first-in-first-out queues) | 5 minutes |
| DynamoDB transactions | 10 minutes after the request finishes |
| Powertools, a code library from Amazon | 1 hour by default |
| Stripe, version 1 of its service | at least 24 hours |
| Stripe, version 2 | 30 days |

The longest is 8,640 times the shortest: 30 days is 30 × 24 × 60 = 43,200
minutes, and 43,200 ÷ 5 = 8,640. There is no industry default.

**What a window costs.** Suppose 100 changing requests a second and one
record each. A day is 24 × 60 × 60 = 86,400 seconds, so a 24-hour window
holds 100 × 86,400 = 8.64 million records. Thirty days holds thirty times
that, 259.2 million. A gigabyte is a million kilobytes, so at 1 kilobyte a
record that is about 8.6 gigabytes against about 259. These inputs are
illustrative.

**The window must outlast the retries.** A caller that keeps retrying for 15
minutes is not protected by a 5-minute window.

We found no trustworthy figure for how often duplicate requests happen, or
for what a key check adds to a request's time. Measure your own.

## How it fails

### The key is saved but the work is not

The server records the key, then crashes before doing the work. The retry is
recognised and answered as done, and nothing was done. The reverse also
happens: work with no key, so the retry does it again.

*Defence:* save both in one transaction. This needs a database that has
transactions.

### The retry arrives after the key is gone

The key has been deleted, so the request runs as new.

*Defence:* keep keys longer than your slowest caller keeps retrying, and
publish how long. Stripe tells callers to stop retrying after 24 hours and to
look up what happened instead.

### A new key on every attempt

A caller that makes a fresh key for each attempt has no protection at all.
The same happens if the caller restarts between attempts and has forgotten
the key.

*Defence:* make the key before the first attempt, and save it first if the
caller might restart.

### A retry repeats the whole job

LaunchNotes, in an incident write-up on its status page in July 2024,
described a scheduled job that e-mails a weekly report. The job hit an error
partway through and was retried. It did not skip the people it had already
sent to, so the whole batch went out again.

*Defence:* make each single effect idempotent, not only the job. Suppose a
job sends to 500 people and fails at number 300. Unless each send is recorded
and skipped, the retry sends 299 people a second copy.

### The duplicate check throws away real work

PostHog published a post-mortem in 2026. It had added a check to its workflow
product that compared the ID a run carried into a step with the ID it carried
on resuming. One path through its job queue silently replaced the ID, so
real runs were judged duplicates and silently ended.

By PostHog's count, 11,920 runs were blocked across 33 customer
organisations, over 23 days. Nothing counted how many runs the check
dropped, and a customer's support ticket exposed it. This was a check inside
a workflow engine, not an idempotency key, but the lesson carries over.

*Defence:* make sure the ID survives every hop unchanged. Count what you
drop as a duplicate, and alert when the count jumps.

## Going deeper

For readers with more experience.

**What a repeat should return.** Stripe's version 1 replays the saved
response, including a saved server error, so retrying a failure with the same
key cannot succeed. Amazon returns an equivalent response that reflects the
current state: a repeated launch returns the same machine, which may by now
be shut down. Stripe's version 2 changed its rule: a repeat of a success
changes nothing, and a repeat of a failure runs the failed work again.

**There is a draft standard, not a standard.** An Internet-Draft, version 09
dated 21 November 2026, proposes an `Idempotency-Key` header for HTTP. It
suggests status code 409 for a repeat while the original is running and 422
for a key reused with different contents.

**Work that touches another system.** A call to someone else's service cannot
be undone by your transaction. Brandur Leach, writing on his own site while
an engineer at Stripe, describes saving a named recovery point after each
outside call, so a retry resumes from the last one. He passes his own key to any service that
accepts one. Shopify's payments engineers describe the same design and one
cost: changing the code changes its recovery points, and requests stored
under the old ones must still resume. If the other service takes no key and
fails without a clear answer, Leach's cautious choice is to mark the work
failed and not retry.

**Two first attempts at the same moment.** Jason Maude of Starling Bank said
in a 2018 talk that if two copies of a service pick up the same item
together, both checks pass, and that the bank had no good fix yet. A unique
constraint on the key closes this, because only one insert can win.

**"Exactly once" has a boundary.** Kafka, a message broker, removes
duplicates caused by a sender's own automatic retries. An article by Neha
Narkhede on the blog of Confluent, a Kafka vendor, says the guarantee stops
at Kafka's edge: a call to an outside service is not covered. What systems
provide is delivery at least once, plus a receiver that recognises repeats.
The inbox and outbox patterns are not covered on this page.

## Check yourself

<details>
<summary>1. In one sentence, how do you make a retry safe?</summary>

Make the repeat harmless: word the request as an end result, or have the
caller send the same unique ID on every attempt and have the server save
that ID together with the work, in one step.

</details>

<details>
<summary>2. A server creates orders, and the mobile app that calls it retries for up to ten minutes. What do you add, and what do you check?</summary>

An idempotency key, made by the app once per order and sent on every attempt.
Check that the server saves the key and the order in one transaction, and
that it keeps keys for longer than ten minutes.

</details>

<details>
<summary>3. After a release, some customers were charged twice. Every request carried an idempotency key. What do you look at first?</summary>

Whether the key was the same on both attempts. A caller that makes a new key
for each attempt, or forgets it on restart, has no protection. Then check
whether the retry arrived after the key was deleted.

</details>

## Read or watch next

- **Brandur Leach's 2017 post on idempotency, on the Stripe blog** (about 8
  minutes). The gentlest account of why a missing reply is ambiguous.
  [Read](https://stripe.com/blog/idempotency)
- **Amazon Builders' Library, "Making retries safe with idempotent APIs"**
  (about 15 minutes). The design choices, each with its reason.
  [Read](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
- **Sam Newman, "Timeouts, Retries and Idempotency In Distributed Systems"**
  (talk, 51 minutes). Keys against fingerprints. We read the idempotency
  part of the transcript, not the video.
  [Talk and transcript](https://www.infoq.com/presentations/distributed-systems-resiliency/)
- **Brandur Leach, "Implementing Stripe-like Idempotency Keys in Postgres"**
  (30 to 40 minutes). The table, the locking and the recovery, in detail.
  [Read](https://brandur.org/idempotency-keys)
- **PostHog, post-mortem of 27 April 2026** (about 10 minutes). A duplicate
  check that did the damage itself.
  [Read](https://posthog.com/handbook/company/post-mortems/2026-04-27-workflow-wait-until-condition)

Reading times are our estimates. The talk's length is from its page.

## Sources

What each source was used for, and how much of it we read. For talks we read
the transcripts published on the talk's own page. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Malcolm Featonby, [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), Amazon Builders' Library, date not shown on the page | full text read; three diagrams not seen | Identical requests are not always duplicates; the caller supplies the ID; key and work saved as one step; an equivalent response, not "already exists"; refusing changed contents; the closing remark on cost |
| Brandur Leach, [Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency), Stripe blog, 2017 | full text read | The three ways a call fails; stating the end result (PUT) |
| Stripe, [Idempotent requests](https://docs.stripe.com/api/idempotent_requests), API reference, read 24 December 2026 | full text read: the "Idempotent requests" section only | UUID suggestion; "at least 24 hours"; replaying the saved response, including a server error; comparing contents; version 2 behaviour |
| Stripe, [Low-level error handling](https://docs.stripe.com/error-low-level), read 24 December 2026 | partial read: error types, the idempotency section, the status code table | Saving the key when retries cross a restart; a new key per attempt; waiting on a repeat in progress; stop after 24 hours and look up the result |
| Stripe, [API v2 overview](https://docs.stripe.com/api-v2-overview), read 24 December 2026 | partial read: the idempotency section and the differences from version 1 | 30 days; a repeat of a failure runs the failed work again |
| Brandur Leach, [Implementing Stripe-like Idempotency Keys in Postgres](https://brandur.org/idempotency-keys), personal site, 2017 | partial read: opening, outside calls, atomic phases, the key table, lock handling, cleanup, complications, closing; most code skimmed | What a record holds; the extra write and check; lock timeout and cleanup job; needs transactions; recovery points; passing a key on; marking work failed; the unique constraint for simultaneous requests |
| Fielding, Nottingham and Reschke (editors), [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.txt), 2022 | partial read: the sections on safe and idempotent methods, and most of the one on If-Match | The definition of idempotent; which request types are; the server may still log |
| Jena, Dalal and Tishkin, [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/), Internet-Draft, version 09, 21 November 2026 | partial read: sections 1 to 3 of versions 07 and 09 | The draft header and its 409 and 422 codes |
| AWS, [Ensuring idempotency in Amazon EC2 API requests](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html), read 24 December 2026 | partial read: introduction, token rules, examples, retry table | A repeated launch returns the same machine in its current state |
| AWS, [DynamoDB: working with items and attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html), read 24 December 2026 | partial read: atomic counters and conditional write idempotence | "Add one" overcounting; the conditional write example |
| AWS, [DynamoDB transactions: how it works](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html), read 24 December 2026 | partial read: the idempotency subsection | 10 minutes |
| AWS, [Using the message deduplication ID in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) and [Exactly-once processing in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html), read 24 December 2026 | full text read | 5 minutes |
| AWS, [Powertools for AWS Lambda (Python): Idempotency](https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/), read 24 December 2026 | partial read: passages found by keyword, on expiry, timeouts and errors | 1 hour by default; a separate expiry for an attempt that died |
| PostgreSQL, [INSERT](https://www.postgresql.org/docs/current/sql-insert.html), version 19 documentation | partial read: the ON CONFLICT paragraphs | A unique constraint refusing the second insert |
| Apache Kafka, [KafkaProducer](https://kafka.apache.org/41/javadoc/org/apache/kafka/clients/producer/KafkaProducer.html), version 4.1 documentation | partial read: the class description | Kafka removes duplicates from the sender's own retries |
| Neha Narkhede, [Exactly-once Semantics Are Possible: Here's How Apache Kafka Does It](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/), Confluent blog, 2017 | partial read: from the start through the stream-processing section | Outside calls are not covered |
| Sam Newman, [Timeouts, Retries and Idempotency In Distributed Systems](https://www.infoq.com/presentations/distributed-systems-resiliency/), QCon London 2025 | partial read: the idempotency section of the official transcript, the recap and two questions. Video not watched | The caller sees the same thing in all three cases; fingerprinting and how it breaks; the cost of adding an ID late; optional IDs; a repeat gets the first answer |
| Jason Maude, [Building a Reliable Cloud-Based Bank in Java](https://www.infoq.com/presentations/starling-bank/), QCon San Francisco 2018 | partial read: four passages of the official transcript on the bank's retry design. Video not watched | Two copies picking up the same item |
| Todd Jefferson, [Building Resilient GraphQL APIs Using Idempotency](https://shopify.engineering/blogs/engineering/building-resilient-graphql-apis-using-idempotency), Shopify Engineering, 2019 | full text read; diagrams and code not seen | Recovery points and their maintenance cost |
| PostHog, [post-mortem of 27 April 2026](https://posthog.com/handbook/company/post-mortems/2026-04-27-workflow-wait-until-condition) | full text read | The duplicate check that blocked real runs, and its figures |
| LaunchNotes, [Duplicate Notifications for Users, write-up](https://status.launchnotes.com/incidents/01J364YWJ9TXQVSV95FG1MSDE0/write-up) | full text read | The retried e-mail job. The page shows "July 19th" with no year; 2024 is from dates in the page's markup |

**Our own reasoning, not taken from a source:**

- The arithmetic in "Rough numbers", shown on the page, and its inputs.
- The order of the three questions, and "state the end result" as the
  default. The sources describe each approach; the ranking is ours.
- The diagram of how a key works is our summary of the designs read.
- "A long random ID will do", and the one-phrase descriptions of GET, PUT,
  DELETE and POST.
- That a conditional write "applies once" when sent twice. DynamoDB's
  documentation gives this for a condition on the value being changed.
- The 500 and 300 example, which is made up, and the lesson that each single
  effect must be idempotent. LaunchNotes describes only its own job.
- "Count what you drop as a duplicate, and alert when the count jumps." It
  follows from PostHog's account that nothing measured the check.
- That keeping keys longer than the slowest caller retries is the defence
  against a late retry.
- That a unique constraint closes the race Starling described. The talk does
  not say so, and we did not check whether Starling later fixed it.
- "What systems provide is delivery at least once, plus a receiver that
  recognises repeats": our reading of the Kafka and Confluent material.

**Not used.** We could not open Pat Helland's articles on this subject,
Kafka's own page on delivery guarantees, or engineering posts by Airbnb and
Gusto; the sites refused the request. Nothing here rests on them. We found no
first-party account of a double charge, so the payment examples are
hypothetical. The research notes and review reports for this page are kept
in the project repository.
