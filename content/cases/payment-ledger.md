---
title: "A payment ledger"
slug: payment-ledger
type: case-study
stage: case-studies
learned:
  - "Design double-entry tables where entries are never changed and every balance can be rebuilt."
  - "Stop double spending and double posting, and find the account row that will not keep up."
  - "Handle a provider call with no answer, and reconcile your books against theirs."
summary: "Design the ledger behind a payments app: double entry, safe concurrent spending, rows under load, silent provider calls and reconciliation, with every number worked through."
minutes: 21
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/payment-ledger/fact-check-3.md
comprehension: pass       # round 2, 2026-12-26, reviews/payment-ledger/comprehension-2.md
last_reviewed: 2026-12-26
---

# A payment ledger

## The brief

Design the **ledger** for a payments app: the record of who has how much
money, and why.

Customers keep a balance, top up by card, pay shops and withdraw to a
bank. You take a fee on each payment. An outside **payment provider** moves
money in and out. Shops can reserve money before taking it.

Say 10 million customers, 100,000 shops and 4 million money transactions a
day, with peaks five times the average.

Nobody may spend money they do not have. Every balance must be explainable
years later.

Out of scope: card networks, fraud, tax, accounting rules, exchange pricing.

## Before you start

- [What does a transaction promise?](../blocks/transactions.md) Isolation
  levels and lost updates.
- [How do you make a retry safe?](../decisions/idempotency.md) Idempotency
  keys.
- [How do you change two systems at once?](../decisions/cross-service-transactions.md)
  Saving a message with the change.
- [Should you copy data to make reads fast?](../decisions/denormalise.md)
  Keeping a derived value in step.
- [How do copies of data stay in step?](../blocks/replication.md) Followers
  and failover.
- [How is data split across machines?](../blocks/partitioning.md) Needed for
  the scaling part.

## Your turn

Spend 45 minutes with paper before reading on. Write an answer to each.

1. What must never happen? What may be a few seconds late?
2. What are the average and peak rates, and the storage after seven years?
   Guess row sizes and balance reads.
3. What tables do you keep? Which rows may change after they are written?
4. Two payments from one balance arrive together, and one of them is sent
   twice. What exactly stops harm?
5. Is there any single row that your peak rate cannot get through?
6. A shop reserves 40 and later takes 35. What do you write, and when?
7. You ask the provider to send 100 to a bank, and no reply comes. What
   does the balance show, and what if the money comes back next week?
8. A fee was wrong, and some shops use another currency. What do you
   write, and where do you round?
9. How would you find out that your books are wrong?
10. Which other design did you reject, and why?

## A worked answer

One good design, not the only one. Decide each step, then open it.

### Step 1: requirements

Decide which promises are absolute and which can bend.

<details>
<summary>The promises, sorted by what may be late</summary>

**Never, at any load:**

- A transaction that creates or destroys money.
- A wallet spent below zero by your own system, say by two requests racing.
  A bank can still take money back later; you record that, not refuse it.
- One request, or one piece of news from outside, posted twice.
- A record of money that is edited or deleted.
- An acknowledged payment lost when a machine dies.

**May be a few seconds late:** money arriving in a shop's balance, the
totals of your own accounts, and reports.

**May take days:** agreement with the provider and the bank, so you check
against them afterwards.

</details>

### Step 2: estimates

Work out the rates and the storage, and say what each number decides.

<details>
<summary>Rates, storage and reads, with the arithmetic</summary>

Inputs from the brief: 4,000,000 transactions a day, peak 5 times the
average. A day is 86,400 seconds.

- Average: 4,000,000 ÷ 86,400 = 46.3 a second.
- Peak: 46.3 × 5 = 231 a second.

A transaction is made of **entries**, one for each account whose balance it
changes. Suppose 3 on average: payer, shop and fee.

- Entries: 4,000,000 × 3 = 12 million a day, 694 a second at peak.

For storage, suppose 250 bytes for each entry with its indexes, and 500
bytes for everything else about one transaction.

