PASS

# Fact check 3: A payment ledger

Checked 2026-12-26. Narrow scope: what the last edit moved, added, reworded or
cut. The current page was judged on its own, with no comparison against an
earlier version. PASS follows the skill's rule (nothing is `not supported`), but
fixes 1 and 2 concern money safety and should be made before publishing.

Counts (16 claims): supported: 10, supported with a wording fix: 4, not
supported: 0, could not verify: 0, own inference: 2.

## Fixes that matter most (none blocks)

1. Claim 1: the warning rule now covers only answering "paid" and stored
   answers. Step 7 says "First commit ... Only then call the provider". After a
   commit that returned the warning, that call can send money whose debit a
   failover loses. In "A cancelled wait" add: "Treat the warning on any commit
   as unknown: confirm it before you answer, or call the provider."
2. Claim 2: Step 4's main path says "return its result" and "Each commit waits
   for a standby". Neither mentions the exception. Suggested: "Each commit waits
   for a standby, unless the wait is cancelled; see Going deeper before you
   reply."

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Read the warning; do not answer "paid" yet; do the same before a stored answer | Going deeper | supported with a wording fix | Own test, logged; agrees with fact check 2, claims 5 and 7. The rule for other commits, such as the one before a provider call, is not stated | Fix 1 |
| 2 | Each commit waits for a standby | Step 4 | supported with a wording fix | The page's own "A cancelled wait" gives the exception | Fix 2 |
| 3 | In our test on PostgreSQL 16, `pg_cancel_backend` cancelled the wait and a statement timeout did not | Going deeper | supported | Research notes log version 16.15, steps and output (round 2, claim 18, closed). Not rerun here | |
| 4 | Committed on the primary, maybe on no standby; client gets `COMMIT` with the warning | Going deeper | supported | Logged output: WARNING, DETAIL, then `COMMIT` | |
| 5 | A later commit confirmed without the warning means the standby has the payment too | Going deeper | supported | Log sent in order (fact check 2, claim 8). With two standbys it is the confirming one; the promote rule covers it | |
| 6 | Either of two standbys confirms; promote the one with more log; if one is unreadable, wait | Going deeper | own inference | Labelled in the ledger; holds | |
| 7 | The replication step showed a leader holding its answer until a follower has the change on disk | Going deeper | supported | `content/blocks/replication.md`: "holds its answer until a follower has flushed the change" | |
| 8 | Entries: top-up, sent, paid, failed, paid then failed | Step 7 | own inference | All five sum to zero, follow the page's sign convention, and match the text and the withdrawal figure | |
| 9 | Failure table: standby wait and promotion | Where designs go wrong | supported | Matches Going deeper | |
| 10 | Holds are built in to TigerBeetle | Step 10 | supported with a wording fix | TigerBeetle docs: pending transfers, posted, voided or timed out. The ledger row's "Used for" lists only batches, locks, core and decimals | Add "holds (two-phase transfers)" to the row |
| 11 | About 8,000 transfers in a request, no row locks, one core | Step 10 | supported | Docs: "up to 8,190" (reference table 8,189); "without row locks"; "single core by design" | |
| 12 | Jepsen, paid by TigerBeetle, found it appeared to meet strong serializability by 0.16.30 | Step 10 | supported | Unchanged wording of the fix accepted in round 2 | |
| 13 | A commit stuck waiting is not ended by the time limit; recompute a closed day | Step 9 | supported | Fact check 2, claim 30; consistent with Going deeper | |
| 14 | Diagram text and alt text match the page | All four figures | supported | SVG text read; amounts balance: 25.00 = 24.70 + 0.30; each shard adds to zero | |
| 15 | Ledger row: Routine vacuuming | Sources | supported | Present, and logged as S31 (round 2, claim 29, closed) | |
| 16 | Own-reasoning list names the standby test, promotion and the request-row update | Sources | supported with a wording fix | True. It does not name the rule about reading the warning before answering, which follows from the test | Optional: add "and treating the warning as unknown" |

## Ledger findings

- No row found for a claim that was cut: nothing on card-hold lengths, and no
  orphan row for the removed Stripe review line.
- One row's "Used for" is incomplete (claim 10).
- No claim in scope was found without a source or an own-reasoning entry.

## Link findings

- All internal page and image links in the file resolve to existing files.

## Not checked

- External links and unchanged claims.
- The PostgreSQL test was not rerun.
- Figures were checked from their SVG text, not rendered.
- The TigerBeetle page was read only in its first 100,000 characters.
