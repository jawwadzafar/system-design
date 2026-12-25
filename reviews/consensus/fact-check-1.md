# Fact check, round 1: `consensus` (step 37)

**Verdict: PASS**

No claim is `not supported` and none is `could not verify`. Every source in
the ledger was opened again and every sourced statement was found in it. No
claim rests on a refused source, on `abstract only`, on a second-hand summary
or on memory. Every sum on the page is right. Fourteen wording fixes are
listed; none blocks the pass, but four change what a reader would take away
(claims 39, 47, 64, 67) and one removes a run of words that follows a source
(claim 52). One ledger cell is wrong on a date.

Date of check: 25 December 2026. Page checked:
`content/decisions/consensus.md` as it stood in the working tree, with the
three pictures in `content/assets/consensus/`.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 45 |
| supported with a wording fix | 14 |
| not supported | 0 |
| could not verify | 0 |
| own inference, labelled or plainly ours, reasoning holds | 22 |
| **Total** | **81** |

## How the sources were read

Every source in the ledger was downloaded again in this session with one
plain request under the command-line client's default name, with no
automatic redirects, and its text was read directly (web pages through a
text browser, PDFs through a text extractor). No summarising tool and no web
search was used. Pictures and charts in the sources did not survive
extraction and were not seen.

Robots files were read first for all the hosts. None refuses AI clients or
the paths used:

- `www.cockroachlabs.com` names AI clients, allows them, and disallows a
  list of administrative, tag and search folders. The blog post is outside
  them. Read under the folders-only ruling.
- `fly.io` carries a content signal that says yes to AI use.
- `jepsen.io` disallows one folder, not used. `www.mongodb.com`,
  `www.infoq.com`, `www.elastic.co`, `stripe.com`, `community.monzo.com`,
  `kubernetes.io`, `sre.google`, `cse.buffalo.edu`, `etcd.io`,
  `zookeeper.apache.org`, `developer.hashicorp.com` and `research.google`
  have no rule against AI clients or the paths used.
- `cwiki.apache.org` and `raw.githubusercontent.com` have no robots file (a
  not-found answer).
- Four addresses only redirect. The serving host's robots file was read
  before each redirect was followed: the Patroni pages are served by the
  project's own pages host (no robots file); the Spanner page by Google
  Cloud's documentation host (no rule against the path); the Stripe report
  and the Consul reference architecture redirect within their own hosts.
- The Chubby paper's address is a publication page that links the PDF on
  Google's own file host, which has no robots file (a not-found answer).
  That was checked before the PDF was fetched.
