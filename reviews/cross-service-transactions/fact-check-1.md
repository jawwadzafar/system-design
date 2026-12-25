# Fact check 1: cross-service-transactions

**Verdict: FAIL**

One claim is `not supported`: the page calls GitHub's 2009 billing batch
"monthly", and the notice does not say that. Three more things block a pass
without being false claims. The Spanner link leads to a download that is now
a later version of the paper with different figures from the ones on the
page. The sources table is split by two blank lines and will not render as
one table. One source the page leans on (Kleppmann's 2015 talk) is missing
from the ledger. Eleven further claims are true but overstate, drop a
condition or blur who said it. Every sum is right. Nothing on the page rests
on a refused source, an abstract, a secondary summary or model memory. All
fixes are short and none is longer than what it replaces, except the one
optional ledger row.

Checked 2026-12-25 by a fresh checker. Every cited source was downloaded
again, one plain request each, under the tool's default client name, and
read as text (the saga report is a scan and was read as page images). The
robots file of every host was read first; none refuses AI clients and none
disallows the paths used. The research notes were used only to find
passages.

| Verdict | Count |
|---|---|
| supported | 59 |
| supported with a wording fix | 11 |
| not supported | 1 |
| could not verify | 0 |
| own inference, holds and is labelled or plainly ours | 15 |
| Total | 86 |

## Fixes

Line breaks inside the "Replace" text follow the page's wrapping; match on
the words. Each "With" is no longer than its "Replace".

### Blocking

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| B1 | "The undo misses a case, or fails", GitHub paragraph | `A monthly billing batch had been processed twice` | `A billing batch had been processed twice` | The notice says only "Monday morning's billing batch processed twice". The word "monthly" is not in it. (The research notes add the same word; it is theirs, not the source's.) |
| B2 | Sources table | the blank line between the Tahara row and the Kleppmann row (line 347), and the blank line between the GitLab row and the Richardson row (line 362) | nothing: delete both blank lines | Confirmed. A blank line ends a table. The rows from Kleppmann to GitLab, and the Richardson row, have no header row of their own, so they render as running text with pipe characters. |
| B3 | Sources table, Spanner row, the link | `https://research.google/pubs/spanner-googles-globally-distributed-database-2/` | `https://research.google.com/archive/spanner-osdi2012.pdf` | The linked page is titled OSDI 2012, but its download button now serves the 2013 journal article, whose table gives 14.6, 20.7 and 122.5 ms. The page's 17.0, 24.5 and 150.5 ms are in the OSDI 2012 paper. The replacement address is Google's own copy of that paper (it answers from Google's static host, as the research log records) and its Table 4 has the page's figures. A reader who follows the current link finds different numbers. |
| B4 | "In plain words", second bullet; and the ledger | either cut: `Each system keeps a different final value, and no error is raised.` | `Each system keeps a different final value.` | "No error is raised", and the later "such a difference does not mend itself. It stays until someone finds it", are both from Kleppmann's written version of his 2015 talk, not from the 2019 article the ledger names. The talk is in the research notes at `partial read` but has no ledger row. Better than cutting: add the row given under "Ledger findings". An added row cannot be shorter than nothing, so the cut is offered as the alternative that keeps to the rule. |

### Wording fixes (do not block, must be applied or answered)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| W1 | Short answer (and the same words in the front-matter summary) | `No transaction covers two separate systems` | `No ordinary transaction covers two systems` | Too absolute. The 2019 article the page cites describes a standard for transactions across different products; it calls them problematic, not non-existent, and "Going deeper" says as much. In "In plain words", `so no transaction covers both` can become `so one cannot cover both`. |
| W2 | "It can refuse", last sentence | `Their paper is about long transactions in one database, not about services.` | `Their paper is about long transactions in a database system, not services.` | The report is about one database management system, but its own airline example says in passing that the database is "actually a collection of databases from different airlines". |
| W3 | "A step cannot be undone" | `says to place such steps after every check that could fail.` | `says to place such steps after all critical checks pass.` | Microsoft's sentence is narrower: irreversible steps come "only after all critical validations succeed". "Every check that could fail" drops "critical". The page's own rule, "after every step that can refuse", is correctly labelled as ours. |
| W4 | "A step runs twice" | `gives a second card charge as the result` | `gives duplicate charges as the result` | The documentation says "duplicate charges in a payment processing scenario". It does not mention a card. |
| W5 | "A step runs twice" | `they are re-sent until they succeed, so they must be idempotent` | `they are sent at least once, so they must be idempotent` | The slide text gives "Compensating Requests Must Be Idempotent" and, four slides on, "At Least Once". "Re-sent until they succeed" is not on the slides read. |
| W6 | "The undo misses a case, or fails" | `Two days later a customer reported a double charge.` | `Two days later a double charge was reported.` | The notice says "I got a report that a user's card was in fact billed twice". It does not say who reported it. "Two days" holds: the batch ran on a Monday and the notice is dated Wednesday 30 September 2009. |
| W7 | "Someone acts on a half-done action" | `are visible and should be modelled openly, for instance as "pending".` | `are visible and can be shown as such, for instance as "pending".` | In the transcript he says seeing interim states is legitimate and that there are "different ways of representing that to people", naming the pending state. He does not say "should". |
| W8 | "Going deeper", first paragraph | `transactions across machines running the same database software have worked` | `some transactions among machines running one database product have worked` | The article says "some" such implementations have proved successful. The fix also breaks a five-word run taken from the article ("running the same database software"). |
| W9 | "Going deeper", first paragraph | `Without them, it says,` | `Without that, it says,` | Dropbox ties the remark to one condition, that crossings were rare ("Had this not been the case"), not to all the conditions it lists. |
| W10 | "Going deeper", first paragraph | `called two-phase commit a scalability killer` | `called them a "scalability killer"` | In the transcript "it" is a cloud service implementing a distributed transaction, the subject of Helland's clause just before. The two words are his and need quotation marks. |
| W11 | "Read or watch next", Leach entry | `The outbox, explained from the bug it fixes.` | `The same idea for queued jobs, from its bug.` | The article is about staging background jobs in a table. It never uses the word "outbox". |

### Wording that follows a source closely

| # | Where | Replace | With | Source wording |
|---|---|---|---|---|
| C1 | "In plain words" | `one program writing to two different systems` | `one program changing two separate systems` | AWS: "an application writes to two different systems". |
| C2 | "Going deeper" | see W8 | see W8 | Article: "running the same database software". |
| C3 | "The undo misses a case, or fails" | `The void had not covered customers whose card had been declined earlier and was being retried; they were refunded by hand.` | `The void had missed customers being re-billed after an earlier decline; they were refunded by hand.` | Notice: "users whose card had declined in a previous batch and were being retried". |
| C4 | "It only needs to be told" | `a relay that dies partway starts again from the rows still there` | `a relay that stops midway resumes from the rows still there` | Leach: "even if the worker dies partway through, it will pick back up again". |
| C5 | "Going deeper" | see W10 | see W10 | Shoup's two words, unquoted. |

The one marked quotation, sagas "may view the partial results of other
sagas", is exact (report, numbered page 4) and is eight words.

## Sums, redone by hand

| Sum on the page | Check | Result |
|---|---|---|
| 24.5 − 17.0 = 7.5 ms | 24.5 − 17.0 = 7.5 | right |
| 7.5 ÷ 17.0 = 0.44, so 44% | 7.5 ÷ 17.0 = 0.4412 | right |
| 150.5 ÷ 17.0 = 8.9 times | 150.5 ÷ 17.0 = 8.853 | right |
| 200,000 ÷ 100,000 = 2 a day | 2 | right |
| 2 × 30 = 60 a month | 60 | right; inputs are labelled invented |

## The points the writer asked about

- **Spanner's three figures.** 17.0, 24.5 and 150.5 ms are the means in
  Table 4 of the OSDI 2012 paper, for 1, 2 and 200 participants. The
  conditions on the page match the paper: "a set of experiments run across
  3 zones, each with 25 spanservers". They are the owner's measurements, and
  the page says so. The caption adds "over 10 runs", with spreads of ±1.4,
  ±2.5 and ±11.0 ms; the page could say "mean of 10 runs" but need not. The
  problem is the link (B3), not the numbers.
- **DynamoDB's multiple.** It is from a paper, not from documentation, and
  the page says "2023 paper". Section 5.3: write transactions take "about 4x
  the latency of non-transactional writes", for single-operation
  transactions, 100 thousand requests a second for each API, 900-byte items,
  uniform keys, at the 50th and 99th percentiles. The page carries all of
  those but the percentiles. It is the owner's measurement, read from prose;
  the chart was not seen, as the ledger says.
- **Helland and Shoup.** Helland's words are in his abstract: projects
  that attempt distributed transactions "founder because the performance
  costs and fragility make them impractical". The paper is marked as
  personal opinion and gives his employer as Amazon. Shoup's remark is in
  the transcript (W10 corrects its object). The reconciliation is labelled
  ours in the paragraph and again in the list of our own reasoning. It
  holds well for Helland, whose paper itself excepts "a tight cluster which
  looks like one machine". For Shoup it is a kind reading: his context is
  data split across services, but he also says no cloud service implements
  a distributed transaction. The page rightly does not repeat that.
- **GitHub's notice.** The page calls it a short notice, says it gives no
  cause and no count, says it is not about services, and labels the lesson
  as our reading. That is the right scope. Two details go past the notice:
  "monthly" (B1) and "a customer reported" (W6).
- **Microsoft's rule.** See W3. The placement is Microsoft's and the page's
  rewording is labelled ours; the sentence that reports Microsoft should
  keep Microsoft's "critical".
- **The sentence on Temporal's blog.** Supported. The post (Emily Fortuna,
  2 May 2023) says a compensation must allow that what it undoes "may or may
  not have executed". It is a vendor's advice, and the page presents it as
  the vendor's blog.
- **Descriptors not in the notes.** Stitch Fix: the talk page's biography
  gives him as VP Engineering there. Princeton University: on the report.
  Leach "an engineer writing on his own site": his site's about page says
  he is an engineer. Dropbox, GitHub, GitLab, Temporal, Seata, Spanner and
  DynamoDB are described in plain terms that their own pages bear out.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | No transaction covers two separate systems | Short answer, summary, plain words | supported with a wording fix | Kleppmann and others 2019 describe a standard for transactions across products and call them problematic | W1 |
| 2 | AWS calls it a dual write | Plain words | supported | AWS outbox page, intent | C1 |
| 3 | One write lands and the other does not, in either order | Plain words, picture 1 | supported | AWS outbox page, two bullets under motivation; Leach on the crash after commit | none |
| 4 | Two requests reach two systems in opposite orders; different final values | Plain words | supported | 2019 article, "Different order of writes" | none |
| 5 | No error is raised | Plain words | supported | Kleppmann 2015 written talk: "because no errors occurred" | B4: not in ledger |
| 6 | The difference does not mend itself; it stays until found | Plain words | supported | Same talk, closing section; also credited on the linked page | B4: not in ledger |
| 7 | Picture 1 and its caption "Our own drawing" | Plain words | own inference | Our booking and van; see "Pictures" | none |
| 8 | One service owns both tables, the other asks | First question | own inference | Our advice, pointing to an earlier page | none |
| 9 | Helland, then at Amazon, 2007, labelled personal opinion | First question | supported | CIDR paper, title block and disclaimer | none |
| 10 | Group data that must change together; join groups with messages | First question | supported | CIDR paper, sections 2 and 3 | none |
| 11 | Dropbox, 2018, keeps related data on one partition | First question | supported | Post, second paragraph; dated 9 November 2018 | none |
| 12 | A database with transactions across its own machines counts as one | First question | own inference | Labelled "by our reading" and in the list | none |
| 13 | Two-phase commit was met under agreement | First question | supported | The linked page covers it | none |
| 14 | Outbox row in the same transaction; relay hands to a broker and deletes or marks after acceptance | Then | supported | Richardson's pattern page, solution; AWS outbox page; Leach | none |
| 15 | Leach, an engineer, own site, 2017 | Then | supported | Article dated 20 September 2017; site's about page | none |
| 16 | Message exists exactly when the change committed; relay starts again | Then | supported | Leach, "Transactions as gates" | C4 |
| 17 | A message can go out twice; receiver makes repeats harmless | Then | supported | Leach: at-least-once delivery; Richardson, result context | none |
| 18 | An undo reverses the step's effect for the business | Then | supported | Saga report, numbered pages 2 and 3 | none |
| 19 | Undos run last first | Then | supported | Report, page 3, the second sequence | none |
| 20 | Saga named in a 1987 paper by Garcia-Molina and Salem of Princeton | Then | supported | Report, abstract page, dated 7 January 1987 | none |
| 21 | Promise: all steps complete, or those that ran are undone | Then | supported | Report, abstract | none |
| 22 | The paper is about long transactions in one database | Then | supported with a wording fix | Report, sections 1 and 4; but see the airline aside on page 2 | W2 |
| 23 | Picture 2: three steps, card declined at step 2 | Then | own inference | Ours; see "Pictures" | none |
| 24 | Microsoft: place such steps after every check that could fail | Then | supported with a wording fix | Compensating Transaction page, "points of no return" bullet | W3 |
| 25 | Steps before can be undone; steps after are retried | Then | supported | Saga page: compensable, pivot and retryable transactions | none |
| 26 | The four-row table | Then | own inference | Our summary of the section | none |
| 27 | Picture 3: two questions, three outcomes | Then | own inference | Ours, listed as ours | none |
| 28 | Outbox: the other system learns after the commit | Costs | own inference | Follows from the design | none |
| 29 | Each message arrives at least once | Costs | supported | AWS, "Duplicate messages"; Richardson; Leach | none |
| 30 | AWS: messages go out in the order the database changed | Costs | supported | AWS outbox page, "Order of notification" | none |
| 31 | A relay to run and a table to keep small | Costs | own inference | Plain consequence; no source needed | none |
| 32 | Quotation: sagas "may view the partial results of other sagas" | Costs | supported | Report, page 4, exact | none |
| 33 | An undo is not a restore; other work may have changed the data | Costs | supported | Report, page 3, the seat-count passage | none |
| 34 | A refund is a second payment the other way | Costs | own inference | Labelled "our example" | none |
| 35 | Microsoft: business rules may apply to an undo | Costs | supported | Compensating page, the flight refund bullet | none |
| 36 | The system logs each saga command before acting, and finds unfinished sagas after a crash | Costs | supported | Report, section 4, pages 7 and 8 | none |
| 37 | Harmless repeats were the previous step's subject | Costs | supported | Topic map: step 33 is the idempotency page | none |
| 38 | No measured number found for outbox delay, saga cost or failed undos | Rough numbers | supported | Agrees with the research notes; a statement about our search | none |
| 39 | Spanner: 17.0, 24.5, 150.5 ms; 3 zones of 25 servers | Rough numbers | supported | OSDI 2012 paper, Table 4 and its paragraph | B3 (link) |
| 40 | Each participant is a group of copies | Rough numbers | supported | Paper, section 2 and 4.2.1 | none |
| 41 | 7.5 ms, 44%, 8.9 times | Rough numbers | supported | Redone above | none |
| 42 | DynamoDB: about 4 times a plain write, with conditions | Rough numbers | supported | ATC 2023 paper, section 5.3 | none |
| 43 | Dropbox: 5% to 10% of transactions crossed | Rough numbers | supported | Post, "Limitations": "only 5-10%" | none |
| 44 | Dropbox gives no timing for them | Rough numbers | supported | No latency figure anywhere in the post | none |
| 45 | Each is its owner's own figure | Rough numbers | supported | All three are first-party | none |
| 46 | 2 a day, 60 a month, inputs invented | Rough numbers | supported | Redone above | none |
| 47 | GitLab: statements for another database are not rolled back | How it fails | supported | Guidelines, last section | none |
| 48 | GitLab keeps e-mail, HTTP calls and queued jobs out | How it fails | supported | Guidelines, the list of what to avoid | none |
| 49 | Temporal docs: a finished step can run again after a worker crash | How it fails | supported | Activity Definition, idempotency section | none |
| 50 | ...and gives a second card charge as the result | How it fails | supported with a wording fix | Same passage: "duplicate charges" | W4 |
| 51 | McCaffrey, 2015 slides on sagas across services | How it fails | supported | Slide page dated 12 May 2015; slides 51 to 78 | none |
| 52 | Undos are re-sent until they succeed, so must be idempotent | How it fails | supported with a wording fix | Slides 72 and 76 | W5 |
| 53 | Temporal's blog: an undo can be asked for when its step never took effect | How it fails | supported | Blog, section on ordering of compensations | none |
| 54 | GitHub posted a short notice in 2009 | How it fails | supported | Notice dated 30 September 2009, about 150 words | none |
| 55 | A monthly billing batch was processed twice | How it fails | not supported | Notice: "Monday morning's billing batch" | B1 |
| 56 | A second batch was run to void the duplicates | How it fails | supported | Notice, first paragraph | none |
| 57 | Two days later a customer reported a double charge | How it fails | supported with a wording fix | Notice, second paragraph | W6 |
| 58 | The void missed retried declined cards; refunds by hand | How it fails | supported | Notice, second paragraph | C3 |
| 59 | No cause, no count, not about services | How it fails | supported | Notice: "a small handful of users" | none |
| 60 | Our reading: an undo written for the usual state | How it fails | own inference | Labelled, and listed as ours | none |
| 61 | A failed undo: the saga can go neither back nor forward | How it fails | supported | Report, section 6: "the system is stuck" | none |
| 62 | Microsoft: record progress, retry, alert a person | How it fails | supported | Compensating page, issues and the worked example | none |
| 63 | Shoup, then at Stitch Fix, 2017 talk | How it fails | supported | Talk page: QCon San Francisco 2017; biography | none |
| 64 | In-between states are visible and should be modelled openly | How it fails | supported with a wording fix | Transcript, first answer after the talk | W7 |
| 65 | Same-software transactions have worked; cross-product ones remain a problem | Going deeper | supported with a wording fix | 2019 article, "Heterogeneous distributed transactions are problematic" | W8 |
| 66 | They can use only what every participant supports | Going deeper | supported | Same passage: "lowest common denominator" | none |
| 67 | Spanner: participants and coordinator record through a replicated group | Going deeper | supported | Paper, 4.2.1: prepare and commit records logged through Paxos | none |
| 68 | DynamoDB: durable ledger; stalled transactions go to a new coordinator | Going deeper | supported | Paper, recovery section | none |
| 69 | Dropbox names conditions, among them that few transactions cross | Going deeper | supported | Post, "Limitations" | none |
| 70 | Without them, applications might not have tolerated the cost | Going deeper | supported with a wording fix | Same paragraph; tied to one condition | W9 |
| 71 | Helland: projects attempting such transactions at scale foundered | Going deeper | supported | Abstract | none |
| 72 | Shoup called two-phase commit a scalability killer | Going deeper | supported with a wording fix | Transcript, the passage on splitting data | W10 |
| 73 | Read both as about commits between separate systems | Going deeper | own inference | Labelled twice; see "The points the writer asked about" | none |
| 74 | Choreography and orchestration defined | Going deeper | supported | Microsoft saga page, both sections | none |
| 75 | Microsoft and AWS give the same trade | Going deeper | supported | Microsoft's two tables; AWS issues sections | none |
| 76 | Helland: tentative change, confirmed or cancelled; doubt held in business data | Going deeper | supported | Paper, section 6 | none |
| 77 | Seata offers this as three operations the service writes | Going deeper | supported | TCC Mode page, version 2.6 | none |
| 78 | Engines keep a saga's record; only documentation read | Going deeper | supported | Both vendors' pages mention the stored history | none |
| 79 | Step Functions Standard: each step exactly once unless a retry is set | Going deeper | supported | Workflow type page, second paragraph | none |
| 80 | Temporal: steps may run more than once | Going deeper | supported | Activity Definition: "may be executed more than once" | none |
| 81 | No engine can make an outside call happen exactly once | Going deeper | own inference | Labelled "Our reading" and listed | none |
| 82 | Three self-check answers | Check yourself | own inference | Agree with the page; listed as ours | none |
| 83 | Lengths: 18 pages; about 1,200, 2,500 and 3,000 words | Read next | supported | Report numbered to 18; word counts of the pages as served | none |
| 84 | Leach's article is "the outbox, explained" | Read next | supported with a wording fix | The word is not in the article | W11 |
| 85 | The defences as worded | How it fails | own inference | Listed as ours | none |
| 86 | Anyone can read a held slot or taken payment before an undo runs | How it fails | own inference | Follows from claim 32 | none |

## Pictures, table, examples and self-check scenarios

Only the text of the sources was read; their diagrams were not seen, so the
comparison below is with what the sources describe in words.

- **Two writes in turn.** The argument (neither order is safe) is the
  sources': AWS's page lists the two directions and Leach walks through
  both. The drawing's content is ours: a booking and a van service appear in
  no source. AWS's page describes sequence diagrams for a flight service and
  a payment service; ours does not follow them. Not a redrawn figure.
- **Steps and undos.** Ours, but it has the shape of the stock example. AWS's
  orchestration page describes three steps (order, inventory, payment) with
  the payment failing and the earlier steps reversed. Ours also has three
  steps and a failed payment. It differs in subject, in which step fails
  (the second, not the third), and in its point: the third step cannot be
  undone and so comes last. It is not that figure redrawn, and it is not
  the travel-booking example (Microsoft's flights and hotel) or the saga
  report's airline seats. The page's "sent e-mail" is a near neighbour of
  the report's printed letter in section 9, as a kind of action, no more.
- **Two questions.** Ours. No source read orders the choices this way; the
  page says so.
- **The table.** Ours.
- **The rare-crash sum.** Ours, with inputs labelled invented.
- **Self-check scenarios.** All three are ours and use the parcel tracker.
- **The incident.** GitHub's notice is named, dated and credited, not retold
  with the name removed.

## Ledger findings

- **The table is broken** (B2). Delete the blank lines at 347 and 362. A
  third blank line, at 377, sits inside the bullet list of our own
  reasoning; it does not break the list but loosens its spacing. Delete it.
- **A source is missing** (B4). If the two sentences stay, add this row:

  `| Martin Kleppmann, [Using logs to build a solid data infrastructure](https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html), talk at Craft Conference 2015 | partial read: the speaker's written version, the section on dual writes and the closing section; not watched | That the two systems end up different with no error; that such a difference does not mend itself |`

  The fact checker read those two sections this round, so the level stands
  at `partial read` on both the researcher's and the checker's reading.
- **Spanner row** (B3). The access level and the parts read match the log.
  The link does not lead to the version read.
- **Rows whose "Used for" text needs the same word changes as the body:**

  | Row | Replace | With |
  |---|---|---|
  | Microsoft, Compensating Transaction | `after every check that could fail` | `after all critical checks pass` |
  | Temporal documentation | `the second card charge` | `the duplicate charges` |
  | McCaffrey | `Undos re-sent until they succeed, so they must be idempotent` | `Undos sent at least once, so they must be idempotent` |
  | Shoup | `his calling two-phase commit a scalability killer` | `his "scalability killer" remark` |

- **Access levels.** Every row's level and the parts named agree with the
  research log. No row claims more than was read. No talk is implied to
  have been watched. The Richardson talk row is honest (`abstract only`,
  nothing rests on it); since it supports nothing and is not recommended on
  the page, it could simply be dropped.
- **Uses absent from the page.** None found. Each "Used for" entry has its
  sentence on the page. Leach's row lists "why neither order of two writes
  is safe"; the body credits only AWS at that point, which is acceptable
  with the ledger as it is.
- **Refused or weak sources.** Nothing on the page rests on a refused host,
  on `abstract only`, `secondary summary` or `model memory`. The article at
  row W21 of the notes is not used on the page at all. The paragraph of
  things left out agrees with the notes.

## Link findings

All 22 outside links answered. Each points to what the page says, with one
exception: the Spanner link (B3). The GitHub link is served from the
company's blog host after a redirect; that host's robots file sets no rule.
The Spanner page's download sits on a storage host with no robots file. All
internal links and all three pictures exist.

## What could not be checked, and why

- The sources' diagrams and charts, which were not seen. The page says the
  same of itself.
- The picture slides in McCaffrey's deck (fourteen have no text), and the
  event at which the deck was shown. The page already says the event is
  unconfirmed.
- Whether the built site shows the broken table: the page was judged from
  the file, by the rule that a blank line ends a table.
