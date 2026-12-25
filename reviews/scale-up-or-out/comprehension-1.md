**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/scale-up-or-out.md` (step 29).
Read: the page, its three SVGs, and phone screenshots 01 to 13 light (14 does not
exist) plus 02, 03, 04 and 06 dark. Nothing else.

No blocking confusion from the top through "How it fails". Seven slowing
findings, listed below. The page can be followed, but the "twice the size" rule
is the weakest part: I could apply it, yet I could not say exactly when the
split starts or which size to buy.

## Short answer restated (without looking)

Put the parts that keep no data, such as application servers, on several
identical machines, and keep the database on one machine that you replace with
a bigger one as it fills, starting to split the database once no machine twice
its size can be had. Before doing either, check that what has run out is really
hardware and not requests waiting on some shared thing.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "check that what is full is hardware" | On first read, "full" has not been introduced and I did not know what else could be full. It only made sense after "First: check that hardware is what is full". | minor |
| 2 | In plain words / decision picture | "state, meaning data that a later request will need and that only one machine has" against question 2, "Does the part that is full keep data of its own?" | My application servers keep sessions in memory. By the page's own definition that is state, so question 2 answers "yes" and the picture sends me to "scale up" or even "start the split". The table only has a row for application servers "that keep nothing between requests". The fix (move sessions to a shared store, then scale out) is only in "What it costs", as a cost, not as a step. Nothing in "When to choose what" tells me what to do with a stateful application server. | slowing |
| 3 | Scale the database up | "a machine twice the size of yours" | Size of what: cores, memory, disk? I assumed "the resource that is full", and self-check 2 uses vCPUs, but the page never says. | slowing |
| 4 | Scale the database up | "If yes, move to a bigger machine." | Which one: the next size, the one twice mine, or the largest? Self-check 2 seems to assume 128 of an available 192, but does not say so. | slowing |
| 5 | Short answer vs body vs self-check 2 | "Start splitting the database when no machine twice the size of yours is left" / "Each time the database fills, ask..." / "Next time the answer changes ... Start the split then." | When does the split start? The short answer reads as: the moment I land on a machine with no double above it (in self-check 2, immediately after moving to 128). The body and the self-check say: the next time it fills. Given the page says a split takes years, the difference matters and I could not tell which is meant. | slowing |
| 6 | Scale the database up | "If one last size remains, take it only to buy time." | This sits after "If no, start the split now", so the "no" branch has two actions (start the split and also take the last size). The picture shows only "Start the split", and self-check 2's answer does not mention taking 192 when 128 fills. I had to work out that both happen. | minor |
| 7 | Scale the database up | "First send the reads that can be slightly old to read replicas." | The previous step was about adding replicas, and here they appear only after the sizes run out, as part of "the split". I could not tell whether replicas are meant to wait until then, or whether I may already have them. Also the page never says why "twice" and not any bigger size; it says it is a rule of thumb but gives no reasoning for it. | slowing |
| 8 | Scale the database up | "The reason to start early is how long a split takes: see Slack's account" | Slack's account gives a start year (2017) and "By December 2020 ... 99%". I had to subtract to get "more than three years", and the account never says that length is the point. Slack was also already divided by customer ("thousands of such servers"), so it is a re-split, not a first split; I had to re-read to see what lesson carries over. | slowing |
| 9 | Scale the database up | "divide the data itself, which is the next step on the path" | The rendered page's footer says the next step is step 32, "How fresh do reads need to be?", with the sharding step "not written yet". Small mismatch between text and page chrome. | minor |
| 10 | What it costs | "A top size, and conditions near it." ... "Google Cloud says its two largest series cannot be moved to other hardware while running." | I do not know why I should care that a machine cannot be moved while running, or who would move it. "Conditions near it" is vague, and "series" is a new word next to "family". The consequence for me is not stated. | slowing |
| 11 | What it costs / Rough numbers | "price is proportional to size except at the very top" | The page shows the arithmetic but does not draw the conclusion for the decision: I take it to mean that money does not decide between up and out until the top sizes. That is my guess. | minor |
| 12 | Rough numbers | "Suppose 5% of the work cannot be divided." | The table told me application servers scale out because "any machine can serve any request". Now 64 machines do 15 times the work. I could not tell whether this applies to my stateless application servers, and what the undividable 5% would be in a real system (the database they share?). The numbers are not tied back to the decision. | slowing |
| 13 | Rough numbers | "Take 0.001 for it" ... "With 31 machines: 31 ÷ (1 + 1.5 + 0.93)" | 0.001 of what is not said (the chart says 0.1% per pair). The 1.5 and 0.93 appear without the multiplication shown, unlike the paragraph above. Why 31 is chosen is not said in the text; only the chart shows it is the peak. I got there on a second read. | minor |
| 14 | How it fails, Roblox | "The report says contention got worse on the larger machines" | Why more cores make waiting on one shared thing worse is asserted, not explained. "one shared channel inside the software" is vague, though I could follow the point. | minor |
| 15 | How it fails, Kinesis | "AWS's first remedy was to move to larger servers, so that the fleet needs fewer of them." | These are front-end servers, the kind the table says to scale out, and the remedy was to scale them up. The page does not comment on that, so it reads as an unexplained exception to the rule. | minor |
| 16 | Check yourself, 3 | "The part that was full was the database, not the application servers" | The first check as taught is "which resource on the machine is full, or is it contention". This question tests "which part of the system is full", which the page never states as a step in so many words. I answered it correctly, but the lesson is implied, not taught. | minor |
| 17 | What you can do now | "Work out how much more work extra machines do when part of the work cannot be divided." | No self-check question tests this, so the box's advice ("the Check yourself questions show where to re-read") does not hold for it. | minor |

## Terms used before explained, or never explained

- "splitting the database" (short answer): used before the page links it to partitioning in "In plain words".
- "primary" ("one primary taking nearly all the load", "made it the primary"): never explained here; not in "Before you read" as worded. I assume the replicas step taught it.
- "database clusters" / "cluster": never explained.
- "partitioning": said to be already met, but not listed in "Before you read".
- "Gunther ... whose scalability law you met": said to be already met, but "Before you read" only promises "a limit, set by the resource that fills first".
- "availability" ("the highest availability"): never explained.
- "series" (Google Cloud), next to the defined "family": never explained.
- "GiB": never explained (I can guess).
- "memory-optimised tables": odd phrase; I took "tables" to mean documentation tables.
- "tuned" (self-check 2): I took it to mean contention has been ruled out; not said.
- Going deeper only: "Auto Scaling group", "copies", "graph computation", "edges".

## Self-check: my answers before opening

1. Scale out the parts that keep nothing between requests; scale the database up first and split it once no machine twice its size is left; check first that hardware is what is full. **Matches.**
2. Processor full means hardware; it holds data; twice 64 is 128 and 192 is on offer, so scale up. After that no double is left, so the split has to begin. **Matches**, with two doubts: I was unsure whether to buy 128 or 192, and whether the split starts on arriving at 128 or when 128 fills (the answer says the latter; the short answer reads as the former).
3. The database was what was full, so more application servers had nothing to give; check what is full first, then scale the database up if a double exists. **Matches.**

## Pictures

- **Scaling up and scaling out** (`up-or-out.svg`): one machine becoming a bigger one, against a load balancer feeding three machines. Readable at phone width in light and dark. Rough edge: the arrow on the left means "is replaced by" and the arrows on the right mean "sends requests to"; for a second the left looked like a machine forwarding work to a bigger one.
- **Three questions** (`three-questions.svg`): a flowchart of three questions with four outcomes. Readable in light and dark; all text legible, dashed amber box visible in both. It shows the same decision as the text, without "take the last size to buy time".
- **Gain from more machines** (`gain-from-more-machines.svg`): two curves below a dashed proportional line; one flattens under 20 times, one peaks at 31 machines and falls. Readable in light and dark; labels do not collide. The in-picture note and the italic caption directly under it say the same thing twice.
- **Table** (three columns): fits the phone width in light and dark with no sideways scroll.

No picture is blank or unreadable in the screenshots.

## Do the short answer, table, picture and self-check answers agree?

Yes on the instruction itself. All four say: check that hardware is full first
(otherwise neither move); scale out what keeps no data; scale the database up;
split when no machine twice the size is on offer. No two of them contradict.

Differences that are omissions or loose wording, not contradictions:

- **Timing of the split.** Short answer: "when no machine twice the size of yours is left". Body, picture and self-check 2: ask the question each time the database fills. These can give different start dates (finding 5).
- **The last size.** "Take it only to buy time" is in the body only; the picture, the table and self-check 2 leave it out.
- **Replicas.** The picture and body put "replicas for reads that can be old" inside "start the split"; the short answer and self-check answers say only "split".
- **Table.** It has no row for the split, and its third row is a situation, not a "part", under a column headed "The part that is full".
- **Stateful application servers.** The table covers only stateless ones; the picture's question 2 would route a stateful one to scale up (finding 2).

## Where I would stop

After "The decision in one picture". By then I had the whole decision and it is
consistent with everything after it. I would skim "What it costs" and "Rough
numbers" for the bold lead-ins, read the three failure stories, and stop at
"Going deeper".

## Layers

I could follow everything down to and including "How it fails". "Rough numbers"
needed one re-read (findings 12, 13). "Going deeper" lost me at "A good scaling
curve is not speed": "a system can scale well because it carries overhead that
divides well" I read three times and can only half explain. "The two penalties
of Gunther's law" (in Sources) are never named as two penalties in the body.

## The three changes that would help most

1. Pin down the "twice the size" rule: twice in which measure, which size to buy when a double exists, and whether the split starts on reaching the last doubling or the next time the machine fills. Make the short answer, body and self-check 2 say it the same way, including what happens to the last size.
2. Say in "When to choose what" what to do with an application server that does keep state (sessions in memory), so question 2 of the picture cannot send it down the database branch.
3. Tie "Rough numbers" back to the decision: what the undividable share is for stateless application servers, why 31 is the machine count shown, and what proportional pricing means for choosing between the moves. State plainly how long Slack's split took where the page points to it.
