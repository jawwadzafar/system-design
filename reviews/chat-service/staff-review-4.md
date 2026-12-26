**Verdict: PASS**

# Staff review 4: A chat service (step 69)

Reviewed 2026-12-26, after the readability rewrite. Read steps 3 and 5 to 8 and
check yourself. No code run; the retry behaviour was run in round 2.

No error stands.

| Changed detail | Result |
|---|---|
| Step 8: warning, commit and deadline | Sound. A warned commit is not "sent". The retry's commit comes later in the log, so completing its wait means a standby has the first row too |
| Step 7: outbox row and reader program | Sound. The job commits with the message, so a server crash cannot lose it |
| Step 5: subscribe before listing | Right. In the other order a message can fall between the two |
| Step 6: what a removed person can receive | Matches the design. Recipients are read in the send's transaction, history stops at `left_seq`, and a retry uses current members |
| Step 3: Redis closing slow subscribers | Labelled as unchecked; it matches Redis's pub/sub output buffer limit, and the advice follows |
| Step 7: 1,000,000 / 300 = 3,300 | Right. With step 67's other 3,694 it stays under 10,000 |

## Notes

No change needed to pass.

- Step 8, "send no phone notifications until it returns, unless the jobs were
  recorded": it does not say what happens to recorded jobs. "Recorded jobs
  wait until it returns" would.
- Outbox: one job row per message, not per recipient, or it costs the inbox
  writes the page rejected. The reader can hand a job over twice after a crash,
  so it should pass a key to the notification service.
- A primary that restarts also shows rows whose standby wait never finished.
  Changing the history version on a promotion that may have lost commits
  covers it.
