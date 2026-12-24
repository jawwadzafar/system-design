# Comprehension review, round 2: design-method

**Verdict: PASS.** Blocking confusions: 0. The arithmetic in the worked example all follows from figures stated on the page, and no load exceeds a stated limit without the page dealing with it.

Read: the page file and phone screenshots 01 to 16 (light). Nothing else.

## Short answer restated

Start with the simplest design that could work, everything on one machine, and compare your estimates with its limits to find what runs out first. Change one thing to remove that one problem and compare again; when nothing breaks, look at failure, operation and cost, and record each decision with the number that forced it and what you rejected.

That matches the page.

## Worked example: arithmetic check

Every figure checked by hand. Source of each figure is stated on the page (assumed, supposed, or derived).

| Figure on the page | Where it comes from | My result | OK? |
|---|---|---|---|
| scans/s 116 | 1M parcels x 10 scans = 10,000,000 / 86,400 | 115.7 | yes |
| lookups/s 231 | 20,000,000 / 86,400 | 231.5 | yes |
| both 347 | 116 + 231 | 347 | yes |
| peak 3,470 | 347 x 10 (ten times, from step 4) | 3,470 | yes |
| stored/day 2 GB | 10,000,000 x 200 B (200 B supposed) | 2e9 B | yes |
| stored/yr 730 GB | 2 x 365 | 730 | yes |
| disk 5.5 years | 4,000 GB (supposed) / 730 | 5.48 | yes |
| average 8.6 times under | 3,000 (supposed) / 347 | 8.65 | yes |
| peak 1.16 times over | 3,470 / 3,000 | 1.157 | yes |
| peak scans 1,160; lookups 2,310 | 116 x 10; 231 x 10 | 1,160; 2,310 (sum 3,470) | yes |
| one copy carries 3,470 | 1,160 applied scans + 2,310 lookups | 3,470 | yes |
| each of two copies 2,315 | 1,160 + 2,310 / 2 | 2,315 | yes |
| copy 1.3 times under | 3,000 / 2,315 | 1.296 | yes |
| machine 1 2.6 times under | 3,000 / 1,160 | 2.586 | yes |
| 116 scans per second of lag, 1,160 at peak | scan rate, average and peak | same | yes |
| standby 1,160 under 3,000 | applies scans only | same | yes |
| nightly backup: a day is 10,000,000 scans | 1M x 10 | same | yes |
| four machines | 1 + 2 copies + standby | 4 | yes |

Loads against limits: the only load over a limit is design 1 at the peak (3,470 against 3,000), and iteration 1 exists to remove it. After iteration 1 and 2 every machine is under 3,000, and the page says the margins are thin and need a load test.

Picture against text: the three-designs picture shows 3,470 against 3,000, machine 1 at 1,160, each copy at 2,315, "both under 3,000", and 116 scans at risk per second of lag. All agree with the text.

One figure is not derived: "decide by year 4" in the record (see confusion 6). It does not contradict anything.

## Blocking confusions

None.

## Non-blocking confusions (page order, six at most)

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | How to do it, and after | "Go back to 5", "which step 5 taught", "Step 7 is the wider sweep", "Step 4 found no trustworthy general figure", "Steps 7 and 8 of this path" | Two numberings collide. The method's own list is numbered 1 to 8, and the path's steps are also cited by number. "Step 4 found no trustworthy general figure" comes directly after a list whose item 4 is "Sketch". I had to work out each time which "step" was meant. | slowing |
| 2 | Worked example, design 1 | "The disk is not first. Requests at the peak are." | How-to step 5 says failure targets are checked inside the loop. Design 1 already fails "an accepted scan is not lost" (one disk dies, everything is gone), but the page does not check it here and only raises it after iteration 1. I could not tell how to order a capacity failure against a failure-target failure on my own system, or whether design 1 was checked for loss at all. | slowing |
| 3 | Worked example, after iteration 1 | "Every comparison now passes at the peak, so this loop ends." followed by "Iteration 2" | The loop is said to end, then another iteration follows. I guessed "comparisons" meant capacity only. It reads as a contradiction with "Targets about failure are checked here too, inside the loop". | slowing |
| 4 | Worked example, design 1 | "Both gaps are under ten times, so by step 4 neither is settled; find out the peak first." | The rule being applied (a gap inside ten times is not trustworthy) is never restated on this page. "Both" was ambiguous for a moment: three lines sit above it (disk, average, peak). | slowing |
| 5 | Worked example, iteration 2 | "a fourth machine must store each scan before the tracker replies" | The method says prefer the change that adds least. Why not have one of the two existing copies store each scan before the reply, adding no machine? The next sentences hint at the reason (lookups must not delay scans) but the alternative is not named or listed under "Rejected". | slowing |
| 6 | Worked example, record | "disk full in 5.5 years; decide by year 4" | Where year 4 comes from is not said. Also the worked example never estimates bytes sent, which how-to step 3 asks for, and does not say it is skipping it. | minor |

Further rough edge, not counted: the standby entry's "Costs" omits the cost named in "Examine" (scans are refused while the standby is unreachable).

## Terms used before explained, or never explained

- "the six questions of step 1": not restated; I took it as taught earlier.
- "the handout": introduced in how-to step 2 as "a handout from Google's design workshop"; fine after that.
- "splitting the data across machines", "cache", "queue": glossed in a phrase each, deferred to later steps. Acceptable.
- Defined at first use and clear: bottleneck, load test, runway, replica, standby.

## Check yourself

1. My answer: frame; list operations and follow the data; estimate; sketch on one machine; compare with limits and find what breaks first; change one thing and repeat; examine failure, operation, cost; record. Matches.
2. My answer: no. Ten times 15 is 150 a second against 2,000, about 13 times under, so nothing forces a split. Keep one database, log the split as rejected with the write rate that would reopen it. Matches.
3. My answer: time. The comparison showed the data fit but gave no growth rate or date for reaching the limit; write how long until each limit and plan the change before it. Matches.

## Pictures

- Design loop: a flow from frame to record, with a blue loop between "compare" and "change one thing" and a "nothing breaks" exit down the left side. Readable at phone width. Clear.
- Three designs: three stacked designs, added parts outlined in blue, the forcing number on each arrow between designs. Readable at phone width; numbers match the text. It does not show where lookups enter, which I did not miss.

Neither picture is blank or clipped in the screenshots.

## Where I would stop

After the record in the worked example. What I had by then was complete: the loop, where a request limit comes from, the log format, and one full run with numbers. "Where it goes wrong" was followable throughout. The page has no "Going deeper" section.

## Layers

Everything from the top through "Where it goes wrong" could be followed. I could carry out the method on my own system, with the one hesitation in confusions 2 and 3: when to check the failure targets relative to the capacity comparisons.

## Three changes that would help most

1. Say in design 1 that the loss target is also failing, and say how to order it against the capacity failure; then reword "so this loop ends" so it does not contradict iteration 2.
2. Separate the two step numberings, for example by naming path steps by title or always writing "path step 4".
3. In iteration 2, name the cheaper alternative (make an existing copy store each scan before the reply) and say why it was rejected; add it to the record.
