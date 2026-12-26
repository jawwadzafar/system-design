**Verdict: FAIL.** One blocking confusion, in step 8 (the cancelled commit). The rest can be followed.

# Comprehension review, round 1: A chat service

## Short answer, restated

Store each message once, in its conversation's log in PostgreSQL, numbered under a lock on the conversation row, with a client-made ID so a retry is found and not stored again. Publish it over Redis to every chat server for speed, and let each device compare numbers and fetch what it missed, so a lost push costs time but not the message.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Step 2 | "19,200" | The sum is not shown. I had to work out 1,500 + 17,700. "12.8 times the rows" later depends on it. | slowing |
| Step 2 table | "To catch up: Per chat / One inbox" | Too clipped. Per chat what: one query, one cursor? | slowing |
| Step 3 | "depending on the image and load" | "Image" means a container image, I guessed. | minor |
| Step 3 | "it closed the subscribers' connections" | Asserted with no reason. I don't know why Redis does this, or what size or rate would trigger it for me. | slowing |
| Step 4, SQL | `FOR NO KEY UPDATE` | "How to read it" explains the columns, not this. I assumed it is a row lock that makes other senders wait. | slowing |
| Step 4 and later | "push" | It means a frame on the held connection here, and a phone notification in step 7. "Pushes a second" (step 6) and "push limit" (step 7) are different things. | slowing |
| Step 5 | "the chat server first adds the connection to those it pushes to. Then the device asks" | The order is stated, not explained. I had to work out that the reverse could miss a message in between. | slowing |
| Step 6 and "Your turn" 6 | "What may they still receive?" | The bullets never answer it in one place. Can a message numbered before the removal still arrive after it? I inferred yes. | slowing |
| Step 7 | "We did not load-test either." | Either what: asking and pushing, or the writes and the reads? | minor |
| Step 7 | "A rule tied to the read position..." | It answers a proposal nobody has made. I re-read to see that it is a rejected alternative. | minor |
| Step 7 | "record the push job in the same transaction as the message (two systems)" | Who reads the job and sends it is not said. The link is not in "Before you start", so I could not build this from the page. | slowing |
| Step 8 | "So do not let a driver's deadline cancel a commit, or treat that warning as a failure." | It reads two opposite ways: (a) do not cancel, and do not treat the warning as a failure; (b) either stop cancels, or else treat the warning as a failure. I took (a) first. Then "success with a warning, with the row only on the primary" suggested (b). I do not know what my code should do on that warning, and this protects the "sent" promise. | blocking |
| Step 8 | "A retry of that message waits too, so the same rule covers it." | Waits for what: the standby? Which rule? A retry finds the row and inserts nothing, so why does it wait? | slowing (part of the above) |
| Where designs go wrong | "A timeout that had been changed to adapt to load on one server only made the others..." | I parsed it wrong first: "on one server only" or "only made the others"? | slowing |

## Terms used before or without explanation

- SSE (step 3)
- bus channel (step 3)
- image (step 3)
- `FOR NO KEY UPDATE`, `PERFORM`, `FOUND` (step 4)
- frames (step 6 heading, check yourself 2)
- presence (summary, step 7)
- quota (step 7; guessable)
- sync, "sync reply" (step 8; I took it to be the conversation list reply)
- gateway servers, cursor, hot partitions (Going deeper)

## Check yourself

1. Mine: same ID, waits on the lock, finds the row, returns the same number, publishes again, devices drop the repeat. **Matched.**
2. Mine: 50,000 member rows read per send, about 400 KB of IDs published, far too many frames, so stop sending the list and route by conversation; rethink read positions and phone pushes. **Matched.**
3. Mine: the promoted standby lacked commits, numbers were reused, devices drop them as repeats; change the history version. **Matched.**

## Pictures

- **Whole design:** send, store, publish to Redis, fan back to all servers, push to devices. Readable at phone width. The label "5. push" floats well to the right of its line, and I had to trace the two left-hand lines to see which was 3 and which was 5.
- **Push rule:** a decision chart for show, drop or fetch. Clear and readable. "Fetch after h" is a dead end: it does not say that the fetched messages are then shown and h updated.
- **Step 2 table (phone):** its row lines run past the right edge of the box. It is still readable.
- No picture was blank. Screenshot 20 is only an empty strip below the footer.

## Where I would stop

After step 5, on a first sitting. By then I had the storage choice, the parts, numbering, dedupe and catch-up, which is complete and consistent as far as I can tell. I would not yet know the push volume problem or the failover danger, and both matter.

## Layers

I could follow everything through step 7. In step 8 the cancelled-commit paragraph lost me. "Where designs go wrong" is fine apart from the Gitter sentence. "Going deeper" is dense but did not lose me.

## Three changes that would help most

1. Rewrite the cancelled-commit advice in step 8 so it says one thing: what to set, what the code does when the warning arrives, what the sender sees, and why a retry is safe.
2. Use different words for the held-connection push and the phone notification.
3. Say the reason where something is only asserted: why subscribe before asking for the list, why Redis cut the subscribers off, and, in step 6, a plain answer to what a removed person can still receive.
