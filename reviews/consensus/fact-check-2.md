# Fact check, round 2: `consensus` (step 37)

**Verdict: PASS**

No claim is `not supported` and none is `could not verify`. The new opening
example and its picture are our own in setting and shape. The new SQL does
what the page says. Every sum is right. Round 1's fixes 1 to 8, 10 to 13
and 15 and both notes are applied as worded; nothing of fixes 9 and 14 is
left in a wrong state. Five wording fixes are listed; none blocks the pass.
None adds a word to the page and none touches the short answer.

Date of check: 25 December 2026. A fresh checker. Scope: what
`reviews/consensus/changes-after-round-1.diff` changed, the ledger, and the
"Our own reasoning" list. Unchanged text was not re-checked.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 25 |
| supported with a wording fix | 5 |
| not supported | 0 |
| could not verify | 0 |
| own inference, labelled or plainly ours, reasoning holds | 25 |
| **Total** | **55** |

## The diff

The diff covers three files: the page and two pictures
(`a-pair-cannot-tell-three-can.svg`, `off-the-request-path.svg`). The third
picture, `when-do-you-need-consensus.svg`, is not in it. Every added line of
the diff is present in the working page and pictures, and no removed line
survives. The two folders the diff names as its before and after copies are
not in the repository, so the comparison was made against the working files.
The diff is of this page and only its files.

## How the sources were read

Each source below was downloaded again in this session with one plain
request under the command-line client's default name, with no automatic
redirects, and read as text (pages through a text browser, PDFs through a
text extractor). No summarising tool and no web search was used. Pictures
in the sources did not survive extraction and were not seen.

Robots files were read first for every host. None refuses AI clients or the
paths used: `sre.google`, `jepsen.io` (disallows one folder, not opened),
`community.monzo.com` (whole-site refusals name five unrelated crawlers;
account and administrative paths only for the rest), `www.elastic.co`,
`etcd.io`, `zookeeper.apache.org`, `research.google`,
`developer.hashicorp.com`, `stripe.com`, `www.infoq.com` (whole-site
refusals name two unrelated crawlers), `www.mongodb.com`, `cse.buffalo.edu`,
and `fly.io` (a content signal saying yes to AI use). Both Patroni addresses
only redirect to the project's own pages host, which has no robots file (a
not-found answer); that was read before the redirect was followed. The
Stripe report redirects within its own host. The Chubby publication page now
links its PDF on Google's storage host, which has no robots file (a
not-found answer); checked before the PDF was fetched. The Raft paper was
read from the Raft project's own pages host, which has no robots file. The
sources the notes record as refused or not served were not opened.

Opened this round: the SRE chapter, Jepsen on etcd 3.4.3 and on Redis-Raft,
both Patroni pages, Monzo's post, Elastic's report, four etcd pages (design
of runtime reconfiguration, runtime reconfiguration, disaster recovery,
performance), ZooKeeper's administrator's guide, the Chubby paper, the Raft
paper (extended version), Consul's reference architecture, Fly.io's post,
Stripe's report, the Kafka talk transcript, MongoDB's elections page and the
Buffalo report.

## Claims

Verdicts: S = supported; W = supported with a wording fix; O = own
inference, reasoning holds. Fixes are in the next section.

