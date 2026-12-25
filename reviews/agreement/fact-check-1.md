# Fact check 1: `agreement`

Page: `content/blocks/agreement.md` ("How do machines agree on one answer?"),
the draft with `status: in-review`. Checked 2026-12-25.

**Verdict: FAIL**

Three statements are `not supported`. None is in the protocol itself: the Raft,
Paxos and impossibility passages hold against the papers. The three are:

1. "We found no first-party measurement of etcd's failover time in production."
   The page's own Grafana section reports one, about 10 seconds, ten times the
   page's sum of about a second.
2. The third picture is credited as our own and "not taken from a source". Its
   layout is that of slide 108 in Kleppmann's notes, and its scenario is that of
   Figure 9 in the Raft paper.
3. One bullet of "Our own reasoning" describes a label ("fencing") that is in no
   picture and nowhere on the page.

Each has a short fix below. Sixteen wording fixes follow; eight of them are runs
of words that sit too close to a source.

Every source in the ledger was downloaded again for this check with a plain
request under the tool's default client name and read as text. Each host's
robots file was read first; none refuses the paths used. Three source pages were
also rendered as images so that the figures could be compared with our pictures:
page 6 and page 9 of the Raft paper (Figures 6 and 9) and page 58 of Kleppmann's
notes (slides 107 and 108).

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 80 |
| supported with a wording fix | 16 |
| not supported | 3 |
| could not verify | 0 |
| own inference (labelled or plainly framed, reasoning holds) | 8 |
| Total | 107 |

## The points the writer asked about

**The two-step argument against Raft section 5.4.1. Holds as an outline.**
Section 5.4.1 makes the same two moves: a candidate must reach a majority, so
every committed entry is on at least one machine it reaches; and a voter denies
its vote when its own log is more up to date, compared by last term and then
length. The page's comparison rule matches the paper's exactly.

One step on the page is a conclusion, not something the voting rule gives
directly: "It would have refused a candidate whose log lacked the entry." The
rule compares only the last entries. That a log lacking a committed entry always
loses that comparison against a holder is what steps 5 to 7 of the sketch in
5.4.3 establish, and they need the Log Matching Property and an induction over
earlier leaders. The page says straight after that this is the outline and not
the proof, and the ledger labels the reduction as ours, so the verdict is `own
inference`, reasoning holds. An optional fix (W-opt-1 below) hands that one
sentence to the paper.

The argument also depends on "committed" meaning what the page defined two
sections earlier. For an earlier-term entry that merely sits on a majority, a
holder can vote for a candidate without it; the caption of Figure 8 describes
exactly that. The page covers this in "Going deeper". No change needed.

**"The leader that created the entry". Faithful.** Section 5.3 says an entry is
committed once "the leader that created the entry has replicated it on a
majority". The page keeps the condition in the body and explains it in "Going
deeper", where 5.4.2 supports both sentences: an old entry on a majority can
still be overwritten, and a leader counts copies only for its own term, earlier
entries being committed with them. Two notes. The six words are the paper's own;
"Going deeper" presents them as the rule's wording, so quotation marks belong
there (fix C9). And the short version, the summary line and the first picture
drop the condition; the body carries it, so this is a wording fix, not an error
(fix W1).

**etcd's "about one election timeout" and the one-second sum. The inputs hold,
the closing sentence does not.** The v3.6 tuning page gives the defaults as 100
ms and 1000 ms. The v3.6 failure-modes page says "It takes about an election
timeout to elect a new leader". The Raft paper says the same of Raft in 5.6:
unavailable for roughly the election timeout. So 1,000 ms, about a second, is a
fair sum and the page labels it as a sum. But the paragraph ends "We found no
first-party measurement of etcd's failover time in production", and four
sections later the page reports Grafana's production etcd failover at about 10
seconds. The research notes warned against exactly this sentence. A reader who
sizes a timeout from this paragraph gets one second where the only first-party
figure on the page is ten. `not supported`; fix N1.

