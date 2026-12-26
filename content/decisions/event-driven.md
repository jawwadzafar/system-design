---
title: "Should the system be built around events?"
slug: event-driven
type: decision
stage: strategies
learned:
  - "Tell an event from a command, and pick a call, a coordinator or a published event."
  - "Choose between a small notification, an event that carries data, and event sourcing."
  - "List what a published event needs: an owner, a versioning plan, a trace ID and replay rules."
summary: "Not the whole system. Coordinate a flow of several changes whose steps can refuse or need undoing; call or command when you need an answer or your job depends on one service acting; otherwise publish an event."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/event-driven/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/event-driven/comprehension-1.md
last_reviewed: 2026-12-26
---

# Should the system be built around events?

## The short answer

**Not the whole system.** Ask:

1. In a flow of several changes, can a step refuse or need undoing? Then one
   coordinator sends commands and records each step.
2. Do you need the answer now, or would the sender's job be left undone if one
   service did not act? Then call it, or queue a command.

Otherwise publish an **event**: a message saying something happened.

After a yes, an event cannot do that work, though a finished flow may publish
one.

Start small, with an outbox. Add data when asking back hurts. Make events your
record only for history.

## Before you read

- [Queues and logs](../blocks/queues-and-logs.md): a **broker** holds
  messages between programs.
- [Call or queue](sync-or-async.md): queued work can finish late.
- [One action, two services](cross-service-transactions.md): an **outbox**
  saves a message with the change that caused it.

## In plain words

The parcel tracker marks parcel 81 delivered. An e-mail must go out,
invoicing must add an invoice line, and reports must count it.

The tracker could call all three, but then it must know each one, and decide
what to do when one is down. Or it could announce "parcel 81 delivered" and
let whoever cares pick it up. That announcement is the event, and each
program that picks it up is a **consumer**.

The difference is who knows whom. A **command** asks a particular service to
do something: "invoicing, charge parcel 81". An event states a fact. Martin
Fowler, in a 2017 article, warns that a message called an event but meant to
make one recipient act is really a command.

The article shows "event-driven" means several things. Three matter here.

- **Event notification.** The event says that something changed, and little
  else. A consumer that needs details asks the sender.
- **Event-carried state transfer.** The event carries the data, so each
  consumer can keep its own copy.
- **Event sourcing.** A service stores the events themselves as its record,
  and works out the current state from them.

![Three things called event-driven. In notification, the event says parcel 81 delivered and invoicing asks the sender for details. In state transfer, the event also carries the customer and weight, and invoicing keeps a copy. In event sourcing, the stored events collected, reached depot and delivered are the record, and the status now is worked out from them.](../assets/event-driven/three-meanings.svg)

*Three meanings, one parcel. Our own drawing.*

## When to choose what

### First: in a flow of changes, can a step refuse or need undoing?

A booking must add a van stop and charge a card. Either can refuse, and a
failed charge means removing the stop. Let one coordinator send commands, with
the saved record and undos of [step 34](cross-service-transactions.md). A
change that must never be seen half done belongs in one database.

Events alone can also build a chain: the van service reacts to "booking made"
and publishes "stop added", payment reacts to that, and so on. Microsoft's
architecture guidance describes the trade-off. With only a broker, the parts
are loosely tied, but no component knows the state of a multi-step
transaction. A central mediator (a coordinator) adds control and error
handling, at the price of more coupling and a possible bottleneck.

Bernd Rücker, co-founder of
Camunda, which makes a workflow engine, argues in a QCon talk that a chain of
reactions is hard to see and to change, while a coordinator that sends
commands gives one place to change the order.

### Then: is it a request or a fact?

Do you need the answer now, or has the sender's job failed if one service does
not act? Then call it, or send it a command, directly or through a
[queue](queue-or-log.md). Otherwise publish an event.

