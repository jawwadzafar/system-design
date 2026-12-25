# Fact check 2: `agreement`

Page: `content/blocks/agreement.md` ("How do machines agree on one answer?"),
as revised after round 1. Checked 2026-12-25 by a fresh checker.

**Verdict: PASS**

No claim is `not supported` and none is `could not verify`. The three blocking
findings of round 1 (N1 to N3) are fixed. Both redrawn pictures agree with
Raft's rules and are our own designs. Three wording fixes remain; none blocks.

Scope: only what `reviews/agreement/changes-after-round-1.diff` changed (the
page text, `one-log-five-copies.svg` and `two-majorities-share-a-member.svg`),
plus the ledger and the "Our own reasoning" list. Unchanged text was not
re-checked.

Every source behind a changed sentence was downloaded again for this check with
a plain request under the tool's default client name and read as text. Each
host's robots file was read first; none refuses the paths used. Three source
pages were rendered as images and looked at: page 6 of the Raft paper (Figure
6), page 9 (Figure 9), and page 58 of Kleppmann's notes (slides 107 and 108).

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 49 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled or plainly framed, reasoning holds) | 9 |
| Total | 61 |

## Round 1's fixes, one by one

| Fix | Applied as worded? |
|---|---|
| N1, the etcd failover sentence | Yes, word for word. Two sentences were added after it; see claims 36 and 37 |
| N2, redraw picture 3 | Yes. Redrawn as a table of votes, not as round 1's sketch of machines; the alt text is longer than round 1's and matches the new drawing |
| N3, the "fencing" bullet | Deleted |
| W1, short version | Yes. The summary line in the front matter was changed to match |
| W2, etcd in an election | Yes |
| W3, Chubby's elections | Yes on the page. The ledger row still gives the old use; see L1 |
| W4, about 10 pages | Yes |
| W8, the three etcd members | Yes |
| W9, read-only until the switch recovered | Yes |
| W10, no lost majority | Yes |
| W-opt-1, "The paper shows it refuses" | Yes |
| C1, "An election opens each term" | Yes |
| C2, Kleppmann and the timeout | Yes |
| C3, chance or a clock | Yes |
| C4, the timer that runs out first | Yes |
| C5, what the leader can send | Yes |
| C6, about a millisecond | Yes |
| C7, both sentences on reads | Yes |
| C8, exactly one is picked | Yes |
| C9, quotation marks on the six words | Yes; the six words match section 5.3 exactly |
| Optional, Cloudflare's elections | Yes; "By Cloudflare's account" became "By its account" |
| Optional, Howard and Mortier | Yes, with "have" for "hold". The abstract says Raft allows only servers "with up-to-date logs" to lead. To have such a log and to hold one are the same thing here. Meaning unchanged |
| Optional, Consul | Yes |
| Paxos Made Live link and ledger | Yes, in "Read next" and in the ledger. The address answers with the 16-page paper |

## The pictures

The two SVG files were read as source: every label, count and position. No
renderer was available to this check, so they were not viewed as images. The
source figures were viewed as images.

### `one-log-five-copies.svg`

**Against Raft's rule for committing.** Section 5.3 says an entry is committed
once the leader that created it has replicated it on a majority. In the drawing
entry 3 is on L, A and B, three of five, and L is named as the leader, so entry
3 is committed and entries 1 and 2 with it. Entry 4 is on L and A, two of five,
and is not. The line "Final above this line" sits between entries 3 and 4. All
correct. The drawing shows no terms, so it cannot show that L created entry 3 in
its own term; the body states that condition two sections later and "Going
deeper" explains it. Verdict `own inference`, holds; labelled illustrative.

**Drawing, alt text, description and caption agree.** Dots were counted row by
row: 5, 5, 3 and 2, matching the printed "5 of 5", "5 of 5", "3 of 5" and "2 of
5". The alt text names the same holders as the dots: all five for entries 1 and
2; leader, A and B for entry 3; leader and A for entry 4.

