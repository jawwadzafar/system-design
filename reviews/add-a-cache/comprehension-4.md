# Comprehension review, round 4: add-a-cache (first run on the built site)

**Verdict: FAIL, caused by the screenshots, not the page.** Recorded
2026-12-24. This was the first review done from screenshots of the Astro site.

The reviewer's restated short answer was right and all three self-check
answers matched. It failed the page because the three SVG pictures were blank
in the screenshots it was given, and two sections lean on them.

Cause: the site loads images lazily, and the screenshot tool captured the
page without scrolling, so the images had not loaded. A reader's phone loads
them on scroll. The tool now loads every image before capturing and exits
with an error if one fails (`site/scripts/shots.mjs`).

The same review found three real faults, all fixed:

| Finding | Fix |
|---|---|
| The first column of the pattern table broke names mid-word at phone width | Site CSS: table cells no longer break inside words |
| Footer read "licensedCC BY-SA" | Missing space added |
| A page in review showed "Reviewed twice" in its footer | The footer says so only for a published page |

Other notes from the reviewer (all minor or slowing): "stale" is used in "What
it costs" one section before it is defined; "5 in every 100 requests miss, the
slowest 1 in 100 are almost certainly misses" needed two reads; the text
refers to "question 3" and "the loop", which are named in pictures.

Round 5 repeats the review with correct screenshots.