| # | Claim (short) | Where | Verdict | Source and passage, or reasoning |
|---|---|---|---|---|
| 1 | Link cut, both want the van, both take on silence: two holders | In plain words | O | Each hears nothing and each takes. Holds. Listed as ours |
| 2 | Wait on silence: one crash blocks the van | In plain words | O | If the peer has crashed, the survivor hears the same silence and waits for good. Holds |
| 3 | A pair has no rule safe both ways | In plain words | O | Silence is all either one has; the only two rules on silence are claims 1 and 2. Holds |
| 4 | Group of three: a cut leaves two on one side, only that side answers; the planner that reaches it takes the van, the other, whichever it is, waits | In plain words | O | Majority of 3 is 2. Walked for both sides: North with members 1 and 2 takes and South waits; swapped, South takes and North waits. If both planners reach the majority side, the group still gives one answer. One holder at most in every case |
| 5 | One depot misses "the 60 collections it promised" | In plain words | W | A made-up figure in our example, not marked as made up, and it feeds no sum |
| 6 | Picture 1 numbers: van 12; members 1, 2, 3; "2 of 3: a majority"; "1 of 3: too few" | Picture 1 | O | Right, and the same as the text |
| 7 | Picture 1 alt text and caption match the drawing | Picture 1 | O | Every line of the drawing is in the alt text, in order, including the swap and "one holder at most". Caption "Our own example and drawing" |
| 8 | Picture 1 title: a pair cannot tell a dead peer from a cut link; "a group of three can" | Picture 1, title element | W | Three cannot tell them apart either: the planner on the side of one still does not know. Three make telling unnecessary. The page text says it correctly ("Three can do what two cannot") |
| 9 | The example and drawing are our own | Caption, reasoning list | O | See "The opening example against the sources" below. Ours in setting and in shape |
| 10 | Google's 2016 book finds a pair of servers cannot choose a leader correctly by heartbeats | In plain words | S | SRE ch. 23, first case study, closing sentences: leader election by timeouts; "cannot be solved correctly by using heartbeats" |
| 11 | The book lists leader choice, group membership and locks; the summary after it is ours | In plain words | S | Paragraph after the third case study. "Our summary" is labelled |
| 12 | Short answer lead: two machines acting on different answers to one question | Short answer | O | Same condition as "two answers at once" elsewhere, said more plainly. See "Agreement across the page" |
| 13 | A coordination service: a small store such as ZooKeeper, etcd or Consul | In plain words | S | Reworded only; round 1 claim 6. Those two pages were not reopened this round |
| 14 | Fly.io, 2022: stopped routing by load and health from Consul; stale hints were enough | First question | S | Post, "We Don't Want Raft": load is gossiped; the proxy no longer uses Consul's health picture; routing can stand stale information. Fix 6 applied |
| 15 | SQL, one claimer: the row changes only while nobody has the van | Second question | O | With `held_by` empty the update changes one row and North holds van 12. With it set, no row matches |
| 16 | SQL, two at once: the database runs one first, the other matches no row and knows it lost | Second question | O | On one primary the second update waits for the first, checks its condition again and changes no row; the count of rows changed tells the loser. Under a stricter isolation setting the second gets an error instead: it still does not win |
| 17 | SQL, a holder that dies holding the claim | Second question | O | The row keeps its name and nobody else can take the van. The page claims nothing else: it shows no release, and the next paragraph gives the rule for a holder that may be replaced. Not a fault; see the note under "Smaller points" |
| 18 | By the step on locks: another may take a role only once the holder's time limit has run out; each grant carries a rising number so late writes can be refused | Second question | S | Published `distributed-locks`: each grant has a time limit after which it may go to another; grants are numbered and the resource refuses a lower number. "Can be refused" is right: that page shows refusal starts once the new holder has written |
| 19 | A row cannot settle which copy is primary: the copies are the database | Otherwise | O | Ours; holds |
| 20 | MongoDB: members with a vote elect the primary by majority; a primary that reaches only a minority steps down | Otherwise | S | Replica Set Elections, "Network Partition" and the election steps |
| 21 | "Our test: its documentation describes such an election" | Otherwise | O | Labelled, and listed as ours. A fair test a reader can apply; it agrees with the branch it serves |
| 22 | Patroni manages failover for PostgreSQL and keeps a leader key, which the primary must keep renewing, in a coordination service of three or five members | Otherwise | S | Introduction, the paragraph on cluster size: "automatic failover"; the store "has to run with 3 or 5 nodes". Failsafe page, "The problem": a node runs as primary only if it can update the leader lock, which expires. The page read says "leader lock"; "leader key" is the page's own term |
| 23 | etcd sends each change, through a watch | Otherwise | S | Jepsen, etcd 3.4.3, abstract: "watches deliver every change to a key in order". Its discussion adds that this held in its tests of single keys |
| 24 | Three of six criteria in a 2016 University at Buffalo report; a broken one is grounds for a closer look, not a ban | Otherwise | S | Report 3.3: six criteria; breaking one "does not automatically disqualify" |
| 25 | Table, second row adds: only as sound as that database's choice of primary | Table | O | Same words as the text under the second question. Ours, listed |
| 26 | Table, fourth row adds the size rule | Table | O | Word for word the rule in "Rough numbers" and in self-check 3 |
| 27 | Decision picture, alt text, caption | Picture 3 | O | Picture and alt text unchanged; caption now "Our rule; no source states it as a whole". The standing rule is still in the picture and the alt text |
| 28 | etcd: a forced write to disk, "one finished before the reply" | What it costs | S | Performance page: the least time to finish a request is the round trip plus the time the forced write takes |
| 29 | Ours, from the step on locks: no leader can then renew, and one that cannot renew stops before its time limit ends | What it costs | W | Labelled ours and listed. "No leader can renew" holds: a renewal is a write. "Stops" is a rule, not a fact: `distributed-locks` shows a stalled holder does not stop, and says only that a leader "that is not stalled" stops early |
| 30 | Patroni by default makes the primary read-only once it cannot renew its key; it cannot tell a broken network from a dead store | What it costs | S | Failsafe page: on a failed update the database is demoted and started read-only; the two causes cannot be told apart from one node |
| 31 | etcd: one at a time; remove a failed member before adding its replacement | What it costs | S | Runtime reconfiguration, "Replace a failed machine". Fix 7 applied |
| 32 | etcd will not force-remove dead members; a majority lost for good means a new group from a snapshot | What it costs | S | Design of runtime reconfiguration, "Permanent loss of quorum requires new cluster": the project chose not to support it. Disaster recovery, opening: snapshot and restore. The new placement says no more than the source, and less than before (the reason is dropped) |
| 33 | Table of sums: 3 gives 2 and 1 spare; 5 gives 3 and 2 spare; again as (n − 1) ÷ 2 | Rough numbers | O | Redone below. All right |
| 34 | "Our sums, each result reached two ways" | Rough numbers | W | The spare is reached two ways. The majority is reached one way |
| 35 | One down for maintenance: three lose 0 more, five lose 1 more | Rough numbers | O | 1 − 1 = 0 and 2 − 1 = 1. Right |
| 36 | ZooKeeper's guide for 3.9.4 gives that reason for five | Rough numbers | S | Administrator's Guide: three is usually enough; five for reliability "during maintenance" |
| 37 | Floors: under 2 ms; about 50 + 1 = 51 ms across the US | Rough numbers | O | Fix 8 applied. Labelled "Our sum" |
| 38 | Elastic: after separate host faults, less client load restored the majority | How it fails 1 | S | Timeline 05:48 and 07:10; "Resolution". Fix 1 applied |
| 39 | Partly or wholly unavailable, 02:50 to 09:28 UTC | How it fails 1 | S | "What Happened". Fix 10 applied |
| 40 | The report's own causes: metrics that showed the replaced hosts as fine "when they were not" | How it fails 1 | W | "Root Cause": metrics reported the hosts as healthy, and proved "insufficient in conveying the state" of hosts and layer. The report does not say the hosts were unhealthy, nor that the metrics were of the replaced hosts only |
| 41 | Our reading: three members have no spare while one is being replaced | How it fails 1 | O | 3 − 1 = 2, which is exactly the majority. Labelled |
| 42 | Stripe reported its outage of 10 July 2019, naming no database | How it fails 2 | S | Fix 11 applied. No product name in the text |
| 43 | A restart forced an election. Recovery: 27 minutes in | How it fails 2 | S | Timeline: 16:35 start, 17:00 restart and election, 17:02 recovered. Fix 2 applied |
| 44 | Our lesson: a database that elects its own primary can still fail to elect one | How it fails 2 | O | Labelled; it is what the report shows |
| 45 | Monzo grew etcd from three to nine, three per zone, to survive losing a zone and one more | How it fails 3 | S | Timeline, "Two weeks before": three in each zone; can tolerate losing a whole zone and a single node in another. Our sum: 9 ÷ 2 = 4.5, down to 4; 4 + 1 = 5; 9 − 5 = 4 = 3 + 1 |
| 46 | Monzo later traced this to a Kubernetes and etcd-client fault | How it fails 3 | S | "Root cause", second paragraph. Fix 3 applied; no run of the report's words remains |
| 47 | A second, different fault | How it fails 3 | S | Same paragraph. Fix 12 applied |
| 48 | The three vendors "use the sums in Rough numbers and differ on the default" | Going deeper | S | Fix 13 applied as worded. The Kubernetes page was not reopened this round |
| 49 | The 2020 talk puts a Raft group of three nodes, maybe five, in Kafka | Going deeper | S | Transcript: "three nodes, maybe five". Fix 4 applied, in text and ledger |
| 50 | Jepsen reported 21 issues in unreleased builds of a Raft module for Redis; all but one seem fixed | Going deeper | S | Abstract: twenty-one issues; all but one "appear addressed". Fix 5 applied, in text and ledger |
| 51 | Self-check 1 | Check yourself | O | Same four branches in the same order, same closing rule |
| 52 | Self-check 2 | Check yourself | O | Second branch. The standing rule was dropped from this answer; nothing is contradicted |
| 53 | Self-check 3 | Check yourself | O | 3 − 2 = 1, 1 − 1 = 0; 5 − 3 = 2, 2 − 1 = 1. Ends on the size rule, word for word |
| 54 | Reading list: "Three failures without consensus, then how many members and where" | Read next | S | The chapter's three case studies and its section on deploying |
| 55 | Picture 2: the call on the request path is now drawn as a working arrow | Picture 2 | O | Agrees with its text ("asks on every request"; slow or down, every request waits or fails). Alt text unchanged and still true |

