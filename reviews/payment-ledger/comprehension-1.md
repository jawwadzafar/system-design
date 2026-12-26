FAIL

One blocking confusion, in step 4 ("Losing a machine" and "One trap"). The core design can be followed, the restated answer is right and the self-check answers match.

**Not checked: the phone screenshots.** I could not list the `closed/` and `open/` folders (I can only read files by exact name), and the names I guessed did not exist. Pictures were judged from the SVG source at a 360-unit width. What is visible when the blocks are closed was judged from the Markdown. Both need a look with the screenshots.

## Short answer, restated

Record every money movement as insert-only entries that add to zero, keep balance rows as a rebuildable copy, and in one database transaction save the request key, lower the payer's balance only if enough is free, and write the entries. Let balances with no spending check, such as fees, catch up just after through a poster, treat no reply from the provider as unknown until you have proof, and reconcile against their records.

## The drill: could each prompt be answered before opening?

| Step | My attempt | Answerable with what was given? | Given away by something visible? |
|---|---|---|---|
| 1 Promises | No money invented or lost, no overspend, no double post; reports may lag | Yes | No, apart from the brief's own two rules (fine) |
| 2 Estimates | 46 and 231 a second; guessed row sizes | Yes. I did not know what an "entry" was, so I counted rows per transaction. The answer also gives a read rate, which the prompt does not ask for | No |
| 3 Data model | Accounts, append-only transaction rows, balance column that changes | Partly. I would not invent "add to zero"; that is fair as the thing learned | Yes: the learning goals ("double-entry tables where entries are never changed"), the summary, and "Editing a wrong entry" under mistakes |
| 4 Exactly once | Idempotency key plus conditional update in one transaction, read committed | Yes, the prerequisites carry it. The standby material in the answer is not asked for by the prompt | Partly: "Checking the balance, then writing it, in two steps" (below the steps) |
| 5 Busy rows | Guessed the fee account, but had to invent a lock time | Only partly. The prompt says "test against the peak rate" but the 5 ms needed to test it is inside the hidden block | Yes, heavily: the summary names "a busy fee account"; the failure table shows "Poster stops; `to_fold` grows"; Check yourself 2 gives 5 ms, 200 a second and the method in its question and framing; the "Our own reasoning" list names the poster and split fee rows |
| 6 Holds | Raise a held amount, later debit 35 and release 40 | Yes (`held` was shown in step 3) | No |
| 7 Provider | Mark as pending, do not treat timeout as failure, ask again with the same key | Yes. "In-transit" I would not have named | Yes: "Treating a timeout as a failure, or 'paid' as final", "In-transit total climbs", and Check yourself 3 |
| 8 Corrections | Reversing entries; convert through a house account | Yes for corrections; currency partly | Mildly, step 3's "add to zero" (fine) |
| 9 Proving | Sum checks and matching the provider report | Yes | Partly: "Daily check disagrees with entries" |
| 10 Alternatives | Balance column only; sum on read | Yes | No |

The failure table and mistakes list sit right after the closed steps, so a reader scrolling past the blocks sees the answers to steps 4, 5 and 7 before attempting them.

## Confusions, in page order

