# Fact check 2: scale-up-or-out

**Verdict: PASS**

No claim in the changed text is `not supported` and none is `could not
verify`. Seven wording fixes are listed; they do not block, but the first two
should be made before publishing. Round 1's fixes F1 to F5 and F7 to F14 are
all applied as worded. The chart was redrawn, which was the alternative
round 1 offered for F6.

Checked on 2026-12-25 by a fresh checker. Scope: what
`changes-after-round-1.diff` changed, the ledger, and the "Our own reasoning"
list. Unchanged text was not re-checked. Sources opened again for this round:
the Twelve-Factor "Processes" page, Gunther's paper (text, and page 2 rendered
to see Figure 1), Slack's Vitess post, Google Cloud's memory-optimised page,
and AWS's Kinesis summary. The robots file of each host was read first; none
refuses AI clients or the paths fetched (one host has no robots file). The
three company sources the notes record as refused were not opened.

## Counts

| Verdict | Claims |
|---|---|
| supported | 33 |
| supported with a wording fix | 4 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 9 |
| own inference, holds, with a wording fix | 3 |
| Total | 49 |

## Fixes, most important first

Each fix is no longer than the text it replaces.

**W1. The chart's form is not ours alone (claim 22, ledger list).** Gunther's
Figure 1 draws the same two curves and a horizontal line at the first curve's
limit. Round 1's description of that figure missed the horizontal line, so the
redraw swapped one element of his figure (the proportional line) for another
(the limit line). The values and the range are ours. See "Likeness to
sources".

- Replace: `- The chart's form: its two curves, its range of 1 to 50 machines and its dashed line at 10 times. The formulas are Gunther's. His paper has a figure of its own, which we had not seen when we drew ours.`
- With: `- The chart's values and its range of 1 to 50 machines. The formulas are Gunther's. His Figure 1 also draws both curves and the first one's limit; we had not seen it when we drew ours.`

**W2. "A later step" lost its meaning in the cut (claims 42 and 46).** The
round 1 text said dividing the data "is the next step on the path". The words
"on the path" were cut. What is left reads as "start the split, but divide the
data later", which contradicts the short answer, the picture and self-check 1,
all of which say to start dividing the data.

- Replace: `Start the split that day; dividing the data is a later step.`
- With: `Start the split that day; a later step shows how.`

**W3. Gunther's table (claim 25).** The table's first class is headed "Ideal
concurrency" and lists read-only queries in it: ideal, not near it. Its
worst-case class lists "Updating database records" and, as a separate line,
tasks on shared-writable data. The page merges the two lines.

- Replace: `near the ideal and updates to shared database records`
- With: `in its ideal class and updates to database records`
- Replace (ledger row): `which work is near the ideal and which`
- With: `which work is ideal and which`

**W4. Twelve-Factor on sessions (claim 24).** The page calls such a store "a
good candidate" for session data. That is a suggestion; "sends" is firmer than
the source.

- Replace: `and sends it to a store whose entries expire`
- With: `and suggests a store whose entries expire`

**W5. Kinesis times lost their time zone (claim 29).** The cut removed
"Pacific time". AWS gives both times in PST.

- Replace: `ran from 5:15 in the morning to 10:23 that night`
- With: `ran from 5:15 AM to 10:23 PM Pacific time`

**W6. What stops a machine that cannot be moved (claim 36).** The reasoning
holds, and Google's page confirms it: its maintenance table for both series
gives the behaviour as "Restart in place". The same page says some lightweight
upgrades are not disruptive, so "work on that hardware" is wider than the
source.

- Replace: `work on that hardware stops them`
- With: `host maintenance restarts them`
- Replace (ledger list): `- That work on the hardware beneath a machine that cannot be moved stops it.`
- With: `- That host maintenance restarts a machine that cannot be moved.`

**W7. Which remaining size (claim 42).** The body says to move to "a larger
size"; the picture, its alt text and its description say "the largest size".
Self-check 2 follows the picture.

- Replace: `If a larger size is left, move to it too, only to carry the load meanwhile.`
- With: `If a larger size is left, move to the largest, only to carry the load.`

## Round 1 fixes, one by one