## Fixes, as replace-this-with-that

No replacement is longer than what it replaces. None touches the short
answer. Net change to the page's length: one word fewer.

1. Claim 40. Replace
   `health metrics that showed the replaced hosts as fine when they were not`
   with
   `health metrics that called the hosts healthy but did not show their state`.
   (13 words for 13.)
2. Claim 29. In "What it costs", replace
   `no leader can then renew, and one that cannot renew stops before its time limit ends`
   with
   `no leader can renew, and one that cannot renew must stop before its time limit ends`.
   (16 words for 16.) In the "Our own reasoning" list, replace
   `as is saying that a leader that cannot renew stops before its time limit ends`
   with
   `as is that a leader unable to renew must stop before its time limit ends`.
   (15 words for 15.)
3. Claim 34. Replace `Our sums, each result reached two ways:` with
   `Our sums, the spare reached two ways:`. (7 words for 7.)
4. Claim 5. Replace `misses the 60 collections it promised` with
   `misses the collections it promised`. (One word fewer.)
5. Claim 8. In the title element of `a-pair-cannot-tell-three-can.svg`,
   replace `a group of three can` with `three need not`. The file name can
   stay. (Not page text.)

## Round 1's fixes, one by one

| Fix | State |
|---|---|
| 1 (Elastic, what restored the majority) | Applied as worded |
| 2 (Stripe, the restart and the 27 minutes) | Applied as worded |
| 3 (Monzo, wording too close to the report) | Applied as worded |
| 4 (Kafka talk, "maybe five"), text and ledger | Applied as worded, both |
| 5 (Jepsen on the Redis module), text and ledger | Applied as worded, both |
| 6 (Fly.io), text and ledger | Applied as worded, both |
| 7 (etcd, "a failed member"), text and ledger | Applied as worded, both |
| 8 ("about 50 + 1 = 51 ms across the US") | Applied as worded |
| 9 (etcd's 2 GiB cap) | Overtaken. The paragraph, its sums, its ledger row and its mention in the reasoning list are all gone. Nothing left |
| 10 (Elastic, UTC) | Applied as worded |
| 11 (Stripe, date and "naming no database") | Applied as worded |
| 12 ("a second, different fault") | Applied as worded |
| 13 ("They use the sums in Rough numbers") | Applied as worded |
| 14 (caption of picture 1) | Overtaken. The dispatcher pair is gone from text, picture, alt text and reasoning list. The new caption, "Our own example and drawing", is true of the new example (claim 9) |
| 15 (KIP-500 row, "updated 2020") | Applied as worded |
| Note: Chubby row may record the round 1 re-reading | Applied: the row says section 2.1 was re-read by the fact checker in round 1 |
| Note: link the step on locks; carry the Consul address that serves the page | Both applied: `distributed-locks` is linked and is `published`; the ledger link uses the serving address, which answers directly |

## The opening example against the sources

- **The book's first case study** (opened this round) is a pair of file
  servers, one leader and one follower, that watch each other by heartbeat
  and each shut the other down on losing contact; on a slow network both
  end up active, or both down. Round 1 found that the old dispatcher pair
  followed that shape.
- **The new example** is not a leader and a standby. It is two equal
  programs that each want one shared thing. It has no heartbeat, no
  take-over and no shutting down of a partner. It sets two candidate rules
  side by side (take on silence, wait on silence) and shows each fail,
  which the book's case does not do. The second half (both ask a separate
  group of three; 2 of 3 against 1 of 3; the sides swapped) has no
  counterpart in the case study.
