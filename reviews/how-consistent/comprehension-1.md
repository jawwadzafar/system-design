# Comprehension review: how-consistent, round 1

**Verdict: PASS.** 0 blocking, 11 slowing, 12 minor confusions from the top through "How it fails". "Going deeper" lost me, as reported below.

Read as: the page file plus phone screenshots 01 to 14 (light). Nothing else.

## The short answer, restated without looking

When data is kept on several machines, a read can get an old value, so choose how fresh each kind of read must be instead of choosing once for the whole database. Let most reads be slightly old but make sure people see their own changes, and pay for the guaranteed latest value only where someone will do something that cannot be undone with it (take money, grant access, or save a new value worked out from it), because that guarantee costs more, is slower over distance and can be refused when machines cannot reach each other.

I believe this matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Most can live with that." | Most what? Reads, systems, people? I guessed "most reads". | minor |
| 2 | The short answer | "and can be refused when the machines cannot reach each other" | A guarantee being "refused" is odd. I only understood it was the request that gets refused once I reached "What it costs". | minor |
| 3 | Before you read | "the page on read replicas" | "Replica" is used here before it is explained in the next section. | minor |
| 4 | In plain words | "It can hold the write back until every copy has it" | Hold it back from whom? I guessed: do not tell the writer "done" until all copies have it. The page does not say. | slowing |
| 5 | In plain words / later | "A write lands on one copy first" then later "the copy that takes the writes, called the primary" | The first sentence sounds like any copy could be first. Later there is one special copy. I had to go back and revise my picture. | slowing |
| 6 | Level table | "You see an old state, but one that really existed" and "mixes that never existed" | I have no example of a state that "never existed". The price example has only one value, so it cannot show this. I guessed it means seeing half of a set of related changes. | slowing |
| 7 | Level table | "values going backwards" | Not explained how this happens. I worked out that one read goes to copy A (12) and the next to copy B (10). One sentence tying it to the price picture would have saved a re-read. | slowing |
| 8 | Level table | "Monotonic reads", "Consistent prefix" | The names mean nothing to me. The behaviour column carries it, so I continued, but I could not repeat these names five minutes later. | minor |
| 9 | Level table | "you can ask for two at once" | Fine as a statement, but I do not know which two, or what asking looks like. | minor |
| 10 | The question that decides | "Read the latest value." | The page never says plainly how I get the latest value. Is reading from the primary the same as a "strong" read? The cheaper-ways list sends a user's reads to the primary only for "read your writes", so I could not tell. | slowing |
| 11 | Cheaper ways | "hand the user a **token**, a marker of how new their last write was" | Abstract. I guessed something like a version number or a time. Who holds it and sends it back is only hinted at later ("held by the client program"). | slowing |
| 12 | Cheaper ways | "has a flag on each read" | "Flag" is not explained. I guessed "an option". | minor |
| 13 | Decision picture | answer boxes "Show them their own change", "Set a limit on lag", "Read from any copy" | Only the first box gives a level name "(strong)". The others do not say which row of the table they are, so I could not connect the picture back to the table. | minor |
| 14 | What it costs | "something has to wait for a message to cross that distance" | "Something" is vague. The writer? The reader? | minor |
| 15 | Rough numbers | "99 writes in 100 finish within twice the round-trip time ... plus 10 ms" | The page is about reads, and this number is about writes. I had to recall "hold the write back" to see why a read promise slows writes. "Round-trip time" and "ms" are not explained. | slowing |
| 16 | Rough numbers | "reads of one kind of record" and "did not use this path at all" | Which kind of record, and what "path"? I got the main point (4 in a million) but these two phrases were noise. | minor |
| 17 | Rough numbers | "A 2012 simulation of one style of database, using two companies' timings ... one case needed 1,364 ms before 99.9% of reads were." | Read three times. "One style of database", "two companies' timings" and the sentence ending "were" (were what? fresh) all made me guess. | slowing |
| 18 | How it fails: old value written back | "If the read was stale, the write silently erases someone else's update." | No numbers. I had to build my own: true count is 6, my copy says 5, I write 6, someone's +1 is gone. A beginner may not manage that alone. | slowing |
| 19 | How it fails: old value written back | "An automated worker checked once that the list of network addresses it was about to apply was newer than the one in place." | Long sentence with "automated worker", "apply" and "in place". I got the gist (checked, waited, then acted on an out-of-date check) on the second read. | slowing |
| 20 | How it fails: missing value | "Each billable event then charged the customer's card to top up" | The page does not say that a low balance normally triggers an automatic card charge. I had to infer that to see why zero balances led to charges. | slowing |
| 21 | How it fails: missing value | "neither charges cards nor suspends accounts" | Suspending accounts was not mentioned before. | minor |
| 22 | How it fails: promise lapses | "a table can give strong reads while one kind of index on it is always eventual" | "Index" is never explained. I understood only "one way of reading the same data is weaker than another". | slowing |
| 23 | How it fails: promise lapses | "check the whole path it takes" | I do not know what a read's "path" consists of or how I would check it. | minor |

