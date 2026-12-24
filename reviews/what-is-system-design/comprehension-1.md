# Comprehension review, round 1: what-is-system-design

**Verdict: PASS.** Blocking confusions: 0. Slowing: 9. Minor: 8.

Read: the page file and phone screenshots 01 to 15 (light). Nothing else.
The page has no "Before you read" section, which is right for step 1, so I
assumed nothing. It has no "How it fails" or "Going deeper" section; I took
"Where it goes wrong" as the last layer that must be followable.

## Short answer restated

System design is deciding what parts a system has, what each does and how
they talk, so that it meets its requirements within limits you cannot change
and without knowing the future. There is no best answer, only trades between
qualities, so a design is the decisions plus their reasons, written down so
others can check them, with the most care spent on what is hard to undo.

This matches the page.

## Blocking confusions

None. I could follow every section through "Where it goes wrong", and I
could act on the six questions.

## Non-blocking: the eight most useful, with a suggested change

Ordered by how much each would help.

| # | Section | Exact words | What I did not understand | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | A worked example, answer 2 | "A lookup should feel immediate. A scan must never be lost." | The example makes the mistake the page names two screens later ("Qualities stay as words. 'Fast' and 'reliable' decide nothing"). "Never" also reads as the 100% target the page said is wrong. As the only model of a "level", it teaches me to write words. | slowing | Give assumed numbers, for example "a lookup answers within 1 second for nearly all requests; a scan the tracker has accepted is not lost", and say step 3 teaches how to pick them. Say in one clause why "not lost" is a durability target and not the 100% reliability target. |
| 2 | Why this matters, both incidents | "AWS calls the added servers the trigger and not the root cause." / "What followed was a matter of design." | The page tells each story but never states the design lesson. For Kinesis I only got it from self-check answer 3 ("a cost per server that grows with the number of servers ... a fixed limit"). For Facebook I had to work out that the rule assumed a failure would be local. | slowing | End each story with one sentence naming the decision: "The decision was one thread per peer: a cost that grows with the fleet, against a fixed limit." and "The rule assumed that losing the data centres meant one site was cut off, never all of them." |
| 3 | The qualities table | "Reliability: It does what it is meant to do, correctly, whenever it is expected to" / "Availability: The share of time it is working and reachable" | I cannot tell these two apart. "Whenever it is expected to" sounds like availability. The paragraph above the table lists three other meanings and leaves me less sure, not more. | slowing | Add one contrasting line under the table: "A service that answers every request with the wrong balance is available and not reliable." Cut the three-meanings paragraph to one sentence saying the sources disagree. |
| 4 | Whole page, phone layout | "What you can do now" box and "Next on the path" | They sit after five phone screens of Sources (shots 10 to 14). I would have stopped at "Read or watch next" and never seen what I learned or the link to step 2. | slowing | Put the "What you can do now" box and the next-step link directly after "Check yourself", before "Read or watch next" and "Sources". |
| 5 | A worked example, answer 6 | "A van without signal sends its scans late. A scanner that gets no reply sends a scan again." | Question 6 asks about failure of a part and about ten times the load. The answer covers neither a part of the tracker failing nor the tenfold load. | slowing | Add one line for each: what happens if the tracker itself is down (scanners hold scans and send later), and what ten times means here (about 1,160 scans and 2,310 lookups a second on average). |
| 6 | The idea, The qualities | "Each is a level you choose, not a maximum." | I see how availability is a level. I do not see how maintainability, operability or security are levels, and "users cannot tell the difference at the extreme" is asserted with no example. | slowing | Give one concrete pair: "A service reachable 99.9% of the time is down about 9 hours a year; the phone network a user reaches it through is down more than that, so a higher target is money the user cannot see." Say that some qualities are harder to put a number on and step 3 covers it. |
| 7 | How to do it, question 4 | "a choice you can put off is worth more the more uncertain things are" | I could not act on it. Put off how, and which choices? The worked example's answer 4 does not use the idea. | slowing | Either drop the sentence, or add what to do: "So for each unknown, ask whether the decision that depends on it can wait until you know." and show it once in the tracker. |
| 8 | Where it goes wrong | "an architect's value is inversely proportional to the number of decisions he or she makes" | On a page that defines a design as a set of decisions, this reads as "decide less", with no explanation. | slowing | Add the reason in a clause ("because the aim is to remove hard-to-undo decisions, as with the schema above"), or cut the sentence; Bezos already carries the point. |