**Cloudflare. Holds, with two wording fixes.** Date, the half-working switch,
who could reach whom, the repeated elections, the self-votes, the promoted
replica and the six hours and 33 minutes are all in the report. The report never
states the size of the etcd cluster; it names node 1, node 2 and node 3 (fix
W8). The switch misbehaved for six minutes from 14:43; etcd errors are logged
from 14:44, so "read-only for the six minutes" is slightly more than the report
says (fix W9). The page does not call the fault Byzantine and does not assert
the pre-vote inference. Good.

**Roblox. Holds, with one wording fix.** 73 hours, 28 to 31 October 2021, five
voters, median write time from under 300 ms to 2 seconds, the two causes and the
slow-hardware remark are in the report. "No majority was lost" is not: the
report never says so, and says at one point that a majority of nodes could not
keep up with writes. It is a fair reading, but it is ours (fix W10).

**Grafana. Holds.** Post dated 2020-04-08, incident on 16 March, the leader's
machine terminated, a new leader "~10 seconds later", two client instances with
a stuck connection, restart at 11:32, twelve minutes in total. The page keeps
"about" and treats it as one event.

**The impossibility theorem. Holds.** The sentence matches the wording published
on the networks page. The paper's introduction gives no assumption on delay or
relative speed, no clocks and no detection of a death; its model section says a
process "acts deterministically"; the main theorem is that every partially
correct protocol has an admissible run that never decides. Kleppmann's slide 107
states it with "deterministic". The authors' remark about practice is in the
conclusion. Lamport's consequence is in section 2.4 of his paper; its wording on
the page is too close (fix C3).

## The pictures and worked examples against the sources

**Picture 3, `two-majorities-share-a-member.svg`: follows a source's figure
closely. Redraw it.** Slide 108 of Kleppmann's notes shows five nodes in a row
labelled A, B, C, D, E; one group covers A, B, C; a second covers C, D, E; C is
the highlighted shared member and the caption turns on C. Our picture shows five
machines in a row labelled A to E, a bracket over A, B, C, a bracket under C, D,
E, C highlighted, and "C is in both groups". The drawing style differs (boxes
and brackets against cylinders and ellipses) and the meaning of the first group
differs (holders of an entry against voters in an earlier election). The layout
of servers, the labels and the shared member are the same. The scenario we put
on that layout, three that hold the entry, three that vote, the middle one in
both, is the scenario of Figure 9 in the Raft paper (S1 to S3 accept the entry,
S3 to S5 vote, S3 is in both). The ledger says pictures in the sources were not
seen, and the labels of slide 108 do survive as text, so this may be
convergence. A reader who puts the two side by side will not see it that way.
Fix N2 gives a redraw that reuses the machines of our first picture.

**Picture 1, `one-log-five-copies.svg`: the same kind of picture as Raft's
Figure 6, with our own values.** Shared with Figure 6: a leader row above four
follower rows, positions numbered along the top, commands written as variable
assignments, a boundary marking the committed entries, and the last committed
entry held by exactly three of five. Different: four positions against eight, no
term numbers, other variables and values, other follower lengths, a vertical
line where the paper has a bracket. This is the standard way to draw a
replicated log and no value or scenario is taken over. Not a copy; no change
required. If the writer wants more distance, commands in words would give it.

**Picture 2, `old-leader-refused.svg`: our own.** Nothing like it in the pages
viewed. The Raft paper states the rule in prose and in the Figure 2 summary;
Kleppmann's slide 109 has three nodes and a partition, with terms t and t + 1.

**Worked examples.** The count of six places among five machines, the halving
rule worked for five, self-check 2 and the term 3 against term 4 exchange are
ours; no source works them. The 100 operations a second is Google's own sum and
is credited. The 3 and 8 of 10 is Flexible Paxos's example and is credited.
Self-check 3 is Cloudflare's incident with the name removed; the page tells that
incident with credit above it, which is enough.

## Claims

