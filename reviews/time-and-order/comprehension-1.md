**Verdict: PASS**

Comprehension review, round 1, of `content/blocks/time-and-order.md` (step 19).
Read: the page, its two SVG pictures, and phone screenshots 01 to 17 (light), plus
dark 02, 05, 06, 07 and 08. Nothing else.

No blocking confusion from the top through "How it fails". Nine slowing
findings, most of them in the NTP example, the Dynamo example and two of the
failure sections.

## Short answer restated

Every machine reads its own clock, and those clocks are each a little wrong, so
a later timestamp from another machine does not prove the event was later. What
a system can know is that one event came before another when they are on the
same machine or joined by a chain of messages, and counters carried on the
messages record that order without any clock.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short version | "counts the ticks of its own crystal" | "Crystal" arrives with no hint that it is the part inside the machine that keeps time. Explained four screens later. | minor |
| 2 | In plain words | "Martin Kleppmann's lecture notes ... list both among the uses of time." / "An article by Cockroach Labs, the company behind the database CockroachDB, says ..." | Three source attributions in the first three paragraphs of the plain-words layer. On a phone each one is two lines I read before the point arrives. | minor |
| 3 | Quartz drifts | "round trip on the network = (t4 − t1) − (t3 − t2)" | The page does not say why (t3 − t2) is subtracted. I worked out that it is the time the server spent before replying. | minor |
| 4 | Quartz drifts | "The client assumes 5 ms back, so it sets its clock (8 − 2) ÷ 2 = 3 ms wrong." | The page gives the round trip but never says what the client does with it: that it takes the server's reading and adds the assumed return delay to get "now". Without that step, "sets its clock 3 ms wrong" is asserted. I rebuilt it myself (assumed 5, really 2, so 3 too far ahead) and had to re-read twice. The formula in brackets also appears from nowhere. | slowing |
| 5 | A later timestamp is not a later event | "the node coordinating the write" | I do not know what coordinating a write means here. "Before you read" does not list it. I guessed "the server that received it". | minor |
| 6 | A later timestamp is not a later event | "One is dropped whatever the clocks say. That is what the rule means." | "That is what the rule means" reads as a shrug. I think it says: even with perfect clocks, the rule keeps one write and throws the other away. It took a re-read. | minor |
| 7 | A counter on every message | "on any event: t = t + 1" | "Event" is never said to be anything in particular. The picture has events numbered 1 on every machine that are neither a send nor a receipt. I assumed "anything the machine does that it wants numbered". Also unclear from the rules alone whether a send is itself an event that adds one before attaching; the picture implies yes. | minor |
| 8 | A counter on every message | "A lower number proves only that b did not happen before a." | The sentence does not say which of a and b has the lower number. I had to carry "a has the lower number" forward from two sentences earlier, across the picture example that uses B and A as machine names next to a and b as event names. Re-read twice. | slowing |
| 9 | A counter on every message | "Sorting by number, with ties broken by machine name, puts every pair of events in one order ..." | I followed what it does but not why anyone wants it. The reason is only in "Going deeper". | minor |
| 10 | One counter per machine | "B's receipt is (2, 2, 0)" | Right, but the middle step is skipped: take the larger of each pair to get (2, 1, 0), then raise B's own. I did it in my head. One more clause would save the reader the work. | minor |
| 11 | One counter per machine (Dynamo picture) | "Version 1, written via X" | X, Y and Z are never said to be anything. I guessed they are the servers that handled each write. The earlier example used machines A, B, C, so a new set of letters with no introduction made me wonder if these were clients. | slowing |
| 12 | One counter per machine (Dynamo picture) | "Versions 3 and 4 each have an entry the other lacks" | Until here a vector clock was a fixed list, (2, 0, 0), with a zero for a machine that has done nothing. Here entries are simply absent. The page does not say a missing entry counts as zero, so the "each is larger somewhere" rule I just learned does not obviously apply; a new rule ("has an entry the other lacks") is used instead. | slowing |
| 13 | One counter per machine (Dynamo picture) | "so neither replaces the other" | The page moves from events ("happened before") to stored versions ("replaces") without saying so. That a version whose list is less-or-equal everywhere is an ancestor and can be thrown away is never stated; I inferred it. Check-yourself question 2 depends on exactly this. Also not said: why version 2 forks at all (two clients each read version 2 and wrote through different servers, I assume). | slowing |
| 14 | What it costs | "lists that first among its objections: you cannot ask what the state was at a given time. It cannot tell concurrent from ordered" | "It" follows a sentence about the paper, so for a moment "it" was the paper. | minor |
| 15 | What it costs | "this can leave ancestry undecidable" | "Ancestry" has not been used before. I guessed: you can no longer tell whether one version descends from another. | minor |
| 16 | What it costs | "How is a later decision page, on ordering." | I read this three times. "How" as the subject of the sentence does not parse on first pass. | minor |
| 17 | What it costs | "A clock with a stated error, the route in 'Going deeper', costs time infrastructure and a wait or a retry." | A cost for something I have not been told about yet. "Time infrastructure" and "a wait or a retry" mean nothing at this point. | minor |
| 18 | Rough numbers | "The error bound Google's database Spanner works with" | Error bound on what? Nothing above the line has introduced Spanner or a clock that reports its own error. It only makes sense after "Going deeper". | slowing |
| 19 | Rough numbers | "Suppose two machines are 10 ms apart" | Apart in what? I took it as "their clocks differ by 10 ms", not network distance. | minor |
| 20 | How it fails, leap second | "CockroachDB's documentation requires every node to use time sources that smear the same way." | No reason given. I guessed that two machines smearing differently would disagree by up to part of a second while it lasts. | minor |
| 21 | How it fails, newer write | "a skew of one second was enough" | "Skew" is not defined. "Drift" is, and it is a rate, so skew must be something else: I guessed the difference between two clocks at one moment. | slowing |
| 22 | How it fails, newer write | "Asking more replicas to confirm each write did not prevent it." | Asserted with no mechanism. I would have expected more confirmations to help, so being told it does not, without why, leaves a hole. (My guess: every replica applies the same timestamp comparison, so they all agree to drop the newer write.) | slowing |
| 23 | How it fails, daemon | "a clock whose measured offset is steady to nanoseconds" | "Offset" is not defined; I took it as the difference the daemon measures between its clock and the server's. | minor |
| 24 | How it fails, paused machine | "A process can be stopped for a while and resume unaware." ... "For a short period its clock is stale, and a client could read stale data." | The section names the cause and stops. It does not say what goes wrong for a program that resumes unaware (I guess: it checked a time limit before the pause and acts on it after). It does not say which of the two clocks is stale, or whether the monotonic clock keeps counting during a pause. And "a client could read stale data" is a jump: no step connects a stale clock to stale data. No defence is given, unlike the other three failure sections. | slowing |

