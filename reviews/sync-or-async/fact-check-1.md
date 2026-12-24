# Fact check 1: sync-or-async

**Verdict: PASS**

Checked 2026-12-24 against the sources themselves. All fourteen ledger sources
were downloaded again with a plain request (every one returned HTTP 200, none
refused) and the passages were found in the page text. The research notes were
used only to find where to look.

No claim is `not supported`. No claim is `could not verify`. Eight wording
fixes, one missing own-reasoning label and three ledger corrections are listed; none blocks the pass, all should
be made.

## Counts

| Verdict | Count |
|---|---|
| supported | 56 |
| supported with a wording fix | 8 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 12 |
| own inference (not labelled, reasoning holds) | 1 |
| **Total** | **77** |

## Fixes that matter most

1. **Claim 14, the 100 ms figure.** Microsoft describes what usually happens
   ("In most cases, APIs for a client application respond in about 100
   milliseconds (ms) or less"). It does not set an expectation. Replace
   "expects an API (application programming interface) used by clients to
   reply in about 100 milliseconds or less. That is a stated expectation, not
   a measurement." with "says an API (application programming interface) used
   by clients usually replies in about 100 milliseconds or less. That is a
   stated figure, not a measurement."
2. **Claim 43, GitHub "paced the rest".** GitHub says it "had to balance" the
   backlog load against "potentially overloading our ecosystem partners with
   notifications". It does not say it paced or rate-limited delivery. Replace
   "GitHub also paced the rest, to avoid overloading the systems receiving
   them." with "GitHub says it also had to avoid overloading the systems
   receiving them."
3. **Claim 58, Netflix "all publishing".** The speaker says the publisher
   slowed down and that it caused an unexpected outage; "all" is not in the
   transcript. Replace "slowed all publishing" with "slowed publishing".

## Claims

Location key: SA short answer, PW in plain words, WC when to choose what, CO
what it costs, RN rough numbers, HF how it fails, GD going deeper, CY check
yourself, RW read or watch next, LG ledger and own-reasoning list.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "Call it now" is the default | SA, WC table, CY 1 | own inference | Labelled in the own-reasoning list. Consistent with Microsoft's "might not be suitable when the caller requires a low-latency, synchronous response" | none |
| 2 | A queue adds no capacity; after a stoppage everything that arrived must be worked off | SA | supported | Hebert: a queue as buffer is "a bigger buffer"; Amazon: "Asynchronous services build up backlogs during outages" | none |
| 3 | Definitions of synchronous call, asynchronous hand-off, message, queue, consumer | PW | supported | Standard usage, consistent with Microsoft Queue-Based Load Leveling and the Amazon article | none |
| 4 | Diagram 1 (SVG text, title, desc, alt text): request and result-or-error; message and "accepted"; consumer works later, caller no longer waiting | PW, `wait-or-hand-over.svg` | supported | Matches the page text and Microsoft's description of the pattern. No numbers in the file | none |
| 5 | "Accepted" is not "done"; the caller does not know whether there will be a result | PW, CO | supported | RFC 9110, section 15.3.3: processing "has not been completed"; the request "might or might not eventually be acted upon" | none |
| 6 | Microsoft: a queue may not suit a caller that needs a quick answer in the reply | WC step 1 | supported | Queue-Based Load Leveling, "This pattern might not be suitable when: The caller requires a low-latency, synchronous response" | none |
| 7 | AWS: a queue fits when a confirmation that the request was recorded is enough | WC step 1 | supported | Well-Architected REL04-BP02: suitable for "any interaction that does not need an immediate response and where an acknowledgment that a request has been registered will suffice" | none |
| 8 | AWS expands to Amazon Web Services, Amazon's cloud business | WC step 1 | supported | Common knowledge; consistent with every AWS page fetched | none |
| 9 | A queue can deliver work minutes or hours late | WC step 2 | supported | Amazon: backlog "driving up processing time"; the multi-tenant example reaches 300 minutes | none |
| 10 | Checkout, welcome email, fraud check examples | WC | own inference | Labelled in the own-reasoning list | none |
| 11 | Question 2 combines Amazon (late results useless) with AWS (do not process old requests) | WC, LG | supported with a wording fix | Amazon: "Work can be completed too late for the results to be useful". AWS: "in most hard real-time systems, requests older than a threshold time (often seconds) should be considered stale". The own-reasoning line drops AWS's condition | In the own-reasoning list replace "AWS's advice not to process old requests" with "AWS's advice that real-time systems drop old requests" |
| 12 | Table of three options | WC | own inference | The project's own arrangement; rows consistent with the two Microsoft patterns | none |
| 13 | API stands for application programming interface | WC | supported | Standard expansion | none |
| 14 | Microsoft "expects" a client-facing API to reply in about 100 ms or less; "a stated expectation, not a measurement" | WC | supported with a wording fix | Asynchronous Request-Reply, Context and problem: "In most cases, APIs for a client application respond in about 100 milliseconds (ms) or less." A description of the usual case, not an expectation or target | See fix 1 above |
| 15 | Work that takes seconds or minutes cannot fit in the reply | WC | supported | Same page: back-end work "takes a few seconds" or runs "for minutes"; "you can't wait for the work to finish before you send a response" | none |
| 16 | The server checks the request, queues the work, replies 202 Accepted | WC, CY 2 | supported | Same page, Solution: validate before starting; "returns an HTTP 202 (Accepted) status code"; the example places a message in a queue | none |
| 17 | 202 means "received, not finished" | WC | supported | RFC 9110, section 15.3.3: "accepted for processing, but the processing has not been completed" | none |
| 18 | Code block: POST gives 202 with a status address; GET status gives 200 with a pending body; later GET gives 303 See Other pointing to the result | WC | supported | Microsoft steps 1 to 3: 202; status endpoint "returns HTTP 200 because the work is pending"; then "returns HTTP 303 (See Other) to redirect to the resource". Microsoft carries the addresses in a Location header; the block's "check:" and "go to:" are the project's labels and the ledger says the addresses are its own. Not misleading | none |
| 19 | The caller asks the status address until "pending" becomes a pointer to the result | WC | supported | Same passage | none |
| 20 | Check before accepting; reject a malformed request at once with an error | WC | supported | Microsoft: "The API should validate the request ... If the request isn't valid, reply immediately with an error code like HTTP 400" | none |
| 21 | "Only failures you cannot know in advance should arrive later" | WC | own inference | Follows from claim 20 and RFC 9110 ("might be disallowed when processing actually takes place"). Not in the own-reasoning list, but a direct consequence; acceptable | none |
| 22 | Asking again and again is called polling | WC | supported | Microsoft: "HTTP polling, in which the client periodically issues new requests to check status" | none |
| 23 | Where the caller can receive requests the server can tell it; browser code and clients behind a firewall often cannot | WC | supported | Microsoft, When to use: "client-side code, like browser applications ... make callback endpoints difficult to provide"; "can't send callbacks because of firewall restrictions on the client side" | none |
| 24 | A queue stores a burst and consumers work through it at a steady pace | WC | supported | Queue-Based Load Leveling, context and solution | none |
| 25 | If messages keep arriving faster than they are finished, the queue grows without limit and so does the wait | WC | supported | Microsoft: "If your average producer rate exceeds the consumer rate, the queue continues to grow and latency increases"; Brooker: the queue "grows without bound" | none |
| 26 | Low and steady load: a queue adds parts for little gain | WC | supported | Microsoft: "The workload volume is predictably low and stable, so adding queueing complexity provides little benefit" | none |
| 27 | Diagram 2 (SVG text, desc, alt text): three questions and four outcomes | WC, `three-questions.svg` | own inference | Labelled ("the three questions in the picture"). The file's boxes, yes and no branches, desc and the page's alt text agree with each other and with the table | none |
| 28 | "Its reply takes as long as everything it calls, added together" | CO | own inference | Labelled. Holds for calls made one after another, which is the chain the page describes; calls made in parallel would not add | none |
| 29 | AWS calls it a hard dependency | CO | supported | Well-Architected, Availability: "hard dependencies on other systems, where an interruption in a dependent system directly translates to an interruption of the invoking system" | none |
| 30 | A queue carries work one way; a result needs a second path | CO | supported | Microsoft: "Message queues are a one-way communication mechanism. If a task expects a reply ... you might need to implement a mechanism" | none |
| 31 | Most queue services may deliver a message more than once; the consumer must be safe to run twice | CO | supported | Microsoft: "Most queue services deliver messages with at-least-once semantics ... Design consumer logic to be idempotent" | none |
| 32 | No promised order with several consumers | CO | supported | Microsoft: "doesn't preserve the original submission order under all conditions, especially when multiple consumers process messages in parallel" | none |
| 33 | To the caller the system is as available and as fast as the queue | CO | supported | Amazon: "our producer availability matches the SQS availability"; "producer-observed latency mirrors the latency of our queue service" | none |
| 34 | A queue that does not save messages to disk "loses them in a crash" | CO | supported with a wording fix | Microsoft: "a crash or capacity limit can cause enqueued data to be lost". The source says can, the page says does | Replace "loses them in a crash" with "can lose them in a crash" |
| 35 | The caller's error rate shows only the queue's health; Amazon puts a request identifier inside each message | CO | supported | Amazon: producer error rates give "part of the availability picture, but not much of it"; "we propagate a request id around in our queued messages" | none |
| 36 | Availability is the share of time a system is working | RN | supported | AWS Availability page: "a percentage uptime ... over a period of time" | none |
| 37 | Multiply availabilities along hard dependencies; AWS example of three at 99.99% reaching 99.97% | RN | supported | AWS: "99.99% × 99.99% × 99.99% = 99.97%", "can theoretically achieve". Redone: 0.9999 cubed is 0.99970 | none |
| 38 | Five parts at 99.9% give 0.995, or 99.5% | RN | own inference | Labelled. Redone: 0.999 to the fifth power is 0.99501 | none |
| 39 | 8,760 hours in a year; about 44 hours down for the chain, about 9 for one part; assumes independence | RN | own inference | Labelled, with the condition stated. Redone: 365 × 24 = 8,760; 0.005 × 8,760 = 43.8; 0.001 × 8,760 = 8.76. (Unrounded, the chain is 43.7 hours; still "about 44".) AWS's own table gives 8 hours 45 minutes for 99.9% | none |
| 40 | Backlog of 360,000 after an hour at 100 a second; drain times 1, 4 and 10 hours at 200, 125 and 110 a second | RN | own inference | Labelled. Redone: 100 × 3,600 = 360,000; 360,000 ÷ 100 = 3,600 s = 1 h; ÷ 25 = 14,400 s = 4 h; ÷ 10 = 36,000 s = 10 h | none |
| 41 | Chart: labels, values, bar lengths, desc, alt text, caption "Derived, not measured" | RN, `hours-to-clear-backlog.svg` | own inference | Labelled as derived in the file and in the caption. Values 1, 4 and 10 hours match claim 40. Bar widths redone from the path data (straight run plus the 4-unit rounded end): 16, 64 and 160 units, exactly 16 per hour as the file's comment says. Alt text: 200 is twice 100, 125 is a quarter more, 110 is a tenth more. All correct | none |
| 42 | Amazon: catching up in one hour after an hour-long stop takes double the usual capacity | RN | supported | Amazon: "an hour-long outage ... recovering from the outage requires double the system's capacity for another hour after the recovery" | none |
| 43 | Slow call: more requests in progress, each occupying memory | HF | supported | SRE book, "Increased number of in-flight requests": "more requests are handled concurrently ... affects almost all resources, including memory" | none |
| 44 | Number in progress is arrivals per second times seconds each; Amazon's example of 100 a second at 0.1 s giving 10 and at 10 s giving 1,000, written about consumers | HF | supported | Amazon, citing Little's Law: "100 messages / sec at 100 ms average, it would consume 10 threads on average ... spiked to 10 seconds, it would suddenly use 1,000 threads". Applying it to a waiting caller is labelled as the project's own | none |
| 45 | Deadline passed down the chain, so no part keeps working for a caller that has given up | HF | supported | SRE book, "Deadline propagation": all calls in the tree "have the same absolute deadline"; without it server C works on a request already abandoned | none |
| 46 | Lambda, 2023: service that runs customers' code on request; a fault in part of one region began at 11:49 AM | HF | supported | AWS summary: event of June 13th, 2023 in the Northern Virginia Region; at "11:49 AM PDT" the frontend fleet "crossed a capacity threshold ... within a single cell"; "invocations within other Lambda cells were not affected". "Part of one region" is a fair reading of one cell | none |
| 47 | Direct calls fully recovered by 1:45 PM | HF | supported | "By 1:45 PM PDT, Lambda was fully recovered for synchronous function invocations" | none |
| 48 | Queued work had piled up; working through it took until 3:37 PM, nearly two more hours | HF | supported | "saw an increase in their event backlog"; "Between 1:45 PM and 3:37 PM PDT, Lambda completed processing the backlog of asynchronous events". Redone: 1 hour 52 minutes | none |
| 49 | Times are Pacific Daylight Time, as AWS gives them | LG | supported | Every time in the summary is marked PDT | none |
| 50 | Record how long a message waited; Amazon uses that age as the quick sign of being behind | HF | supported | Amazon: "we focus more on measuring the age of messages ... This quickly catches cases where the systems are behind"; "every time we take a message off the queue, we can log" | none |
| 51 | Limit how fast consumers drain so the backlog does not overload what they call next | HF, CY 3 | supported | Microsoft: "Autoscaling without bounding consumers' aggregate downstream rate only moves the overload to downstream dependencies"; Amazon: other systems "might not be prepared to handle a huge increase" | none |
| 52 | GitHub, 2018: a day-long incident; it paused queued jobs on purpose to protect its data | HF | supported | GitHub: "degraded service for 24 hours and 11 minutes"; "an explicit choice to partially degrade site usability by pausing webhook delivery and GitHub Pages builds instead of jeopardizing data" | none |
| 53 | Over five million notifications to other systems were waiting | HF | supported | "There were over five million hook events and 80 thousand Pages builds queued" | none |
| 54 | About 200,000 had outlived a time limit inside GitHub and were dropped | HF | supported | "we processed ~200,000 webhook payloads that had outlived an internal TTL and were dropped" | none |
| 55 | GitHub "paced the rest, to avoid overloading the systems receiving them" | HF | supported with a wording fix | "we had to balance the increased load represented by the backlog, potentially overloading our ecosystem partners with notifications, and getting our services back to 100%". Balancing is stated; pacing is not. What GitHub does report is pausing processing to raise the TTL | See fix 2 above |
| 56 | "Check that the limit suits a long outage" | HF | own inference | Labelled as drawn from GitHub's account; GitHub raised the TTL after the drops | none |
| 57 | A malformed message fails, is offered again without end, and can block those behind it; it is called a poison message | HF | supported | Phenomenon: Microsoft Queue-Based Load Leveling, "malformed data ... cycle indefinitely and block the queue". The name is not on that page, nor in the Amazon article or the SQS page; see ledger finding 2. I confirmed the name in Microsoft's "Poison Message Handling" page ("A poison message is a message that has exceeded the maximum number of delivery attempts"), which is not in the ledger | Ledger only; see ledger finding 2 |
| 58 | After a set number of failed tries, move the message to a dead-letter queue and alarm; allow more than one try | HF | supported | SQS guide: maxReceiveCount "is the number of times a consumer can receive a message ... before it is moved"; "set to a low value such as 1, one failure ... would cause the message to move"; Amazon: "We alarm if there are any messages in this queue" | none |
| 59 | Amazon treats any message in a dead-letter queue as a sign of a bug | HF | supported | Amazon: "because it means we have a bug that we need to fix" | none |
| 60 | Microsoft and AWS say a queue improves availability because a failure in one part is kept from the others | GD | supported | Microsoft: "helps maximize availability because service delays don't immediately and directly affect the application"; AWS: "Failure in one component is isolated from others" | none |
| 61 | Amazon's engineers write that the gain "can backfire"; fast mode and backlogged mode; leaving the second can take a long time | GD | supported | Exact words: "queueing that is meant to improve availability can backfire". "two modes of operation, or bimodal behavior ... fast mode"; "it can take a great deal of time to work through the backlog". The two-word quotation is marked and accurate | none |
| 62 | "A queue protects the caller from a short failure, and turns a long one into a debt" | GD | own inference | Labelled ("Our reading") and in the own-reasoning list. Amazon itself uses "message debt" | none |
| 63 | Hebert, 2014: slowness limits intake; a queue feels fast because the limit is gone while the bottleneck is unchanged; failures rarer and larger; under lasting overload choose between refusing and dropping | GD | supported | Dated 2014/11/19. "It slows down the rate at which users can input data"; "The application that was sluggish is now fast again"; "making failures more rare, but you're making their magnitude worse"; "blocking on input (back-pressure), or dropping data on the floor (load-shedding)" | none |
| 64 | Amazon: refusing is not always right; it prefers to accept a retail order and sort priorities afterwards | GD | supported | "Backpressure is not suitable for all systems at Amazon ... we tend to prefer to accept orders even if a backlog builds up ... plenty of prioritization behind the scenes" | none |
| 65 | Microsoft lists sizing for average load as a benefit | GD | supported | "you only need enough service instances to meet the requirements for an average load rather than the peak load" | none |
| 66 | Brooker, 2021: one server and a queue; average items in the system 1 at 50% busy and 99 at 99%; real systems are less tidy | GD | supported | "at ⍴=0.5 (about half utilized), E[N] is 1. At ⍴=0.99, it's 99". Redone from his formula: 0.5 ÷ 0.5 = 1; 0.99 ÷ 0.01 = 99. Footnote: "real systems aren't like this". Year from the URL path | none |
| 67 | Amazon and the SRE book both argue that under a backlog fresh work is "usually" worth more than old | GD | supported with a wording fix | Amazon limits it: "Real time systems ... prefer LIFO-ish behavior". SRE book: LIFO "can reduce load by removing requests that are unlikely to be worth processing". Neither says usually | Replace "is usually worth more than old" with "is often worth more than old" |
| 68 | Amazon "moves" old messages to a second queue, worked on only when the live one is empty | GD | supported with a wording fix | Amazon: "we can also sideline old traffic ... a backlog queue that we work through only after we're caught up on the live queue". Offered as an option, not a standing practice | Replace "Amazon moves old messages" with "Amazon can move old messages" |
| 69 | "That rules out consumers that need order" | GD | own inference, not labelled | Sound reasoning (Amazon calls it a way "to approximate LIFO ordering"), but the sentence is the project's and is not in the own-reasoning list | Add to the last own-reasoning bullet: "and that a second queue rules out ordered consumers" |
| 70 | Netflix put a queue into a chain of direct calls | GD | supported | Transcript: "Between the playback API service and the request processor, we introduced a durable queue" | none |
| 71 | When publishing waited for every copy, one unavailable queue server "slowed all publishing" | GD | supported with a wording fix | Transcript: "if ... any broker were to be unavailable, and if you were waiting for acknowledgment from all of them, obviously your processing is going to slow down"; Q and A: "the publisher slowed down waiting for acknowledgments that it could not get". "All" is not stated | See fix 3 above |
| 72 | Netflix accepted a bounded loss of data; the speaker says that is wrong where nothing may be lost | GD | supported | "an upper bound on what is the worst case data loss"; "If your application must not lose any items of data, then you may want to pick acknowledgment from all brokers" | none |
| 73 | Self-check answers 1 to 3 | CY | supported | Restate claims 1, 16, 40 and 51 without change | none |
| 74 | Read next: Amazon article "about 20 minutes", "a dozen defences" | RW | supported with a wording fix | The section "Amazon's approach" has thirteen headed techniques, from separate queues to cross-host debugging. Length is the project's estimate (about 4,300 words of article text); reasonable | Replace "a dozen defences" with "thirteen defences" |
| 75 | Read next: Hebert "under 10 minutes" | RW | supported | About 1,900 words; the project's estimate, stated as such | none |
| 76 | Read next: Ruecker, article, 10 minutes; the author sells workflow software and says so | RW | supported | Page: "Jul 15, 2024 10 min read"; "I need to be transparent here ... co-founded Camunda"; "we got your order ... is not the desired result" | none |
| 77 | Read next: Podila talk, 43 minutes; transcript read, not watched; the last two times are stated by the pages | RW | supported | Page shows 43:27 and carries a full transcript; QCon Plus November 2021 | none |

## Wording fixes, in one place

| Claim | Replace | With |
|---|---|---|
| 14 | "expects an API (application programming interface) used by clients to reply in about 100 milliseconds or less. That is a stated expectation, not a measurement." | "says an API (application programming interface) used by clients usually replies in about 100 milliseconds or less. That is a stated figure, not a measurement." |
| 55 | "GitHub also paced the rest, to avoid overloading the systems receiving them." | "GitHub says it also had to avoid overloading the systems receiving them." |
| 71 | "slowed all publishing" | "slowed publishing" |
| 34 | "loses them in a crash" | "can lose them in a crash" |
| 67 | "is usually worth more than old" | "is often worth more than old" |
| 68 | "Amazon moves old messages" | "Amazon can move old messages" |
| 74 | "a dozen defences" | "thirteen defences" |
| 11 | "AWS's advice not to process old requests" (own-reasoning list) | "AWS's advice that real-time systems drop old requests" |

Net change to the page body: two words added, one removed.

## Ledger findings

The ledger is honest. Every access level matches the research log, no claim
rests on `model memory` or `secondary summary`, the talk is recorded as
`transcript read` and the page says twice that no video was watched. Three
corrections:

1. **Google SRE row, parts read.** The claim "a slow call means more requests
   in progress" rests on the list item "Increased number of in-flight
   requests", which sits in the chapter's section on CPU exhaustion. The
   research log records that item as read; the ledger's list of parts omits
   it. Add "and the list item on in-flight requests".
2. **The name "poison message".** The ledger credits "poison messages" to the
   Microsoft Queue-Based Load Leveling page. That page describes the problem
   but never uses the name, and neither do the Amazon article or the SQS
   dead-letter page. I read the definition in Microsoft, "Poison Message
   Handling" (.NET Framework documentation, previous versions, on
   learn.microsoft.com): partial read by the fact checker, the opening
   definition only. Either add that row for the name, or change the ledger
   entry to "messages that can never be processed" and keep the name as common
   usage. The first is better.