| Fix | Applied as worded? | Where |
|---|---|---|
| F1 | Yes, both parts: `2,064 vCPUs and 49,152 GiB` in the text; `six families` and the new instance in the ledger row | What it costs; ledger |
| F2 | Yes | How it fails, Roblox |
| F3 | Yes | How it fails, Roblox |
| F4 | Yes | How it fails, Roblox |
| F5 | Yes | How it fails, Roblox |
| F6 | The note in the picture is as worded. The caption took the alternative round 1 allowed: new parameters and a redraw. See claims 16 to 22 | Chart, caption |
| F7 | Yes; the ledger row also gained "two for staging" | When to choose; ledger |
| F8 | Yes | When to choose |
| F9 | Yes | How it fails, Slack |
| F10 | Yes, both parts | How it fails, Kinesis |
| F11 | Yes | How it fails, Kinesis |
| F12 | Yes | What it costs |
| F13 | Yes | Ledger preamble |
| F14 | Yes | Ledger, first row |

## Claims

"RN" is "Rough numbers", "HIF" is "How it fails".

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The diff is of this page and its three pictures only, and its "after" side is what the files now hold | Diff | supported | Four file headers: the page and three SVGs. All 454 added or kept lines are present in the current files | |
| 2 | F1 applied | What it costs; ledger | supported | See table above | |
| 3 | F2 applied | HIF | supported | | |
| 4 | F3 applied | HIF | supported | | |
| 5 | F4 applied | HIF | supported | | |
| 6 | F5 applied | HIF | supported | | |
| 7 | F6: picture note says the values are ours, illustrative, not measured | Chart | supported | Note reads "Our illustrative values. Not measured." | |
| 8 | F7 applied | When to choose | supported | | |
| 9 | F8 applied | When to choose | supported | | |
| 10 | F9 applied | HIF | supported | | |
| 11 | F10 applied, both sentences | HIF | supported | | |
| 12 | F11 applied | HIF | supported | | |
| 13 | F12 applied | What it costs | supported | | |
| 14 | F13 applied | Ledger | supported | | |
| 15 | F14 applied | Ledger | supported | | |
| 16 | First curve: n ÷ (1 + 0.1 × (n − 1)); 0.1 × 49 = 4.9; 50 ÷ 5.9 = 8.5; never passes 1 ÷ 0.1 = 10 | RN, chart | supported | Gunther, equations 2 and 3. Redone: 8.475; limit 10 | |
| 17 | Second curve peaks at 15 machines at 4.6 times, and gives 3.2 at 50 | RN, chart, alt text | supported | Gunther, equations 5 and 6. Peak formula: √(0.9 ÷ 0.004) = 15 exactly. Values at 12 to 18 machines: 4.566, 4.603, 4.624, 4.630, 4.624, 4.610, 4.587. At 50: 3.185 | |
| 18 | 0.1 × 14 = 1.4; 0.004 × 15 × 14 = 0.84; 15 ÷ 3.24 = 4.6; 0.004 × 50 × 49 = 9.8; 50 ÷ 15.7 = 3.2 | RN | supported | Redone: 4.630 and 3.185 | |
| 19 | The SVG: axes 1 to 50 and 0 to 10 times, two curves, a dashed line at 10, labels 8.5, 4.6 and 3.2 | Chart | supported | All 52 plotted points (26 a curve, at 1 to 8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 42, 45, 48 and 50 machines) recomputed from the coordinates: each within 0.05 of a pixel of the formula. The dashed line sits at the 10 times tick. The three dots sit on their curves | |
| 20 | Alt text, SVG description, key and caption agree with the numbers and say the values are illustrative, ours and not measured | RN, chart | supported | "0.4%" in the key and description equals 0.004. The alt text says "our own illustrative values"; the caption "Our illustrative values, not measured" | |
| 21 | The two parameters, a tenth and 0.004, are our own | RN, ledger list | own inference | Labelled. They differ from what Gunther's Figure 1 appears to use (about 0.05 and 0.001, by round 1's reading). The paper prints no values | |
| 22 | The chart's form is ours: two curves, range 1 to 50, dashed line at 10 | Ledger list | supported with a wording fix | The range is ours. Both curves and a line at the first curve's limit are also in Gunther's Figure 1. "Not seen when we drew ours" agrees with the research log, which records the paper's figures as unseen | W1 |
| 23 | Self-check answers carry no number that depends on the chart's parameters | Check yourself | supported | None of the three uses them | |
| 24 | Twelve-Factor sends session data to a store whose entries expire | When to choose; ledger | supported with a wording fix | "Processes": session state "is a good candidate for a datastore that offers time-expiration" | W4 |
| 25 | Gunther's table puts read-only queries near the ideal and updates to shared database records under both costs | RN; ledger | supported with a wording fix | Table 1: class A, "Ideal concurrency", lists read-only queries; class D, both parameters above zero, lists "Updating database records" | W3 |
| 26 | Slack's data was already divided by customer before the split | When to choose; ledger | supported | Vitess post, "The beginning": data partitioned by workspace id, all of a workspace's data on one shard | |
| 27 | The split began in 2017 and carried 99% of query load in December 2020 | When to choose | supported | Post dated 1 December 2020: migration "began in 2017"; the new system "now serves 99%" of query load | |
| 28 | After a small addition of servers, every server needed more threads than its configured limit allowed | HIF | supported | Kinesis summary: the new capacity made all servers exceed a thread maximum set by an operating system configuration; the addition is called small | |
| 29 | Errors ran from 5:15 in the morning to 10:23 that night | HIF | supported with a wording fix | Both times are given in PST. The zone was cut | W5 |
| 30 | A restart of thousands of servers, at a few hundred an hour | HIF | supported | "many thousands of servers"; "a few hundred per hour" | |
| 31 | Google Cloud says machines in its two largest lines cannot be moved to other hardware while running | What it costs | supported | X5 and X4 limitations: live migration not supported. X5 runs to 48 TB of memory and X4 to 32 TB, above every other series on the page | |
| 32 | McSherry and colleagues list some overheads: turning data into bytes, and the network | What it costs | supported | Reworded only; round 1's passage stands | |
| 33 | The service that sets up new machines was itself slowed, and many never became ready | Going deeper | supported | A trim of a sentence round 1 checked; nothing new is claimed | |
| 34 | Prices and ratios, reworded: 9.6768 ÷ 0.1008 = 96 = 192 ÷ 2; 48.7444 ÷ (2 × 21.0077) = 1.16 | RN | supported | Numbers unchanged from round 1. Redone: 96.0 and 1.160 | |
| 35 | Slack's split took about three years, by our subtraction | When to choose; ledger list | own inference | Labelled in the text and the list. 2020 − 2017 = 3. "About" claims no more than two year numbers give. The post itself says "exactly three years into this migration", so the figure could be cited to Slack; the page's label is the more cautious | |
| 36 | Work on the hardware under a machine that cannot be moved stops it | What it costs; ledger list | own inference, wording fix | Labelled in both places. Holds: the page's maintenance tables for X5 and X4 give "Restart in place". Lightweight upgrades are described as not disruptive | W6 |
| 37 | Below the top sizes, price does not pick between the moves | RN; ledger list | own inference | Labelled in both places. Holds for what it rests on: where price is proportional to size, two machines of one size rent for the same as one of twice the size. The basis is two families of one provider in one region, which the paragraph and "What it costs" both state | |
| 38 | For servers that keep nothing between requests, the undividable share is what they all call | RN; ledger list | own inference | Labelled in both places. Holds: work that every server sends to one shared service is the part more servers cannot divide | |
| 39 | Why twice: every resize costs a stop or a switch of servers | When to choose; ledger list | own inference | Labelled ("This rule is ours"; "the reason for twice" in the list). The two costs are the ones the page sources to AWS and Let's Encrypt under "What it costs" | |
| 40 | Read replicas are a separate move, outside the rule: they take reads that can be slightly old; every write and every must-be-current read stays | When to choose; ledger list | own inference | Labelled in the list, which credits the read replicas page. Agrees with that page: replicas "add room for reads only"; each read is "slightly old" or "must be current"; every write goes to one server. "At any machine size" is ours and holds | |
| 41 | The table's second row: move sessions to a shared store, then scale out | Table; ledger list | own inference | Labelled in the list. Follows from claim 24 | |
| 42 | The doubling rule is worded the same way everywhere | Short answer, body, picture, alt text, HIF defence, self-check | own inference, wording fix | Labelled. Which resource: body, picture, alt text and self-checks 2 and 3 all say the resource that is full; the short answer, self-check 1 and the HIF defence shorten this to "twice as big", which does not conflict. When the split starts: the first time the database fills with no such machine on offer, everywhere. Two slips: "a later step", and "a larger size" against "the largest size" | W2, W7 |
| 43 | Self-check 2: 2 × 40 = 80, on offer; 2 × 80 = 160, more than 120; split then, and move to 120 meanwhile | Check yourself | own inference | Arithmetic redone: 80 and 160. Follows the rule as the body states it. The answer takes an 80-vCPU size to exist, which the question does not say; under the rule any size of 80 or more up to 120 would do | |
| 44 | Self-check 1 and 3 | Check yourself | own inference | Both follow the page. Answer 3 names the resource ("twice the processor") | |
| 45 | An application server that keeps state gets the same route everywhere it appears | Table, picture, alt text, description, What it costs | own inference, wording fix | Table row 2, the picture's "Scale out" box, its alt text and description, and "Code that keeps nothing" all say: shared store first, then more machines. The short answer and self-check 1 speak only of parts that keep no data; they are silent on this case, not in conflict. No fix beyond W2 and W7 | |
| 46 | Nothing cut for the word budget left a dangling reference | Whole page | supported | Checked each cut: the van breaking down, the spare-machines paragraph, the 16 and 64 machine cases, the Kubernetes ratio rule, "Doubling the fleet doubles each server's count", "thousands of such servers by 2016", "How it shows", "hit limits", "written at Microsoft", "in one region". No remaining sentence points at any of them. The one casualty is "a later step" | W2 |
| 47 | No ledger row lists a use that is gone | Ledger | supported | Kubernetes row lost "the ratio rule". Slack row never listed the 2016 count. Every "Used for" entry still has its sentence on the page | |
| 48 | Read replicas are "the step before this one" | When to choose | supported | Status file: read-replicas is step 28, this page step 29 | |
| 49 | No self-check scenario retells a company incident | Check yourself | supported | Scenario 2 now uses 40, 80 and 120, which match no source; round 1's 64 and 128 are gone. Scenario 3 matches no source | |