| Section | Words | Problem | Severity |
|---|---|---|---|
| Step 3 | "A negative balance on an outside account" | "Outside account" is never introduced, and no example shows one. I could not picture the entries for a top-up | slowing |
| Step 3 | "400,000 new entries a day, 146 million a year. Modern Treasury ... says ... too slow" | The point (so we keep a balance copy) comes only by inference | minor |
| Step 4 code | "same hash: confirm, return result" | "confirm" means nothing until the "One trap" paragraph much later | slowing |
| Step 4 | "Check it in code and with a constraint on the requested amount" | Constraint on which table and column? The tables list has no requested amount | minor |
| Step 4 | "Use it if a rule spans rows you do not lock, such as ... for every transaction that touches those rows" | The trailing clause is detached from "Use it"; read it three times | slowing |
| Step 4 | "Have each commit wait for one of two standbys, or a failover can erase ... promote the standby that is furthest ahead, after reading both ... do not promote blind" | Standby, failover and promote are not taught and replication is not in "Before you start". "Read" both what? "Ahead" in what? These are rules asserted with no mechanism, and I could not act on them | blocking (with the next row) |
| Step 4 | "if that wait is cancelled, the commit still succeeds ... update the request row and commit again without the warning" | I could not work out what state the data is in, why a second commit proves anything about the first, what to change in the row, what to reply if the warning returns, or why this applies to repeats. "Cancelled" by whom, if a statement timeout does not end the wait? | blocking |
| Step 5 | "the provider's and, later, the links between machines", "in-transit" | Both are used before they are explained (step 7 and "At a hundred times") | slowing |
| Step 5 | "every debit of a wallet, and every credit to a customer ... A shop's posted" | Is a shop's account a wallet? I had to decide it is, for "cannot overdraw" to follow | slowing |
| Step 6 | "Change the hold from 'open' ... insert a hold row" | A holds table is not in step 3's list | minor |
| Step 7 | "Post it as paid" (text and picture) | Which accounts get which entries? The ledger's central job, and it is not shown for paid, failed or top-up | slowing |
| Step 7 | "after a saved 500, v1 returns the same 500, so look it up" | "Saved 500" and "v1" arrive with no setup | slowing |
| Step 7 | "A sweeper resumes rows left behind" | Sweeper is not explained: what it is and how it knows a row was left behind | minor |
| Step 7 | "Give it its own row, unique on the provider's id, and a separate posting path" | Its own row in which table? "A hold placed before is still honoured" leaves me guessing how, with a negative wallet | slowing |
| Step 8 | "A unique rule on that link, for full reversals only, stops a second one; a full reversal also raises the refunded total" | Three rules packed together; where the refunded total lives is not said | slowing |
| Step 8 | "Stripe says corrections go through a two-phase review and commit" | Dangling: what are the phases, and should I do it? | minor |
| Step 8 | "your dollar pool ... your euro pool" | Four entries are claimed but not listed; "pool" is new | slowing |
| Step 9 | "longer than any transaction may run ... not ended by that limit" | No time limit on transactions was ever set up, so "that limit" has nothing to point to | slowing |
| Step 9 | "a long-running read delays the database's cleanup of the busy `to_fold` table" | Why a read delays cleanup, and why that matters, is asserted only | minor |
| Step 10 | "strong serializability", "one core" | Unexplained; it is the only evidence offered for that design | minor |
| Step 10 and Sources | "release 0.16.30" against the source title "TigerBeetle 0.16.11" | Looks like a mistake to a reader | minor |
| What happened to others | "could cause the shortfalls people had been blamed for, and had done" | "Had done" what? Re-read twice | slowing |
| Ten times (going deeper) | "Two rows a payment" | Which two? (Shop and fee, I guess) | minor |
| Hundred times (going deeper) | "A shard that has one then carries"; "no first-party account of that split" | "One" and "account" are ambiguous on a page about accounts | slowing |
| Senior reviewer (going deeper) | "Who can write by hand?" | Two questions with little or no answer; no action follows | minor |

## Terms used before being explained, or never

entry (learning goals and step 2, explained in step 2's second paragraph and step 3); standby, failover, promote, synchronous replication (never); in-transit account (step 5, explained in step 7); links between machines (step 5); outside account (never clearly); sweeper; two-phase review; dollar or euro pool; snapshot; strong serializability; clearing accounts (step 9 and reading list, never).

## Check yourself

1. Mine: a conditional update and a unique idempotency key in one transaction. Matches.
2. Mine: entry plus `to_fold` row, since 231 is over 200 and no spending check is needed. Matches. Splitting the row would also work by step 5's own account, and the answer does not mention it.
3. Mine: a timeout was treated as failure and the money returned while the payout went through. Matches.

## Pictures (from source, not from screenshots)

- **Entries:** clear. Three rows summing to zero. Readable.
- **Design:** clear: one transaction, then the poster. "Note rows: to_fold" is cryptic. It does not show that fees go through the poster except as "own accounts". Readable.
- **Withdrawal:** the most useful one. The "Ask until final" box is a dead end: no arrow leads back to paid or failed. In the first box only one of the two lines of the sentence is bold. Readable.
- **Across shards:** clear and readable.

## Where I would stop

A reader in a hurry stops after step 5. What they have by then (entries, one transaction, key, conditional update, poster) is complete for internal payments and, as far as I can tell, consistent, but says nothing about the provider. I would be tempted to skip from "Losing a machine" to step 5.

## Layers

I could follow everything down to "How it fails" except the standby material in step 4. "Going deeper" mostly holds; the last paragraph of "At a hundred times" is where I slowed most.

## The three changes that would help most

1. Make the standby and cancelled-commit material in step 4 followable for someone who has not studied replication (say what standby and failover mean, what goes wrong, and why the second commit helps), or move it out of the main path.
2. Stop the visible text answering the drill: the failure table, mistakes list, Check yourself 2, summary and learning goals reveal `to_fold`, the busy fee account, in-transit and the timeout rule. Also give the 5 ms lock time in step 5's visible prompt so it can be attempted.
3. Show the entries for money crossing the edge (top-up, withdrawal sent, paid, failed), and introduce "outside account" and "in-transit" before they are used.
