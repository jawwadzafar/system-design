# Fact check 1: distributed-locks

**Verdict: FAIL**

Two claims are `not supported`. The page says Chubby's paper calls adding
sequence numbers costly "which is why it has lock-delay"; the paper gives a
different reason, and uses the word "costly" to argue for the token, not
against it. The page calls Close's lock its "own" and "home-made"; the post
says the code came from an old version of a client library. Twelve further
claims are true but overstate, drop a condition, blur who said what, or
follow a source's wording closely. Every sum is right. Both tables are well
formed. Every link resolves. Nothing on the page rests on a refused source,
an abstract, a secondary summary, slides or model memory. Every fix is no
longer than the words it replaces.

Checked 2026-12-25 by a fresh checker. Every cited source was downloaded
again, one plain request each, under the tool's default client name, and
read as text. The robots file of every host was read first: none refuses AI
clients, none says no to AI training, and none disallows a path used. The
research notes were used only to find passages.

| Verdict | Count |
|---|---|
| supported | 49 |
| supported with a wording fix | 12 |
| not supported | 2 |
| could not verify | 0 |
| own inference, holds and is labelled or plainly ours | 20 |
| Total | 83 |

## Fixes

Line breaks inside the "Replace" text follow the page's wrapping; match on
the words. Each "With" is no longer than its "Replace".

### Blocking

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| B1 | "What it costs", last bullet | `Chubby's paper calls adding such numbers to every interaction of an existing system costly, which is why it has lock-delay.` | `Chubby's paper finds them simple to use, but says important protocols change slowly, which is why it has lock-delay.` | Section 2.4 says it is costly to put sequence numbers into all the interactions of an existing complex system, and that Chubby "Instead" adds them only to interactions that use locks: that is the sequencer, the paper's token. It then says "we find sequencers simple to use" and gives the reason for lock-delay as "important protocols evolve slowly". The page joins the first remark to the second mechanism. |
| B1a | Sources table, Chubby row, last use | `the cost of adding sequence numbers` | `why it has lock-delay` | Follows B1. |
| B2 | "A lock that is never released", first sentence | `Close, by its engineer's account published in 2021, had its own lock in a cache server.` | `Close, by its engineer's 2021 account, used an old library lock in a cache server.` | The post says the locking code "came from an old version of redis-py", reached through a task library's lock class, and later calls it "battle-tested locking code". It does not say Close wrote it. |
| B2a | "Read or watch next", Close entry | `A home-made lock failing, line by line.` | `A library lock failing, line by line.` | Same. |
| B2b | Sources table, Close row | `The home-made lock, the overwritten value` | `The old lock, the overwritten value` | Same. |