## Other confusions, in page order (not in the top eight)

| Section | Exact words | Problem | Severity |
|---|---|---|---|
| The short version | "buys one quality and pays with another" | "Quality" is not defined until the table, four screens on. Guessable. | minor |
| A sensible rule | "stop announcing themselves to the internet" | The mechanism is not explained: I do not know what announcing is or why stopping it makes a running server unreachable. I accepted it on trust. | slowing |
| A sensible rule | "That normally means one site has a bad connection." | "That" has no clear referent; I re-read to see it means "failing to reach the data centres". | minor |
| A sensible rule | "The author says so" | Which author is not named in the body. | minor |
| There is no agreed definition | "calls it the understanding ..." then "This handbook uses system design for the activity" | The bullets define architecture; the paragraph defines system design. How the two relate arrives only in the last sentence. | minor |
| There is no agreed definition | "A requirement is a fact the finished system must satisfy." | A system satisfying a "fact" reads oddly; "something that must be true of the finished system" would be plainer. | minor |
| How to do it, question 4 | "The Google engineering book says such decisions" | Two Google books are cited on the page, and "such decisions" has no antecedent. | minor |
| The artefact | "the architecture, which is abstract, and its description, which is an artefact" | Got it only from the next two sentences. | minor |
| Where it goes wrong | "Capacity is built before it is needed" against question 6, "the load is ten times larger" | The page asks me to think about tenfold load and warns against building for it, without saying that thinking is not building. | slowing |
| Where it goes wrong | "a diagram of it is several graphs laid over one another" | Unclear until the "You notice it when" sentence. | minor |
| Whole page | Named sources in almost every paragraph | About 15 names in 12 minutes. On a phone the attributions interrupt the argument, most of all in "Why this matters" and "How to do it". | minor |

## Terms used before explained, or never explained

- **quality** (short version; explained in "The qualities")
- **announcing themselves to the internet** (never explained)
- **fleet** (never explained; guessable)
- **capacity** (never explained; guessable)
- **artefact** (never explained; guessable from context)
- **migrate** a schema (never explained; I know it from practice)
- **uptime** (question 2; the table calls it availability)
- **peer** (only in self-check answer 3; the body says "every other server")
- **architecture** is used in the Fowler paragraph a few lines before the page defines its own use. Acceptable.

## Self-check answers

1. *What is a design, and what is the document for?* Mine: the decisions
   about structure with their reasons, to meet requirements within
   constraints, with no best answer; the document lets others check the
   decisions before building and keeps the reasons. **Matches.**
2. *Every decision gets the same two-hour review.* Mine: sort by how hard to
   undo; decide reversible ones fast, keep the slow review for the nearly
   irreversible, such as a format held by customers or devices. **Matches.**
   The answer's "by one or two people" is not in the body.
3. *Small addition of servers takes everything down.* Mine: look at the
   structure, for something each server holds per other server, and a fixed
   limit now crossed; the new servers are the trigger. **Matches.** I could
   answer only because the question mirrors the Kinesis story; the general
   rule is stated in the answer and not in the body (item 2 above).

## Pictures

- **Five stages** (shots 04 to 05): five stacked boxes with arrows down,
  step ranges on the right, "you are here" on the first. Clear and readable
  at phone width. The numbered list below it repeats the picture nearly
  word for word.
- **Parcel tracker** (shot 07): staff scan into the tracker from above,
  customers look up from below, with daily volumes. Clear and readable. It
  helped: I had the two flows in mind before the numbers.
- Neither picture is blank or clipped. The qualities table fits. The
  Sources table is cramped at three columns and breaks words mid-word
  ("commentar y", "characteristi cs", "developmen t").

## Where I would have stopped

At the end of "Check yourself" (shot 10). What I had by then was complete
for the page's three promises, and true as far as I can tell. I would have
skimmed "Read or watch next", given up in the Sources table, and missed the
"What you can do now" box and the step 2 link (item 4).

## Layers

Everything from the top through "Where it goes wrong" can be followed.
"The idea" is the slowest layer: its first and third subsections spend
their length on how sources disagree before saying what the handbook means.
"How to do it" and the worked example are the strongest part. There is no
"Going deeper" section.

## The three changes that would help most

1. Give the worked example's quality targets as numbers, and answer both
   halves of question 6 (item 1 and item 5).
2. State the design lesson of each incident in the body, in one sentence
   each (item 2).
3. Move "What you can do now" and the next-step link above "Read or watch
   next" and "Sources" (item 4).