Our test: would the sender still have done its job if nobody were listening?
The tracker's job here is to record the delivery, and that is done whether or
not anyone listens. Invoicing must happen too, but here that promise belongs
to invoicing, not to the tracker. So it is not a yes to question 2 for the
tracker. Invoicing subscribes (asks to receive the event), and now and then
compares its invoices with the tracker's delivered parcels.

![Two questions in order. First: in a flow of several changes, can a step refuse, or might it have to be undone? If yes, one coordinator sends commands and records each step. If no, second: do you need the answer now, or has the sender's job failed if one service does not act? If yes, call it, or queue a command. If no, publish an event from an outbox, keep it small and add data when needed.](../assets/event-driven/call-coordinate-or-publish.svg)

*The decision in one picture. Our own drawing.*

### How much goes in the event

| Style | Choose it when | You take on |
|---|---|---|
| **Notification** | Few consumers need details | A request back to the sender |
| **State transfer** | Asking back is too much load, or ties you to the sender being up, or a consumer must act on every change | Bigger events; copies that can lag or disagree, personal data included |

Start with notification: the parcel's ID, what happened, a version number and
a trace ID. That default is our advice. Fowler and Microsoft both set out the
trade: full data spreads copies, while a bare ID forces a fetch. Microsoft
adds that the copies can disagree, and that a bare ID keeps one source of
truth.

Two traps, by our reasoning. A fetch returns the parcel as it is now, which
suits "show the latest status"; a consumer that must act on every change needs
the facts inside the event. And a fetch from a replica or cache can be older
than the event. Compare the version that came with the data with the event's.
If it is lower, the data is old: retry later.

A new consumer of state transfer starts with an incomplete copy, because it
may not receive older events. Give it a first load from the sender.

### Event sourcing is a separate choice

Event sourcing is about how one service stores its data. It need not be
asynchronous.
Microsoft warns that it changes storage, concurrency, schema changes and
queries, and is costly to adopt or to leave. Its advice is to use it for the
parts of a system that need it. Rücker advises the same, and keeps a
service's stored events apart from the events it sends to others.

Microsoft also lists where an event-driven style may not fit: a simple
request and response does the job, a business transaction needs strong
consistency across services, or the team has no experience running
asynchronous systems.

## What it costs

- **The flow is written down nowhere.** Fowler notes that a flow built from
  notifications may be visible only by watching the running system.
- **Delay.** Consumers act later, and by varying amounts. A customer may see
  "delivered" before the invoice exists. Amazon Web Services (AWS), writing
  about its function service Lambda, lists this **eventual consistency**,
  variable latency and harder debugging.
- **A shape that others depend on.** Once published, an event's fields are
  used by programs you may not know.
- **More to run.** Each consumer has a lag to watch, failures to handle and
  repeats to make [harmless](delivery-guarantees.md).

Twilio Segment, a company that forwards customer data to other services,
described this last cost. One queue fed all its destinations, so
retries to one slow destination delayed all. A queue and service for each
destination fixed that. As destinations grew, the code repositories, library
versions and operations became unmanageable, and the team went back to one
service, with a new delivery system in place of the queues, accepting weaker
fault isolation (one destination's trouble is less walled off from the rest).
That is as much about splitting services as events. What carries over: each
extra queue is more to run.

## Rough numbers

We found no trustworthy measurement comparing the speed or reliability of
event-driven and call-based designs.

**What asking back costs.** Suppose the tracker publishes 50 events a second,
and six consumers each fetch the parcel after every one.

- Deliveries: 50 × 6 = 300 a second.
- Fetches back to the tracker: also 300 a second.
- Set against 50 changes a second, that is 300 ÷ 50 = 6 reads for each change.

If the events carried what those consumers need, the fetches would drop to
zero, and six places would hold copies. These inputs are invented.

**Loops.** A consumer that publishes what it consumes, directly or through
others, can go round for ever. AWS documents this for a function writing to
the queue that triggers it, which can run up charges. By default, Lambda stops
a detected loop after about 16 runs in one chain, for the services it supports
(read 2026). Our advice: draw who publishes and consumes what, and look for
circles.

**What long use shows.** A study posted in 2021 by Overeem and others
interviewed 25 engineers with experience of at least 35 event-sourced systems.
It found
five challenges: changing the events as the system evolves, the learning
curve, missing technology, rebuilding **projections** (the current-state views
worked out from events) and data privacy.

## How it fails

We found no first-party outage report on this choice. Expect these.

### A change is saved but the event is not sent

A program can stop between writing its database and publishing.
*Defence:* the outbox from step 34.

### An event is wrong

A scan marks the wrong parcel delivered, and the e-mail has gone. *Defence:*
publish a correction with a higher version number, and have every consumer
handle it. For event sourcing, Microsoft likewise says not to edit events.

### A change to the event breaks a stranger

The tracker starts sending grams where it sent kilograms. Its own tests pass,
and a consumer charges a thousand times too much. *Defence:* use
[step 14's method](schema-changes.md): add the new field beside the old, move
consumers, then remove the old one. Keep a list of each event's owner and
consumers. Consumers read the old field while events that have only it can
still arrive or be replayed.

### A consumer's copy drifts

It misses an event, or applies two out of order. *Defence:*
[number the events](ordering.md) where they are made. A consumer applies one
only if its number is higher than the one it holds, and saves that number in
the same write as the data. If an event carries only what changed, apply only
the next number. Compare copies with the source now and then.

### Nobody can follow one delivery

The customer got no invoice. Which program dropped it? *Defence:* Microsoft
says to put a correlation ID in every event. Carry one
[trace ID](what-to-measure.md) from the first request, and log it everywhere.

### A replay acts twice

You reread old events to build a new report, and customers get last month's
e-mails again. For event sourcing, Fowler says replaying must not resend
updates to outside systems.

Our advice: keep a consumer that acts on the outside world (the sender of
e-mail) apart from one that builds a view. Each keeps a place (how far it has
read) and the IDs of messages it has handled.

- **View:** rebuild only if the log still holds all its events; otherwise load
  it from the source. To rebuild, move its place back and clear its data and
  handled IDs together.
- **E-mail sender:** never rewind it. A new one starts from now. A replacement
  takes over the old one's name, place and handled IDs.

Rehearse replays where nothing can reach the outside world.

## Going deeper

For readers with more experience.

**"Decoupled" from what?** Microsoft calls the broker-only shape highly
decoupled. Rücker argues that chains of events do not reduce coupling by
themselves. Our reading is that both can hold. The sender no longer needs a
consumer's address or uptime. The consumer still needs the event's fields,
meaning and timing, and now the sender cannot see that it does.

**Direction is a design choice.** With an event, the consumer depends on the
sender's facts. With a command, the sender depends on what the receiver
offers. Rücker's point is that you choose case by case which side should carry
that knowledge. A service that has to understand every other service's events
is, he says, a warning sign.

**Commands in disguise.** "Invoice requested" reads like a fact, yet the
sender expects one service to act. If nobody does, the sender's job has
failed. Rücker calls these "commands in disguise". Name it as a command, and
give it an owner and an error path.

**Living with stored events.** Events should not be edited, so old shapes stay
as long as the events do. One tool is an **upcaster**: code that converts an old
event to the new shape as it is read. Long histories also need **snapshots**,
a saved state to start from so that a replay does not begin at the first
event. Rücker found compacting the log hard in his company's event-sourced
engine. Data privacy is on the
study's list too: ask how you would erase one person before you store the first
event.

**Repeats still apply.** [Step 29](idempotency.md) covers replayed and
redelivered events.

**Start in one corner.** By our reasoning, publish one event to one consumer
and leave every call as is.

## Check yourself

<details>
<summary>1. When should you publish an event instead of calling?</summary>

When no flow of changes can refuse or need undoing, you need no answer now,
and the sender's job is done even if one service does not act.

</details>

<details>
<summary>2. A booking must add a van stop, then charge a card, and undo the stop if the charge fails. Events only?</summary>

No. A step can refuse, and the stop may have to be undone. Let one
coordinator send commands and record each step. It can publish "booking
confirmed" afterwards for anyone interested.

</details>

<details>
<summary>3. A new report consumer read the log from the start, and customers received old e-mails. What went wrong?</summary>

A replay reached something that acts on the outside world. Perhaps the e-mail
sender was rewound too, or is new and started from the beginning. Or the report
consumer publishes events of its own that the e-mail sender listens to. A
replay publishes them again with new IDs, so the sender's record of handled
IDs does not stop them. Find which, and block outside effects during replays.

</details>

## Read or watch next

- **Martin Fowler, "What do you mean by 'Event-Driven'?"** (about 10
  minutes). The vocabulary.
  [Read](https://martinfowler.com/articles/201701-event-driven.html)
- **Microsoft, "Event Sourcing pattern"** (about 25 minutes). Read before
  adopting it.
  [Read](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)
- **Bernd Rücker, "Opportunities and Pitfalls of Event-driven Utopia"** (talk,
  51 minutes). The traps. We read parts of the transcript.
  [Watch](https://www.infoq.com/presentations/event-driven-benefits-pitfalls/)
- **Twilio Segment, "Goodbye Microservices"** (about 15 minutes). The cost of
  many queues.
  [Read](https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices)

Times are our estimates.

## Sources

What each source was used for, and how much of it we read. We did not watch
any video.

| Source | Access | Used for |
|---|---|---|
| Martin Fowler, [What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html), 2017 | partial read: from the start through event sourcing | The three meanings; commands called events; payload trade-off; hidden flow; sourcing without asynchrony |
| Microsoft, [Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven) | partial read: topologies, payloads, when to use, challenges | Broker and mediator; payload trade-off and copies that disagree; schema evolution; correlation ID in every event; where the style may not fit |
| Microsoft, [Event Sourcing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) | partial read: trade-offs, versioning, snapshots, idempotency, unsuitability | Costs of event sourcing; use it in parts; no editing; upcasters; snapshots; repeats |
| Martin Fowler, [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) | partial read: replay and external systems | Replay must not resend outside updates |
| Chris Richardson, [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) | partial read: problem and forces | A database write and a publish are not atomic |
| Overeem and others, [An Empirical Characterization of Event Sourced Systems and Their Schema Evolution](https://arxiv.org/pdf/2104.01146), 2021 | partial read: abstract and introduction passages | The interview study and its five challenges |
| AWS, [Event-driven architectures](https://docs.aws.amazon.com/lambda/latest/dg/concepts-event-driven-architectures.html), Lambda documentation | partial read: trade-offs | Variable latency, eventual consistency, debugging |
| AWS, [Recursive loop detection](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html), Lambda documentation | partial read: loop description and limit | Loops and the limit of about 16 |
| Bernd Rücker, [Opportunities and Pitfalls of Event-driven Utopia](https://www.infoq.com/presentations/event-driven-benefits-pitfalls/), QCon talk on InfoQ | partial read: transcript passages on event sourcing, commands, choreography and the summary | Internal and external events; commands, dependency and commands in disguise; chains and coordinators; compacting logs |
| Twilio Segment, [Goodbye Microservices](https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices) | partial read: architecture, head-of-line blocking, trade-offs | The many-queues account |

**Our own reasoning, not taken from a source:**

- The overall verdict, the two questions in their order, the flip condition and
  the test "if nobody were listening".
- The rule for choosing between events and a coordinator, which draws on
  Microsoft and Rücker.
- Giving a disguised command an owner and an error path, and comparing invoices
  with delivered parcels.
- Notification as the default, the two fetch traps, and the first load for a
  new copy.
- The fetch arithmetic, with invented inputs.
- The wrong-parcel and kilogram examples, having every consumer handle a
  numbered correction, the list of owners and consumers, reading old fields,
  and using step 14's method on events.
- Looking for publishing circles, comparing copies with the source, and the
  advice on replay.
- Our reading of "decoupled", and starting in one corner.