### Wording fixes (do not block, must be applied or answered)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| W1 | "Rough numbers", third item | `Jepsen's 2020 report tested the locks of etcd 3.4.3. In healthy clusters, with no fault injected, leases of 1, 2 and 3 s let two processes hold one lock within a few minutes.` | `Jepsen's 2020 report tested etcd 3.4.3; a bug in its lock made this worse. With no fault injected, leases of 1 to 3 s mostly let two hold one lock after minutes of testing.` | Two conditions dropped. The report says the short leases "generally failed" and "after only a few minutes of testing". It also says the problem was "exacerbated" by a fault in that version: after waiting for a lock, the server did not check the lease again. The page's "Left out" list mentions "the etcd fault Jepsen found", but the body never says there was one, so the 18% reads as the cost of a short lease alone. |
| W2 | "Several steps", second paragraph | `It and Jepsen's report name the number to send: the revision of the lock's key.` | `It names the number to send, a revision; Jepsen's report says the lock key's.` | etcd's page says only that the fencing token "is revision number in the case of etcd". The lock key's revision is Jepsen's wording alone. |
| W3 | "Several steps", first paragraph | `A's write at 30 s carries 7 and is refused.` | `Once B has written, A's 7 is refused.` | A condition is missing. The table refuses 7 only after it has seen 8. Kleppmann's walk-through and Jepsen's rule both have the newer holder use its token first; the Hazelcast post describes a stale holder getting in before that. The picture says "It has seen 8"; the text does not. |
| W4 | "What it costs", first bullet, bold words | `**Every grant is a write that several machines must agree on.**` | `**In a majority store, every grant is a write to agree on.**` | Not true of the cheap lock the page recommends two sections earlier: one cache server, or a database's advisory lock. It is true of Chubby and the stores like it. |
| W5 | "What it costs", third bullet | `began a recovery lasting tens of minutes each time Chubby elected a new leader.` | `began a recovery lasting tens of minutes when Chubby elected a new leader.` | The paper says "when", not every time. |
| W6 | "What it costs", fourth bullet | `the service's load grows with its clients' combined transaction rate, and a brief outage stalls many clients.` | `the service's load rises with all its clients' transactions together, and a brief outage may stall many.` | The paper says a brief outage "may cause many clients to stall". The fix also breaks the run "combined transaction rate", which is the paper's. |
| W7 | "A check made before acting goes stale", first sentence | `applied numbered plans for` | `applied ordered plans for` | The report speaks of "newer" plans and of "generations". It never says the plans carry a number. |
| W7a | Same section, "The reading is ours" | `the plans had numbers` | `plans had an order` | Same. |
| W8 | "A lock that is never released", defence | `Close moved to its client library's current lock.` | `Close's fix: its client library's current lock.` | The post gives this as "the resolution" and says it lets them prevent the failure "moving forward". It does not say the move was done. |
| W9 | "How it fails", fourth heading | `### Every lease expires together` | `### Leases lapse across a fleet` | The report says the leases "slowly started to time out" over about two and a half hours. Not every lease, and not together. The slow part that failed was the re-granting. |
| W10 | "Going deeper", third paragraph | `Our reading: both authors end with the resource comparing a value on each write.` | `Our reading: where the resource can check, both have it compare a value.` | Labelled as ours, but too strong for Sanfilippo. He offers compare-and-set to show the algorithm can work in what he calls a "very artificial" setting, calls the token solution "unrealistic", and holds that most locked actions have nothing to compare against. He does not end there. |

### Wording that follows a source closely

| # | Where | Replace | With | Source wording |
|---|---|---|---|---|
| C1 | "Going deeper", "Choosing a leader is taking a lock" | `says it does not guarantee that only one client acts as leader.` | `says it cannot promise a single acting leader.` | Library comment: "does not guarantee that only one client is acting as a leader". Nine words in a row, unmarked. |
| C2 | "What it costs", first bullet | `Chubby's 2006 paper measured, at the client, writes, lock operations among them, as delayed a further 5 to 10 ms by its log update.` | `By Chubby's 2006 paper, its log update adds 5 to 10 ms to a write, timed at the client, and lock operations are writes.` | Paper: writes "are delayed a further 5-10ms by the database log update". |
| C3 | "What it costs", fourth bullet | see W6 | see W6 | Paper: "grows with the combined transaction rate of clients". |

A scan for runs of five or more words shared with any source found nothing
else in the body. The one marked quotation, from etcd's page, is exact and
is thirteen words. "I stand by my conclusions" is reported as "he stands by
his conclusions", which is fair use of four words.

## Sums, redone by hand

| Sum | Where | Check | Result |
|---|---|---|---|
| 8 + 22 = 30 s | "In plain words" | 30 | right |
| A 20 s lease granted at 0 s ends at 20 s | "In plain words", picture 1 | 0 + 20 = 20 | right |
| Stalled from 8 s to 30 s | picture 1 | 30 − 8 = 22, the stall in the text | right |
| Grant 8 given at 22 s, after the lease ended at 20 s | picture 1 and text | 22 > 20 | consistent |
| Grant 7 then grant 8; the table has seen 8 and refuses 7 | picture 1, "Several steps" | 7 < 8 | right, given W3 |
| 20 − 5 = 15 s | "Rough numbers" | 15 | right |
| 15 + 15 = 30 s | "Rough numbers" | 30 | right |
| 20 + 15 = 35 s | "Rough numbers" | 35 | right |
| 15 − 10 = 5 s | "Rough numbers" | 5 | right |

