# Comprehension review: design-method, round 1

**Verdict: FAIL.** Two blocking confusions, both in the method as a reader would carry it out. The short answer and all three self-check answers came out right, and both pictures read well on a phone. Both blockers are small fixes.

Read: the page file and phone screenshots 01 to 15 (15 ends at the footer). Nothing else.

## Short answer, restated without looking

Start with the simplest design that could work, everything on one machine, and compare your estimates with its limits to find what breaks first. Fix that with one change and compare again; when nothing breaks, look at failure, operation and cost, and write down each decision with the number that forced it and what you rejected.

This matches the page.

## Blocking confusions

| # | Section | Exact words | What I could not do or follow |
|---|---|---|---|
| B1 | How to do it, step 5; Where it goes wrong | "requests against what a test shows"; "that limit is a number you get from a test"; "You notice it when a limit on the page has no test behind it" | I am on a blank page and nothing is built. The page never says where the request limit comes from at that point. The worked example "supposes" a test result, which I cannot do for my own system. I do not know whether to build design 1 and test it before continuing, borrow a figure from a similar system I already run, or write a guess and mark it untested. The page also rules out the guess as a mistake. Step 5 is the centre of the loop, and I cannot carry it out for requests, the one limit that decided the example. |
| B2 | Worked example, Iteration 1 | "Lookups are 231 × 10 = 2,310 of the 3,470 ... a second machine keeps a copy of the database and answers the lookups ... Test both machines again, since each has a new limit." | The only limit I was given for one machine is 1,500 requests a second. The copy now takes 2,310 lookups a second, which is over 1,500. As written, design 2 still fails the comparison that forced it. No new supposed test result is given, so the example never shows a comparison passing. It moves to iteration 2 on a different target. I could not tell whether the change worked, whether a copy that only reads has a higher limit and why, or whether I was meant to add more copies. The exit condition, "until no comparison fails at the peak", is never demonstrated. |

## Non-blocking confusions (the eight most useful)

| # | Section | Exact words | Problem | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | How to do it, step 6 | "Choose the change that removes that one bottleneck or failure." | No guidance on what the candidate changes are or how to choose between them. At step 6 of the path I know no building blocks. In the example the replica appears from nowhere. | slowing (close to blocking) | Add two sentences: name the few moves available (a larger machine, a copy for reads, splitting the data, a cache, a queue), say the building-block steps teach each, and say to prefer the one that adds least. |
| 2 | Step 5 and Iteration 2 | "Check each target too."; "Ask the second target." | The loop is described as numbers against limits. Iteration 2 is really a failure question ("if the first machine's disk dies"), which looks like step 7. I could not tell which failure questions belong inside the loop and which come after it. | slowing | In step 5, say plainly that a target such as "no accepted scan is lost" is checked by asking what one failure would lose, and that this is part of the loop. Say step 7 is the wider sweep after the loop. |
| 3 | Worked example, Record | "Rejected: a larger machine (lookups could still delay scans)" | The simplest single change is rejected for a reason with no number, and no requirement in the framing mentions lookups delaying scans. This breaks the page's own rule and reads as hand-waving. | slowing | Give the rejection a number (for example, a supposed largest machine tested at under 3,470), or state the requirement it protects in the Frame. |
| 4 | Worked example, Record | One entry shown; "Revisit: the disk, in year 4" | There are two changes but one log entry. The template says Revisit is "the number that reopens this", but the disk does not reopen the lookup decision. Year 4 is unexplained when the disk fills in 5.5. | slowing | Show both entries. Make each Revisit the number that reopens that decision. Put the disk date in a separate limits list, with "1.5 years of room" stated. |
| 5 | Step 5 | "Write beside each limit how long until you reach it." | For requests this needs a growth rate. The page never asks for one, and the example gives a date for the disk only. | slowing | Add "estimate growth per year" to step 3, and give the request limit a date in the example. |
| 6 | Why this matters, Segment | Heading "A part whose running cost nobody re-examined"; "listed what that cost them, weaker isolation of faults among it"; "a number is what tells you" | The story does not show that nobody re-examined the cost. The last sentence needed a re-read. It is not said which number would have told Segment when to change. Their split was forced by a fault, not a number. | slowing | Rewrite the sentence as "Merging cost them something too: faults were less isolated." Add one sentence naming the number they could have watched, such as engineer time spent on upkeep. |
| 7 | Worked example | "The two verdicts differ, so by step 4 the peak is the first thing to find out." | "Verdicts" is unexplained, and the rule is step 4's and not restated. I guessed: the average passes, the peak fails, so check the peak is real before paying for it. | slowing | Say that in one plain sentence. |
| 8 | Short version, loop picture, "What you can do now" versus the eight steps | "List the operations and follow the data" | This step is missing from the short version, the picture and the closing summary, but the answer to self-check 1 expects it. In the example, step 2 is what showed lookups were two thirds of the load, so it matters. | minor | Add it to the picture and the short version, or fold it into "Frame" everywhere. |

