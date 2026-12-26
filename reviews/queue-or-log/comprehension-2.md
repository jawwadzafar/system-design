**Verdict: PASS**

No blocking confusion from the top through "How it fails". My restated answer and self-check answers match.

# Comprehension review, round 2: queue-or-log

## Short answer, restated

If the caller needs the result, do not queue; otherwise put a job (or an event only one reader will need) in a table in your own database, and move to a queue broker only when waits persist despite more workers, claims are ten times slower at peak and clean-up is not stuck. Events that several readers need, or that must be re-read, go to a log, and a reader that must retry or set aside single messages turns them into jobs.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Short answer | "Both needs:" | On first reading I did not know which two needs: a job and a shared event, or several readers and re-reading. It only becomes clear at the email sender. | slowing |
| A job starts in a jobs table | "A handler that fails without crashing is left to the same sweep" | I had to work out that this means the worker does nothing on an error, and the job sits in `running` until swept. | slowing |
| The sign | "find the first count of rows that 'are dead but not yet removable'" | "First count" implies there are several. I have not seen the output and do not know what the others are. | slowing |
| The sign | "Otherwise time claims again after that vacuum. Still slow: ..." | "Otherwise" sits after a numbered list, and I re-read to see that it means "the count is small". It adds a fourth step that the short answer and picture do not have. It also does not say what to do if claims are fast after the vacuum (stay on the table, presumably). | slowing |
| What it costs | "With ordinary consumer groups" | "Consumer group" is not in the "Before you read" list and is not explained here. "Ordinary" implies another kind, which only appears in "Going deeper". | slowing |
| Rough numbers | "4,320,000 a day, fewer than that" | "That" points back to HEY's 5.6 million, a paragraph earlier. | slowing |
| Rough numbers | "a queue's the backlog" | Elliptical; read twice. | minor |
| How it fails, broker | "Prequel found no setting that stopped it ... RabbitMQ documents that setting as a limit on unacknowledged messages" | "That setting" has no antecedent: the sentence before says no setting was found. I cannot tell which setting is meant, why it suggests they used the broker wrongly, or what to set in my own system. The defence that follows (alarms) would reveal late jobs but not stop a worker holding one. This is the weakest passage above "Going deeper". | slowing |
| Both needs | "Alarm on the job maker's lag too" | "Lag" is not taught here or in the list. I guessed "how far behind it is reading". | minor |
| Events | "let a relay send it on" | "Relay" leans on step 34, which is not in "Before you read". The sentence gives enough to guess. | minor |
| End of page | "Next on the path · step 48" | Surprising after step 39, though the note below explains the gap. | minor |
| Going deeper | "Several partitions had no leader" | Partition leader is not explained. | minor (does not count against the page) |

## Terms used before or without explanation

Consumer group; lag; relay (guessable); partition leader (Going deeper); MVCC (only in a source title).

## Check yourself

1. No queue if the caller needs the result; a jobs table for a job or one-reader event; a broker on the three-part sign; a log for shared or replayed events; both, a log feeding jobs. **Matched.**
2. "Visit booked" events go to one log through the outbox; billing and reports read it; a job maker turns each into a text job; next year's feature can read old events only if retention is that long. **Matched.** The answer does not mention billing and reports reading the log directly, but that follows.
3. No. 90 ms against 3 ms is 30 times, but thousands of unremovable dead rows is far more than a few seconds of ten jobs a second, so clean-up is stuck. Fix that and measure again. **Matched.**

## Pictures

- **Three places for waiting work:** a table inside my database, a broker feeding workers, and a log feeding three readers. Readable at phone width in light and dark. Clear.
- **The decision in one picture:** question one, then three outcomes by kind of message, with the move-to-broker condition inside the first box. Readable in light and dark. The three branches under "What is the message?" work, although "Both needs" is not really a kind of message.

I checked the dark screenshots that hold the pictures (02, 03, 06); none is blank or unreadable there.

## Where I would stop

After "How it fails". By then I have the rule, working SQL for the table, the sign for moving and the three failures, and it seems complete. The one loose end is the Prequel case, which tells me a problem exists without telling me how to avoid it.

## Layers

I could follow everything through "How it fails". "Going deeper" is followable apart from "no leader".

## Three changes that would help most

1. In the Prequel paragraph, name the setting and say what a reader should do about long jobs, or say plainly that no fix is known.
2. In "The sign", make the follow-up after the vacuum an explicit case: which count to read, and what to do if claims are fast or still slow afterwards.
3. Say what "Both needs" refers to where it first appears, and gloss "consumer group" and "lag".