The first three "Rough numbers" sums are labelled "Ours" in the text. The
5 s margin is labelled as ours only in the list under the ledger. It holds
if both clocks run at the same rate and the old leader is not stalled,
which is the case the rest of the page warns about. The library's comment
says only that a candidate waits the full lease without seeing a change,
and that the acting leader retries for the renew deadline before giving up.

## The points the writer asked about

- **The argument over Redlock.** Each side was read again in its author's
  own post. Kleppmann's side is fair: the two objections, the two examples
  (a server clock that jumps; a client stalled while the replies are in
  flight) and the verdict are all his, and the verdict is labelled "His
  verdict". Sanfilippo's side is fair point by point: locks are most useful
  where there is no other control over the resource; a store that can
  refuse stale writes hardly needs a strong lock; the random value with
  check-and-set; clocks that count at about the same rate, not clocks that
  agree; the time read before and after acquiring; the stall after that
  being common to every lock with automatic release; the monotonic clock
  accepted and the conclusion rejected. One thing of his is left out that a
  reader might want: he also disputes that the algorithm needs bounded
  network delay. That is an omission, not an error. No verdict on the
  algorithm is given in the page's own voice. The one sentence in our voice
  is labelled, and W10 trims it.
- **"Replied the next day."** Right by both posts. Kleppmann's is dated 8
  February 2016 and its update note is dated 9 February 2016. Sanfilippo's
  opens by saying the analysis was published "yesterday". His page shows
  only an age in days, which counts back to 9 or 10 February 2016.
- **The 18% figure.** Section 3.2 of the report: each update read an
  in-memory collection and about one second later wrote it back with one
  new element; two-second leases; five concurrent processes; process pauses
  every five seconds; loss of about 18% of acknowledged updates. Five-node
  clusters and version 3.4.3 are from the test design section. The page has
  all of it. The report's verb is "could reliably induce". What is missing
  is the fault in that version (W1).
- **"Within a few minutes."** The report says "after only a few minutes of
  testing", with "generally". W1 restores both.
- **The 15 and 10 seconds.** The comments on the two settings say core
  clients default them to 15 seconds and 10 seconds. The file is the master
  branch, and the ledger says so. The reading of the 5 s gap is ours; see
  "Sums".
- **Chubby's 5 to 10 ms.** In section 4.1, in a paragraph that opens with
  read latencies "measured at the client". The paper adds that a write can
  take tens of seconds when a recently failed client had cached the file;
  the page leaves that out, which is acceptable for a cost line. See C2.
- **Lock-delay called imperfect.** Supported twice in section 2.4: an
  "imperfect but easier mechanism", and "While imperfect". The bound of one
  minute is there too. "Stopgap" is our word and is fair. The error is in
  the other bullet (B1).
- **The two incidents.** The AWS stale check says no more than the report,
  apart from "numbered" (W7). It is not presented as a lease expiring under
  a paused holder: the heading is about a check going stale, the text says
  the report names no lock, and the reading is labelled ours. The Close
  mechanism matches the post's two annotated listings: a waiter's write
  with a time worked out at the top of its loop, and a release that
  compares, finds an older time and does not delete. It is presented as a
  lock that is not released, not as two holders. The error there is the
  lock's origin (B2).
- **The unattributed sentence on tokens.** "Each one has to store the
  largest token it has seen and compare" matches the Hazelcast post: the
  service must keep "the largest observed fencing token" and reject lower
  ones. It does not rest on that vendor alone. Kleppmann's post has the
  storage server remember the higher token it has processed, and Jepsen's
  report says that after token y any operation with a lower token must
  fail. Both are named on the page. No change needed; the ledger row is
  honest.

