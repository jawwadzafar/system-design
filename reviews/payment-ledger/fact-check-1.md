FAIL

# Fact check 1: A payment ledger

Checked 2026-12-26. Page: `content/cases/payment-ledger.md` and its four SVGs.
Sources were downloaded and read as text; numbers recomputed with python3.
`staff-review-1.md` was not read.

One claim is not supported: Stripe does not say a second person reviews
corrections. It is on the page and in the ledger. Everything else holds, some
with wording fixes.

Counts (80 claims): supported: 49, supported with a wording fix: 8, not supported: 1, could not verify: 0, own inference: 22.

## Fixes that matter most

1. Claim 46: remove "second person" (step 8 and ledger row 1).
2. Jepsen: "appeared to meet", not "met".
3. Card holds: the 5 to 7 days are for online payments.
4. Step 7: a saved 500 is replayed by Stripe v1, so resending does not settle it.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Brief inputs: 10m customers, 100k shops, 4m/day, peak 5x | Brief | own inference | Stated as 'Say'; ledger lists them |  |
| 2 | Never/late/days sorting of promises | Step 1 | own inference | Design choice; coherent |  |
| 3 | 46.3/s average; 231/s peak | Step 2 | supported | python: 46.30; 231.48 |  |
| 4 | 12m entries/day; 694/s at peak | Step 2 | supported | 3 x 231.48 = 694.4 |  |
| 5 | 3 GB + 2 GB = 5 GB/day; 1,825 GB/year; 12,775 GB, about 12.8 TB | Step 2 | supported | recomputed |  |
| 6 | About 2,300 reads/s | Step 2 | supported | 231 x 10 = 2,310 |  |
| 7 | Uber: about 300 TB for 250 billion ledger records, 2021; about 1.2 KB each | Step 2 | supported | Uber: 'more than 250 billion unique records (~300TB of data)'; 1,200 bytes |  |
| 8 | Double entry: entries add to zero | Step 3 | supported | Square: 'must balance to 0'; MT Part V |  |
| 9 | Positive = platform owes owner more; negative = someone outside holds money for the platform | Step 3 | supported with a wording fix | Own convention. The second sentence is false for an entry: the customer's -25.00 is in the same example and no outsider holds anything | Say 'a negative balance on an outside account' or 'negative means the platform owes this owner less' |
| 10 | -25.00, +24.70, +0.30 sum to 0 (figure and alt) | Step 3 | supported | recomputed; SVG agrees |  |
| 11 | Table layout | Step 3 | own inference | Labelled in ledger |  |
| 12 | Busiest shop at a tenth: 400,000/day, 146m/year | Steps 3, 10 | supported | recomputed |  |
| 13 | Modern Treasury sells a ledger service; summing is fine at hundreds/thousands, too slow at tens/hundreds of thousands | Step 3 | supported | Part VI, 'Efficient Aggregation': same wording |  |
| 14 | Square 2019: insert-only entry tables plus a mutable current-balance table | Step 3 | supported | Books: 'besides the books table ... there are no update statements ... only inserts' |  |
| 15 | In a general database like PostgreSQL, your code carries the sum-to-zero rule | Step 3 | supported with a wording fix | MT Part V: enforced 'at the application layer'. PostgreSQL can also enforce it with a deferred constraint trigger, so 'code must' is too strong | 'PostgreSQL has no simple column check for this; put it in one function (or a deferred trigger)' |
| 16 | Read committed is PostgreSQL's default; 2500 = 25.00 in cents | Step 4 | supported | PG 19 13.2.1 |  |
| 17 | INSERT ON CONFLICT DO NOTHING, then read the old row and compare hash | Step 4 | supported | PG: DO NOTHING may skip a row because of a transaction not visible to the snapshot; a concurrent uncommitted duplicate blocks (unique index). A later SELECT is a new statement and sees the committed row. Holds at read committed only; page states that level |  |
| 18 | Second update waits, rechecks condition on the new row | Step 4 | supported | PG 13.2.1: waits; 'WHERE clause is re-evaluated'. (If the first rolls back, it proceeds on the original row) |  |
| 19 | Read-check-write in code lets both pass: lost update | Step 4, mistakes | supported | Follows from 13.2.1; Greef transcript gives the same case |  |
| 20 | Unique (caller, key) lets one insert win; key, debit, entries commit together | Step 4 | supported | PG unique index and transaction atomicity |  |
| 21 | Save declines so a late repeat cannot succeed | Step 4 | own inference | Sound |  |
| 22 | FOR UPDATE in account-id order prevents deadlock between transfers | Step 4 | supported | PG 13.3.4: 'acquire locks on multiple objects in a consistent order' |  |
| 23 | Serializable is strongest, also correct, needs retries | Step 4 | supported | PG 13.2: applications must be prepared to retry |  |
| 24 | Use serializable if a rule spans rows you do not lock | Step 4 | supported with a wording fix | PG 13.2.3: the guarantee covers serializable transactions; a writer at read committed can still break the rule | Add 'for every transaction that touches those rows' |
| 25 | Commit waits for a second copy or failover can lose a confirmed payment | Step 4, table | supported | Synchronous replication; links to published page |  |
| 26 | 5 ms lock gives 200 changes/s per row | Step 5 | supported | 1000/5; 5 ms labelled 'Suppose' |  |
| 27 | Customer 0.4/day; busiest shop 23/s; fee 231/s > 200 | Step 5 | supported | recomputed |  |
| 28 | to_fold + poster; delete and update commit together so each row counts once | Step 5, design.svg | own inference | Sound: one transaction |  |
| 29 | Do not track last id: ids are handed out before commit | Step 5 | own inference | Correct for sequence ids |  |
| 30 | Fee row changes about once a second | Step 5 | own inference | Holds while arrivals (2 x 231 = 463 rows/s) stay under 5,000 per batch |  |
| 31 | Only credits may lag, so shop posted is never higher than truth; one-query exact balance sees one moment | Step 5 | own inference | Sound; single statement snapshot per PG 13.2.1 |  |
| 32 | MT locks only limited accounts, applies others asynchronously; 90% within about a second, 2024 | Step 5 | supported | MT concurrency doc; 2024 post: 'our p90 time to process is 1s' |  |
| 33 | Holds: held column, conditional state change; capture 35 of 40 frees 5 | Step 6 | own inference | arithmetic right; sound |  |
| 34 | TigerBeetle: pending transfer posted or voided once, or expires | Step 6 | supported | Two-phase transfers: 'can only be posted or voided once'; timeout expiry |  |
| 35 | Stripe: card holds 5 to 7 days for most cards (Dec 2026) | Step 6 | supported with a wording fix | Stripe table: 5-7 days is card-not-present (online). In person: Mastercard, Amex, Discover 2 days; Visa 5 | '5 to 7 days for most online card payments, as little as 2 in person' |
| 36 | First move 100.00 to in-transit, then call with your reference as key (figure, alt) | Step 7 | own inference | Sound; SVG agrees. Brandur supports commit-before-call |  |
| 37 | Stripe: treat a server error as unknown; no new key until resolved | Step 7 | supported | 'Treat the outcome of a request that returns 500 as indeterminate ... Don't retry with a new idempotency key' |  |
| 38 | Send again with same key, only while remembered; at least 24 hours in v1 | Step 7 | supported with a wording fix | Supported for no reply. But the same page says v1 caches 500s: resending returns the same 500, which the preceding sentence about server errors invites | Add 'this settles a lost reply; after a saved 500, v1 returns the same 500, so look it up' |
| 39 | Webhooks can arrive twice and out of order; remember ids | Step 7 | supported | Stripe webhooks: 'Handle duplicate events', 'Event ordering' |  |
| 40 | Look up by reference; 'no record' may mean not yet | Step 7 | own inference | Sound |  |
| 41 | After the window do not resend; settle from records | Step 7 | supported | 'don't retry with either the old key or a new one' |  |
| 42 | Conditional update lets only the first news post; sweeper resumes | Step 7 | own inference | Sound within the key window stated above; say the sweeper obeys the 24-hour limit too |  |
| 43 | Brandur Leach, own site, 2017, recovery points around outside calls | Step 7 | supported | brandur.org, 27 Oct 2017, 'Recovery points' |  |
| 44 | Top-up: post nothing until provider confirms | Step 7 | own inference | Sound; missing from own-reasoning list |  |
| 45 | Corrections are new linked transactions; unique link stops a second full reversal; refunded total for parts | Step 8 | own inference | Square supports new correcting entries |  |
| 46 | Stripe says corrections to its ledger need review by a second person | Step 8, ledger row 1 | not supported | Stripe post, 'Data correction': 'All operations must go through a two-phase review and commit of the data and its associated DQ impact.' No second person or second reviewer anywhere in the text | 'Stripe says corrections go through a two-phase review and commit, with a report of their effect'; change 'two-person review' in the ledger (and in research notes) |
| 47 | PostgreSQL manual: floating point is inexact | Step 8 | supported | 8.1.3: 'inexact' |  |
| 48 | TigerBeetle examples: JPY 0, USD 2, KWD 3; providers have special cases | Step 8 | supported | TB 'Asset Scale'; Stripe currencies 'Special cases' |  |
| 49 | 1.5% of 1,999 = 29.985, rounds to 30, shop 1,969; 34+33+33 | Step 8 | supported | recomputed |  |
| 50 | Conversion needs four entries, pools on both sides, rate stored | Step 8 | supported | MT Part V: 'at least four Accounts' |  |
| 51 | Inside checks: zero per currency, daily totals, one snapshot, in-transit older than a day | Step 9 | own inference | Sound |  |
| 52 | Stripe watches clearing accounts in the same way | Step 9 | supported | 'Find the clearing Accounts with nonzero balance' |  |
| 53 | Match settlement report and bank statement; four lists | Step 9 | own inference | Stripe payout reconciliation supports the matching; lists are own |  |
| 54 | One balance column / sum on read / queue: when each wins and loses | Step 10 | own inference | Labelled; sum-on-read limits from MT Part VI |  |
| 55 | TigerBeetle: debits, credits, holds built in; about 8,000 per request; no row locks, one core | Step 10 | supported | docs: 'up to 8,190 transfers per query', 'single core', 'without row locks' |  |
| 56 | Its makers argue row locks serialise every payment touching a busy account | Step 10, ledger | supported | Greef transcript: writes 'serialized through your bank account' |  |
| 57 | 2025 Jepsen, paid by TigerBeetle, found 0.16.30 met strong serializability | Step 10 | supported with a wording fix | Report: 'As of version 0.16.30, TigerBeetle appeared to meet its promise of Strong Serializability.' Testing cannot prove it; page drops 'appeared'. Also leaves out indefinite retries, unresolved at 0.16.45 | 'found that release 0.16.30 appeared to meet its promise of strong serializability' |
| 58 | Loses here: 231/s does not need it; second database | Step 10 | own inference | Labelled |  |
| 59 | Mistakes list | Where designs go wrong | own inference | Consistent with sources above |  |
| 60 | Failure table | Production | own inference | Labelled. Row 'A key arrives changed: two postings' contradicts step 4, where a changed request under one key is refused; it means a new key | Reword to 'A retry arrives under a new key' |
| 61 | Cobot 2012: old server left after migration ran nightly charges too; 2-minute check; some cards charged twice | What happened | supported with a wording fix | Post: Authorize.net's 'default time window is only 2 minutes'; raised to 12h | 'by default rejected repeats only within 2 minutes' |
| 62 | A key tied to the thing paid for does not depend on timing | What happened | own inference | True only while the key is kept: step 7 says Stripe may drop keys after 24h. Not in own-reasoning list | 'does not depend on the two runs being close together, as long as the key is kept' |
| 63 | 2019 High Court ruled on Horizon; bugs could cause shortfalls and had done so | What happened | supported | [2019] EWHC 3408 (QB), 16 Dec 2019, paras 968-969: 'actually has happened, and on numerous occasions' (much rarer in the latest version) |  |
| 64 | Appendix: pressing enter again recorded a cash transfer again; 8,000 became 32,000 | What happened | supported | Appendix paras 167-168 (after a forced log-out left a process unfinished; enter pressed three more times) |  |
| 65 | Supplier's staff could change branch data without the branch knowing | What happened | supported | Judgment paras 1001-1003: yes to all, for Fujitsu |  |
| 66 | CFPB alleged in 2025 Synapse records did not match banks', less money there | What happened | supported | Complaint (21 Aug 2025) paras 3, 8; labelled as allegations |  |
| 67 | 10x: 463 average, 2,315 peak, 6,944 entries/s | 10x | supported with a wording fix | 463.0; 2,314.8; 6,944 is the peak entry rate, not said | '6,944 entries a second at peak' |
| 68 | 50 GB/day; 127,750 GB, about 128 TB | 10x | supported | recomputed |  |
| 69 | Uber described moving old ledger data to cold storage | 10x | supported | Uber 2021: 'cold storage offloading' |  |
| 70 | MT load test 1,200/s, 2024, a target not a ceiling | 10x | supported | 'Our goal was to demonstrate we could write at least 1,200' |  |
| 71 | Busiest shop 231/s above 200; poster covers it | 10x | supported | 231.5. Note: poster then takes 4,630 rows/s against one 5,000-row batch a second |  |
| 72 | 100x: 23,148 peak; 500 GB/day | 100x | supported | recomputed |  |
| 73 | 11.6 so 12 shards; split payments about 46,300 so 24; busiest shop 2,315 over one shard | 100x | supported | 23,148/2,000 = 11.57; 46,296/2,000 = 23.15, so 24. Assumes nearly all payments split |  |
| 74 | Two-shard design with link accounts (figure, alt); splitting a busy shop | 100x | own inference | Labelled; SVG sums to zero per shard |  |
| 75 | Nubank 2017: a copy of the system per customer group; global service keeps transfers idempotent | 100x | supported | InfoQ transcript, 'Scalability Units' and 'Real-Time Transfers' |  |
| 76 | Square moved its ledger to Spanner rather than shard in application code | 100x | supported | Books: Spanner 'let us not worry about sharding' |  |
| 77 | Senior-reviewer points; 2 ms gives 500/s | Pushes on | supported | 1000/2 = 500; rest is own advice |  |
| 78 | Self-check answers 1-3 (5 ms, 231, 200) | Check yourself | supported | agrees with the body; recomputed |  |
| 79 | Reading list: authors, lengths (14 and 8 min, 50-minute talk), what each covers, Greef sells a database | Read or watch | supported | Pages show 14 and 8 minute; talk transcript fetched |  |
| 80 | All read on 26 December 2026; transcripts read, nothing watched | Sources | supported | matches research logs |  |

