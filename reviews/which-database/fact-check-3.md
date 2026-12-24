# Fact check: which-database, round 3

**Verdict: PASS**

A narrow confirming round. Every round 2 finding is resolved, every line the
round 2 diff changed or added is supported by its source, and nothing on the
page rests on the removed Uber source. One wording fix is listed; it does not
block the pass.

Checked on 2026-12-24. Page: `content/decisions/which-database.md` as it
stands, and `reviews/which-database/changes-after-round-2.diff`.

Scope: (a) the round 2 findings; (b) each sentence, count and ledger row the
diff changed or added; (c) leftovers of the Uber source. Claims that earlier
rounds supported and the diff did not touch were not checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 7 |
| supported with a wording fix | 1 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 2 |
| Total | 10 |

## How sources were opened

One plain request each, read as raw text (`w3m -dump`, `pdftotext`). No
summarising tool.

- **The Guardian, "Bye bye Mongo, Hello Postgres".** HTTP 200. About 3,600
  words; read the passages named below in context.
- **Discord, "How Discord Stores Trillions of Messages".** HTTP 200. Read the
  passages named below. Images not seen.
- **Elhemali and others (2022), the DynamoDB paper.** HTTP 200. Read section
  2, "History", in full.
- **Uber (2016).** HTTP 406 on my one request. Not retried, and no saved copy
  was consulted. Nothing on the page needs it now.

## Round 2 findings: were they dealt with?

| Round 2 item | Asked for | On the page now |
|---|---|---|
| Ledger 1 (the failing item) | label the Uber row, or cut the Uber sentences and change the count | Cut. The three Uber sentences and the Uber ledger row are gone; the count is now five |
| Ledger 2 | replace the Guardian access cell | Done, word for word |
| Claim 15 | "to keep its data model nearly unchanged" | Done |
| Claim 28 | "Its stated reasons for leaving were upkeep work and fees, not documents." | Done |
| Claim 34 | drop "too" | Done; the sentence was also rewritten (claim 6 below) |
| Claim 38 | "and the outages around it" | Done |

## Claims changed or added by the diff

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The Guardian kept each document in a JSON column "to keep its data model nearly unchanged" | Records that vary are not a reason to leave | supported | Guardian: "We hoped that by using the JSONB type, we could migrate off Mongo onto Postgres with minimal changes to our data model" | |
| 2 | "Its stated reasons for leaving were upkeep work and fees, not documents" | How it fails: running it is the hard part | supported | Guardian: "We lost at least two months of engineering time a year doing this database management work"; "All of these problems, combined with the hefty annual fee we were paying for the support contract and OpsManager, left us looking for an alternative database option" | |
| 3 | Reading list: "A migration at ordinary scale, and the outages around it" | Read or watch next | supported | Guardian: "two significant outages due to database problems" before the move; during it, an outage "when the proxy became unavailable for a couple of minutes" and "two more production outages" | |
| 4 | Heading "A migration can change engine, not kind"; "the engine is the software underneath" | Going deeper | own inference | Labelled in "Our own reasoning". Shown by claim 6 | |
| 5 | "Of the five published moves we read, one changed only the engine" | Going deeper | own inference | Labelled ("the count of one move in five"). The five, each with a ledger row: Amazon to Dynamo; Dynamo to DynamoDB; Discord, MongoDB to Cassandra; Discord, Cassandra to ScyllaDB; the Guardian, MongoDB to Postgres. Six less Uber is five. "Only the engine" is true of the ScyllaDB move alone: the others change kind, and the DynamoDB paper says DynamoDB took "a table-based data model that is richer than a pure key-value store" and "shared most of the name of the previous Dynamo system but little of its architecture". The count holds | |
| 6 | "Discord's 2022 move from Cassandra to ScyllaDB, a Cassandra-compatible database, kept the same model" | Going deeper | supported | Discord 2023: "ScyllaDB, a Cassandra-compatible database written in C++"; "We switched our messages database over in May 2022"; the data was copied by reading token ranges from Cassandra and writing them to ScyllaDB. No schema change is described | |
| 7 | Ledger, DynamoDB paper row: "Amazon's move from Dynamo to DynamoDB, counted among the five moves" | Sources | supported with a wording fix | DynamoDB paper, section 2: Dynamo is the "predecessor"; its "operational complexity became a barrier to adoption"; DynamoDB is "a public service launched in 2012". The section describes one system succeeding another. It does not describe a migration of data, as the other four accounts do. The count is unaffected | Replace "Amazon's move from Dynamo to DynamoDB" with "Amazon's step from Dynamo to its successor DynamoDB" |
| 8 | Ledger, Guardian row: "full text read by research and, after one refused attempt in round 1, by the fact checker in round 2" | Sources | supported | Matches the round 1 and round 2 reports. The site answered again this round (200) | |
| 9 | "Our own reasoning": "the count of one move in five" | Sources | supported | Agrees with the sentence in "Going deeper" and with the ledger row | |
| 10 | "Left out because we could not verify it: ... Uber's published account of moving from Postgres to MySQL, whose site refuses plain requests" | Sources | supported | My plain request to the article's address returned HTTP 406, as in round 2. The sentence is itself the plain label the rule in `docs/sources.md` asks for, and it asserts nothing from the article beyond its subject, which the address states | |

## Does anything still rest on the Uber source?

No. On the page, "Uber" appears once, in the "Left out" line (claim 10).
There is no Uber ledger row, no twelve-index example, no mention of slow
upgrades, a layer on MySQL or the corruption bug. The page's one statement of
a cost of the relational default (an update locks the whole row) is cited to
PostgreSQL's documentation, not to Uber. Neither SVG file mentions Uber. The
research notes still describe the Uber article; they are notes, not the page,
and need no change for this verdict.

## Ledger findings

1. The Uber row is removed, and no claim is left without a row.
2. Guardian row: accurate (claim 8).
3. DynamoDB paper row: access level unchanged and matches the research log;
   one wording fix (claim 7).
4. Nothing rests on `model memory` or `secondary summary`. No talk is implied
   to have been watched.

## Link findings

| Link | Result |
|---|---|
| Guardian article | Resolves (200). It is the article |
| Discord, "Trillions of Messages" | Resolves (200). It is the post |
| DynamoDB paper (USENIX) | Resolves (200). It is the paper |
| Uber article | No longer linked from the page |

The diff added no link. Other links were checked in round 2 and are
unchanged.

## Honesty rules

No quotation, figure or number was added. The only number changed is the
count of moves, which is the project's own and labelled.

## What I could not check and why

- **The Uber article.** The site returned 406 and I did not work around it.
  No claim depends on it.
- **Whether Discord's schema was identical after the move to ScyllaDB.** The
  post says "Cassandra-compatible" and describes a straight copy of the data;
  it does not state the schema was unchanged in so many words. Rounds 1 and 2
  accepted this, and I found nothing against it.
- **Claims the diff did not touch.** Out of scope.

## Fixes that matter most

1. Claim 7 (optional, not blocking): in the DynamoDB paper's ledger row, say
   "Amazon's step from Dynamo to its successor DynamoDB".
