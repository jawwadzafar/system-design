# Fact check 2: file-sharing

**PASS**

No claim in scope is unsupported or unverifiable. All external links resolve.
Counts (40 claims in scope): 27 supported, 3 supported with a wording fix,
0 not supported, 0 could not verify, 10 own inference.

Scope: the round 1 failure and wording fixes, and claims added or changed
since. The page and state figure changed during this check (18:01); the
verdicts are for that version (page md5 5a08ff92, state figure 32ba48e4).

## Fixes that matter most (none blocks)

1. Step 6, ClamAV: its sample also leaves `AlertEncrypted` off (default no), so
   an encrypted archive, which the page counts as "cannot decide", is not
   flagged by default. Say to turn that on too.
2. Step 6, rescan: a deleted file that is flagged, then cleared after its 30
   days, goes back to `deleted` and can be purged at once. It also cannot be
   restored while held. Restart its clock, or say so.
3. Step 5 says three kinds of row move to `purging`; step 6 adds a fourth
   (a confirmed rescan hit).
4. Own-reasoning list: add the failover and restore advice, the signed part
   length and the ETag check.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | web.dev: separate domain is the established approach; for downloads strict headers can be enough; separate subdomain as extra defence (round 1 failure) | Step 7 | supported | web.dev: "classic solution"; "Serving inactive user content"; "Defense in depth" |  |
