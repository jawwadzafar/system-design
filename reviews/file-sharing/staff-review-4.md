**Verdict: PASS**

Staff review 4 of `content/cases/file-sharing.md`, 2026-12-26. Scope: only the readability-pass additions. The state picture was checked from its source and coordinates, not rendered. No code was run.

No errors in:

1. Step 8: only a `clean` file is deleted this way; unfinished uploads expire; first-scan rejects are purged after 7 days. This matches step 5.
2. Step 6: a false alarm goes back once the rule is corrected; a deleted file's 30 days start again.
3. Step 5: "Sweep, retry" agrees with the queue step's sweep.
4. One clean-up job does expiry and purge. This matches the design picture and its summary.
5. Step 7: the reason given for a separate domain is right.
6. State picture: its moves and labels agree with the text and alt text.