## Terms used before they were explained, or never explained

- "crystal" (short version): explained later under "Quartz drifts".
- "node", "replica": not on this page; probably from earlier steps, but "Before you read" does not say so.
- "the node coordinating the write": never explained.
- "event": never defined.
- "key-value store": never explained (and the footer shows a later step that teaches it).
- "ancestry": never explained.
- "skew": never explained.
- "offset": never explained.
- "error bound" (Rough numbers table): explained only in "Going deeper".
- "written via X" / X, Y, Z in the Dynamo picture: never explained.
- In "Going deeper": "transaction", "commit", "physical time", "satellite receivers and atomic clocks", "NTP-sized error" are used without explanation. Acceptable there, reported for completeness.

Terms the page does teach well, at the point of use: time-of-day clock,
monotonic clock, wall clock, drift, ppm, NTP, time daemon, slewing, stepping,
last write wins, happened before, concurrent, partial order, logical clock,
vector clock, leap second, leap smear.

## Check yourself

1. **My answer:** each machine stamps from its own clock and the clocks differ
   by milliseconds or more, so the stamp from the slower clock can be lower even
   though its event was later. A system can only know one event came before
   another when both happened on one machine or a chain of messages leads from
   the first to the second. **Matches.**
2. **My answer:** (3, 1, 0) and (2, 1, 2): the first is larger in entry one, the
   second in entry three, so they are concurrent; neither replaced the other and
   both must be kept. Against (3, 2, 0): every entry of the first is less than
   or equal, so the first came before and the second replaces it. **Matches.**
   I got "replaces" only by inference; see finding 13.
