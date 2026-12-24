# Fact check 2: what-is-system-design

Page: `content/foundations/what-is-system-design.md`. Date: 2026-12-24.

**Verdict: PASS.**

No claim is `not supported`. Nothing unverifiable is left unlabelled. The
ledger is honest. Two small wording fixes remain, both in the ledger; neither
blocks.

Scope: round 2 is narrow by instruction. It covers the two claims that failed
or could not be verified in round 1, the 12 wording fixes, and every statement
of fact that is new in `changes-after-round-1.diff`. Text that did not change
was not checked again; round 1 stands for it.

| Verdict | Count |
|---|---|
| supported | 21 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 9 |
| removed from the page (round 1 claim 65) | 1 |
| Total checked this round | 33 |

## How the check was done

Eleven of the 16 sources were downloaded again with a plain request and read
as extracted text (`pdftotext`, `w3m`): Meta, the Kinesis summary, Fowler,
Lampson, Hamilton, *Software Engineering at Google* chapter 1, Hohpe's InfoQ
page, Ubl, Bezos, Nygard and the AWS Definitions page. All answered 200 with
no redirect and no refusal. The other five back only unchanged text and were
not opened. No video or audio was played. Arithmetic was redone. The research
notes were not used as evidence.

## The remaining fixes

1. **Ledger, Fowler row (R16).** "removing irreversibility as the architect's
   task" overstates. Fowler: "one of an architect's most important tasks is to
   remove architecture by finding ways to eliminate irreversibility in
   software designs". Replace with: "removing irreversibility as one of an
   architect's most important tasks".
2. **Ledger, own-reasoning bullet (R11).** "So are the advice to ask whether a
   decision can wait, which applies Hohpe's point." is ungrammatical and reads
   as if the advice came from Fowler's example. Replace with: "The advice to
   ask whether a decision can wait is ours too; it applies Hohpe's point."

## A. The two round 1 blockers

| # | Round 1 claim | Now on the page | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| R1 | 17, not supported: "the code did what it was written to do" | Line 70: "In both accounts the part that made the failure large worked as designed." | own inference, labelled | Meta, read again: "To ensure reliable operation, our DNS servers disable those BGP advertisements if they themselves can not speak to our data centers"; then "making these locations declare themselves unhealthy and withdraw those BGP advertisements. The end result was that our DNS servers became unreachable even though they were still operational". The withdrawal is the designed behaviour, and the post calls it the "second issue that made things worse". The audit-tool bug ("a bug in that audit tool prevented it from properly stopping the command") is stated on the page at lines 56 to 57 and no longer contradicted. Kinesis, read again: "each front-end server creates operating system threads for each of the other servers in the front-end fleet"; the new capacity "caused all of the servers in the fleet to exceed the maximum number of threads". The ledger bullet says the conclusion is ours and names the audit-tool bug | None |
| R2 | 65, could not verify: later pages design, write down and draw this tracker | Sentence removed. Line 272 now ends "None of these needed a technology." | removed | Diff confirms. The unchanged lines 218 to 219 say only what steps 6, 7 and 8 teach, which round 1 checked against the topic map | None |

## B. The 12 wording fixes

All 12 were applied as round 1 worded them. Each was read against the source
again where the source was downloaded.

| # | Round 1 claim | Now on the page | Verdict | Source and passage |
|---|---|---|---|---|
| R3 | 2 | Line 26: "Most choices buy one quality and pay with another" | supported | As round 1 worded it |
| R4 | 14 | Line 62: "That is taken as a sign of an unhealthy connection." | supported | Meta: "since this is an indication of an unhealthy network connection" |
| R5 | 18 | Lines 71 to 73: Hamilton "wrote: 'We have long believed that 80% of operations issues originate in design and development.'" | supported | Hamilton, opening of "Overall Application Design", word for word. The source sentence runs on (", so this section ..."); the quotation stops at a clause end and changes no meaning |
| R6 | 23 | Lines 90 to 91: "Fowler adds: because people see them as hard to change." | supported | Fowler: "The answer, of course, is because they perceive those things as hard to change." |
| R7 | 31 | Lines 118 to 119: "AWS means doing the intended job correctly whenever expected, and lists availability separately." | supported | AWS Definitions: "perform its intended function correctly and consistently when it's expected to"; "Availability" is a separate entry |
| R8 | 47 | Line 171: "Step 2 covers limits too." | supported | As round 1 worded it |
| R9 | 51 | Lines 185 to 186: "The first of three tenets Hamilton credits to Bill Hoffman is to expect failures." | supported | Hamilton: "Bill Hoffman [6] contributed ... a set of three simple tenets"; "1. Expect failures." |
| R10 | 59 | Lines 213 to 214: "one of the hardest things to keep" | supported | Nygard: "One of the hardest things to track during the life of a project is the motivation behind certain decisions." |
| R12 | 66 | Lines 280 to 282: "tend to apply the heavy process" | supported | Bezos: "there seems to be a tendency to use the heavy-weight Type 1 decision-making process on most decisions ... The end result of this is slowness" |
| R13 | 67 | Lines 282 to 283: the rule of thumb, in quotation marks | supported | Fowler: "an architect's value is inversely proportional to the number of decisions he or she makes", word for word |
| R14 | 68 | Lines 285 to 287: "no trade-offs or alternatives ... writing the code would probably have been better" | supported | Ubl: "design docs that are really implementation manuals"; "without going into trade-offs, alternatives ..."; "probably have been a better idea to write the actual program right away" |
| R15 | 72 | Line 315: "one person or a small group" | supported | Bezos: "high judgment individuals or small groups" |

