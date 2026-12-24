# Fact check 1: `replication`

Page: `content/blocks/replication.md` ("How do copies of data stay in step?"), with the
three pictures in `content/assets/replication/`. Checked 2026-12-24.

**Verdict: FAIL**

Four claims are `not supported`. None is a fact about replication: three are statements the
ledger makes about itself (two points listed as "our own reasoning" are stated by a listed
source, and one row says nothing rests on a post that one claim rests on alone), and one is a
word count. Each has a one-line fix below. One inference is on the page without a label.
Sixteen claims need a wording fix. No figure from the PBS or Dynamo papers is on the page.
No claim rests on a source marked `could not access`.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 78 |
| supported with a wording fix | 16 |
| not supported | 4 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 5 |
| own inference (not labelled on the page) | 1 |
| Total | 104 |

## How the check was done

Every source in the ledger was downloaded again with a plain command-line client and read as
extracted text (`w3m` for pages, `pdftotext` for PDFs, both plain and layout-preserving). No
summarising tool was used. The robots file of every host was read first; none of the hosts
used disallows the paths read. `martin.kleppmann.com` serves only a commented preamble with no
rule and no signal value, which `docs/sources.md` says is not a refusal. `aphyr.com` names AI
clients and disallows them: nothing was fetched from it. The request for the robots file of
`vldb.org` returned 403: nothing was fetched from it. Every request for a source returned 200
on the first try. Pictures inside the sources were not seen. No video was opened.

