# Comprehension review, round 2: unreliable-networks

**Verdict: PASS.** Blocking confusions: 0. Non-blocking: 6 (4 slowing, 2 minor).

Read: the page file and phone screenshots 01 to 16 (17 does not exist). Nothing else.

## Short answer, restated without looking

When one machine calls another and hears nothing, it cannot tell whether the
request was lost, the reply was lost, the other machine is slow or it is dead,
so "I do not know if it happened" is a third normal outcome next to worked and
failed. A time limit only ends the wait, so the design has to say what it does
on "unknown", and any verdict that a machine is dead may be wrong.

This matches the page.

## The two-generals argument, restated

I could follow it and restate it.

Assume some fixed plan of messages guarantees that both generals march, even
though any runner may be lost. Among all such plans pick the one with the
fewest messages, and lose its final message. Either both still march, in which
case that message was never needed and dropping it gives a shorter working
plan, which cannot be, because we picked the shortest. Or someone does not
march: the general who was waiting for that message stays put, while the one
who sent it sees exactly what he would have seen had it arrived, so he marches,
alone, and the plan has failed. Both branches contradict "this is a working
plan of minimum length", so no working plan exists at any length.

Two places cost me a re-read; both are in the table below (rows 1 and 2).
Neither stopped me.

## Blocking confusions

None, from the top through "How it fails".

## Non-blocking confusions (six, in page order)

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | A network does four things to a message | "Delay is a separate assumption, and under the harshest one a message may take any length of time." | "A separate assumption" of what, by whom? I guessed: the model treats how long a message may take as its own setting, and the worst setting is "no limit". The heading promises four things and the sentence gives three plus this. | slowing |
| 2 | More messages do not buy certainty, steps 1 to 4 | "after which both are sure to march"; "If not, a general who needed that message stays put. Its sender cannot know it was lost, so he marches alone." | What "works" means is never said outright: I had to infer it means both march whichever runners are lost. Without that, step 2 ("Lose its last runner") reads like cheating. In step 4, "so he marches alone" skips the reason: he marches because what he sees is identical to the run where the message arrived, and in that run he marches. I got there on the second read. | slowing |
| 3 | Same section, last paragraph | "'both march' is both knowing the work was done ... So no number of acknowledgements makes both sides certain." | Taken literally this looks false. If the reply arrives, the caller knows the work was done, and the server knows it did it: both know. What stays uncertain is something else (the server does not know the caller heard; no plan guarantees certainty in every run). The page does not say which, so the bridge from the puzzle to a real call is the weakest step of the argument. I kept the right takeaway only because of the opening line "An acknowledgement is a message and can be lost too." | slowing |
| 4 | A timeout is a guess, not a detection | "What does exist is one that is right in the end." | Asserted, not explained. Right about what, and by when? How does a detector that just called a live machine dead become right? I can accept "it may be wrong for a while", but not picture the mechanism. | minor |
| 5 | How it fails, GitHub 2018 | "The program that picks which database copy takes changes runs as several copies itself. Those outside the main site lost contact with it, formed a majority, and moved that role to database copies on the other coast." | Followable, but dense. "It" (the main site? the program?) needed a re-read. "Formed a majority" is used as if I know why a majority is allowed to decide; nothing on the page says so. "The other coast" assumes I know the geography. The outcome (each side held changes the other lacked) is clear. | minor |
| 6 | How it fails, Cloudflare | "The first kept calling elections and the third kept voting for the existing leader. The report says the group became read-only until the switch recovered." | Leader and election are defined, and the who-reaches-whom matches the earlier picture. But why repeated elections that the old leader keeps winning make the group read-only is not explained; "the report says" marks it as taken on trust. Also the switch half-worked for six minutes and the effects lasted 6 hours 33 minutes, with no word on why. I understood what happened, not why. | slowing |

## Terms used before explained, or never explained

- "post failed" (Gabrielson's five outcomes): never explained; nor are the other four. "five ways" is then relied on in "What it costs".
- "formed a majority" (GitHub 2018): never explained.
- "control protocols" (Cloudflare): never explained; guessable as "the part that says I am up".
- "backbone", "edges" (Rough numbers): backbone not explained; "which the paper calls edges" adds a term I do not need.
- "Volumes" (AWS): not explained; guessed as storage disks offered to customers.
- "core network switch" and "nearly every request crosses every core switch" (What it costs): the step from "many calls behind each request" to "crosses every core switch" is left to the reader.
- "simplex": defined where used. "TCP", "throughput", "packet": I knew these.
- Terms defined well at first use: partial failure, two-generals problem, protocol, failure detector, partitioned, heartbeat, grey failure, takeover, split brain, leader, election.

## Check yourself: my answers before opening

1. Worked, failed, unknown. A timeout only stops the waiting; the silence it ends fits a lost request, a lost reply, a slow server and a dead one, and in some of those the work was done. **Matches.**
2. I do not know whether the card was charged. The design must not treat it as a failure; it must say what happens on "unknown": ask the provider for the status, or retry in a way the provider can spot as a repeat so the card is not charged twice. **Matches.** (The "ask afterwards" half I had only from "Going deeper"; the main text only says "ask again".)
3. Grey failure: one machine of about three kept passing its health check while its request handling was stuck, so the checker saw healthy and users saw hangs. **Matches.**

## Pictures

- **Four causes, one symptom** (screenshot 02): four caller/server rows, each with a note on whether the work was done, and a box saying the caller sees the same in all four. Fully readable at phone width; the legend line helps. The best picture on the page.
- **Partial partition** (screenshot 05): A, B, C in a triangle, A–C cut, the other two links working; the four lines below say what each believes. Readable, clear.
- **Grey failure** (screenshot 06): one machine with a running heartbeat sender and a stuck request handler; health checker sees healthy, client sees dead. Readable. The "request" label sits midway between the heartbeat arrow and the request arrow and took a second to attach to the right one.

No picture was blank or unreadable.

## Where I would have stopped

At the end of "What follows for any design". By then I had the four causes,
the three outcomes, why acknowledgements do not close the gap, why a timeout
is a guess, partitions and grey failure, and four rules to apply. That is
complete and, as far as I can tell from the page, true. I read on to "How it
fails" because the costs section promised incidents; "Rough numbers" I would
skim on a phone (its opening paragraph is mostly about what was not read).

## Layers

Everything down to and including "How it fails" could be followed. "Going
deeper": the FLP paragraph loses me at "deterministic protocol for agreeing on
a value"; I take away only "even with perfect delivery, agreement cannot be
guaranteed to finish if one process may die", which is enough for that layer.
"A payment is not two generals" is clear and useful; it would have helped with
row 3 above if it sat nearer the argument.

## The three changes that would help most

1. Fix the bridge from the puzzle to a remote call (row 3): say exactly what stays uncertain and for whom, since a delivered reply does make both sides know the work was done.
2. State what "works" means before the proof, and give the reason the sender marches in step 4 (row 2).
3. In the Cloudflare account, say in one clause why the repeated elections left the group read-only, or say plainly that the page does not explain it (row 6).