**Whose design.** Ours. Figure 6 of the Raft paper draws one row per machine,
entries running left to right as coloured boxes that carry a term number and an
assignment, index numbers along the top, and a bracket under the committed
entries. Our picture has one card per entry running top to bottom, the command
in words, one dot per machine, a printed count, and a horizontal line. It has
no terms and no row per machine. No value, length or scenario is shared: the
paper has eight positions and its own variables. What the two share is the
subject, which machine holds which entry, and that cannot be avoided. Round 1
judged the earlier version "not a copy"; this version is further away.

### `two-majorities-share-a-member.svg`

**Against Raft's voting rule.** Section 5.4.1 and the Figure 2 summary: a voter
grants its vote if it has not voted in that term and the candidate's log is at
least as up to date as its own, comparing last term first and then length.

- Follower D votes for itself. Correct (5.2).
- Follower C grants. Its log, 1 to 2, is the same as D's, so D's is at least as
  up to date. Correct.
- Followers B and A refuse. Their logs run to entry 3 and entry 4; D's stops at
  entry 2. The first picture shows entries 1 and 2 are the same on every
  machine, so D's log is the front part of theirs. Its last term cannot be
  later than theirs, and if the terms are equal theirs is longer. Either way
  D's is less up to date. Correct.
- The leader is crashed and gives no vote. The drawing says "crashed", not
  "refuses". Correct.
- D needs 3 of 5 and has 2. Correct.

The logs are those of the first picture: L and A 1 to 4, B 1 to 3, C and D 1 to
2. The two pictures are consistent.

**Text, alt text, description and caption agree with the drawing.** The alt
text says D's log stops at entry 2, D needs three votes, gets its own and C's,
and the third "could only come from a machine that holds the entry". The
drawing says the same in its three closing lines. The caption says one
candidate's vote count, illustrative, our own.

**Whose design.** Ours. Slide 108 of Kleppmann's notes is five cylinders A to E
in a row under two overlapping ovals, with C shaded in the overlap. Figure 9 of
the Raft paper is five horizontal timelines, S1 to S5, with message bubbles for
two kinds of request. Our picture is a table: one row per machine with its log
and its vote, a frame round the three machines that hold entry 3, and a count.
There is no row of machines, no A to E split, no overlap shape and no timeline.
The scenario is also not Figure 9's: that figure supposes a candidate without
the entry was elected and finds the contradiction; ours shows a candidate that
falls one vote short. The file name still says "two majorities share a member";
that is a name, not a likeness.

## The new content the reviser reported

**1. Grafana's report and the one-second sum.** The post gives no election
timeout or heartbeat setting for its cluster; the only timeout it shows is a
client dial timeout in a code change. So "It does not give that cluster's
timeout setting" is supported. The conclusion drawn from it is too strong. Not
knowing the setting means the two figures cannot be compared. It does not show
they agree: if that cluster ran the defaults, ten seconds is ten times the sum.
Fix G1, and the matching ledger line, G2.

**2. Cloudflare, "The report does not say why two healthy members stalled".**
The report does give a reason of a kind: the elections "resulted in ties" that
promoted no leader the cut-off member could reach, and elections block writes
until resolved. It does not explain how one member's elections stopped a leader
that still had a majority. The page reports the second half of that reason and
then says no reason is given. Fix CF1 says what the report does say.

The guess that follows is labelled twice, as "Our guess" on the page and in the
ledger with "we do not know that it is what happened". It holds. A candidate
adds one to its term (5.2); any machine that sees a larger term adopts it, and
a leader that does so steps down (5.1). Section 6 of the paper describes this
very effect for servers removed from a cluster: their vote requests carry new
term numbers and make the current leader "revert to follower state". The
report's own detail fits: the third member "repeatedly voted for" the old
leader, which means the old leader was repeatedly a candidate. One step is left
unsaid on the page: the cut-off member could not reach the leader, so the
larger term reached it through the third member. No change needed.

