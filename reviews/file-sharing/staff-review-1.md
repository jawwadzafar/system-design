**Verdict: FAIL**

Staff review 1 of `content/cases/file-sharing.md`, 2026-12-26.

The shape is sound: direct multipart upload, row first, conditional updates, signing only for `clean`, short-lived redirect. The arithmetic in step 2, the 625 parts, the 40,000 seconds, the 4.2 GB/s and the abandoned-upload figures check out. Four errors stand.

What I ran: Versity S3 Gateway 1.12.0 in a container of my own, removed afterwards, with a hand-written SigV4 signer. I did not rerun the PostgreSQL race counts.

## Errors

### E1. A scanner limit can release a large file that was never read (step 6)

Scenario: the reader uses ClamAV. Its sample config says files over `MaxFileSize` "won't be scanned" (default 100M), that it cannot scan files over 2 GB, and that `AlertExceedsMax`, which flags such files, defaults to `no`. A 3 GB file, or a payload past a limit inside an archive, comes back without a finding. The app marks it `clean` and serves it. This breaks "nobody may download a file before it is scanned". "When the scanner cannot decide" lists a timeout, a crash and an encrypted archive, so a literal reader does not treat a skipped file as undecided. The page also says a 5 GB file waits 100 seconds, as if any scanner will read it.

Source: https://github.com/Cisco-Talos/clamav/blob/main/etc/clamd.conf.sample (the comments above `MaxFileSize` and `AlertExceedsMax`).

Smallest fix, in step 6: "Release only when the scanner says it read the whole file. Hitting a size or depth limit counts as cannot decide. Check your scanner's largest file first: ClamAV's is under our 5 GB, so with it you need another scanner or a lower cap."

### E2. The purge job as written leaves objects nothing will ever delete (step 5)

The text says: "The purge job aborts the upload or deletes the object, then deletes the row."

Scenario: the app joins the parts, then dies before the row reaches `scanning`. The client never calls again. After a day, expiry moves the `completing` row to `purging`. The purge job chooses the abort, because the upload never finished as far as the row knows. The store answers `NoSuchUpload`, which the job treats as harmless to repeat, and it deletes the row. The object stays. No row names it, and the lifecycle rule only covers unfinished uploads. In my run: abort after completion returned 404 `NoSuchUpload`, and the object was still there.

Smallest fix: "The purge job does both: aborts the upload, then deletes the object. Each must treat 'not there' as done."

### E3. Seven scan workers cannot carry the peak (step 6, and "about 70" at ten times)

347 / 50 = 6.94, so 7 workers run at 99% busy at peak. There is no room to catch up after a restart, a slow archive or a retry, and the queue keeps the backlog until the peak ends. One 5 GB file holds a seventh of the pool for 100 seconds, and a few of them stop small files entirely. A reader who provisions 7 gets long release delays.

Smallest fix: "at least 7 just to keep up; start near twice that and watch the oldest job". At ten times, "at least 70". If you keep "A 10 MB file waits a fraction of a second when the queue is empty", it is fine as worded.

### E4. The size check does not stop the client who never completes (step 4)

The page says a client can send more than it declared, and answers this with a sum taken just before completing. Scenario: an account declares a 1 MB file, gets part addresses, puts gigabytes into each, and never calls "complete". The sum never runs. Quota shows 1 MB. You pay for the parts until expiry, seven days, and the account can repeat this with new IDs. The same section says "A wrong total aborts", so a reader will believe size is enforced.

Smallest fix: sign `Content-Length` into each part address, along with the checksum, and sign no part number beyond the declared count. Keep the sum as a second check. In my run, an address signed for 8 MiB refused 20 MiB with 403 `SignatureDoesNotMatch` and accepted exactly 8 MiB. The listing then showed 8,388,608 bytes. So this is testable on the store already used.

## Gaps

1. **Rejected and undecidable files have no exit.** The picture sends `rejected` to `purging`, "bytes removed". No sentence, job or SQL does it: the claim in step 5 takes only `deleted`, and expiry takes only `uploading` and `completing`. A file whose scan attempts run out stays in `scanning` for ever, holding quota. Only `clean` can be deleted, so the owner cannot remove it. Say when both move to `purging`, and when quota is released (in the same transaction that removes the row, so a repeat cannot release it twice).
2. **A retried "complete" finds `completing`.** The text says to move `uploading` to `completing` and check that one row changed. On a retry that changes no row, and a literal implementation returns an error; expiry then purges a good upload. Say that "complete" carries on from `completing`, and returns success if the row is already past it.
3. **A failover can undo a revoke.** "One primary with a replica" plus an asynchronous replica: revoke commits, the primary dies, the replica is promoted without it, and the link works again with no time limit. A database restore does the same. Step 7 promises the app "signs nothing new". Say that revocations need synchronous replication, or must be re-applied after a failover or restore. The same loss leaves uploads in the store with no row, against "every upload in the store has a row".
4. **"Has a grant"** should read "has a live grant". The table has expiry and revoked columns, and the check applies "live" only to tokens. Also state the grouping: `clean`, and (owner or live grant or live token).
5. **S3 cannot check the client's SHA-256.** "The client sends the SHA-256 hash of the whole file" is followed by "S3 can also validate a full-object checksum itself". For multipart uploads S3 does full-object validation for CRC checksums only; SHA-256 is composite only (https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-upload.html). Say "a full-object CRC, not a SHA-256". Also say what a hash mismatch does (`rejected`, tell the owner).
6. **Which ETags complete the upload.** A part address lives an hour and can be reused between the size listing and the join. If the app completes with the ETags from the listing it summed, a swapped part makes the join fail. If it takes ETags from the client, the size check can be bypassed. One clause.
7. **Rescan and restore.** A rescan that only moves `clean` to `rejected` misses `deleted` files, which restore straight back to `clean`. Rescan both.

## Notes

- The design table is not quite on one basis. "Bytes via you: None" leaves out the 347 MB/s the scanners pull, which the other rows' servers could scan on the way in. Blocks by hash is charged 4.2 GB/s only because of the stated assumption; blocks can also go up on signed addresses, and the cost then is assembling them. "None from the app" would be exact.
- "At a tenth of this traffic we would look hard at" the through-the-app design is fair. A smaller design (one database, no broker, cache or CDN) is already what the page proposes, and I found nothing to remove.
- "Abandoned uploads" sits under "At ten times the load" but computes with today's uploads. Either move it or say 2.5 TB a day.
- The signed-address expiry is what bounds revocation. A browser resume after 60 seconds will probably need to go back to the app; the page already says this is untested.
- Short answer, table, pictures and self-check otherwise agree. Self-check 1 holds: the only writes a client can sign die with the upload.
