---
title: "Call it now or queue it for later?"
slug: sync-or-async
type: decision
stage: decisions
learned:
  - "Decide whether a piece of work should be called directly or queued."
  - "Say what a queue protects you from, and what it does not speed up."
  - "Work out how long a backlog takes to clear."
summary: "Call another part directly unless the caller can carry on without the result; queue the work when a quick 'accepted' is enough and a late result is still useful, and keep spare capacity to work off the backlog a queue builds."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/sync-or-async/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/sync-or-async/comprehension-1.md
last_reviewed: 2026-12-24
---

# Call it now or queue it for later?

## The short answer

**Call it now, unless the caller can carry on without the result.** A direct
call is simpler: the caller waits, then gets an answer or an error.

Queue the work when a "we have your request" is enough, a late result
is still useful, and the work should survive the other side being slow or
down. A queue is a list of waiting work that another program gets through at
its own pace.

A queue does not speed the work up. After a stoppage it holds everything
that arrived, and all of it must be worked off.

## Before you read

- You know what a client, a server and a request are.
- Optional: a target such as "working 99.9% of the time" is explained in
  [What must you know before you design?](requirements-first.md)
- Optional: why the busiest moment matters more than the average is in
  [How big is it? Estimating load](estimate-load.md)

## In plain words

A shoe repairer can serve you in two ways. You wait at the counter while a
heel is glued. Or you hand the shoes over, take a ticket, and come back on
Thursday.

One part of a system can ask another to do work in the same two ways. The
part that asks is the **caller**.

In a **synchronous** call, the caller sends a request and waits. The result,
or an error, comes back in the reply. If the other part is slow, the caller
is slow. If the other part is down, the caller's own request fails.

In an **asynchronous** hand-off, the caller does not wait for the work. It
writes a description of the work, called a **message**, into a **queue**: a
list of waiting messages kept by a separate program. The queue replies
"accepted". Later, a program called a **consumer** takes the message from the
queue and does the work. The consumer stands where the other part stood in
the direct call.

![Two ways to ask for work. Call it now: the caller sends a request to the other part, waits, and gets the result or an error back. Queue it: the caller puts a message in a queue and is told "accepted" at once; later a consumer takes the message and does the work.](../assets/sync-or-async/wait-or-hand-over.svg)

With a queue the caller is free at once, and the work waits if the consumer
is slow or stopped. The catch is the ticket: "accepted" is not "done". The
caller does not yet know the result, or whether there will be one.

## When to choose what

### Decide for each operation

Decide for each operation, meaning each kind of request, not for the system
as a whole.

1. **Does the caller need the result before it can carry on?** A checkout
   page must know whether the card was accepted. Call it now. Guidance from AWS (Amazon Web Services, Amazon's
   cloud business) says a queue fits when a confirmation that the request
   was recorded is enough.
2. **Is a late result still worth having?** A queue can deliver work minutes
   or hours late. A welcome email an hour late is fine. A "your
   driver is outside" alert an hour late is not. If late is useless, call it
   now, and return an error when the work cannot be done in time.

### Then: which kind

| Option | What happens | Choose it when |
|---|---|---|
| **Direct call** | The caller waits and gets the result or an error | Default. The caller needs the result to carry on |
| **Queue it** | The caller is told "accepted". A consumer does the work later | Nobody is waiting to hear how it went: sending an email, recording a measurement |
| **Accept, then report** | The same, and the caller is given an address where it can check progress | The caller wants the outcome, but the work takes seconds or longer |

An API is the set of requests a server accepts from other programs.
Microsoft's guidance says an API (application programming interface) used by
clients usually replies in about 100 milliseconds or less. That is a stated
figure, not a measurement. Work that takes seconds or minutes cannot fit in the reply. So the server
checks the request, queues the work, and replies **202 Accepted**. That is a
status code from HTTP, the rules web requests follow, and it means
"received, not finished".

```text
POST /exports
  -> 202 Accepted
     check: /exports/71/status

GET /exports/71/status
  -> 200 OK   {"status": "pending"}

GET /exports/71/status
  -> 303 See Other
     go to: /exports/71/result
```

POST sends something new, and GET fetches. A reply of 200 means "here is
your answer", and 303 means "look at this other address". The caller asks
the status address until "pending" becomes a pointer to the result. Two
details matter:

- **Check the request before accepting it.** Reject a malformed request at
  once, with an error. Only failures you cannot know in advance should arrive
  later.
