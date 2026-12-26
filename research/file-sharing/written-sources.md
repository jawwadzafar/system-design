# Written sources: a file upload and sharing service (step 71)

Researched 2026-12-26. Brief: upload large files over poor networks, store,
share by link or account, download safely. In scope: resumable upload, chunking,
integrity, deduplication, permissions, links, unsafe content, deletion. Out of
scope (published): why files go in object storage (`blob-storage`), CDN choice
(`use-a-cdn`).

## Source access log

Fetched with curl (default client name) after checking robots files. Figures
were not seen. "Partial" means searched passages or lines cut in display.

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | tus resumable upload protocol 1.0, https://tus.io/protocols/resumable-upload | partial read | Offset, PATCH, 409, checksum passages |
| W2 | IETF draft, Resumable Uploads for HTTP, https://datatracker.ietf.org/doc/draft-ietf-httpbis-resumable-upload/ | partial read | Offset, complete and limits fields. A draft, not a standard |
| W3 | Google Cloud Storage, resumable uploads, https://docs.cloud.google.com/storage/docs/resumable-uploads | partial read | Session URI and lifetime |
| W4 | S3, presigned URLs, https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html | partial read | Reuse, expiry, checksums |
| W5 | S3, multipart upload, https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html | partial read | Parts, checksums |
| W6 | Dropbox, "Streaming File Synchronization", 2014, https://dropbox.tech/infrastructure/streaming-file-synchronization | partial read | Nearly whole |
| W7 | Dropbox, "Rewriting the heart of our sync engine", 2020, https://dropbox.tech/infrastructure/rewriting-the-heart-of-our-sync-engine | partial read | Data model, testing, protocol |
| W8 | Mulazzani et al., "Dark Clouds on the Horizon", USENIX Security 2011, https://www.usenix.org/legacy/event/sec11/tech/full_papers/Mulazzani.pdf | partial read | Abstract, introduction, attack and defence passages |
| W9 | Pang et al., Zanzibar, USENIX ATC 2019, Google's copy https://storage.googleapis.com/gweb-research2023-media/pubtools/5068.pdf | partial read | Abstract and start of introduction |
| W10 | OWASP File Upload Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html | partial read | Validation and storage bullets |
| W11 | web.dev, "Securely hosting user data", https://web.dev/articles/securely-hosting-user-data | partial read | Sandbox domains and headers |
| W12 | Google Workspace, link-sharing security update, https://knowledge.workspace.google.com/admin/drive/manage-the-link-sharing-security-update-for-files | partial read | Resource keys |
| W13 | Muthitacharoen et al., LBFS, SOSP 2001, authors' copy https://pdos.csail.mit.edu/papers/lbfs:sosp01/lbfs.pdf | abstract only | Abstract and opening |
| W14 | S3, multipart upload limits, https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html (read 2026-12-25) | full text read | Part sizes and count |
| W15 | S3, lifecycle rule for incomplete uploads, https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html (read 2026-12-25) | partial read | Abort rule |
| W16 | S3, checking object integrity, https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-upload.html (read by review 1) | partial read | Full-object checksums |
| W17 | S3, conditional writes, https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html (read by review 1) | partial read | Overwrite prevention |
| W18 | ClamAV, sample clamd configuration, https://github.com/Cisco-Talos/clamav/blob/main/etc/clamd.conf.sample (read by review 1) | partial read | Comments on MaxFileSize and AlertExceedsMax |
| - | Harnik et al. on deduplication side channels, eprint.iacr.org | could not access | Robots file disallows |
| - | GitHub blog on user content domains | could not access | 404 at the guessed address |

## Findings

### Upload
- tus: the client asks for the current offset and sends from there; a mismatched
  offset gets 409 and changes nothing; a checksum extension exists. (W1)
  [verified: read in source]
- The IETF draft standardises the same idea with `Upload-Offset` and
  `Upload-Complete`, and server limits including a remaining lifetime. (W2)
  [verified: read in source]
- Google's session URI stays valid for up to a week and can be handed to a
  browser. (W3) [verified: read in source]. Treat it as a credential. [derived]
- A presigned URL can be used repeatedly until it expires; one made with
  temporary credentials dies with them. (W4) [verified: read in source]
- Multipart parts can go in any order, and a full-object checksum can be
  validated server-side. (W5) [verified: read in source]

### Metadata, chunks and sync
- Dropbox splits files into 4 MB blocks hashed with SHA-256. A file version is
  a list of hashes in an append-only journal; a block store knows nothing of
  files. Commit first asks which blocks are missing; the client uploads those
  and commits again. Clients keep a cursor into the journal. (W6)
  [verified: read in source]
- The old sync engine's data model had no stable file identity across moves; a
  move as delete plus add could leave a file missing. (W7) [verified: read in source]

### Deduplication risk
- Skipping an upload because the server already has that hash lets someone who
  knows only the hashes link to the data, and leaks whether it exists. The
  authors propose proof of possession. (W8) [verified: read in source]
- Scope deduplication to what the user may already read, or do not skip the
  upload. [derived; see the Dropbox account in the talks notes]

### Permissions and links
- Zanzibar stores access rules as relations and checks them centrally; its
  decisions respect the causal order of changes, so a removed user does not see
  content added afterwards. (W9) [verified: read in source]; the example is
  [derived].
- Drive added a resource key to some file links so that knowing the file ID is
  not enough; people who already opened the file keep access. (W12)
  [verified: read in source]

### Serving untrusted files
- Do not trust the declared content type, allow-list extensions, rename files,
  limit size, store outside the web root. (W10) [verified: read in source]
- Serve user content from a separate sandbox domain, or set a safe content type
  with `nosniff` and a sandbox policy. Cookies do not reach a sandbox domain, so
  private files then need capability URLs or separate cookies. (W11)
  [verified: read in source]

### Added after review 1
- In a multipart upload, S3 full-object checksums are CRC only; SHA and MD5 are
  not available for the full object. (W16) [verified: read by reviewers]
- S3 conditional writes (`If-None-Match`) can prevent overwrites. (W17)
  [verified: read by reviewer]. That a presigned address can carry it is our
  inference, untested.
- ClamAV sample configuration: files over `MaxFileSize` (default 100M) are not
  scanned; it cannot scan files over 2 GB; `AlertExceedsMax` defaults to no.
  (W18) [verified: read by reviewer]

## Numbers

| Value | Conditions | Source |
|---|---|---|
| 4 MB blocks, SHA-256 | Dropbox, 2014 | W6 |
| Upload session up to 1 week | Google Cloud Storage docs, read 2026-12-26 | W3 |
| Presigned URL at most 7 days with IAM user credentials | S3 docs | W4 |
| 95th percentile under 10 ms, availability above 99.999% over 3 years | Zanzibar authorisation checks, 2019 | W9 |

Derived: a 1 GB file in 4 MB blocks is about 250 hashes, 8 KB of hash data at 32
bytes each.

## Disagreements and open questions
- Chunking: fixed blocks (W6) versus content-defined chunks that survive
  insertions (W13, abstract only; re-read before relying).
- Virus scanning: only as part of Uploadcare's background work (talks notes);
  no source read on design of scanning gates. Unverified.
- Quotas, abuse reporting and legal takedown: not researched.

## Further reading picks
- W6, short: the best single account of the upload and commit protocol.
- W1, short: resumption in plain terms.
- W11, medium: safe serving.
- W9, long: permissions at scale.
