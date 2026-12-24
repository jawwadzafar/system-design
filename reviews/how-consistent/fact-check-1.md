# Fact check: how-consistent, round 1

**Verdict: PASS**

No claim is `not supported` and none is `could not verify`. Nine claims are
true but need a wording fix; they do not block the pass and are listed below.
All links resolve. The ledger is honest, with three small corrections.

Checked on 2026-12-24. Page: `content/decisions/how-consistent.md`. Images:
`content/assets/how-consistent/one-write-two-readers.svg` and
`content/assets/how-consistent/three-questions.svg`.

## Counts

| Verdict | Count |
|---|---|
| supported | 60 |
| supported with a wording fix | 9 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 16 |
| Total | 85 |

## The fixes that matter most

1. **Claim 48.** "Facebook's sensitive reads did not use this path at all"
   overstates the paper. The authors write that they "surmise" the low rate
   is due primarily to sensitive applications avoiding this path. It is their
   explanation, not a measured fact, and "at all" is not in the source.
2. **Claims 53 and 55.** The 2025 AWS account stops one step short. The old
   plan overwriting the new one did not by itself cause the outage; a
   clean-up job then deleted the old plan, which left the service's address
   record empty. "Took down" is also stronger than Amazon's own words.
3. **Claim 62.** Twilio says the repeated charging affected only accounts
   with automatic recharge switched on. The page drops that condition.
4. **Claim 30.** "the others take the cheaper default" is true of DynamoDB
   and Cassandra. Spanner's default read is the strong one, and staleness is
   what a read opts into.
5. **Claim 22.** Terry has no fan checking the score. His fan is the "stat
   watcher", who looks up season totals.

## How sources were opened

Every source in the ledger was downloaded again in this round, into a
temporary directory outside the repository, and converted to text (`w3m` for
HTML, `pdftotext` for PDFs). I read the passages myself; no summarising tool
was used. No site refused a request. Figures, charts and animations in the
sources were not seen. No video was watched.

## Claims

