# Fact check, round 3: rate-limiter

**Verdict: PASS**

Checked 2026-12-26. Narrow scope: passages changed to fix round 2, and the
readability additions (cost 1, key format, rules distribution, "a tenth",
Sentinel majority). Both round 2 errors are fixed: the step 8 rule now counts
from the reply, which is what the table was measured with.

Count: 16 claims. Supported 5, supported with a wording fix 4, not supported 0,
could not verify 0, own inference (holds) 7.

## Fixes that matter most

1. **The rule switch does not reach the client backstop (claim 5).** Clients
   fetch rate, burst and `if_uncounted`, but not `mode` or `accounts`. With the
   service silent, a rule that is `off` or `shadow` could still limit, and one
   with `deny` could still refuse. Fix: "for each enforced rule on them", and
   say what a client does with a rule on only a share of accounts.
2. **Sentinels on separate machines (claim 8).** The source asks for three on
   three boxes. Fix: "Run at least three Sentinels, on separate machines".
3. **First box of the one-check drawing (claim 14).** The note "a remembered
   refusal" repeats the heading. Fix: "that covers this cost".

## Claims

S = supported, W = supported with a wording fix, O = own inference.

| # | Claim (short) | Where | V | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The service sets cost; this brief counts requests, so 1 | Step 3 | O | Agrees with step 5, "never the caller" | |
| 2 | Key is account and rule, such as `42:reports` | Step 3 | O | Agrees with the script and with "renaming a rule makes new keys" | |
| 3 | Publishing deploys the file, not the six services | Step 5 | O | Holds | |
| 4 | Deploy copies the file; processes reload; clients keep a copy; shipped defaults refuse the text route | Step 5 | O | Labelled "Our suggestion"; ledger "file delivery" | |
| 5 | What clients fetch is enough for the backstop | Steps 5, 6 | W | Conflicts with `mode`, `accounts` and the off switch | See fix 1 |
| 6 | A tenth is a compromise; a hundredth holds 100 busy servers to the limit | Step 6 | O | 100 x 1 = 100 a second, burst 100 x 2 = 200 for the account rule. Burst floor of 1 holds | |
| 7 | An account reaching few servers would get almost nothing | Step 6 | O | About 1 a second per server against 100 | |
| 8 | At least three Sentinels; one alone is a single point of failure | Step 6 | W | Redis Sentinel docs: "at least three Sentinels in three different boxes" | See fix 2 |
| 9 | Failover needs a majority; with two, losing a box leaves none | Step 6 | S | Same docs: "majority of the Sentinel processes"; "Example 1: just two Sentinels, DON'T DO THIS" | |
| 10 | Wait in a refusal note counted from the reply | Step 8 | O | Holds | |
| 11 | Refuses nothing the store would allow, apart from at most the reply's travel time | Step 8 | W | `math.ceil` can add under 1 ms more | "plus under a millisecond of rounding" |
| 12 | Table: 1,200; 2,400; 3,200 to 3,400; 3,500 to 3,800 | Step 8 | S | `code-run-1.md`; the round 2 re-run counting from the reply matched | |
| 13 | Each run passed 499 to 501; a few thousand calls, under 10,000 | Step 8 | S | Same | |
| 14 | One-check drawing and alt text | Drawing | W | "Refusal remembered?" and "short" are now right | See fix 3 |
| 15 | Whole-design drawing now shows refusal notes, as the alt text says | Drawing | S | SVG source | |
| 16 | Sentinel ledger row and its link | Sources | S | Page answered 200 and covers count, majority and asynchronous replication | |

## Ledger findings

- The Sentinel row is added and honest. Partial read is right.
- `code-run-1.md` still does not say the refusal wait was counted from the
  reply. One sentence there would settle it. It does not affect the page.

## Links

The one link in scope (Redis Sentinel) resolves.

## Not checked

- Anything outside the scope above, including other external links.
- The step 8 test was not run again this round.
- The drawings were read as SVG source, not rendered.
- `scripts/check-content.py` was not run.