## Pictures, table, examples and self-check scenarios

- **Picture 1 against Kleppmann's two figures.** The checker opened both
  figures to compare. His are sequence diagrams: four lanes (lock service,
  client 1, client 2, storage) along a time axis, arrows for each message, a
  grey bar for the pause, tokens 33 and 34. The first ends in a clash at
  storage; the second ends with the old token rejected. Ours is not a
  timeline and has no lanes or arrows. It is one moment, second 30, with
  three stacked answers to one question, then two boxes for what the table
  does. The names (workers A and B), the numbers (grants 7 and 8), the
  times and the invoice setting are ours. Said plainly: the mechanism and
  the four roles are the same as his, as they must be, and our two outcome
  boxes cover the same two cases as his two figures. The form, the labels
  and every number differ. It cannot fairly be read as his timeline
  redrawn. The caption "Our own drawing" is honest.
- **The worked example in the text** (grant at 0 s, stall at 8 s, lease
  ends at 20 s, new grant at 22 s, wake at 30 s) tells the same order of
  events as his paragraph on client 1 and client 2. The order is the
  mechanism. The setting, the times and the numbers are ours, and he is
  credited on the page for the split and in the ledger for the token.
- **Picture 2 and the table.** No source read has a decision table or
  flow of this kind. The first question is Kleppmann's split, credited in
  the text and under the picture. The rest is labelled ours.
- **Self-check 2 (thumbnails).** Not in any source. Kleppmann's examples of
  repeated work are a small extra bill and an e-mail sent twice.
- **Self-check 3 (payroll).** Not an incident retold. The research found
  no first-party report of this shape and the page says so twice. It is
  not Jepsen's test either: that used an in-memory set, a 2 s lease and
  injected pauses.
- **The invoice run.** Ours.

## Tables and structure

- The decision table has six lines of two cells and no blank line inside.
- The sources table has sixteen lines of three cells and no blank line
  inside.
- "Left out because we could not verify it" is present. It covers what the
  notes list as not found or not verified and that bears on the page: no
  first-hand report of a lease expiring under a stalled holder, no account
  or independent test of Redlock failing, the monotonic clock in Redis, the
  etcd fix, token numbers read only second-hand, no measured comparison,
  and the talk read as slides only.

## Ledger findings