- **Say how the caller learns the outcome.** Asking again and again is called
  **polling**. Where the caller can receive requests itself, the server can
  tell it when the work is done. Code in a browser cannot easily receive
  requests, and neither can a client behind a firewall, a filter that blocks
  incoming traffic. There, polling is the fallback.

### A queue smooths bursts, not overload

A queue stores a burst of requests, and the consumers work through it at a
steady pace. If messages keep arriving faster than they are finished, the
queue grows without limit. If your load is low and
steady, a queue adds parts to run for little gain.

### The decision in one picture

![Three questions in order. Does the caller need the result before it can carry on? If yes, call it now and wait for the result. If no: is a late result still worth having? If no, call it now and return an error when it cannot be done in time. If yes: does the caller want to hear the outcome later? If yes, accept, then report: queue the work and give an address to check. If no, queue it and reply "accepted".](../assets/sync-or-async/three-questions.svg)

If you queue,
settle two things before launch. One is how much spare capacity the
consumers have: how much more work they can do than normally arrives. The
other is how old a message may get before it is not worth doing.

## What it costs

A direct call:

- **The caller waits.** Its reply takes as long as everything it calls,
  added together.
- **Failures are shared.** If the caller cannot answer without the other
  part, every failure of that part is a failure of the caller. AWS calls this
  a **hard dependency**.

A queue:

- **No result in the reply.** A queue carries work one way. A result needs a
  second path, such as the status address.
- **Repeats.** A queue keeps a message, and offers it again, until a consumer
  confirms the work is done. Most queue services may deliver a message more
  than once, so the consumer must be safe to run twice on the same message. The page on
  idempotency, not yet published, covers how.
- **No promised order.** With several consumers working at once, messages can
  be finished out of order.
- **One more thing to depend on.** The caller can now hand work over
  only while the queue is working, and only as fast as the queue accepts it.
  And a queue that does not save its messages to disk can lose them in a crash.
- **Harder to see.** The caller sees only whether the queue said "accepted".
  Work that fails later does not show up in the caller's errors, and you
  need another way to notice it and tell the user.

## Rough numbers

**Availability** is the share of time a system is working.

**A chain of direct calls is less available than any one link.** When every
part must work for a request to succeed, multiply their availabilities. AWS
gives the example of three parts at 99.99%, which together reach 99.97%.

Our own extension: suppose a request passes through five parts, each
working 99.9% of the time. Then 0.999 × 0.999 × 0.999 × 0.999 × 0.999 = 0.995,
or 99.5%. A year has 8,760 hours. The chain is down for 0.005 × 8,760 = about
44 hours a year, against 0.001 × 8,760 = about 9 hours for one part alone.
This assumes the parts fail independently, which real parts do not, so read
it as an illustration.

**A backlog shrinks only as fast as your spare capacity.** A **backlog** is
the pile of messages waiting in a queue. Suppose 100 messages arrive each
second, and the consumers stop for an hour. The backlog is 100 × 3,600 =
360,000 messages. New messages keep arriving, so only capacity above 100 a
second shrinks the pile.

- Consumers that can do 200 a second have 100 spare: 360,000 ÷ 100 = 3,600
  seconds, or 1 hour.
- At 125 a second, 25 are spare: 360,000 ÷ 25 = 14,400 seconds, or 4 hours.
- At 110 a second, 10 are spare: 360,000 ÷ 10 = 36,000 seconds, or 10 hours.

![Bar chart of the hours needed to clear the backlog left by a one-hour stop. With consumers able to do twice the arrival rate it takes 1 hour. With a quarter more than the arrival rate it takes 4 hours. With a tenth more it takes 10 hours.](../assets/sync-or-async/hours-to-clear-backlog.svg)

*The less spare capacity, the longer the recovery. Derived, not measured.*

Amazon's engineers state the first case: catching up in one hour after an
hour-long stop takes double the usual capacity.

## How it fails

### A slow call fills up the caller

The part you call slows down. Each of your requests now takes longer, so more
are in progress at once, each occupying memory in your server. The number in
progress is arrivals per second multiplied by the seconds each takes. At 100
a second and 0.1 seconds each, that is 10 at once. At 10 seconds each it is
1,000, and the caller runs out of room. The numbers are Amazon's, from an
example about consumers; applying them to a waiting caller is ours.

*Defence:* give every call a time limit, called a **deadline**, and pass the
same deadline on to whatever that part calls in turn. Then no part keeps working for a caller that
has already given up.

### The backlog outlasts the outage