- What the two share is the underlying fact that silence does not tell a
  dead peer from a cut link. The page credits the book for its verdict on
  heartbeats in the next paragraph and again in the reasoning list, and
  credits the majority rule to the agreement step. That is the right
  credit.
- **The Chubby paper** (opened this round): its examples are choosing a
  primary among servers and its one captioned figure in the extracted text
  is about a master's grace period. Nothing like two askers and one
  resource. **The Raft paper** (opened this round): its figure captions
  cover the state machine, terms, logs, commitment, a change of members
  and timings. No pair-against-three figure and no resource example.
- Figures in all three were not seen, so the drawing cannot be a copy of
  one.

Plainly: the example and the picture are now our own in setting and in
shape.

## The SQL, walked through

- One claimer: `held_by` is empty, the update changes one row, North holds
  van 12.
- Two at the same moment: one update runs first; the other finds
  `held_by` set, matches no row and reports none changed. The page's two
  sentences on this hold.
- A holder that dies: the row stays as it is. The page does not say
  otherwise, and its next paragraph gives the step-35 rule for a holder
  that may be replaced (a time limit, a rising number). That sentence
  agrees with the published `distributed-locks` page.
- Labelled ours: "The reasoning is ours", and the row and its update are in
  the reasoning list. The old `roles` row is gone everywhere.