Verdicts: S supported, W supported with a wording fix, N not supported, O own
inference. Fix codes refer to the next section.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Two majorities share a member, so two answers cannot both win | Short version | S | Lamport 2.2; Google ch. 23, Paxos overview | |
| 2 | One leader per numbered term; decided once a majority has stored it | Short version, summary | W | Raft 5.1, 5.3; condition dropped | W1 |
| 3 | A later leader needs a majority, one of whom holds the change | Short version | S | Raft 5.4.1 | |
| 4 | Never decides wrongly; can stop with no majority or no steady leader | Short version | S | Raft 2, 5.6; Raft site | |
| 5 | What the three earlier steps taught | Before you read | S | The three pages in `content/blocks/` | |
| 6 | Fixed leader a single point of failure; by hand takes minutes at best; automatic is consensus | In plain words | S | Kleppmann, opening of ch. 6 | |
| 7 | A timeout detector may suspect a working leader | In plain words | W | Kleppmann, text under slide 109; wording close | C2 |
| 8 | Two machines can each believe they lead | In plain words | S | Kleppmann, slide 109 | |
| 9 | Lamport 2001: values proposed, one chosen | In plain words | W | Lamport 2.1; wording close | C8 |
| 10 | The choice is final | In plain words | S | Kleppmann 6.1 | |
| 11 | Raft, 2014, Ongaro and Ousterhout, Stanford | In plain words | S | Raft title page | |
| 12 | Log of commands run in order; same result gives same state; replicated state machine | In plain words | S | Raft 2 | |
| 13 | Picture 1: entries 1 to 3 on at least three of five, entry 4 on two | Picture 1, alt text | O | Counts recounted in the SVG; labelled illustrative | |
| 14 | Choosing a leader is equivalent; locking a version of it | In plain words | S | Google ch. 23 | |
| 15 | Machines stop and restart; messages lost, late or repeated; no false messages | In plain words | S | Lamport 2.1; Raft 2; Google ch. 23 | |
| 16 | Two groups of three need six places among five | How it works | O | Arithmetic holds; labelled in ledger | |
| 17 | At most one value per machine gives at most one per majority | How it works | S | Lamport 2.2 | |
| 18 | Raft uses the overlap twice | How it works | S | Raft 5.2 and 5.4.1 | |
| 19 | etcd and Consul use Raft | How it works | S | etcd FAQ; Consul page | |
| 20 | Terms numbered; each begins with an election; stored term only rises | A term has... | W | Raft 5.1; six words verbatim | C1 |
| 21 | Heartbeats; election timeout; add one to term; candidate; self-vote; ask others | A term has... | S | Raft 5.2 | |
| 22 | One vote per term, on disk before answering | A term has... | S | Raft 5.2 and Figure 2 box | |
| 23 | Majority of the whole group wins; two cannot both win | A term has... | S | Raft 5.2 | |
| 24 | Split vote; retry in a higher term | A term has... | S | Raft 5.2 | |
| 25 | Random timeout, 150 to 300 ms in the paper's example | A term has... | S | Raft 5.2 | |
| 26 | One usually times out first, wins, sends heartbeats | A term has... | W | Raft 5.2; wording close | C4 |
| 27 | One leader per term guaranteed; two in different terms not preventable | An old leader... | S | Kleppmann, slide 109 | |
| 28 | Term on every message; larger adopted; smaller rejected with own term; old leader steps down | An old leader... | S | Raft 5.1 and Figure 2 box | |
| 29 | Picture 2: term 3 entry refused by a follower in term 4 | Picture 2, alt text | O | Follows from 28 | |
| 30 | Terms act as a logical clock | An old leader... | S | Raft 5.1 | |
| 31 | Leader appends, sends in parallel; follower writes to disk and answers | An entry is committed... | S | Raft 5.3 and Figure 2 box | |
| 32 | Committed once the leader that created it has it on a majority; then run and answered | An entry is committed... | S | Raft 5.3 | |
| 33 | Later messages carry the commit point | An entry is committed... | S | Raft 5.3 | |
| 34 | A slow minority does not delay; leader resends without limit | An entry is committed... | S | Raft 5.3 | |
| 35 | The consistency check and how logs are repaired | An entry is committed... | S | Raft 5.3 | |
| 36 | etcd: uncommitted entries may be rewritten; no committed write lost | An entry is committed... | S | etcd failure modes, leader failure | |
| 37 | Vote refused to a less up-to-date log; later term, then longer log | A new leader... | S | Raft 5.4.1 | |
| 38 | The overlap argument in two steps | A new leader... | O | Raft 5.4.1; see above | W-opt-1 |
| 39 | Picture 3 is our own, not taken from a source | Caption, ledger | N | Kleppmann slide 108; Raft Figure 9 | N2 |
| 40 | Outline, not the proof, which has more steps | A new leader... | S | Raft 5.4.3, nine steps | |
| 41 | Safety; not dependent on timing; survives delay, loss, repeats, reordering, restarts | It never decides wrongly... | S | Raft 2, 5.6 | |
| 42 | Liveness only while a majority run and reach each other and clients | It never decides wrongly... | S | Raft 2 | |
| 43 | Broadcast time far shorter than election timeout | It never decides wrongly... | S | Raft 5.6 | |
| 44 | The theorem as restated | It never decides wrongly... | S | Fischer, Lynch and Paterson, introduction, model, main theorem | |
| 45 | Authors: not unsolvable in practice | It never decides wrongly... | S | Same paper, conclusion | |
| 46 | Lamport: randomness or real time | It never decides wrongly... | W | Lamport 2.4; wording close | C3 |
| 47 | Raft uses both | It never decides wrongly... | S | Raft 5.2 | |
| 48 | Round trip and disk writes; Google lists the steps; etcd majority writes to disk | What it costs | S | Google ch. 23, disk access; etcd hardware, disks | |
| 49 | All changes through the leader; extra trip; outgoing bandwidth | What it costs | W | Google ch. 23, stable leaders; wording close | C5 |
| 50 | etcd: no more than seven members | What it costs | S | etcd FAQ | |
| 51 | During an election etcd accepts no writes | What it costs | W | etcd failure modes: writes are queued, not refused | W2 |
| 52 | No majority, nothing committed | What it costs | S | Consul page; etcd failure modes | |
| 53 | Spread over data centres, each write waits for a majority | What it costs | S | etcd FAQ; "nearest" is ours and fair | |
| 54 | Paxos Made Live, 2007: a page of pseudocode, several thousand lines of C++ | What it costs | S | Paper, section 1 | |
| 55 | Google: use a proven and tested implementation | What it costs | S | Google ch. 23 | |
| 56 | The four table rows | Rough numbers | S | etcd FAQ table; Consul table | |
| 57 | Halve, round down, add one; worked for five; a fourth member | Rough numbers | S | Both pages give (n/2)+1; arithmetic redone | |
| 58 | etcd gives that as the reason for odd sizes | Rough numbers | S | etcd FAQ | |
| 59 | etcd 3.6: 100 ms heartbeat, 1,000 ms election timeout | Rough numbers | S | etcd tuning | |
| 60 | An election takes about one election timeout | Rough numbers | S | etcd failure modes | |
| 61 | So about a second; our sum | Rough numbers | O | Holds; labelled | |
| 62 | Chubby 2006: two elections of 6 and 4 seconds | Rough numbers | W | Chubby 2.2; same sentence adds up to 30 s | W3 |
| 63 | No first-party measurement of etcd failover in production found | Rough numbers | N | Grafana's post, on this page | N1 |
| 64 | Inside a data centre about a millisecond; New York to London 70 ms | Rough numbers | W | Google ch. 23, network latency; wording close | C6 |
| 65 | 10 ms a write gives 100 a second, before batching | Rough numbers | S | Google ch. 23, disk access | |
| 66 | Raft site quotation | How it fails | S | Raft site, "Hold on, what is consensus?" | |
| 67 | Consul: recovery typically manual | How it fails | S | Consul page, quorum | |
| 68 | Google: missing members may hold a decision; forcing a group risks data | How it fails | S | Google ch. 23, number of replicas | |
| 69 | Cloudflare, 2 November 2020, a switch half-worked | How it fails | S | Cloudflare, 14:43 entry | |
| 70 | One member of a three-member etcd cluster | How it fails | W | Cloudflare names three nodes, gives no size | W8 |
| 71 | Who could reach whom | How it fails | S | Cloudflare, 14:44 entry | |
| 72 | Repeated elections and votes | How it fails | S | Cloudflare, 14:44 entry | |
| 73 | Read-only for the six minutes | How it fails | W | Switch out six minutes from 14:43; etcd errors from 14:44 | W9 |
| 74 | Databases promoted a replica | How it fails | S | Cloudflare, 14:45 entry | |
| 75 | Six hours and 33 minutes | How it fails | S | Cloudflare, summary | |
| 76 | Roblox down 73 hours, October 2021 | How it fails | S | Roblox, opening | |
| 77 | One Consul cluster, five voters, many dependants | How it fails | S | Roblox, background | |
| 78 | No majority was lost | How it fails | W | Not stated in the report | W10 |
| 79 | Median write under 300 ms to 2 seconds | How it fails | S | Roblox, timeline | |
| 80 | Two causes beneath the protocol | How it fails | S | Roblox, summary and analysis | |
| 81 | Slow, not failed, hardware | How it fails | S | Roblox, timeline | |
| 82 | Grafana Labs, April 2020, lost the leader's machine | How it fails | S | Grafana post | |
| 83 | New leader in about 10 seconds, as designed | How it fails | S | Grafana post | |
| 84 | Two clients stuck; about 12 minutes; restart | How it fails | S | Grafana post | |
| 85 | A timed-out write may or may not be committed | How it fails | O | Labelled; consistent with etcd failure modes | |
| 86 | Raft: clients number their commands | How it fails | S | Raft 8 | |
| 87 | The outline of Paxos | Going deeper | S | Lamport 2.2, phases 1 and 2 | |
| 88 | Howard and Mortier 2020: very similar; differ in the election | Going deeper | S | Abstract | |
| 89 | Earlier-term entry on a majority can be overwritten; only own-term copies counted | Going deeper | S | Raft 5.4.2, Figure 8 caption | C9 |
| 90 | Raft: heartbeats with a majority before a read | Going deeper | W | Raft 8; wording close | C7 |
| 91 | Chubby: a lease, a majority's promise for a few seconds | Going deeper | S | Chubby 2.2 | |
| 92 | Raft: a lease relies on timing for safety | Going deeper | W | Raft 8; five words verbatim | C7 |
| 93 | Flexible Paxos 2016: 3 and 8 of 10 | Going deeper | S | Introduction | |
| 94 | All or none; two-phase commit in outline | Going deeper | S | Gray and Lamport 1 and 3.1; Kleppmann slides 122 to 124 | |
| 95 | Kleppmann's contrast | Going deeper | S | Slide 123 | |
| 96 | Gray and Lamport 2004: prepared participants wait | Going deeper | S | Section 3.3 | |
| 97 | Self-check 1 | Check yourself | S | As 23 and 38 | |
| 98 | Self-check 2 | Check yourself | S | Arithmetic redone | |
| 99 | Self-check 3 | Check yourself | O | Cloudflare's case generalised; holds | |
| 100 | Raft paper 18 pages; sections 5 and 8 the core | Read next | S | PDF has 18 pages | |
| 101 | Kleppmann chapter 6 about 12 pages | Read next | W | Contents: pages 56 to 65, ten pages | W4 |
| 102 | Paxos Made Live 16 pages | Read next | S | PDF has 16 pages | |
| 103 | Roblox, a long read | Read next | S | Page fetched | |
| 104 | The picture calls the term check fencing | Ledger, own reasoning | N | No picture and no line on the page says so | N3 |
| 105 | Grafana's year is not in the post | Ledger | S | Grafana post | |
| 106 | Cloudflare calls it Byzantine; its postscript prefers omission | Ledger | S | Cloudflare, postscript | |
| 107 | The four "how it shows" lines | How it fails | O | Labelled; each follows from its section | |