AWS reported this in 2023 for Lambda, its service that runs customers' code
on request. A fault in part of one region began at 11:49 AM. Direct calls had
fully recovered by 1:45 PM. Queued work had piled up, and working
through it took until 3:37 PM, nearly two more hours.

*Defence:* keep spare consumer capacity, so a backlog can be cleared at all.
When a consumer takes a message, record how long it waited: Amazon's
engineers use that age as the quick sign that a system is behind. And do not
clear a backlog faster than the parts your consumers call can take, or it
overloads them next.

### Old work is done too late, or thrown away

GitHub, the code hosting site, described a day-long incident in 2018. It
paused its queued jobs on purpose to protect its data. When work resumed,
over five million notifications to other systems were waiting. About 200,000
had outlived a time limit inside GitHub and were dropped. GitHub raised it for a time. GitHub says it also had to avoid overloading the systems
receiving them.

*Defence:* decide in advance how old is too old for each kind of work. Then
ask what that limit does after a day-long outage: a limit chosen for normal
days can throw away work you still want.

### One message can never be processed

A message is malformed. The consumer fails on it, the queue offers it again,
and this repeats without end. It is called a **poison message**, and it can
block the messages behind it.

*Defence:* after a set number of failed tries, move the message to a separate
queue, called a **dead-letter queue**, and raise an alarm when anything
lands there. Amazon treats any message in one as a sign of a bug. Allow more
than one try, or one brief fault sends good messages there too.

## Going deeper

For readers with more experience.

**Whether a queue improves availability is disputed.** Microsoft's pattern
and AWS's reliability guidance say it does, because a failure in one part is
kept from the others. Amazon's own engineers write that the gain "can
backfire": a queue-based system has a fast mode and a backlogged mode, and
getting out of the second can take a long time. Our reading: a queue protects
the caller from a short failure, and turns a long one into a debt.

**A queue removes back-pressure.** A slow synchronous system slows its
callers, which limits how fast new work comes in. That limit is called
**back-pressure**. Fred Hebert, in a 2014 essay, argues that a queue put in
front of a slow system feels fast because the limit is gone, while the
bottleneck is unchanged. Failures become rarer and larger. Under lasting
overload you still choose between refusing new work and dropping some.

**Sizing for the average leaves nothing to recover with.** Microsoft lists
sizing consumers for average load as a benefit of a queue. The drain
arithmetic above says to keep spare capacity.

**Newest first.** Amazon's article and Google's book *Site Reliability
Engineering* both argue that under a backlog fresh work is often worth more than old. Amazon can move old messages to a second queue, worked on only when
the live one is empty. That rules out consumers that need order.

**The queue can become the slow part.** Netflix, the video streaming company,
put a queue into a chain of direct calls. When publishing waited for every
copy of the queue's data, one unavailable queue server slowed publishing.
Netflix chose to accept a bounded loss of data, which its speaker says is
wrong where nothing may be lost.

## Check yourself

<details>
<summary>1. When do you queue work, and when do you call directly?</summary>

Call directly by default, and whenever the caller needs the result to carry
on. Queue when "accepted" is enough and a late result is still useful.

</details>

<details>
<summary>2. Users upload a video, and converting it takes several minutes. How should the upload request reply?</summary>

Check the request, queue the conversion, and reply 202 Accepted with an
address where the client can check progress.

</details>

<details>
<summary>3. A consumer fault was fixed an hour ago and errors are at zero, but notifications still arrive two hours late. What is happening?</summary>

A backlog. Messages that arrived during the fault are still being worked off,
and the consumers have little spare capacity.

</details>

## Read or watch next

- **Amazon Builders' Library, "Avoiding insurmountable queue backlogs"**
  (about 20 minutes). What a queue costs in production, and thirteen defences.
  [Read](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)
