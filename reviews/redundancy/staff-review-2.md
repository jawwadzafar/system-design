**Verdict: PASS**

Staff review 2 of `content/decisions/redundancy.md`, confirming the fixes from review 1.

## Errors

- **E1 (sizing sentence): fixed.** "Divide N by the number of zones minus one, round up, and run that many in every zone" gives 12, 6 and 4 per zone for N = 12, matching the table, and 4 per zone for N = 10 over four zones.
- **E2 (backups): fixed.** The short answer, the body, the decision picture, its desc and alt now require acceptable loss of writes since the last backup and backups kept outside the zone. The body adds "outside the region" if you must recover from losing it, which also closes the note about the picture's question order.
- **E3 (standby): fixed.** The paragraph now says that a waiting primary stalls when the standby's zone is lost, what the two ways out are, and that the old primary must be unable to take writes before an automatic switch.

## Gaps from review 1

All three are addressed: how to count N, the standby, database copies, caches and connection limits under zone loss, and the Google example against a 99.99% target.

## Changed text checked for new errors

None found. I fetched Google's "Design reliable infrastructure" page: the single-zone 99.78% excludes the database (no agreement for a single-zone instance), the multi-zone 99.91% includes a high-availability database, and 39 minutes is above 4.3. The decision picture's new text matches the body and alt text; I checked it from the SVG source, not a rendered image.
