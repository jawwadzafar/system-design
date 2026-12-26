FAIL

# Fact check, url-shortener, round 2

Checked 2026-12-26. Scope: round 1 fixes, claims new or changed since round 1,
and the staff-review-2 failures walked against the page. Sources for changed
attributions were downloaded again; arithmetic was redone in python3.

## Count by verdict (rows below)

- supported: 15
- supported with a wording fix: 3
- not supported: 1
- own inference (holds): 13
- could not verify: 0

## Fixes that matter most

1. Blocks the pass (row 20, step 7). "That replica may lack a block confirmed
   just before the failure" is wrong. Only one of the two B replicas has to hold
   a confirmed write. The other may have fallen behind minutes or hours earlier.
   While the primary lives, the heartbeat hides it; once the primary dies or the
   sites split, its row is served. Write: "may lack a block confirmed any time
   since it fell behind". Or fall back to the replica with the newest heartbeat
   and say what is left.
2. Row 16 (step 3): the retry rule needs a B replica, so after B is lost and the
   rule is dropped no retry can succeed; and the page does not say what a retry
   is told when the row matches but B lacks it. Say "try again later", not
   "taken", and say what applies once the rule is dropped.
3. Row 18 (step 4): after the rule is dropped, writes exist only in A. Say that
   losing A then loses them, and a later promotion of a B replica needs them
   reapplied.
4. Row 19 (step 4): "Until then, losing B loses everything" holds only if A's
   old replica is gone or already being rebuilt. Say "A has no usable copy".

## Claims

| # | Claim | Where | Verdict | Source or check | Fix |
|---|---|---|---|---|---|
| 1 | About 147,000 and 2,400 live links a day | Step 3 | own inference | 147,205; 2,374 | - |
| 2 | Paper published 2016 reported sampling 6-character links | Step 3 | supported | arXiv 1604.02734v1, sample of 6-character tokens | - |
| 3 | Flickr ran two, for safety | Step 3 | supported | round 1 passage; wording applied | - |
| 4 | 301 may get a cache-chosen lifetime, 302 not unless public; either with a stated one | Step 5, ledger | supported | RFC 9110 15.1, RFC 9111 4.2.2 as quoted in round 1 | - |
| 5 | Cloudflare defaults apply to responses it treats as cacheable | Step 5 | supported | round 1 passage; condition added | - |
| 6 | Bitly: 301, no reuse or modification, but advertises changing destinations | Step 5, ledger | supported | page: "Change where your links lead" and the 301 FAQ | - |
| 7 | 22 of the 88 located; APIs tested for only some | Step 9, ledger | supported | NDSS 2025: 88 located, 50 APIs, 22 vulnerable | - |
| 8 | goo.gl: all links made with its shortener; dropped only those idle in late 2024 | Pitfalls | supported | notice and 1 Aug 2025 update | - |
| 9 | git.io: end announced 2022 citing security; told of print links; kept read-only | Pitfalls | supported | changelog and 27 April update | - |
| 10 | Fastly: consecutive unless passed around the cache | Senior | supported | request collapsing WARNING | - |
| 11 | "A store behind the cache fails" heading | Production | supported | now matches its content | - |
| 12 | Shared cache: read or created in 45 s plus not-found; 870,000; under 0.5 GB | Step 6 | own inference | 868,500; 435 MB | - |
| 13 | 333 million a day, 17 each, one every 86 minutes | Step 6 | own inference | 16.7; 86.5 | - |
| 14 | 6,400 or 9,650 lookups per replica | Step 6 | own inference | 6,433; 9,650 | - |
| 15 | 55 s budget; 5 + 15 + 5 + 30 = 55; figure, alt, ticks 0/5/50/55/60 | Steps 5, 7 | own inference | sum, race argument and SVG geometry hold | - |
| 16 | Retry succeeds only if active, unexpired, matching and held in B; writes no cache | Step 3 | supported with a wording fix | own reasoning | see fix 2 |
| 17 | Heartbeat does not wait for B; timeout and breaker | Step 6, Production | own inference | see walk below | - |
| 18 | Person may drop the rule after removing B's redirect servers | Step 4 | supported with a wording fix | own reasoning | see fix 3 |
| 19 | Promotion: fence, stop B replicas, promote the further ahead; rebuild A's; losing B loses everything until then | Step 4 | supported with a wording fix | own reasoning | see fix 4 |
| 20 | Fallback replica may lack a block confirmed "just before the failure" | Step 7 | not supported | the non-acknowledging replica's lag has no bound | see fix 1 |
| 21 | UPDATE only on active rows; takedown bumps version; atomic compare and set; stamp from before commit | Step 7 | own inference | holds | - |
| 22 | Warning page is status 200; all refusals carry the header | Step 5 | own inference | holds | - |
| 23 | 42 GB and 800 GB of counts; up to 8 TB at 10x; 2 TB raw; 3.9 MB/s | Step 8, 10x | own inference | 42; 800; 8; 2; 3.86 | - |
| 24 | Count column: worker writes as often or twice as often in the worst case | Step 8 | own inference | holds | - |
| 25 | 39 and 78 servers; nearly 800 at 100x | Going deeper | own inference | 38.6; 772 | - |
| 26 | Check yourself 1 and 2 (610 s, about 10 minutes) | Check yourself | own inference | holds | - |
| 27 | Redirect-path and whole-design drawings (45 s, stale replica to primary) | figures | own inference | match the text | - |
| 28-32 | New ledger wording: RFC 9110, RFC 9111, Bitly, Zhang, own-reasoning paragraph | Sources | supported | match use and access level | - |

## Failure walk

| Failure | Result |
|---|---|
| Lose A | B's replicas go stale, the primary times out, the breaker opens, stale rows are served (two replicas, 9,650 each). A person promotes; the other B replica confirms writes. Holds, subject to fix 4. |
| Lose B | A's heartbeat stays fresh, clicks continue on one replica and the primary; writes stop until the rule is dropped. Holds, subject to fixes 2 and 3. |
| Partition | A serves correctly; B serves stale rows, not shared-cached; writes stop. Promise can fail and the page says so, but understates how old the row can be (fix 1). |
| Dead primary | Clicks continue with timeout and breaker; writes stop until promotion. With one B replica reachable, writes wait for a new one, so reapplied blocks wait too; the page says this. Fix 1 applies. |
| Delete then retry | Row not active, so no success; nothing cached; name stays taken. Holds. |
| Stale cache refill | Refill fills only empty entries; later write replaces by version; a lost write is bounded by 55 s. Holds. |

## Staff review 2

E1, E2 and the gaps on a dead primary, a dead B replica, A's replica being ahead
and locally visible commits are fixed. The split-site gap is only partly fixed
(fix 1). Nits are fixed except one: check yourself 1 still mostly tests recall
(not a fact matter).

## Ledger and links

Ledger rows are honest. The DynamoDB partitioning page still has no row
(optional, as in round 1). Re-fetched links returned 200; unchanged links were
not re-checked.

## Not checked

Unchanged claims. No database's replication behaviour was checked: the page
names none.
