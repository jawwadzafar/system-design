**Verdict: FAIL**

# Staff review 2: A chat service (step 69)

Reviewed 2026-12-26. Read the revised page, the push picture's text and
`code-run-1.md`. Ran the revised function in a throwaway PostgreSQL 16
container with a missing synchronous standby (removed with `docker rm -fv`).
Did not rerun the load tests; the page's ranges match the raw runs.

All five errors from round 1 are fixed. One new sentence is false.

## Round 1 errors

| Error | Status |
|---|---|
| E1 retry reaches later joiners | Fixed. `joined_seq < n` |
| E2 first-unread push gets stuck | Fixed. One a minute by expiring key; send and join set the read position; per-person "online" is stated |
| E3 removed while offline | Fixed. The list returns left conversations with `left_seq` |
| E4 hole at join and leave | Fixed. A notice row is inserted at the number |
| E5 promoting the furthest ahead | Fixed. Hear from both, or wait, or change the history version; widened beyond restores |

## Round 1 gaps and notes

All fixed: the bus count (38,400, and 2.6 million at ten times), "not a member"
is final, the sender's own push carries the client ID, the 50 limit on every
fetch and the start at `joined_seq`, the per-user index on join and leave, the
test basis, Redis down, stopping the old primary, rejoin, discarding cached
messages, and 133,000 keys. The cancelled commit is now covered, but see E6.

## Error

### E6. A retry does wait for the standby

Step 8 says: "A retry then finds the row on the primary without waiting, so
answer 'sent' only while a standby is confirming." With the page's function
this is not what happens. The retry locks the conversation row, which writes to
the log, so its commit waits for the standby too. Run result, standby name set
to one that does not exist, first send cancelled, then the same ID again:

```
--- retry (standby still missing)
 SyncRep    | select * from send_message(1,1
```

It stayed there until cancelled, and only then returned `n=1, dup=t` with the
same warning. A reader would believe the retry is unsafe and try to build a
"is a standby confirming" check that the design does not need and the page does
not say how to make.

Smallest fix: replace the sentence with "A retry of that message waits too, so
the same rule covers it."

## Gaps

- **Phone push volume is not sized.** Recipients other than the sender are
  about 16,200 a second at peak (1,350 one-to-one, 14,850 in groups). Most of 1
  million daily users are offline against 200,000 connected devices, and the
  one-a-minute limit does little for messages spread over many people and
  chats. The notification service in step 67 was sized around a 10,000 a
  second push limit shared by all teams, with 694 normal pushes at peak. Say
  that this load is unsized and could exceed it.
- **The person added is not told.** The removal entry is sent to the person
  removed, but nothing says the join entry is sent to the person added, and
  `joined_seq < n` shows the pattern a reader will copy. Their device then has
  no h for the next push. Send them the entry, and have a device that gets a
  push for an unknown conversation ask for the list.

## Notes

- Until a standby confirms, a cancelled commit's row can also be read by a
  list or history fetch on the primary. The advice not to cancel covers it.
- The notice column needs a default, since the function's INSERT does not name
  it.
- "12.8 times the rows" is right (19,200 / 1,500).