## Likeness to sources

**The chart against Gunther's Figure 1.** I rendered page 2 of the paper. The
figure has five elements: a peaked curve (the universal scalability law), a
levelling curve (Amdahl), a straight line (Gustafson), a dashed line for ideal
proportional gain, and a solid horizontal line at the Amdahl limit, which the
caption calls the asymptote. Its axes run to 100 processors and to 20.

Stated plainly:

- **Parameters: ours.** A tenth and 0.004 give a limit of 10 and a peak of 4.6
  at 15. His figure levels towards 20 and peaks near 14 at about 30.
- **Range: ours.** 1 to 50 and 0 to 10, against 0 to 100 and 0 to 20.
- **Form: not distinct from his.** Our chart has three elements and all three
  are in his figure: both curves and a horizontal line at the first curve's
  limit. His has two more. Ours is computed from the formulas, and a limit
  line is the plain way to show a limit, so this is not a copied figure. But
  the ledger list should not count the dashed line among things that are ours
  alone. W1 says what is true: the values and range are ours, and his figure
  draws the same curves and the same kind of line.

The caption and the note in the picture both say the values are illustrative,
ours and not measured.

**Worked numbers.** The 50-machine and 15-machine cases appear in no source
read. The 15 is the peak the formula gives for our parameters.

