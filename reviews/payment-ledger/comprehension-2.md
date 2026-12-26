PASS

# Comprehension review, round 2: A payment ledger

No blocking confusion from the top through "How it fails". My restatement and self-check answers match. No step attempt was given away when reading in order. There is visible spoiler text below step 10 (see "What is visible while the answers are hidden").

## Short answer, restated

Record every money movement as entries that add to zero and are never edited, keep a balance row as a rebuildable copy, and in one database transaction do the funds check, the debit and the request's unique key, updating busy unchecked accounts a moment later through a queue table. Talk to the provider only after committing "in transit", treat silence as unknown, post each outcome once, and check the books against your own entries and the provider's and bank's records.

## Drill: each prompt attempted before reading the step

| Step | My attempt, briefly | Answerable? | Given away before I got there? |
|---|---|---|---|
| 1 Requirements | Never: overspend, double post, lost payment. Late: shop totals, reports | Yes | No |
| 2 Estimates | About 46/s, 230/s peak; my own row sizes | Yes | No |
| 3 Data model | accounts, append-only entries, cached balance, idempotency table | Yes. I missed in-transit and outside accounts, which was a fair thing to learn | Mildly: "Your turn" 3 ("Which rows may change after they are written?") points at insert-only |
| 4 Exactly once | Conditional UPDATE, unique key, one transaction, read committed | Yes | No |
| 5 Busy rows | 200/s per row; the fee row fails; update it asynchronously or split it | Yes, using the busiest shop's share, which I only had from inside step 3 | No |
| 6 Holds | `held` column, no entry until capture | Yes | Slightly: the box label says "three moments", the prompt names two, so a third (expiry or release) is hinted |
| 7 Provider | Money stays pending, same key, webhooks, reverse with a new entry | Yes. The prompt asks only about a withdrawal, so I was never asked about top-ups or disputes, which take a large part of the answer | No |
| 8 Corrections | Reversing entries; per-currency accounts | Yes. "Rounding" is in the heading but the prompt asks nothing about it | No |
| 9 Proving | Zero-sum, balance against entries, reconciliation | Yes | No |
| 10 Alternatives | Balance column only; queue with one writer | Yes | No |

"Your turn" has nine questions and the worked answer has ten steps. Corrections, currencies and rounding (step 8) is not among the nine, so the 45 minutes on paper never ask for it.

## What is visible while the answers are hidden

All of this is below the step 10 box, so a reader who stops to attempt each step is not affected. On the phone the ten closed boxes take only about three screens, and one flick past them shows:

- "What happened to others": "A key tied to the thing being paid for" (step 4), "refuse repeats, and allow no quiet path that edits entries" (steps 1 and 3), "Our answer: step 9, daily".
- "Going deeper", fully open: `to_fold`, primary and standby, the request row, the saved message and link accounts (steps 4 and 5).
- "Check yourself" question 3 points at step 7's main trap.
- "What you can do now": "double-entry tables where entries are never changed and every balance can be rebuilt" (step 3).
- "Sources": the "Used for" lines and the "Our own reasoning" list name nearly every decision (insert-only entries, locking only limited accounts, `held` with no entries, in-transit account, read committed).

## Confusions

