# Fact check, round 2: service-boundaries

**Verdict: PASS**

Checked on 2026-12-26. Scope: round 1's failures and wording fixes, and claims
added or changed since. All 19 external links returned 200; the internal links
checked exist. All three source-access problems are fixed: the Evans and Parnas
rows and their examples are gone, and Helland now points to the conference's
copy, whose entity and messaging passages I reread.

Counts (24 claims): supported 9, supported with a wording fix 6, own inference 9,
not supported 0, could not verify 0.

## Fixes worth making (none blocks)

1. "Richardson adds, in a podcast, that services should not share database
   tables." In the podcast the host says databases are not shared and Richardson
   answers "Yes". His talk states it outright: "services must not share tables".
   Say "in the same talk" or "in his 2021 talk", and move "Do not share tables"
   to the talk's ledger row (drop the podcast row if nothing else uses it).
2. four-tests.svg and its `desc` still say a line is drawn only if it passes all
   four, but the table says to keep the line when only test 4 fails. Change the
   test 4 box to "Keep it; cut the big side", and match `desc` and the alt text.
3. "One service may hold many." follows "It says", so it reads as Microsoft.
   It is Newman's point: "Sam Newman notes that one service may hold many."
4. Add to "Our own reasoning": the security, load and crash-isolation exception,
   and "Following Microsoft works only if the organisation can change".
5. "gives the underlying test ... credits to David Parnas": Richardson offers it
   as Parnas's advice, not as the underlying test. Say "gives a useful test".

## Claims

S = supported, W = supported with a wording fix, OI = own inference.

| # | Claim (short) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | Hide a likely-to-change decision, Richardson crediting Parnas | W | Talk, iceberg section: list "important and/or unstable design decisions", then encapsulate them | Fix 5 |
| 2 | Capabilities tend to be fairly stable | S | Richardson pattern: "relatively stable" | None |
| 3 | Entity services: most features need several; a request depends on several | S | Nygard: "Most features ... require more than one"; four of five activated | None |
| 4 | Airbnb: quick split, four types, mixing under delivery pressure, loops, duplication, several teams | S | Tai transcript, service types and retrospective | None |
| 5 | Airbnb was then grouping services into blocks | S | Same: "what we're working on now" | None |
| 6 | Aggregate; no smaller than it, no larger than a context | S | Microsoft tactical DDD, opening and "Aggregates" | None |
| 7 | One service may hold many aggregates | W | Newman podcast; not stated by the Microsoft passage it follows | Fix 3 |
| 8 | Helland: entity, messages may repeat, receiver copes | S | CIDR copy, serializability scopes and at-least-once passages | None |
| 9 | Richardson, in a podcast: do not share tables | W | Explicit in the talk; only assented to in the podcast | Fix 1 |
| 10 | Conway and Microsoft: "works only if the organisation can change" | W | Conway: a not fully flexible organisation stamps out its image. The first half is our judgement | Fix 4 |
| 11 | "We suggest" module first, then move | OI | Labelled and listed | None |
| 12 | Module exception in test 1 | OI | Listed | None |
| 13 | Count features or tickets, not commits | OI | Reasoning holds; CodeScene also groups by ticket ID | None |
| 14 | A handful of changes settles nothing | OI | Covered by the test 2 entry | None |
| 15 | Security, load, isolation lines judged elsewhere | W | Our reasoning; not listed. Linked page exists | Fix 4 |
| 16 | Short answer, summary, test 4 text and result table | OI | Consistent with each other; listed | None |
| 17 | four-tests.svg, desc, alt | W | Side boxes match the text; test 4 does not match the table | Fix 2 |
| 18 | Longer chains fail more; modules do not multiply | OI | Follows the stated assumptions; listed | None |
| 19 | Self-check 2, second branch | OI | Follows test 1 | None |
| 20 | Billing changed less often (3 of 20); booking/pricing order | OI | Arithmetic and order match the tests | None |
| 21 | 6 to 10 people, Richardson's catalogue | S | Pattern, Forces | None |
| 22 | Airbnb talk title in the ledger | S | Matches the page | None |
| 23 | Ledger: Helland and tactical DDD rows; Evans and Parnas removed | S | Matches the research log | None |
| 24 | More real crossings mean more waiting | OI | Listed | None |

## Ledger findings

Honest. Access levels match the research log. I reread the tactical DDD opening
and aggregates and Helland's passages, so those levels stand. No video is implied
to have been watched. Gaps are fixes 1 and 4.

## Not checked

Claims that round 1 passed and that have not changed were not reassessed.
Evans and Parnas were not opened; nothing on the page rests on either directly.