- Entries: 12,000,000 × 250 bytes = 3 gigabytes (GB) a day.
- The rest: 4,000,000 × 500 bytes = 2 GB a day.
- Total: 5 GB a day, before replicas and backups. A year is
  5 × 365 = 1,825 GB.
- Seven years: 1,825 × 7 = 12,775 GB, about 12.8 terabytes (TB).

Suppose 10 balance reads for each transaction: 231 × 10 = about 2,300 reads
a second at peak.

**What they decide.** 231 a second is modest: start with one **primary**,
the database server that takes the writes
([replication](../blocks/replication.md)).
History is what grows.

</details>

### Step 3: the data model

Decide what you store, what a balance is, and which rows may ever change.

<details>
<summary>Our tables and the money rule</summary>

Every movement of money is written as entries that add to zero: **double
entry**.

The sign here: a positive entry means the platform owes this account's owner
more. Besides
wallets, you have accounts of your own: fees; **in-transit**, for money sent
towards a bank and not yet confirmed; and one **outside account** per
provider, for what it holds for you. A negative balance there means the
provider is holding your money. A payment of 25.00 with a 0.30 fee looks
like this.

![One payment as three entries in one transaction. The customer's account changes by minus 25.00, the shop's by plus 24.70 and the fee account by plus 0.30. The three add to exactly zero, so no money is made or lost.](../assets/payment-ledger/a-payment-as-entries.svg)

*Our own example amounts.*

The tables:

- **accounts**: wallets and your own, each in one currency.
- **ledger_txns**: what happened, when, and a link to any transaction it
  corrects.
- **entries**: transaction, account, currency, signed amount. **Insert
  only.**
- **balances**: per account, `posted` (the sum of entries) and `held`
  (reserved).
- **requests**: each request's key, amount and result.
- **holds**: amount, state and expiry.
- **provider_ops**: one row per movement with the outside, with our
  reference, the provider's id and a state.

**Entries are the truth. A balance row is a copy** kept for speed and for
the spending check, and you can rebuild it from entries. Suppose the busiest shop takes a tenth of
payments: 400,000 new entries a day, 146 million a year. Modern Treasury, which sells a ledger service, says summing on read is too
slow at tens or hundreds of thousands of entries per account. So keep the
copy.

**One function writes entries** and refuses any that do not add to zero in
each currency. PostgreSQL has no simple column check for this; put it in one
function (or a deferred trigger). Deny the application's role any update or
delete on entries.

</details>

### Step 4: one payment, exactly once

Decide what stops two payments spending the same money, and what a repeat of
a request does. Name your isolation level.

<details>
<summary>The transaction, statement by statement</summary>

Everything below happens in **one database transaction**, in PostgreSQL at
its default level, **read committed**. The 2500 is 25.00, counted in cents.

```text
refuse unless amount > 0 and the caller
  may act for this wallet
BEGIN
  INSERT request (caller, key, hash)
    ON CONFLICT DO NOTHING
  -- nothing inserted? read old row:
  --   same hash: return its result
  --   different hash: refuse
  UPDATE balances
     SET posted = posted - 2500
   WHERE account = :customer
     AND posted - held >= 2500
  -- no row changed? save "declined",
  --   COMMIT, stop
  INSERT the ledger_txn and entries
  save "done" on the request
COMMIT
```

**The double spend.** The check and the subtraction are one statement. A
second payment waits for the first to commit, then PostgreSQL checks the
condition again on the new row. Reading the balance into your code, checking it and writing
it back would let both pass: a **lost update**.

**The repeat.** A unique rule on (caller, key) lets only one insert win. The
caller makes the key once and sends it on every attempt. The **hash** is a
short value worked out from the request's contents, so a key reused for
something different is refused. The key, the debit and the entries commit
together or not at all.

Declines are saved too, or a late repeat could succeed after a "no".

**Amounts must be positive.** A payment of -25.00 would pass
`posted - held >= -2500` and pay the payer. Check it in code, and with a database constraint on the amounts in
`requests` and `holds`.

