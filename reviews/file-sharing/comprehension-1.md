**Verdict: PASS** (no blocking confusion from the top through "Where designs go wrong")

Comprehension review, round 1: `content/cases/file-sharing.md`.

## Short answer restated

The page is a case study with no single short answer, so this restates the design. The app only decides and signs: bytes go in 8 MB parts straight to a private object store, one database row per file moves through states by conditional updates, and downloads are signed for 60 seconds only when the file is `clean` and the caller is allowed, so revoking stops new downloads within a minute but not running ones.

## Confusions

| # | Section | Words | Problem | Severity |
|---|---|---|---|---|
| 1 | Step 2, on the phone | the arithmetic block | It is clipped on the right: "12 a seco", "10 TB a d", "1,736 MB/s" cut at the edge. I had to scroll sideways to get the units. | slowing |
| 2 | Step 2 | "12 a second ... x 3 = 35" | 12 x 3 is 36. I guessed at rounding. | minor |
| 3 | Step 4 | "The signed length stops a client filling storage with parts and never calling complete" | A client can still never call complete. I worked out that it only limits the parts to the declared size, which quota has reserved. | slowing |
| 4 | Step 4 | "a part replaced in between made the join fail" | Between what and what took a re-read. | minor |
| 5 | Step 5, figure and text | "false alarm", "Step 6 adds a fourth kind" | The figure shows false alarm going only to `scanning`, and it sits beside the first-scan arrow, so it looks as if any rejection can be a false alarm. The text also sends it to `deleted`, adds rescans of `deleted` files, and sends a confirmed hit to `purging` at once. None of these three is drawn. | slowing |
| 6 | Step 5, crash table | "Scanner dies / A job / Another worker" | How does another worker know the first one died and take the job? Not said here. I assumed the queue step covers it. | slowing |
| 7 | Step 5 | "It then aborts the upload and deletes the object" | "It" follows a paragraph naming the expiry job, the purge job and Step 6. The drawing later has one "clean-up job". I had to decide these are the same thing. | slowing |
| 8 | Steps 5 and 8 | "Delete moves `clean` to `deleted`" | What if the owner deletes a file still `uploading`, `scanning` or `rejected`? I could not build the delete button from this. | slowing |
| 9 | Step 6 | "hitting a size or depth limit" | Depth of what? I guessed nested archives. | minor |
| 10 | Step 6 | "A new signature can be wrong" | "Signature" here means a scanner's detection rule, on a page where "signed" means signed addresses. I stopped on it. | slowing |
| 11 | Step 6 | "A false alarm goes back to `scanning`" | The same scanner would flag it again. Nothing says the rule must be fixed or the file exempted first. | slowing |
| 12 | Step 7 | "wait for the replica to confirm them, and be re-applied after a restore from a record kept elsewhere" | Asserted only. I do not know how to make one write wait for a replica, or what the record is, where it lives or how it is replayed. I could not act on this from the page. | slowing |
| 13 | Step 7 | "never serve them from your app's domain" | No reason given. Cookies are mentioned as a consequence, but not what an uploaded file could do on the app's domain. | slowing |
| 14 | Whole design | "manage", unlabelled arrows | "Manage" is vague, and the arrows to the database and from the clean-up job have no labels. The blue outline on "App" is not explained. | minor |
| 15 | Check yourself 3 | "Restores were used that day" | File restores (the button) or a database restore? The page uses "restore" for both. The answer assumes the first. | slowing |

## Terms used before explained, or never explained

- "failover": used as a bold heading; the next sentence lets me infer it.
- "primary": used in Step 2 with "replica"; not explained, and I only half know it until the Step 7 remark on lag.
- "signature" (scanner sense), "depth limit": never explained.
- "bucket": not explained here; I assumed the large-files step taught it.
- "`private, no-store`": given as an instruction without saying what it prevents.
- "conditional writes" (S3): named next to "conditional update"; explained only as "can forbid it".

Signed addresses, multipart upload, checksum, CRC, ETag, CDN, live grant and deduplication are all explained where they appear.

## Check yourself

I read the whole page source in one pass, answers included, so these are not a clean blind test.

1. One path to test; resume per part; a checksum per part; part addresses die at completion, so scanned bytes cannot be swapped. **Matches.**
2. Expiry under 5 seconds; the permission check stays; running downloads still finish unless bytes pass through your servers. **Matches.**
3. A restore and a purge raced without the condition in the update. I would also have suspected a database restore (see confusion 15). **Matches**, with that ambiguity.

## Pictures

- **File states**: the life of one row, from upload to purge. Readable at phone width, text and arrows clear. It omits some moves the text describes (confusion 5).
- **Whole design**: client, app, database, store, scanners, clean-up job, with bytes bypassing the app. Readable at phone width. The drawing splits across two screenshots, which is only scrolling. Arrow labels are thin (confusion 14).
- **Phone layout**: the four-design table and the crash table run slightly past the right border of their boxes but remain readable. The arithmetic block is clipped (confusion 1). No picture is blank.

## Where I would stop

After "The whole design". What I had by then was complete enough to sketch the system and, as far as I can tell, consistent. The open points are the ones above: deleting a file that is not `clean`, and surviving failover. "Where designs go wrong" is short and worth the extra minutes.

## Layers

I could follow everything through "Where designs go wrong" (this page's "How it fails"). Steps 5 and 6 are the densest and needed re-reads on a phone. "Going deeper" did not lose me; the Zanzibar reply is brief but clear.

## Three changes that would help most

1. Make the state figure and the text agree on rescans and false alarms, and say what delete does in states other than `clean`.
2. In Step 7, say how a revoke or delete waits for the replica and what record is replayed, or point to the step that teaches it.
3. Fix the clipped arithmetic block on phones.
