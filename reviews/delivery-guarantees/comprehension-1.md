**Verdict: PASS**

No blocking confusion from the top through "How it fails". Several places slow the reader.

## Short answer, restated

If losing a message would not matter, send it once and never retry; otherwise retry until it is confirmed and stop repeats doing harm where the work happens. If the work cannot be protected, such as a call to a service that takes no ID, decide whether a missed call or a double one is less bad, and do not count on exactly-once.

## Confusions, in page order

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Ask three questions | "its own queue, or on a log its own consumer group" | "Consumer group" is not taught here or listed in "Before you read". I guessed it is a named reader with its own copy. | slowing |
| Question 1 | "send without waiting too" | Waiting for what? The broker's confirmation is first mentioned further down, under "Sender". | slowing |
| Question 1 | "their sending proxy still retried" | A retrying example inside the "do not retry" case. I re-read to see whether it contradicts the advice. | slowing |
| Hop by hop, Broker | "wait for copies on several machines, and set the minimum number of copies" | Is "minimum number" a second setting? Why are both needed? What goes wrong with only the first? I could not act on it. | slowing |
| Hop by hop, Broker | "dead letters included" | Used two bullets before "dead-letter queue" is explained. | minor |
| Database block | the SQL | The text says what the statement achieves, not how: that `new` is empty on a repeat, so the second insert gets no rows. I had to work out `RETURNING 1` and `FROM new`. | slowing |
| A call that takes no ID | "attempts so far", "leave a miss" | I got both, the second only on a re-read (meaning: do not resend). | minor |
| What it costs | "Delay" under "What can go wrong" | Delay of what, and why only for blocked repeats and not for accepted doubles, which retry too? Nothing earlier mentions delay. | slowing |
| What it costs | "not a fifth choice" | I had to count the table rows to find the four. | minor |
| Rough numbers | "about that many may be out of step with the saved position" | "Out of step" hides the point. Are they lost, repeated, or either? When is it which? The next sentence speaks of loss only, so I could not tie this to the two orders at the top. | slowing |
| Rough numbers | "What it remembers, or retries"; Stripe row | The column mixes two things, so the table needs a second read. I inferred the point is that I receive Stripe's repeats and must remember IDs. | slowing |
| Rough numbers | "waiting for a committed write" | "Committed" in a broker is not explained. I guessed it means the copies are made. | minor |
| Acknowledged before the work | "In a Kafka partition you save one position" | "Partition" is not taught. The page never says outright that saving a position is how you acknowledge on a log, so the heading and the story connect only by guess. | slowing |
| The work outlasts the lock | heading "lock" | The text never says "lock"; it says the message is hidden. | minor |
| Check yourself, question 3 | `calling` | On the phone the question shows literal backtick characters around calling (screenshot 10-light). | minor |
| Going deeper | "two generals problem" | Named, but no generals appear, so the name means nothing to me. | minor |
| Going deeper | "3% below ... one request at a time, and 20% below one waiting for a single machine with no ordering" | Three setups packed into one sentence. I lost which is compared with which. | slowing |
| Going deeper | "repeat protection", "Stream processors" | Neither is explained. | slowing |

## Terms used before, or without, explanation

- consumer group
- log position (used as if known; "partition" likewise)
- broker's confirmation (implied by "send without waiting" before it appears)
- sending proxy
- dead letter (used before "dead-letter queue")
- committed write
- two generals, repeat protection, stream processor (Going deeper)

## Check yourself

1. Mine: when nothing depends on the message, so no effect needs repair if it is lost. **Matched.**
2. Mine: at least once; record the message ID, with the consumer's name, in the same transaction as the points, then acknowledge. **Matched.**
3. Mine: the insert finds the key, so it only acknowledges and does not call; the row stays `calling` until a person checks with the service. **Matched.**

## Pictures

- **ack-order.svg:** two orders of the same two steps with a crash between them, giving "Lost" or "May run twice". Clear and readable at phone width, in light and dark. The best thing on the page.
- **three-questions.svg:** a decision chain of three questions leading to four outcomes. Readable in light and dark. On the phone the last box falls onto the next screen. The third question has only a "yes" and a "no" to the recording option; I understood it.

Screenshots viewed: 01 to 11 light, and 02, 03 and 05 dark. I did not view 12 to 14 or the other dark ones; by the page source, the remainder is the source list and notes.

## Where I would stop

After "What it costs". By then I had the choice rule, how to block a repeat, and how to handle a call with no ID, and as far as the page shows it is complete. I would be missing the warnings on lock timeouts, saving a position past unfinished work, and confirmations that mean little. "How it fails" is worth continuing to.

## Layers

I could follow everything through "How it fails", with guesses at "partition" and "consumer group". "Going deeper" starts to lose me at the throughput comparison and the Kafka defaults paragraph.

## Three changes that would help most

1. In "Rough numbers", say plainly whether the 1,000 messages are lost or repeated, and under which order. Say once that saving a position is the log's form of acknowledging, and gloss "partition" and "consumer group".
2. Explain what each broker-side setting protects against, and introduce "confirmation" before "send without waiting".
3. Add one sentence on how the SQL blocks the repeat (no new ID row, so nothing to insert into `depot`), and say what "Delay" means in the cost table.