- No source read this round or logged in the notes has this statement.

## Sums redone

- 3 members: 3 ÷ 2 = 1.5, down to 1; 1 + 1 = 2. May fail: 3 − 2 = 1.
  Again: (3 − 1) ÷ 2 = 1.
- 5 members: 5 ÷ 2 = 2.5, down to 2; 2 + 1 = 3. May fail: 5 − 3 = 2.
  Again: (5 − 1) ÷ 2 = 2.
- One down for maintenance: three have 2 left and need 2, so 0 more may
  fail; five have 4 left and need 3, so 1 more may fail. The rule (five if
  it must survive a failure while one member is down for maintenance;
  otherwise three) follows.
- Floors: under 1 + under 1 = under 2 ms; about 50 + 1 = 51 ms.
- Stripe: 16:35 to 17:02 is 27 minutes.
- Monzo: nine members need 5 and may lose 4, which is one zone of 3 plus 1.
- Picture 1: 2 of 3 and 1 of 3. Right.
- The sums for seven members and for the 2 GiB cap were cut with their
  text; nothing refers to them.

## Agreement across the page

The front-matter summary, short answer, table, decision picture (text, alt
text, caption) and self-check 1 branch on the same four conditions in the
same order and give the same instruction, ending on "never write your own".

- The short answer's lead now says "two machines acting on different
  answers to one question"; the summary, table, picture, heading and
  self-check 1 say "two answers at once". The opening example ties the two
  together ("who has van 12?" has two answers at once). Same condition; no
  branch differs. No fix asked.