"Where" uses the page's section headings.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Once data is on more than one machine, a read can be answered with an old value | Short answer | supported | Vogels 2008, the inconsistency window; Slack: replicas "can lag significantly, leading to potential reads of stale/out of date data" | none |
| 2 | Decide per read; default to slightly old plus "people see their own changes" | Short answer, summary, self-check 1 | own inference | Labelled in the ledger as the project's combination. Parts rest on Terry, Brewer, Cosmos DB | none |
| 3 | Ask for the latest value only where someone acts irreversibly or writes back a derived value | Short answer, "The question that decides" | own inference | Generalised from Terry's scorekeeper, umpire and statistician. The page presents the question as its own ("So ask of each read") | none |
| 4 | The guarantee costs more, is slower across long distances, can be refused when machines cannot reach each other | Short answer | supported | Cosmos DB (double request units; latency formula); DynamoDB (half cost); Abadi (WAN latency); Brewer and Kleppmann (partition) | none |
| 5 | Cache page link; read-replicas page not published yet | Before you read | supported | `add-a-cache.md` exists in the same folder; `read-replicas.md` is `in-review` | none |
| 6 | With one machine and one copy, every read sees every earlier write | In plain words | supported | Follows from Terry's and Vogels's definitions of strong consistency; no replication, no lag | none |
| 7 | Copies are kept so data survives a failure and to share read work | In plain words | own inference | Labelled in the ledger. Slack's post happens to say the same ("to increase database throughput, as well as for failure tolerance") | none |
| 8 | A write lands on one copy first and is passed on; the delay is replication lag | In plain words | supported | Slack: changes "are committed in the primary before they are applied in the replicas"; Abadi, primary-first replication | none |
| 9 | Price 10 to 12, copy A and copy B, two readers; first diagram, its alt text, and the SVG's title, description and labels | In plain words | own inference | Hypothetical, labelled in the ledger. The SVG wording matches the page and the alt text exactly | none |
| 10 | A system can hold the write back until every copy has it, or check several copies on each read; both mean waiting | In plain words | supported | Abadi, the replication options and the quorum case: "latency is already inherent in the quorum protocol" | none |
| 11 | 2011 Microsoft Research report by Doug Terry describes six promises by what a reader can observe | Level by level | supported | Terry, dated October 2011; "Table 1. Six Consistency Guarantees"; "implementation-independent" | none |
| 12 | Strong: every read returns the latest value, whoever wrote it | Table | supported | Terry: "a read observes the effects of all previously completed writes" | none |
| 13 | Bounded staleness: may be old, never older than a set limit | Table | supported | Terry: returns values written more than T ago, or newer | none |
| 14 | Read your writes: you always see your own changes; others' recent changes may be missing | Table | supported | Terry, "Read My Writes". Terry notes other papers call it "Read Your Writes", so the page's name is legitimate | none |
| 15 | Monotonic reads: never goes back; first read may be very old | Table | supported | Terry: "can read arbitrarily stale data ... but is guaranteed to observe a data store that is increasingly up-to-date" | none |
| 16 | Consistent prefix: an old state, but one that really existed | Table | supported | Terry: "a version of the data store that existed at the master at some time in the past" | none |
| 17 | Eventual: old values, values going backwards, mixes that never existed | Table | supported | Terry: "an arbitrary subset of the writes"; the score table and the text after it (scores that never existed) | none |
| 18 | "Eventual" promises only that if writes stop, all copies end up agreeing | Level by level | supported | Vogels: "if no new updates are made to the object, eventually all accesses will return the last updated value" | none |
| 19 | The four middle rows are not one ladder; you can ask for two at once | Level by level | supported | Terry: "None of these four guarantees is stronger than any of the others"; a client "could request monotonic reads and read my writes" | none |
| 20 | Terry: the level depends as much on who is reading as on the kind of data | The question that decides | supported | Terry, conclusion: "depends as much on who is reading the data as on the type of data" | none |
| 21 | The scorekeeper reads, adds one, writes back; an old read leaves a wrong score | The question that decides | supported | Terry 4.1: "runs the risk of writing an incorrect score". "For good" is the page's gloss and is fair | none |
| 22 | "A fan checking the score is only looking" | The question that decides; ledger row for Terry | supported with a wording fix | Terry's fan is the "stat watcher" (4.6), "a fan inquiring about the total number of runs ... this season". The readers of the live score who only pass it on are the radio reporter and the sportswriter | Replace with: "A reporter reading out the score is only looking." In the ledger row, change "the scorekeeper and the fan" to "the scorekeeper and the reporter" |
| 23 | Shop sells the last item twice; permission check reads a list from before a removal | The question that decides | own inference | Both labelled hypothetical in the ledger. The permission case matches Zanzibar's Example B | none |
| 24 | Display-only data: likes, comments, a profile page | The question that decides | supported | Cosmos DB: "count of Retweets, Likes, or nonthreaded comments". The ledger says the profile page is the project's addition | none |
| 25 | Brewer, 2012: a cash machine cut off from its bank keeps paying out up to a limit; the bank corrects overdrafts afterwards | The question that decides | supported | Brewer, ATM sidebar: "modern ATMs limit the net withdrawal to at most k"; "The bank compensates by charging a fee and expecting repayment" | none |
| 26 | If harm is capped and repairable, an old read may be an acceptable risk | The question that decides | supported | Brewer, same sidebar: "Given that the risk is bounded, the problem is not severe" | none |
| 27 | After a user writes, send that user's reads to the primary for a short while | Cheaper ways, self-check 2 | supported | Brewer on Facebook: the update goes to the master copy "as do all the user's reads for a short time" | none |
| 28 | Or hand the user a token and answer only from a copy that has caught up to it | Cheaper ways, self-check 2 | supported | Cosmos DB, session tokens: a replica without data for the token is skipped and the client retries elsewhere | none |
| 29 | Set a limit on lag; stop reading from a copy further behind | Cheaper ways | own inference | Labelled in the ledger as general advice drawn from Slack and Cosmos DB | none |
| 30 | "Several databases let one read ask for the latest value while the others take the cheaper default" | Cheaper ways | supported with a wording fix | True for DynamoDB (eventual default, `ConsistentRead` flag) and Cassandra. Spanner runs the other way: strong is the default bound and a read opts into staleness. Cosmos DB's page describes a request overriding "with session or weaker consistency" | Replace with: "Several databases let each read set its own level, so only a few reads pay for the latest value." |
| 31 | DynamoDB has a flag on each read | Cheaper ways | supported | DynamoDB guide: "an optional ConsistentRead parameter" on GetItem, Query and Scan | none |
| 32 | Cassandra, Spanner and Cosmos DB have their own per-request settings | Cheaper ways | supported | Cassandra: "a per-operation tradeoff ... through Consistency Levels". Spanner: a timestamp bound on "a single read call". Cosmos DB: "override the default consistency level for a specific request" | none |
| 33 | The three questions, their order, the second diagram, its alt text, and the SVG's title, description and labels | The decision in one picture | own inference | Labelled in the ledger. SVG wording matches the page. "(strong)" in the SVG matches the table's name | none |
| 34 | A strong read does more work than a read from one copy; two vendors price it at about double | What it costs | supported | Cosmos DB: strong and bounded staleness read "two replicas in a four-replica set"; request-unit cost "twice that of weaker consistency levels". DynamoDB: "half the cost". "About double" is labelled as the project's reading | none |
| 35 | Far-apart copies: something waits for a message to cross the distance; latency grows with distance | What it costs | supported | Abadi: "For data replication over a WAN, there is no way around the consistency/latency tradeoff"; Cosmos DB's formula scales with round-trip time | none |
| 36 | When copies cannot reach each other, a system that promised the latest value must refuse or delay; an eventual read can still be answered | What it costs | supported | Brewer, the partition decision; Kleppmann, the two-datacentre example ("must stop accepting reads and writes") | none |
| 37 | Amazon says S3 customers built their own tracking systems to catch rare stale reads, until S3 became strongly consistent | What it costs | supported | Vogels 2021: "customers put in place their own application code to track" inconsistencies; s3mper and S3Guard; strong consistency "for all requests" | none |
| 38 | Harder debugging: the answer depends on which copy you ask | What it costs | own inference | Labelled in the ledger. Background in the InfoQ panel: "the state doesn't exist in one place" | none |
| 39 | Cosmos DB documentation (April 2026): a strong or bounded-staleness read is charged twice as much as a weaker one | Rough numbers | supported | Page stamped "Last updated on 2026-04-27". "The RU cost of reads for local minority reads is twice that of weaker consistency levels" | none |
| 40 | DynamoDB: an eventual read is half the cost of a strong one | Rough numbers | supported | "Eventually consistent reads are half the cost of strongly consistent reads" | none |
| 41 | Cosmos DB, strong across regions: 99 writes in 100 finish within twice the round trip between the two farthest regions, plus 10 ms | Rough numbers | supported | "write latency is equal to two times round-trip time (RTT) between any of the two farthest regions, plus 10 milliseconds at the 99th percentile" | none |
| 42 | At the other levels its figure is under 10 ms | Rough numbers | supported | "Write latency for all consistency levels is guaranteed to be less than 10 milliseconds at the 99th percentile", with multi-region strong accounts as the stated exception. It is a vendor guarantee at the 99th percentile, which the page's "its figure" conveys | none |
| 43 | 2 × 100 + 10 = 210 ms | Rough numbers | own inference | Arithmetic redone: correct. The 100 ms input is labelled as made up ("Suppose") | none |
| 44 | No trustworthy figure found for a strong read within one region | Rough numbers | own inference | A statement about the project's own search. None of the sources I opened gives one | none |
| 45 | Facebook measured TAO, the data store behind its social network, for 12 days in 2015 | Rough numbers | supported | Lu and others: "Facebook's replicated storage for its social graph"; "a 12-day-long trace ... collected from August 20, 2015 to August 31, 2015". The trace covered a sample (1 in a million objects); the page does not claim otherwise | none |
| 46 | About 0.0004% of reads of one kind of record returned something a strongly consistent system would not have | Rough numbers | supported | Abstract: "0.0004% of reads to vertices would return different results in a linearizable system". Section 3.3 gives "around 0.00039%" in running text, which agrees | none |
| 47 | 0.0004 ÷ 100 = 0.000004; 4 in a million; 1,000,000,000 × 0.000004 = 4,000 a day | Rough numbers | own inference | Arithmetic redone: all three steps correct. The billion is labelled as made up | none |
| 48 | "The authors add that Facebook's sensitive reads did not use this path at all" | Rough numbers | supported with a wording fix | Section 5.1: "we surmise that it is due primarily to sensitive applications avoiding eventually consistent TAO". Some mark reads "critical"; others build their own infrastructure. It is the authors' explanation, and "at all" is not in the source | Replace with: "The authors think it is low mainly because sensitive applications avoid this path." |
| 49 | DynamoDB: a change reaches other regions "typically within a second", which is not a limit | Rough numbers | supported with a wording fix | The sentence is about global tables in their default mode: "item changes are replicated to the other replicas typically within a second". An ordinary table has no other regions | Replace "says a change reaches other regions" with "says a global table's change reaches other regions" |
| 50 | A 2012 simulation of one style of database, using two companies' timings, found reads "usually" fresh within tens of milliseconds | Rough numbers | supported with a wording fix | Bailis and others: Monte Carlo analysis of Dynamo-style quorums on latencies from LinkedIn and Yammer. Their words are "frequently" (abstract) and "often consistent after tens of milliseconds" (conclusion). "Usually" is a notch stronger | Replace "usually" with "often" |
| 51 | One case needed 1,364 ms before 99.9% of reads were fresh | Rough numbers | supported | Section 5: the Yammer fit with R=W=1 "reached a 99.9% probability of consistency 1364 ms after commit"; Table 4 value 1364.0 | none |
| 52 | Read a counter, add one, write back on a stale read: the write silently erases someone else's update | How it fails, self-check 3 | supported | Terry 4.5: "If an old statistic is returned, then the updated value written back will undercount the team's total runs" | none |
| 53 | "The same shape took down Amazon's DynamoDB service in one region in October 2025, by Amazon's own account" | How it fails | supported with a wording fix | AWS: "increased Amazon DynamoDB API error rates in the N. Virginia (us-east-1) Region"; customers "were unable to establish new connections". Date and region correct. "Same shape" is labelled as the project's comparison. "Took down" is stronger than the source | Replace "took down" with "disrupted" |
| 54 | An automated worker checked once that the list of network addresses it was about to apply was newer than the one in place | How it fails | supported | AWS: the DNS Enactor "makes a one-time check that its plan is newer than the previously applied plan". Amazon's term is a "DNS plan", "a set of load balancers and weights"; when the plan was deleted "all IP addresses for the regional endpoint were immediately removed". "List of network addresses" is a fair plain-words paraphrase | none |
| 55 | It was then delayed; by the time it acted the check was no longer true, and it overwrote a newer list with an old one | How it fails | supported with a wording fix | AWS: the check "was stale by this time due to the unusually high delays"; the older plan overwrote the newer. But the outage came from the next step: the other worker's clean-up "then deleted this older plan", leaving an empty record. The page implies the overwrite alone caused the failure | Replace "overwrote a newer list with an old one." with "overwrote a newer list with an old one, which a clean-up job then deleted." |
| 56 | Defence: read the latest value for anything written back; make the check as close to the action as you can | How it fails | own inference | The first half is Terry's lesson. The second half is the project's advice and is not in the ledger's list of own reasoning | Add "make the check as close to the action as you can" to that list |
| 57 | GitHub, 2018: a 43-second network break, more than 24 hours degraded; dozens of read copies hours behind; each request had a good chance of reaching one; users saw out-of-date pages | How it fails | supported | GitHub: "restored in 43 seconds"; "24 hours and 11 minutes of service degradation"; "dozens of database read replicas that were multiple hours delayed"; "had a good chance of hitting a read replica that was multiple hours delayed" | none |
| 58 | Slack wrote in 2023 that it takes a copy out of service once it is more than an hour behind | How it fails | supported | Post dated 15 November 2023: "we take replicas out of service if their replication lag is higher than one hour" | none |
| 59 | Watch lag as a number, and alert on it | How it fails | own inference | Labelled in the ledger | none |
| 60 | Twilio, which sells phone and messaging services, described a billing failure in 2013 | How it fails | supported | Post dated 23 July 2013, incident 18 July 2013. The post itself names "Voice and SMS message services" | none |
| 61 | Not a lagging copy. The balance store was restarted with a wrong configuration and came up empty and unable to accept writes; every balance read as zero | How it fails | supported | Root cause: the restart "caused redis-master to read an incorrect configuration file"; "redis-master dropped all balance data"; it booted "as a slave of itself, putting it in read-only mode"; "With all account balances at zero and read-only" | none |
| 62 | "Each billable event then charged the customer's card to top up", the new balance could not be saved, so the next event charged again | How it fails | supported with a wording fix | Root cause: usage "triggered the billing system to attempt a recharge"; cards were charged "without being able to update the balances themselves". But: "This only affected accounts with auto-recharge enabled." The page drops that condition | Replace "Each billable event then charged the customer's card to top up" with "Where automatic top-up was on, each billable event charged the customer's card" |
| 63 | Twilio says 1.4% of customers were affected | How it fails | supported | "This incident affected 1.4% of Twilio's customers". The timeline also records a recurrence the same day affecting "another 0.3%"; not needed on the page | none |
| 64 | Twilio changed its system so that when a balance is missing or cannot be written it neither charges cards nor suspends accounts | How it fails | supported | "if billing balances don't exist or cannot be written, the system will not suspend accounts or charge credit cards" | none |
| 65 | Cosmos DB keeps "read your writes" with a token held by the client; a restarted program has no token and gets eventual reads until it writes again | How it fails | supported | "if the client is re-created, its cache of session tokens is also re-created ... read operations follow the same behavior as Eventual Consistency until subsequent write operations rebuild the client's cache" | none |
| 66 | In DynamoDB a table can give strong reads while one kind of index on it is always eventual | How it fails | supported | "All reads from GSIs and streams are eventually consistent"; strong reads "only supported on tables and local secondary indexes" | none |
| 67 | Check the whole path; pass the token along between devices or programs | How it fails | own inference | Labelled in the ledger. Cosmos DB mentions passing tokens "from one client instance to another" | none |
| 68 | Linearizability; Kleppmann's informal version | Going deeper | supported | Kleppmann: "If operation B started after operation A successfully completed, then operation B must see the system in the same state as it was on completion of operation A, or a newer state" | none |
| 69 | Not the C in ACID, which is about a transaction keeping the database's rules | Going deeper | supported | Kleppmann: "nothing to do with the C in ACID". Brewer sidebar: "In ACID, the C means that a transaction preserves all the database rules" | none |
| 70 | CAP: not both perfectly consistent and perfectly available while a partition is in progress | Going deeper | supported | Brewer: "CAP prohibits only a tiny part of the design space: perfect availability and consistency in the presence of partitions" | none |
| 71 | Brewer calls "two of three" misleading; partitions are rare; the choice can be made per operation | Going deeper | supported | "The '2 of 3' formulation was always misleading"; "partitions are rare"; "the choice can change according to the operation or even the specific data or user involved" | none |
| 72 | Kleppmann: "CP" and "AP" are poor labels for a product; many real systems are neither | Going deeper | supported | Section "Many systems are neither linearizable nor CAP-available"; "we should stop putting datastores into the 'AP' or 'CP' buckets" | none |
| 73 | Abadi's PACELC adds the no-partition case: latency against consistency on every request | Going deeper | supported | Abadi: "else (E), when the system is running normally in the absence of partitions, how does the system trade off latency (L) and consistency (C)?"; the tradeoff "is present at all times during system operation" | none |
| 74 | He argues this shaped systems such as Dynamo and Cassandra more than CAP did | Going deeper | supported | Abadi: the consistency and latency tradeoff "arguably has been more influential on DDBS design than the CAP tradeoffs"; Dynamo, Cassandra and Riak named. "He argues" carries the "arguably" | none |
| 75 | With N copies, W acknowledging, R asked: W + R > N makes every read overlap the latest write | Going deeper | supported | Vogels: "If W+R > N, then the write set and the read set always overlap" | none |
| 76 | Vogels of Amazon and Cassandra's documentation call the result strong | Going deeper | supported | Vogels: "one can guarantee strong consistency". Cassandra: "If this type of strong consistency isn't required" | none |
| 77 | "Abadi and Kleppmann say the overlap alone does not meet the formal definition" | Going deeper | supported with a wording fix | Abadi says exactly this: "simply using a quorum protocol is not sufficient to guarantee consistency to the level defined by Gilbert and Lynch". Kleppmann says something different: "it would be unwise to rely on it", because of sloppy quorums and read repair | Replace with: "Abadi says the overlap alone does not meet the formal definition, and Kleppmann calls relying on it unwise." |
| 78 | Treat it as "sees the latest acknowledged write in normal operation" | Going deeper | own inference | The project's wording, in line with Cassandra's "all acknowledged writes being visible to subsequent reads". Not in the ledger's list of own reasoning | Add it to that list |
| 79 | Facebook's paper explains its low rate: writes were rare, and the login system marked its reads as critical, which sent them to the primary | Going deeper | supported | Section 3.3: "the low percentage of anomalies is primarily due to the low frequency of writes, and the locality of requests"; "only 1 in 450 operations was a write". Section 5.1: "the login framework—mark reads as 'critical' in TAO, which then provides linearizability by forcing requests to go through the master-root cache". The source says the master's cache, not the database itself; "the primary" is an acceptable simplification | none |
| 80 | The number does not show the decision is unnecessary | Going deeper | own inference | Labelled in the ledger; the reasoning holds given claim 79 | none |
| 81 | Facebook continuously compares what its copies return, and alarms on spikes | Going deeper | supported | Section 1: the metric reflects "all replicas returning the same results for a user's read request"; deployed "since 2012". End of section 4: the checker "monitors inconsistency rate in real time and alarms when there is a spike" | none |
| 82 | Zanzibar calls a check against an outdated access list the "new enemy" problem; a token is stored with each version of the content, and a check must use data at least as new | Going deeper | supported | Section 2.2: the "new enemy" problem arises "when we apply old ACLs to new content"; the client stores a "zookie for each content version"; Zanzibar may "choose any timestamp fresher than the one encoded in a zookie" | none |
| 83 | Self-check answers 1 to 3 | Check yourself | supported | Each restates page content already checked (claims 2, 3, 27, 28, 52). A counter that loses decrements ends above the true number, so answer 3 is consistent | none |
| 84 | Read next: four titles, authors, descriptions; GitHub's 14 minutes is stated on its page; other times are estimates; no video watched | Read or watch next | supported | Titles and authors match the fetched documents. GitHub's page header reads "14 minutes". Abadi's paper is where PACELC is introduced | none |
| 85 | Closing note: Facebook's figure is one company's system and counts only anomalies that happened in the sample; Terry's example is constructed | Sources | supported | Lu and others, limitations in section 3.4 (sampled view; rare objects may be missed). Terry's game is an invented example | none |