Totals: blocking 0, slowing 11, minor 12.

### Going deeper (does not affect the verdict)

I was lost from the first paragraph:

- "the C in ACID", "transaction": never explained.
- "CAP theorem", "two of three", "CP" and "AP": the letters are never expanded. I understood "cannot be both perfectly consistent and perfectly available during a broken link" and nothing after it.
- "PACELC": an unexplained acronym. The sentence after it ("you trade latency against consistency on every request") I did follow.
- "Quorums": never defined. "W acknowledging each write and R asked on each read, W + R > N" was unreadable to me. I could not say why overlap matters.
- "Rare is partly a result of deciding" and the Zanzibar paragraph I followed, because they reuse "primary" and "token" from earlier.

## Terms used before being explained, or never explained

Through "How it fails":

- replica (used in "Before you read", defined one section later)
- cache (linked to another page, not explained here)
- monotonic, prefix (names only)
- flag
- index
- round-trip time; ms
- data centre (used in "What it costs" without explanation; I could guess)
- "path" of a read
- billable event; top up
- degraded service; alert
- "strongly consistent" (used in "What it costs"; I mapped it to "Strong" but it is a new form of the word)

In "Going deeper": linearizability (named, loosely explained), ACID, transaction, CAP, CP, AP, PACELC, quorum, acknowledging, Dynamo (different from DynamoDB?).

## Self-check answers (written before opening the answers)

1. *Which reads need the guaranteed latest value?* Reads where someone will act on the value in a way that cannot be undone, or will write back a new value worked out from it: taking money, granting access, updating a counter. **Matches.**
2. *User edits profile name, reloads, sees the old name. What do you change?* Give them "read your writes": for a short while after their write, send their reads to the primary, or give them a token and answer only from a copy that has caught up to it. No need to make every read strong. **Matches.**
3. *"Seats left" counter drifts above the true number after busy periods. What happened?* Code read the count from a copy that was behind, subtracted one and wrote the result back, so other people's bookings were erased and the count stayed too high. Fix: read the latest value before writing back. **Matches.** (I had to work out for myself why "above": the page's own example adds one, the question subtracts.)

## Pictures

- **One write, two readers** (screenshot 02). Shows a write of "price is now 12" reaching Copy A, a dashed arrow from Copy A to Copy B, Copy B still at 10, Reader 1 told 12 and Reader 2 told "10 (old)" in a dashed box. Fully readable at phone width. Clear. Small point: the note "The change has not reached copy B yet" sits in the top right corner away from the dashed arrow it explains; I connected them, but only after a moment.
- **Three questions** (screenshots 04 and 05). Shows three numbered questions down the page with yes/no arrows to four answers. Readable at phone width, including the small second lines in the bottom boxes ("Do not read from copies further behind", "Cheapest. Fine for values only shown"). It is the most useful thing on the page. Gaps: only one answer box carries a level name; the cash-machine exception (harm capped and repairable) is not in it, so question 1 reads as stricter than the text.
- **Tables.** The level table is readable at phone width in three narrow columns. The Sources table is very long and narrow on a phone (screenshots 10 to 13); it is after the point where I would stop, so it did not hurt.

No picture was blank or unreadable.

## Where I would have stopped

After "The decision in one picture", with a glance at the three bold labels under "What it costs". By then I had: why reads go stale, the six promises, the deciding question, three cheaper tools and the flowchart. As far as I can tell that is complete and consistent with the short answer. I would have skimmed "Rough numbers" (the Facebook arithmetic is clear; the 2012 simulation sentence is not) and read the four failure headings and their "Defence" lines, which stand on their own.

## Layers

I could follow everything down to and including "How it fails", with re-reading at the points marked slowing. The densest stretch for a beginner is "Rough numbers" plus the DynamoDB and Twilio stories. "Going deeper" lost me at "the C in ACID" and I did not recover until "Rare is partly a result of deciding".

## The three changes that would help most

1. **Say plainly how a read gets the latest value, and name the primary early.** "In plain words" should say that writes go to one particular copy and whether reading from it counts as a strong read. That fixes confusions 4, 5 and 10 together.
2. **Give the stale read-then-write a worked example with numbers**, and one concrete example of "going backwards" and of a "mix that never existed" using the price or stock example. That fixes 6, 7 and 18, and makes self-check 3 fair.
3. **Tidy the hard sentences in "Rough numbers" and "How it fails".** Explain why a write figure is given for a read promise, rewrite the 2012 simulation sentence, say that Twilio automatically charges a card when a balance is low, and explain or drop "index". That fixes 15, 17, 20 and 22.