**3. Roblox.** "A slow follower in a minority is not waited for" restates the
page's own rule from Raft 5.3. "The leader is in every write's path, as is
software all members run" fits the report: it describes leaders with the same
latency problem, a cluster that was healthy while certain servers were not
leader, and a streaming feature switched off on all Consul systems. Listed in
"Our own reasoning". The heading "It keeps deciding, too slowly to use" holds:
writes completed, at a median of 2 seconds against a normal under 300 ms, and
the service was down. Listed. "Neither in the protocol's rules" is a fair
description of a Consul feature and a storage library.

**4. "Deterministic means it never uses chance."** Supported. The paper's model
section says a process "acts deterministically" by a transition function, with
the step fixed by the process and the message. Kleppmann, under slide 107,
names the way round the result as a "nondeterministic (randomised)" algorithm.

**5. The skipped step, and D's shorter log.** "The paper's proof, not this
outline, shows that a log without a committed entry always loses the
comparison" is what steps 5 to 7 of the sketch in 5.4.3 establish, by
contradiction and over all later leaders. "Follower D's log is the shorter one"
is true of the picture and decides the vote there, for the reason given above
under the voting rule. The ledger says it "is true of our picture only". Both
hold.

## The cut sentence

The sentence about databases promoting a replica is gone. Nothing on the page
refers back to it: no "promoted", "replica" or "primary" remains in the
Cloudflare section, the self-check or the ledger. "The effects lasted six hours
and 33 minutes" stands on its own and matches the report's opening. The
Cloudflare ledger row gives its use as "The November 2020 incident", which
still covers what the page says. Its access note still counts three timeline
entries, which is what was read. No ledger row lists a use that is gone; one
row lists a use that is now incomplete (L1).

## Claims

