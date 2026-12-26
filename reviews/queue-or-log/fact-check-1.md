**Verdict: FAIL**

Fact check, round 1, of `content/decisions/queue-or-log.md` (step 39) and its two SVGs, 2026-12-26.

78 claims: 41 supported, 15 supported with a wording fix, 7 not supported, 1 could not verify, 14 own inference.

## Fixes that matter most

- **F1. Self-check 2 is wrong on the page's own numbers (rows 69, 70).** A log
  with seven days' retention cannot serve next year's feature. Say the events
  must be retained that long (set retention, or keep them in a database). A
  reminder is due before the visit, not at booking: add a due time to the job,
  or change the example to a confirmation text.
- **F2. "A reader's place only moves forward" (row 56).** False, and it
  contradicts "A log also lets a reader move its place back". Say that the
  reader cannot get past a message without giving up on it.
- **F3. The disk comparison is not like for like (row 42).** Three copies of
  the log against one of the queue. With three copies each the queue holds
  1.08 GB, or compare one copy of each (60.48 GB and 0.36 GB).
- **F4. "Rate is not what breaks it" (row 36).** The sources say rate speeds
  the fault and can outrun cleanup. Say what they show: a modest rate was
  enough, with a transaction left open.
- **F5. The 30-second rule does not rule out held-back cleanup (rows 17, 43,
  49, 50).** PlanetScale, the page's own source, shows overlapping short
  queries doing the same damage and says timeouts do not solve it; the ledger
  says the opposite. Name `transaction_timeout` (PostgreSQL 17 on), add a check
  of the oldest snapshot age or the dead-row count before moving, and correct
  the ledger.
- **F6. Interests not stated (rows 9, 65).** Morling works at Confluent, which
  sells Kafka. River is Leach's own job queue.
- **F7. The log path has the same two-write problem (rows 22, 26).** Writing to
  the log after marking the parcel needs the outbox too, and the reader that
  inserts jobs can insert one twice. Say both.
- **F8. The Prequel case (rows 52, 55).** Note that RabbitMQ documents the
  prefetch count as a limit on unacknowledged messages, so the team's reading
  may not hold; and give a defence for it, since a repeating alarm does not
  touch a held job.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Start with a jobs table; no queue if the caller needs the result; job to a table, events to a log, both to a log feeding jobs | Short answer, summary, table, check 1 | own inference | Ledger labels the rule as ours; step 38 supports the first question | None. The bold first line applies to jobs only |
