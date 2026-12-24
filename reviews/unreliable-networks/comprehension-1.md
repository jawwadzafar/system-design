# Comprehension review: unreliable-networks, round 1

**Verdict: FAIL.** Two blocking confusions, both in one passage ("More messages
do not buy certainty"). Short answer restated correctly; all three self-check
answers matched; all three pictures readable on a phone. The fix is small:
about four to six sentences in one subsection. Nothing else on the page blocks.

Read: the page file and phone screenshots 01 to 16 (all that exist). Nothing else.

## Short answer, restated without looking

When one machine calls another and hears nothing, it cannot tell whether the
request was lost, the reply was lost, the other machine is slow or it is dead,
so "I do not know if it happened" is a normal third result next to "worked" and
"failed". A timeout only stops the waiting, so a design has to say what it does
on "unknown", and must accept that any "that machine is dead" verdict can be wrong.

I believe that is what the page says.

## Blocking confusions

Both are in **How it works > More messages do not buy certainty**. This is the
argument the page promises I will be able to explain ("why no number of
acknowledgements makes both sides certain"), and I cannot explain it from the
page.

| # | Exact words | What I did not understand |
|---|---|---|
| B1 | "Take the shortest protocol that works and lose its last runner. Either that message was not needed, or a general who needed it does not march." | The proof stops before its conclusion. Two steps are missing and I had to invent both. (a) If the last message was not needed, why is that a problem? Nobody says "then a protocol without it also works, and it is shorter, which contradicts 'shortest'". (b) If a general needed it and does not march, why is that a failure? Nobody says "the general who sent it cannot know it was lost, so he marches alone". And the final step, "so no shortest working protocol exists, so no working protocol exists", is never stated. As written I read two alternatives and no "therefore". The earlier line "an acknowledgement ... is a message and can be lost too" gives an intuition, but the regress (the ack needs an ack, which needs an ack) is not spelled out either. |
| B2 | "Gray uses it to introduce a protocol that escapes by dropping the fixed bound: it may need any number of messages." | This reads as the opposite of the heading and of the page's own promise. Heading: more messages do not buy certainty. Learning goal: "no number of acknowledgements makes both sides certain". This sentence: a protocol with an unbounded number of messages escapes. So does sending enough messages make both sides certain or not? What does the escaping protocol do, what does it give up, and does it actually reach certainty or only "keep trying until it gets through"? I finished the section not knowing which claim the page makes. "The result is narrow" made it worse: I could not tell whether the lesson for a remote call survives the narrowing. |

A third thing in the same passage, slowing only: the link from generals to my
scanner is one sentence ("Kleppmann's notes apply it to networks"). It never
says plainly who the two generals are in a remote call (caller and server), and
what "attack together" corresponds to (both knowing the work was done).

## Non-blocking: the eight most useful, each with a suggested change

| # | Section | Exact words | Problem | Level | Suggested change |
|---|---|---|---|---|---|
| 1 | How it fails > The detector sees a healthy part | "The first kept calling elections, the third kept voting for the leader, and the group accepted no changes" | Leader, election and vote are not taught here or in "Before you read". I do not see why calling elections stops the group accepting changes, nor that the half-working switch in the paragraph above is what caused this partition. | slowing | One sentence saying what an election is here (the machines pick which one takes changes), one saying each election interrupts the current leader, and "the same switch fault" to join the two paragraphs. |
| 2 | Same | "Cloudflare's own word for the fault is Byzantine." | Term never explained; the sentence gives me nothing. | slowing | Define it in a clause (a part that gives different, inconsistent pictures to different observers), or cut the sentence. |
| 3 | A timeout is a guess | "the best available is a detector that is right in the end" | "Right in the end" is asserted. In the end of what? How does it become right? Also "exact only where ... known upper bounds" is stated without the one-line reason. | slowing | Add the reason (if a reply always arrives within X, silence past X can only mean dead) and say what "in the end" means (once the delays stop, it stops making wrong calls; until then it can be wrong either way). |
| 4 | One round trip is eight steps | "Gabrielson's own list has five." and later "four remote calls that can each end five ways ... 200" | The five are never named, so the sentence dangles, and the 10 to 200 arithmetic is not shown. I guessed 10 x 4 x 5. | slowing | Name the five in one line or drop the sentence; show the multiplication in "What it costs". |
| 5 | One round trip is eight steps | "posted, delivered, validated, and applied to the server's state" / heading "each can fail alone" | The heading promises that each step can fail alone, but the text never ties a failed step to what the caller sees. "Posted" and "validated" are not explained. | slowing | One sentence: a failure at steps 1 to 2 means the work was not done, at 5 to 8 means it was, and the caller sees the same silence. That ties it to the first picture. |
| 6 | A network does four things / What follows | "TCP ... hides loss, duplication and reordering inside one connection" then "Any call may arrive twice" | If TCP hides duplication, why can a call arrive twice? I worked out that the duplicate comes from my own retry on a new connection, but the page does not say so. | slowing | State it: TCP removes duplicates within a connection; the retry after a timeout is a new request the network cannot recognise as a repeat. |
| 7 | How it fails, last paragraph | "classed 90% as silent. In 88%, isolating a single machine was enough." | Silent how (no error returned? no alert?). Enough for what? | slowing | "silent: the system gave no error or warning"; "cutting off one machine was enough to cause the failure". |
| 8 | What it costs > Spare parts | "With many calls behind each request, nearly every request crosses every core switch" | The step from "many calls" to "crosses every core switch" is asserted. Also "takeover" is used in the next paragraph before it is explained. | minor | Say that each of the many calls takes some path through the core, so the chance that none touches the bad switch is small. Gloss takeover as "another machine assumes its role". |

Smaller rough edges, not in the eight: the fallacies paragraph is one isolated
sentence that teaches nothing on its own; "Simplex" has no example; "thousands
of them" in "Rough numbers" is not backed by a link count on the page; the 2012
GitHub story ends with machines shutting each other down while "How it shows"
says both accept changes; the 2018 story never says outright that the main
site was alive, which is the point.

## Terms used before explained, or never explained

- Byzantine (never explained; in "How it fails")
- elect a leader, election, voting (never explained; in "How it fails")
- control protocols (never explained)
- takeover (used in "What it costs", shown only by example later)
- distributed system (appears only inside the Lamport quotation; guessable)
- protocol (two-generals passage; guessable)
- "the harshest model", "modelled separately" (which models?)
- posted, validated, applied to state (the eight steps)
- core network switch, backbone, throughput (guessable for this reader)
- database copy (replicas are not taught yet; guessable)
- "Going deeper" only: process, agreeing on a value, unreliable failure detector

Defined well where first used: partial failure, TCP, two-generals problem (name
only; see B1), failure detector, partitioned, heartbeat, grey failure, split brain.

## Self-check answers (written before opening the answers)

1. Worked, failed, unknown. A timeout only stops the wait; no reply fits a lost
   request, a lost reply, a slow server and a dead server, and the work was done
   in some of those and not in others. **Matches.**
2. I do not know whether the card was charged. The design must not treat the
   timeout as a failure; it must say how to resolve it: ask the provider what
   happened, or retry in a way the provider can recognise as the same charge.
   **Matches.**
3. Grey failure: one machine still answered health checks while its request
   handling was stuck, so the checker and the customers saw different things.
   **Matches.**

Note: no question tests the two-generals argument, which is the part I could
not follow and the second learning goal.

## Pictures

- **Four causes, one symptom** (screenshot 02): four caller/server rows with
  "work done / not done" under each and a box saying the caller sees the same
  thing. Fully readable at phone width. The best thing on the page; it is what
  made the short version stick.
- **Partial partition** (screenshot 05): A, B, C; A to C cut, both reach B.
  Readable. The grey line "All three machines are running" is faint but legible.
- **Grey failure** (screenshot 06): one machine, heartbeat thread running to a
  health checker, request handler stuck with no reply to a client. Readable.
  The "request" label sits between the two arrows and I had to look twice to
  see which arrow it belongs to. Minor.

None blank, none clipped.

## Where I would stop

After "What follows for any design". By then I had the four causes, the three
outcomes, the timeout as a guess, partitions and grey failure, and a list I
could apply to a design. That is complete and coherent as far as I can tell,
except for the two-generals passage, which I would have left believing two
incompatible things. "Rough numbers" I would skim: its one lesson (reliable
parts, many of them, fail daily) is clear from the sentence under the table.

## Layers

Everything from the top through "How it fails" is followable except the
blocking passage, with a stumble at the Cloudflare election paragraph. "Going
deeper" lost me at the first item only mildly ("agreeing on a value", and how
this differs from two generals); the payment note there is clear and would help
more if it sat next to the two-generals passage, since it is the practical
answer to "so what do I do?".

## The three changes that would help most

1. Finish the two-generals proof: say why "not needed" contradicts "shortest",
   why "needed and lost" leaves one general marching alone, and state the
   conclusion. Say who the generals are in a remote call.
2. Resolve "escapes by dropping the fixed bound" against the heading and the
   learning goal: say what the escaping protocol achieves and what it does not
   (or cut the sentence), so the reader leaves with one claim.
3. In the Cloudflare case, explain election and leader in a sentence, say why
   repeated elections stopped changes, and define or drop "Byzantine".