3. **Two AWS Well-Architected rows.** Both pages carry a banner: "This
   whitepaper is for historical reference only and will be deprecated in the
   future." The research log records it; the ledger does not. Add "page marked
   by AWS as historical reference" to both rows, so a reader knows.

Access levels I can confirm or raise: none raised. I read the passages each
claim rests on and searched each page for contrary statements; I did not read
any source more fully than the log records. For the GitHub analysis I read the
summary, the entries at 23:19 UTC on 21 October and at 16:24, 16:45 and 23:03
UTC on 22 October, which is within the logged partial read. The five million
and 200,000 figures are in the 16:45 entry and are correct.

## Honesty rules

- Copied text: one marked two-word quotation ("can backfire"), accurate. No
  other source wording is reproduced.
- Copied figures: none. All three images are the project's own.
- Invented numbers: none. Every number is either in a source or derived on the
  page with its working shown and labelled.
- Conditions: the chain arithmetic states its independence assumption; the
  Lambda times state their time zone. The 100 ms figure needs fix 1.
- Incidents: both are first-party accounts (AWS and GitHub).

## Link findings

All fourteen ledger links and the four read-next links returned HTTP 200 on
2026-12-24 and lead to the titles the page gives them. The two internal links
(`requirements-first.md`, `estimate-load.md`) and the three image paths
resolve to files in the repository. The page says the idempotency page is not
yet published and does not link to it; a draft exists, so that sentence will
need a link once it is published.

## What I could not check

- Diagrams, charts and sketches inside the sources (images). No claim on the
  page rests on one.
- The video of the Netflix talk. The transcript on the same page was used.
- Whether the Lambda fault was confined to exactly one cell for its whole
  duration beyond what AWS states; the page claims no more than AWS does.
- Reading-time estimates for the first two read-next items are the project's
  own and are labelled as estimates.
