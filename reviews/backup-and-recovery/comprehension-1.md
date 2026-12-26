**Verdict: PASS**

# Comprehension review, round 1: backup-and-recovery (step 55)

No blocking confusion from the top through "How it fails". There are several places where I had to re-read or guess.

## Short answer, restated

Keep a daily copy of the database's files and its change log continuously, with a second copy that everyday systems cannot delete, and restore from them automatically to prove they work. A replica copies mistakes so it is not a backup; if losing a day or two is fine, daily backups are enough, and if restoring is too slow, change the design or the target.

## Confusions, in page order

| # | Section | Words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Short answer | "Only what a restore you have run can prove." | As a reply to "What can you lose, and for how long?" it did not parse on first read. I expected an amount or a time. I understood it only after "The targets are what you want. What you get is found by restoring". | slowing |
| 2 | In plain words / timeline | "recovery point", "recovery time" | The text defines them as targets (limits you choose). The picture uses them for what actually happens. Also, "point" for a length of time is odd and gets no explanation. | minor |
| 3 | Point-in-time recovery | "you still need the log written while it was taken" | Why a file copy is unusable without that log is not said. I guessed that the files change while they are copied. | slowing |
| 4 | Delayed replica | "pause replay", "promote it" | "Replay" I could work out. "Promote" is never explained and is not in "Before you read". I guessed "make it the main database". | slowing |
| 5 | Decision picture | "Daily full backups" against "Daily file copy plus change log" | I could not tell whether "full backup" differs from "file copy", or whether a SQL dump is acceptable on the "may lose a day" branch. | slowing |
| 6 | Decision picture, short answer | "Change design or target" | What design change makes a restore faster is not said anywhere in the main text. The only example (split the data, restore in parallel) is hidden in the answer to self-check 2. I could not act on this advice. | slowing |
| 7 | Default, step 4 | "the log, or only snapshots" | "Snapshot" is never explained. I did not know it can leave out the log, or why that matters here. | slowing |
| 8 | Default, step 6 | "Alert when the newest record a restore test brings back was, at the time of the test, older than..." | Three conditions in one long sentence; I read it three times. On a quiet database the newest record could be old with nothing wrong, and the page does not say how to tell. | slowing |
| 9 | Default, step 6 | "failed log archiving" | "Archiving" appears to mean saving the log elsewhere, but the two are not connected. | minor |
| 10 | Default, last paragraph | "keys that decrypt them" | Encryption of backups has not been mentioned before. | minor |
| 11 | What it costs | "On the sizes below" and "Weekly copies need about 11.5 TB" | Forward reference to numbers I had not seen. The 11.5 TB sum is not shown (I worked out about five copies plus the log). "Incremental copies" is not explained. | slowing |
| 12 | Rough numbers | "if the copy reflects its start" | I did not know what decides whether a copy shows the data at its start or at its end, so the 27 hours felt conditional on something unexplained. | slowing |
| 13 | Rough numbers | "sends the log in segments" | "Segment" is not explained. I guessed fixed-size chunks sent only when full, which is needed to understand why a quiet server holds changes. | slowing |
| 14 | How it fails, GitLab | "primary database" | "Primary" is not explained or listed. Guessable. | minor |
| 15 | How it fails, Atlassian | "Ours: restore a side copy" | I first read "Ours" as Atlassian's own method or a garbled word. It seems to mean "the method we suggest". "Side copy" is also not explained. | slowing |
| 16 | How it fails, slow corruption; default step 5 | "check the data" | No hint of what a check is or how it would catch slow corruption. Hand-waving, and I could not act on it. | slowing |
| 17 | How it fails, attacker | "keep the live database: it may hold honest writes" | Not said what to do with those writes afterwards, or how to separate them from the intruder's. | minor |
| 18 | Going deeper | "with its other goals also met, could not then be achieved" | I cannot tell which goals, or what the sentence claims. | slowing (does not count) |
| 19 | Going deeper | "bucket", "marker that records a delete", "current-style rules" | Unexplained S3 terms; I did not follow what "current-style" means. | slowing (does not count) |
| 20 | Going deeper | "private cloud (UniSuper's)", "standby cloud" | Not explained; guessable. | minor |

## Terms used before explanation, or never explained

- Never explained: promote, primary, snapshot, segment, log archiving, incremental copies, side copy, retention (guessable), bucket, delete marker, private cloud, standby cloud, rules "current-style".
- Used before explanation: "change log" in the short answer (covered by "Before you read", so fine); "the sizes below" in What it costs.

## Self-check answers

1. A replica applies the same writes, including bad ones, so there is no earlier state to return to. **Matched.**
2. No. 600,000 MB at 100 MB a second is 6,000 seconds, 100 minutes, before anything else. **Matched.** I would not have known the remedy (parallel restore) from the main text.
3. Rewinding the whole database removed every good write after 13:59. Restore to a side copy, move only that customer's records, and recover the lost orders from the damaged server if kept. **Matched.**

## Pictures

- **Timeline:** last good copy, then damage, then running again, with the two gaps named. Readable at phone width in light and dark. It does what it should.
- **Decision flowchart:** rebuildable or not, then how much loss is acceptable, then lock and test, then whether the restore is fast enough. Readable at phone width in light and dark. "Lock copies of all of it, test restores" is terse ("all of it" had me look back), and "Daily full backups" raises confusion 5. Soft delete, part of the default, is not in it.
- **Tables:** the protection table and the restore-time table both fit and read well on the phone.

Screenshots viewed: 01 to 10 light, 02 and 04 dark. I did not open the other dark ones, or 11 to 13 light.

## Where I would stop

At the end of "How it fails". By then I had a complete picture I could act on, and nothing seemed contradictory. The gaps left are how to check data for corruption and what to change when a restore is too slow.

## Layers

I followed everything down to and including "How it fails". "Going deeper" mostly held; it lost me on the Google sentence about several data stores and on the S3 replication paragraph.

## Three changes that would help most

1. Say in the main text what "change the design" can mean for a restore that is too slow (confusion 6).
2. Explain or replace "promote", "snapshot", "segment" and "Ours" where they appear (confusions 4, 7, 13, 15).
3. Make the hard sentences plainer: the bold opening of the short answer and the alert step (confusions 1 and 8).