Verdicts: S supported, W supported with a wording fix, O own inference that is
labelled or plainly framed and holds. Fix codes refer to the next section.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A change is final once its leader has it on a majority | Summary, short version | S | Raft 5.3 | |
| 2 | A timeout can wrongly blame a healthy leader when the network slows | In plain words | S | Kleppmann, text under slide 109 | |
| 3 | Lamport: values proposed, exactly one picked | In plain words | S | Lamport, section 2.1 | |
| 4 | One log entry per command | In plain words | S | Raft 5.3 | |
| 5 | Picture 1: counts, holders and the line | Picture 1, alt text, description | O | Recounted in the SVG; Raft 5.3 | |
| 6 | Picture 1 is our own drawing | Caption, ledger | S | Raft Figure 6, viewed | |
| 7 | Google's book: leader election the same problem; locking another | In plain words | S | Google ch. 23, on leader election and on versions of consensus | |
| 8 | At most one value each means no two values on a majority | How it works | S | Lamport, section 2.2 | |
| 9 | An election opens each term | A term has... | S | Raft 5.1 | |
| 10 | Usually one timer runs out first and that machine leads | A term has... | S | Raft 5.2 | |
| 11 | Kleppmann's notes say what this gives | An old leader... | S | Kleppmann, slide 109 | |
| 12 | A smaller-term request is turned down; the reply carries the receiver's term | An old leader... | S | Raft 5.1 and Figure 2 summary | |
| 13 | The paper likens terms to a logical clock | An old leader... | S | Raft 5.1 | |
| 14 | The leader resends for as long as needed | An entry is committed... | S | Raft 5.3, "indefinitely" | |
| 15 | etcd: uncommitted entries may be rewritten; committed ones survive | An entry is committed... | S | etcd failure modes, leader failure | |
| 16 | The check: refuse, retry from further back, delete and take the leader's | An entry is committed... | S | Raft 5.3 | |
| 17 | The paper shows the shared machine refuses such a candidate | A new leader... | S | Raft 5.4.1, 5.4.3 | |
| 18 | Picture 2: who votes, who refuses, 2 of 3 | Picture 2 | O | Raft 5.2, 5.4.1; see above | |
| 19 | Picture 2: alt text, description and caption match the drawing | Picture 2 | S | The SVG | |
| 20 | Picture 2 is our own drawing | Caption, ledger | S | Raft Figure 9 and Kleppmann slide 108, viewed | |
| 21 | In the picture D's log is the shorter one, so the refusal is plain | A new leader... | O | Holds; listed in the ledger | |
| 22 | The proof, not the outline, shows such a log always loses | A new leader... | S | Raft 5.4.3, steps 5 to 7 | |
| 23 | Safety is kept whatever the timing | It never decides wrongly... | S | Raft 2 | |
| 24 | Liveness only with more than half up, connected and reachable | It never decides wrongly... | S | Raft 2 | |
| 25 | Liveness cannot be promised; the theorem says why | It never decides wrongly... | S | Fischer, Lynch and Paterson, introduction and theorem | |
| 26 | Deterministic means it never uses chance | It never decides wrongly... | S | Same paper, model section; Kleppmann under slide 107 | |
| 27 | The authors: this does not rule out solving it in practice | It never decides wrongly... | S | Same paper, conclusion | |
| 28 | Lamport: a reliable election needs chance or a clock | It never decides wrongly... | S | Lamport, section 2.4 | |
| 29 | etcd: every request reaches the disks of a majority | What it costs | S | etcd hardware, disks | |
| 30 | What the leader can send limits the group | What it costs | S | Google ch. 23, stable leaders | |
| 31 | etcd advises against more than seven members; more machines per write | What it costs | S | etcd FAQ, cluster size | |
| 32 | In an election etcd processes no writes | What it costs | S | etcd failure modes | |
| 33 | Google's book: rely on an implementation proven and tested | What it costs | S | Google ch. 23, two passages | |
| 34 | Chubby: elections of 6, 4 and up to 30 s | Rough numbers | S | Chubby paper, section 2.2, read at Google's archive address | |
| 35 | One production report of an etcd failover says about 10 seconds | Rough numbers | S | Grafana's post | |
| 36 | That report does not give the cluster's timeout setting | Rough numbers | S | Grafana's post, whole text | |
| 37 | So the two figures do not conflict | Rough numbers, ledger | W | Does not follow; see above | G1, G2 |
| 38 | A round trip in a data centre takes about a millisecond | Rough numbers | S | Google ch. 23, network latency | |
| 39 | Raft site: gets no further, with the quoted words | How it fails | S | Raft site, opening | |
| 40 | Consul: a person usually has to step in | How it fails | S | Consul page, quorum | |
| 41 | One of the three etcd members Cloudflare names | How it fails | S | Cloudflare, 14:44 entry | |
| 42 | Election after election; who backed whom | How it fails | S | Cloudflare, 14:44 entry | |
| 43 | Read-only until the switch recovered six minutes later | How it fails | S | Cloudflare, 14:43 and 14:44 entries | |
| 44 | The report does not say why two healthy members stalled | How it fails | W | The report says the elections ended in ties | CF1 |
| 45 | Our guess: the term rose, and a leader shown a larger term steps down | How it fails, ledger | O | Raft 5.1, 5.2 and 6; labelled; holds | |
| 46 | Heading: it keeps deciding, too slowly to use | How it fails | O | Roblox, timeline; listed | |
| 47 | Five voters used by many systems; no lost majority reported; 300 ms to 2 s | How it fails | S | Roblox, background and timeline | |
| 48 | Two causes, neither in the protocol's rules | How it fails | S | Roblox, summary and root causes | |
| 49 | That fits the rule on a slow minority; the leader and shared software are in every write's path | How it fails | O | Raft 5.3; Roblox on slow leaders; listed | |
| 50 | How it shows: write times climb, no majority lost | How it fails | O | Listed; follows from 46 and 47 | |
| 51 | A timed-out write after a leader change may or may not be committed | How it fails | O | Reordered only; listed | |
| 52 | A Raft leader must already have an up-to-date log; a Paxos leader fills in after | Going deeper | S | Howard and Mortier, abstract | |
| 53 | The rule, in quotation marks | Going deeper | S | Raft 5.3, exact | |
| 54 | Raft checks with a majority by heartbeat; a lease's safety hangs on clocks | Going deeper | S | Raft 8 | |
| 55 | Self-check 3, as reworded | Check yourself | O | Cloudflare's case generalised; holds | |
| 56 | Kleppmann chapter 6, about 10 pages | Read next | S | Contents: pages 56 to 65 | |
| 57 | The Paxos Made Live link opens the paper | Read next, ledger | S | Answers with a 16-page PDF | |
| 58 | Ledger, Kleppmann row: "a timeout wrongly blaming a healthy leader" | Ledger | S | Matches the page | |
| 59 | Ledger, Chubby row: "Elections of 6 and 4 seconds" | Ledger | W | The page now also gives up to 30 s | L1 |
| 60 | "Our own reasoning" bullets each match something on the page | Ledger | S | Read against the page, bullet by bullet | |
| 61 | Nothing refers to the cut sentence | Page, ledger | S | See above | |

