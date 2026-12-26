**Verdict: FAIL**

Staff review 1 of `content/decisions/redundancy.md` (with the three pictures and `research/redundancy/`).

## Errors

**E1. The sizing instruction for stateless servers gives a fleet that does not survive.**
"Divide the peak across zones and round up." With N = 12 and three zones, a reader divides 12 by 3, runs 4 per zone, 12 in total, and has 8 after losing a zone. The table and formula above it are right; this sentence contradicts them.
Fix: "Divide N by the number of zones minus one, round up, and run that many in every zone." (N = 10 over 4 zones then gives 4 per zone, 16.)

**E2. "One zone and tested backups" never says where the backups are, and asks only about downtime.**
A reader who can be down for hours runs one zone with backups on a disk or store in that same zone. A fire or flood (the research has europe-west9) takes both, and the outage is permanent. This is the page's own key-ring case. Even with backups elsewhere, everything written since the last backup is gone, and "hours of downtime are acceptable" does not mean that is acceptable.
Affects the short answer, the decision picture (and its alt and desc) and "When to choose what".
Fix: "If you can be down for hours and can lose what was written since the last backup, one zone may do, with tested backups kept outside that zone." In the picture, "backups kept elsewhere".

**E3. The one-writer-and-standby layout does not simply survive a zone, and the page does not say so.**
The reader follows "keep a current copy of your data in a second zone", reads "current" as synchronous with one standby, and the standby's zone fails. The primary is healthy, but every commit waits: the zone failure the layout was meant to survive stops all writes. `content/blocks/replication.md` already says this ("a commit may never complete if the standby it..."; "Stalled writes"). The "One writer with a standby" paragraph mentions only lost writes, and "Slower writes" only latency. The same paragraph says "switch to it when the primary fails" with no warning that a cut link between two zones looks like a failed primary, so automatic promotion can leave two writers (also in the replication page).
Fix, two sentences in that paragraph: "If the primary waits for the standby, losing the standby's zone stalls writes unless you have a second standby or let it stop waiting, and then the copy is no longer current. Before it switches by itself, something must make sure the old primary can no longer take writes."

## Gaps

- **N and headroom.** "The number of servers your peak needs" is not defined. If N is counted at load-test capacity, survivors run at 100% after a zone loss, the brink that the overload page warns about. The same section quotes N + 2 and then recommends a layout with no spare after a zone loss (check question 2 admits it), without saying whether to add the two on top. One sentence: count N at a load you are content to run at during the outage, and add spares on top if a deploy or a second fault must also be survived.
- **Static stability stops at servers.** The standby and the surviving database, caches and connection limits must also carry the full load with a zone gone. A standby rented smaller than the primary is a common way for the switch to fail.
- **The Google numbers.** The design targets (99.9%, 99.99%) and the later example (99.78%, 99.91%) sit apart and are not compared. A reader with a 99.99% target may take "several zones" as meeting it, while the example's two zones allow about 39 minutes, not 4.3. Say so where the example appears.

## Notes

- The picture asks "hours of downtime" before "survive a lost region". Someone who must recover from a lost region but may take a day answers yes to the first and stops at one zone. E2's "backups kept elsewhere" reduces the harm; "outside the region, if you must recover from losing it" would close it.

## Checked and found right

43.2 and 4.3 minutes; the zone table (24, 18, 16); 15 servers in question 2; the majority table and question 3; 99.97%; 99.9999%; 21.6 minutes; the shared-cause sum (0.01% + 0.09% squared, 4.36 min) and the independent case (2.6 s), with bar widths to scale; 95 and 39 minutes; (2/3)^3 about 30%; 28 pairs against 4; "about 200 times" (1.35E9 / 6.82E6 = 198).