- The sources the notes record as refused or not served (HashiCorp's own
  site, Kafka's documentation, three hosts refused in earlier steps) were
  not opened. Nothing on the page rests on them. The two talks logged as
  `abstract only` are not on the page.

## Claims

Verdicts: S = supported; W = supported with a wording fix; O = own
inference, reasoning holds. Fixes are in the next section.

| # | Claim (short) | Where | Verdict | Source and passage |
|---|---|---|---|---|
| 1 | Google's 2016 book examines a pair of servers; heartbeats cannot choose a leader correctly | In plain words | S | SRE book ch. 23, first case study: a pair of file servers watching each other by heartbeat; its closing sentence says the problem cannot be solved correctly that way |
| 2 | The book lists leader choice, group membership and locks as consensus in another form | In plain words | S | Same chapter, paragraph after the third case study |
| 3 | A break that splits three leaves two on one side, a majority | In plain words | O | Holds for any split of three into two sides; agrees with the published `agreement` block |
| 4 | Picture 1: "2 of 3: a majority", "1 of 3: too few" | Picture 1 | O | Majority of 3 is 2. Right |
| 5 | What the needs share: two machines each act on a belief the other lacks | In plain words | O | Labelled "Our summary" |
| 6 | ZooKeeper, etcd and Consul are small stores run as their own group | In plain words | S | ZooKeeper overview (a "coordination service"); etcd comparison page (coordination and metadata; Consul's key-value store) |
| 7 | Van positions on a map need no consensus | First question | O | Ours; the next report corrects both servers |
| 8 | The 2016 Buffalo report counts use without need of strictness as a mistake | First question | S | Report, 3.3, criterion 4: some applications "erroneously adopt" such a system |
| 9 | Fly.io wrote in 2022 that it moved load and health information out of Consul; stale hints were enough | First question | W | Post dated 29 March 2022, section "We Don't Want Raft". Load: moved to a gossiped feed. Health: Consul still keeps it, for restarts and status; only the routing proxy stopped using it |
| 10 | One row, changed only by a conditional write; the loser matches no row | Second question | O | Labelled ours. On one primary the second update re-checks its condition after the first commits and changes nothing. Holds |
| 11 | Replacing a holder and refusing a stale one belong to step 35 | Second question | S | `distributed-locks` is step 35 and covers both |
| 12 | MongoDB: voting members elect the primary by majority; a primary that sees only a minority steps down | Otherwise | S | Replica Set Elections, "Network Partition"; deployment architectures page on the majority of voting members |
| 13 | Patroni manages PostgreSQL failover and keeps its leader key in a coordination service of three or five members | Otherwise | S | Introduction: the store "has to run with 3 or 5 nodes"; failsafe page: a node is primary only while it can update the leader lock in the store |
| 14 | The three bullets follow three of the report's six criteria; a broken one calls for a closer look, not a ban | Otherwise | S | Report 3.3: six numbered criteria; 1 (critical path), 2 (write frequency), 3 (data size); breaking one "does not automatically disqualify" |
| 15 | "Kilobytes an item" | Small data | S | ZooKeeper overview: data per node usually "in the byte to kilobyte range" |
| 16 | Decide ahead what each program does while the service is unreachable | Otherwise | O | Labelled "Our addition" |
| 17 | The book says to use implementations that are proven and extensively tested | Never write your own | S | Chapter opening and the paragraph after case study 3. Strictly, the algorithms are to be proven and the implementations tested; the opening sentence applies both to "systems", so the page's wording stands |
| 18 | Cockroach Labs wrote in 2015 that it adopted etcd's Raft library; the quotation | Never write your own | S | Post dated 12 June 2015, last paragraph. The quotation is exact |
| 19 | Table: five rows | Table | O | Our rule. Same conditions and instructions as the short answer |
| 20 | Decision picture, alt text, caption | Picture 3 | O | Labelled ours. Text in the picture matches the alt text and the table word for word |
| 21 | etcd: no request finishes faster than a round trip between members plus a forced disk write | What it costs | S | etcd v3.6 Performance, second paragraph ("The minimum time to finish an etcd request...") |
| 22 | etcd hardware page: fast disks matter most; slow writes can time out heartbeats and start an election | What it costs | S | Hardware recommendations, "Disks" |
| 23 | Kubernetes keeps its state in etcd; dedicated machines; never autoscale | What it costs | S | Operating etcd clusters: backing store for all cluster data; "Resource requirements"; "Scaling out etcd clusters" |
| 24 | Kafka's proposal lists the price: a second distributed system to learn, configure, secure and deploy; state in two places | What it costs | S | KIP-500, Motivation: both subsections |
| 25 | Without a majority the service takes no writes | What it costs | S | etcd Disaster recovery, opening |
| 26 | Patroni by default demotes the primary to read-only; it cannot tell a broken network from a dead store | What it costs | S | DCS Failsafe Mode, "The problem" and "Reasons for the current implementation"; the failsafe mode is optional |
| 27 | etcd's rules: one at a time; remove an unhealthy member before adding its replacement | What it costs | W | Runtime reconfiguration: "Cycle or upgrade multiple machines" and "Replace a failed machine". The page read says a failed machine, not an unhealthy member |
| 28 | Majorities: 3 gives 2 and 1 spare; 5 gives 3 and 2; 7 gives 4 and 3; again as (n − 1) ÷ 2 | Rough numbers | O | Redone: 1.5 to 1, 1 + 1 = 2, 3 − 2 = 1; 2.5 to 2, 2 + 1 = 3, 5 − 3 = 2; 3.5 to 3, 3 + 1 = 4, 7 − 4 = 3; 2 ÷ 2 = 1, 4 ÷ 2 = 2, 6 ÷ 2 = 3. All right. Labelled "Our sums" |
| 29 | With one down for maintenance: three lose 0 more, five lose 1 more | Rough numbers | O | 1 − 1 = 0, 2 − 1 = 1. Right |
| 30 | ZooKeeper's guide for 3.9.4 gives that reason for five | Rough numbers | S | Administrator's Guide, clustered setup: five for reliability "during maintenance" |
| 31 | etcd figures: round trip up to several hundred microseconds in a data centre, about 50 ms within the United States; forced write often under 1 ms on SSD; no method given | Rough numbers | S | Performance, second paragraph. The page gives no method |
| 32 | Under 1 + under 1 = under 2 ms in one data centre | Rough numbers | O | Right, and labelled "Our sum" |
| 33 | 50 + 1 = 51 ms across that country | Rough numbers | W | Labelled ours. The inputs are "around 50" and "under 1", so 51 is an approximation, not an exact floor |
| 34 | etcd 3.6 stores 2 GiB by default, about 2,147 MB | Rough numbers | W | System limits (v3.6 tree, last modified April 2023): 2 GiB is the default storage size limit. 2 × 1,024³ = 2,147,483,648 bytes. The figure is a cap, not what it stores |
| 35 | 2,000 × 300 = 600,000 bytes = 0.6 MB a second; 2,147 ÷ 0.6 = 3,578 s, about an hour | Rough numbers | O | Redone: 3,578.3 s, 59.6 minutes. Right. Labelled ours; inputs labelled made up |
| 36 | Elastic, outage of 4 February 2019; a three-member ZooKeeper group holding system state | How it fails 1 | S | Report, opening and "Background" |
| 37 | Hosts were being replaced; after two replacements, connections failed and reconnected in bulk | How it fails 1 | S | Timeline, 02:25 to 02:45 and 02:45 |
| 38 | The leader was overwhelmed and shut down; the group could not keep a majority | How it fails 1 | S | Timeline, 02:50 |
| 39 | A lasting majority returned only after client load was reduced | How it fails 1 | W | Timeline 07:10 and "Resolution" support reduced client load. But the report also records host faults in between (two members frozen at 05:48 by a container runtime bug, then rebooted) and says unrelated issues delayed the repair. The page, under a heading that says "not to dead machines", leaves these out |
| 40 | Partly or wholly unavailable from 02:50 to 09:28 | How it fails 1 | W | Opening summary. The times are UTC; the page does not say so. Our sum of the duration: 6 hours 38 minutes |
| 41 | Three members under maintenance have no spare | How it fails 1 | O | Labelled "Our reading" |
| 42 | The report's own causes: metrics that showed the replaced hosts as fine; other components' dependence | How it fails 1 | S | "Root Cause", both paragraphs |
| 43 | How it shows; five members and slow reconnects | How it fails 1 | O | Labelled ours |
| 44 | Stripe reported on 10 July 2019, naming no database product | How it fails 2 | W | The outage was on 10 July; the report is dated 12 July. No product or protocol name appears anywhere in the text |
| 45 | Two nodes of one shard stalled days earlier yet passed health checks | How it fails 2 | S | Timeline, four days prior; root cause: the fault needed several stalled nodes and one shard was in that state |
| 46 | The primary failed; the shard could not elect a new one and took no writes | How it fails 2 | S | Timeline 16:35 and 16:50; root cause, third paragraph |
| 47 | Restarting every node forced an election, 27 minutes in | How it fails 2 | W | Timeline: restart and election at 17:00, 25 minutes in; API fully recovered at 17:02. The 27 minutes is the recovery |
| 48 | Letting the database elect moves the consensus, not the failure | How it fails 2 | O | Labelled "Our lesson" |
| 49 | The book says to watch members that lag, whether a leader exists, how often it changes | How it fails 2 | S | Chapter 23, monitoring section |
| 50 | Monzo, outage of 27 October 2017; two weeks before, etcd grown from three to nine | How it fails 3 | S | Post, timeline, "Two weeks before". (The closing paragraph says "the week prior"; the page uses the timeline's figure) |
| 51 | Routing proxies missed an update about new instances | How it fails 3 | S | Timeline, 14:18 |
| 52 | Monzo later found a bug in Kubernetes and the etcd client that can make requests time out after such a change | How it fails 3 | W | "Root cause", second paragraph. True, but ten words in a row are the report's, without quotation marks |
| 53 | Restarting the proxies exposed a second, unrelated fault | How it fails 3 | W | Same paragraph: "a different incompatibility". "Unrelated" is not the report's word |
| 54 | Rehearse a change of members with the real clients | How it fails 3 | O | Labelled ours |
| 55 | etcd does not support force-removing dead members, because it bypasses the commit; the way back is a new group from a snapshot | How it fails 4 | S | Design of runtime reconfiguration, "Permanent loss of quorum requires new cluster"; Disaster recovery, opening |
| 56 | Consul documents a forced recovery from one survivor and warns it most likely loses data | How it fails 4 | S | Disaster recovery tutorial, the section on losing quorum |
| 57 | We found no first-party account of either | How it fails 4 | S | Agrees with the research notes; a negative cannot be proved |
| 58 | Kubernetes recommends five etcd members in production | Going deeper | S | Operating etcd clusters, multi-node paragraph |
| 59 | MongoDB's manual calls three the standard | Going deeper | S | Replica Set Deployment Architectures |
| 60 | ZooKeeper's guide says three is usually enough | Going deeper | S | Administrator's Guide, clustered setup |
| 61 | The three share the reasoning in "Rough numbers" | Going deeper | W | Only ZooKeeper's guide gives the maintenance reason. The Kubernetes page states its figure without it; MongoDB's page gives the majority rule only |
| 62 | Chubby paper, 2006: with a service a client can progress with one of its own machines up, because the service supplies the voters | Going deeper | S | Paper opened this session. Section 2.1, last reason: even a single client can obtain a lock and proceed; the service as a "generic electorate" |
| 63 | Kafka's proposal keeps metadata in Kafka itself | Going deeper | S | KIP-500, Motivation |
| 64 | A talk published in 2020 by Colin McCabe of Confluent describes a Raft group of three controllers; a plan | Going deeper | W | Transcript, "The Controller Quorum": "probably going to want three nodes, maybe five". Published 3 March 2020. The page drops "maybe five" |
| 65 | We could not read the finished feature's documentation | Going deeper | S | Agrees with the notes |
| 66 | etcd's Raft library leaves network and disk to the embedding program | Going deeper | S | README, "both network and disk IO are left to the user" |
| 67 | Jepsen found 21 issues in June 2020 in unreleased builds of a Raft module for Redis, all but one later fixed | Going deeper | W | Abstract (dated 23 June 2020) and discussion: twenty-one issues in development builds of an unreleased project. All but one "appear addressed", which is weaker than "fixed" |
| 68 | A library is not a product | Going deeper | O | Listed as ours |
| 69 | etcd: keep members in one data centre where possible | Going deeper | S | Hardware recommendations, network section |
| 70 | Consul's reference architecture keeps one cluster inside a region | Going deeper | S | Reference architecture: a single cluster "would not be spread across multiple regions" |
| 71 | Spanner spans regions, replicates each piece with Paxos, and adds read-only replicas that do not vote | Going deeper | S | Spanner Replication (last updated 17 December 2026): splits, Paxos, "Read-only replicas" |
| 72 | Jepsen's 2020 report on etcd 3.4.3: reads, writes and transactions correct under its faults; locks not | Going deeper | S | Abstract and discussion |
| 73 | It adds that tests show bugs, not their absence | Going deeper | S | Discussion, the "As always" paragraph |
| 74 | Self-check 1 | Check yourself | O | Same four branches and the same closing rule as the short answer and table |
| 75 | Self-check 2: no etcd; one conditional write in the shared database | Check yourself | O | Follows the second branch |
| 76 | Self-check 3: 3 − 2 = 1, 1 − 1 = 0; 5 − 3 = 2, 2 − 1 = 1 | Check yourself | O | Right |
| 77 | Reading list: chapter 23; "about 10 pages", six criteria; Elastic's report | Read next | S | The report PDF has 10 pages; titles and descriptions match |
| 78 | No talk watched; one read in part by transcript; pictures not seen | Sources | S | Agrees with the notes and with this check |
| 79 | Dispatcher pair and picture 1 are "our own drawing and example" | In plain words | W | The drawing is ours. The pair that watch each other by heartbeat and both go active when the link fails follows the shape of the book's first case study. The next paragraph credits the book, so this is a caption fix only |
| 80 | Picture 2, on and off the request path | Picture 2 | O | Ours; no source figure was seen and none is described in text that this could follow |
| 81 | "If it cannot, this is anything else" (PostgreSQL needs outside help to choose a primary) | Otherwise | O | Ours, unlabelled; holds, and Patroni's own pages imply it |

## Fixes, as replace-this-with-that

Each replacement is no longer than the words it replaces.

**The ones that matter most**

1. Claim 39. Replace `A lasting one returned only after client load was reduced.`
   with `After separate host faults, less client load restored it.`
2. Claim 47. Replace `Restarting every node forced an election, 27 minutes in.`
   with `A restart forced an election. Recovery: 27 minutes in.`
3. Claim 52 (wording too close to the report). Replace
   `Monzo later found a bug in Kubernetes and the etcd client that can make requests time out after such a change.`
   with
   `Monzo later traced this to a Kubernetes and etcd-client fault: after such a change, requests can time out.`
4. Claim 64. Replace `describes a Raft group of three controllers inside it`
   with `puts a Raft group of three nodes, maybe five, in it`. In the
   ledger row for the talk, replace `A Raft group of three controllers inside Kafka, as a plan`
   with `A Raft group of three nodes, maybe five, in Kafka: a plan`.
5. Claim 67. Replace
   `found 21 issues in June 2020 in unreleased builds of a Raft module for the cache server Redis, all but one later fixed.`
   with
   `reported 21 issues in June 2020 in unreleased builds of a Raft module for Redis, a cache; all but one seem fixed.`
   In the ledger row, replace `all but one fixed` with `one left open`.

**Smaller**

6. Claim 9. Replace `moved load and health information out of Consul`
   with `stopped routing by load and health from Consul`. In the ledger row,
   replace `Moving load and health information out of Consul because stale hints were enough`
   with `Routing by gossiped load and health hints, not Consul's: stale hints were enough`.
7. Claim 27. Replace `an unhealthy member` with `a failed member`. In the
   ledger row, replace `removing an unhealthy member before adding` with
   `removing a failed member before adding`.
8. Claim 33. Replace `50 + 1 = 51 ms across that country` with
   `about 50 + 1 = 51 ms across the US`.
9. Claim 34. Replace `etcd 3.6 stores 2 GiB by default, about 2,147 MB.`
   with `etcd 3.6's default cap is 2 GiB, about 2,147 MB.`
10. Claim 40. Replace
    `Deployments in the region were partly or wholly unavailable from 02:50 to 09:28.`
    with
    `The region's deployments were partly or wholly unavailable, 02:50 to 09:28 UTC.`
11. Claim 44. Replace
    `Stripe, a payments company, reported on 10 July 2019, naming no database product.`
    with
    `Stripe, a payments firm, reported its outage of 10 July 2019, naming no database.`
12. Claim 53. Replace `a second, unrelated fault` with
    `a second, different fault`.
13. Claim 61. Replace
    `They share the reasoning in "Rough numbers" and differ on the default.`
    with `They use the sums in "Rough numbers" and differ on the default.`
14. Claim 79. Replace `*Our own drawing and example.*` with
    `*Ours, after the book's pair.*`

## Sums redone

- Majority: halve, round down, add one. 3 gives 2, 5 gives 3, 7 gives 4.
  Spare: 1, 2, 3. Both methods on the page agree.
- An even size adds nothing: 4 ÷ 2 = 2, 2 + 1 = 3, 4 − 3 = 1, the same spare
  as three; 6 gives 4 and 6 − 4 = 2, the same as five. The page does not
  state this (the `agreement` block does) and uses only odd sizes, so its
  shortcut (n − 1) ÷ 2 needs no rounding. Nothing to fix.
- Maintenance: 1 − 1 = 0 and 2 − 1 = 1. Right, here and in self-check 3.
- Floors: several hundred microseconds is under 1 ms; under 1 + under 1 is
  under 2 ms. About 50 + under 1 is just under 51 ms (fix 8). Both are
  labelled "Our sum" and repeated as ours in the reasoning list.
- 2 GiB = 2,147,483,648 bytes, about 2,147 MB. 2,000 × 300 = 600,000 bytes a
  second. 2,147 ÷ 0.6 = 3,578 s, just under an hour. Right, labelled ours.
- Pictures: the only numbers are "2 of 3" and "1 of 3" in picture 1. Right.

## Wording that follows a source

A search for runs of five or more words shared between the page and the
source texts found four. Two are titles or times. One is the marked
quotation from Cockroach Labs, which is exact and short. The fourth is the
Monzo sentence (claim 52, fix 3). Nothing else. Two short echoes are
unavoidable terms and need no change: "overwhelmed ... and shut down"
(Elastic) and "most likely" (Consul).

## Pictures, table, examples and scenarios against the sources

- **Picture 1 and the dispatcher story.** The top half has the shape of the
  book's first case study: a pair watching each other by heartbeat, a bad
  link, both active. It is a book's worked case, not a company's incident,
  and the text credits the book in the next paragraph. The parcel setting,
  the two vans and the bottom half (a store of three, 2 of 3 against 1 of
  3) are ours. The book's figures were not seen, so the drawing cannot be
  a copy. Caption fix 14.
- **Picture 2 and picture 3, and the table.** Ours. No source read has a
  decision tree or table of this kind; the Buffalo report's criteria are a
  numbered list and the page uses three of them with credit.
- **The `roles` row and its update.** Ours; no source read has it.
- **Self-check 2 (cinema).** Ours.
- **Self-check 3 (patching, then a disk failure).** Not Elastic's outage
  retold: that group fell to load while hosts were being replaced, with no
  disk failure. The scenario is the maintenance argument that ZooKeeper's
  guide and the book both make, which "Rough numbers" credits.
- **The tracker filling 2 GiB.** Ours, with inputs marked as made up.

## Agreement across the page

The front-matter summary, short answer, table, decision picture (text, alt
text, caption) and self-check 1 branch on the same conditions in the same
order and give the same instruction: harm you cannot put right; one shared
database you already run; which copy is primary and the product can elect
by majority; anything else; never write your own. The summary shortens two
conditions (it omits "you already run" and "three or five members") without
changing a branch. The short answer has 93 words.

Format: both tables have no blank line inside and equal cells in every row
(2 and 3). Every list is followed by an empty line before the next
paragraph.

The page agrees with the published `agreement` block (same majority rule,
same description of Chubby, nothing contradicting its costs or its advice
against more than seven members) and with `distributed-locks` (a
conditional write where each write can carry its condition; replacing a
holder and refusing a stale one are left to that page; the same Jepsen
finding on etcd's locks).

## Ledger findings

- Access levels match the research log for every row. No row claims more
  than was read. No talk is implied to have been watched.
- Every "Used for" entry appears on the page. Nothing on the page rests on
  a source missing from the ledger.
- **One wrong cell.** The KIP-500 row says `undated page`. The page carries
  "last updated on Jul 09, 2020". Replace `undated page` with
  `updated 2020`.
- **The Chubby row.** Honest as written: it says the paper was not reopened
  for this page. It has now been reopened. Section 2.1 was read in full in
  this check and supports the one use on the page (claim 62). The row may
  add: section 2.1 re-read by the fact checker, round 1. The paper is used
  nowhere else on the page.
- Patroni: the opening description of the Introduction, which is outside
  the part the row lists, was read in this check and supports "manages
  failover".
- Rows whose "Used for" wording changes with fixes 4 to 7 are given there.

## Link findings

- Internal links: `agreement`, `replication`, `idempotency` and
  `how-consistent` exist and are `published`. The three pictures exist.
  "Step 35 on locks" is named without a link; `distributed-locks` is
  published and could be linked.
- External links: all 30 resolve. Five redirect and then serve the right
  page: both Patroni pages, the Spanner page, the Stripe report (to a
  regional path) and KIP-500 (to a new address form). The Consul reference
  architecture link redirects from `production-deploy` to `production-vms`
  in its path; the ledger could carry the address that serves it.
- The Chubby link serves the publication page, which links the paper.

## "Left out"

It names what the notes could not find: measured failover times, a measured
cost on a write path, a first-party account of a permanent loss or a forced
recovery, a current independent test of ZooKeeper or Consul, how Kafka's
finished feature is run, and size limits for Consul's store. It also says
which two sites did not serve text. This matches the notes. The notes list
two further gaps that touch nothing on the page and need not be added: two
older Elastic reports whose addresses no longer serve them, and ZooKeeper
throughput figures.

## What was not checked, and why

- Pictures and charts inside the sources: not seen.
- The page gives etcd's storage limit but not its request limit; there was
  no request-limit claim to check. For the record, the same page gives
  1.5 MiB by default.
- Whether an account of a permanent loss of majority exists somewhere:
  claim 57 is a negative and rests on the researcher's search.