## Ledger findings

- **Access levels match the research log** for all eighteen rows. Nothing on
  the page rests on a source at `model memory` or `secondary summary`. No
  talk is implied to have been watched; the InfoQ panel is correctly shown as
  a partial transcript read with the video not watched, and no claim rests on
  it alone.
- **Terry row.** "the scorekeeper and the fan" should read "the scorekeeper
  and the reporter" once claim 22 is fixed.
- **Lu and others row.** The alarm claim (claim 81) rests on the closing
  paragraph of section 4, which the row's list of sections read does not
  include. I read that paragraph in this round, together with the abstract,
  the vertex results in section 3.3 and section 5.1. The row may add "the
  last paragraph of section 4 (checked by the fact checker, 2026-12-24)".
  The level stays `partial read`.
- **Own reasoning list.** Two pieces of project advice are missing from it:
  "make the check as close to the action as you can" (claim 56) and "Treat
  it as 'sees the latest acknowledged write in normal operation'" (claim 78).
- **Twilio and AWS rows.** I read the same parts the rows name (summary,
  root cause and remedies for Twilio; the opening and the DynamoDB section
  for AWS). No change of level.
- The ledger's statement that two damaged tables in the Facebook paper were
  not used is true of the page: every Facebook figure on it is in the
  abstract or the running text.

## Honesty rules

- No copied text beyond short marked quotations. The two quoted phrases,
  "typically within a second" and "new enemy", are exact and short.
- No copied figures. Both diagrams are the project's own.
- No invented numbers. The 100 ms round trip and the billion reads a day are
  marked with "Suppose" and listed as made-up inputs.
- Numbers carry their conditions, apart from claims 49 and 62 above.
- All four incidents (GitHub, Twilio, AWS, Slack's practice) are first-party.

## Link findings

All eighteen external links in the ledger, and the four repeated under "Read
or watch next", returned HTTP 200 and lead to the document the page names.
Two answer after a redirect to a sibling host of the same organisation
(GitHub's blog and Google Cloud's documentation); the content is the right
page in both cases. The internal link to `add-a-cache.md` and both image
paths resolve.

## What I could not check, and why

- Anything visible only in a figure, chart or animation in the sources. The
  page cites none.
- The two damaged tables in the Facebook paper. The page does not use them.
- Cosmos DB's separate article on overriding the default level was not
  opened. Claim 30's note about Cosmos DB rests on one sentence of the main
  consistency page.
- Reading times other than GitHub's are the project's estimates, as the page
  says.
- No video was watched.