**Two locked rows.** A refund or a wallet-to-wallet transfer changes two
checked balances. Lock both rows first, with `SELECT ... FOR UPDATE`, always
in account-id order, so two transfers cannot each hold what the other
needs. That is a **deadlock**.

**Why not serializable?** It works, but you must retry refused transactions,
and here each rule concerns one row. Use it when a rule spans rows you do not lock, such as a limit across all of
one person's wallets. Then every transaction touching those rows must use it.

**Losing the machine.** Each commit waits for a **standby**, a
server copying the primary, unless the wait is cancelled; see Going deeper.

</details>

### Step 5: the busy rows

Suppose a payment holds a row's lock for 5 milliseconds, and the busiest
shop takes a tenth of payments. Decide how every
balance row is kept up to date, and test that against the peak rate.

<details>
<summary>The arithmetic, and what we do about it</summary>

A row lock lasts until commit. At 5 milliseconds, one row allows at most 1,000 ÷ 5 = 200 changes a second.

- A customer: 4,000,000 ÷ 10,000,000 = 0.4 transactions a day. No contention.
- The busiest shop, a tenth of peak: 23 a second. Fine.
- The fee account, in every payment: up to 231 a second. **More than 200.**

So updating the fee balance inside the payment would queue every payment at
peak. The fee account needs no spending
check, which is the way out.

**Write the entry now, update the balance just after.** The payment inserts
its entries and adds a row to a `to_fold` table for each balance to be
updated later, all in the same transaction. A separate **poster** program
folds those rows into balances in batches.

```text
BEGIN
  DELETE FROM to_fold WHERE id IN
    (SELECT id FROM to_fold
      ORDER BY id LIMIT 5000)
    RETURNING account, amount
  -- in outline: sum per account, add
  -- to its balance, in id order
COMMIT
```

Delete and update commit together, so each row is counted exactly once, even
after a crash. Do not track progress by "the last id folded": ids are handed
out before commit, so a lower id can appear after you have passed it.

While a batch comes back full, the poster starts the next at once; otherwise
it waits a second. The fee row then changes about once a second, not 231
times.

![The design. A request reaches the ledger service. One database transaction checks and lowers the customer's balance, inserts the entries and notes which balances are still to update. A poster then adds those amounts to shop balances and the platform's own accounts, in batches.](../assets/payment-ledger/design.svg)

*The part inside the outline commits as one.*

**The rule for what may lag.**

- **At once:** every debit of a wallet, a customer's or a shop's, and every
  credit to a customer.
- **Through `to_fold`:** credits to shops, and every change to an account
  with no spending check, such as fees, in-transit and outside accounts.

So a shop's `posted` can be lower than the truth, never higher. A shop
withdrawal may be refused for a moment, and cannot overdraw. For an exact
figure, one query adds `posted` to that account's rows still in `to_fold`. A
single statement sees one moment, so it counts nothing twice.

**The close rival: split the fee row.** Update one of 10 fee rows, picked at
random, inside the payment: 10 × 200 = 2,000 a second, with no poster and no
lag. But a balance becomes a sum, and you must split each busy account and
hold more locks. If fees were your only busy account, take it. `to_fold` wins
here because one mechanism covers every account listed above. Modern
Treasury, too, locks only limited accounts.

</details>

### Step 6: holds

A shop reserves 40.00 now and takes 35.00 tomorrow. Decide what each moment
writes.

<details>
<summary>What each of the three moments writes</summary>

A **hold** reserves money that has not moved yet.

- **Place.** In one transaction: raise `held` by 4000, only if
  `posted - held >= 4000`, and insert a hold row with an expiry time.
  Available is now 40.00 less. No entry is written.
- **Capture.** Change the hold from "open" to "captured", only if it is still
  open, not expired, and at least as large as the capture. Lower `posted` by
  3500 and `held` by 4000, and post the entries. The other 5.00 is free
  again.
- **Release or expiry.** Change "open" to "released" and lower `held`.

