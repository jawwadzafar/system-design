**Verdict: PASS**

# Staff review 3: A chat service (step 69)

Reviewed 2026-12-26. Read the changed text in steps 6 to 8 and checked the new
sums against the notification service page. No code run this round.

## From round 2

- **E6, the retry and the standby:** fixed. "A retry of that message waits too,
  so the same rule covers it" matches the round 2 run.
- **Phone push volume:** fixed. Step 7 now sizes it and says it can exceed the
  limit.
- **The person added is not told:** fixed. The join entry is sent to them, and
  an unknown conversation makes the device ask for its list.

## The new push sizing

| Claim | Check |
|---|---|
| 17,700 - 1,500 = 16,200 | Right; 1,500 x 10.8 |
| Four in five offline | Follows from at most 200,000 of 1 million online; labelled as a supposition |
| About 13,000 pushes a second | 16,200 x 0.8 = 12,960 |
| Over the 10,000 limit | Right, and by more than stated, since step 67's other traffic peaks at 3,694 |
| 800,000 / 300 = 2,700 | Right; with the other 3,694 it fits under 10,000 |

Both options work: a larger or separate quota, or one key per member expiring
in 300 seconds in place of one per member and conversation.

## Notes

No change needed to pass.

- Under either time limit, the suppressed message gets no push of its own. If
  someone reads, closes the app and the reply lands inside the window, the
  phone stays silent unless more follows. At 5 minutes across all chats this is
  noticeably more likely; half a sentence would tell the reader the price.
- "At most 2,700" counts offline users among the 1 million daily ones. Members
  not active that day would add to it.
