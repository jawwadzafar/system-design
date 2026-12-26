# Payment ledger: written sources

Researched 2026-12-26. Case study (step: "A payment ledger").
Brief: design the ledger behind a payments product. In scope: double entry,
immutable entries, balances, holds, idempotency, external providers with
unknown outcomes, reconciliation, scaling. Out of scope: card-network
protocols, fraud, accounting standards, currency-exchange pricing.

Method: pages were fetched with curl's default client name and read as text
extracted from the HTML or PDF. No summarising tool's digest of a page
supports a claim. Search-result summaries were used only to find addresses.
Robots files were checked first.

## Source access log

"Read" levels follow `docs/sources.md`. All addresses opened 2026-12-26.

| ID | Source (author, year, URL) | Access and what was read |
|---|---|---|
| S1 | Ilya Ganelin, "Ledger: Stripe's system for tracking and validating money movement", Stripe, 2024-02-16, https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement | `full text read` (figures not seen) |
| S2 | Stripe (Brandur Leach), "Designing robust and predictable APIs with idempotency", 2017-02-22, https://stripe.com/blog/idempotency (served as /ae/blog/) | `full text read` |
| S3 | Stripe API reference, "Idempotent requests", https://docs.stripe.com/api/idempotent_requests | `partial read`: the idempotent requests section |
| S4 | Stripe docs, "Advanced error handling", https://docs.stripe.com/error-low-level | `full text read` of the page's error, retry and idempotency text |
| S5 | Stripe docs, "Webhooks", https://docs.stripe.com/webhooks | `partial read`: retries, event ordering, duplicate events (located by search within the text) |
| S6 | Stripe docs, "Supported currencies", https://docs.stripe.com/currencies | `partial read`: minor units, zero-decimal and special cases |
| S7 | Stripe docs, "Place a hold on a payment method", https://docs.stripe.com/payments/place-a-hold-on-a-payment-method | `partial read`: opening and authorization validity windows |
| S8 | Stripe docs, "Payout reconciliation report", https://docs.stripe.com/reports/payout-reconciliation | `partial read`: opening section only |
| S9 | Łukasz Strzałkowski, "Books, an immutable double-entry accounting database service", Square, 2019-10-16, https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/ | `full text read` (diagrams not seen) |
| S10 | Piyush Patel and others, "How Uber Migrated Financial Data from DynamoDB to Docstore", 2021-11-10, https://www.uber.com/us/en/blog/dynamodb-to-docstore-migration/ | `full text read` (figures not seen) |
| S11 | Aakriti Singla, Simon Wu, "Revolutionizing Money Movements at Scale with Strong Data Consistency", Uber, 2020-10-02, https://www.uber.com/us/en/blog/money-scale-strong-data/ | `full text read` (figures not seen) |
| S12 | Modern Treasury docs, "Design a Ledger for Concurrency & High Volume", https://docs.moderntreasury.com/ledgers/docs/handle-concurrency | `full text read` |
| S13 | Modern Treasury docs, "Ledger Transaction Status & Balances Explained", https://docs.moderntreasury.com/ledgers/docs/transaction-status-and-balances | `full text read` |
| S14 | Matt McNierney, "How to Scale a Ledger, Part II", https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-ii (page says updated 2025-08-22) | `full text read` (figures not seen) |
| S15 | Same author, Part V (immutability, double entry), 2023-01-04, updated 2025-08-26, https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-v | `full text read` |
| S16 | Same author, Part VI (concurrency, performance), 2023-01-10, updated 2025-08-27, https://www.moderntreasury.com/journal/how-to-scale-a-ledger-part-vi | `full text read` |
| S17 | Same author, "Behind the Scenes: How We Built Ledgers for High Throughput", 2024-01-25, https://www.moderntreasury.com/journal/behind-the-scenes-how-we-built-ledgers-for-high-throughput | `partial read`: opening through the cells section |
| S18 | TigerBeetle docs, "Two-Phase Transfers", https://docs.tigerbeetle.com/coding/two-phase-transfers/ | `full text read` |
| S19 | TigerBeetle docs, single page and "Performance", https://docs.tigerbeetle.com/single-page/ and /concepts/performance/ | `partial read`: hot accounts, sharding, immutability, performance, amounts and asset scale |
| S20 | Kyle Kingsbury, "Jepsen: TigerBeetle 0.16.11", 2025-06-06, https://jepsen.io/analyses/tigerbeetle-0.16.11 (funded by TigerBeetle, the report says) | `partial read`: summary, data model, passages on timeouts and retries |
| S21 | PostgreSQL 19 docs, "Transaction Isolation", https://www.postgresql.org/docs/current/transaction-iso.html | `partial read`: levels table, Read Committed, Repeatable Read, Serializable |
| S22 | PostgreSQL 19 docs, "Explicit Locking", https://www.postgresql.org/docs/current/explicit-locking.html | `partial read`: row locks and deadlocks |
| S23 | PostgreSQL 19 docs, "Numeric Types" and "Monetary Types", https://www.postgresql.org/docs/current/datatype-numeric.html and /datatype-money.html | `partial read` (numeric: integer, numeric, floating point); `full text read` (money) |
| S24 | Malcolm Featonby, "Making retries safe with idempotent APIs", Amazon Builders' Library, undated on the text read, https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/ | `full text read` |
| S25 | Brandur Leach, "Implementing Stripe-like Idempotency Keys in Postgres", 2017-10-27, https://brandur.org/idempotency-keys (author's own site) | `partial read`: opening, atomic phases, recovery points, foreign state changes |

