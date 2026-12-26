**Verdict: FAIL**

Staff review 2 of `content/decisions/capacity-headroom.md`, 2026-12-26. Both
errors from review 1 are fixed. One new error stands. It came from a note of
mine in review 1, which was wrong.

## Errors from review 1

- **E1, the rule for the minimum: fixed.** 750 - 550 = 200 and 1,800 / 200 = 9.
  With 9 the rule asks at 4,950 (minute 6.5), servers serve at 12.5, and load is
  6,750, what 9 manage. It keeps holding after that.
- **E2, the picture never reaching "autoscale": fixed.** The new question is
  decidable, and the SVG, its `desc` and the alt text agree.

## New error

### E3. A minimum of 15 does not cover a zone lost during the climb

"A minimum of 9 covers the climb, not a zone lost during it ... To cover both,
raise the minimum until the survivors cover the climb, here 15, which leaves
10."

This holds only if the zone fails while load is still low (500 x 15 - 1,800 =
5,700 or less).

Failing scenario: minimum 15, load has climbed to 7,000. The rule has asked for
nothing, since it waits for 15 x 550 = 8,250. A zone fails. The 10 survivors
manage 7,500, which the climb passes under 2 minutes later. Replacements serve
6 minutes after the loss, at load 8,800.

I proposed the 15 in review 1 and checked it only from the night load. That was
my mistake.

Smallest fix: delete the sentence. "A minimum of 9 covers the climb, not a zone
lost during it: 6 would be left. If you cannot accept that, run all 18 all day,
so that nothing new has to start when a zone fails."

## Gaps and notes

- **Chart axis labels (new).** The plot was rescaled (38.3 px per 1,000) but the
  y labels kept the old positions, so "8,000" and "6,000" sit low. Set the label
  `y` values to 264, 187, 111 and 34.
- Review 1's other gaps are closed: release surge and other clients, the 560
  connections at a target of 450 (15 per server gives 420, correct), the chart's
  arrival lines (minute 7 and 12.5, coordinates correct), and sizing on the
  limit in the Google example.

No other new errors found in the changed text.