Smaller rough edges, not counted above:

- Step 1 leans on "the six questions of step 1" and "targets from step 3" without a one-line reminder.
- "Estimates decide the order; tests decide the design" is a heading whose body does not say what "order" means.
- Step 7's "what would a fix cost" does not say a fix of what.
- The page says steps 7 and 8 teach writing and drawing, while the box below says "Next on the path · step 21".

## Terms used before or without explanation

- **standby** (Iteration 2): never defined, and how it differs from the "copy" is not said.
- **quality requirements** (arc42 sentence): not defined here.
- **verdicts** (worked example): used as if it were step 4's term.
- **monitoring designed now** (step 7): what designing monitoring involves is not said.
- **the six questions** (step 1): referenced, not listed.

Defined well where first used: bottleneck, load test, replica, runway.

## Check yourself

1. My answer: frame; list operations and follow the data; estimate; sketch on one machine; compare with limits and find what breaks first; change one thing and repeat; examine failure, operation and cost; record. **Matches.** I nearly dropped "list operations", because the short version and picture omit it.
2. My answer: no. Ten times 15 is 150 a second against a tested 2,000, so nothing forces a split. Keep one database, and log the split as rejected with the write rate that would reopen it. **Matches.**
3. My answer: a date beside the disk limit. They checked that the data fits but not how fast it grows or when it runs out, so no change was planned ahead. **Matches.**

## Pictures

- **Loop diagram** (shot 03): seven boxes top to bottom, with a blue return arrow from "Change one thing" to "Compare" and a left-hand exit line labelled "nothing breaks" to "Examine". Fully readable at phone width. It omits the "list operations" step.
- **Three designs** (shot 08): designs 1, 2 and 3 stacked, each added part outlined in blue, with the forcing number on the arrow between designs. Readable at phone width. The arrow from Machine 1 to Copy has no label saying what flows. Design 2 carries no numbers, which is where B2 shows.

Neither picture is blank or clipped.

## Where I would stop

After "Where it goes wrong". By then I had the full loop and the log format, and it seemed true and honest about its evidence ("argued, not measured"). Stopping after "The short version" also leaves a correct summary.

## Layers

This page has no "How it fails" or "Going deeper"; "Where it goes wrong" stands in. I followed everything through it except B1 and B2. The Sources section is long but clearly reference material.

## The three changes that would help most

1. **Say where the request limit comes from before anything is built (B1).** State the options in step 5: build design 1 and load test it, use a measured figure from a comparable system you run, or write an assumption marked "untested" and name the test that replaces it.
2. **Close the loop in the worked example (B2).** After iteration 1, give supposed test results for both machines and show the comparison passing. Explain why 2,310 lookups on the copy is acceptable against the earlier 1,500, or add a second copy.
3. **Tell the reader how to pick the change, and where failure targets are checked (items 1 and 2).** Name the handful of candidate moves with a pointer to the building-block steps, and say that targets like "none lost" are tested inside the loop by asking what one failure loses.
