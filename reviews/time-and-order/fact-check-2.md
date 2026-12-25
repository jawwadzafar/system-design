# Fact check 2: `time-and-order`

Page: `content/blocks/time-and-order.md` ("Why can machines not agree on the time?"),
as revised after round 1. Checked 2026-12-25 by a fresh checker.

**Verdict: PASS**

No statement is `not supported`. Round 1's blocking finding (fix A) is resolved: the
second picture and its example are now the project's own, and the "Our own reasoning"
bullet that claims them is true. Fixes B to L and the nine rewordings are applied as
worded. Three new wording fixes and one optional one are listed below. None blocks.

Scope: what `reviews/time-and-order/changes-after-round-1.diff` changed in the page and
in `content/assets/time-and-order/counters-on-messages.svg`, plus the ledger and the
"Our own reasoning" list. Unchanged text was not rechecked.

Seven sources were downloaded again for this round with a plain request under the
tool's default client name and read as text: Kleppmann's notes, the Dynamo paper,
Jepsen's Scylla analysis, the Spanner paper, the Linux manual page, Cassandra's
documentation and chrony's FAQ. Each host's robots file was requested first. None
refuses the paths used (two hosts serve no robots file).

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 38 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference (listed as ours, reasoning holds) | 15 |
| Total | 56 |

## Fix A: the redesigned example

### The numbers, redone by hand

Rules, from slide 66 of the notes: every counter starts at 0; any event, a send
included, adds 1; a send attaches the new value; a receipt sets the counter to the
larger of its own value and the message's, plus 1.

| Machine | Event | Working | Counter | On the page |
|---|---|---|---|---|
| C | local | 0 + 1 | 1 | 1 |
| C | local | 1 + 1 | 2 | 2 |
| C | sends to B | 2 + 1, attaches 3 | 3 | 3, "carries 3" |
| B | local | 0 + 1 | 1 | 1 |
| B | receives C's message | larger of 1 and 3, plus 1 | 4 | 4, "max(1,3)+1" |
| A | sends to B | 0 + 1, attaches 1 | 1 | 1, "carries 1" |
| B | receives A's message | larger of 4 and 1, plus 1 | 5 | 5, "max(4,1)+1" |

All seven hold. The sentence under the picture (3 + 1 = 4, then 4 + 1 = 5) holds.

**The ringed pair.** The only chains of messages are C's send to B's 4 to B's 5, and
A's send to B's 5. Nothing leads from A's send to C's send or back, so they are
concurrent, and 1 is less than 3. Every pair that is ordered has the lower number
first: C's 1, 2, 3, then B's 4, 5; B's 1, then 4, 5; A's 1, then B's 5. Both arrows
go from a lower number to a higher one (3 to 4, 1 to 5).

**As vectors, in the order (A, B, C).** From slide 70: all entries start at 0, an
event raises the machine's own entry, a receipt takes the larger of each pair and
then raises its own.

- A's send: (1, 0, 0). Holds.
- C's send, its third event: (0, 0, 3). Holds.
- The two are each larger somewhere (entry one, entry three), so concurrent. Holds.
- B before the receipt: (0, 1, 0). Larger of each pair with (0, 0, 3): (0, 1, 3).
  Own entry raised: (0, 2, 3). Holds.
- (0, 0, 3) is less than or equal to (0, 2, 3) in every entry and differs, so C's
  send came first. Holds.

**Agreement between the parts.** The page text, the alt text, the picture's labels,
its description, its footer lines and the caption give the same events, the same two
messages and the same numbers. In the picture's coordinates time runs down: C's send
sits above B's 4, A's send above B's 5, and each arrow ends on the event it causes.
The thick rings are on A's 1 and C's 3, and B's 1 no longer has one. The self-check
answer on vector clocks uses its own lists and was not changed.

The drawing was checked from its source text. It could not be rendered here, so the
spacing of its labels was not seen.

### Is the example now our own?