When a capture and the expiry job race, only one finds the hold open.

</details>

### Step 7: money through the provider

A customer withdraws 100.00. You call the provider and hear nothing. Decide
what the books say now, how you learn the truth, and what happens if the
money comes back.

<details>
<summary>The order of writes, and the kinds of news</summary>

First commit what you intend to do: move 100.00 from the wallet to
**in-transit**, and save a `provider_ops` row with a reference you made. Only then call the
provider, sending that reference as its idempotency key.

![A withdrawal. First one transaction moves 100.00 from the wallet to an in-transit account. Then the provider is called. If it says paid, the money is posted as paid. If it says failed, it returns to the wallet. Otherwise it stays in transit while you ask again. A payout reported paid can still fail days later, and then a new entry returns it to the wallet.](../assets/payment-ledger/withdrawal-outcomes.svg)

The entries:

```text
top-up succeeds
  outside -100   wallet +100
withdrawal sent
  wallet -100    transit +100
says paid
  transit -100   outside +100
says failed
  transit -100   wallet +100
paid, then failed
  outside -100   wallet +100
```

**A timeout is not a failure.** The provider may have paid. Stripe tells its
callers to treat a server error as an unknown result, and not to retry under
a new key until they have found out. And "accepted" is not "paid".

To find out:

- **Send it again with the same key**, with growing waits
  ([timeouts and retries](../decisions/timeouts-and-retries.md)), only while
  the provider remembers the key: at least 24 hours in version 1 of Stripe's
  interface. That version also saves a server error (a 500) under the key and
  repeats it. So resending settles a lost reply; after a saved error, look it
  up.
- **Listen for webhooks**, calls the provider makes to you. Check the
  signature, or anyone can send you "failed" and be refunded a paid
  withdrawal. Stripe signs each one, with a timestamp against replays. They
  can arrive twice and out of order.
- **Look it up** by your reference. "No record" may only mean not yet.
- **After the window, do not resend.** Settle it from the provider's records.

A **sweeper**, a job that looks for rows unfinished after a few minutes,
resumes those a crash left behind, under the same 24-hour limit.

**Each piece of news posts once.** The row's state changes by a conditional
update, in the same transaction as the entries: "unknown" to "paid" or
"failed". A repeat finds nothing to change.

**"Paid" is not final.** Stripe says some payouts that fail show "paid"
first and change to "failed" within 5 business days. So "paid" to "returned"
posts a new transaction crediting the wallet.

**Top-ups follow the same rules.** Create the row first, credit the wallet
only when its state changes from "pending" to "succeeded", and keep both ids
unique. A repeated webhook and a poll then credit once.

**Money can be taken back.** A card dispute, usually within 120 days, or a
returned bank debit can reverse a top-up that has been spent. That debit
must not be refused. Give each its own
`provider_ops` row, unique on the provider's id, and a
separate posting path, without the funds check, open only to named kinds of
transaction. The wallet goes negative, so new payments are refused, and the
debt is visible. A dispute won is one more credit, posted once by a state change on the
dispute row. A hold placed earlier can still be captured, taking the wallet further
below zero.

</details>

### Step 8: corrections, currencies and rounding

A fee was wrong last week, and some shops are paid in another currency.
Decide how both are written.

<details>
<summary>How each is written</summary>

**Corrections are new transactions.** To undo one, post its entries with the
signs flipped, link it to the original, and record who and why. A unique rule
stops a second full reversal.

**Part refunds** need a refunded total beside each payment, raised only while
it stays within the amount paid. A full reversal raises it to the whole
amount.

A correction that takes back spent money uses the forced path of step 7.

**Money is an integer** in the smallest unit, with its currency;
floating point is inexact. Decimals vary: TigerBeetle's
examples give yen 0, US dollars 2, Kuwaiti dinars 3, and providers have
special cases.

**Round once, then subtract.** A 1.5% fee on 1,999 cents is 29.985 cents.
Round it to 30 by a written rule, and give the shop 1,999 − 30 = 1,969.
Never round both sides separately. To split 100 three ways, post 34, 33 and
33.

