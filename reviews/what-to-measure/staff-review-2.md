**Verdict: PASS**

Staff review, round 2, of `content/decisions/what-to-measure.md`. 26 December
2026. The picture was read as SVG source, not rendered.

## Round 1 errors

- **E1, slow problems dropped instead of ticketed: fixed.** The first gate is
  now "Users hurt if nobody acts?" in the SVG, with matching `<desc>` and alt
  text. The failed-backup sentence under the picture agrees.
- **E2, total outage with no requests: fixed.** The 52-second sum is limited
  to requests that arrive and fail. The body, short answer and self-check 1
  all say to page on a failed outside test or a sharp drop in traffic, and the
  sources note lists this as our own reasoning.
- **E3, no page while automation is missing or fails: fixed.** The box reads
  "Automate; page until it works", and the alt text and `<desc>` agree. By its
  coordinates the taller box fits without overlapping anything.

Gaps G1 to G3 are addressed, as are the notes on earlier failures and the
0.02% credit.

## New errors

None.

## Notes (optional)

- "Page when the outside test fails or traffic drops far below normal": taken
  literally, one flaky test run pages, and so does a quiet hour on a
  low-traffic service. "Keeps failing" and "far below normal for that time of
  day" would cover both.
- In "How many series?", "it can reach 50 million" now follows the histogram
  sentence, so "it" is unclear. "The counter can reach 50 million" fixes it.
- Not addressed, and harmless: collection intervals add to the 52 seconds, and
  the ticket rule follows the 6-hour page at 7.2 hours.
