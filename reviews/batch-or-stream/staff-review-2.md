**Verdict: PASS**

Checked the revised `content/decisions/batch-or-stream.md`, the run log in
`research/batch-or-stream/written-sources.md` and the changed rule picture
(from SVG source, not rendered). The SQL block is the same as the one I ran
for review 1. I did not rerun it; the run log's exit codes and errors match
what I saw, plus exit 3 with `ON_ERROR_STOP`.

## Errors from review 1

- **E1, failed run looks like success: fixed.** The page gives
  `psql -v ON_ERROR_STOP=1`, says why, and moves `since` only from a start
  that exited with 0.
- **E2, rebuild fails on a live system: fixed.** The page says to pause the
  schedule, that the pause counts against F, and that the rebuild can fail
  without it. The claim is also narrowed to fixes of the totals query.

## Gaps from review 1

G1 (indexes), G2 (interval in the short answer), G3 (more machines; stream held
to F), G4 (age of last successful run) and G5 (one test for the batch path) are
all addressed. Summary, short answer, picture, its description and self-check
agree. No new errors found in the changed text.

## Notes (none blocks)

- "Pause the schedule" should be read as also letting a run already in progress
  finish. If one commits during the rebuild, the rebuild fails with a visible
  non-zero exit and can simply be run again.
- The notes in review 1 on UTC days and on a repeat with a different scan time
  are stated or narrowed on the page. The UTC split of a local day remains a
  design choice the reader should notice.