## Fixes

Each replacement is no longer than the text it replaces.

### Not supported (these block)

**N1. Rough numbers.** Replace

> We found no first-party
> measurement of etcd's failover time in production.

with

> One production report of an etcd failover, below, says about 10 seconds.

**N2. Picture 3.** Redraw `two-majorities-share-a-member.svg` so that it is not
five machines A to E split A, B, C against C, D, E. A redraw that is ours and
ties the page together: use the five machines of picture 1 under their names
there. The leader, follower A and follower B hold the committed entry (they are
the three that hold entry 3 in picture 1). Follower D is the candidate and needs
three votes: its own, follower C's, and one more, which can only come from a
machine that holds the entry. Replace the alt text

> Five machines in a row. Machines A, B and C hold a committed entry. A candidate needs three votes, and any three machines, here C, D and E, include at least one that holds the entry. Machine C is in both groups, and it refuses its vote to a candidate whose log lacks the entry.

with

> The five machines of the first picture. The leader and followers A and B hold a committed entry. Follower D asks for votes and needs three: its own, follower C's, and one from a machine that holds the entry. That machine refuses a candidate whose log lacks the entry.

The caption and the ledger line then stand as written.

**N3. Ledger, "Our own reasoning".** Delete the bullet

> - Calling the follower's term check the fencing of the replication step,
>   in the picture.