| # | Section | Words | Problem | Severity |
|---|---|---|---|---|
| 1 | Step 2, step 4, failure table | "start with one primary", "waits for a standby" | Both words are explained only in "Going deeper", after I needed them. "Before you start" gives me followers and failover. Step 4's "see Going deeper" also moves the mechanism for one of the "never" promises into the optional part | slowing |
| 2 | Step 3 | "a positive entry means the platform owes this account's owner more" and "A negative balance there means the provider is holding your money" | For the fee account the owner is the platform, so it owes itself. For the outside account, negative meaning "they hold my money" is backwards from instinct. I re-read it, and only the step 7 entries settled it | slowing |
| 3 | Step 3 | "deferred trigger" | Not explained; offered as an alternative I could not act on | minor |
| 4 | Step 4 | "lets only one insert win" | Not said what the repeat does while the first transaction is still open: does it wait, or find no old row to read? | minor |
| 5 | Step 4 | "changes two checked balances" | In a refund the customer side is a credit, so I did not see at once why it is "checked" | minor |
| 6 | Step 5, phone | poster code block | The two comment lines are cut off at the right edge ("sum t", "account-id orde"). These are the lines that say what the poster does after the delete | slowing |
| 7 | Step 7 | "And 'accepted' is not 'paid'" | Dropped in with no context: who says accepted, and when? | minor |
| 8 | Step 7 | "unknown" to "paid" or "failed"; "paid" to "returned" | The row's states are never listed. When a withdrawal row becomes "unknown" is not said, and "failed" after "paid" is renamed "returned" | minor |
| 9 | Step 7 | "a state change on the dispute row" | No dispute row in the table list; I worked out that it is a `provider_ops` row | slowing |
| 10 | Step 9 | "with the day taken from the database clock ... close a day well after midnight ... recompute a closed day again later" | The problem being solved is never stated (an entry dated one day that commits after the day is closed?). I had to reconstruct it. One dense paragraph covers four separate measures | slowing |
| 11 | Mistakes | "Sharding by customer to cure a busy account, which is on the other side." | Too compressed. Other side of what? "Shards" is also defined only later | slowing |
| 12 | Failure table | "Wait for a standby" | Could mean wait at commit time, or wait after the primary dies | minor |
| 13 | What happened to others | "step 9, daily" | Step 9 never says how often; only the failure table says "Daily check" | minor |
| 14 | Going deeper | "Suppose the wait for a standby is cancelled: in our test on PostgreSQL 16, by `pg_cancel_backend`, while a statement timeout did not end it." | The sentence does not parse on first reading | slowing (does not count) |
| 15 | Going deeper, 10x | "targeted 1,200 a second, not a ceiling" | I guessed: it was a chosen target, not the measured maximum | slowing (does not count) |

## Terms used before explained, or never explained

- primary, standby (used in steps 2 and 4, defined in Going deeper)
- shards, sharding (used in Mistakes, defined at "At a hundred times")
- deferred trigger (never)
- settlement report (never; guessable)
- card dispute (never; plain enough)

## Check yourself

1. Mine: one transaction with a conditional debit and a unique (caller, key). Match.
2. Mine: the charity row would take up to 231 a second against a limit of 200, and needs no funds check, so entry plus `to_fold` row. Match. "What do you check" was unclear to me (the row rate? the customer's funds for the extra 0.10?); the answer never says "check" at all.
3. Mine: silence treated as failure, or a forged or unchecked "failed" webhook. Match on the first. The answer gives only one cause, though step 7 itself names the unsigned webhook as another.

## Pictures

- Payment as entries: three signed rows summing to zero. Clear and readable.
- Design (poster): the inside of the outline commits together, the poster updates balances afterwards. Readable. The customer's balance is changed in the first box, which the picture shows well enough.
- Withdrawal outcomes: commit, call, three results, and late failure. Readable, and the dashed paths help. It is the best of the four.
- Across shards: each side sums to zero and the link accounts cancel. Readable.
- None is blank in the screenshots. The failure table is readable but its third column runs past the right border of its box.

## Where I would stop

After "What happened to others". By then I had a design I could build. The one gap is durability: "An acknowledged payment lost when a machine dies" is listed as never, and the cancelled-wait case that breaks it sits in "Going deeper", with only a one-line pointer in step 4.

## Layers

Everything down to and including "How it fails" can be followed. "Going deeper" slowed me at the cancelled wait (confusion 14) and did not lose me after that; the shard arithmetic and picture are clear.

## Three changes that would help most

1. Keep answer content out of sight while the steps are closed: at least "Going deeper" and the lessons in "What happened to others", which currently state decisions in plain view.
2. Explain primary and standby where they first appear (step 2 and step 4), and say in a sentence there what goes wrong and where it is handled.
3. Rewrite the day-closing paragraph in step 9 to state the problem first, and fix the clipped comment lines in the poster code on a phone.