Sources are named below as: PG-LS (PostgreSQL 26.2 Log-Shipping Standby Servers), PG-FO (26.3
Failover), PG-WS (19.5 Write Ahead Log settings), PG-WAL (28.3 Write-Ahead Logging), MY-R,
MY-SS, MY-IMPL, MY-SW, MY-GR (the five MySQL rows), MDB (the three MongoDB pages), KAFKA, KN
(Kleppmann's lecture notes), DYN (Dynamo paper), CASS, RIAK, PBS, JEP (Jepsen, MongoDB
3.4.0-rc3), SRE, KL (Kleppmann's 2016 post), GH18 (Warner), GH12 (Newland), GHHA (Noach), TERRY.

## Claims

### The short version, Before you read, In plain words

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Replication is keeping the same data on several machines; each copy is a replica | Short version; In plain words | supported | KN, opening of chapter 5: "maintain a copy of the same data on multiple nodes, each of which is called a replica" | |
| 2 | "Most often" one machine is the leader; "In the most common arrangement" | Short version; In plain words | supported with a wording fix | KN, text after slide 103: "many database systems designate one replica as leader" and "widely used". No source read ranks the arrangements | "Most often one machine, the leader, takes" becomes "Often one machine, the leader, takes". "In the most common arrangement," becomes "In a widely used arrangement," |
| 3 | The leader sends its log to the others, which replay it | Short version | supported | PG-LS introduction and 26.2.2; MY-IMPL opening; MDB Replication | |
| 4 | Answering before another machine has the change: a crash can lose a write the client was told was saved | Short version | supported | PG-LS 26.2.8, first paragraph | |
| 5 | Waiting makes every write slower and can stall when the other machine is unreachable | Short version | supported | PG-LS 26.2.8 ("necessarily increases the response time"; "may never be completed") | |
| 6 | Replacing a dead leader is called failover; "It is where copies lose data" | Short version; summary | own inference | KN, opening of chapter 6, names failover. The second sentence is the page's own wording and is listed as such. Holds: every loss the page documents happens at a change of leader | |
| 7 | The two earlier pages say what the bullets say they do | Before you read | supported | `how-databases-work.md` (log record flushed before commit); `unreliable-networks.md` ("A timeout is a guess"; slow and dead look the same). Both links resolve | |
| 8 | The MySQL and MongoDB manuals and Kleppmann's notes give three reasons | In plain words | supported | KN slide 87 (faulty replicas, spread load, near users); MDB Replication ("loss of any single server", "increased read capacity", "data locality"); MY-R (scale-out, long-distance data distribution) | |
| 9 | The difficulty lies in managing changes to the data | In plain words | supported | KN 5.1: "the main problem in replication is managing changes to the data" | |
| 10 | Every write goes to the leader; followers apply the changes in the same order | In plain words | supported | KN after slide 103: "the followers apply those changes in commit order" | |
| 11 | First picture, its alt text and its labels (client, every write, leader adds it to its log, the log, follower replays the log) | Picture 1 | supported | Matches claims 3 and 10. The SVG text, title and description agree with the alt text | |
| 12 | Role names: primary and standby; source and replica; primary and secondary | In plain words | supported | PG-LS; MY-R first sentence; MDB Replication | |
| 13 | Two things decide how such a system behaves | In plain words | own inference | Listed under "Our own reasoning". Holds as a framing of the two sections that follow | |

### How it works

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 14 | A database flushes each change to a log and redoes from it after a crash | The leader's log | supported | PG-WAL, first paragraph | |
| 15 | A standby is a server in continuous recovery, applying the primary's log as it arrives | The leader's log | supported | PG-LS: "each standby server operates in continuous recovery mode"; 26.2.2: "continuously applies WAL received from the primary". The contrast with a crashed server is the page's gloss and is fair | |
| 16 | The log can be sent as a stream of records over a connection, as they are written | The leader's log | supported | PG-LS 26.2.5: "streams WAL records to the standby as they're generated" | |
| 17 | MySQL and MongoDB do the same with logs of their own | The leader's log | supported | MY-IMPL (binary log, relay log); MDB (oplog) | |
| 18 | Same start, same changes, same order gives the same state, if each change is deterministic | The leader's log | supported | KN slide 101 and the paragraph after it | |
| 19 | MySQL warns that a statement whose result can vary is hard to replicate; its default is rows | The leader's log | supported | MySQL page on statement and row formats: "nondeterministic behavior is difficult to replicate"; Replication Formats: "Row-based logging is the default method" | |
| 20 | Asynchronous is the default in PostgreSQL and MySQL | Answers before or after | supported | PG-LS 26.2.8 first sentence; MY-R first paragraph | |
| 21 | If the primary crashes some committed transactions may not have reached the standby; loss grows with delay | Answers before or after | supported | PG-LS 26.2.8: "proportional to the replication delay at the time of failover" | |
| 22 | Synchronous: the answer is held until a follower has flushed the change; data is lost only if both crash together | Answers before or after | supported | PG-LS 26.2.8, third paragraph; PG-WS `synchronous_commit` entry, value `on` | |
| 23 | Every commit waits at least one round trip; a commit may never complete if the awaited standby has crashed | Answers before or after | supported | PG-LS 26.2.8 ("The minimum wait time is the round-trip time") and its part on planning for high availability | |
| 24 | MySQL semi-synchronous waits for at least one replica to receive and flush, not all, and not for applying | Answers before or after | supported | MY-SS, third paragraph and the bullet "written to its relay log and flushed to disk" | |
| 25 | With no acknowledgement within the limit, the leader returns to asynchronous until a replica catches up | Answers before or after | supported | MY-SS: "the source reverts to asynchronous replication. When at least one semisynchronous replica catches up" | |
| 26 | Timeline picture: five steps in order; asynchronous answers after step 2, synchronous after step 4 | Picture 2 | supported | PG-WS: with no synchronous standby, commit waits for the local flush only; `on` waits for the standby's flush. Steps, labels and alt text agree | |
| 27 | Timeline picture: if the leader dies in the dashed stretch, "the follower does not have the write" | Picture 2: alt text and SVG line "and the follower does not have the write." | supported with a wording fix | The dashed stretch covers steps 3 and 4. A leader that dies after step 4 has a follower that does hold the write, and after step 3 it may. PG-LS says "may not have been replicated" | Alt text: "the follower does not have the write" becomes "the follower may not have the write". SVG: "and the follower does not have the write." becomes "and the follower may not have the write." |
| 28 | Timeline picture: the synchronous client has no answer yet, so nothing it was promised is missing | Picture 2 | supported | Follows from claim 22 | |
| 29 | A synchronous client with no answer is in the "unknown" case; its write may or may not survive | After picture 2 | own inference | Listed as ours. The link to the earlier page is ours. The fact under it is PG-LS 26.2.8: "There is no way to be certain that all standbys have received all outstanding WAL data at time of the crash of the primary" | In the "Our own reasoning" list, replace the bullet with: "Calling a synchronous client with no answer an "unknown" case. That the standby may or may not have the write is the PostgreSQL manual's." |
| 30 | In PostgreSQL only the strictest setting waits until the standby has replayed the change | After picture 2 | supported | PG-WS, `remote_apply`, and its table of modes (only that row marks standby query consistency) | |
| 31 | Replication lag is the delay between a commit on the leader and its appearing on a follower | A follower is a moment behind | supported | PG-LS 26.2.5; MDB Replication ("Replication lag is a delay between...") | |
| 32 | A client writes, reads elsewhere at once, and the value looks lost | A follower is a moment behind | supported | KN after slide 97: "from the client's point of view it looks as if the value it has written has been lost". The notes' example is two equal replicas, not a leader and a follower; the page's use is fair | |
| 33 | Reading from one follower and then a more lagged one shows newer data, then older | A follower is a moment behind | supported | TERRY, page 3 (monotonic reads) and the reporter who reads from a primary and then from a server that "has yet to receive the latest writes". Re-opened by me this round | |
| 34 | Two later pages deal with living with lag | A follower is a moment behind | supported | Both files exist with those titles | |
| 35 | MongoDB heartbeats every two seconds; a member is marked unreachable after ten | Failover step 1 | supported | MDB Elections, "Heartbeats" | |
| 36 | PostgreSQL ships no software to identify a failed primary | Failover step 1 | supported | PG-FO, fifth paragraph | |
| 37 | A MongoDB member becomes primary only with a majority of votes and no visible member with a newer log | Failover step 2 | supported | MDB Elections: "first member to receive the majority of votes"; "highest optime of any visible member" | |
| 38 | Choosing a leader safely is a later step | Failover step 2 | supported | `docs/topic-map.md`, step 20 | |
| 39 | Clients must be sent to the new leader | Failover step 3 | supported | MY-SW: "all Web Clients should be redirected to Replica 1"; PG-FO (IP address migration) | |
| 40 | What the old leader committed and had not sent is not on the new leader; a former MongoDB primary reverts it on rejoining, called a rollback | Failover step 4 | supported | MDB Rollbacks, first paragraph | |
| 41 | Failover picture: leader holds 1 to 7, follower 1 to 5; 6 and 7 answered and not sent; the follower leads and takes new 6 and 7; the old leader's 6 and 7 differ and are undone before it rejoins | Picture 3, alt text, SVG text | supported | Consistent with PG-LS 26.2.8, MDB Rollbacks and JEP section 2 (diverged logs rolled back to the last common point). The caption says illustrative, and the ledger says the positions are made up. Title, description, labels and alt text agree | |
| 42 | Failover picture: the rows are labelled "New leader's log, term 2" and "Old leader's log, term 1" | Picture 3, two SVG labels | supported with a wording fix | KN slide 109: a leader is leader "in term t". Entries 1 to 5 in the new leader's log were written in term 1; the label reads as if the whole log were term 2. In JEP section 4 the term belongs to each entry | "New leader's log, term 2" becomes "New leader's log; 6 and 7 are term 2". "Old leader's log, term 1" becomes "Old leader's log; 6 and 7 are term 1" |
| 43 | The term is a counter that goes up at each election | After picture 3 | supported | KN before slide 109: "an integer that is incremented every time a leader election is started" (said of Raft). JEP section 4: "integers incremented on every election attempt". Missing from the ledger: see Ledger findings | |
| 44 | Several leaders: two can change the same item at once, a conflict | Two other shapes | supported | KN after slide 95; SRE (multimaster replication) | |
| 45 | Keep the later timestamp and discard the other, which Kleppmann's notes label data loss | Two other shapes | supported | KN slide 95: "Note: data loss!" | |
| 46 | Keep both and let the application merge, as Dynamo did for shopping carts in its 2007 paper | Two other shapes | supported | DYN sections 2.3, 4.4 and the opening of section 6 | |
| 47 | One agreed order, roll back the second of two that touch the same row, as MySQL Group Replication does | Two other shapes | supported | MY-GR, paragraphs on total order and certification | |
| 48 | No leader: N replicas; a write goes to all and succeeds at W answers; a read returns at R | Two other shapes | supported | DYN 4.5; CASS ("Write operations are always sent to all replicas"); PBS 2.2 | |
| 49 | If W + R is more than N the two sets share a machine, so the read sees that write or a later one; N = 3, W = R = 2; 2 + 2 = 4 | Two other shapes | supported | KN slide 99; CASS "Picking Consistency Levels"; DYN 4.5. Arithmetic redone | |
| 50 | "Such a set of answers is called a quorum" | Two other shapes | supported with a wording fix | KN after slide 98: a quorum is "a minimum set of nodes that must respond" | "Such a set of answers" becomes "Such a set of replicas" |

### What it costs, Rough numbers

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 51 | At least one round trip is added to every commit | What it costs | supported | PG-LS 26.2.8; MY-SS ("at least the TCP/IP roundtrip time") | |
| 52 | Kafka: below the minimum number of in-sync copies, writes are refused | What it costs | supported with a wording fix | KAFKA, "Availability and Durability Guarantees", item 2: "This setting only takes effect if the producer uses acks=all". The condition is dropped | "below that number, writes are refused." becomes "below that number, writes that ask for every in-sync copy are refused." |
| 53 | The amount lost is whatever the leader had not sent | What it costs | supported | PG-LS introduction: "transactions not yet shipped will be lost" | |
| 54 | Old answers from followers | What it costs | supported | MDB Replication; PG-LS 26.2.5 | |
| 55 | Each MySQL replica executes every change it copies, so copies add room for reads only | What it costs | supported | MY-IMPL second paragraph; `read-replicas.md` carries the working | |
| 56 | A PostgreSQL primary may discard old log before a standby has it; the standby is then rebuilt from a full copy; keeping the log risks filling the disk | What it costs | supported with a wording fix | PG-LS 26.2.5: "If you use streaming replication without file-based continuous archiving, the server might recycle old WAL segments". The condition is dropped. The caution on replication slots supports the disk risk | "A PostgreSQL primary may discard" becomes "Without a log archive, a PostgreSQL primary may discard" |
| 57 | PostgreSQL's manual "recommends" switching leaders regularly as a test | What it costs | supported with a wording fix | PG-FO: regular switching "is useful, since it allows regular downtime on each system for maintenance. This also serves as a test of the failover mechanism". Useful, and a test as a second benefit; not a recommendation to switch as a test | "PostgreSQL's manual recommends switching leaders regularly as a test." becomes "PostgreSQL's manual says switching leaders regularly also tests the failover." |
| 58 | After a failover there is one copy until a new standby is built | What it costs | supported | PG-FO: "only a single server in operation. This is known as a degenerate state" | |
| 59 | Each figure is one vendor's manual or one organisation's report | Rough numbers | supported | True of all five rows | |
| 60 | Lag typically under one second, if the standby can keep up; not a measurement | Rough numbers | supported | PG-LS 26.2.5. The banner reads "Current (19)" | |
| 61 | Synchronous commit adds at least one round trip | Rough numbers | supported | As claim 23 | |
| 62 | Semi-synchronous limit 10 seconds by default (MySQL 8.4); GitHub set 500 ms in 2018 | Rough numbers | supported | MySQL configuration page for semi-synchronous replication: "The default value is 10000 (10 seconds)"; GHHA, dated June 20, 2018: "We have set our timeout at a reasonably low value: 500ms" | |
| 63 | Median time to elect a new primary should not typically exceed 12 seconds, at default settings; shown as version 9.0 | Rough numbers | supported | MDB Replication and Elections, same sentence on both. The pages show "9.0 (Current)" | |
| 64 | Automated failover outage: 10 to 13 seconds in most cases, up to 25; GitHub on MySQL, June 2018 | Rough numbers | supported | GHHA, "The results". The source also gives "up to 20 seconds" for less frequent cases; leaving it out does not mislead | |
| 65 | Loss is about write rate times lag; 500 × 0.2 = 100; inputs illustrative | Rough numbers | own inference | Listed as ours; labelled illustrative on the page. Arithmetic redone. Follows from "proportional to the replication delay" | |
| 66 | In October 2018 GitHub counted 954 writes not copied, on one of its busiest groups of servers | Rough numbers | supported | GH18, "Resolving data inconsistencies" | |
| 67 | "No passage we read gives a vendor-neutral measurement of lag under load, or a failover time for PostgreSQL itself" | Rough numbers | supported with a wording fix | No listed source gives a failover time for PostgreSQL: checked PG-LS, PG-FO, PG-WS, PG-WAL, KN, SRE, JEP, GHHA, GH18, GH12 in full text search. No listed source measures a follower's lag across vendors. But PBS, a listed source, does give figures for how long replicas in leaderless stores stay stale: section 5.6 (read by the researcher) from two companies' latency data by simulation, and section 5.2 from a test cluster. They are not follower lag and are rightly left out, but "lag" unqualified invites the objection | "measurement of lag under load" becomes "measurement of a follower's lag under load" |

### How it fails

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 68 | October 2018: network maintenance cut one link for 43 seconds | How it fails 1 | supported | GH18, summary | |
| 69 | Failover software, itself run by majority vote, promoted replicas on the far side | How it fails 1 | supported | GH18 background ("built on top of Raft for consensus") and the first timeline entry ("were able to establish a quorum") | |
| 70 | The old leaders held a brief period of uncopied writes; the new leaders took their own; each side had writes the other lacked | How it fails 1 | supported | GH18, first timeline entry | |
| 71 | Service was degraded for 24 hours and 11 minutes | How it fails 1 | supported | GH18, first paragraph | |
| 72 | "The heading that the 2018 failover worked as designed" is our own reasoning, not taken from a source | "Our own reasoning" list | not supported | GH18, technical initiative 1, inside the part the ledger says was read: "Orchestrator's actions behaved as configured, despite our application tier being unable to support this topology change". The source says it | Replace the bullet with: "The words "still strands writes" in the first heading of "How it fails". That the failover tool behaved as configured is GitHub's own statement." Add to the Warner row's "Used for": "; the failover tool behaving as configured" |
| 73 | September 2012: a schema change loaded the leader; its health checks failed; the role moved; the new node's cache was cold; the role moved back | How it fails 2 | supported | GH12, "Monday, September 10th". "in-memory cache" for "InnoDB buffer pool" is fair | |
| 74 | Next day the manager's nodes rejected each other's messages and two elections ran without coordination; one elected a node known to be out of date | How it fails 2 | supported | GH12, "Tuesday, September 11th". The source says "most messages" and "two simultaneous master election decisions were attempted" | |
| 75 | It led for seven minutes; identifiers did not match a second data store; 16 private repositories were reachable by the wrong people | How it fails 2 | supported | GH12: elected 8:19 AM, powered off 8:26 AM; "16 of these repositories were private" | |
| 76 | A leader judged dead may be slow, cut off or paused; if it carries on, the copies diverge: split brain | How it fails 3 | supported | KN slide 109 and after; KL (paused process); GHHA | |
| 77 | Quotation: "both systems think they are the primary, which will lead to confusion and ultimately data loss" | How it fails 3 | supported | PG-FO, third paragraph. Exact, short and marked | |
| 78 | One defence is to shut the old leader down by force; Google's book gives a case where two servers each set to shut the other down both fire on a slow network | How it fails 3 | supported | PG-FO (STONITH); SRE, case study 1 | |
| 79 | A fencing token is a number that goes up each time the lock is granted and is sent with every write; storage rejects a lower number | How it fails 3 | supported | KL, "Making the lock safe with fencing". Post dated 8 February 2016 | |
| 80 | "The term does that job for leaders" | How it fails 3 | own inference | Listed as ours. No listed source uses the word fencing for terms (searched every source text). The behaviour is in the sources: KN slide 110 (followers confirm they know no leader with a later term); JEP section 4: "Secondaries also use the term to verify that they're accepting writes from the most recent primary, ignoring messages from older terms". Holds, for systems that carry a term | In the bullet, "his lecture notes and Jepsen's analysis describe terms." becomes "his lecture notes and Jepsen's analysis describe nodes refusing an older term; the name is ours." |
| 81 | MongoDB: two nodes may both believe they are primary for a while; only one can complete majority writes; the other's writes will be rolled back | How it fails 3 | supported | MDB Replication, footnote 1 | |

### Going deeper

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 82 | W + R > N "is true only in normal operation, in the words of" the Bailis paper | Going deeper, point 1 | supported with a wording fix | PBS 2.2: "Under normal operation, Dynamo-style systems guarantee consistency when R+W>N". The paper's words are "under normal operation". "Only" is the page's reading; the paper does not say what breaks otherwise (section 6 names hinted handoff as not modelled) | "It is true only in normal operation, in the words of" becomes "It is promised "under normal operation", in the words of" |
| 83 | Dynamo sends a write to the first N healthy machines; the paper calls this a sloppy quorum | Going deeper, point 1 | supported | DYN 4.6: "it uses a "sloppy quorum"; all read and write operations are performed on the first N healthy nodes from the preference list" | |
| 84 | Those machines "may be stand-ins that a later read does not ask"; repeated in self-check answer 2 | Going deeper, point 1; Check yourself 2 | own inference | Not labelled. DYN 4.6 says reads and writes both use the first N healthy nodes and that a stand-in holds a hinted copy; it does not say a later read can miss it. PBS does not say it. RIAK says only that strict quorum makes the client "more likely to receive the most up-to-date values". CASS and KN do not say it. The reasoning holds: once the failed machine returns, the first N healthy machines are the original ones, and the hinted copy may not have been handed back | Add to the "Our own reasoning" list: "That a later read may not ask the stand-ins that took a write. The Dynamo paper says only that reads and writes use the first N healthy machines." |
| 85 | "A write reported as failed may still be stored. If fewer than W replicas answer, those that took the write keep it. The documentation of Riak ... says so" | Going deeper, point 2 | supported with a wording fix | RIAK, "Note on PW": the note is about the primary-write setting PW, not W: "If PW is set to a non-zero value ... this does not necessarily mean that the write has failed completely. If there are reachable primary vnodes, those vnodes will still write the new data". Neither DYN nor PBS states the general form | Replace the second and third sentences with: "Riak, a Dynamo-style database, documents it for its strict setting: if too few of an item's own replicas answer, those reached still keep the write." |
| 86 | A read can still go backwards: one client reads a new value while a write is in flight; a second, starting later, reads the old one from a different pair | Going deeper, point 3 | supported | KN slides 132 and 133 and the paragraph before them | |
| 87 | Overlap is a setting; in 2012 Cassandra defaulted to N = 3 with W = R = 1; 1 + 1 = 2, not more than 3 | Going deeper, point 4 | supported | PBS 2.2 ("typically set per-operation") and 2.3: "Cassandra defaults to N=3, R=W=1". PBS calls Cassandra and Riak Dynamo-style. Arithmetic redone | |
| 88 | Jepsen explained in 2017 why "longest log" and "latest timestamp" both fail | Going deeper | supported with a wording fix | JEP, dated 2017-02-07, section 2. "longest log" is Jepsen's phrase. "latest timestamp" is not in the analysis (it is in SRE, about a different thing); the quotation marks present it as Jepsen's | "why "longest log" and "latest timestamp" both fail" becomes "why choosing the longest log, or the latest timestamp, fails" |
| 89 | A cut-off leader keeps appending writes nobody acknowledged, and can end with more of them or a later clock time | Going deeper | supported | JEP section 2: "isolated nodes with more attempted ops could win elections"; the example with nodes A, B and C | |
| 90 | MongoDB's newer protocol compares the term first | Going deeper | supported | JEP section 4: optimes are "a tuple of [term, timestamp]" | |
| 91 | "After 2012" GitHub made failover of its main database start only by hand | Going deeper | supported with a wording fix | GH12, "In ops I trust", published September 14, 2012: "we've made changes ... to ensure failover of the 'active' database role will only occur when initiated by a member of our operations team". It was done in 2012 | "After 2012 GitHub made" becomes "After its 2012 outages GitHub made" |
| 92 | By 2018 it ran automatic failover again, and met the October incident | Going deeper | supported | GHHA (June 2018); GH18 | |
| 93 | Google's book: "when the network is bad, a human is no better placed than machines that agree among themselves" | Going deeper | supported with a wording fix | SRE, case study 2: "If the network is so badly affected that a distributed consensus system cannot elect a master, a human is likely not better positioned to do so". The condition is narrower and the claim is hedged | Replace the sentence with: "Google's book argues that when the network is too bad for machines to agree on a leader, a human is likely no better placed." |
| 94 | Ordering two writes without trusting clocks belongs to a later step | Going deeper | supported | `docs/topic-map.md`, step 19 | |

### Check yourself, Read or watch next

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 95 | Answer 1: before, the write may be on no other machine; after, at least a round trip and a stall if the follower is gone | Check yourself 1 | supported | Claims 4, 5, 23 | |
| 96 | Answer 2: 2 + 3 = 5, not more than 5; "Raise W to 3: 3 + 3 = 6" is the smallest change | Check yourself 2 | supported with a wording fix | Arithmetic redone. Raising R to 4 is an equally small change (2 + 4 = 6), so the answer given is not the only one | "Raise W to 3: 3 + 3 = 6." becomes "Raise W to 3, or R to 4: either sum is 6." |
| 97 | Answer 3: replication was asynchronous; the follower was promoted without the writes; they are undone on the old leader before it rejoins | Check yourself 3 | supported | Claims 21, 40 | |
| 98 | Kleppmann's chapter 5 is about nine pages; quorums and why a leader gives order; the videos were not watched | Read next | supported | KN: chapter 5 runs from page 47 to the top of page 56 | |
| 99 | PostgreSQL "Synchronous Replication" and "Failover" are two short sections, read in full; GitHub's 2012 report is 8 minutes with three failover faults; Kafka's section covers the in-sync set against majority voting | Read next | supported | PG-LS 26.2.8 and PG-FO; GH12 header ("8 minutes") and its own summary of three events; KAFKA "Replicated Logs: Quorums, ISRs, and State Machines". See Link findings for the PostgreSQL link | |
| 100 | Kafka's "Replication" section is "roughly 1,800 words" | Read next | not supported | KAFKA: the extracted text from the heading "Replication" to the heading "Replica Management" is about 2,500 words (2,513 by `wc`); about 2,700 with the two paragraphs of "Replica Management" that the log says were read | "(roughly 1,800 words)" becomes "(roughly 2,500 words)" |

### Statements the ledger makes about itself

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 101 | "Arranging failover as four steps" is our own reasoning | "Our own reasoning" list | not supported | GHHA gives three of the four in the page's order: "orchestrator will detect a failure, promote a new primary, and then act to reassign the name/VIP". See the next section, point 2 | Given there |
| 102 | Kleppmann's 2016 post: "Nothing rests on this post alone" | Ledger row | not supported | The description of the fencing token rests on KL alone. See Ledger finding 1 | "Nothing rests on this post alone" becomes "The description of the fencing token rests on this post alone" |
| 103 | The Terry report was read in full for an earlier page and not re-opened | Ledger row | supported with a wording fix | `research/how-consistent/written-sources.md`, row S2. True, but the row does not name the copy in words. See Ledger finding 2 | Given there |
| 104 | "The sums 1 + 1 = 2 for Cassandra's 2012 default" are our own | "Our own reasoning" list | supported with a wording fix | The sum is ours; that the default does not overlap is PBS 2.3. See the next section, point 5 | Given there |

## The "Our own reasoning" list, both directions

The writer asked for this to be checked hardest.

**Listed as ours, but a listed source states it**

1. **"The heading that the 2018 failover worked as designed."** Not ours. GitHub says
   "Orchestrator's actions behaved as configured" (GH18, technical initiative 1). Fix at
   claim 72.
2. **"Arranging failover as four steps."** `not supported` as worded. GHHA gives three of the
   four, in the page's order, in two places. In the passage on virtual addresses, which the
   research log says was read: "orchestrator will detect a failure, promote a new primary, and
   then act to reassign the name/VIP". In the opening: "The time it takes to detect a failure,
   run the failover and advertise the new primary's identity makes up the total outage time".
   The section "Putting the flow together" lists the same sequence. Only the fourth step, the
   old leader, is the page's addition. Replace the bullet with: "Adding a fourth step, the old
   leader, to the three that GitHub's 2018 article gives in order: detect, promote, redirect.
   Each step's content is sourced." Add to the Noach row's "Used for": "; detect, promote and
   redirect as the order of a failover".
3. **"Saying that a term does the job of a fencing token for leaders."** Stands as ours, and
   the bullet is nearly exact. No listed source calls a term a fencing token. The behaviour
   itself is stated by JEP section 4 and KN slide 110. Fix at claim 80.
4. **"The sentence that a synchronous client with no answer is in the "unknown" case."** The
   label is ours; the fact is the PostgreSQL manual's. Fix at claim 29.
5. **"The sums 1 + 1 = 2 for Cassandra's 2012 default."** The sum is ours. That this default
   does not overlap is PBS's own point: section 2.3 lists it under configurations where
   "operators often set R+W ≤ N". Replace the bullet with: "The sum 1 + 1 = 2 for Cassandra's
   2012 default (that this default does not overlap is the Bailis paper's own point), and the
   sums in the second self-check question."
6. The other bullets stand: the short version's wording, the pictures, the loss arithmetic,
   the self-check questions.

**On the page as fact, but nobody's except ours**

7. "which may be stand-ins that a later read does not ask" (claim 84). Add the bullet given
   there.

## What W + R > N does not give: the four statements

| Statement | DYN | PBS (authors' copy) | Documentation cited | Result |
|---|---|---|---|---|
| True only in normal operation; sloppy quorum | 4.6 gives the sloppy quorum and the first N healthy nodes. It does not say a later read can miss the write | 2.2 says "Under normal operation". It does not say "only" and does not describe the failure case | RIAK names sloppy quorum and says strict quorum is "more likely" to return current values | Wording fix (claim 82) and one unlabelled inference (claim 84) |
| A failed write may still be stored | Not stated | Not stated | RIAK says it of PW, the primary-write setting, not of W | Wording fix (claim 85) |
| A read can go backwards | Not stated | Names monotonic reads as a property it gives probabilities for | KN slides 132 and 133 show it | Supported (claim 86) |
| Overlap is a setting; Cassandra's 2012 default | 4.5: R and W are configurable | 2.2 and 2.3, as quoted | CASS: consistency level is per operation | Supported (claim 87) |

## Figures deliberately left out

Confirmed: none slipped in. The page has no percentage, no staleness time and no latency
figure from PBS, and no version count or latency figure from DYN. The only things taken from
PBS are the phrase "normal operation", the term Dynamo-style and Cassandra's 2012 default
configuration; from DYN, the roles of N, R and W, the first N healthy machines, the sloppy
quorum and the shopping cart. I did not check the omitted figures, since they are not on the
page.

## Ledger findings

1. **Kleppmann's 2016 post: "Nothing rests on this post alone."** `not supported`. The
   description of a fencing token (a number that rises each time the lock is granted, sent
   with every write, lower numbers rejected) rests on this post alone; no other listed source
   has it. The sentence came from a research note written before `docs/sources.md` settled
   that a robots preamble with no rule is not a refusal. Replace "Nothing rests on this post
   alone" with "The description of the fencing token rests on this post alone".
2. **Terry row.** It does say the report was not re-opened for this page, as it must. It does
   not name the copy in words: the link goes to the Microsoft Research copy, which is the
   copy the earlier research log records (the technical report of October 2011, all 14 pages,
   not the later magazine version). Source cell: add "Microsoft Research technical report,"
   before "2011". Access cell, replacement: "full text read, in the Microsoft Research copy
   linked, by the researcher of the page on how fresh reads need to be; for this page
   re-opened only by the fact checker (round 1), who read the definition of monotonic reads
   and the reporter example". The claim it supports is verified (claim 33).
3. **Kleppmann's lecture notes row.** "Used for" omits the term. Add: "; the term as a counter
   that goes up at each election". The passage around slides 109 and 110 is already in the
   access cell.
4. **Warner and Noach rows.** Add the "Used for" items given at claims 72 and under point 2
   of the previous section.
5. **Access levels against the research log.** Every row matches `research/replication/`
   (rows S1 to S3, S5, S7 to S19, S22, S23, I1 to I3). No row is at `model memory` or
   `secondary summary`. No talk or video is implied to have been watched; the header says none
   was. The Dynamo and PBS rows name the authors' own copies, as the rule requires; the PBS
   link is written with `http` and redirects to `https` on the same host.
6. **Levels that can be raised on my reading (fact checker, round 1).**
   - Jepsen row: I also read section 4 through its paragraph on stale primaries and terms.
     "the start of section 4" can become "the first half of section 4".
   - Noach row: I also read the opening paragraphs and "Putting the flow together". The words
     "the introduction and conclusion not read" can become "the conclusion not read".
   - Other rows: I read the cited passages and nothing that changes a level.
7. **Sources marked `could not access`.** aphyr.com, the publisher's copy of PBS, the 1994
   session guarantees paper and the two paid books support no claim on the page. The closing
   paragraph names the first, the third and Kleppmann's book. It does not mention the
   publisher's copy of PBS or Petrov's book; neither needs a mention, since the ledger names
   the copy read and the second book is used nowhere.
8. **Jepsen's funding.** The analysis says it was funded by MongoDB. The page does not say so.
   Not required; one clause in the ledger row would be more candid: "(funded by MongoDB)".

## Link findings

All external links returned 200 and lead to what the page says. All four internal links and
the three image paths resolve.

1. The three `github.blog` links redirect to `blog.github.com`, which serves the same posts.
   No change needed.
2. "PostgreSQL manual, "Synchronous Replication" and "Failover"" links only to the Failover
   section. Synchronous Replication is section 26.2.8 of the Log-Shipping page, linked in the
   ledger. Either add that link or say "(the first is in the Log-Shipping page linked under
   Sources)".
3. "current" and "latest" addresses (PostgreSQL, Cassandra, Riak, MongoDB) will drift. The
   ledger records the versions served, which is enough.

## Honesty rules

- One quotation, short, marked and exact (claim 77). Other quoted words are single phrases.
- No figure or picture copied; the three pictures are the project's own.
- No invented number. Every number carries its source, date and condition; the two
  illustrative inputs are labelled.
- Both incidents are first-party reports.

## What I could not check, and why

- Diagrams and figures inside the sources (they do not survive text extraction).
- Whether the PDFs' two-column text was read in the right order in every place; the passages
  quoted above come from unbroken lines.
- The lecture videos, and any talk. Nothing on the page depends on one.
- aphyr.com (robots file refuses AI clients) and vldb.org (403 on its robots file). Nothing on
  the page depends on either.
- The reading times and word counts other than Kafka's, beyond what the pages state.

## Fixes that matter most

1. Correct the "Our own reasoning" list: the 2018 heading (claim 72) and the failover steps
   (point 2 of that section) are stated by GitHub; add the unlabelled inference about
   stand-ins (claim 84).
2. Replace "Nothing rests on this post alone" in the ledger (Ledger finding 1).
3. Timeline picture and its alt text: "does not have" becomes "may not have" (claim 27).
4. Riak's note is about PW, not W (claim 85); PBS says "under normal operation", not "only"
   (claim 82).
5. Kafka word count (claim 100).