### Wording fixes (do not block)

**W1. Short version.** Replace

> and by counting a change as decided once a majority has stored it.

with

> and a change is decided once its leader has it on a majority.

**W2. What it costs.** Replace "During an election etcd accepts no writes." with
"In an election etcd processes no writes."

**W3. Rough numbers.** Replace

> The 2006 paper on Chubby, Google's
> lock service, reports two elections of 6 and 4 seconds.

with

> Google's 2006 paper on Chubby, its lock service, reports elections of 6, 4 and up to 30 s.

**W4. Read next.** Replace "(about 12 pages)" with "(about 10 pages)".

**W8. Cloudflare.** Replace "Behind it sat one member of a three-member etcd
cluster." with "Behind it sat one of the three etcd members it names."

**W9. Cloudflare.** Replace

> so the cluster was read-only for the six minutes
> until the switch recovered.

with

> so the cluster was read-only until the switch recovered six minutes later.

**W10. Roblox.** Replace

> No majority was lost. The median time to write to
> Consul rose from under 300 ms to 2 seconds.

with

> It reports no lost majority. Median Consul write time rose from under 300 ms to 2 seconds.

**W-opt-1. A new leader holds every committed entry (optional).** Replace "It
would have refused a candidate whose log lacked the entry." with "The paper
shows it refuses a candidate whose log lacks it."