- **Fred Hebert, "Queues Don't Fix Overload"** (under 10 minutes). The
  sharpest short case that a queue adds no capacity.
  [Read](https://ferd.ca/queues-don-t-fix-overload.html)
- **Bernd Ruecker, "Are You Done Yet?"** (article, 10 minutes). Why "we got
  your order" is not the result. The author sells workflow software and says
  so. [Read](https://www.infoq.com/articles/mastering-long-running-processes/)
- **Sharma Podila, "Microservices to Async Processing Migration at Scale"**
  (talk, 43 minutes). Netflix's move to a queue and what got harder. We read
  the transcript and did not watch it.
  [Watch](https://www.infoq.com/presentations/migration-microservices-scale/)

Reading times are our estimates, except the last two, which the pages state.

## Sources

What each source was used for, and how much of it we read. For the talk we
read the transcript. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Amazon Builders' Library, [Avoiding insurmountable queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/), 2019 | full text read | The caller is as available and fast as the queue; what the caller's errors show; double capacity to catch up in an hour; the 100 a second example; message age; dead-letter alarms; fast and backlogged modes and "can backfire"; newest first and the second queue; a message is offered again until it is done |
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), 2016 | partial read: the sections on queue management, load shedding, missing deadlines and deadline propagation, and the list item on in-flight requests | A slow call means more requests in progress; deadlines passed down the chain; newest first |
| Microsoft, [Queue-Based Load Leveling pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling), Azure Architecture Center | full text read; diagrams not seen | Bursts; a queue that grows without limit; low and steady load; one-way channel; repeats; order; loss without saving to disk; messages that can never be processed; limiting the drain rate; sizing for average load |
| Microsoft, [Asynchronous Request-Reply pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/async-request-reply), Azure Architecture Center | partial read: context, solution, considerations and when to use; not the example code | The 100 millisecond figure; 202, the status address and the 303 redirect; checking before accepting; polling or being told |
| AWS Well-Architected, [Implement loosely coupled dependencies](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_loosely_coupled_system.html), Reliability Pillar | full text read; one figure not seen; page marked by AWS as historical reference | A queue fits when a confirmation is enough; failures kept apart; real-time systems drop old requests |
| AWS Well-Architected, [Availability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html), Reliability Pillar | full text read; formulas are images, the worked numbers were read; page marked by AWS as historical reference | Hard dependency; the 99.99% and 99.97% example |
| AWS, [Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html), SQS Developer Guide | full text read | Moving a message after a set number of failed tries; allowing more than one try |
| Microsoft, [Poison Message Handling](https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/poison-message-handling), .NET Framework documentation (WCF) | partial read by the fact checkers in rounds 1 and 2: the opening definition and the passage on causes | The name "poison message" |
| IETF, [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.txt), 2022 | partial read: the section on 202 Accepted only | What 202 means; the work can still fail later |
| Fred Hebert, [Queues Don't Fix Overload](https://ferd.ca/queues-don-t-fix-overload.html), 2014 | full text read; sketches not seen | Back-pressure; a queue adds no capacity; rarer and larger failures; new ways to notice failure and tell the user |
| Marc Brooker, [Latency Sneaks Up On You](https://brooker.co.za/blog/2021/08/05/utilization.html), 2021 | full text read; graph not seen | A queue grows without limit when arrivals exceed completions |
| Sharma Podila, [Microservices to Async Processing Migration at Scale](https://www.infoq.com/presentations/migration-microservices-scale/), QCon Plus, 2021 | transcript read | The queue as the slow part; accepting a bounded loss |
| Bernd Ruecker, [Are You Done Yet? Mastering Long-Running Processes in Modern Architectures](https://www.infoq.com/articles/mastering-long-running-processes/), InfoQ, 2024 | full text read; figures not seen | Recommended reading. The difference between an acknowledgement and a result, which the page states in its own way |
| AWS, [Summary of the AWS Lambda Service Event in Northern Virginia](https://aws.amazon.com/message/061323/), 2023 | full text read | The Lambda incident and its three times |
| GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | partial read: summary, first and last timeline entries, and every passage on webhooks, queued jobs and the backlog | The GitHub incident |

**Our own reasoning, not taken from a source:**

- All arithmetic in "Rough numbers" except the two AWS and Amazon statements
  named there: the five-part chain, the hours of downtime, and the drain
  times. The chain figures assume independent failures.
- "Call it now" as the default, and the three questions in the picture.
  Question 2 combines Amazon's point that late results can be useless with
  AWS's advice that real-time systems drop old requests.
- The shoe repairer, the checkout, welcome email, driver alert and video
  examples, the plain-word glosses of API, HTTP, POST, GET, 200, 303 and
  firewall, and the example addresses in the code block.
- "Its reply takes as long as everything it calls, added together."
- Applying Amazon's 100 a second example to a caller that waits. Amazon
  wrote it about consumers reading from a queue.
- "A limit chosen for normal days can throw away work you still want",
  drawn from GitHub's account.
- In "Going deeper": the reading that a queue protects against a short
  failure and turns a long one into a debt, setting the drain arithmetic
  against sizing for the average, and that a second queue rules out ordered consumers.

Times in the Lambda account are Pacific Daylight Time, as AWS gives them. The
research notes and review reports for this page are kept in the project
repository.
