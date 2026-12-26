FAIL

The review 1 findings are fixed, except that the standby fix (9) is incomplete.
The shard, poster, storage and lock arithmetic recompute. The lag rule, the
to_fold balance check, the poster SQL, the Check yourself answers and the
image labels agree with each other. Two short edits in step 4 would pass it.

## Errors

1. **Step 4, "One trap": the first reply is affected too, not only a retry.**
   When the wait for the standby is cancelled, the COMMIT that was waiting
   returns as a success with only a warning. A driver deadline that sends a
   cancel is enough. The request handler answers "paid", the primary dies, and
   the acknowledged payment is gone, against step 1. Updating the request row
   before repeating a stored answer does not cover this path. Fix: treat that
   warning on any COMMIT as "unknown", not success, and confirm with the same
   update and commit before replying. Extend the PostgreSQL 16 test to record
   what the committing client receives.
2. **Step 4, "one of two standbys": failover must promote the right one.** With
   a wait for either, a confirmed payment may be on only one. If failover
   promotes the other, lagging standby, the payment is erased. Fix: say that
   failover promotes the standby that is furthest ahead, after checking both,
   and does not proceed blind if one cannot be read. Repeat it in the "Primary
   dies" row of the failure table. No new source needed.

## Gaps

None beyond the errors.

## Nits

- The pseudocode says "same hash: return its result", while the text below says
  to update the row and commit first. Add that to the comment.
- "Check it in code and with a constraint on the column": entry amounts are
  signed. Name the column (the requested amount).
- Step 8: the unique rule on the link must apply to full reversals only, or a
  second part refund is blocked. A full reversal should also raise the refunded
  total, or it can follow a part refund and pay back too much.
- "A dispute won is one more credit": say it posts once, by a state change on
  the dispute row.
- withdrawal-outcomes.svg labels the third branch "Not final", while the text
  says "paid" is not final. "No final answer" would be clearer.
