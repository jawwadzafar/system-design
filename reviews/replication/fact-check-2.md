# Fact check 2: `replication`

Page: `content/blocks/replication.md`, with the two changed pictures in
`content/assets/replication/`. Checked 2026-12-24 by a different checker from round 1.

**Verdict: FAIL**

Two claims are `not supported`, and one labelled inference does not hold as worded.

1. The sentence that carries the new explanation of what stops an old leader is credited to
   the wrong system. The passage in Jepsen's analysis begins "In Raft". It describes Raft, not
   MongoDB's newer protocol, and the next sentences say that the MongoDB builds under test did
   not do the check (claim 11).
2. One new bullet in "Our own reasoning" claims as ours a point that two listed sources state
   (claim 25). This is the same kind of fault round 1 failed the page on.
3. "Neither check reaches the clients still talking to the old leader" contradicts the bullet
   before it for writes (claim 16).

Each has a replacement below that is no longer than the text it replaces. All round 1
findings are resolved as worded.

## Scope

Round 2 checks only what `reviews/replication/changes-after-round-1.diff` changed: the new
and reworded text, both changed pictures, the ledger and the "Our own reasoning" list.
Unchanged text was not re-checked.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 36 |
| supported with a wording fix | 5 |
| not supported | 2 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 3 |
| own inference (labelled, does not hold as worded) | 1 |
| own inference (not labelled) | 0 |
| Total | 47 |

## How the check was done

Each source was downloaded again with a plain command-line client and read as extracted text
(`w3m` for pages, `pdftotext` for PDFs). No summarising tool was used. The robots file of
every host was read first. `jepsen.io` disallows only `/llm/`, for everyone; the analysis is
outside that path. `martin.kleppmann.com` serves a commented preamble with no rule and no
signal value, which `docs/sources.md` says is not a refusal. `www.cl.cam.ac.uk`,
`www.allthingsdistributed.com` and `www.bailis.org` do not disallow the paths read. No host
refused; every request returned 200 on the first try. Pictures inside the sources were not
seen. No video was opened.

