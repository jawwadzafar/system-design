# Fact check 2: sync-or-async

**Verdict: PASS**

Confirming round, checked 2026-12-24 by a different checker from round 1.
Scope: the changes in `changes-after-round-1.diff`, the eight round 1 wording
fixes, the round 1 ledger corrections, and whether the ledger still lists any
use that was cut. Claims the diff did not touch were not checked again; round
1 stands for those.

All fourteen linked ledger sources, and the Microsoft page on poison messages,
were downloaded again with a plain request. Every one returned HTTP 200 and
none refused. Passages were found in the page text itself. The research notes
were used only to find where to look.

No claim is `not supported`. No claim is `could not verify`. One wording fix
and three ledger corrections remain. None blocks the pass. The first ledger
correction (the link for the new row) should be made before the page is
published, because a ledger row without a link cannot be followed by a reader.

## Counts

| Verdict | Count |
|---|---|
| supported | 25 |
| supported with a wording fix | 1 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 10 |
| **Total checked this round** | **36** |

## Fixes that matter most

1. **Ledger, the "poison message" row.** It has no link, and its label
   "(previous versions)" is not what the page is: the page is live .NET
   Framework documentation for Windows Communication Foundation (WCF).
   "Previous Versions" appears only as a footer link on the site. Replace the
   row with the exact row under "Ledger findings" below.
2. **Ledger, the Amazon row.** The new sentence "A queue keeps a message, and
   offers it again, until a consumer confirms the work is done" rests on the
   Amazon article, and the row does not list it. Add "a message is offered
   again until it is done" to that row's uses.
3. **Claim B22, "GitHub then raised the limit".** GitHub says the increase was
   "for the time being". Replace "GitHub then raised the limit." with "GitHub
   raised it for a time." (same length).

## (a) Round 1 fixes: were they applied?

All eight wording fixes, the missing label and the three ledger corrections
were applied. Each revised sentence was checked against the source again.

| # | Round 1 claim | Now on the page | Applied | Verdict | Source and passage |
|---|---|---|---|---|---|
| A1 | 14 | "says an API ... used by clients usually replies in about 100 milliseconds or less. That is a stated figure, not a measurement." | yes, exact | supported | Microsoft, Asynchronous Request-Reply: "In most cases, APIs for a client application respond in about 100 milliseconds (ms) or less." Ledger use also changed to "The 100 millisecond figure" |
| A2 | 55 | "GitHub says it also had to avoid overloading the systems receiving them." | yes, exact | supported | GitHub, entry at 16:45 UTC on 22 October: "we had to balance the increased load represented by the backlog, potentially overloading our ecosystem partners with notifications, and getting our services back to 100%" |
| A3 | 71 | "one unavailable queue server slowed publishing" | yes | supported | Podila transcript: "if ... any broker were to be unavailable, and if you were waiting for acknowledgment from all of them, obviously your processing is going to slow down" |
| A4 | 34 | "can lose them in a crash" | yes | supported | Microsoft, Queue-Based Load Leveling: "If the broker doesn't persist messages to durable storage, a crash or capacity limit can cause enqueued data to be lost" |
| A5 | 67 | "fresh work is often worth more than old" | yes | supported | Amazon: sidelining old traffic "frees up consumer resources to work on fresh messages more quickly"; round 1 passages stand |
| A6 | 68 | "Amazon can move old messages to a second queue" | yes | supported | Amazon: "we can also sideline old traffic ... a backlog queue that we work through only after we're caught up on the live queue" |
| A7 | 74 | "thirteen defences" | yes | supported | Counted again: thirteen headed techniques under "Amazon's approach", from "Separating workloads into separate queues" to "Plan for cross-host debugging" |
| A8 | 11 | "AWS's advice that real-time systems drop old requests" | yes, exact | supported | AWS REL04-BP02: "in most hard real-time systems, requests older than a threshold time (often seconds) should be considered stale ... and not processed" |
| A9 | 69 | Own-reasoning list now ends "and that a second queue rules out ordered consumers" | yes | own inference | Labelled. Reasoning holds: Amazon calls the second queue "one way to approximate LIFO ordering" |