3. **My answer:** the service subtracts two readings of the time-of-day clock,
   and the clock was set back a second between them (a leap second at midnight
   UTC, or a step by the time daemon). Use the monotonic clock for durations.
   **Matches.**

## Pictures

1. **Reply stamped before question** (SVG). Two vertical lines for A and B, time
   running down, a question arrow and a reply arrow, each end labelled with the
   true time and the stamp. I read it at once: question stamped 105, reply
   stamped 102. Readable at phone width in light and dark. The picture does not
   say time runs down the page (the second one does), but the rising "true"
   numbers make it plain.
2. **Counters on three machines** (SVG). Three lines, numbered circles, two
   arrows labelled "carries 2" and "carries 4", with "max(1,2)+1" and
   "max(1,4)+1" beside the receipts. The two thick orange rings mark the
   concurrent pair. Readable in light and dark; the ring colour holds up on the
   dark background. The best picture on the page: the rules in the code block
   and the numbers in the circles can be checked against each other.
3. **Dynamo versions** (diagram). Five boxes: 1 to 2, a fork to 3 and 4, a merge.
   Renders fully and is readable in light and dark at phone width; nothing
   clipped. The shape is clear. What the letters mean is not (findings 11 and
   12).

The Rough numbers table fits the phone in three columns with no sideways
scroll, in both themes. The first column wraps to six lines for the Spanner row
but stays readable.

No picture or table was blank or unreadable.

## Where I would have stopped

At the end of "How it fails", with a dip in attention through the paused-machine
section, which trails off. What I had by then was complete and, as far as I can
tell from the page alone, coherent: two clocks and which to use for what, why
synchronisation leaves an error, what happened-before means, how the single
counter and the list of counters work, what each costs, and three failures with
a defence each.

An interrupted reader who stopped after the short version would have a true,
usable summary. One who stopped after "In plain words" would have the problem
but not the remedy beyond the short version's last sentence.

## The layers

Everything down to and including "How it fails" can be followed. The hardest
stretch is the Dynamo example: it switches from events to versions, from fixed
lists to lists with missing entries, and from machines A, B, C to unexplained
X, Y, Z, all in the space of one picture.

"Going deeper" loses me in these places:

- "a counter for events that share it": share what, the same physical time? One
  sentence is not enough to see how the two parts combine.
- "a node that is 80% of it out of step with at least half the others": I
  followed the arithmetic, not why half.
- "Spanner waits until its timestamp has definitely passed": I get the idea.
  "no less than twice the average bound": why twice is not said.
- "CockroachDB sometimes retries reads instead": instead of what, and why a
  read retry substitutes for a write wait, is not explained.
- "One order for everyone": this finally gives the reason for the tie-broken
  order (finding 9). It reads well.

## The three changes that would help most

1. **Dynamo example.** Say what X, Y and Z are, say that a missing entry counts
   as zero, and say outright that a version whose list is less-or-equal
   everywhere is an older version that can be discarded, while two concurrent
   versions must both be kept. Self-check question 2 tests this and the page
   never states it.
2. **NTP example.** Add the missing step: what the client sets its clock to
   once it has the round trip (the server's reading plus the assumed delay
   back). Then the 3 ms follows instead of being asserted.
3. **Two failure sections that assert without mechanism.** Say why more
   confirming replicas do not save the newer write, and finish the
   paused-machine section: what a resumed program gets wrong, how a stale clock
   becomes stale data, and what the defence is. Define "skew" where it first
   appears.

Smaller: name which event has the lower number in "A lower number proves only
that b did not happen before a"; rewrite "How is a later decision page, on
ordering"; give the Spanner row in the table a few words saying what the error
bound is a bound on.