### Failed or not used

| Source | Result |
|---|---|
| Jon Chew, "Avoiding Double Payments in a Distributed Payments System", Airbnb, 2019, on medium.com | `could not access`: medium.com's robots file disallows ClaudeBot. Not fetched. A search tool showed excerpts; they support nothing. airbnb.tech holds no copy that I found |
| airbnb.tech post on payment orchestration (`/?p=49`) | Fetched; only a list of other posts came back. Not used |
| Uber, "Migrating a Trillion Entries of Uber's Ledger Data from DynamoDB to LedgerStore" (2024) | `could not access`: HTTP 406. Not retried. The "trillion entries" figure seen in search excerpts must not be used |
| caselaw.nationalarchives.gov.uk copy of the Horizon judgment | Not opened: robots refuses ClaudeBot. The judiciary.uk copy was read instead (see talks and incidents file) |
| sec.gov (Knight Capital order) | `could not access`: 403 on the robots file. Knight is left out |
| docs.adyen.com | Not opened: robots names ClaudeBot (not needed) |
| Martin Kleppmann and Pat Helland works | Not opened; support nothing |

## Findings

### What a ledger is

- A ledger records money as entries moving value between accounts; each
  transaction's entries balance, so money is not created or lost. S9, S11,
  S14, S15 `[verified: read in source]`
