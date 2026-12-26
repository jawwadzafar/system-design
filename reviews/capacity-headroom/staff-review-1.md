**Verdict: FAIL**

Staff review 1 of `content/decisions/capacity-headroom.md`, 2026-12-26.

## Errors

### E1. The rule for the minimum gives a fleet that is overrun

The page says: "In one lead time it rises by 1,800. You need at least that much
spare." A reader who applies this at night computes 3,000 + 1,800 = 4,800,
and 4,800 / 750 = 6.4, so a minimum of 7 (5,250).

Failing scenario, using the page's inputs and rule of 500 per server: 7 servers
ask for nothing until load passes 3,500, at minute 1.7. The new servers serve
at minute 7.7, when load is 5,300. That is over 5,250. With the 10% tolerance
the page describes later, the request goes out at minute 2.8, servers serve at
minute 8.8, load is 5,650.

The spare has to be there when the rule **fires**, not when the climb starts.
The page's answer of 9 is correct, but nothing on the page produces it, and the
stated rule produces 7.

| Minimum | Trigger | New servers serve | Limit passed | Result |
|---|---|---|---|---|
| 7 | 500 | 7.7 | 7.5 | overrun |
| 8 | 500 | 9.3 | 10 | holds |
| 8 | 550 | 10.7 | 10 | overrun |
| 9 | 550 | 12.5 | 12.5 | just holds |

Smallest fix, replacing "You need at least that much spare" and justifying 9:
"You need that much spare at the moment the rule asks for more. A rule of 500
per server may wait until 550 (see the tolerance below), which leaves 200 spare
on each server. 1,800 / 200 is 9 servers." Then the minimum paragraph can show
6 failing and point back to 9.

### E2. The picture's branches never reach "autoscale" for a zoned fleet

The second question in `decision.svg` is "Sudden jump or lost zone?" (alt text:
"can load jump faster than that, or can a zone take it away? If yes, have the
spare running, or shed. Otherwise autoscale"). Every fleet spread over zones can
lose one, including the page's own 18 servers. A reader following the picture
answers yes and never autoscales, while the text autoscales that same fleet
above a minimum of 9 and calls losing a zone during the climb a risk you may
accept. The two cases are not exclusive: one fleet has a gradual climb and
possible zone loss.

Smallest fix: make the second question "Must it absorb a jump or a lost zone
with nothing new starting?", in the SVG, its `desc` and the alt text.

## Gaps

- **Deploys and the connection sum.** "Maximum at exactly 24 gives 480" leaves
  20 connections. A rolling release that starts new servers before stopping old
  ones needs more on top; at 24 servers, a 25% surge is 30 servers and 600
  connections. Other clients of the database also use the 500. One sentence:
  count release surge and other clients in the same sum.
- **The redone sum does not fit.** "Aim near 450 ... redo the connection sum."
  At 450 the peak runs 20, or 21 across three zones. The page's own method
  (running plus a lost zone) gives 28 and 560 connections, over 500. Say so and
  point to the smaller pool used in self-check 2.
- **The chart's 9-server line.** "New servers arrive" at minute 6 holds only for
  the 6-server case, where the rule fires at minute 0. With 9 servers the rule
  fires at minute 5 at the earliest, so new servers arrive at minute 11 or later.
  The chart ends at minute 8 and suggests 9 is safe because it outlasts minute 6.
  Label the line "new servers for the 6-server case", and let E1's sentence
  carry the reason 9 holds.

## Notes

- "If you cannot accept that, run all 18 all day" skips the cheaper middle. A
  minimum of 15 leaves 10 after a zone loss, which still covers the climb
  (10 x 200 = 2,000). "Raise the minimum until the survivors cover the climb,
  here 15" is on the same basis as the 9.
- Going deeper: Google's example divides the peak by the rate at which a cluster
  **breaks**. Six clusters less two leaves 19,000 on 20,000, or 95% of breaking.
  The page defines the limit as lower than that. Add "size on your limit, not
  the breaking rate".
- The decision picture sends slow capacity straight to "forecast" and never asks
  about zone loss for it (a database standby). Redundancy covers this.

## Sums checked and correct

12, 6 per zone, 18, 500 each; 1,800; 6 servers passed at minute 5; 6,750;
18 + 6 = 24; 360, 480, 600 connections; 15 and 24 at a limit of 600; 16 across
four zones; 2x, 5x, 10x; 550 to 825 and 450 to about 742; self-check 2
(30, 450, 40, 600, 480). Chart coordinates match the values.
