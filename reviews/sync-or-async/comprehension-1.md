# Comprehension review: sync-or-async, round 1

**Verdict: PASS.** 0 blocking, 12 slowing, 9 minor (top through "How it fails").

Read: the page file and phone screenshots 01 to 13 (light). No 14 exists.

## Short answer restated

Have one part call the other directly and wait, unless the asker can get on
with its job without the result. Put the work in a queue when "we got it" is
enough and a late result is still useful, and remember the queue does not make
anything faster: after a stop, everything that piled up still has to be done.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "unless the caller can carry on" | "caller" is used here and only defined two sections later. I guessed "whoever asks". | minor |
| 2 | The short answer | "A queue adds no capacity." | Capacity of what? Nobody had said a queue might add any. The sentence only made sense after "Rough numbers". | slowing |
| 3 | In plain words (picture) | "Other part / does the work" against "Consumer / does the work" | Is the consumer the same thing as the "other part", or a third program in between? The text never says. I assumed it is the other part, renamed. | slowing |
| 4 | Decide for each operation | heading "operation", text "kind of request" | Two words for one thing. | minor |
| 5 | Decide for each operation, item 2 | "A fraud check that finishes after the goods have shipped is not. If late is useless, call it now" | I only reach question 2 if the caller does NOT need the result. But a fraud check sounds like something the caller does need before carrying on, so it looks like a question 1 example. I could not think of work that is "not needed to carry on" and also "useless if late". | slowing |
| 6 | Then: which kind | "an API (application programming interface)" | The expansion tells me nothing. I still do not know what an API is. I read it as "a server that programs talk to". | slowing |
| 7 | Then: which kind | "the HTTP status code", then `POST`, `GET`, `200 OK`, `303 See Other` | HTTP is never explained. 202 is explained; POST, GET, 200 and 303 are not. I worked out the block from "check:" and "go to:" and the sentence after it, but had to read it three times. | slowing |
| 8 | Then: which kind | "Only failures you cannot know in advance should arrive later." | Needed a re-read. An example of such a failure would help. | minor |
| 9 | Then: which kind | "Where the caller can receive requests itself ... Browser code and clients behind a firewall often cannot" | "Firewall" is not explained, and I did not see why a browser cannot be told. I took away only "sometimes you must poll". | slowing |
| 10 | The decision in one picture | "how much spare capacity the consumers have" | "Spare capacity" is used as if known. It is explained by example only in "Rough numbers". | slowing |
| 11 | What it costs | "idempotency" | Unknown word, pointing at a page that does not exist yet. The sentence before it says what is needed, so I could move on. | minor |
| 12 | What it costs | "To the caller, the system is now as available and as fast as the queue." | "Available" is defined in the next section, not here. I also could not tell whether this is good news or bad news. The heading suggests bad, the sentence reads like good. | slowing |
| 13 | What it costs | "The caller's error rate shows only the health of the queue." | Had to work it out: the caller only sees whether the queue said "accepted", so it cannot see the work failing. The page does not say that. | slowing |
| 14 | What it costs | "put a request's identifier inside each message" | What identifier? Guessed "a number for the request". | minor |
| 15 | Rough numbers | "This assumes the parts fail independently, which real parts do not" | I do not know whether real life is then better or worse than 44 hours. | minor |
| 16 | A slow call fills up the caller | "Amazon's example, written about consumers: ... A caller that waits follows the same arithmetic" | The aside about consumers threw me in a section about direct calls. I re-read to check which side the numbers were about. | slowing |
| 17 | A slow call fills up the caller | "pass the same deadline down the chain" | What chain? I guessed "the parts that the part you call goes on to call". | minor |
| 18 | The backlog outlasts the outage | "part of one region" | "Region" is not explained. Did not stop me. | minor |
| 19 | The backlog outlasts the outage | "keep spare consumer capacity ... Limit how fast the consumers drain" | Two sentences apart the page tells me to have more speed and to use less speed. I think it means "have it, but do not use all of it if the next part cannot cope", but that is my guess. "Drain" is also new here. | slowing |
| 20 | Old work is done too late | "Check that the limit suits a long outage as well as a normal day." | Suits how? Should the limit be longer so work is not dropped, or shorter so stale work is not sent? I cannot act on this. | slowing |
| 21 | One message can never be processed | "The consumer fails on it, the queue offers it again" | Nothing earlier said a queue hands a message out again when the consumer fails. I accepted it, and it then explained "Repeats" in the costs list in hindsight. | slowing |