**Entries add to zero in each currency, separately.** So a conversion needs
four, using an account of yours in each currency. Say the rate is 0.9:

```text
customer   -10.00 USD
your USD   +10.00 USD
your EUR    -9.00 EUR
shop        +9.00 EUR
```

Store the rate on the transaction.

</details>

### Step 9: proving the books are right

The code has passed its tests. Decide what would tell you it is wrong anyway.

<details>
<summary>The checks we run</summary>

**Inside:**

- Every transaction adds to zero in each currency.
- Each balance row plus its `to_fold` rows equals the sum of its entries,
  and `held` equals the sum of the account's open holds.
- The in-transit account should drain to zero. Anything older than a day is
  a named withdrawal that needs an answer.

Summing seven years is too slow, so save each account's total per day. The
risk is a transaction that commits after its day was summed. So take the day
from the database clock, limit how long any transaction may run, and close a
day well after midnight, later than that limit. A commit stuck waiting for a standby is not
ended by that limit, so recompute a closed day again later. Check one account
at a time, each on one snapshot, because PostgreSQL keeps old row versions while a running read might need
them, so a long check lets deleted `to_fold` rows pile up.

**Outside**, which is **reconciliation**: match the provider's settlement
report and the bank statement to your records by reference. Each line is
**matched**, **theirs and not ours**, **ours and not theirs**, or **differing
in amount**, often a fee you did not book. Gaps are fixed with new entries.

</details>

### Step 10: the designs not chosen

Name at least two other designs and when each would be the right one.

<details>
<summary>The alternatives, compared</summary>

**One balance column, no entries.** Fastest, but it cannot say why a balance
is what it is.

**Entries only, balance summed on read.** Right while accounts hold hundreds
of entries. It loses on the busiest shop, and the spending check would still
need something to lock.

**A queue in front of one writer.** Requests wait in a
[queue](../blocks/queues-and-logs.md) and one program applies them in order,
in batches. It can still answer "paid" or "declined" within milliseconds if
the caller waits, and it wins when many requests fight over the same
accounts. It loses here on parts: the writer needs a failover that never
leaves two running, and a lost reply still needs the idempotency key. One
database transaction does the job at 231 a second.

**A ledger database such as TigerBeetle.** Debits, credits and holds are
built in, with about 8,000 transfers in a request and no row locks, since all
writes pass through one processor core. It can win where contention is high. In
2025 Jepsen, a testing project that TigerBeetle paid, tested it and found
that by release 0.16.30 it appeared to meet its promise of strong
serializability, the strictest ordering guarantee. It loses here
because 231 a second does not need it, and you would run a second database.

</details>

## Where designs go wrong

<details>
<summary>Mistakes and production failures (open after the steps)</summary>

**Mistakes in the exercise**

- **Checking, then writing, in two steps.** Both pass.
- **Treating a timeout as a failure**, or "paid" as final.
- **Sharding by customer to cure a busy account**, which is on the other side.

**How this one fails in production**

| What breaks | How it shows | Defence |
|---|---|---|
| Poster stops | `to_fold` grows; shops cannot withdraw new money | Alert on the oldest row's age |
| A balance row drifts | Daily check disagrees with entries | Stop paying out from it, rebuild, find the writer |
| Provider goes down | In-transit total climbs | Pause new withdrawals; keep old ones unknown |
| Webhooks stop | Unknown rows age | Poll; reconcile |
| A retry arrives under a new key | Two postings for one intent | Fix the caller; reverse the extra one |
| Primary dies | Recent commits missing on the new one | Wait for a standby; promote the right one |

</details>

### What happened to others

<details>
<summary>Three published accounts</summary>

**A duplicate check based on time.** Cobot, a software company, wrote in 2012
that an old server left running after a migration ran the nightly charging
job alongside the new one. The provider by default rejected repeats only
within 2 minutes, so some cards were charged twice.