The optional fix to round 1 claim 3 ("Code often tells you") was also applied.

## C. Statements new in the diff

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| R17 | "The decision was a thread for every other server: a cost that grows with the fleet, against a fixed limit." | Lines 50 to 51 | own inference, labelled | Ledger bullet "The one-sentence lesson after each incident". It rests on Kinesis: threads per server "directly proportional to the number of servers in the fleet"; "maximum number of threads allowed by an operating system configuration". Holds | None |
| R18 | The name servers announce their own addresses to the internet, which is how traffic finds them | Lines 59 to 60 | supported | Meta: name servers "occupy well known IP addresses themselves, which in turn are advertised to the rest of the internet via ... BGP"; with the advertisements withdrawn it was "impossible for the rest of the internet to find our servers" | None |
| R19 | "As we read it, the rule suited one site being cut off, not all of them." | Lines 63 to 64 | own inference, labelled | Labelled in the sentence ("As we read it") and in the ledger, which says "Meta says only that the rule responds to a sign of an unhealthy connection". That is exactly what the post says. Holds | None |
| R20 | "Repair was slow too, since the data centres had been made hard to get into, for security." | Lines 66 to 67 | supported | Meta: "this took time, because these facilities are designed with high levels of physical and system security in mind. They're hard to get into" | None |
| R21 | Hamilton "in a 2007 paper"; "That is a belief, not a measurement." | Lines 71 to 73 | supported | LISA '07 paper; the sentence is "We have long believed", with no data given | None |
| R22 | Fowler reports that "architecture" is an overloaded word (the reviewers clause was cut) | Lines 79 to 80 | supported | Fowler: "terribly overloaded words" | None |
| R23 | Johnson, paraphrased: the understanding a system's expert developers share: "the important stuff, whatever that turns out to be" | Lines 86 to 88 | supported | Fowler, quoting Johnson: "the expert developers working on that project have a shared understanding of the system design. This shared understanding is called 'architecture.'"; "Architecture is about the important stuff. Whatever that is." A fair paraphrase; no quotation marks are needed for three shared words | None |
| R24 | Lampson, paraphrased: a system probably has no best design, in whole or in any major part; avoiding a terrible one matters more | Lines 102 to 104 | supported | Lampson, section 1: "There probably isn't a 'best' way to build the system, or even any major part of it; much more important is to avoid choosing a terrible way". "Probably" is kept. Fair paraphrase | None |
| R25 | "A service that answers every request with the wrong balance is available and not reliable." | Lines 137 to 138 | own inference, labelled | Ledger: "the wrong-balance example under it". Follows from the page's own table rows for reliability and availability. Holds | None |
| R26 | "This order is ours", and the one-paragraph account of the five stages | Lines 146, 152 to 155 | own inference, labelled | Labelled on the page and in the ledger. The stage names and order match the alt text and round 1 claim 45 | None |
| R27 | *Software Engineering at Google* "says engineering decisions are often based on imprecise estimates of time and growth" | Lines 172 to 175 | supported | Ch. 1: "as software engineers, we are asked to make more complex decisions with higher-stakes outcomes, often based on imprecise estimates of time and growth". The page title is "Software Engineering at Google" | None |
| R11 | "So for each unknown, ask whether the decision that depends on it can wait." | Lines 177 to 178 | own inference, labelled | Applies Hohpe, transcript: "if you can defer a decision, that has value"; "The more uncertainty there is ... the more valuable these options become". Holds. The ledger sentence that labels it is garbled | Ledger wording, fix 2 above |
| R28 | Two assumed targets: a lookup answers within 1 second for 99% of requests; an accepted scan is not lost | Lines 237 to 240 | own inference, labelled | Labelled three times: "Assume two targets", "Every figure here is our assumption" (line 224), and the ledger ("every figure, target, limit"). "Durability of stored data, not a promise that the service never fails" agrees with the table's durability and availability rows | None |
| R29 | The choice of machines can wait for the peak number; the tracking number format cannot | Lines 245 to 246 | own inference, labelled | Part of the assumed example. Consistent with item 5 of the example | None |
| R30 | If the tracker is down, scanners must keep their scans and send them later | Lines 250 to 252 | own inference, labelled | A design consequence inside the assumed example; follows from the "not lost" target | None |
| R31 | "116 × 10 = 1,160 scans and 231 × 10 = 2,310 lookups a second on average" | Lines 252 to 254 | supported | Redone: 116 × 10 = 1,160; 231 × 10 = 2,310. Both correct as written, and "on average" is stated. Note only: from the unrounded daily figures the results are 1,157 and 2,315 (100,000,000 ÷ 86,400 and 200,000,000 ÷ 86,400). The difference is under half a percent and the page shows its working, so no change is needed | None |
| R16 | "The aim is to leave fewer decisions hard to undo, as with the schema above." Ledger: "removing irreversibility as the architect's task" | Line 283 to 284; ledger, Fowler row | supported with a wording fix | Fowler: "one of an architect's most important tasks is to remove architecture by finding ways to eliminate irreversibility in software designs". The page sentence is fair. The ledger turns "one of ... most important tasks" into "the ... task" | Ledger wording, fix 1 above |
| R32 | `minutes: 13` | Front matter | supported | `docs/writing-standard.md`: prose above Sources, without alt text and link addresses, divided by 200 and rounded. My count is about 2,630 words, which gives 13.15 | None |
| R33 | Self-check 1 and 2, as reworded | Lines 303 to 307, 314 to 317 | supported | No new fact. Self-check 2 now matches Bezos (see R15) | None |