Round 1 ledger corrections: the Google row now names "the list item on
in-flight requests" (applied); the Queue-Based Load Leveling row now says
"messages that can never be processed" and a separate row carries the name
(applied, but see ledger finding 1); both AWS Well-Architected rows now say
"page marked by AWS as historical reference" (applied, and the banner is
still on both pages: "This whitepaper is for historical reference only and
will be deprecated in the future").

## (b) New or changed claims

Location key as in round 1: SA short answer, PW in plain words, WC when to
choose what, CO what it costs, HF how it fails, GD going deeper, CY check
yourself, LG ledger and own-reasoning list.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| B1 | "A direct call is simpler" | SA | own inference | Labelled ("'Call it now' as the default"). Consistent with Microsoft: "adding queueing complexity provides little benefit" | none |
| B2 | "A queue does not speed the work up. After a stoppage it holds everything that arrived" | SA | supported | Hebert: a queue as a buffer is "a bigger buffer to accumulate data that is in-flight"; Amazon: "when processing stops but messages keep arriving, the message debt can accumulate into a large backlog" | none |
| B3 | "The consumer stands where the other part stood in the direct call" | PW | supported | Microsoft, Queue-Based Load Leveling, Solution: "Place a queue between the task and the service ... The service retrieves messages from the queue and processes them" | none |
| B4 | AWS guidance: a queue fits when a confirmation is enough (the Microsoft sentence before it was cut) | WC | supported | AWS REL04-BP02: "where an acknowledgment that a request has been registered will suffice". The cut Microsoft use was removed from the ledger | none |
| B5 | "Your driver is outside" alert an hour late is useless | WC | own inference | Labelled ("driver alert" in the examples bullet) | none |
| B6 | "An API is the set of requests a server accepts from other programs" | WC | own inference | Labelled as the project's gloss. Fair for the web APIs the Microsoft page is about ("Most API calls use HTTP or HTTPS") | none |
| B7 | 202 is "a status code from HTTP, the rules web requests follow" | WC | supported | RFC 9110, section 15.3.3, "202 Accepted". The gloss of HTTP is labelled as the project's | none |
| B8 | "POST sends something new, and GET fetches" | WC | own inference | Labelled. Simplifies RFC 9110: section 9.3.1, GET "requests transfer of a current selected representation"; section 9.3.3, POST asks the resource to "process the representation enclosed in the request". Fits the code block, where POST starts a new export | none |
| B9 | "200 means 'here is your answer', and 303 means 'look at this other address'" | WC | own inference | Labelled. RFC 9110, section 15.3.1: "the request has succeeded"; section 15.4.4: "the server is redirecting the user agent to a different resource". The ledger records the RFC as read for 202 only; I read these four sections for this check | none |
| B10 | "Code in a browser cannot easily receive requests, and neither can a client behind a firewall" | WC | supported | Microsoft, Asynchronous Request-Reply, When to use: "client-side code, like browser applications, and those constraints make callback endpoints difficult to provide"; "can't send callbacks because of firewall restrictions on the client side" | none |
| B11 | A firewall is "a filter that blocks incoming traffic" | WC | own inference | Labelled. A simplification that fits the sense Microsoft uses | none |
| B12 | "the queue grows without limit" ("and so does the wait" was cut) | WC | supported | Microsoft: "the queue continues to grow and latency increases"; Brooker: "if ⍴>1 for a long time then the queue grows without bound" | none |
| B13 | Spare capacity is "how much more work they can do than normally arrives" | WC | supported | A definition, and the one the page's drain arithmetic uses; matches Amazon's "double the system's capacity" framing | none |
| B14 | "A queue keeps a message, and offers it again, until a consumer confirms the work is done" | CO | supported | Amazon: "Rather than dropping messages when a failure occurs, the queue re-drives the messages until they are successfully processed"; the consumer works by "processing messages, and finally deleting them once it's done"; a message not deleted "remains in-flight from the perspective of SQS for the VisibilityTimeout". Microsoft's WCF page says the same of its queues: an aborted receive "leaves the message in the queue so that the message is retried". The page itself gives the two limits (dead-letter queue, age limit) further down | Ledger only; see ledger finding 2 |
| B15 | "Most queue services may deliver a message more than once, so the consumer must be safe to run twice" | CO | supported | Microsoft: "Most queue services deliver messages with at-least-once semantics ... Design consumer logic to be idempotent" | none |
| B16 | "The caller can now hand work over only while the queue is working, and only as fast as the queue accepts it" | CO | supported | Amazon: "our producer availability matches the SQS availability"; "producer-observed latency mirrors the latency of our queue service itself" | none |
| B17 | "The caller sees only whether the queue said 'accepted'. Work that fails later does not show up in the caller's errors, and you need another way to notice it and tell the user" | CO | supported | Amazon: "Measuring error rates from the producer perspective gives us part of the availability picture, but not much of it". Hebert: you "require new ways to detect failures and communicate them back to users". The cut sentence on request identifiers was removed from the ledger | none |
| B18 | 100 a second at 0.1 seconds is 10 at once, at 10 seconds 1,000; "The numbers are Amazon's, from an example about consumers; applying them to a waiting caller is ours" | HF | supported | Amazon, citing Little's Law: "100 messages / sec at 100 ms average, it would consume 10 threads on average. If the latency suddenly spiked to 10 seconds, it would suddenly use 1,000 threads". The passage is about a system consuming messages. Redone: 100 × 0.1 = 10; 100 × 10 = 1,000. The transfer to a caller is labelled in the text and in the list | none |
| B19 | "pass the same deadline on to whatever that part calls in turn" | HF | supported | SRE book, deadline propagation: "The tree of RPCs emanating from an initial request will all have the same absolute deadline" | none |
| B20 | "keep spare consumer capacity, so a backlog can be cleared at all" | HF | own inference | Follows from the labelled drain arithmetic: with no capacity above the arrival rate the pile never shrinks | none |
| B21 | "do not clear a backlog faster than the parts your consumers call can take, or it overloads them next" | HF | supported | Microsoft: autoscaling without bounding the downstream rate "only moves the overload to downstream dependencies"; Amazon: other systems "might not be prepared to handle a huge increase" | none |
| B22 | "GitHub then raised the limit" | HF | supported with a wording fix | GitHub, 16:45 UTC entry: "Upon discovering this, we paused that processing and pushed a change to increase that TTL for the time being." The raise is stated; so is that it was temporary, which the page drops | Replace "GitHub then raised the limit." with "GitHub raised it for a time." |
| B23 | "a limit chosen for normal days can throw away work you still want" | HF | own inference | Labelled as drawn from GitHub's account. The page does not claim GitHub said its limit was chosen that way. Reasoning holds: the drops followed a day-long pause, and GitHub raised the limit on finding them | none |
| B24 | A malformed message that fails again and again "is called a poison message" | HF | supported | Microsoft, "Poison Message Handling": "A poison message is a message that has exceeded the maximum number of delivery attempts to the application"; "Messages can also become poison if they contain invalid information"; the application "can get stuck in a loop receiving and aborting the same message". The behaviour itself: Queue-Based Load Leveling, "cycle indefinitely and block the queue" | Ledger only; see ledger finding 1 |
| B25 | "The drain arithmetic above says to keep spare capacity" (Brooker example cut) | GD | own inference | Labelled ("setting the drain arithmetic against sizing for the average"). Microsoft passage unchanged: "enough service instances to meet the requirements for an average load rather than the peak load" | none |
| B26 | Self-check answer 3, shortened: a backlog still being worked off, with little spare capacity | CY | supported | Restates the drain arithmetic and the Lambda account without change | none |
| B27 | Lambda paragraph, one word cut ("meanwhile") | HF | supported | Times read again in the AWS summary: 11:49 AM PDT, 1:45 PM PDT, 3:37 PM PDT | none |

A note that is not a fact finding: after the new sentence was inserted,
"receiving them" in the GitHub paragraph follows "raised the limit", so "them"
has lost its referent (the notifications). That is for the writer and the
comprehension review.

## Wording fixes, in one place

| Claim | Replace | With |
|---|---|---|
| B22 | "GitHub then raised the limit." | "GitHub raised it for a time." |

## Ledger findings

Access levels still match the research log. Nothing on the page rests on
`model memory` or `secondary summary`. The talk is still recorded as
`transcript read`, and the page still says no video was watched.

1. **The "poison message" row: add the link, correct the label.** I found the
   page round 1 read. Its opening sentence is the one round 1 quoted, word for
   word. It is titled "Poison Message Handling", sits in the Windows
   Communication Foundation (WCF) part of Microsoft's .NET Framework
   documentation, and returned HTTP 200. It is not in a "previous versions"
   archive. I read the opening section and the passage on why messages become
   poison, which is more than round 1 recorded. Exact row:

   ```text
   | Microsoft, [Poison Message Handling](https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/poison-message-handling), .NET Framework documentation (WCF) | partial read by the fact checkers in rounds 1 and 2: the opening definition and the passage on causes | The name "poison message" |
   ```

2. **Amazon row, one use missing.** Add "a message is offered again until it
   is done" to the uses (claim B14).
3. **AWS "loosely coupled" row, a dropped condition.** The use "old requests
   should not be processed" leaves out that AWS says this of real-time
   systems. The own-reasoning list now has it right. Replace "old requests
   should not be processed" with "real-time systems drop old requests".

**(c) Uses that were cut.** The ledger no longer lists any. Checked one by one:

| Cut from the page | Ledger use removed |
|---|---|
| Microsoft: a queue may not suit a caller that needs a quick answer | "When a queue may not suit" removed from the Queue-Based Load Leveling row |
| Amazon's request identifier in each message | "error rates and request identifiers" became "what the caller's errors show", which the page still uses (B17) |
| Amazon prefers to accept a retail order | "accepting retail orders" removed |
| Brooker's 1 item at 50% busy and 99 at 99% | removed; the row keeps "A queue grows without limit", still on the page (B12) |
| The fraud check example | replaced by "driver alert" in the own-reasoning list |
| "Check that the limit suits a long outage" | replaced by the new sentence in the own-reasoning list |

Every use that remains in a changed row is still on the page: Hebert's "a
queue adds no capacity" survives in the summary line and in "Read or watch
next"; "limiting the drain rate" survives as B21; "old requests" survives in
the own-reasoning note on question 2; "the work can still fail later" survives
in "Harder to see".

Access levels I can raise: only the poison message row, as written above.

## Honesty rules

- Copied text: still one marked two-word quotation ("can backfire"). The new
  sentences are in the project's own words.
- Copied figures: none. The three images were not changed by the diff.
- Invented numbers: none added. The only numbers touched (10 and 1,000 at
  once) are Amazon's and are now credited in the sentence itself.
- Conditions: the 100 millisecond figure now reads as a description of the
  usual case. B22 drops "for the time being"; fix given.
- Incidents: both remain first-party.

## Link findings

All fourteen ledger links and the four read-next links returned HTTP 200 on
2026-12-24 and lead to the titles given. The poison message page returned HTTP
200 at the address in ledger finding 1. The page still says the idempotency
page is not yet published and does not link to it; that page exists as a draft
with status `in-review`, so the sentence is true today.

## What I could not check

- Claims the diff did not change. Round 1 covers them.
- Images inside the sources, and the video of the Netflix talk. No changed
  claim rests on either.
- Whether every queue product offers a message again until it is confirmed.
  B14 is supported for the services the sources describe, and the next
  sentence on the page limits repeats to "most queue services".