- The check is per currency. Summing across currencies lets an unbalanced
  transaction pass; a currency conversion needs at least four accounts (the
  platform's pools on both sides). S15 `[verified: read in source]`
- The application, not the database, enforces the balance rule in a
  general-purpose database. S15 `[verified: read in source]`
- Sign convention differs: Square treats debits as positive and credits as
  negative (S9); Modern Treasury gives each account a normal side, debit or
  credit (S14). Both `[verified: read in source]`. The page should pick one and
  say so.

### Immutability and corrections

- Stripe's Ledger is an immutable log: published transactions cannot be changed
  or deleted, balances are derived transformations, and past state can be
  rebuilt. Corrections revert and reprocess, under a two-phase review and commit with an
  impact report. S1 `[verified: read in source]`
- Square: journal and book entries are insert-only; a mistake is fixed by a new
  correcting entry. The one mutable table is `books`, which holds the current
  balance and is updated on each operation; each entry carries a per-book
  version counter. S9 `[verified: read in source]`
- Modern Treasury: posted or archived transactions are immutable; undo is a
  second, reversing transaction. Pending ones can change, with old versions
  kept (entries are marked discarded, not deleted). S13, S14, S15
  `[verified: read in source]`
- Uber LedgerStore (2021): individual records immutable; 30-minute sealing
  windows signed and checksummed (two checksums in each of two regions must
  match); corrections go in as revisions with justification, originals kept.
  S10 `[verified: read in source]`

### Balances: the central design choice

- Summing all entries on each read grows with the number of entries. Modern
  Treasury says this is fine at hundreds or thousands of entries per account
  and too slow at tens or hundreds of thousands. S16, S17 `[verified]`
- Square's earlier design computed a merchant's balance by aggregating rows at
  payout time, which struggled with millions of daily payouts; a payout id
  column could also be nulled, so data could become inconsistent. S9 `[verified]`
- Their fix, and Modern Treasury's: keep a balance row updated in the same
  write as the entries, and treat entries as the truth. Modern Treasury also
  checks cached balances against entry sums and turns off cache reads for
  accounts that drift. S9, S16 `[verified]`
- So the "mutable balance column" alternative loses as the source of truth
  (no history, no explanation), but a derived balance row is part of the good
  design. This framing is `[derived]`.
- Backdated entries (an effective time earlier than now) make historical
  balance caches costly to update; Modern Treasury updates that cache
  asynchronously. S16 `[verified]`

### Holds and pending

- Modern Treasury: transaction states pending, posted, archived; balances
  posted, pending, available. For a credit-normal account, available = posted
  credits minus pending debits (incoming pending money cannot be spent,
  outgoing pending money is already reserved). S13, S14 `[verified]`
- TigerBeetle: a pending transfer reserves an amount; a second, separate
  transfer posts it (all or part) or voids it; it can expire on a timeout; it
  can be resolved only once. The reservation means the second step cannot
  break the account's balance limit. S18 `[verified]`
- Card holds expire: in Stripe's table, 7 days for Visa customer-initiated,
  5 days (4 days 18 hours) for Visa merchant-initiated, 7 for Mastercard,
  American Express and Discover; some Japanese cases up to 30 days. S7
  `[verified]` (read 2026-12-26; rules change).

### Idempotency

- Three failure points for a call: before it arrives, mid-way, or after success
  with the reply lost. The client cannot always tell. S2 `[verified]`
- The client makes the key, stores it, and reuses it on every retry, including
  after a process restart. S4, S16 `[verified]`
- Stripe: keys up to 255 characters; kept at least 24 hours, then a reused key
  counts as new; same key with different parameters is an error; v1 saves the
  first status and body once execution begins, including 500s. S3, S4
  `[verified]`
- Stripe: treat a 500 as indeterminate; do not retry under a new key until the
  original outcome is resolved; past the 24-hour window, reconcile, do not
  retry. S4 `[verified]` This is the strongest material for "unknown outcome".
- AWS: record the token and perform the mutation in one atomic transaction;
  store the request parameters and reject a mismatch; return a semantically
  equivalent response on repeats. S24 `[verified]`
- Around an external call, commit local state before calling out, and record
  recovery points so a retry resumes from where it stopped. S25 `[verified]`

### External providers and reconciliation

- Webhook events can arrive more than once and out of order; Stripe retries
  undelivered events for up to three days in live mode. Deduplicate by event
  id (and object id plus type), do not rely on order. S5 `[verified]`
- Stripe says to reconcile using the object lookup, dashboard and webhooks,
  and that its own incident reconciliation is not guaranteed to resolve every
  operation. S4 `[verified]`
- A provider's payout can be matched to the transactions in its settlement
  batch with a report; instant payouts are the customer's job to reconcile. S8
  `[verified]`
- Stripe models fund flows through clearing accounts that should return to
  zero; a nonzero clearing balance is the detection signal. It also checks
  completeness (every producer id has a ledger event) and timeliness. S1
  `[verified]` A very good teaching device for the worked answer.

### Concurrency in PostgreSQL

- Read Committed is the default. A single `UPDATE` waits for a concurrent
  writer and re-checks its `WHERE` clause on the new row version. S21
  `[verified]` So `UPDATE ... SET balance = balance - x WHERE ... AND balance
  >= x` is safe for one row `[derived]`, while read-in-app then write is not
  `[derived]`.
- `SELECT ... FOR UPDATE` blocks other writers until the transaction ends.
  Deadlocks are detected and one transaction is aborted; take locks in a
  consistent order. S22 `[verified]` (In a transfer: lock accounts in id
  order `[derived]`.)
- Serializable and Repeatable Read can fail with a serialization error
  (SQLSTATE 40001 for serializable); the application must retry the whole
  transaction. S21 `[verified]`

### Money representation

- PostgreSQL: floating point is inexact and not for money; `numeric` is exact
  and recommended for money but much slower than integers; `bigint` is 8 bytes,
  up to 9223372036854775807; the `money` type depends on a locale setting. S23
  `[verified]`
- Stripe and TigerBeetle use integers in the currency's smallest unit; the
  number of decimals varies (JPY 0, USD 2, KWD 3 in TigerBeetle's examples),
  and Stripe has special cases (ISK, UGX, HUF, TWD). S6, S19 `[verified]`
  Store the currency and scale with every amount `[derived]`.

### Alternatives, and why each loses here

1. **Mutable balance column only.** Cheap and fast; no record of why, no way
   to rebuild or audit, a lost update or a bad fix is silent. S9 `[verified]`
   for the why-and-immutability argument; the rest `[derived]`.
2. **Entries only, balance derived on read (pure event sourcing).** Correct and
   auditable; read cost grows with history, and a spending limit needs a lock
   or a single row to check against. S16 `[verified]`; second half `[derived]`
   from S16's note that balance locking relies on one up-to-date row.
3. **Purpose-built ledger database (TigerBeetle).** Built-in debit/credit,
   two-phase transfers, batches up to 8,190, no row locks; all writes go
   through one core on the leader, so adding nodes adds reliability, not
   throughput; you still need another database for everything else, linked by
   ids. Jepsen found it met strong serializability as of 0.16.30, and noted
   requests retried forever as unresolved at 0.16.45. S18, S19, S20
   `[verified]`. "Loses here" (a second system to run and keep consistent) is
   `[derived]`, and it may well win at high contention; say so.
4. **Asynchronous queue in front of the ledger.** Raises write throughput, but
   the caller cannot check funds at once. S12, S16, S17 `[verified]`

### Hot accounts, 10x and 100x

- A settlement or fee account appears in most transactions, and contention on
  its single balance row raised write latency sharply. Modern Treasury's fix:
  entries without a balance condition are queued and applied in batches
  (target within 60 seconds; p90 about 1 second in their 2024 account); only
  accounts that need a limit are locked synchronously. S12, S17 `[verified]`
- Row locks hurt more once sharded: cold customer accounts spread out, the
  contra account does not, and a shard now waits on the network while the hot
  account is involved. Vendor talk, so attribute it. S19 and talk T1
  `[verified]`
- Sharding a ledger raises: atomicity of a two-sided transaction across shards,
  aggregating balances, per-shard drift checks. S16 `[verified]` Square met
  cross-shard transactions when merchants exchanged value, then moved to
  Spanner to avoid application sharding. S9 `[verified]`
- Sub-account splitting of a hot account (N rows, sum on read; debits with a
  limit must see all of them) is `[unverified: memory]` and `[derived]`; I
  found no first-party source for it. Cross-shard options (two-phase commit,
  or pending-then-post with a clearing account per shard) are `[derived]`; the
  path's cross-service-transactions page covers the mechanics.
- Other 10x/100x moves with a source: cache balances; separate read replicas;
  cells (whole copies of the stack per group of customers, S17); move old data
  to cold storage (S10). `[verified]`

## Numbers

Sourced, with conditions:

| Figure | Conditions | Source |
|---|---|---|
| 5 billion events a day | Stripe Ledger, post dated Feb 2024 | S1 |
| 99.99% of dollar volume fully ingested and verified within 4 days; 99.999% monitored and triaged; over 99.9999% explainability | same | S1 |
| 300 million transactions, $18.6B | Stripe, Black Friday to Cyber Monday before the Feb 2024 post (that is, 2023) | S1 |
| ~20 TB, team of three | Square Books, Oct 2019 | S9 |
| 250 billion records, ~300 TB, backfilled in a couple of weeks; 30-minute sealing windows | Uber LedgerStore, Nov 2021 | S10 |
| 2 years, over 40 people (engineers, PMs, ops) | Uber Gulfstream project, 2020 post | S11 |
| 1,200 transactions/s (4,800 entries/s) with 3,600 reads/s; p90 297 ms write, 89 ms read | Modern Treasury load test, vendor-run, Jan 2024; a test target, not a ceiling | S17 |
| Async entries: target 60 s, p90 1 s | same | S17 |
| Idempotency keys kept at least 24 h; up to 255 chars | Stripe API v1, read Dec 2026 | S3, S4 |
| Batches up to 8,190 transfers | TigerBeetle docs, read Dec 2026 | S19 |
| 1 million transactions/s | TigerBeetle's stated design goal, **not** a measurement; do not present as measured | S19 |

Derived (recompute on the page):

- 5e9 events / 86,400 s = about 57,900 events/s average (S1; events are not
  money transactions).
- 4,800 entries / 1,200 transactions = 4 entries per transaction in that test.
- 300 TB / 250e9 records = about 1.2 KB per record (decimal units; may
  include indexes, the post does not say).
- A row that each transaction holds locked for L milliseconds takes at most
  1,000 / L updates a second. Say L = 5 ms (illustrative): 200 a second.
- 9,223,372,036,854,775,807 cents is about 92 quadrillion dollars.
- The page's own traffic and storage inputs are illustrative and must be
  labelled "say".

## Disagreements and open questions

- TigerBeetle docs give 8,190 in the performance text and 8,189 in a batch
  size table. Use "about 8,000".
- S14's one-line description of "pending balance" reads as garbled ("fully
  settled funds plus posted funds"). Use S14's formulas and S13 instead.
- Vendors disagree on the hot-account answer: batch and relax (Modern
  Treasury) or a single fast core with batching (TigerBeetle). Both sell it.
- Stripe v1 replays saved 500 errors; v2 retries failed work (S3). Do not
  generalise "a retry re-runs" or "a retry replays".
- Not found: a first-party account of cross-shard transfers in a payment
  ledger in any detail; a first-party account of sub-account splitting.
- Not checked: ISO 4217 itself.

## Further reading picks

1. S1, Stripe Ledger (14 min by the page): clearing accounts as a health check.
2. S9, Square Books (8 min): the clearest small double-entry schema, and why.
3. S4, Stripe error handling: what to do when you do not know what happened.
4. S16, Modern Treasury Part VI: balance caches, locks, drift.
5. S25, Leach on idempotency keys in Postgres (long): the worked code.

## Follow-up 2026-12-26: "paid" is not final; webhooks; disputes

Fetched the same way (curl, text read); docs.stripe.com robots allows these.

| ID | Source (Stripe docs, undated, read 2026-12-26) | Access and what was read |
|---|---|---|
| S26 | "Payout object", https://docs.stripe.com/api/payouts/object | `partial read`: the status field |
| S27 | "Receive payouts", https://docs.stripe.com/payouts | `partial read`: payout failures, negative payouts, timing |
| S28 | "Webhooks", https://docs.stripe.com/webhooks (also S5) and the signature section at https://docs.stripe.com/events/manage-webhook-endpoints | `partial read`: signature verification and replay passages |
| S29 | "How disputes work", https://docs.stripe.com/disputes/how-disputes-work | `partial read`: debit, timeline, outcomes |
| S30 | "ACH Direct Debit", https://docs.stripe.com/payments/ach-direct-debit | `partial read`: opening and disputes |

All `[verified: read in source]` unless marked.

- **Paid can become failed.** A payout is `pending`, then `in_transit`, then
  `paid`, `failed` or `canceled`; some that fail first show `paid` and change
  to `failed`, within 5 business days. S26, S27. The bank returning the funds
  can take up to 5 further business days to reach Stripe. S27. The payout has
  a `failure_balance_transaction` field (S26): the reversal is a new record
  `[derived]`. So the ledger should post a compensating entry on failure and
  not treat `paid` as final `[derived]`.
- **Incoming bank debit reversed after success.** ACH success or failure can
  take up to 4 business days; a personal-account debit can generally be
  disputed for up to 60 calendar days (business: two business days); rare
  "late returns" fall outside those; ACH disputes cannot be contested. S30.
  These are Stripe's statements about ACH; the Nacha rules were not read.
- **Webhook verification.** Stripe signs each event in the `Stripe-Signature`
  header (HMAC) with a per-endpoint secret; verification needs the raw request
  body; the header's timestamp is signed, and Stripe's libraries default to a
  5-minute tolerance against replay. S28.
- **Chargeback after the money is spent.** When a card dispute opens, Stripe
  debits the disputed amount and any fee from the account's balance; usually
  within 120 days of payment (longer in some cases); credited back if won.
  S29. A balance can go negative (S27 gives a refund example and a negative
  payout that debits the bank). Applying that to disputes is `[derived]`: the
  ledger must allow a negative balance or a receivable account.

## Vacuuming source (added 2026-12-26)

| ID | Source | Access and what was read |
|---|---|---|
| S31 | PostgreSQL 19, "Routine Vacuuming", https://www.postgresql.org/docs/current/routine-vacuuming.html | `partial read`: recovering disk space; read by the fact checker |

- A row version must not be removed while it may still be visible to other
  transactions. S31 `[verified by the fact checker, round 2]`

## Our own test: cancelled wait for a synchronous standby (2026-12-26)

Docker image `postgres:16-alpine`, throwaway container, no network, removed
afterwards. `select version()` returned:

```text
PostgreSQL 16.15 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
```

Steps:

1. `create table t(x int)`
2. `alter system set synchronous_standby_names='ghost'`, then
   `select pg_reload_conf()`. No standby of that name exists.
3. In one psql session (`-e -v ON_ERROR_STOP=1`): `\set VERBOSITY verbose`,
   `begin;`, `insert into t values(1);`, `commit;`, then
   `\echo after commit, error=:ERROR sqlstate=:SQLSTATE`.
4. Two seconds later, from another session:
   `select pg_cancel_backend(pid) from pg_stat_activity where wait_event='SyncRep'`
   (returned `t`).
5. `select count(*) from t`.

Output of the committing session (exit status 0):

```text
begin;
BEGIN
insert into t values(1);
INSERT 0 1
commit;
WARNING:  01000: canceling wait for synchronous replication due to user request
DETAIL:  The transaction has already committed locally, but might not have been replicated to the standby.
LOCATION:  SyncRepWaitForLSN, syncrep.c:321
COMMIT
after commit, error=false sqlstate=00000
```

Row count afterwards: `1`.

An earlier run the same day, same image, also checked a statement timeout:
`set statement_timeout='500ms'; insert into ops values('s2','x');` under the
same setting. Three seconds later the script printed:

```text
statement_timeout ended wait? False
```

It then ended that session with `pg_terminate_backend`; that session's output
was not captured.