## Fixes

Each replacement is no longer than the text it replaces. None blocks.

**G1. Rough numbers.** Replace

> so the two do not conflict: ours is arithmetic
> on defaults, theirs is one event.

with

> so they cannot be compared: ours is arithmetic on defaults, theirs one event.

**G2. Ledger, "Our own reasoning".** Replace

> Also that
> this does not conflict with Grafana's ten seconds.

with

> Also that it cannot be set against Grafana's ten seconds.

**CF1. Cloudflare.** Replace

> The report does not say why two healthy members stalled.

with

> The report says only that the elections ended in ties.

The ledger bullet "The guess at why Cloudflare's two healthy members stalled"
can stay: the guess is still ours and the report still does not give it.

**L1. Ledger, Chubby row.** Replace "Elections of 6 and 4 seconds" with
"Election times, up to 30 s".

**Optional.** "By its account" follows two sentences whose subject is a cluster
member, so "its" can be read as the member's. Replace "By its account, the
cut-off member called" with "Cloudflare says the cut-off member called".

## Ledger findings

- Access levels were not changed by the revision and still match the research
  log.
- Nothing changed rests on `model memory` or `secondary summary`. No talk or
  video is implied to have been watched.
- "Our own reasoning" now lists each new piece of reasoning: naming the skipped
  step, D's shorter log, the sum against Grafana's figure, the guess about
  Cloudflare, and the heading and reading of Roblox. The "fencing" bullet is
  gone.
- "The three pictures" as our own now holds for all three.
- "Pictures inside the sources were not seen" remains the writer's statement.
  Fact checkers have viewed three as rendered pages: Figures 6 and 9 of the
  Raft paper and slide 108 of Kleppmann's notes, in round 1 and again in this
  round. The ledger may say so.
- This check read one passage beyond the log, without changing a level: in the
  Raft paper, the paragraph of section 6 on removed servers disrupting a
  cluster. The ledger records only "the start of 6".
- The Chubby row links Google's publication page. The paper was read for this
  check at Google's archive address, which answered with the PDF. The
  publication page links a PDF too, so the row is honest as it stands.

## Link findings

Every outside link on the page was requested and resolved: 19 addresses. Two
redirect to the same document at a new address, as in round 1: the Consul page
and the Roblox post. The new Paxos Made Live address redirects to Google's
static file host and returns the 16-page paper. The three internal links and
the three picture files exist.

## What was not checked, and why

- Unchanged text, by the scope of this round.
- The two pictures as rendered images. They were read as SVG source; text
  widths were estimated from the coordinates, not seen.
- `old-leader-refused.svg`, which the revision did not change.
- Whether Cloudflare's cluster ran with etcd's pre-vote option, and what
  election timeout Grafana's cluster used. Neither report says. The page
  asserts neither.
