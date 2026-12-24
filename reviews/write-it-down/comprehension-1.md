# Comprehension review: write-it-down, round 1

**Verdict: PASS.** Blocking confusions: 0. Slowing: 9. Minor: 8.

Read: the page source and all 17 phone screenshots (01 to 17, light). Nothing else.

From this page alone I could write a design document and a decision record
for a system of my own, and run the review. The eight-part table and the two
worked files are enough to copy from. What slowed me was almost all in the
worked example: numbers and fragments that depend on step 6 and are not
explained here.

## Short answer restated

Before building, write a short design document for review: the problem, goals
and numbers, the design, the rejected alternatives, risks, open questions and
rollout. Then keep one small numbered record per decision next to the code,
and when a decision changes, write a new record and mark the old one
superseded instead of editing it.

This matches the page.

## Blocking confusions

None.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short version | "its context, the decision, its status and its consequences" | Four parts here, "five parts" in the heading later, six in the worked record, and five different ones in "What you can do now" (which includes options and drops the title). I did not know which list to hold on to. | minor |
| 2 | Why this matters | "three things go wrong" followed by the third heading, "It is not free" | The first two headings are things that go wrong when a design stays in a notebook. The third is a cost of writing it down, the opposite. I looked for a third failure and did not find one. | slowing |
| 3 | Why this matters, It is not free | "His test is whether the solution is ambiguous, since the problem or the solution is complex." | Read three times. "Since" reads as if the page asserts that the problem is complex. I only understood the test at step 1 of "How to do it" ("If only one solution is sensible, write the code"). | slowing |
| 4 | The idea, A decision record is a log entry | "describing a set of forces" | "Forces" is not explained here or in the five parts ("the forces in play"). I guessed: the pressures and constraints pushing on the decision. | minor |
| 5 | The idea, after the first picture | "That last step is ours." | Unclear which sentence is "that last step". I guessed the one about an edited record. | minor |
| 6 | The idea, Records live with the code | Whole subsection | It tells me where records go. It never tells me where the design document itself is kept: repository, wiki or shared editor. Later "not to merge a document nobody else has read" and "Merged unread" assume the document is merged into a repository, which the page never said. | slowing |
| 7 | How to do it, steps 4 and 5 | "without their yes, the work does not start" and then "Its aim is rough consensus, not unanimity" | Who decides: the named approver, or the room by rough consensus? The two steps read as two different rules. The worked example uses one approver and does not mention consensus. | slowing |
| 8 | How to do it, step 5 | "Meet only to decide" | The meeting described is 50 minutes of discussion out of 60. The heading and the body disagree. | minor |
| 9 | How to do it, steps 6 and 7, and the second picture | "rejected, with the reason recorded"; status "proposed, accepted or superseded" | Where is a rejection's reason recorded: in the design document, or as a record? Step 7 and the picture write records only after acceptance, yet a record has a "proposed" status, so records apparently exist before the decision. I could not tell whether the review is of the document or of the records. | slowing |
| 10 | How to do it, step 7 | "Record each accepted decision." | No test for what counts as one decision worth a record. The example document rejects three alternatives, yet "Step 6 made two decisions". Faced with my own document I would not know whether I had two records to write or seven. | slowing |
| 11 | Worked example, outline, part 3 | "Part 3 lets a reviewer redo the arithmetic." | I tried. 1 million parcels a day does not give 116 scans a second without the scans per parcel, and nothing gives 231 lookups a second. Part 5's "the disk lasts 5.5 years" needs a disk size that is nowhere in the document. The claim is not true of the outline as shown. | slowing |
| 12 | Worked example, outline, parts 4 and 5 | "A standby stores each scan before the tracker replies"; "A nightly backup alone: a day is 10,000,000 scans."; "Splitting the data: the disk lasts 5.5 years." | "Standby" is not explained on this page, nor how it differs from the "copies". The two alternatives are fragments with the reasoning left out. I worked out that the backup one means "up to a day of scans could be lost" and the split one means "one disk is big enough for years, so there is no need". As a model of an alternatives section, which the page calls one of the most important, it shows me the wrong habit. | slowing |
| 13 | Worked example, outline, part 8 | "The tracking number format cannot." | First mention of a tracking number format. I took it to mean "cannot be undone", but it comes from nowhere. | minor |
| 14 | Worked example, outline, part 4 | "(Picture: step 8.)" | A note to the handbook reader sits inside what is presented as the example document. | minor |
| 15 | Worked example, record, Consequences; then "Replacing it later" | "each copy 2,315"; "Each of two copies carries 2,315 at the peak" | The record says "Lookups go to the copies. Scans go to the first machine." Lookups are 2,310, so I expected 1,155 for each of two copies. 2,315 looked like a mistake. Only the later sum, "1,160 + 2,310 ÷ 3", showed me that each copy also carries all 1,160 scans. The page never says so, nor why. This is the number the whole supersede example turns on. | slowing, the worst on the page |
| 16 | Worked example, One decision record | "The file name follows a pattern Fowler describes." | The pattern is not stated. I inferred a zero-padded number, then a short name. | minor |
| 17 | Throughout | "Use Ubl's test", "Cantrill says", "Nygard asks for all of them" | On a phone, with breaks, I had lost who Ubl was by "How to do it". About twenty people and organisations are named; the three that matter recur by surname only, many screens after their introduction. | minor |

