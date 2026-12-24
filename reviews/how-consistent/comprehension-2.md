# Comprehension review, round 2: how-consistent

**Verdict: PASS.** 0 blocking, 9 slowing, 11 minor (top through "How it fails"). "Going deeper" lost me at the CAP paragraph.

Read: the page file and phone screenshots 01 to 14 (light). Nothing else.

## Short answer restated (without looking)

Once data lives on several machines, a read can come back old, so decide how
fresh each read must be one read at a time, not once for the whole database.
Let most reads be slightly old but make sure people see their own changes, and
pay for the guaranteed latest value only where someone acts on it in a way
that cannot be undone (money, access, or writing back a value worked out from
it), because that guarantee costs more, is slower over distance and can be
refused when machines cannot reach each other.

I believe this is right against the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Before you read | "belongs to the page on read replicas, which is not published yet" | The foot of the phone page has a "Previous: Should you add read replicas?" card. So is it published or not? | minor |
| 2 | Before you read | "A cache is one such copy" | "Cache" is not explained here, only linked. I took it as "some kind of copy" and moved on. | minor |
| 3 | In plain words | "The write has reached copy A. It has not reached copy B." | The paragraph before just introduced "primary". Is copy A the primary? Neither the text nor the picture says. I guessed yes. | minor |
| 4 | In plain words | "Or it can ask enough copies on each read that one must have it." | Why "must" one have it? And when several copies answer differently, how does the system know which answer is the newest? I accepted it without understanding it. | slowing |
| 5 | Level table | "You see an old state, but one that really existed" (Consistent prefix) | At this point I do not know what a state that never existed could be. The price-and-stock example two paragraphs later explains it, but it does not point back to this row, so I had to scroll up to connect them. | slowing |
| 6 | Level table | "Monotonic reads", "Consistent prefix" | The words "monotonic" and "prefix" are never explained. The left column carries the meaning, so I could go on, but the names stay as noise. | minor |
| 7 | Level table | "never older than a set limit" | A limit of what: seconds, or number of changes? Who sets it? | minor |
| 8 | Level table vs short answer | "Default to slightly old answers, plus one promise" | Which row is "slightly old"? Eventual? Bounded staleness? The page never says which rows its own default corresponds to. I guessed "Eventual plus Read your writes". | slowing |
| 9 | The question that decides | "If the harm is capped and can be repaired later, an old read may be an acceptable risk." | Understood, but it softens the rule just given (taking money means read the latest). I was left unsure whether "taking money" in the short answer is a firm rule. | minor |
| 10 | Cheaper ways | "Only a copy that has reached that version may answer." | What happens if no copy has reached it yet: does the read wait, fail, or go to the primary? | minor |
| 11 | Cheaper ways | "Amazon DynamoDB has a flag on each read. Apache Cassandra, Google Spanner and Azure Cosmos DB" | Four product names I do not know, and "flag" is not explained. I read it as "some databases let you choose per read" and skipped the names. | minor |
| 12 | Decision picture | "3. Is there a limit on how old the value may be?" | How would I know whether there is one? It reads as if the limit already exists somewhere, when I think I am supposed to decide it. No example of a read that has such a limit. | slowing |
| 13 | What it costs | "A strong read does more work than a read from any one copy." | Why? Earlier, one way to get the latest value was simply to read from the primary, which is also one copy. I could not say what the extra work is. | slowing |
| 14 | What it costs | "a system that promised the latest value has to refuse or delay requests" | Why must it refuse? If I can still reach the primary, why can it not answer? I accepted the claim but could not explain it to someone else. | slowing |
| 15 | Rough numbers | "A strong promise makes each write wait for distant copies, so the figure Cosmos DB gives is for writes." | The whole page is about reads, and the short answer says the guarantee "is slower across long distances". Now the slow part is writes. Are strong reads also slow over distance, or only writes? Had to re-read twice and am still not sure. | slowing |
| 16 | Rough numbers | "sensitive applications avoid this path" | Which path? I guess "reading from copies that may be old", but the sentence does not say. Also "one kind of record" is vague. | slowing |
| 17 | Rough numbers | "a global table's change" | "Global table" is not explained. Guessed: a table copied across regions. | minor |
| 18 | How it fails, first | "overwrote a newer list with an old one, which a clean-up job then deleted" | What was deleted: the old list that was now in use? And what did users notice? The story stops before the consequence. | slowing |
| 19 | How it fails, Twilio | "it neither charges cards nor suspends accounts" | Suspending accounts was not mentioned in the story, so it arrives from nowhere. | minor |
| 20 | How it fails, last | "check every step it passes through" | What counts as a step? The two examples (token, index) help, but I would not know what to look for in my own system. | minor |

