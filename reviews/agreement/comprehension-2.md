**Verdict: PASS**

Comprehension review, round 2, of `content/blocks/agreement.md` (step 20).
Read: the page, its three SVGs, and phone screenshots 01 to 16 (light), plus
dark 02, 04, 05 and 07. Nothing else. No facts were checked.

No blocking confusion from the top through "How it fails". Seven slowing
findings, listed below; the two that matter most both touch the third
picture.

## Short answer restated

A group of machines agrees by majority vote: each numbered term has at most
one leader, and a change is final once that leader has it stored on more than
half the machines. Because any two majorities overlap in at least one machine,
a later leader must have been voted in by someone who holds every final
change, so the group never decides wrongly, though it can stop deciding when
no majority can talk or no leader stays in place.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | In plain words | "Google's book *Site Reliability Engineering* treats choosing a leader as the same problem in another form, and locking as one more." | The same problem as what: agreeing on a value, or on a log? "Locking as one more" is too compressed; I had to guess it means "taking a lock is also an agreement problem". | slowing |
| 2 | In plain words | The whole section | Called "plain words" but four of five paragraphs open by naming a source (Kleppmann, Lamport, Raft's authors, Google's book). On a phone the names crowd out the idea. | minor |
| 3 | In plain words, first picture | The paragraph before the picture | The text leading in talks only about logs and running commands in order. Nothing in the body says the picture is about counting copies and where "final" starts; only the short version and the picture's own lines carry that. The picture explains itself well enough that I got it. | minor |
| 4 | An old leader is refused | "The old leader reads the reply and goes back to being a follower." | The page never says outright why the old leader could not have committed anything in the meantime (a majority has moved to the new term, so a majority refuses it). I worked it out; it deserves one sentence. | minor |
| 5 | An entry is committed | "The leader keeps resending to the others for as long as needed." | "The others" reads as the machines that are not the slow minority. It means the slow ones. Re-read once. | minor |
| 6 | An entry is committed | "Each message carries the position and term of the entry just before the new ones." | First time an entry is said to have a term. The page never says that each entry is stamped with the term of the leader that created it. I guessed. The same unstated fact is needed again for the voting rule ("the later term wins"). | slowing |
| 7 | A new leader holds every committed entry | "At least one machine is in both: it holds the entry and it voted for the winner. The paper shows it refuses a candidate whose log lacks it." | The conclusion is never written: therefore the winner's log has the entry. The two sentences read at first as a contradiction (it voted for the winner; it refuses). I had to supply the "so". | slowing |
| 8 | Third picture and the line after it | "In the picture the refusal is plain: follower D's log is the shorter one." | The rule just above compares the term of the last entry first and length second. The picture shows no terms at all, so I cannot apply the stated rule to it; I had to assume every entry is from one term. "The shorter one" of which pair is also left to me. | slowing |
| 9 | Third picture | "Only these three could give vote 3." / "Each holds entry 3" / "It needs 3 votes" / "D has 2 of the 3 votes" | The digit 3 means four things within a few lines: the third vote, entry 3, three votes needed, three machines. "Vote 3" next to "entry 3" made me stop and re-read. | slowing |
| 10 | Third picture | "Follower D asks for votes"; row "Follower D" | The text taught that a machine asking for votes is a "candidate"; the picture keeps calling it a follower. Also the machine order is reversed from the first picture (L A B C D there; D C B A Leader here). Understandable, a rough edge. | minor |
| 11 | A new leader holds every committed entry | "The general case is the step we skip: the paper's proof, not this outline, shows that a log without a committed entry always loses the comparison." | Honest that a step is skipped, but I am not told why the general case is harder than the picture (I suspect: logs with entries from different terms). One clause would make the gap feel bounded and not hand-waved. | minor |
| 12 | Rough numbers | "reports elections of 6, 4 and up to 30 s" | Three figures with no hint what each one is (typical, two cases, a worst case?). | minor |
| 13 | How it fails, Cloudflare | "the cut-off member called election after election and backed itself; the third member backed the leader each time" ... "the elections ended in ties. Our guess, from the term rule: each election raised the term, and a leader shown a larger term steps down." | By this page's own rules, leader plus third member is 2 of 3, a majority, so I expected the leader to keep winning, not a tie. And the cut-off member cannot reach the leader, so how is the leader "shown" a larger term: through the third member? The guess is too compressed to follow. I kept the headline (a majority was up and nothing was decided) but not the mechanism. | slowing |
| 14 | How it fails, Roblox | "That fits the earlier rule: a slow follower in a minority is not waited for. The leader is in every write's path, as is software all members run." | "Fits" hides the reasoning. I think it means: the rule only shields the group from a slow minority; a slow leader, or slow software on every member, slows everything. I had to build that myself. | slowing |
| 15 | How it fails, Cloudflare | "one of the three etcd members it names" | Odd phrasing; "it names" made me wonder whether there were other, unnamed members. | minor |