## Ledger findings

- Row 1 (Ganelin) lists "two-person review of corrections". The post says
  "two-phase review and commit". Fix with claim above. The research notes
  (S1 finding) carry the same error.
- Access levels otherwise match the research logs. Nothing rests on model
  memory or a secondary summary. No talk is implied to have been watched.
- The own-reasoning list omits: the card top-up rule, the Cobot lesson, the
  four reconciliation lists, and the queue and balance-column trade-offs are
  covered only by "why each alternative loses". Add the first three.

## Link findings

- All external source links returned 200 and hold what the row says.
- All internal links point to pages with `status: published`; all four image
  files exist.

## Honesty rules

No copied passages or figures seen. Inputs are marked "Suppose" or "Say".
Incidents are first-party (company post, court, regulator); Synapse is marked
as allegations.

## Notes outside the claims (not blocking)

- At ten times, `to_fold` gets about 4,630 rows a second (2 x 2,315) against a
  batch of 5,000 once a second, so headroom is under 10%. At a hundred times it
  is about 46,300 a second across shards. The page does not say.

## Not checked

- Nothing was marked "could not verify".
- The talk videos were not watched; transcripts were searched at the cited
  passages. The Horizon judgment and appendix were read only at the cited
  paragraphs.
- The CFPB stipulated final judgment was not opened; the page relies only on
  the complaint and calls it allegations.
