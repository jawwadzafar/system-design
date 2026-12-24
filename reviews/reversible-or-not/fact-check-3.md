# Fact check: reversible-or-not, round 3

**Verdict: PASS**

All three round 2 fixes were applied as worded. No claim is `not supported`,
nothing unverifiable is left unlabelled, and the ledger agrees with the page.

Checked on 2026-12-24. Scope: only the lines changed by
`reviews/reversible-or-not/changes-after-round-2.diff`. Nothing else was
checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 4 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 1 |
| Total | 5 |

## How the source was opened

Stripe's "Online migrations at scale" was downloaded again on 2026-12-24
with an ordinary request. It answered HTTP 200 after a redirect to a
regional path of the same site. Nothing refused a request.

## Claims

Numbers in brackets are the round 2 row numbers.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | [26] "The records already stored must be copied across too; Stripe calls that step a backfill." | Build a way back | supported | Stripe, part 1: "We'll then backfill missing data to the new store so the two stores hold identical information." And: "We need to backfill existing subscriptions to the new Subscriptions table." The word and the step are Stripe's. "Our addition" is gone from the page | None |
| 2 | [26] Jacqueline Xu row: "dual writes and the backfill of existing records;" | Sources | supported | Applied as worded. The passages in row 1 are in part 1, inside the range the row records as read | None |
| 3 | [26] "Our own reasoning": "That code much of your own system rests on belongs in the second row." | Sources | supported | Applied as worded. The clause claiming the copying of stored records as ours is removed, so the list no longer contradicts the page | None |
| 4 | [25] "Our own reasoning": "The split of the four ways back into those put in place at the decision and those used at the reversal." | Sources | own inference | Added as worded. It matches the page, which sorts the four methods under "put in place when you decide" and "how the reversal is carried out later". Labelled, and the reasoning was found to hold in round 2 | None |
| 5 | [28] "(each comes from Wirfs-Brock; the set date is ours)" | Sources | supported | Applied as worded. "The quoted definition" no longer appears in that item | None |

## Ledger findings

The three corrections from round 2 are all in place. The "Our own
reasoning" list and the Xu row now agree with the page: the backfill is
credited to Stripe in both, and the split of the four methods is claimed as
ours in both. Access levels were not changed and were not checked again.

## Link findings

The Stripe link resolves and is the post the ledger says it is. No link was
added or changed by this revision.

## Honesty rules

The revision adds no quotation, figure or number. "Backfill" is a single
word attributed to its source.

## What could not be checked

Unchanged text, by instruction.

## Fixes that matter most

None.
