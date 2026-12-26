**Verdict: PASS**

# Staff review 3: counting (step 64), confirming fixes

Read: the changed paragraphs of the revised page and the new run in
`code-run-1.md`. No new container started; the batch query was run for review 2.

- **E4, batch counts an id sent twice: fixed.** The batch now stores its events
  in the same transaction and adds only the newly inserted ones. This keeps the
  total and its events together, and `a, b, a` gives 2.
- **Spending limit gap: fixed.** A conditional update or a row lock taken first
  both stop two writers passing on the same balance at Read Committed.
- E1, E2 and E3 stay fixed. No new error in the changed text.

## Note, not blocking

Under "The repair loses counts", "On a batched total, the check and repair count
waiting events" is now broader than needed. With the batch recipe above, waiting
events are still in the queue, not in `views`, so the repair is safe. The warning
holds for a batch whose events are stored before the total is added. "On a total
batched after its events are stored" would be exact. As written it only makes a
reader more cautious.