**A repeated record.** In 2019 the High Court of England and Wales found
that bugs in Horizon, the Post Office's branch accounting system, could cause the shortfalls people had been blamed for, and that this had
happened. The technical
appendix describes one where pressing enter again recorded a cash transfer
again: a branch sending £8,000 recorded £32,000. The court also found that
the supplier's staff could change branch data without the branch knowing.

**Records that did not match the bank's.** The US Consumer Financial
Protection Bureau alleged in 2025 that the records of Synapse, a company that
tracked which customer owned what in partner banks, showed more money than
the banks held. These are allegations.

</details>

## Going deeper

### When the database machine dies

<details>
<summary>What a failover can lose</summary>

The [replication step](../blocks/replication.md) showed a leader holding its
answer until a follower has the change on disk. PostgreSQL calls them
**primary** and **standby**, and **failover** makes a standby the new primary.

**Two standbys.** Let either one confirm, so one dead standby does not stop
payments. A confirmed payment may then be on only one. So at failover, check
how much of the primary's log each has received, and promote the one with
more. If you cannot check one, wait.

**A cancelled wait.** Suppose the wait for a standby is cancelled: in our
test on PostgreSQL 16, by `pg_cancel_backend`, while a statement timeout did
not end it. The payment is then committed on the primary, but maybe on no
standby. The client still gets `COMMIT`, with a warning, "canceling wait for
synchronous replication". Treat the warning on any commit as unknown: confirm
it before you answer "paid" or call the provider.

Instead, make one more small write, say a counter on the request row, and
commit. The log is copied in order, so when this commit is confirmed without
the warning, the standby has the payment too. If it warns again, answer
"still processing"; the caller retries with the same key. Do the same before
repeating a stored answer.

</details>

### At ten times the traffic

<details>
<summary>The numbers again</summary>

40 million a day: 2,315 transactions and 6,944 entries a second at peak. Storage is 50 GB a day, or 50 × 365 × 7 =
127,750 GB, about 128 TB over seven years.

- **The history moves first.** Older entries go to cheaper storage, as Uber did.
- **One primary is now in doubt.** Modern Treasury's 2024
  load test targeted 1,200 a second, not a ceiling. Test past 2,315.
- **The busiest shop reaches 231 a second**, over one row's 200. The poster
  already takes its credits.
- **The poster has more to do.** The shop and fee rows, two a payment, make
  4,630 a second.
  Suppose a batch of 5,000 takes 200 milliseconds: 25,000 a second if run
  back to back. After a 10 minute stop, 4,630 × 600 = 2.8 million rows wait,
  and drain in 2,778,000 ÷ (25,000 − 4,630) = 136 seconds.

</details>

### At a hundred times

<details>
<summary>Splitting the accounts</summary>

400 million a day is 23,148 a second at peak, 500 GB a day. Now you split the
accounts across machines, called **shards**, by account owner. See
[when to split a database](../decisions/shard-a-database.md).

A payer and a shop are usually on different shards, and no single local
transaction covers both. Our design: each shard stays balanced by itself,
using an account that stands for "the other shard". These have no spending
check, so they go through `to_fold` too.

![A payment across two shards. On the payer's shard one transaction takes 25.00 from the customer, adds it to a to-shard-B account and saves a message. The message is delivered to the shop's shard, where one transaction takes 25.00 from a from-shard-A account and gives it to the shop. Each shard adds to zero, and the two link accounts should cancel.](../assets/payment-ledger/across-shards.svg)

*Fee left out for clarity. Our own design.*

The message is saved with the debit and delivered until accepted. The
receiving shard records the transaction id under a unique rule, so a repeat
does nothing, and it must never refuse: the payer's commit already made the
payment final. A lasting difference between the two link accounts is a lost
or stuck message.

Count the work. A split payment is two local transactions, so about 46,300 a
second in all. Suppose a shard can carry 2,000, and plan to use 50 to 70% of
that: 1,000 to 1,400. That is 34 to 47 shards. Take 40: 46,300 ÷ 40 = 1,157
each, or 58%.