## Terms used before explained, or never explained

- caller (short answer; defined in "In plain words")
- capacity, spare capacity (short answer and the decision section; shown by example in "Rough numbers", never defined)
- API (expanded, not explained)
- HTTP, status code, POST, GET, 200 OK, 303 See Other (never explained)
- malformed (never explained; guessable)
- firewall (never explained)
- load (never explained; guessable)
- idempotency (never explained; points to an unpublished page)
- available (used in "What it costs"; defined in "Rough numbers")
- error rate (never explained; guessable)
- request's identifier (never explained)
- region (never explained)
- drain (never explained; guessable from context)
- Going deeper: bottleneck, headroom, "the simplest model of one server and a queue", "every copy of the queue's data", "bounded loss"

## Check yourself

1. Mine: call directly unless the caller can carry on without the result; queue when "accepted" is enough and late is still useful. **Matches.**
2. Mine: check the upload is valid, put the conversion in a queue, reply "accepted" (202) at once with an address to ask for progress. **Matches.**
3. Mine: a backlog. Work piled up during the fault and the consumers have little spare capacity, so it is still being worked off. **Matches.** The page's answer adds two actions (add consumers carefully; decide whether old messages are worth sending) that the question does not ask for; I did not give them.

## Pictures

- **Two ways to ask for work.** Top: caller sends a request, waits, gets a result or error. Bottom: caller sends a message to a queue, gets "accepted", and a consumer does the work later. Fully readable at phone width. The grey note "The caller is no longer waiting when this happens" is small but legible. See confusion 3.
- **Three questions.** A yes/no flow ending in four boxes. Readable, labels clear. One rough edge: the first "Call it now" box has a red border and the second has a blue one, the same blue as the two queue boxes. I wondered what the colours meant and found no answer.
- **Hours to clear the backlog.** Three bars: 1, 4 and 10 hours for 200, 125 and 110 a second. Readable, and it matches the arithmetic above it. Clearest picture on the page.
- The code block fits the screen without sideways scrolling.
- The Sources table is cramped on a phone: link text breaks mid-word ("insurmount / able", "Asynchrono / us", "dependenci / es"). Legible, not pleasant.

No picture was blank or unreadable.

## Where I would stop

After "The decision in one picture" (screenshot 04). By then I had the rule,
the three options and the flow chart, and it was complete and consistent as
far as I can tell. A reader who stops there misses the main warning about
backlogs except for the one line in the short answer, which I did not
understand at that point (confusion 2).

## Layers

I could follow everything down to and including "How it fails", with the
re-reads listed above. The hardest stretch was the 202 passage and its code
block.

"Going deeper" lost me in three places:

- "the average number of items in the system is 1 at 50% busy and 99 at 99% busy": I do not know what model this is or why the number jumps.
- "When publishing waited for every copy of the queue's data": I did not know a queue keeps copies.
- "accept a bounded loss of data": loss bounded by what?

The first two paragraphs (disputed availability, back-pressure) I could follow.

## The three changes that would help most

1. **Make the 202 passage readable without web knowledge.** HTTP, POST, GET, 200 and 303 are unexplained, "API" is expanded but not explained, and "firewall" appears with no gloss. This is the densest spot for a beginner.
2. **Say what "capacity" and "spare capacity" mean where they first appear**, and resolve the apparent contradiction in "How it fails" between keeping spare capacity and limiting how fast consumers drain. Also say which way the age limit should be adjusted for a long outage.
3. **Fix the question 2 example and two cost bullets.** The fraud check reads as a question 1 case; "as available and as fast as the queue" does not say why it is a cost and uses "available" before defining it; "error rate shows only the health of the queue" needs its reason stated. State once that a queue re-offers a message when the consumer fails, before the poison message section relies on it.
