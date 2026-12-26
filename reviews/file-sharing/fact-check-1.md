# Fact check 1: file-sharing

**FAIL**

One claim misstates its source (web.dev, number 34).
Counts: 23 supported, 10 supported with a wording fix, 1 not supported, 0 could not verify, 17 own inference (51 claims).

## Fixes that matter most

1. web.dev does not advise a separate domain for downloads; re-attribute.
2. S3 cannot validate a whole-file SHA-256 on a multipart upload (CRC only).
3. Name the test store (not S3) in steps 6 and 7, and say a table stood in for the store in the race test.
4. Draw the app-to-store arrow.
5. Uploadcare: 'failing or slow', not 'failed'.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Brief: 5 GB, 1M uploads of 10 MB, 5M downloads, x3 peak, 1 minute, 30 days | The brief | own inference | Listed as ours |  |
| 2 | 12/35 uploads, 58/174 downloads a second | Step 2 | own inference | Redone; holds |  |
| 3 | 10 TB/day, 116/347 MB/s; 50 TB/day, 579/1,736 MB/s | Step 2 | own inference | Redone; holds. 10 MB per download is stated |  |
| 4 | 3.65 PB a year; 1 GB and 365 GB of rows; 175 writes + 174 checks | Step 2 | own inference | Redone; holds; assumptions stated |  |
| 5 | Signed address permits one action for a limited time | Step 3 | supported | AWS presigned URLs |  |
| 6 | Multipart: numbered parts joined on completion | Step 3 | supported | AWS multipart overview |  |
| 7 | S3 parts 5 MiB to 5 GiB, last smaller, at most 10,000 | Step 3 | supported | AWS qfacts table |  |
| 8 | 625 parts; 4.2 GB/s; 40,000 s, about 11 hours | Step 3 | own inference | 5,000/8; 2 x 2,083 MB/s; 40,000 Mbit at 1 Mbit/s |  |
| 9 | Comparison table | Step 3 | own inference | Listed as ours; block-row assumption stated |  |
| 10 | tus: open protocol; client asks the offset and continues | Step 3 | supported | tus 1.0, HEAD and Upload-Offset |  |
| 11 | Dropbox 2014: hashes of 4 MB blocks; only missing blocks sent | Step 3 | supported | Streaming File Synchronization, blocklist and 'need blocks' |  |
| 12 | Google Cloud Storage offers a resumable session | Step 3 | supported | GCS resumable uploads |  |
| 13 | That session 'is as good as ours on that store' | Step 3 | own inference | Not in the source, not in the ours-list; no per-part checksum was compared | Say 'we would likely use it there', as our judgement |
| 14 | Three calls; repeat of Create returns the same upload; 1-hour part address | Step 4 | own inference | Listed as ours |  |
| 15 | Checksum signed into the address; wrong bytes refused | Step 4 | supported | AWS presigned URLs (checksums). Rerun: BadDigest; omitting the header gave 403. Test used Content-MD5 |  |
| 16 | 8 MB takes 64 s; the most one connection loses at one part at a time | Step 4 | own inference | Holds |  |
| 17 | Versity 1.12 is not S3: cut part 3 leaves 1 and 2; flipped bit refused; joined file identical | Step 4 | supported | Rerun, scripts in this folder; image reports v1.12.0. Label is clear |  |
| 18 | 'S3 can also validate a full-object checksum itself', straight after SHA-256 | Step 4 | supported with a wording fix | AWS checking-object-integrity: in multipart, full-object checksums are CRC only; SHA and MD5 are not available | Say 'S3 can validate a full-object CRC, not the SHA-256, of a multipart upload'. Important: as written a reader will expect S3 to check the SHA-256 |
| 19 | Store took 20 MB into a planned 8 MB part; app must add up sizes | Step 4 | supported | Rerun: 200. Test store only; S3 allows parts to 5 GiB |  |
| 20 | 'An address that writes a part is a key to your storage' | Step 4 | supported with a wording fix | AWS calls presigned URLs bearer tokens, limited to the signed operation | It is a key to that one write; say the same for download addresses |
| 21 | Blob storage page says bytes first, then row | Step 5 | supported | blob-storage.md |  |
| 22 | States, conditional updates, completion order, crash table, expiry and purge jobs, SQL | Step 5 and state figure | own inference | Listed as ours; reasoning holds |  |
| 23 | Backstop bucket rule aborts unfinished multipart uploads | Step 5 | supported | AWS lifecycle page, AbortIncompleteMultipartUpload |  |
| 24 | 500 races on PostgreSQL 16: 232 to 268 bad files in three runs; conditional none; completion vs expiry alike | Step 5 | supported with a wording fix | Two reruns: check-then-write 231 to 278, conditional 0 in all. 'Bytes' are rows in a second table, not an object store | Say a table stood in for the store; give 'about 230 to 280' or keep 'in our three runs' |
| 25 | Gate: sign only for clean files; private bucket | Step 6 | own inference | Listed as ours |  |
| 26 | S3: signed address reusable until expiry; upload to an existing key replaces | Step 6 | supported | AWS presigned URLs |  |
| 27 | With one signed upload a client can swap the file after the verdict | Step 6 | supported with a wording fix | True by default, rerun. AWS conditional-writes page: If-None-Match can prevent overwrites | Add 'unless the signed request forbids overwriting' (that a presigned address can carry this is our inference, untested) |
| 28 | Part address after completion: 'no such upload', object unchanged | Step 6 | supported with a wording fix | Rerun. AWS error text for NoSuchUpload covers completed uploads, so S3 documents it | Name the store here ('Versity, not S3'); each step opens on its own |
| 29 | 347 MB/s, 7 workers at 50 MB/s, fraction of a second, 100 s | Step 6 | own inference | Redone; 50 MB/s is a stated supposition |  |
| 30 | Scanner failure handling, isolation, rescan; no source read on scan gates | Step 6 | own inference | Labelled on the page |  |
| 31 | Grants table, link token, read the primary, 60 s, private no-store | Step 7 | own inference | Listed as ours |  |
| 32 | S3 checks expiry when a request starts | Step 7 | supported | AWS presigned URLs, expiration |  |
| 33 | Test: download begun before expiry finished; new request 403; Range honoured; attachment and neutral type obeyed | Step 7 | supported with a wording fix | All reproduced on Versity | Say 'our test store (not S3)' at first mention in the step |
| 34 | 'The web.dev guide advises a separate domain for user content' | Step 7 | not supported | web.dev calls sandbox domains the classic solution and says inactive content such as images and downloads can now be served safely without one, using Content-Type, nosniff, attachment and CSP headers; an isolated subdomain appears only as extra hardening | Attribute the separate domain to us, or say: the guide describes a separate domain as the established approach and, for downloads, says strict headers can suffice, with a separate subdomain as extra defence |
| 35 | Cookies do not follow to another domain, so the address carries permission | Step 7 | supported | web.dev: capability URLs or separate cookies |  |
| 36 | OWASP, a web security project: listed extensions, rename files | Step 7 | supported | File Upload Cheat Sheet |  |
| 37 | 'Downloads stop at once for new requests' on delete | Step 8 | supported with a wording fix | Step 7 of the page: an address already signed lives up to 60 s | Say 'the app signs no new downloads' |
| 38 | 2011 study: hash-only skip lets a hash holder link to data and learn it exists; authors propose proof of possession | Step 8 | supported | Mulazzani: hash manipulation attack, torrent hit test, data possession proofs |  |
| 39 | Jayakar, early Dropbox sync engineer: saved less than expected, clean-up hard, re-upload during delete | Step 8 | supported | localfirst.fm 23 transcript, about 0:24 to 0:27 |  |
| 40 | Drawing: app, database, store, scanners, clean-up; no broker, cache or CDN | Whole design, figure and alt | supported with a wording fix | Rendered. Steps 4 and 5 have the app start, list and complete uploads at the store, but no app-to-store arrow. The client-store arrow points one way though alt says downloads too | Add the app-to-store arrow; make the client-store arrow two-headed |
| 41 | State figure: states, restore, rejected to purging | State figure and alt | own inference | Consistent with step 5 except that rejected to purging is in no text | Add one sentence saying the job purges rejected files |
| 42 | Zulip 2023: deleting a message deleted shared attachments; permanent after 30 days; no extra copies; most unrecoverable | Mistakes | supported | Zulip post |  |
| 43 | UploadThing 10 Sep 2024: edge-cache rewrite, all file addresses failed 53 minutes, no data lost | Mistakes | supported | UploadThing report, 08:51 to 09:44 UTC |  |
| 44 | Uploadcare Dec 2025: monitoring scan slowed workers holding transactions; connections ran out; 'uploads failed for about ten hours'; orphans removed by hand | Mistakes | supported with a wording fix | Postmortem: ten hours of elevated upload error rates and latency, also REST API and dashboard | 'uploads were failing or slow for about ten hours' |
| 45 | Dropbox 2011: logins without the right password for about four hours | Mistakes | supported | Post: 1:54pm to 5:46pm |  |
| 46 | Ten times: 350, 1,740, 1,750; 70 scanners; 3.65 TB rows; 36.5 PB | Going deeper | own inference | Redone; holds |  |
| 47 | 5% stop half way 'leaving 5 MB': 250 GB/day, 1.75 TB, 91 TB/year | Going deeper | supported with a wording fix | Arithmetic holds. But with 8 MB parts a 10 MB file stopped half way has no complete part, and the rerun shows a cut part is not kept | Say 'suppose each leaves 5 MB of completed parts' |
| 48 | Zanzibar: central rules as relations; respects order of changes; removed user does not see later content | Senior colleague | supported | Pang et al., abstract and section 2 (new enemy) |  |
| 49 | Check-yourself answers | Check yourself | own inference | Follow from the page; part addresses after completion, see NoSuchUpload above |  |
| 50 | Further reading descriptions | Read or watch next | supported | All four opened |  |
| 51 | Tests ran on Versity 1.12 and PostgreSQL 16, not a cloud service; omissions list | Sources | supported | Reruns; versions match |  |

## Ledger

- Access levels are honest against what I could open. Nothing rests on memory or a summary alone. No talk is implied watched.
- The multipart-limits and lifecycle rows are not in this step's research log (dated 2026-12-25). Add them to the log. I read the limits page in full and the lifecycle page in part.
- The web.dev row's 'Separate domain' needs fix 1 above.
- Optional additions, if the wording fixes use them: AWS 'Checking object integrity', 'Conditional writes' and the CompleteMultipartUpload error list (all read in part by this check).

## Links

All external links returned 200 and match their descriptions. Internal page links and both images exist. Robots files were checked first; none refuses AI clients for the paths read.

## Test scripts

`s3_behaviour.py` and `state_races.py` in this folder: the writer's scripts with addresses and credentials moved to environment variables. No hostnames, IPs or personal paths. Rerun against Versity S3 Gateway v1.12.0 and PostgreSQL 16 in throwaway containers, since removed. The header-omitted check in claim 15 was an extra one-off.

## Not checked

- Nothing was run against AWS S3 or Google Cloud Storage.
- Figures inside the sources were not seen. The pictures were rendered for geometry without fonts; labels were read from the SVG text.
- Browser resume behaviour (the page says it was not tested).
