PASS

# Fact check 2: A payment ledger

Checked 2026-12-26. Scope: the round 1 fixes, and claims new or changed since.
Unchanged claims were not re-checked. Sources were downloaded again and read as
text; arithmetic was redone.

Counts (30 new or changed claims): supported: 17, supported with a wording fix:
2, not supported: 0, could not verify: 0, own inference: 11.

## Fixes that matter most (none blocks)

1. Claim 29: the "long-running read delays cleanup" fact has no ledger row. Add
   PostgreSQL 19, "Routine Vacuuming".
2. Claim 18: the page says "In our test on PostgreSQL 16", but neither the
   research notes nor the ledger records the test. Add the version, the steps
   and the output to `research/payment-ledger/`.

## Round 1 fixes

All applied correctly: negative-balance sentence (9); constraint or deferred
trigger (15); serializable "for every transaction" (24); card holds (35); saved
500 (38); "two-phase review and commit" in step 8, ledger row 1 and the research
notes (46); Jepsen "appeared to meet" (57); "arrives under a new key" (60);
Cobot "by default" (61) and "as long as the key is kept" (62); "at peak" (67);
own-reasoning list now has top-ups, the Cobot lesson and the four
reconciliation lists; the poster's load at ten times is now stated.

## New and changed claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | -25.00 passes `posted - held >= -2500` and pays the payer | Step 4 | supported | Arithmetic; subtracting -2500 adds | |
| 2 | Refuse amounts that are not positive and callers without rights | Step 4 | own inference | Sound; agrees with the text below it | |
| 3 | Wait for one of two standbys, or failover can erase a confirmed payment | Step 4 | supported | PG 26.2.8: without sync replication committed transactions may be lost; `ANY` is quorum-based | |
| 4 | Promote the furthest-ahead standby after reading both; if one is unreadable, do not promote blind | Step 4, table | own inference | Holds for any 1 of 2: the commit may be on only one | |
| 5 | A cancelled wait still commits, with the warning "canceling wait for synchronous replication" | Step 4 | supported | `syncrep.c`, REL_16: "can't actually abort at this point"; WARNING "... due to user request"; detail "already committed locally" | |
| 6 | A statement timeout does not end the wait | Step 4 | supported | `postgres.c`, REL_16: `finish_xact_command` calls `disable_statement_timeout()` before `CommitTransactionCommand()` | |
| 7 | Treat the warning on any commit as unknown | Step 4 | own inference | Follows from 5 | |
| 8 | Update the request row and commit again: that commit waits for the standby to have everything before it | Step 4 | supported | PG 26.2.8: commit waits until its commit record is on the standby's disk; the log is sent in order. Holds with `synchronous_commit` at `on` | |
| 9 | While batches are full the poster runs at once, else waits a second; fee row changes about once a second | Step 5 | own inference | 463 rows a second is under 5,000 per batch | |
| 10 | Credits to shops and unchecked accounts lag; wallet debits and customer credits do not; shop balance never higher than truth | Step 5 | own inference | Holds: only credits are deferred for checked accounts | |
| 11 | One full reversal by unique link; it raises the refunded total | Step 8 | own inference | Sound | |
| 12 | Stripe signs each webhook, with a timestamp against replays | Step 7 | supported | Webhooks, "Preventing replay attacks": timestamp is in `Stripe-Signature` and part of the signed payload | |
| 13 | Without the check anyone can send "failed" and be refunded | Step 7 | own inference | Stripe: an attacker could send fake events | |
| 14 | Some failed payouts show "paid" first, then "failed" within 5 business days | Step 7, figure, alt | supported | Receive payouts: "might initially show as paid, but then change to failed within 5 business days"; Payout object agrees | |
| 15 | So "paid" to "returned" posts a new credit | Step 7, figure | own inference | Labelled in the ledger | |
| 16 | Top-up: create first, credit on state change, both ids unique | Step 7 | own inference | Sound | |
| 17 | Card dispute, usually within 120 days, can take money back | Step 7 | supported | How disputes work: "Stripe debits the disputed amount"; "Usually within 120 days of payment" | |
| 18 | "In our test on PostgreSQL 16 the client got `COMMIT` with a warning" | Step 4 | supported with a wording fix | Behaviour follows from the source (5, 6). The run itself is not logged in the research notes; I did not run it | Log the test (version, steps, output) |
| 19 | A returned bank debit can reverse a spent top-up | Step 7 | supported | ACH Direct Debit: disputes up to 60 days after a personal debit; late returns | |
| 20 | The forced debit, negative wallet, new payments refused, hold honoured | Step 7 | own inference | Consistent: `posted - held >= amount` fails; capture does not check funds | |
| 21 | A dispute won is one more credit, posted once | Step 7 | supported | "Won: ... Stripe credits it to your balance". Posting once is own design | |
| 22 | Ten times: two `to_fold` rows a payment is 4,630 a second; 5,000 in 200 ms is 25,000 | 10x | supported | 2 x 2,315; 5,000 / 0.2; 200 ms is labelled "Suppose" | |
| 23 | 10 minute stop: 2.8 million rows; drain 2,778,000 / (25,000 - 4,630) = 136 s | 10x | supported | 4,630 x 600 = 2,778,000; result 136.4 | |
| 24 | 46,300 a second; 2,000 per shard at 50 to 70% is 34 to 47 shards; 40 gives 1,157, 58% | 100x | supported | 46,300 / 1,400 = 33.1, so 34; / 1,000 = 46.3, so 47; / 40 = 1,157.5; 57.9% | |
| 25 | Busiest shop on 10 shards: 231 each; such a shard carries 1,331, 67% | 100x | supported | (46,300 - 2,315) / 40 + 231 = 1,330.6; 66.5% | |
| 26 | Queue design can answer in milliseconds, wins under contention, needs single-writer failover and the key | Step 10 | own inference | Labelled under "why each alternative loses" | |
| 27 | Ledger rows: Webhooks, Payout object, Receive payouts, Disputes, ACH (all `partial read`) | Sources | supported | Each page holds what its row says; levels match S26 to S30 | |
| 28 | Ledger row: Idempotent requests covers refusing a changed request | Sources | supported | "errors if they're not the same" | |
| 29 | A long-running read delays cleanup of the `to_fold` table | Step 9 | supported with a wording fix | PG, Routine Vacuuming: a row version must not be deleted while still potentially visible to other transactions. True, but no ledger row | Add the row |
| 30 | A commit stuck waiting for a standby is not ended by the transaction time limit, so recompute closed days | Step 9 | supported | `syncrep.c`: the wait ends only on acknowledgement, cancel or termination; timeout disabled as in 6 | |

## Ledger findings

- Missing row for routine vacuuming (claim 29).
- "Our test" sits under "Our own reasoning" with no record of the run (claim 18).
- No level is overstated. Nothing else new rests on memory or a summary.

## Link findings

- The new Stripe links returned 200. All internal links point to published
  pages, and the four images exist.

## Not checked

- The PostgreSQL test was not run here; claims 5 and 6 rest on the REL_16
  source code.
- Claims unchanged since round 1.