Count note: R11 and R16 are the two rows marked "supported with a wording
fix" in the summary table. R11's page sentence is own inference that holds;
the fix is to the ledger line that labels it.

## Ledger findings

- **Round 1 ledger fixes applied**: the own-reasoning line that mirrored claim
  17, with the audit-tool sentence added; the Hamilton row ("quoted", and the
  tenets credited to Bill Hoffman); the Hohpe row; the Ubl row (2020, which the
  page confirms: "Published 06 Jul 2020").
- **Hohpe row.** The text "confirmed by the fact checker" is true and I
  confirm it again: the InfoQ page shows "Aug 15, 2024" under "Recorded at"
  and the topic "QCon London 2024". Note that the date sits on the page beside
  the recording block and may be the publication date of the page, not the day
  of the talk. The ledger's wording ("InfoQ page tagged QCon London 2024,
  dated 15 August 2024") describes the page and not the talk, so it is
  accurate as written.
- **Rows narrowed to match the page.** The Lampson row no longer says "with
  the quotation"; the *Software Engineering at Google* row no longer lists
  "time, scale and trade-offs". Both match what the page now uses. The Fowler
  row still opens with "'Architecture' as an overloaded word", which the page
  still uses.
- **New own-reasoning bullets** cover every new unsourced statement: the two
  incident lessons, the wrong-balance example, the advice to wait, and
  "target" in the parcel tracker line.
- **Access levels** did not change in the diff and still match round 1's
  finding. Nothing rests on `model memory` or `secondary summary`. No talk is
  implied to have been watched.
- Two wording fixes, given above under "The remaining fixes".

## Honesty rules

- **Quotations.** The page now has two marked quotations of a sentence or
  less (Hamilton, Fowler's rule of thumb), both word for word. The Lampson and
  Johnson quotations became paraphrases that keep the meaning and the hedge.
- **Assumed numbers are labelled as assumed**: the two new targets and the
  tenfold figures sit under "Every figure here is our assumption", and the
  targets carry their own "Assume".
- **No invented numbers, no copied figures.** The only new numbers are the
  assumed targets and the tenfold arithmetic.
- **Incidents remain first-party.**

## Link findings

- The 11 external links fetched this round answered 200 at the address given,
  with no redirect. The diff added and removed no link. Internal links were
  not changed by the diff.

## What I could not check, and why

- **Typography of Fowler's column.** In extracted text the boundary of
  Johnson's quoted message cannot be seen. Round 1 placed "Architecture is
  about the important stuff. Whatever that is." inside it, and the column's
  next section ("So if architecture is the important stuff") and its later
  "Remember Johnson's secondary definition" agree. The page attributes the
  idea to Johnson through Fowler, which holds either way.
- **The five sources not opened this round** (both ISO pages, Matsudaira, the
  SRE chapter, Brooks). They back only unchanged text.
- **The Hohpe talk as spoken.** Transcript text only; not watched.