- Every access level matches the research log: Kleppmann, Sanfilippo,
  Redis, Consul, the Builders' Library article and Close at `full text
  read`; the rest at `partial read`, each naming its parts. No talk is
  implied to have been watched.
- Two rows list a use that the page states wrongly: Chubby (B1a) and Close
  (B2b). After W2 the etcd row's "the revision as the number to send" is
  exact.
- No row lists a use absent from the page. The Sanfilippo row's "actions
  with nowhere to check a token" is used only in the list of our own
  reasoning, and the row says so.
- The DynamoDB row is honest. The form "only if it is still as you read
  it" is supported inside the parts logged (the paragraph on idempotent
  conditional writes) and again by the worked example, which this checker
  read.
- Kleppmann's lecture notes are named in the text ("author of Cambridge's
  lecture notes on distributed systems") and have no row. Nothing is taken
  from them; the checker confirmed his name on their title page. No row is
  needed, but the writer may prefer a description that the ledger already
  supports.
- "Pictures in the sources were not seen" is true of the writer. This
  checker saw Kleppmann's two figures, for the comparison above only.
- The research notes carry three of the faults above and should not be
  reused without correction: they pair the "costly" remark with lock-delay,
  call Close's lock "hand-rolled", and call the AWS plans "numbered".

## Link findings

All fourteen external links answered and show what the page says they do.
Two notes, neither a fault:

- The Sanfilippo link is plain `http` and is upgraded to `https` on the
  same host.
- The Builders' Library link redirects to AWS's builder site, which serves
  the article. That host's robots file allows the path.

The four internal links (replication, time and order, idempotency,
agreement) and both pictures exist. Each "Before you read" line matches the
linked page. "Step 33" is idempotency, and the consensus decision is a
later step, as the page says.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A lock that expires can be believed held by two workers at once | Short answer, summary | supported | Kleppmann, "Protecting a resource with a lock"; Jepsen 3.2; etcd notes on lock and lease | none |
| 2 | For correctness the resource must check a token on every write | Short answer, summary | supported | Kleppmann: a token "with every write request"; Jepsen 4.1 | none |
| 3 | The four-case rule | Short answer, table, picture 2, self-check 1 | own inference | Labelled ours under the picture and the ledger | none |
| 4 | Replication page: a number that rises with each grant; storage refuses a lower one | Before you read | supported | Linked page, its paragraph on the 2016 post | none |
| 5 | Time page: a paused process does not know time passed | Before you read | supported | Linked page, heading of that name | none |
| 6 | Idempotency page: a conditional write; a request safe to repeat | Before you read | supported | Linked page | none |
| 7 | A grant has a time limit because a holder can crash; that is a lease | Plain words | supported | Kleppmann: the timeout makes it a lease, else a crashed client holds it for ever | none |
| 8 | The service cannot tell a dead holder from a slow one | Plain words | supported | Jepsen 3.2; Consul: "no perfect failure detector" | none |
| 9 | The invoice example and its times | Plain words | own inference | Ours; sums right | none |
| 10 | Picture 1, its numbers and caption | Plain words | own inference | Ours; see "Pictures" | none |
| 11 | The service made no mistake | Plain words | own inference | Listed as ours | none |
| 12 | Kleppmann wrote Cambridge's lecture notes on distributed systems | Ask what two at once would cost | supported | Title page of the notes; no ledger row | none |
| 13 | He split locks by what a failure costs, in a 2016 post | Same | supported | Post, "What are you using that lock for?" | none |
| 14 | "The table is our rule" | Same | own inference | Labelled | none |
| 15 | For repeated work he advises one cache server, set if absent, marked approximate in the code | Repeated work only | supported | Post, conclusion. The expiry is part of the single-server method he names, per the Redis page | none |
| 16 | Redis: a random value, and delete only if it still holds it | Same | supported | Redis page, "Correct Implementation with a Single Instance" | none |
| 17 | PostgreSQL advisory locks, meaning set by the application | Same | supported | Manual 13.3.5, first sentence | none |
| 18 | "Cheap lock", and a database lock counted as one | Same | own inference | Listed as ours | none |
| 19 | Two forms of conditional write; DynamoDB documents both | One conditional write | supported | Guide, "Conditional writes" and the paragraph on idempotence | none |
| 20 | Jepsen: a guarded resource should be safe with the lock removed | Same | supported | Report 4.1 | none |
| 21 | Grants are numbered; the resource refuses a lower number than one seen | Several steps | supported | Kleppmann, fencing section; Jepsen 4.1 | none |
| 22 | A's write at 30 s is refused | Several steps | supported with a wording fix | True once the table has seen 8 | W3 |
| 23 | etcd agrees by majority; the quotation | Several steps | supported | etcd page, last sentence of its notes on lock and lease; exact | none |
| 24 | etcd's page and Jepsen both name the lock key's revision | Several steps | supported with a wording fix | etcd says "revision number"; Jepsen says the lock key's | W2 |
| 25 | A token does not make several writes all-or-nothing | Several steps | supported | Jepsen 3.2 and 4.1: no atomicity | none |
| 26 | A service that takes no extra field cannot refuse a stale request | The resource cannot check | own inference | Follows from the mechanism; Sanfilippo makes the same point | none |
| 27 | Chubby's lock-delay: imperfect, up to one minute, 2006 | Same | supported | Paper 2.4 | none |
| 28 | Consul has the same, 15 s by default | Same | supported | Sessions page, lock-delay paragraph | none |
| 29 | A delay makes two holders rarer, not impossible | Same | own inference | Listed as ours; Chubby "imperfect", Consul "not a bulletproof method" | none |
| 30 | Make it safe to repeat, or route it through a store that can check | Same | own inference | Listed as ours | none |
| 31 | Picture 2 and "No source states it as a whole" | The decision in one picture | own inference | Labelled | none |
| 32 | Every grant is a write several machines must agree on | What it costs | supported with a wording fix | True of Chubby (writes include lock operations); not of one cache server | W4 |
| 33 | Chubby: writes delayed a further 5 to 10 ms, at the client | What it costs | supported with a wording fix | Paper 4.1 | C2 |
| 34 | A shorter lease recovers sooner and expires under more slow holders | What it costs | own inference | Holds; Jepsen found short leases worst | none |
| 35 | Hundreds of machines; recovery of tens of minutes | What it costs | supported with a wording fix | Paper 4.6, first lesson | W5 |
| 36 | Chubby was built for locks held for hours or days | What it costs | supported | Paper 2.1: "perhaps hours or days" | none |
| 37 | Per-transaction locks: load grows with clients' rate; a brief outage stalls many | What it costs | supported with a wording fix | Paper 2.1, on fine-grained locks: "may cause" | W6 |
| 38 | Each resource stores the largest token seen and compares | What it costs | supported | Hazelcast post, fencing section; also Kleppmann and Jepsen | none |
| 39 | Chubby calls the numbers costly, which is why it has lock-delay | What it costs | not supported | Paper 2.4 gives another reason and calls sequencers simple | B1 |
| 40 | 15 to 20 s, and 30 to 35 s with a lock-delay | Rough numbers | own inference | Labelled "Ours"; sums right | none |
| 41 | Core clients default to a 15 s lease and a 10 s renew deadline | Rough numbers | supported | Comments on the two settings | none |
| 42 | That leaves 5 s for the old leader to stop | Rough numbers | own inference | Listed as ours; see "Sums" | none |
| 43 | Leases of 1, 2 and 3 s failed within minutes with no fault injected | Rough numbers | supported with a wording fix | Report 3.2 | W1 |
| 44 | The 18% test and its set-up | Rough numbers | supported | Report 3.2 and section 2 | none |
| 45 | No measured comparison of lock stores was found | Rough numbers | own inference | A statement about the research; matches the notes | none |
| 46 | Kleppmann: a write sent in time can arrive after the lease has ended | Two holders at once | supported | Post, the paragraph on network delay | none |
| 47 | A check just before the write does not close the gap | Same | supported | Post: a pause can fall between the check and the write | none |
| 48 | Known from descriptions and tests, not from an incident report | Same | supported | No such report among the sources read | none |
| 49 | An AWS engineer's article: check the time left before a step with outside effects | Same | supported | Article, first bullet of its lease advice | none |
| 50 | Three independent programs applied numbered plans for DynamoDB's DNS records | A check made before acting goes stale | supported with a wording fix | Report, DynamoDB section; "generations", not numbers | W7 |
| 51 | One check before starting; one slow; a newer plan applied and clean-up begun; the old plan written over the newer and then deleted; every address for the regional endpoint removed | Same | supported | Report, same paragraph | none |
| 52 | The report names no lock; the reading is ours | Same | own inference | Labelled; no lock is named in the report | W7a |
| 53 | Put the comparison in the write | Same | own inference | Labelled "ours" | none |
| 54 | Close had its own, home-made lock | A lock that is never released; read next; ledger | not supported | Post: the code came from an old version of the client library | B2 |
| 55 | Expiry time stored as the value; a waiter overwrote it with an earlier time; the release left the key | Same | supported | Post, both annotated listings | none |
| 56 | Half a second became up to 60 s; memory ran out; no customer impact | Same | supported | Post, after the listings and its last paragraph | none |
| 57 | Close moved to its library's current lock | Same | supported with a wording fix | Post states it as the resolution | W8 |
| 58 | Every lease expires together | Heading | supported with a wording fix | Report: leases "slowly started to time out" | W9 |
| 59 | One lease per physical server, renewed through a check that needed DynamoDB; leases timed out; re-granting timed out and queued again | Every lease expires together | supported | Report, EC2 section | none |
| 60 | Know what renewal depends on; rehearse a mass re-grant; the report says only that no recovery procedure existed | Same | own inference | Labelled; report: no "established operational recovery procedure" | none |
| 61 | Redlock: independent servers, five in the examples, held if a majority agree in time | Going deeper | supported | Redis page, "The Redlock Algorithm" | none |
| 62 | Kleppmann's two objections | Going deeper | supported | Post, fencing section and "Using time to solve consensus" | none |
| 63 | His two examples | Going deeper | supported | Post, "Breaking Redlock with bad timings" | none |
| 64 | His verdict | Going deeper | supported | Post, conclusion; labelled his | none |
| 65 | Sanfilippo, the algorithm's author, replied the next day | Going deeper | supported | Both posts; see above | none |
| 66 | A resource that rejects stale writes hardly needs a strong lock; locks matter most with no other control | Going deeper | supported | Reply, point 1 and the paragraph after point 5 | none |
| 67 | The random value can serve through compare-and-set | Going deeper | supported | Reply, point 3 | none |
| 68 | Same rate, not the same time | Going deeper | supported | Reply, "Let's talk about system models" | none |
| 69 | A stall while acquiring is caught; a later one is not, as with every self-releasing lock | Going deeper | supported | Reply, "Network delays & co" | none |
| 70 | He accepted the monotonic clock and rejected the verdict | Going deeper | supported | Reply, conclusions | none |
| 71 | Kleppmann's update note: he stands by his conclusions | Going deeper | supported | Update of 9 February 2016 | none |
| 72 | Redis still presents the algorithm and tells readers to implement fencing tokens | Going deeper | supported | Redis page, "Disclaimer about consistency" | none |
| 73 | Both authors end with the resource comparing a value | Going deeper | supported with a wording fix | Labelled ours; too strong for Sanfilippo | W10 |
| 74 | No election can promise exactly one leader; none or two during failures | Going deeper | supported | Article: "zero leaders or two leaders during failures" | none |
| 75 | The library's first comment: no guarantee of one acting leader | Going deeper | supported with a wording fix | Package comment, first paragraph | C1 |
| 76 | Consul's default trades some safety to keep moving; no health checks, no release without an operator | Going deeper | supported | Sessions page, "Session Design" | none |
| 77 | Which store to run belongs to a later step | Going deeper | supported | The project's topic map | none |
| 78 | Self-check 1 | Check yourself | own inference | Restates the rule | none |
| 79 | Self-check 2, thumbnails | Check yourself | own inference | Ours; consistent with the rule | none |
| 80 | Self-check 3, payroll | Check yourself | own inference | Ours; not an incident | none |
| 81 | Lengths: about 4,000, 3,000, 2,000 and 1,500 words | Read or watch next | supported | Counted from the text of each | none |
| 82 | "Read in full", four times | Read or watch next | supported | Matches the research log | none |
| 83 | "Left out" list | Sources | supported | Matches the notes' lists of what was not found | none |

## What I could not check, and why

- Nothing on the page went unchecked for lack of access.
- Whether the Kubernetes defaults in a released version match the master
  branch was not checked. The ledger already says the file is the master
  branch.
- Jepsen's site keeps one folder closed to all clients. It was not opened,
  and nothing on the page needs it.
- The comment thread under Sanfilippo's post and the charts in Close's
  post were not read, as the ledger says.
