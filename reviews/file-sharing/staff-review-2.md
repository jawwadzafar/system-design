**Verdict: FAIL**

Staff review 2 of the revised `content/cases/file-sharing.md`, 2026-12-26.

All four errors and all seven gaps from review 1 are fixed. One new error comes from the text that closed the first gap. I read the new SQL, `code-run-1.md` and the changed pictures' text. I did not rerun the script or start any container this time; the length-signing and abort-after-join results match my own run in review 1.

## Errors from review 1

| Item | Status |
|---|---|
| E1 scanner limit passes a large file | Fixed (see note 1) |
| E2 purge orphans a joined object | Fixed. Abort, then delete, both tolerant of "not there" |
| E3 seven workers at 99% | Fixed, at ten times too |
| E4 size check skipped by never completing | Fixed. Length signed, no part beyond the declared size |

## Gaps from review 1

| Item | Status |
|---|---|
| 1 rejected and undecidable files had no exit | Fixed, but it introduces E5 |
| 2 retried "complete" | Fixed |
| 3 failover undoes a revoke | Fixed (see note 2) |
| 4 "live grant" and grouping | Fixed |
| 5 SHA-256 not checked by S3; mismatch | Fixed |
| 6 which ETags | Fixed |
| 7 rescan of deleted files | Fixed |

## New error

### E5. A rescan or a scanner fault destroys users' files after 7 days (steps 5 and 6)

The page now says to rescan `clean` and `deleted` files and "move failures to `rejected`", and that the purge job claims `rejected` rows after 7 days, "which leaves time to dispute a false alarm". No move leads out of `rejected`, in the text or the picture, so a dispute cannot succeed.

Scenario: a new scanner signature is a false positive on a common document type. The rescan marks thousands of months-old files `rejected`. Seven days later their bytes are deleted. Many owners no longer have another copy. A `deleted` file caught this way also loses the rest of its 30-day restore, which the brief promises. "Failures" can also be read to include "cannot decide", so a broken scanner during a rescan would do the same.

Smallest fix, narrowing the purge: "The purge job takes only files rejected on their first scan. A file that a rescan rejects is blocked and kept until a person confirms it; a false alarm goes back to `scanning`. A rescan that cannot decide changes nothing." This needs some way to tell the two apart, such as a column. In the same sentence, say that retries are not used up while the scanner itself is down, or an outage rejects new uploads in bulk.

## Notes

1. Step 6 reports that ClamAV's alert for exceeding limits is off by default but does not say to turn it on. A reader who lowers the cap to 2 GB and keeps the defaults still passes unscanned files over 100M. Add "turn that alert on". "That is under our 5 GB" also follows the sentence about the alert; say "The 2 GB limit is under our 5 GB".
2. Step 5 sends the reader to step 7 for lost recent rows, but step 7 speaks only of revokes. A failover also loses a delete or a rescan's rejection, which makes the file downloadable again. "A failover can undo a revoke or a delete" covers most of it.
3. The quota SQL is right. If grants or scan jobs have a foreign key to `files`, the delete fails unless they cascade, and the row stays in `purging`. One clause would do.
4. "Each leaving 5 MB of completed parts": with 8 MB parts, one file cannot leave 5 MB. It holds as an average; drop "completed" or say "on average".
5. The revised table, short answers, self-check, state picture and design picture otherwise agree.