| 2 | S3 validates a full-object CRC, not the SHA-256, of a multipart upload | Step 4 | supported | AWS Checking object integrity: full-object checksums in multipart are CRC only, not SHA or MD5 |  |
| 3 | Signed address reusable until expiry; upload to an existing key replaces | Step 6 | supported | AWS Presigned URLs |  |
| 4 | S3 conditional writes can forbid overwriting | Step 6 | supported | AWS Conditional writes, `If-None-Match` |  |
| 5 | A signed address can carry that condition | Step 6 | own inference | Labelled inference, untested |  |
| 6 | ClamAV sample: files over `MaxFileSize` (100M) not scanned; none over 2 GB; limit alert off by default | Step 6 | supported | clamd.conf.sample, main: comments on `MaxFileSize` and `AlertExceedsMax` |  |
| 7 | Turn the alert on; 2 GB is under our 5 GB, so another scanner or a lower cap | Step 6 | supported with a wording fix | Follows. Same file: `AlertEncrypted` default no | Fix 1 |
| 8 | Release only if the whole file was read; limits count as cannot decide; retries not used up in an outage | Step 6 | own inference | Gate labelled ours |  |
| 9 | 7 workers "just to keep up", start near twice; at least 70 at ten times | Step 6, Going deeper | own inference | 347/50 = 6.9; 3,470/50 = 69.4 |  |
| 10 | Rescan `clean` and `deleted`; flagged files held for a person; false alarm to `scanning` or `deleted`; confirmed to `purging` | Step 6 | supported with a wording fix | Own design | Fix 2 |
| 11 | Exact length signed; 20 MiB refused, 8 MiB accepted | Step 4 | supported | Rerun: 403, one byte short 403, exact 200 (8,388,608 listed). Versity only; page says to check yours |  |
| 12 | No part beyond the declared size; stops filling storage without "complete" | Step 4 | own inference | Holds where the store enforces the length |  |
| 13 | Flipped bit refused; cut part 3 leaves 1 and 2; joined file identical | Step 4 | supported | Rerun: BadDigest; parts 1, 2; match True |  |
| 14 | Unsigned length took 20 MB into an 8 MB part | Step 4 | supported | Rerun: 200 |  |
| 15 | Join with listed ETags fails if a part was replaced | Step 4 | supported | Rerun: InvalidPart |  |
| 16 | Each address is a key to one write or one read | Step 4 | supported | AWS Presigned URLs: bearer tokens, for the signed operation |  |
| 17 | Hash mismatch means `rejected`; repeat of Complete | Step 4 | own inference | Holds |  |
| 18 | Uploading rows are tracked unless recent rows are lost | Step 5 | own inference | Holds. Step 7 speaks of revokes and deletes, not uploads |  |
| 19 | Retried "complete": carry on, succeed or fail by state | Step 5 | own inference | Holds |  |
| 20 | Expiry and purge: which rows, rejected only if never passed | Step 5 | supported with a wording fix | Own design | Fix 3 |
| 21 | Abort and delete both, "not there" is done; abort after the join leaves the object | Step 5 | supported | Rerun: NoSuchUpload, object still there; repeats harmless |  |
| 22 | One statement removes the row and releases quota once; grants and jobs cascade | Step 5 | supported | Rerun on PostgreSQL 16: used 500, 500, 400, 400. Cascade is a schema choice |  |
| 23 | Race: table stood in; about 230 to 280 of 500 bad; conditional none; expiry alike | Step 5 | supported | Rerun: 250, 261, 276 and 254, 254, 277; conditional 0 |  |
| 24 | Part address after completion: "no such upload", object unchanged | Step 6, self-check 1 | supported | Rerun on Versity, named |  |
| 25 | Single signed upload reused swaps the object on the test store | Step 6 | supported | Rerun |  |
| 26 | "Live" grant; who may download | Step 7 | own inference | Holds |  |
| 27 | Failover or database restore can undo a revoke or delete; wait for the replica, re-apply | Step 7 | own inference | Holds. Missing from the ledger list | Fix 4 |
| 28 | Download begun before expiry finished; new request 403; Range and headers obeyed; store named | Step 7 | supported | Rerun |  |
| 29 | S3 session judgement: "we would likely use it there" | Step 3 | own inference | Labelled |  |
| 30 | App signs no new downloads after delete; one signed lives 60 s | Step 8 | supported | Agrees with step 7 |  |
| 31 | Uploadcare: monitoring scan, transactions held, failing or slow about ten hours, files removed by hand | Mistakes | supported | Postmortem summary, root cause, 02:58 entry |  |
| 32 | 5% stop half way, 5 MB of parts on average: 2.5 TB a day, 17.5 TB, about 910 TB | Going deeper | supported | Arithmetic redone |  |
| 33 | App starts, lists, completes uploads; bytes both ways | Whole design figure and alt | supported | Rendered: app-to-store arrow present, client arrow two-headed |  |
| 34 | State figure and alt: rescan, false alarm, 7 days if never passed | State figure | supported | Rendered; matches the text. The return to `deleted` and the confirmed purge are not drawn |  |
| 35 | Ledger: integrity page, no full-object SHA-256 | Sources | supported | Passage found |  |
| 36 | Ledger: conditional writes, preventing overwrites | Sources | supported | Passage found |  |
| 37 | Ledger: ClamAV sample, size limits and alert default | Sources | supported | Passage found |  |
| 38 | Ledger: web.dev use | Sources | supported | Claim 1 |  |
| 39 | Ledger: multipart limits and lifecycle now in the research log | Sources | supported | W14, W15 |  |
| 40 | Tests ran on Versity 1.12 and PostgreSQL 16, not a cloud service | Sources | supported | Image reports v1.12.0 |  |

## Ledger

Access levels are honest. The three sources round 1 had not seen in the log
(integrity, conditional writes, ClamAV) are now read by this check at
`partial read`, so the rows stand; the log may add "fact check 2" beside
"read by review 1". Only gap: fix 4.

## Links

All 19 external links returned 200. All internal pages and both figures exist.
Robots files allow the paths read; GitHub's block naming AI clients does not
disallow `/blob/`, and it was read once.

## Not checked

- Nothing was run against AWS S3 or Google Cloud Storage.
- Sources behind claims unchanged since round 1 were not reread.
- Pictures were rendered in light colours only.
- The reruns used the scripts in this folder, in containers of this check's own,
  since removed.