| 2 | A claim at peak at ten times quiet-hour time, long transactions ruled out: move to a broker | Short answer, sign, SVG, check 1 | own inference | Labelled. Reasoning gap: see row 43 and F5 | F5 |
| 3 | Jobs, events, claim: the definitions | Short answer, In plain words | own inference | Definitions; consistent with step 18 |  |
| 4 | By step 38's test the email can wait | In plain words | supported | sync-or-async, questions 1 and 2 |  |
| 5 | The row added in the marking transaction: both change or neither; invisible until commit; rollback removes it | In plain words | supported | Leach 2015, 'Why put a job queue in Postgres?' |  |
| 6 | A broker tracks each message and deletes on acknowledgement; a log keeps for retention, readers keep their places | In plain words, first SVG and alt | supported | queues-and-logs (step 18) |  |
| 7 | Google: a task's sender names the handler; a publisher does not know who receives | In plain words | supported with a wording fix | Cloud Tasks page: the publisher names an endpoint; publishers 'do not need to know' their subscribers | 'does not know' to 'need not know' |
| 8 | Both SVGs' titles, descriptions and labels match the page | SVGs | own inference | Compared with text |  |
| 9 | Leach (on such tables since 2015) and 37signals give 'one system to run' as the reason | A job starts | supported with a wording fix | River, 'Single dependency stacks'; Solid Queue post. Leach's 2015 reason was transactional consistency; River is his own product | Say River is his own job queue (F6) |
| 10 | 37signals makes the email service HEY | A job starts | supported | Solid Queue post |  |
| 11 | SKIP LOCKED skips a locked row instead of waiting | The claim | supported | PostgreSQL SELECT, The Locking Clause |  |
| 12 | Manual: inconsistent view, not for general use, suits consumers of a queue-like table | The claim | supported | Same paragraph |  |
| 13 | Walk-through: first claim, two workers, no job returns nothing | Bullets | own inference | Holds on reading the SQL and the locking clause |  |
| 14 | Sweep every minute; five minutes after the claim the job is waiting again | A crash | supported with a wording fix | Arithmetic: strictly older than 5 minutes, run once a minute | 'Five to six minutes after' |
| 15 | Five claims without finishing gives failed; slow worker's job can run twice | A crash | own inference | SQL reads as described |  |
| 16 | Failed state is the table's dead-letter queue | A crash | own inference | Labelled |  |
| 17 | Timeout so no transaction stays open over 30 seconds | The sign | supported with a wording fix | PostgreSQL client settings: only transaction_timeout bounds a whole transaction (PostgreSQL 17 on; not prepared transactions). statement_timeout does not | Name the setting and version (F5) |
| 18 | AWS: stream when more than one consuming application needs the data, queue when no other does | Events | supported | Kinesis and SQS FAQs, comparison answers |  |
| 19 | A log lets a reader move back and reread as far as retention; an acknowledged queue message is gone | Events | supported | Bilal, takeaways and replay |  |
| 20 | Bilal 2025 advises producing once to a stream, read directly or through a queue | Both needs | supported | InfoQ article, takeaways and conclusion |  |
| 21 | The both-needs rule is Bilal's | Ledger | supported with a wording fix | Bilal routes into a queue broker (SQS), not a jobs table | Say the jobs-table version is ours |
| 22 | A failing address must not stop the rest; reader inserts a job per delivered event | Both needs | own inference | Reasoning holds, but the insert can repeat after a crash, and the producer to log has the dual write (F7) | F7 |
| 23 | Every finished job is a deleted row to clean up | Costs | supported | Leach 2015, dead tuples |  |
| 24 | The table shares a machine with application queries (PlanetScale, a database vendor) | Costs | supported | PlanetScale, 'Sharing the load' |  |
| 25 | Iterable, a customer engagement platform, wrote in 2020 that nothing was left to inspect after acknowledgement | Costs | supported with a wording fix | InfoQ article; it is about RabbitMQ | Name RabbitMQ; 'no history' is not true of every broker (streams) |
| 26 | So the job no longer commits with your data: outbox (step 34) | Costs | own inference | Holds; applies equally to a log | F7 |
| 27 | A managed log is paid for whether or not messages flow | Costs | supported with a wording fix | Labelled as our reading; rests on AWS MSK pricing only | Say 'AWS's managed Kafka is' |
| 28 | MSK billed by broker hour and stored gigabyte | Costs | supported | MSK pricing |  |
| 29 | SQS bills by the request | Costs | supported | SQS pricing |  |
| 30 | Google: with managed Kafka the team picks cluster size and partition count | Costs | supported | choose-pubsub-kafka |  |
| 31 | Monzo, 2024: library on Kafka to retry and set aside single messages, gave up ordering | Costs | supported | Monzo post |  |
| 32 | A log leaves per-message handling to you | Costs | supported with a wording fix | Kafka 4.4 share groups acknowledge and count deliveries per record (and the page says so later) | 'With an ordinary consumer group' |
| 33 | We read no price | Costs | supported | Research log; no price on the page |  |
| 34 | 37signals, December 2023: its jobs table ran about 5.6 million jobs a day for HEY, on MySQL | Rough numbers | supported with a wording fix | Post: about 18 million jobs a day for HEY, of which about a third (5.6 million) on Solid Queue | 'the 5.6 million of HEY's daily jobs it had moved to the table'; 'fewer than HEY's' to 'fewer than that' |
| 35 | 5,600,000 / 86,400 = about 65; no peak given | Rough numbers | supported | Recomputed 64.8 |  |
| 36 | Rate is not what breaks it | Rough numbers, ledger | not supported | Leach 2015: the effect reproduces quickly at a 'relatively high rate of churn'. PlanetScale: trouble comes when cleanup cannot keep up with the rate; at 800 jobs a second its backlog ran away | F4 |
| 37 | Leach's test at roughly 50 jobs a second on PostgreSQL 9.4 | Rough numbers | supported | Leach 2015; River, 'Improvements in Postgres' |  |
| 38 | 50 x 86,400 = 4,320,000 | Rough numbers | supported | Recomputed |  |
| 39 | Lock time from under 0.01 s to 0.1 s and above | Rough numbers | supported | Leach 2015, 'Slow lock time' |  |
| 40 | Our ten times borrows that ratio | Rough numbers | own inference | Labelled |  |
| 41 | RabbitMQ team and AWS's Kafka guide both say a log's disk follows retention and a queue's the backlog | Rough numbers | supported with a wording fix | RabbitMQ says both halves. MSK guide says only that consuming does not remove, and retention does; nothing on queues | Attribute the queue half to RabbitMQ alone |
| 42 | Sum: log 181.44 GB with 3 copies against a queue's 0.36 GB | Rough numbers | not supported | Arithmetic is right for each, but the log is counted in 3 copies and the queue in 1 | F3 |
| 43 | 'Long transactions ruled out' by a 30-second timeout | The sign | not supported | PlanetScale: overlapping queries, none long, pin cleanup continuously; it says timeouts do not solve this | F5 |
| 44 | Seven days is Kafka's default; three copies the AWS guide's minimum | Rough numbers | supported | Step 18; MSK guide, replication factor at least 3 |  |
| 45 | Deleted rows go only when a vacuum finds no transaction that could see them | How it fails | supported | PostgreSQL routine vacuuming; Leach 2015 |  |
| 46 | The table deletes nearly every row; one long transaction holds cleanup back and claims slow | How it fails | supported | Leach 2015 |  |
| 47 | Leach, then at Heroku, wrote it in 2015: 10,000 jobs, healthy workers, close to an hour, another team's open transaction | How it fails | supported with a wording fix | The figures come from a second-person opening scene; the transaction was on a follower | 'He opens with a scene' |
| 48 | PlanetScale re-ran the test in 2026 on PostgreSQL 18: queue near empty, deleted rows still piled up | How it fails | supported | 'Recreating the problem' (a rewrite of the test) |  |
| 49 | Defence: a timeout on every transaction and no other team's queries, which is Leach's lesson | How it fails | supported with a wording fix | Leach: a supervisor that ends old transactions, statement_timeout (insufficient alone), no sharing across teams | Say 'end old transactions' |
| 50 | Ledger: PlanetScale used for 'timeouts as a defence' | Ledger | not supported | PlanetScale says none of the timeouts solves its problem | F5 |
| 51 | Prequel, 2023: consumers prefetched the next message; hours-long jobs; transfers up to a few hours late | How it fails | supported | Prequel post |  |
| 52 | Prequel found no setting that stopped it, and says it may have used the broker wrongly | How it fails | supported with a wording fix | Post says so. RabbitMQ's consumer-prefetch doc (repository copy) defines the count as a limit on unacknowledged messages, so 1 should hold no spare if acknowledged after the work | F8 |
| 53 | DVLA, 2023: 20+ critical messages on an SQS dead-letter queue; first alarm not acted on, did not repeat | How it fails | supported | DVLA, 'How we lost some messages' |  |
| 54 | SQS keeps at most 14 days; deleted; rebuilt from source records; luck | How it fails | supported | Same post |  |
| 55 | Defence: an alarm that repeats while anything is parked | How it fails | own inference | Fits DVLA; does nothing for Prequel's held job | F8 |
| 56 | A reader's place only moves forward | How it fails | not supported | The page itself and step 18 say a consumer can move its position back | F2 |
| 57 | A message that cannot be processed stops its partition; Monzo and Bilal both say so | How it fails | supported | Monzo 'poison pills'; Bilal 'Handling Poison Pills' |  |
| 58 | Defence: jobs, or a second topic as Monzo does | How it fails | supported | Monzo, deadletter topic |  |
| 59 | Kafka 4.4 share groups: several consumers on a partition, single acknowledgement, 30 s default lock | Going deeper | supported | Kafka design, The Share Consumer |  |
| 60 | RabbitMQ has had streams since 3.9 | Going deeper | supported | compare/kafka.md |  |
| 61 | Its comparison, a rival's and open about it, says share groups lack per-message delay, priority, expiry; 'out of date on both sides' | Going deeper | supported | Same file, disclosure and share-groups section |  |
| 62 | Choose by behaviour, not product name | Going deeper | own inference | Labelled |  |
| 63 | Leach 2015: calling PostgreSQL a poor fit was at least partly correct | Going deeper | supported | Leach 2015, 'Lessons learnt' |  |
| 64 | Leach 2023: he had understated the benefits; Heroku never replaced its table | Going deeper | supported | River |  |
| 65 | Morling, 2025: accepts a table for jobs, rejects it as a log; existing tool over your own | Going deeper | supported with a wording fix | Essay says so. Morling states there that he works at Confluent, which sells Kafka; the page omits it | F6 |
| 66 | Our statements show what such a tool does | Going deeper | own inference | Loose but harmless |  |
| 67 | Honeycomb: on 5 December 2025 a cleanup step destroyed brokers; leaderless partitions; EU intake down for hours | Going deeper | supported | Honeycomb report, summary and narrative |  |
| 68 | AWS and Google list order within a key as a reason for a log; step 36 covers ordering | Going deeper | supported | Kinesis FAQ; choose-pubsub-kafka; topic map |  |
| 69 | Check 2: each event to the log; the new feature must read old ones | Check yourself | not supported | With the 7-day default the page cites, next year's feature cannot read old events | F1 |
| 70 | Check 2: the reminder sender turns each event into a job | Check yourself | not supported | The page's table and claim have no send-at time, so the reminder would be sent at booking | F1 |
| 71 | Check 3: 90 / 3 = 30; transactions not ruled out | Check yourself | own inference | Arithmetic correct |  |
| 72 | Reading times ours, except DVLA's 10 minutes | Read next | supported | DVLA page shows 10 min |  |
| 73 | 'Read in part' and 'in full' labels | Read next | supported | Match the research log |  |
| 74 | Two AWS rules, PostgreSQL 'titled version 19', 'updated December 2026', Honeycomb date in metadata | Ledger | supported | Seen on the fetched pages |  |
| 75 | We watched no video, read no book; figures not seen | Ledger | supported | Research log |  |
| 76 | We ran the table, statements and sweep on PostgreSQL 16 | Ledger | could not verify | Not run by this check (Bash is limited to downloading). staff-review-1.md records its own PostgreSQL 16 run; the research notes hold no log of the writer's | Put the run log in research/ |
| 77 | No speed figure because the one benchmark we read is a vendor's | Left out | supported with a wording fix | Research log also records DBOS and RudderStack figures on their own systems | 'the benchmarks we read were vendors' own' |
| 78 | Nothing found: retention loss, dated poison-message report, capacity on stated hardware | Left out | supported | Matches research 'looked for and not found' |  |

## Ledger findings

- PlanetScale row: "timeouts as a defence" is not what the source says (F5).
- Own-reasoning list: "Rate is not what breaks it" does not hold (F4), and "the
  both-needs rule is Bilal's" goes further than Bilal.
- No claim rests on memory or a secondary summary. No talk or video is implied
  watched.
- Levels may be raised by this check (fact-checker, round 1): Leach 2015,
  Morling, Monzo, DVLA and Prequel were read to the end as text (charts, images
  and, for Prequel, code not seen).
- Sources opened by this check and not in the ledger: PostgreSQL client
  connection settings and routine vacuuming; RabbitMQ consumer prefetch
  (repository copy). Cite any that a fix uses.

## Link findings

- All external links in the ledger and reading list answered 200 and hold what
  the page says. The internal link targets exist.
- "Read or watch next": the Leach entry names two articles and links only the
  first. Add the River link.

## Honesty rules

- No long copied text, no copied figure, no invented number found. The incidents
  are first-party, with Leach's opening scene to be marked as such.
- No IP-like dotted numbers on the page.

## Not checked

- The PostgreSQL 16 run (row 76): not run here.
- Pictures and charts in the sources.
- The SVGs were read as source, not rendered.
