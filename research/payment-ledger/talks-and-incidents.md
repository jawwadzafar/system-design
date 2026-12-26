# Payment ledger: talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Read as text
extracted from the fetched HTML or PDF.

## Source access log

| ID | Source | Access and how |
|---|---|---|
| T1 | Joran Dirk Greef, "Redesigning OLTP for a New Order of Magnitude", QCon San Francisco 2023, InfoQ (recorded 2024-03-22 per page), 50:11, https://www.infoq.com/presentations/redesign-oltp/ | `partial read` of the InfoQ transcript: opening, network protocol, row locks and hot accounts |
| T2 | Edward Wible, Rafael Ferreira, "Architecting a Modern Financial Institution" (Nubank), QCon San Francisco 2017, InfoQ, 49:45, https://www.infoq.com/presentations/nubank-architecture/ | `partial read` of the InfoQ transcript: double-entry, sharding, transfer and lessons passages |
| T3 | Joran Dirk Greef, "A New Era for Database Design with TigerBeetle", QCon London 2023, InfoQ, 50:03, https://www.infoq.com/presentations/tigerbeetle/ | `abstract only` for use here: the transcript was fetched and only skimmed by keyword; it is mostly about storage faults. Not recommended for this page |
| I1 | Bates and others v Post Office Ltd (No 6, Horizon Issues), [2019] EWHC 3408 (QB), Fraser J, 16 December 2019, https://www.judiciary.uk/wp-content/uploads/2022/07/bates-v-post-office-judgment-1.pdf (listed on https://www.judiciary.uk/judgments/bates-others-v-post-office/) | `partial read`: the Horizon Issues wording and the answers to Issues 1, 10 and 11 |
| I2 | Technical Appendix to the same judgment, https://www.judiciary.uk/wp-content/uploads/2019/12/bates-v-post-office-appendix-1.pdf | `partial read`: paragraphs on the bug table, bugs 1, 2 and 4 (Dalmellington) |
| I3 | UK Financial Conduct Authority, Final Notice to RBS, NatWest and Ulster Bank, 2014, https://www.fca.org.uk/publication/final-notices/rbs-natwest-ulster-final-notice.pdf | `partial read`: summary of causes, penalty, paragraphs 4.5 to 4.15 |
| I4 | UK Prudential Regulation Authority, Final Notice to the same banks, 19 November 2014, https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/enforcement-notice/en201114.pdf | `partial read`: first page and penalty |
| I5 | US CFPB, enforcement page for Synapse Financial Technologies, https://www.consumerfinance.gov/enforcement/actions/synapse-financial-technologies-inc/ | `full text read` |
| I6 | CFPB complaint, Synapse, filed 2025-08-21, case 1:25-ap-01052, https://files.consumerfinance.gov/f/documents/cfpb_synapse-financial-technologies_complaint_2025-08.pdf | `partial read`: introduction, the records and shortfall passages |
| I7 | Alex (Cobot), "Post Mortem: Payment Processing Incident", 2012-05-02, https://blog.cobot.me/post-mortem-payment-processing-incident/ | `full text read` |

Failed or discarded:

- changelog.com TigerBeetle episode: robots file disallows everything. Not
  opened.
- Uber's re:Invent 2019 LedgerStore talk (linked from the 2021 post) and
  YouTube talks: not opened. No support, no recommendation.
- Personal "postmortem" posts about double charges found by search: not
  first-party or not verifiable. Not used.
- Knight Capital (SEC): refused, 403.
- No first-party account of a double-charge incident at a large payments
  company was found.

## What the talks teach

