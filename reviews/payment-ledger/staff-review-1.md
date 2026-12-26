FAIL

The single-payment transaction is sound: ON CONFLICT DO NOTHING waits for an
in-flight twin, the follow-up read sees it at read committed, and the
conditional update rechecks. Estimates and 10x/100x arithmetic recompute.

## Errors

1. **Step 7: "paid" is treated as final.** A provider or bank can accept or
   report a payout as paid and fail or return it days later. The row only
   moves from "unknown", so that news is dropped: money is back with us and the
   customer is never credited. Fix: add a paid -> returned transition that
   posts a new transaction crediting the wallet, once; say "yes" may mean only
   accepted. Needs a sourced claim.
2. **100x: 24 shards leaves no headroom.** 46,296 / 24 = 1,929 a second per
   shard against a capacity of 2,000: 96% at peak, so one hot shard or a
   retry burst queues. Fix: size at 50 to 70% (about 33 to 46 shards).
3. **Hot rows outside "shop and fee".** Step 5 and design.svg fold only those.
   The link accounts at 100x (up to about 1,900 changes a second per shard),
   and the provider and in-transit accounts, would be updated in the
   transaction and hit the 200 limit. Fix: state the rule as "every unchecked
   account goes through to_fold". Also say whether customer credits (top-up,
   refund) are applied at once; step 1 implies they must be.

## Gaps

4. **Poster capacity.** 5,000 rows each second against 4,630 rows a second at
   10x peak is 93% full, and a backlog after an outage barely drains. Fix:
   repeat at once while a batch is full; recheck in the 10x section. Also
   mention dead rows in this queue table, made worse by the long snapshot of
   the daily check.
5. **Forced debits.** Reversing a wrong credit, or a bank taking back a top-up,
   after the money is spent is refused by the conditional update. Say how it is
   booked (a receivable account, or an approved path to negative).
6. **Top-ups can double credit.** Only withdrawals get the conditional state
   change. A repeated webhook plus a poll credits twice. Fix: the same state
   row, unique on provider reference, for top-ups.
7. **Abuse.** No rule that amounts are positive: a payment of -25.00 passes
   `posted - held >= -2500` and credits the payer. No webhook signature check:
   a forged "failed" returns money that was also paid out. Add both, and that
   a capture cannot exceed its hold.
8. **Daily close.** "Cap transaction time" is not enough. The close must wait
   past the cap after midnight, with the day taken from the database clock. A
   commit waiting for the second copy is not ended by a timeout and can appear
   later. Say to recheck a closed day. The check also omits `held` against the
   sum of open holds.
9. **Waiting for the second copy.** With one standby, its loss stops all
   payments; use two and wait for either. In PostgreSQL a cancelled or
   disconnected wait still commits locally, so a retry can report "paid" for a
   record the standby lacks (needs a source).
10. **Missing alternative.** Split the fee balance into N rows updated inside
    the payment: no poster, no lag, and 10 rows give 2,000 a second. It is the
    obvious rival to to_fold; say why it loses (or when it wins).
11. **Queue alternative is argued unfairly.** A single writer can reply "paid"
    or "declined" synchronously in milliseconds. The real costs are the extra
    moving part, failover of the one writer and lost-reply handling.

## Nits

- The block summaries are visible and give the answers away (steps 4, 5, 7).
- Failure table "A key arrives changed" reads as same key, changed body, which
  is refused. Say "a retry sends a new key".
- "DELETE up to 5,000 rows" needs a subquery in PostgreSQL; fine as
  pseudocode if said so.
- 5 GB a day excludes replicas and backups; say so.