**The decision picture and the table** are ours. No source read has a
comparable diagram or table.

## Wording that follows a source closely

None found in the changed text. The new sentences were compared with their
sources: "a store whose entries expire" against "a datastore that offers
time-expiration"; "divided by customer" against "partitioned ... by workspace
id"; the Kinesis sentence against AWS's; the Gunther sentence against the
table's headings. "Read-only queries" is the table's own two-word term and is
short enough to stand. F8 and F9 removed the two runs round 1 found.

## Ledger findings

- Access levels match the research log for every row. Nothing was raised or
  lowered in this revision.
- Gunther row: the access cell names sections 1 and 2 but not Table 1, which
  the row now cites. The research log does record the table as read. The
  table is printed on the page after section 2 ends; adding "and table 1" to
  the access cell would make the row exact. Optional.
- Nothing on the page rests on `abstract only`, `secondary summary` or
  `model memory`. No talk is implied to have been watched.
- No figure about any company rests on a refused source.
- Every new item of our own reasoning is in the list: the second table row,
  the whole doubling rule with its reason, replicas outside the rule, the
  three years, the chart, price not choosing, hardware work stopping a
  machine, and the undividable share.
- Read more fully than the log records, by this fact checker on 2026-12-25:
  the "Maintenance experience" sections for the X5 and X4 series on the
  Google Cloud page; Gunther's Figure 1 as an image. Levels stay
  `partial read`.

## Link findings

The revision added no link. The five external addresses opened this round
(Twelve-Factor "Processes", the arXiv PDF, Slack's Vitess post, the Google
Cloud page, the Kinesis summary) answered with the expected document; the
Google Cloud address redirects to another host of the same publisher, whose
robots file permits the fetch. The four internal links point to files that
exist. The other external links were not re-opened; round 1 found all of
them working earlier the same day.

## What I could not check

- Whether the writer had seen Gunther's figure before the redraw. The ledger
  says not, and the research log agrees. Round 1's report described the
  figure in words, so the redraw was made knowing roughly what it shows.
- The parameter values behind Gunther's Figure 1. They are not printed;
  round 1's estimates were read off the image, and I did not refine them.
- The Roblox report, the AWS instance and price tables, and the other sources
  behind F1 to F5 were not opened again. This round confirmed that each fix
  was applied as round 1 worded it.