The busiest shop alone receives 2,315 a second, more than one shard can
take. Give it 10 accounts on 10 shards, 231 a second each. A shard hosting one of those accounts then carries about (46,300 − 2,315) ÷ 40 + 231 = 1,331, or 67%. A payout
or refund must then check each part. We found no company's own description of that split, so test it as your own
idea.

</details>

### What a senior reviewer pushes on

<details>
<summary>One question</summary>

- **Who can edit the database directly?** Append-only is only as strong as
  the most powerful login, so limit those and log them.

</details>

## Check yourself

<details>
<summary>1. What stops two payments spending the same money, and a repeat posting twice?</summary>

One transaction holds it all: a conditional update that subtracts only if
enough is available, and a unique idempotency key saved with the entries.

</details>

<details>
<summary>2. You add a 0.10 charity donation to every payment, all into one account. How do you post it, and why?</summary>

As an entry plus a `to_fold` row. Updating that balance inside each payment
would cap at 200 a second. It needs no spending check, so it may lag. Splitting it into several rows
would also work.

</details>

<details>
<summary>3. After a week of trouble at your provider, one customer has more money in total than they should. What do you check first?</summary>

Withdrawals returned to the wallet although the bank was paid. Either "no
answer" was treated as failed, or an unchecked "failed" message was accepted.
Without a clear answer, the money stays in transit.

</details>

## Read or watch next

- **Ilya Ganelin, Stripe's Ledger** (14 minutes). How Stripe checks its books.
  [Read](https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement)
- **Square, "Books"** (8 minutes). A small double-entry schema.
  [Read](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/)