Nothing from the top through "How it fails" stopped me or left me with a wrong idea that I can detect.

### Going deeper (does not affect the verdict)

- "linearizability": followed, thanks to the plain version.
- "The CAP theorem", "two of three", "CP and AP": lost here. CAP is never spelled out, "two of three" what is never said, and CP/AP are unexplained letters.
- "PACELC": unexplained acronym. I got "you trade speed for freshness even when nothing is broken" from the second half of the sentence only.
- "Quorums", "W acknowledging each write", "the formal definition": lost. "Quorum" is never defined; I only half-connected it to "ask enough copies" from earlier.
- "Rare is partly a result of deciding" and the Zanzibar paragraph: followed.

## Terms used before explained, or never explained

- cache (linked, not explained)
- monotonic; prefix (names in the table, never explained)
- flag (on a read)
- DynamoDB, Cassandra, Spanner, Cosmos DB (named before any hint of what they are; clear from context that they are databases)
- vendors (guessable)
- global table
- TAO (explained in the same sentence, fine)
- data centre (assumed known; fine for me)
- "eventual read" is used in "What it costs" relying on the table; fine if the table was read
- Going deeper only: CAP, "two of three", CP, AP, PACELC, quorum, "formal definition", operation

## Check yourself: my answers before opening

1. Reads where someone will act on the value in a way that cannot be undone (taking money, granting access) or will write back a value worked out from it. **Matches.**
2. Make that user see their own changes: send their reads to the primary for a short while after they write, or hand their program a token after the write so only a copy that has caught up may answer. No need for the latest value for everybody. **Matches.**
3. The code read the counter from a copy that was behind, took one off, and wrote the result back, wiping out other people's bookings, so the number ends up too high. Fix: read the latest value before writing back. **Matches.**

## Pictures

- **One write, two readers** (screenshot 02): a write "price is now 12" goes to Copy A; a dashed arrow to Copy B with the note "The change has not reached copy B yet"; Reader 1 is told 12, Reader 2 is told 10 (old). Fully readable at phone width, text is large enough, not blank. One gap: Copy A is not marked as the primary, though the text just introduced that word.
- **Three questions** (screenshots 04 to 05): a top-to-bottom flow of three questions with yes/no exits: read the latest value (strong); show them their own change; set a limit on lag, or read from any copy. Readable at phone width, not blank, labels legible. Question 3 is the weak box (see confusion 12). It is also unclear whether a "yes" at question 2 ends the decision or whether question 3 still applies to that read.

Both tables fit the phone width without sideways scrolling. The sources table is very long and narrow on a phone but is at the end, where it does no harm.

## Where I would have stopped

After "The decision in one picture". By then I had the rule, the reason, the cheaper options and the flow, and as far as I can tell that was complete and true on its own. I would have skimmed "What it costs", skipped most of "Rough numbers", and read "How it fails" because the stories are short. I would have left for good at the CAP paragraph in "Going deeper".

## Layers

I could follow everything down to and including "How it fails", with re-reading at the points marked slowing. "Going deeper" lost me at "What CAP forbids is small" and again at "Quorums are not a proof".

## The three changes that would help most

1. Say why the latest value costs what it does: what extra work a strong read does when reading the primary looked like one read (confusion 13), why a cut-off system must refuse (14), and whether the distance cost falls on reads, writes or both (15).
2. Tie the level table to the rest of the page: name which rows the page's default corresponds to (8), and point the price-and-stock example back at the "Consistent prefix" row, or move it before the table (5).
3. Make question 3 in the decision picture something a reader can answer: say that the reader chooses the limit and give one example of a read that needs one (12). Alongside, explain "ask enough copies ... that one must have it" in one more sentence (4).