- The size rule appears three times (table, "Rough numbers", self-check 3)
  in the same words. The short answer, picture and self-check 1 say "three
  or five members" without it, which does not conflict.
- The rule is labelled "Our rule" where it is stated and listed as ours.
  ZooKeeper's guide is credited with the reason for five, and only with
  that. "Going deeper" says the three vendors use the sums and differ on
  the default, as round 1 worded it.
- The short answer has 99 words.

## Wording that follows a source

A search for runs of five or more words shared between the page (above
"Sources") and the text of every source opened this round found two: a
span of clock times and the title of Elastic's report. Nothing else. The
Monzo sentence round 1 flagged no longer shares a run with the report.

## Format

Both tables and the ledger have no blank line inside and equal cells in
every row. No list has a blank line inside. Every list is followed by an
empty line before the next paragraph. Internal links go to `agreement`,
`replication`, `idempotency`, `how-consistent` and `distributed-locks`; the
front matter of each says `published`. The three pictures exist.

## What was cut

- The paragraph on how small a group can be, with its sums: gone, with its
  ledger row and its line in the reasoning list.
- The Cockroach Labs quotation: gone, with its ledger row; the reasoning
  list now says only that the book gives the grounds.
- The Buffalo sentence on use without need: gone, and the ledger row no
  longer lists that use.
- The subsection on a majority gone for good, with Consul's forced
  recovery: gone, with that ledger row. The etcd half moved to "What it
  costs" (claim 32).
- No claim rests on a removed row. No remaining row lists a use that is
  gone.
- One loose end, not a fault of fact: "Before you read" no longer says
  that Raft is a protocol, and "Going deeper" still calls Paxos "another
  protocol" and speaks of "a Raft group". The agreement step, linked first,
  covers it.

## Ledger findings

- Access levels match the research log for every row. No talk is implied
  to have been watched.
- Patroni row: the new use, "managing failover", is supported inside the
  part the row already lists (the paragraph on cluster size speaks of
  automatic failover). "Renewed by the primary" rests on "The problem" in
  the second page, also listed. Honest as written.
- Jepsen etcd row: the new use, watches, rests on the abstract, which the
  row lists.
- Monzo row: the growth to nine and its reason are in the timeline, which
  the row lists.
- Chubby row: now records round 1's re-reading. The paper was opened again
  this round for the comparison of examples only; no new use.
- Consul reference architecture: the new address answers directly and
  serves that page.
- Nothing on the page rests on `abstract only`, a second-hand summary or
  memory.

## Link findings

The external addresses opened this round all answered: the SRE chapter,
both Jepsen reports, Monzo, Elastic, four etcd pages, ZooKeeper's guide, the
Chubby publication page, Consul's reference architecture, Fly.io, the talk
transcript, MongoDB's elections page and the Buffalo report. Three
redirect and then serve the right page: both Patroni pages and the Stripe
report. Links whose text the diff did not touch were not re-opened.

## "Left out"

Unchanged, and still honest. It names a first-party account of a group
that lost its majority for good, or of a forced recovery; the notes record
that neither was found. It says HashiCorp's own site and Kafka's
documentation did not serve their text, which matches the notes. The
forced recovery is no longer described on the page, but the gap is still a
true gap and is worth keeping.

## Smaller points, no fix asked

- Claim 17: a reader may notice that the van row has the weakness the
  opening raised (a crash that blocks the van), here only when the holder
  itself crashes. The page does not claim otherwise and the next paragraph
  points to the step that deals with it.
- Claim 22: Patroni's page says "leader lock"; the page says "leader key".
  It is not presented as a quotation.
- Claim 23: Jepsen's finding on watches is from tests of single keys. The
  page's short sentence is within it.

## What was not checked, and why

- Unchanged text, by the terms of this round.
- Pictures and charts inside the sources: not seen.
- ZooKeeper's overview, etcd's comparison page, the Kubernetes page,
  KIP-500, etcd's hardware page, the raft README and the Spanner page:
  not reopened, because the sentences resting on them are unchanged or
  only reworded without a change of substance.