## Terms used before explained, or never explained

- "term" of an entry (as distinct from the group's current term): used in the
  consistency check and the voting rule, never stated.
- "state machine" inside **replicated state machine**: the phrase is defined
  by description only; fine for a programmer.
- "etcd", "Consul": introduced as "two stores that other systems coordinate
  through", which is thin but enough.
- "quorums": appears only in "Read or watch next", never taught.
- "log compaction": only in "Read or watch next".
- "lock service" (Chubby): not explained; guessable.
- "proposer" (Going deeper): not explained.
- "Byzantine", "omission fault", "atomic commit": only in the Sources notes.

## Check yourself: my answers before opening

1. Two leaders in one term would need two majorities; they share a machine,
   and that machine votes only once per term. A committed entry sits on a
   majority; a winner's voters are a majority; the shared machine holds the
   entry and will not vote for a log that lacks it. **Matches.**
2. Four: majority 3, survives 1. Five: majority 3, survives 2. Three:
   majority 2, survives 1. A fifth gains one failure; dropping to three loses
   none. **Matches.**
3. No. Nothing wrong was committed (safety held); the group stopped deciding
   (liveness lost) because the cut-off member keeps forcing elections, and
   elections block writes. Fix the network path. **Matches.**

## Pictures

**1. One log, five copies (`one-log-five-copies.svg`).** A four-row list, one
row per entry, five dots per row for L, A, B, C, D, a count at the right, and
a red rule under entry 3 labelled "Final above this line." Readable at phone
width in light and dark: text is close to body size, filled and dashed
circles are easy to tell apart in both themes, nothing is clipped. I
understood it on first pass. It agrees with the alt text and with the later
text (entry 3 on L, A, B; entry 4 on L and A). Small points: the column head
"on" is cryptic until you read "5 of 5"; there is no key for the dashed
circle, though it is obvious; and the body text does not introduce what the
picture is counting (finding 3).

**2. Old leader refused (`old-leader-refused.svg`).** Two machines, one
message right, one refusal back, then "adopts term 4, steps down". Readable
in both themes. Matches the paragraph above it exactly. The clearest of the
three.

**3. One candidate's vote count (`two-majorities-share-a-member.svg`).** A
five-row table: machine, log extent, vote for D. D and C say yes; B, A and
the crashed leader sit inside a red box as the only possible source of a
third vote. Readable at phone width in light and dark; the dashed "crashed"
row and the red box both survive the dark theme. It is consistent with the
first picture (C and D stop at 2, B at 3, A and leader at 4) and with the alt
text. I understood the point: two votes, needs three, the third can only come
from a holder of entry 3. Where text and picture do not line up: the rule in
the text compares terms first, and the picture has no terms (finding 8); the
overloaded "3" (finding 9); "follower" where the text says "candidate"
(finding 10). None of these stopped me.

**Table (Rough numbers).** Three narrow columns, fits the phone in both
themes.

## Where I would stop

After "How it fails". By then I could compute majorities, explain why two
leaders cannot share a term, explain (with one self-supplied "therefore") why
a new leader holds what was committed, and tell "stopped" from "wrong". That
felt complete and, as far as I can tell from the page alone, consistent. The
Cloudflare mechanism is the one place I left without understanding it.

## Layers

Everything through "How it fails" can be followed. "Going deeper": the Paxos
paragraph lost me at "proposer" and at why proposing the highest-numbered
reported value is safe; "Stored on a majority has a condition" I followed as
a statement but not why an entry on a majority could be overwritten (it also
unsettles the first picture's "3 of 5: final", which the page does not
reconcile); the read, Flexible Paxos and two-phase commit paragraphs were
fine.

## The three changes that would help most

1. Say once that every log entry records the term in which its leader created
   it, before the consistency check uses it, and make the third picture and
   the sentence after it agree with the voting rule (show the terms, or say
   all four entries are from one term so only length decides).
2. Finish the argument in "A new leader holds every committed entry": state
   the conclusion that the winner therefore has the entry, and untangle the
   several meanings of "3" in the third picture's closing lines.
3. Spell out the Cloudflare guess in full steps (who raised the term, how the
   leader came to see it, why a 2-of-3 backing did not keep a leader in
   place), and say in the Roblox paragraph what "fits the earlier rule"
   means.