- **Stripe, advanced error handling.** When you do not know what happened. [Read](https://docs.stripe.com/error-low-level)
- **Modern Treasury, How to Scale a Ledger, Part VI.** Balance copies, locks
  and drift, from a vendor.
  [Read](https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-vi)
- **Joran Dirk Greef, QCon talk** (50 minutes, transcript). Row locks, from a
  database seller. We read part.
  [Talk](https://www.infoq.com/presentations/redesign-oltp/)

## Sources

All read on 26 December 2026. For talks we read transcripts and watched
nothing.

| Source | Access | Used for |
|---|---|---|
| Ilya Ganelin, [Ledger: Stripe's system for tracking and validating money movement](https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement), 2024 | full text read; figures not seen | Stripe's ledger and its checks |
| Łukasz Strzałkowski, [Books, an immutable double-entry accounting database service](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/), Square, 2019 | full text read; diagrams not seen | Square's table design |
| Modern Treasury, [Design a ledger for concurrency and high volume](https://docs.moderntreasury.com/ledgers/docs/handle-concurrency) | full text read | Busy accounts |
| Matt McNierney, [How to Scale a Ledger, Part V](https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-v), 2023, updated 2025 | full text read | Currencies and where rules live |
| Matt McNierney, [How to Scale a Ledger, Part VI](https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-vi), 2023, updated 2025 | full text read | Balances, drift and keys |
| Modern Treasury, [How we built Ledgers for high throughput](https://www.moderntreasury.com/journal/behind-the-scenes-how-we-built-ledgers-for-high-throughput), 2024 | partial read: opening through the cells section | A load test; queues |
| Piyush Patel and others, [How Uber migrated financial data from DynamoDB to Docstore](https://www.uber.com/us/en/blog/dynamodb-to-docstore-migration/), 2021 | full text read; figures not seen | Older data |
| TigerBeetle, [documentation](https://docs.tigerbeetle.com/single-page/) | partial read: hot accounts, sharding, performance, amounts and asset scale | That database; decimals |
| Kyle Kingsbury, [Jepsen: TigerBeetle 0.16.11](https://jepsen.io/analyses/tigerbeetle-0.16.11), 2025 | partial read: summary, data model, timeouts and retries | The independent test and who paid |
| Stripe, [Idempotent requests](https://docs.stripe.com/api/idempotent_requests) | partial read: the idempotent requests section | Its key rules |
| Stripe, [Advanced error handling](https://docs.stripe.com/error-low-level) | full text read: error, retry and idempotency text | Calls with no clear result |
| Stripe, [Webhooks](https://docs.stripe.com/webhooks) | partial read: retries, ordering, duplicates, signature verification and replay | Provider messages |
| Stripe, [Payout object](https://docs.stripe.com/api/payouts/object) | partial read: the status field | Payout states |
| Stripe, [Receive payouts](https://docs.stripe.com/payouts) | partial read: payout failures, negative payouts, timing | Payout failures and timing |
| Stripe, [How disputes work](https://docs.stripe.com/disputes/how-disputes-work) | partial read: debit, timeline, outcomes | Card disputes |
| Stripe, [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit) | partial read: opening and disputes | Bank debits |
| Stripe, [Supported currencies](https://docs.stripe.com/currencies) | partial read: minor units and special cases | Special cases |
| Stripe, [Payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation) | partial read: opening section | Matching a settlement to its transactions |
| Brandur Leach, [Implementing Stripe-like idempotency keys in Postgres](https://brandur.org/idempotency-keys), 2017 | partial read: opening, atomic phases, recovery points, outside changes | Calls to outside services |
| PostgreSQL 19, [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | partial read: levels, read committed, repeatable read, serializable | Isolation levels |
| PostgreSQL 19, [Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html) | partial read: row locks and deadlocks | Row locks |
| PostgreSQL 19, [Numeric types](https://www.postgresql.org/docs/current/datatype-numeric.html) | partial read: integer, numeric, floating point | Inexact floating point |
| PostgreSQL 19, [Routine vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html) | partial read: recovering disk space; read by the fact checker | Cleanup of old rows |
| Joran Dirk Greef, [Redesigning OLTP](https://www.infoq.com/presentations/redesign-oltp/), QCon 2023 | partial read: network protocol, row locks and hot accounts in the transcript | Row locks in payments |
| Alex, [Post mortem: payment processing incident](https://blog.cobot.me/post-mortem-payment-processing-incident/), Cobot, 2012 | full text read | The double charges |
| [Bates and others v Post Office Ltd (No 6)](https://www.judiciary.uk/wp-content/uploads/2022/07/bates-v-post-office-judgment-1.pdf), High Court, 2019 | partial read: the Horizon issues and answers to 1, 10 and 11 | Bugs causing shortfalls; changes to branch data |
| [Technical appendix to the same judgment](https://www.judiciary.uk/wp-content/uploads/2019/12/bates-v-post-office-appendix-1.pdf), 2019 | partial read: the bug table and bugs 1, 2 and 4 | The repeated cash transfer |
| US CFPB, [complaint against Synapse](https://files.consumerfinance.gov/f/documents/cfpb_synapse-financial-technologies_complaint_2025-08.pdf), 2025 | partial read: introduction, records and shortfall passages | The alleged mismatch |

**Our own reasoning, not taken from a source:**

- Every input in the brief and the estimates, the row sizes and the 5
  millisecond lock time, and all arithmetic on them.
- The sign convention, the table layout and the pseudocode.
- The way balances are updated later, the warning about tracking the last id, the
  rule for what may lag, the one-query exact balance and the split fee rows.
  The idea of not locking unlimited accounts is Modern Treasury's.
- Our test of a cancelled wait on PostgreSQL 16, two standbys, which one to
  promote, and updating
  the request row before replying.
- The card top-up rules, the forced posting path and negative wallets, and
  posting "returned" as a new transaction.
- The four reconciliation lists.
- Saving declined requests; holds as a `held` column with no entries; the
  in-transit account; the conditional state change on a withdrawal.
- Choosing read committed, and when serializable is better; positive amounts.
- The refund total per payment, rounding once, and daily account totals.
- The failure table.
- The two-shard design with link accounts, the shard count, and splitting a
  busy shop into several accounts. We found no first-party description of
  either.
- Why each alternative loses here.
