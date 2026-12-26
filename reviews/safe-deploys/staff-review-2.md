**Verdict: FAIL**

# Staff review 2: safe deploys (step 57), confirming fixes

## The two errors from review 1

- **E1, going-back question too narrow: fixed.** The short answer, section,
  picture, alt text and self-check 2 now ask about what the new version leaves
  behind, and removals are covered.
- **E2, table default against the short answer: fixed.** The rolling row, the
  canary row and the sentence under the table now agree with the short answer.

## New error in the changed text

### E3. A rename is given the recipe for a removal
"If you drop or rename a column, field or endpoint that the old code uses, stop
using it in one release and remove it in a later one."

*Scenario:* for a rename, the first release "stops using" `weight_kg` by
reading and writing `weight_g`. Old servers, during the rollout or after a
rollback, read `weight_kg` and find nothing for new rows. A rename must first
add the new name, keep both filled and move readers over; `schema-changes.md`
does this in six steps.

*Smallest fix:* delete "or rename" and add: "A rename is an addition and then a
removal, and takes more releases." The existing link covers the steps.

## Gaps from review 1

All four are closed: the picture has "hold", question 2 says to check the
limits next, a breach with unsafe rollback has an action, and the text limits
rollback after the writer release.

## Notes

- "Little traffic?" now has "Otherwise wait longer... Otherwise say that...".
  Make the second "If neither gives enough, say that...".
- The changed paragraphs have uneven line wrapping (cosmetic).
- The SVG was checked as source, including text positions, not rendered.
  No arithmetic changed.