### Wording too close to a source

None of these is a long passage. Each is a run of words, or a sentence frame,
that a reader with the source open would recognise, and none is in quotation
marks.

**C1. Raft 5.1.** "Each term begins with an election" is the paper's sentence,
word for word. Replace

> Each term begins with an
> election, and each machine

with

> An election opens each term, and each machine

**C2. Kleppmann, under slide 109.** Replace

> Kleppmann notes that a detector
> built on timeouts may suspect a leader that is working, for instance after
> a spike in network delay.

with

> Kleppmann notes that a timeout can wrongly blame a healthy leader, say when the network slows for a moment.

**C3. Lamport 2.4.** Replace

> a reliable
> election must use randomness or real time, such as timeouts.

with

> a reliable election needs chance or a clock, such as a timeout.

**C4. Raft 5.2.** Replace

> One machine usually times out first, wins, and sends
> heartbeats before the others time out.

with

> Usually one machine's timer runs out well ahead, and it is leader before any other starts.

**C5. Google ch. 23, stable leaders.** Replace "and the leader's outgoing
bandwidth is a bottleneck." with "and what the leader can send limits the
group."

**C6. Google ch. 23, network latency.** Replace "A round trip inside a data
centre is on the order of a millisecond," with "A round trip inside a data
centre takes about a millisecond,"