Nothing after "A worked example" lost me. "Where it goes wrong" is clear, and
each "you notice it when" line is something I could act on. One exception:
"An accepted record edited in place. You notice it when the log shows no
superseded records after a year of change" is a weak signal, since a team
might simply have reversed nothing. Check-yourself question 3 gives a better
one, the file history.

## Terms used before or without explanation

- **forces** (in "a set of forces", "the forces in play"): never explained.
- **standby**: used in the worked example; not explained on this page.
- **copies** (of the database) and why a copy "runs a little behind": carried from step 6; usable here, but the load a copy carries is not explained (row 15).
- **architecture**: used in "architecture decision record" and "describing architecture" without a gloss on this page. I assume step 1 covered it; the page does not say so.
- **work items**: I guessed tickets in an issue tracker.
- **rough consensus**: contrasted with unanimity, not otherwise explained.
- **merge** (of a document): assumes the document is in a repository (row 6).
- **load test**: fine for me as an engineer; noted only for completeness.
- **RFC, RFD**: appear only in titles under "Read or watch next" and "Sources". Not a problem.

## Check yourself

1. My answer: a design document, written before building and edited until the system ships, after which changes go into new linked documents; and decision records, one per decision, kept with the code, never edited once accepted, only marked superseded by a newer record. **Matched.** The page's answer lists four record parts, without title or options (see row 1).
2. My answer: apply the ambiguity test. One field has one sensible solution, so write the code; no document. **Matched in the main.** The page's answer adds that a real decision hidden in the change, such as a format other systems depend on, deserves a one-page record. I did not think of that, because the page had not said until this answer that a record can be written without a design document.
3. My answer: someone edited an accepted record in place, so the original reasoning and the reason for the change are lost. They should have written a new record with the new context and marked record 4 superseded. **Matched.**

## Pictures

- **Two artefacts** (design document above three records). Shows one design document, edited until the system ships, feeding by review into a stack of records kept with the code, with record 3 replacing record 1, drawn dashed. Fully readable at phone width; all labels legible; the blue arrow from record 3 back to record 1 is clear. It did its job: I understood "the log only grows" from the picture before the caption.
- **Review flow.** Shows name who decides, collect comments, meet, then three outcomes, with "needs rework" looping back to comments. Readable at phone width; the loop arrow is clear. It inherits row 9: "Rejected: record the reason" does not say where.
- The eight-part table fits the phone width in three columns without sideways scrolling. The third column, "Where it comes from", takes a third of the width and is of no use when writing a document; it made each row tall.
- Both code blocks fit the phone width without wrapping or sideways scrolling.
- No picture was blank or unreadable.

## Where I would stop

After "Replacing it later". By then I had the parts, a filled-in example of
each file, the review and the supersede rule: complete for the purpose, and
true as far as I can tell apart from the unexplained 2,315. I would skim
"Where it goes wrong" as a checklist later, when writing a real document. I
would not read "Sources" on a phone; it is about six screens, which is fine
since it sits at the end.

A small jolt at the very end: "Next on the path · step 21", straight after
step 7, when the page twice promised step 8. The grey note below explains it,
but the big box points somewhere I am not ready for.

## Layers

The page has no "Going deeper". I could follow every section from the top
through "Where it goes wrong".

## The most useful non-blocking changes (eight, most useful first)

1. **Explain 2,315 where it first appears** (row 15). In the record's Consequences, say that each copy must also apply every scan to stay current, so it carries 1,160 scans plus half of 2,310 lookups. Without that the record contradicts its own Decision section.
2. **Write the alternatives in part 5 of the outline as full sentences with the reason for rejection** (row 12). For example: "A nightly backup alone: a failure could lose up to a day of scans, about 10,000,000." Add a half-line saying what the standby is and how it differs from the copies.
3. **Make "redo the arithmetic" true or drop the claim** (row 11). Add the missing inputs to parts 1 and 3 of the outline: scans per parcel, lookups per parcel, the disk size. Or say the outline omits them.
4. **Say what counts as a decision that gets a record** (row 10). One sentence in step 7, such as a rule of thumb, and say why the example yields two records and not one per rejected alternative.
5. **Say where a rejection or rework outcome is written, and what "proposed" is for** (row 9). Either records exist before the review, with status proposed, or they are written after it. Pick one and make step 6, step 7 and the picture agree.
6. **Reconcile approver and rough consensus** (row 7). One sentence: for example, the room aims at rough consensus and the named approver gives the answer.
7. **Say where the design document itself is kept** (row 6), or say plainly that it does not matter, before using "merge".
8. **Fix the "three things go wrong" lead-in and the sentence giving the test** (rows 2 and 3). Say "two things go wrong, and writing has a cost"; reword the test so it reads as a question: is there more than one sensible solution? Then call it "the ambiguity test" where it recurs, so it does not depend on remembering a surname (row 17).

Left out as lower value: the four, five and six record parts (row 1), "forces" (row 4), the file-name pattern (row 16), the tracking number format (row 13), the placeholder inside the example (row 14), the "step 21" box.

## The three changes that would help most

1. Explain why each copy carries 2,315 requests a second (scans plus its share of lookups) in the worked record.
2. Rewrite the outline's alternatives as full sentences with their reasons, gloss "standby", and give the inputs a reviewer needs to redo the arithmetic.
3. State what counts as a decision worth a record, and where a rejected or reworked outcome is written, so that steps 6 and 7, the status list and the review picture agree.