Source names: PG-LS, PG-FO (PostgreSQL Log-Shipping and Failover), MY-FMT (MySQL pages on
replication formats), MDB (MongoDB Replication page, footnote 1), MDB-WC (Write Concern), KAFKA,
KN (Kleppmann's lecture notes, the copy on the University of Cambridge site), DYN (Dynamo
paper), CASS, RIAK, PBS, JEP (Jepsen, MongoDB 3.4.0-rc3, dated 2017-02-07), SRE, KL
(Kleppmann's 2016 post), GH18 (Warner), GH12 (Newland), GHHA (Noach).

## Claims

### (a) Round 1 findings

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The 2018 heading: only "still strands writes" is ours; that the tool behaved as configured is GitHub's | "Our own reasoning"; Warner row | supported | GH18, technical initiative 1: "Orchestrator's actions behaved as configured, despite our application tier being unable to support this topology change". Resolves round 1 claim 72 | |
| 2 | Only the fourth failover step is ours; GitHub's 2018 article gives detect, promote, redirect in order | "Our own reasoning"; Noach row | supported | GHHA: "orchestrator will detect a failure, promote a new primary, and then act to reassign the name/VIP"; opening: "The time it takes to detect a failure, run the failover and advertise the new primary's identity". Resolves round 1 claim 101 | |
| 3 | "The description of the fencing token rests on this post alone" | Ledger, Kleppmann 2016 row | supported | True: no other listed source describes a fencing token. Resolves round 1 claim 102 | |
| 4 | Timeline picture: "the follower may not have the write" | Alt text; SVG visible line; SVG description ("may be on no other machine") | supported | PG-LS 26.2.8: transactions "may not have been replicated". All three places agree. Resolves round 1 claim 27. One leftover that no reader sees: the SVG comment still says "the follower has nothing" | |
| 5 | A later read may not ask the stand-ins that took a write | Going deeper; now in "Our own reasoning" | own inference | Labelled. DYN 4.6 says only that reads and writes use the first N healthy nodes. The reasoning holds. Resolves round 1 claim 84. The self-check answer no longer repeats it | |
| 6 | Kafka's "Replication" section is roughly 2,500 words | Read next | supported | KAFKA: 2,515 words by `wc` from the heading "Replication" to "Replica Management". Resolves round 1 claim 100 | |
| 7 | The 16 round 1 wording fixes and the ledger and link findings | Throughout | supported | Each is in the diff as round 1 worded it: claims 2, 27, 29, 42, 50, 52, 56, 57, 67, 80, 82, 85, 88, 91, 93, 96, 103, 104; ledger findings 2, 3, 4, 6, 8; link finding 2. Those whose new wording is itself a claim are checked below | |

### (b) What stops an old leader

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 8 | PostgreSQL's manual leaves shutting the old leader down to you: you need a way to tell the old primary it no longer leads | How it fails 3 | supported | PG-FO: "you must have a mechanism for informing the old primary that it is no longer the primary. This is sometimes known as STONITH" | |
| 9 | Google's case: the pair ends with both active, or both down | How it fails 3 | supported | SRE, case study 1: "both nodes are expected to be active for the same resource, or where both are down because both issued and received STONITH commands" | |
| 10 | The other defence makes the old leader's messages fail "without its help", by checking the term | How it fails 3 | supported with a wording fix | The second bullet is a check the leader itself runs, and JEP's passage also gives the primary a check of its own ("primaries check the current term with every message"). "Without its help" is contradicted two lines later | "The other defence makes the old leader's messages fail without its help, by checking the term." becomes "The other defence makes the old leader's messages fail, by checking the term." |
| 11 | "Jepsen ... describes MongoDB's newer protocol in a 2017 analysis. A secondary uses the term to confirm that the writes it accepts come from the most recent primary, and ignores messages from older terms" | How it fails 3, first bullet; Jepsen row "Used for" | not supported | JEP section 4, after the second test result: "In Raft, primaries check the current term with every message: if the term changes, they know that a newer leader has come to power. Secondaries also use the term to verify that they're accepting writes from the most recent primary, ignoring messages from older terms. However, in 3.4.0-rc3, MongoDB could acknowledge writes from prior terms". Next paragraph: "3.4.0-rc4 also lost acknowledged writes, because secondaries didn't check to see whether they were replicating from a newer node. They ignored terms and simply compared timestamps." Then: "This bug was fixed in 3.2.12, 3.4.0". The sentence is about Raft. Of MongoDB the analysis says v1 "adopts many features from the Raft consensus algorithm", that "v1 is not Raft", and that the builds tested skipped this check. The page names the wrong system and leaves out the finding. The version analysed is 3.4.0-rc3 (also rc4); the page gives only the year, which is fine, and the ledger row gives the version | Replace the bullet (48 words for 48): "- **A follower checks what it is sent.** Jepsen, which tests databases, says this of Raft, an agreement protocol that MongoDB's newer one borrows from: a secondary accepts writes only from the most recent primary and ignores older terms. Its 2017 analysis found MongoDB builds skipping it, since fixed." In the Jepsen row's "Used for": "secondaries ignoring messages from older terms" becomes "in Raft, secondaries ignoring older terms; MongoDB builds that did not" |
| 12 | Jepsen tests databases against their claims; the analysis is from 2017 | How it fails 3 | supported | JEP header: 2017-02-07. The gloss is unchanged from round 1, only moved | |
| 13 | In the protocol in Kleppmann's lecture notes, a leader checks before each decision that a quorum of followers knows of no leader with a later term | How it fails 3, second bullet | supported | KN slide 110: "For every decision (message to deliver), the leader must first get acknowledgements from a quorum." Text after it: "every time a leader wants to decide on the next message to deliver, it must again request confirmation from a quorum of nodes"; "the followers acknowledge that they do not know of any leader with a later term than t". The algorithm: section 6.1 describes leader election in consensus algorithms in general ("Multi-Paxos, Raft, etc.") and says "we will concentrate on the approach taken by Raft". The notes say "a quorum of nodes"; "of followers" matches the slide's drawing. The copy is on the site of the University of Cambridge, the author's employer when the course ran | None needed. If the writer adopts the fix at claim 11, both bullets are about Raft, and "In the protocol in Kleppmann's lecture notes" could say so |
| 14 | Kleppmann's 2016 post: a number that goes up each time the lock is granted is sent with every write; storage rejects a lower number; he calls it a fencing token | How it fails 3 | supported | KL, "Making the lock safe with fencing": "a fencing token is simply a number that increases ... every time a client acquires the lock"; "include a fencing token with every write request"; the server "rejects the request with token 33" | |
| 15 | The post "has the same check for a lock" | How it fails 3 | own inference | Labelled ("that the lock's check is the same check"). Holds: both refuse a message carrying a lower number than one already seen | See claim 44 for the bullet's wording |
| 16 | "Neither check reaches the clients still talking to the old leader" | How it fails 3 | own inference | Labelled, but it does not hold as worded, and it is in tension with the bullet before it. In KN's protocol the leader asks before each decision, and the notes conclude: "the old leaders will no longer be able to decide on any further messages to deliver". So the leader's check does reach a client's write to the old leader: that write is never decided. What neither check covers is narrower: anything the old leader answers without asking, such as a read from its own copy or a write acknowledged without a majority. That is exactly what MDB footnote 1 then describes, so the narrower sentence also leads into the next one | "Neither check reaches the clients still talking to the old leader." becomes "Neither check covers what an old leader answers alone." In "Our own reasoning": "Saying that neither term check reaches an old leader's own clients." becomes "That neither term check covers what an old leader answers alone." |
| 17 | MongoDB's manual: two nodes may both believe they are primary for a while; a former primary that has not noticed still serves its clients; their reads may be stale | How it fails 3 | supported | MDB footnote 1: "two nodes in a replica set may transiently believe that they are the primary"; "a former primary that has not yet recognized its demotion"; "clients that connect to the former primary may observe stale data despite having requested read preference primary" | |
| 18 | Only the real primary can complete a majority write, and the other's writes will be rolled back | How it fails 3 | supported | MDB footnote 1: "at most, one of them will be able to complete writes with { w: "majority" } write concern"; "new writes to the former primary will eventually roll back" | |

### (c) The unanswered synchronous write, the read from R copies, the quorum

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 19 | The synchronous client with no answer cannot tell: the follower may or may not have flushed the change before the leader died, so the write may or may not survive | After picture 2 | supported | PG-LS 26.2.8: "There is no way to be certain that all standbys have received all outstanding WAL data at time of the crash of the primary. Some transactions may not show as committed on the standby" | |
| 20 | The networks step called this outcome "unknown"; that step says a call can end in "unknown" | After picture 2; Before you read | own inference | Labelled ("Calling a synchronous client with no answer an "unknown" case"). `unreliable-networks.md` uses the word for a call with no reply. Holds | |
| 21 | A quorum is such a set of replicas: the W that must answer a write are the write quorum, the R that must answer a read the read quorum | Two other shapes | supported | KN after slide 98: "the set of replicas {B, C} that responded to the write request is a write quorum, and the set {A, B} that responded to the read is a read quorum. In general, a quorum is a minimum set of nodes that must respond to some request for it to be successful"; slide 99 | |
| 22 | Stored values carry a version, so that answers can be compared | Two other shapes | supported | KN after slide 98: "Using the timestamps, the client can tell which response is the more recent one". DYN 4.5: on a read the coordinator gathers the versions the replicas return. See claim 25 | |
| 23 | In Cassandra the version is a timestamp and the later one wins | Two other shapes | supported | CASS: "every mutation is timestamped (including deletes) and then the latest version of data is the "winning" value"; "Updates resolve according to the conflict resolution rule of last write wins". The page read says this of resolving updates; it does not walk through a read | |
| 24 | Dynamo returns every version that is not an ancestor of another | Two other shapes | supported | DYN 4.5: "If the coordinator ends up gathering multiple versions of the data, it returns all the versions it deems to be causally unrelated"; 4.4: "the first is an ancestor of the second and can be forgotten" | |
| 25 | "Putting the versions in Cassandra and Dynamo forward as how answers are compared. Each source describes its own versions" is our own reasoning, not taken from a source | "Our own reasoning" | not supported | Two listed sources state it, in parts the ledger says were read. KN (chapter 5): a client compares the timestamps of two read answers and returns the newer. DYN 4.5 describes the comparison on the read path itself. Only the use of Cassandra's rule on read answers goes beyond the Cassandra page read | Replace the bullet (19 words for 19): "Applying Cassandra's timestamp rule to read answers. That reads compare versions is in Kleppmann's notes and the Dynamo paper." Add to the Kleppmann notes row's "Used for": "; timestamps telling which read answer is newer" |

### (d) Other new statements, the pictures, the self-check

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 26 | "Often one machine, the leader"; "In a widely used arrangement" | Short version; In plain words | supported | KN after slide 103: "many database systems designate one replica as leader"; "widely used" | |
| 27 | MySQL's manual: a statement whose result can vary, such as a `DELETE` with a `LIMIT` and no `ORDER BY`, is hard to replicate | The leader's log | supported | MY-FMT: "nondeterministic behavior is difficult to replicate when using statement-based replication"; "DELETE and UPDATE statements that use a LIMIT clause without an ORDER BY are nondeterministic" | |
| 28 | "So its default is to copy the changed rows, not the statement" | The leader's log | supported with a wording fix | MY-FMT: "Row-based logging is the default method". The manual gives no reason for the default. "So" states a cause the source does not give | "So its default is" becomes "Its default is" |
| 29 | Semi-synchronous does not wait until any replica has "replayed" the change | Answers before or after | supported | Same fact as round 1 claim 24; "replayed" matches the page's own word for step 5 | |
| 30 | MongoDB can wait for a majority of its members to have the change, and calls that a majority write | Answers before or after | supported | MDB-WC, `"majority"`: "Requests acknowledgment that the calculated majority of data-bearing voting members have durably written the change to their local oplog". The manual's own words are `{ w: "majority" }` writes and "majority" write operations | |
| 31 | PostgreSQL's manual mentions moving an IP address | Failover step 3 | supported | PG-FO: "operating system facilities required for successful failover, such as IP address migration" | |
| 32 | GitHub described in 2018 a proxy that is told which machine leads | Failover step 3 | supported | GHHA, dated June 20, 2018: "a change in Consul to a primary's identity is observed by each GLB/HAProxy box, which then reconfigures itself, sets the new primary as the single entity in a cluster's backend pool" | |
| 33 | Failover picture: the new leader's 6 and 7 are written in term 2, the old leader's in term 1 | Alt text; two SVG labels | supported | KN slide 109 (a leader leads in a term; a new one is elected in term t + 1); JEP section 4 (the term belongs to each entry's optime). Labels and alt text agree. The SVG description, "under a higher term number", is consistent | |
| 34 | "There are three ways out" of a conflict | Two other shapes | supported with a wording fix | No source read says there are three. The old wording, "Our sources show three ways out", did not claim the list was complete | "There are three ways out." becomes "Here are three ways out." |
| 35 | Kafka: the in-sync copies are those caught up with the leader; below the minimum, writes that ask for every in-sync copy are refused | What it costs | supported | KAFKA: "a set of in-sync replicas (ISR) that are caught-up to the leader"; "the partition will only accept writes if the size of the ISR is above a certain minimum ... This setting only takes effect if the producer uses acks=all" | |
| 36 | Without a log archive, a PostgreSQL primary may discard old log before a standby has received it | What it costs | supported | PG-LS 26.2.5: "If you use streaming replication without file-based continuous archiving, the server might recycle old WAL segments before the standby has received them" | |
| 37 | PostgreSQL's manual says switching leaders regularly also tests the failover | What it costs | supported | PG-FO: "This also serves as a test of the failover mechanism" | |
| 38 | No passage read gives a vendor-neutral measurement of "a follower's lag" under load | Rough numbers | supported | Round 1's wording, adopted. The two rows cut from the table (the round trip, GitHub's 500 ms) leave nothing behind: neither figure is on the page, and the ledger no longer lists the 500 ms | |
| 39 | 2012: the application used identifiers issued by MySQL to find data in a second store; those issued in that window did not line up; as a result 16 private repositories were reachable by the wrong people | How it fails 2 | supported | GH12: "the id MySQL generated for a record is used to query data in Redis, the cross-data-store foreign key relationships became out of sync for records created during this window. Consequentially ... 16 of these repositories were private, and ... were accessible to people outside of the repository's list of collaborators" | |
| 40 | W + R > N is promised "under normal operation" | Going deeper | supported | PBS 2.2: "Under normal operation, Dynamo-style systems guarantee consistency when R+W>N". Short, exact, marked | |
| 41 | Riak documents, for its strict setting, that if too few of an item's own replicas answer, those reached still keep the write | Going deeper | supported | RIAK, note on PW: "this does not necessarily mean that the write has failed completely. If there are reachable primary vnodes, those vnodes will still write the new data" | |
| 42 | Jepsen's analysis explains why choosing the longest log, or the latest timestamp, fails | Going deeper | supported | JEP section 2: "Picking the longer log would throw away those successful operations"; on optimes pinned to the clock: "we have no guarantee that the chronologically most recent primary is actually authoritative" | |
| 43 | After its 2012 outages GitHub made failover start only by hand; by 2018 it ran automatic failover; Google's book: when the network is too bad for machines to agree on a leader, a human is likely no better placed | Going deeper | supported | GH12: failover "will only occur when initiated by a member of our operations team". GHHA. SRE: "a human is likely not better positioned to do so" | |
| 44 | "Saying that a term does the job of a fencing token for leaders ... the name is ours" | "Our own reasoning" | supported with a wording fix | The sentence this describes was cut. The page no longer says a term does a fencing token's job and gives the name to nothing but the lock's number. Half the bullet describes text that is gone | Replace the bullet with: "Saying that the lock's check in Kleppmann's post is the same check as the term's. His post is about locks; his lecture notes and Jepsen's analysis describe nodes refusing an older term." |
| 45 | Self-check 2: "Raise W to 3, or R to 4: either sum is 6" | Check yourself 2 | supported | Redone: 3 + 3 = 6 and 2 + 4 = 6; both are more than 5 | |
| 46 | Read next: two PostgreSQL links, "the first" to the page that holds Synchronous Replication, "the second" to Failover | Read next | supported | Both return 200. Synchronous Replication is section 26.2.8 of the first | |
| 47 | Jepsen row: "the fact checker (round 1) read on through the first half of section 4" | Ledger | supported with a wording fix | The passage quoted sits near the end of section 4, after its second test result, not in the first half. Round 1's own description was "through its paragraph on stale primaries and terms". I read all of section 4 this round | "read on through the first half of section 4" becomes "and the fact checker of round 2 read the rest of section 4" |

## Is "the leader asks before each decision" in tension with "Neither check reaches the clients"?

Yes, for writes. The fresh reader was right. If a leader asks a quorum before every decision,
then a client still talking to the old leader gets no write decided. Kleppmann's notes draw
that conclusion in the sentence quoted at claim 16. The check reaches that client in the only
way that matters: its write fails.

What is true, and what the MongoDB sentences after it need, is narrower. A term check stops
only messages that pass through it. A leader that answers something by itself, without asking
anyone, is not checked. In MongoDB that is a read answered from the old primary's own copy and
a write acknowledged without a majority. The replacement at claim 16 says that in nine words.

## The "Our own reasoning" list, both directions

**Listed as ours, but a listed source states it**

1. The bullet on versions (claim 25). `not supported`. Fix given there.

**Listed as ours, and no longer on the page**

2. "a term does the job of a fencing token for leaders ... the name is ours" (claim 44). Fix
   given there.

**Listed as ours, but it does not hold as worded**

3. "neither term check reaches an old leader's own clients" (claim 16). Fix given there.

**On the page as fact, but nobody's except ours**

4. "So its default" (claim 28) and "There are three ways out" (claim 34). Each is one word
   too strong. Fixes given there. Nothing else new in the diff is an unlabelled inference.

**Stand as written:** the 2018 heading, the fourth failover step, the stand-ins, the
"unknown" case, the sum for Cassandra's 2012 default, the pictures, the short version, the
loss arithmetic and the self-check questions.

## Ledger findings

1. **Jepsen row, "Used for".** "secondaries ignoring messages from older terms" credits to
   the analysis, read with the page, a statement about MongoDB. The analysis says it of Raft.
   Fix at claim 11. The row is otherwise honest about a passage that is not in the research
   notes: it says who first read it, and it says MongoDB funded the work. Fix the extent at
   claim 47.
2. **Kleppmann notes row.** The new items, "the read and write quorum" and "the leader
   checking with a quorum for a later term", are both in passages the access cell names
   (chapter 5; slides 109 to 110). Add the item at claim 25.
3. **MongoDB row.** The access cell now names "the opening of the Write Concern page", which
   matches the research log (row S16). The source cell names and links three pages, not four.
   Add to the source cell: ", [Write Concern](https://www.mongodb.com/docs/manual/reference/write-concern/)".
4. **Cut sources and uses.** None is still listed. Checked: "the log sent as a stream"
   (gone from the PostgreSQL row), "The 500 ms limit" (gone from the Noach row), "moving
   clients" (now "moving an IP address"). Uses kept in a row are still on the page: the round
   trip, the paused holder, the term Dynamo-style, clients redirected to the new leader. The
   one stale entry is the bullet at claim 44.
5. **Kleppmann 2016 row.** Honest as now worded (claim 3).
6. **Access levels.** No row is at `model memory` or `secondary summary`. No talk or video is
   implied to have been watched. The Dynamo and PBS rows name the authors' own copies.
7. **Level that can be raised on my reading (fact checker, round 2).** Jepsen: all of
   section 4. Nothing else changes a level.

## Link findings

Every link opened this round returned 200 and leads to what the page says: the Jepsen
analysis, the lecture notes, the 2016 post, the MongoDB Replication and Write Concern pages,
both PostgreSQL pages, the three GitHub posts (which redirect to `blog.github.com`, the same
posts), the MySQL formats pages, the Cassandra, Kafka, Riak and SRE pages, and the Dynamo and
PBS papers. Links in unchanged rows that support no changed text were not re-opened.

## Honesty rules

- No copied text beyond two short marked quotations, both exact.
- No new number. The two rows cut from "Rough numbers" removed figures; none was added.
- Both incidents remain first-party reports.

## What I could not check, and why

- Diagrams inside the sources, including the drawing on slide 110 of the lecture notes; the
  slide's text and the paragraph under it were read.
- Whether current MongoDB secondaries do check the term. The 2017 analysis says the fault was
  fixed in 3.2.12 and 3.4.0; no listed source describes today's behaviour in its own words.
  The replacement at claim 11 claims no more than the analysis says.
- The reading time of 14 minutes and the page's word count.
- Unchanged text, by instruction.

## Fixes that matter most

1. Claim 11: the Jepsen passage is about Raft. Replace the first bullet and correct the
   Jepsen row.
2. Claim 16: replace "Neither check reaches the clients still talking to the old leader." with
   "Neither check covers what an old leader answers alone.", and its bullet.
3. Claim 25: replace the "Our own reasoning" bullet on versions.
4. Claim 44: replace the bullet that still describes the cut fencing sentence.
5. Small: drop "without its help" (claim 10), "So" (claim 28), "There are" (claim 34); correct
   the extent read in the Jepsen row (claim 47).
