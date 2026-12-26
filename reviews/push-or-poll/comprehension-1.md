**Verdict: PASS**

Comprehension review, round 1, step 42, "How does the server tell the client something changed?". No blocking items. Several slowing ones, mostly in "Catch up without gaps" and "Rough numbers".

## Short answer, restated

Poll on a timer by default, and always keep a read that returns the current state. Use webhooks for another company's server, add platform push when people must hear with the app closed, and hold a connection when polling is too slow or costly (SSE, or WebSocket if the client sends a steady stream).

## Confusions

| Section | Words | Problem | Level |
|---|---|---|---|
| Start with the read | "A notification only says when to use it sooner, or saves it the trip." | "it" is used for two different things (the read, then apparently the client). Re-read twice. | slowing |
| Four questions (picture) | "(T in seconds, no steady stream)" | T is not defined until question 3 below. "T in seconds" does not tell me the condition is "several seconds or more". | slowing |
| Question 3 | "T of several seconds or more: if T is about a second or less" | What do I do at 2 or 3 seconds? | minor |
| Question 4 | "No message means no stream." | How long do I wait before deciding? Does "stream" here include WebSocket, or only SSE? | slowing |
| Catch up | "assigned one change at a time" | I guess a counter updated under a lock or transaction. The page does not say who assigns it or how. | slowing |
| Catch up | "wait for the server to confirm you are subscribed" | "Subscribed" has not appeared before. | minor |
| Catch up, every change | "connect ... then read" with "remember the last number, N" | Messages can arrive while the read is still in flight, before I know N. Do I hold them, drop them or apply them? I could not act on this without guessing. | slowing |
| Catch up, every change | "If the next message is not N + 1, ignore repeats and, for a jump, read everything after N." | Two cases are folded into one tangled sentence. A "repeat" (N or lower) has to be inferred. | slowing |
| What it costs | "while connections drained" | "Drain" is not explained. | minor |
| Rough numbers | "each thing they watch changes once in 10 minutes" | To get 170 messages I had to assume each client watches exactly one thing, not shared with others. | slowing |
| Rough numbers | "A push message carries the new value." | "Push" has meant Apple's or Google's service until now. Here it seems to mean a message on a held connection. | slowing |
| Rough numbers, table | 10,000 requests; at most 3,500; 170 messages plus 6,700 heartbeats | I cannot draw the comparison. With the slow read, SSE totals about 7,200 per second against 10,000 for polling, and long polling looks cheapest of all, yet it is only the fallback. Is a heartbeat much cheaper than a request? The page does not say what to conclude at T = 10. | slowing |
| Rough numbers | "puts the worst case above three" | Three what? I worked out "trips", but not why long polling would take three. | slowing |
| Rough numbers | "after 60 seconds in nginx (...), when your server sends nothing, and in AWS's Application Load Balancer." | The clauses are interleaved. I also had to work out myself that the 15-second heartbeat is what prevents this. | slowing |
| Everyone reconnects | "Netflix also gives each connection a random lifetime" | Why end healthy connections at all? "So they do not all end together" assumes I know they would otherwise. | slowing |
| Webhook | "refuse addresses inside your own network" | No reason given. I can guess (someone registers an internal URL). | minor |
| Push | "discards the stored ones when the limit of 100 messages that cannot replace each other is reached" | Stored for whom (an offline device?), and what makes one message able to replace another? | slowing |
| Push | "With Apple's, an expiry of zero means one attempt." | Dropped in with no context. What should I do with it? | minor |
| Check yourself 2 | "show a map position stream to the server while open" | "Show ... to the server" reads as garbled. I took it to mean the app sends positions. | slowing |
| Going deeper | "a comment line", "Long-lived authority" | SSE comment lines are not explained, and the heading is obscure. | minor |

## Terms used before or without explanation

- T (in the four-questions picture, before question 3 defines it)
- subscribed
- drained
- "push message" (reused with a second meaning)
- messages that "cannot replace each other"
- ping and pong frames (named, role given, enough to go on)
- comment line (Going deeper)

"Heartbeat" appears in the table and is defined just under it, which was fine.

## Check yourself

1. Mine: poll, 500 / 30 is about 17 requests per second, with a random offset. **Match.**
2. Mine: mobile push for new jobs while closed, a WebSocket while open because positions stream up, and read the job list on opening. **Match**, after re-reading the question wording.
3. Mine: the first reconnect is not delayed, so add a random delay over clients / spare reads, and check that backoff does not reset on a connect-then-drop. **Match.**

## Pictures

- **who-speaks-first.svg**: three patterns (client asks repeatedly, client connects and server answers later, server initiates directly or through a push service). Readable at phone width in light and dark. It matches the text well.
- **four-questions.svg**: a flow chart from client type to method, with long polling as a footnote. Readable at phone width in light and dark, and the most useful thing on the page. Its only problem is the cryptic "(T in seconds, ...)" line in box 3.

No picture was blank or unreadable in the screenshots I viewed (light 01 to 13, dark 02 and 03).

## Where I would have stopped

After question 4 and the fallback paragraph. By then I could choose a method, and what I had was consistent with the short answer. I would be missing the catch-up rules and the reconnect storm, which I would need before building a held connection.

## Layers

I could follow everything from the top through "How it fails". "Rough numbers" was the hardest part: the sums check out, but the conclusion is left to me. "Going deeper" mostly held. "SSE resume" is dense, with many facts in one paragraph, and I would skim it until I needed it.

## Three changes that would help most

1. In "Rough numbers", say what to conclude from the table (what a heartbeat costs compared with a request, and why long polling's low count does not make it the choice), state one watched thing per client, and stop calling the held-connection message a "push message".
2. In "Catch up without gaps", say what to do with messages that arrive while the read is in flight, and separate the repeat case from the jump case.
3. Untangle the compressed sentences: "A notification only says when...", the nginx and AWS timeout sentence, "worst case above three", the FCM 100-message limit, and check-yourself question 2.
