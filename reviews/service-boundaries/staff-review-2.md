**Verdict: FAIL**

# Staff review 2: confirming fixes

## Errors from round 1

**E1. Test 4 failure merging a good line: partly fixed.** The result table is
now right ("Keep this line ... leave that side whole"). Other places on the page
still give the old rule:

- Short answer: the four tests are listed, then "If you cannot place a line that
  passes, keep the two together." In the round 1 scenario (tracking needs two
  teams, no finer line inside it) no line passes all four, so this says to merge
  billing into tracking.
- Summary: "keep the line only if it passes four tests." This says to remove the
  line that the table says to keep.

Smallest fix:

- Short answer: "If no line passes the first three, keep the two together. A
  side too big for one team is a reason to cut inside it, not to merge."
- Summary: "... test the line four ways, and keep things together when in
  doubt."

In the same edit, the picture's "Find a finer line" box for test 4 (and the alt
text "If no, look for a finer line") could say "Keep it; cut the big side". As
drawn it never reaches "Draw the line". This is not wrong enough to block alone.

**E2. Test 2 counted by commits: fixed.** It now counts features or tickets and
says why commits alone miss.

## Gaps and notes from round 1

G1 (module exception), G2 (security, load, crash isolation), G3 (small counts),
G4 (alt text and side boxes) and G5 (self-check 2) are fixed. So are the link to
"One service or many?", the availability conclusion, the team-size sentence, the
booking/pricing order and "fewer than tracking".

## Changed text

No new errors found. I checked the module exception, the isolation sentence, the
self-check addition, the aggregate paragraph and the revised side boxes (from the
SVG source; the labels fit their boxes). Whether the new attributions match their
sources is the fact checker's job.