Yes. Slide 68 of the notes was opened again. Its example, in the text layer:

| | The notes, slide 68 | The page |
|---|---|---|
| Message pattern | A chain: A to B, then B to C | Two messages that meet: C to B, and A to B |
| Events per machine | A three, B two, C two | A one, B three, C three |
| Carried values | 2 and 4 | 3 and 1 |
| Receipts | Both take the message's value | One takes the message's value, one keeps its own |
| Pair used for the point | A's third and B's first share the number 3 | A's 1 and C's 3, concurrent with unequal numbers |
| As vectors (slide 71) | (2, 0, 0), (2, 1, 0), (2, 2, 0), (2, 2, 2), (0, 0, 1) | (1, 0, 0), (0, 0, 3), (0, 2, 3) |

What the two share is generic: three machines named A, B and C, two messages, and
small whole numbers. No event, message or vector is carried over. The second receipt,
where B's own counter is the larger, shows a case the notes' example does not.

**The "Our own reasoning" bullet** ("its events, its two messages and every number,
and the same events written as vector clocks. The rules are Lamport's and
Kleppmann's") is now true. The caption "Lamport's counters on three machines.
Illustrative; our own drawing." needs no credit to the notes.

## Wording fixes (do not block)

Each replacement is no longer than what it replaces.

**M. Claim 13, the Scylla test.** Replace

> The write with the higher timestamp cancels the other,

with

> A write with a higher timestamp can cancel another,

and in the Jepsen ledger row replace "the higher timestamp cancelling the other
write" with "a higher timestamp cancelling another write".

Reason: Jepsen's sentence is about one pair. An insert that gets a higher timestamp
than an update will "silently negate that update's writes", whatever the real order.
The same passage says the updates commute with one another, so it is not true of any
two writes in the test. The research note records the narrower form. For writes to
one cell the general rule is in the analysis's background.

**N. Claim 22, the recall of the replication page.** Replace

> The defence there was no clock:

with

> A defence there used no clock:

Reason: the replication page gives two defences. One shuts the old leader down by
force. "The other" checks the term, and that is the one this sentence describes.

**O. Claim 46, quartz.** Replace

> No two count alike, by Kleppmann's notes:

with

> Some run faster, by Kleppmann's notes:

Reason: the notes say that "some clocks run slightly faster than others". Round 1
passed "no two count alike" as the page's own summary. The revision now puts those
words in the notes' mouth.

**P. Claim 15, optional.** Replace

> A server with no entry counts as 0.

with

> We count a missing server as 0.

Reason: the sentence stands between two that report the paper. It is listed as ours
at the foot of the page, which is enough for a pass; this makes it plain where it
is read.

## The seven items reported as new

1. **The higher timestamp cancels the other, whichever was made first.** Supported
   with a wording fix (M). Jepsen, section 3.1.
2. **A version less than or equal in every entry is an ancestor; the other replaces
   it.** Supported. Dynamo paper, section 4.4: when the first clock's counters are
   "less-than-or-equal" to the second's, the first is an ancestor and "can be
   forgotten".
3. **Versions 3 and 4 written from version 2, through different servers.** Supported.
   Section 4.4: after version 2 the same client updates again through a second
   server; a different client reads version 2 and updates through a third, and the
   paper calls that version a descendant of version 2. Both clocks keep the first
   server at 2.
4. **The client times the round trip, less the time the server held the request.**
   Supported. Notes, text above slide 55 and the slide: the round trip seen by the
   client, minus the server's processing time, halved for one direction.
5. **A server with no entry counts as 0.** Own inference, listed. It holds: the notes
   start every entry at zero and say the list is often kept as a map, and with it the
   page's comparison gives the paper's own results (versions 1 and 2 are ancestors of
   3 and 4; 3 and 4 have no causal relation).
6. **5 ms old, 2 ms old, 3 ms ahead.** Own inference, listed. Redone with the page's
   example: the server stamps its reply at time T. The reply takes 2 ms, so the
   server's clock reads T + 2 when it lands. The client assumes half of 10 ms, and
   sets its clock to T + 5. That is (T + 5) − (T + 2) = 3 ms ahead. The same as
   round 1's (8 − 2) ÷ 2 = 3, and "ahead" is the right direction.
7. **The paused leader and the rising number.** Supported with a wording fix (N).
   The replication page, under "Two machines both believe they lead", says a leader
   judged dead may be "slow, cut off or paused" and that the copies diverge if it
   goes on taking writes after another is promoted. It then describes a follower
   that ignores older terms and storage that rejects a write with a lower number.
   The term is defined there as a counter that goes up at each election. The link
   points to that page.

## Fixes B to L, one by one

| Fix | Now on the page | Applied as worded |
|---|---|---|
| B | "can mislead once the clocks differ by more than the gap between the events"; also added to the list of our own reasoning | yes |
| C | "Waiting for most or all replicas does not prevent it." | yes |
| D | "says they are rarely exactly in step, with no absolute time to check them against" | yes |
| E | "and the notes say most networks give no sign of it" | yes |
| F | "In Kleppmann's account of the NTP client the line between them is 125 ms." | yes |
| G | "once a list reaches a threshold; its paper suggests 10" | yes |
| H | "at times 100 ms or more on uneven or busy routes" | yes |
| I | "Facebook's own tests, 2020" | yes |
| J | "Briefly its clock is behind, and a client could be given out-of-date data." | yes |
| K | "Riak, another database, recommends" | yes |
| L | "The next two designs use physical clocks."; the list says "use physical clocks" | yes, both places |

## The nine rewordings, one by one

| Where | Now on the page | Applied |
|---|---|---|
| Quartz drifts | "How quickly a clock gains or loses time is its **drift**, counted in parts per million (ppm)." | yes |
| What it costs | "the list can grow bigger than the data" | yes |
| In plain words | "If A's clock is a little fast," | yes |
| Rough numbers | "Mostly within 10 ms with one daemon;" | yes |
| Two clocks | "it counts from a start that is left undefined," | yes |
| Happened before | "a is a message being sent and b is its arrival." | yes |
| Going deeper | "CockroachDB instead reruns some reads." | yes |
| Going deeper | "returns a range it guarantees the true time lies in." | yes |
| What it costs | "and that production had not yet shown it." | yes |

None changes the meaning round 1 checked.

## Claims

"Notes" means Kleppmann's lecture notes. Slide numbers are those printed in the PDF.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | C's events 1, 2, 3; the third carries 3 to B | Picture 2, alt text, description | own inference | Listed. Redone above | |
| 2 | B's events 1, then 4 on C's message | Picture 2, alt text, text | own inference | Listed. Larger of 1 and 3, plus 1 | |
| 3 | A's only event is 1, a send; it arrives as B's 5 | Picture 2, alt text, text | own inference | Listed. Larger of 4 and 1, plus 1 | |
| 4 | Every counter starts at 0 | Under picture 2 | supported | Notes, slide 66 | |
| 5 | 3 + 1 = 4 and 4 + 1 = 5 | Under picture 2 | own inference | Listed. Redone above | |
| 6 | A's 1 and C's 3 are concurrent, though 1 is less than 3 | Picture 2, alt text, text | own inference | Listed. No chain of messages joins them | |
| 7 | Along every arrow the numbers rise; every earlier event has the lower number | Alt text, picture's description | own inference | Listed. Every ordered pair checked above | |
| 8 | A lower number proves only that b did not happen before a | A counter on every message | supported | Notes, text under slide 67 | |
| 9 | (1, 0, 0) and (0, 0, 3): each larger somewhere, so concurrent | One counter per machine | own inference | Listed. Redone above | |
| 10 | B holds (0, 1, 0), then (0, 1, 3), then (0, 2, 3); C's send came first | One counter per machine | own inference | Listed. Redone above; rule on slides 70 and 72 | |
| 11 | Text, picture, description, alt text and caption agree | Picture 2 | supported | Compared line by line | |
| 12 | The example in the second picture is our own | Our own reasoning | supported | Notes, slides 68 and 71: different events, pattern and values | |
| 13 | The higher timestamp cancels the other, whichever was made first | How it fails | supported with a wording fix | Jepsen, section 3.1: said of an insert against an update | M |
| 14 | Less than or equal in every entry is an ancestor; the other replaces it | One counter per machine | supported | Dynamo paper, section 4.4 | |
| 15 | A server with no entry counts as 0 | One counter per machine | own inference | Listed. Holds; see item 5 above | P, optional |
| 16 | Versions 3 and 4 both written from version 2, through different servers | One counter per machine | supported | Dynamo paper, section 4.4 | |
| 17 | Version 3 is larger for Y and version 4 for Z, so neither replaces the other | One counter per machine | own inference | Follows from claim 15. The paper's result is the same: "no causal relation" | |
| 18 | The diagram's new labels; Dynamo returns both to the client | Mermaid diagram and the text under it | supported | Dynamo paper, section 4.4: the five clocks, and both versions presented on a read | |
| 19 | The round trip, less the server's time, halved | Quartz drifts | supported | Notes, text above slide 55 | |
| 20 | Treated as 5 ms old, is 2 ms old, clock 3 ms ahead | Quartz drifts | own inference | Listed. Redone above | |
| 21 | A paused leader that carries on taking writes after another was promoted | How it fails | supported | The replication page, "Two machines both believe they lead" | |
| 22 | The defence there: whoever receives a write checks a number that only rises | How it fails | supported with a wording fix | Same section: one of two defences | N |
| 23 | Fix B: a time-of-day timestamp can mislead | What it costs | own inference | Now listed. Holds | |
| 24 | Fix C | How it fails | supported | Jepsen, section 3.1: a stricter level "does nothing to prevent it" | |
| 25 | Fix D | In plain words | supported | Round 1, claim 7 | |
| 26 | Fix E | Quartz drifts | supported | Notes, text above slide 55: "most networks" | |
| 27 | Fix F | Quartz drifts | supported | Notes, slide 56 and the text above it: "the NTP client" | |
| 28 | Fix G | What it costs | supported | Dynamo paper, section 4.4: "reaches a threshold (say 10)" | |
| 29 | Fix H | Rough numbers | supported | Round 1, claim 50 | |
| 30 | Fix I | Rough numbers | supported | Round 1, claim 51 | |
| 31 | Fix J | How it fails | supported | Round 1, claim 70 | |
| 32 | Fix K | Going deeper | supported | Round 1, claim 82: the unverified description is gone | |
| 33 | Fix L: the next two designs use physical clocks | Going deeper, the list | own inference | Listed. Holds for both designs | |
| 34 to 42 | The nine rewordings | See the table above | supported | Each matches round 1's wording; meaning unchanged | |
| 43 | Each machine keeps its own time and is corrected over the network | Short version | supported | Notes, slides 44 and 52 | |
| 44 | Durations and order as the two jobs, now without naming the notes | In plain words | supported | Notes, slide 43. The ledger row still records the use | |
| 45 | A later reading is never lower than an earlier one | Two clocks | supported | Manual page: consecutive calls "will not go backwards" and may return identical values | |
| 46 | No two count alike, by Kleppmann's notes | Quartz drifts | supported with a wording fix | Notes, text under slide 44: "some clocks" | O |
| 47 | Stepping is the moment the time-of-day clock jumps | Quartz drifts | supported | Notes, text above slide 56 | |
| 48 | Cassandra stamps from the client's clock, or from a database server's | A later timestamp | supported | Cassandra documentation, data versioning: the coordinator node's clock. A coordinator is a database server | |
| 49 | The rule drops one of two independent writes even when every clock is right | A later timestamp | own inference | Covered by the list's bullet on the two cases. Notes, slide 95 | |
| 50 | Lamport's 1978 paper defines order without a clock | Happened before | supported | Notes, slide 62 and the reference to Lamport 1978. The introduction moved here from the cut quotation | |
| 51 | Truncation can leave it unclear which version is the ancestor | What it costs | supported | Dynamo paper, section 4.4: descendant relationships "cannot be derived accurately" | |
| 52 | "The worst-case clock error" Spanner works with | Rough numbers | supported | Spanner paper, section 3: the instantaneous error bound, about 1 to 7 ms, 4 ms most of the time | |
| 53 | The clocks of two machines are 10 ms apart | Rough numbers | own inference | Listed with the arithmetic. The added words make the supposition exact | |
| 54 | Clocks one second apart were enough | How it fails | supported | Jepsen, section 3.1 | |
| 55 | A measured difference from its server steady to nanoseconds, still milliseconds off | How it fails | supported | chrony's FAQ, the answer on how accurate the system clock is | |
| 56 | Kleppmann's advice: measure how far apart the clocks are and watch it | How it fails | supported | Notes, slide 56, last line | |

## What was cut: dangling references and ledger rows

| Cut | Dangling reference left? | Ledger |
|---|---|---|
| Lamport's quotation | No. Lamport is now introduced by full name and year under "Happened before", before every later mention | "The quotation" removed from his row |
| Cox's quotation, and "wall clock" as a second name | No. "Wall clock" appears nowhere. Cox and his document are now introduced in full where the leap second is discussed | "The quotation" removed from his row; the remaining use is on the page |
| The four NTP readings and the formula | No. No t1 to t4 remains. The 8 ms and 2 ms example no longer leans on the formula | The notes' row now says the round trip timed less the server's own time |
| The same-smear sentence | No | "The same smear on every node" removed from the Operational FAQs row |
| The cost bullet on a clock with a stated error | No. Nothing else pointed to it | No row listed it as a use |
| Jepsen's 2017 sentence | No. The one remaining "Jepsen" in the text and in the list is the 2020 Scylla test | Its row is gone; no other row or sentence cites it |

Kleppmann's notes are still introduced in full before their first short mention.

## Ledger findings

- **No row lists a use that is gone.** Every item in the nine changed "Used for"
  cells was matched to a sentence on the page.
- **One cell needs the wording of fix M**, the Jepsen Scylla row.
- **Access levels are unchanged** and match the research log. The new uses (the
  ancestor rule and the servers of the Dynamo example; the insert that cancels an
  update; the server's own time in the NTP estimate) all lie inside the passages the
  rows already record, and each is in the research notes.
- **"Our own reasoning" is complete for the changed text.** The second-picture
  bullet is true. Fix B's sentence and the reading of a missing entry as 0 were
  added. The 8 ms and 2 ms bullet still describes the reworked example. The recall
  of the replication page is a link to a published page of this project, not a
  source, and needs no row.
- **Honesty rules.** No quotation remains in the changed text. No figure is copied:
  the second picture shares no event or value with the notes' slide. No number is
  invented: every new number is arithmetic on the page's own example.
- **Nothing read here raises an access level.**

## Link findings

The new internal link to the replication page points to an existing page and to the
section it describes. The seven source links opened this round returned the documents
the page says they are. The removed Jepsen 2017 link is used nowhere else. The other
source links were not changed and were not opened again.

## What could not be checked, and why

- The picture as drawn. No renderer was available, so label spacing was judged from
  coordinates only. The numbers and labels were read from the file.
- Pictures inside the sources. The comparison with slides 68 and 71 rests on their
  text layer, which gives every event, message and vector.
- Text that was moved but not changed (the description of Cox's document, the
  CockroachDB default with "allowed difference between clocks" for its offset, the
  closing note's absence statement). Round 1 checked these; the sources behind them
  were not opened again.
- The lecture videos: not watched.