- T1: in a double-entry transfer, a customer account is cold but the other
  side is almost always a hot account (the bank's own), so row locks serialize
  writes there, and sharding by customer does not remove that; it adds network
  waits. His answer is batching thousands of transfers per request into a
  single-threaded state machine. Speaker sells the database. `[verified in
  transcript]`
- T1 also notes that PostgreSQL defaults to read committed, so checking a
  balance and then withdrawing can act on stale information. `[verified]`
- T2 (2017, older): balance is a cumulative function of entries, each with a
  debit and a credit account; event order matters (an overpayment becomes a
  prepaid balance, not a negative late balance) and late events are a
  difficulty; customers are split into complete copies of the infrastructure
  (scalability units) with no database transaction across shards for
  transfers, so a global service consumes transfers to keep them idempotent.
  `[verified in transcript]` Good, rare first-party material on cross-shard
  transfers; it is nine years old.

## Real incidents

Name the body whose account it is.

### Post Office Horizon (High Court of England and Wales, 2019)

- What: a branch accounting system showed shortfalls that sub-postmasters were
  held responsible for. The court found it was possible for bugs to cause
  shortfalls, that it had happened on numerous occasions (far less often in
  the newest version), and that there was strong expert evidence of at least 12
  bugs causing a lasting discrepancy, even on the Post Office expert's count.
  I1 paragraphs 968 to 970.
- A mechanism that fits this page (Dalmellington bug, 2010 to 2015): after a
  forced logout left a process unfinished, pressing enter again repeated a
  cash transfer record. One branch meant to send £8,000 and recorded £32,000.
  A duplicate write with no idempotency guard (our reading, `[derived]`). Most
  of 112 potential occurrences were later corrected by hand, and the bug was
  not recognised until late 2015. I2 paragraphs 164 to 169.
- Another: the supplier's staff could insert, edit or delete transaction data
  in branch accounts without the branch's knowledge or consent; inserted
  entries could look like the branch's own; the powerful roles were widely held
  and, in the judge's view, effectively unaudited. I1 paragraphs 1003 to 1008.
- Lessons for the design (`[derived]`): idempotent writes; no privileged path
  that edits entries; corrections as visible new entries with an author.
- Handle with care: real people were prosecuted and harmed. The later public
  inquiry's reports were not read.

### RBS, NatWest and Ulster Bank, June 2012 (FCA and PRA, 2014)

- What: after a batch scheduler upgrade was backed out without having tested
  that version pair, jobs went missing from queues; balance updates stalled
  and days of batches ran over each other. Cash machines showed out-of-date
  balances because of missing or duplicate transactions; branch transactions
  did not reach the central ledger. At least 6.5 million UK customers. I3.
- Fines: £42 million (FCA), £14 million (PRA). I3, I4.
- Fix noted: separate batch schedulers and fewer interdependencies. I3.
- Lesson (`[derived]`): a ledger updated by ordered jobs needs a way to tell
  what has been applied, so re-running is safe.

### Synapse, 2023 to 2024 (CFPB, 2025)

- What: a middleman kept the records of which end user owned what in partner
  banks' money. Its records did not match the banks'; the banks held less than
  the records said, a shortfall the bankruptcy trustee estimated at $60 to $90
  million; users lost access for weeks or months. I5, I6.
- Status: these are the CFPB's **allegations**. A stipulated final judgment was
  entered 2025-09-12; I did not read it, and the page still showed "Pending
  Litigation". Do not state the cause as proved.
- Lesson (`[derived]`): reconcile your ledger against the bank's records
  continuously; a ledger that only agrees with itself proves nothing.

### Cobot, April 2012 (the company's own post-mortem)

- What: an old server was left running after a migration; old and new both ran
  the nightly payment job. The processor's duplicate check used a 2-minute
  window and caught only some; some cards were charged twice. I7.
- Fix: widen the window to 12 hours, checklists, faster notice.
- Lesson (`[derived]`): a time-window duplicate check is not an idempotency key
  tied to the thing being paid for (invoice and day). Old (2012) and small.

## Numbers

- Dalmellington: 112 potential occurrences in five years, 108 corrected (I2,
  stating a December 2015 Fujitsu investigation).
- RBS: at least 6.5 million UK customers, 92% of them retail customers (I3,
  paragraph 2.8).
- Synapse: $60 to $90 million, trustee estimate (I5, I6).
- Cobot: 2-minute window, raised to 12 hours (I7).

## Watch or read next

Beginner friendly:

1. T1 transcript (50 min talk; not watched): why the hot account is the
   problem. Vendor talk.
2. T2 transcript (50 min; not watched): a bank's double-entry service and
   sharding, as of 2017.

Senior:

3. S20 in written sources, the Jepsen report: what testing a ledger database
   looks like.
4. I1, answers to Issues 10 and 11: what an unaudited write path costs.

## Open items for the fact checker

- I1: the 2022-uploaded judiciary.uk PDF is the judgment text; confirm
  paragraph numbers 968 to 970 and 1003 to 1008, and the date 16 December 2019.
- I2: "112 potential occurrences" and "£8,000 became £32,000" (paragraphs 167
  to 169). The appendix address read is the 2019 upload; the judgment page now
  links a 2022 upload.
- I3: the 6.5 million and 92% figures (paragraph 2.8) and the causal account
  (4.6 to 4.11).
- I6: keep "alleged". Check whether the stipulated judgment adds or drops
  anything.
- T1 and T2: transcripts read in part only.