**C7. Raft 8, two sentences.** Replace "Raft has it exchange heartbeats with a
majority before answering a read." with "Raft has it check with a majority, by
heartbeat, before it answers." Replace "The Raft paper objects that a lease
relies on timing for safety." with "The Raft paper objects that a lease's safety
hangs on clocks."

**C8. Lamport 2.1.** Replace "machines propose values, and a single one of them
is chosen." with "machines propose values, and exactly one of those is picked."

**C9. Raft 5.3, in "Going deeper".** The six words are the paper's and the
sentence says so; mark them. Replace "The rule says the leader that created the
entry." with "The rule: "the leader that created the entry"." The same six words
in "An entry is committed once a majority has stored it" are the condition
itself and can stay.

Three more follow a source's sentence frame with other words. They are within
the rules; change them only if the writer wants more distance.

- Cloudflare, 14:44 entry. "the cut-off member kept starting elections and
  voting for itself, while the third member kept voting for the leader." could
  be "the cut-off member called election after election and backed itself; the
  third member backed the leader each time."
- Howard and Mortier, abstract. "Raft lets only a machine with an up-to-date log
  lead, and Paxos lets any machine lead and then catch up." could be "A Raft
  leader must already hold an up-to-date log. A Paxos leader may fill its log in
  after winning."
- Consul. "recovery typically needs manual intervention." could be "a person
  usually has to step in to recover."

## Ledger findings

- Access levels match the research log row for row: the Raft paper, the Raft
  site, Lamport, Fischer and others, Kleppmann, Google's chapter, Paxos Made
  Live, Chubby, the four etcd pages, Consul, Gray and Lamport, Flexible Paxos,
  Howard and Mortier, Cloudflare, Roblox and Grafana.
- Nothing on the page rests on `model memory` or `secondary summary` alone. No
  talk or video is implied to have been watched; the page cites none.
- One bullet of "Our own reasoning" describes something that is not on the page
  (N3).
- "The three pictures" are listed as our own. That holds for pictures 1 and 2
  and not, as drawn, for picture 3 (N2).
- "Pictures inside the sources were not seen" is the writer's statement and
  stays true of the writer. This check did see three: Figure 6 and Figure 9 of
  the Raft paper and slide 108 of Kleppmann's notes, as rendered pages. If the
  ledger is updated it can say the fact checker viewed those three.
- Paxos Made Live: the ledger and "Read next" link Google's publication page.
  The research log says the paper itself was read at Google's older research
  address, which redirects to Google's static file host. The ledger should name
  the copy that was read. See the link finding below.
- This check read more of two sources than the log records, without changing a
  level: in the impossibility paper, the sentence of the model section that says
  a process acts deterministically; in the Raft paper, steps 1 to 9 of the
  sketch in 5.4.3 as a page image.
- The line under the ledger that says no first-party account of a lost majority
  is on the page is accurate.

## Link findings

All 19 outside links resolve. Two redirect to the same document at a new
address: the Consul page (its path now has `concept` in place of
`architecture`) and the Roblox post (now on the company's newsroom site). Both
arrive at the document the page names. The three internal links,
`unreliable-networks.md`, `replication.md` and `../decisions/idempotency.md`,
point to files that exist.

One link does not lead to what the reader is told to read. The "Read" link for
Paxos Made Live opens Google's publication page, which shows the abstract; this
check found no address for the paper in that page's source. Point "Read next" at
the copy that was read:

> https://research.google.com/archive/paxos_made_live.pdf

It is shorter than the address it replaces, is Google's own, and answered with
the 16-page paper today.

## What was not checked, and why

- Figures in Google's chapter, in Flexible Paxos, and the images in the
  Cloudflare and Roblox reports were not viewed. No picture on the page
  resembles what their captions describe.
- Raft Figures other than 6 and 9, and Kleppmann's slides 109 and 110, were read
  as captions and extracted text only.
- The proof in the impossibility paper, section 7 of the Raft paper, and Paxos
  Commit in Gray and Lamport were not read. The page describes none of them.
- Whether Cloudflare's cluster had members beyond the three it names cannot be
  told from the report (W8).
- The Paxos Made Live publication page may offer the paper through a script that
  a plain request does not run.
