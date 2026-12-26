**Verdict: PASS**

# Staff review 3: multi-tenancy

Read the changed passages and run 2 in `code-run-1.md`. I did not rerun it; I
reproduced the failure myself for review 2, and the run's output matches.

- **E4, `setval` rewinds the shared sequence: fixed.** The page now says to
  delete the `setval` lines before loading, and the sentence about sequence
  rights is gone. The run shows the unchanged dump breaking the next insert
  (duplicate key), and the trimmed dump loading without sequence `UPDATE`,
  with the next insert succeeding. "Tested by us" covers it.
- **Materialised view note: closed.** The clause is dropped.

No new error in the changed text. E1 to E3 stayed fixed at review 2. No errors
stand.
