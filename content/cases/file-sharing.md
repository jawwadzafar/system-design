---
title: "A file upload and sharing service"
slug: file-sharing
type: case-study
stage: case-studies
learned:
  - "Design a resumable upload that sends file bytes straight to the store and checks them before anyone downloads."
  - "Keep rows and stored bytes in step through uploads, scans, deletes and restores with conditional updates."
  - "State how long a revoked link keeps working when downloads use signed addresses."
summary: "Design file upload and sharing: sizing, resumable uploads, integrity, scan gating, sharing and revocation, deletion, and why to leave deduplication out."
minutes: 20
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/file-sharing/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/file-sharing/comprehension-1.md
last_reviewed: 2026-12-26
---

# A file upload and sharing service

## The brief

Design a service where people upload files up to 5 GB, often over poor
mobile networks, and share them with named accounts or by link.

Each day brings 1,000,000 uploads averaging 10 MB, and 5,000,000 downloads.
Peaks are three times the average.

Nobody may download a file before it is scanned for malware. After access is
revoked, no new download may start more than one minute later. Deleted files
can be restored for 30 days.

## Before you start

It leans on these earlier steps:

- [Where do large files go?](../decisions/blob-storage.md) An object store, a
  row per file, signed addresses and orphans. This case applies them.
- [What belongs at the edge?](../decisions/use-a-cdn.md)
- [How big is it? Estimating load](../decisions/estimate-load.md)
- [A queue or a log?](../decisions/queue-or-log.md)
- [What makes an operation safe to repeat?](../decisions/idempotency.md)
- [What does a transaction promise?](../blocks/transactions.md)

## Your turn

Take 45 minutes and paper, before opening anything.

1. What would you assume that the brief does not say?
2. How many requests and how many bytes arrive at the peak?
3. A phone loses its connection 3 GB into an upload. What happens next, and
   how do you know the file arrived intact?
4. What rows exist, and when? Name each crash that leaves rows and stored
   bytes disagreeing.
5. Who may download, how is that checked, and what does revoking do?
6. Where does the malware scan sit, and what could get around it?
7. A user deletes a file, then changes their mind. What runs, and when?
8. Two users upload the same file. Do you store it once?
9. Traffic grows ten times. What changes first?

## A worked answer

One reasonable design, not the only one. Decide each step before opening it.

### Step 1: fix the promises

Decide what the service guarantees, and what you leave out.

<details>
<summary>Assumptions to add before designing</summary>

- **A file never changes.** A new version is a new file. Syncing edits
  between devices is a different product.
- **Revoking stops new downloads.** One already running may finish.
- **A file that cannot be scanned is not released.**
- **One region,** and files are kept until someone deletes them.
- **Sign-in exists.** Each account has a storage quota.
- Out of scope: previews, search, folders, abuse reports and legal takedown.

</details>

### Step 2: count the load

Work out requests, bytes and storage, then see which of them is large.

<details>
<summary>The arithmetic</summary>

A day has 86,400 seconds.

```text
uploads   1,000,000 / 86,400
          = 12 a second
  peak    x 3 = 35
downloads 5,000,000 / 86,400
          = 58 a second
  peak    x 3 = 174

bytes in  1,000,000 x 10 MB
          = 10 TB a day
          10 TB / 86,400 s
          = 116 MB/s
  peak    x 3 = 347 MB/s
bytes out 5,000,000 x 10 MB
          = 50 TB a day
          50 TB / 86,400 s
          = 579 MB/s
  peak    x 3 = 1,736 MB/s
```

The download sizes assume an average download is also 10 MB.

**Storage.** 10 TB a day × 365 = 3,650 TB, about 3.65 PB (petabytes) a year,
before the store's own copies.

**Rows.** Suppose a file's rows, with its sharing records, take 1 KB. That is
1 GB a day and 365 GB a year. Each upload changes rows about five times, so
35 × 5 = 175 writes a second at peak, plus 174 permission checks.

The requests are few and the bytes are many. Suppose your database manages a
few thousand small writes a second; test it. Then 175 is more than ten times
under, and one primary (the database server that takes writes) with a replica
(a copy that follows it) will do. The bytes are what shape the
design.

</details>

### Step 3: choose the path for the bytes

Decide what the file travels through, going in and coming out.

<details>
<summary>Our answer, and the designs it beats here</summary>

The app never touches file bytes. It hands the client **signed addresses**,
web addresses that each permit one action for a limited time, and the client
sends and fetches bytes at the object store.

Large files go up as a **multipart upload**: the store takes numbered parts
and joins them when told the upload is complete. We use it for every file, in
8 MB parts, so there is one path to test. S3, Amazon's object store, allows
parts from 5 MiB (mebibytes, just over 5 MB) to 5 GiB, the last one smaller,
and at most 10,000 of them. A 5 GB file is 5,000 ÷ 8 = 625 parts.

The same peak through four designs:

| Design | Bytes via you | A drop costs |
|---|---|---|
| Via the app, resumable | 4.2 GB/s | The unsaved tail |
| One signed upload | None in the app | All of it |
| Parts (ours) | None in the app | Parts in flight |
| Blocks by hash | 4.2 GB/s | Blocks in flight |

4.2 GB/s is every byte in and out of your servers: 2 × (347 + 1,736) MB/s. The
block row assumes your servers receive and assemble the blocks. In all four,
the scanners still read every upload.

- **Through the app** can use tus, an open protocol for resumable uploads: the
  client asks how far the server got and continues from there. It is less to
  build, and it can cut off a download the moment access is revoked. At a
  tenth of this traffic we would look hard at it.
- **One signed upload** restarts from zero. At 1 Mbit/s, 5 GB takes 40,000
  seconds, about 11 hours.
- **Blocks by hash** is how Dropbox described its file sync in 2014: a file is
  a list of hashes of 4 MB blocks, and only missing blocks are sent. It wins
  when large files are edited and synced. Ours never change.
- **The store's own resumable session**, which Google Cloud Storage offers: we
  would likely use it there. That is our judgement.

No CDN (content delivery network, a rented cache near users): each download
here is checked per user, and signed addresses differ.

</details>

### Step 4: survive a dropped upload

Decide what the client does after a lost connection, and what proves the file
is whole.

<details>
<summary>Our answer on resume and integrity</summary>

Three calls to the app for a small file:

1. **Create.** The client sends name, size and a new unique ID. The app
   reserves quota, writes a row, starts a multipart upload, and returns the
   upload's ID. Repeating the call with the same ID returns the same upload.
2. **Sign.** The client sends a checksum for each of the next few parts. A
   **checksum** is a short value computed from bytes, which changes if they
   do. The app returns one address per part, valid for an hour, with the
   checksum and the part's exact length signed into it. The app works out that
   length from the declared size, and signs no part beyond it.
3. **Complete.** The client sends the SHA-256 hash of the whole file, which
   is a long checksum, and asks the app to finish. Step 5 says what a repeated
   call does.

**After a drop,** the client asks the app which parts the store holds, gets
new addresses for the missing ones, and sends only those. At 1 Mbit/s an 8 MB
part takes 64 seconds, so that is the most one connection loses when it sends
one part at a time.

We tried this on Versity S3 Gateway 1.12, an S3-compatible server in a
container, not on S3 itself:

- We cut a connection half way through part 3. The listing showed parts 1 and
  2 only.
- A part with one bit flipped, sent to an address carrying the right checksum,
  was refused.
- An address signed for an 8 MiB part refused 20 MiB and accepted exactly
  8 MiB.
- After resending, the joined file matched the original byte for byte.

**What each check covers.** The part checksum catches damage on the way. The
whole-file hash catches a wrong part list, or a file that changed on the phone
between two sittings. The scanner reads every byte anyway, so it computes the
hash and compares; a mismatch means `rejected`, and the owner is told. S3 can
validate a full-object CRC (a shorter kind of checksum), not the SHA-256, of a
multipart upload.

**Size.** With no length signed, our test store accepted 20 MB into what we
planned as an 8 MB part. The signed length keeps a client
from storing more than its declared size, which quota has reserved, even if it
never calls "complete". Check that your store enforces it. As a
second check, the app lists the parts before completing and aborts if the
sizes do not add up. It completes with the ETags (the store's identifier for
each part) from that same listing. In our test, a part replaced between that listing
and completion made the join fail; then list and check again.

An address that writes a part is a key to that one write, and a download
address to that one read. Keep both out of logs.

</details>

### Step 5: keep rows and bytes in step

Decide the states of a file, and what happens after a crash between two
systems.

<details>
<summary>Our answer on states and crashes</summary>

The [blob storage page](../decisions/blob-storage.md) says bytes first, then
the row. Here a row comes first, marked `uploading`, so every upload in the
store has a row that knows about it, unless the database loses recent rows
(step 7). No user sees the file as ready until
after the bytes are there.

![The states of a file, top to bottom. Uploading, then completing, then scanning, then clean; only a clean file can be downloaded. Scanning can end in rejected, which is purged after 7 days if the file never passed a scan. A rescan can also reject a clean or deleted file; a false alarm goes back to scanning, or to deleted; a confirmed hit is purged. A clean file that is deleted can be restored for 30 days. Purging removes the bytes and then the row, and is also where abandoned uploads end.](../assets/file-sharing/file-states.svg)

*Figure: one row per file, and the states it moves through.*

**Every move is a conditional update**: change the state only if it is still
the one you expect, and check that one row changed.

```sql
UPDATE files SET state = 'purging'
WHERE id = $1 AND state = 'deleted'
  AND deleted_at <
      now() - interval '30 days';
```

Completing goes like this. Move `uploading` to `completing`. Tell the store to
join the parts. Then, in one transaction, move to `scanning` and add a scan
job to a jobs table. Never hold a database transaction open while you call the
store.

A retried "complete" may change no row. Then read the state: from `completing`,
carry on; from `scanning` or `clean`, answer success; otherwise report the
failure.

| Failure | Leaves | Repair |
|---|---|---|
| No part sent | A row | Expiry job |
| During parts | Parts | Resume, or expiry |
| After the join | An object | "Complete" again |
| Scanner dies | A job | Sweep, retry |
| Mid purge | A row | Purge again |

"Sweep, retry": as in the [queue step](../decisions/queue-or-log.md), a sweep
frees a dead worker's job and another worker takes it.

"After the join" means before the row reached `scanning`. The retry may find
that the upload no longer exists. Then the app checks whether the object is
there with the right size, and carries on.

One clean-up job does the expiry and purge work. Three kinds of row move to
`purging`, each by a conditional update. The
**expiry job** moves rows stuck in `uploading` for 7 days, or in `completing`
for a day. The **purge job** claims `deleted` rows after 30 days, and
`rejected` rows after 7 days, but only for files that never passed a scan. A
column records that. Step 6 adds a fourth kind: a confirmed rescan hit.

For each `purging` row, the clean-up job aborts the upload **and** deletes the object, treating "not there" as
done for each. It needs both: a row stuck in `completing` may already have been
joined, and aborting then leaves the object behind. Last, one statement removes
the row and releases the quota, so a repeat cannot release it twice (grants
and scan jobs cascade with the row):

```sql
WITH gone AS (
  DELETE FROM files
  WHERE id = $1 AND state = 'purging'
  RETURNING owner_id, size
)
UPDATE accounts a
SET used = a.used - gone.size
FROM gone WHERE a.id = gone.owner_id;
```

As a backstop, give the bucket the rule that aborts unfinished multipart
uploads, with a longer limit than yours.

Why the condition matters: we raced two actors 500 times on PostgreSQL 16,
with random pauses of a few milliseconds. One restored a file while another
purged it. A table stood in for the object store. Reading the state and then
writing it left about 230 to 280 of 500 files marked restored with their bytes
gone. The conditional update left none. A completion racing an expiry behaved
the same way. The counts depend on the pauses; the zero does not.

</details>

### Step 6: hold the file until it is scanned

Decide when a file becomes downloadable, and how someone might slip past.

<details>
<summary>Our answer on the scan gate</summary>

The gate is one rule: **the app signs a download only for a `clean` file.**
The bucket (the store's container for these files) is private, so there is no other way in.

The scan must also be of the bytes people will get. S3's documentation says a
signed address can be used again until it expires, and an upload to an
existing key replaces the object. So with one signed upload, a client can send
a harmless file, wait for the verdict, and send another to the same address,
unless the signed request forbids overwriting. S3's conditional writes (accepted only if a condition holds)
can forbid it; that a signed address can carry that condition is our inference,
untested. On our test store, Versity rather than S3, the second send replaced
the object.

Multipart closes this. On the same store, a part address used after completion
got "no such upload", and the object did not change. Check this on yours, and
never sign a whole-object upload for a key people download.

**A skipped file is not a clean file.** Release only when the scanner says it
read the whole file; hitting a limit on size, or on how deeply archives nest, counts as cannot
decide.
Check your scanner's largest file first. The sample configuration of ClamAV, an
open-source scanner, says files over `MaxFileSize` (default 100M) are not
scanned, that it cannot scan files over 2 GB, and that the alert for exceeding
limits is off by default: turn that alert on. It leaves the alert for encrypted
files, `AlertEncrypted`, off too: turn that on as well, or an encrypted archive
is not flagged. The 2 GB limit is under our 5 GB, so with it you need another
scanner or a lower cap.

**Cost.** The scanners read 347 MB/s at peak. Suppose one worker handles
50 MB/s: you need at least 7 just to keep up. Start near twice that, so a
backlog can drain. A 10 MB file waits a fraction of a second when the queue is
empty, and a 5 GB file holds one worker for 5,000 ÷ 50 = 100 seconds. Alert on
the age of the oldest waiting job.

**When the scanner cannot decide** (a timeout, a crash, a limit, an encrypted
archive), retry a few times, so one hostile file cannot occupy every worker.
Retries are not used up while the scanner itself is down, or an outage would
reject new uploads in bulk. Then move the file to `rejected` and tell its owner. Run scanners isolated,
with no more access than reading that file and reporting.

`clean` means "passed the scanner we had that day". Keep the right to rescan.
Rescan `clean` and `deleted` files, since restore returns a file straight to
`clean`, and move files it flags to `rejected`. A rescan that cannot decide
changes nothing. A new detection rule can be wrong, so these files are blocked and
kept until a person decides; until then the owner cannot restore them. Once the rule is
corrected, a false alarm goes back to `scanning`, or to `deleted` if the owner had deleted it, with
its 30 days starting again, so that a long review does not leave it due for
purge at once. A confirmed one goes to `purging`. We read no source on how to
design a scanning gate, so the design of this step is our own.

</details>

### Step 7: share and revoke

Decide what a link is, what is checked on a download, and what revoking
changes.

<details>
<summary>Our answer on permissions and links</summary>

One table of grants: the file, then either an account or the hash of a link
token, with an expiry and a revoked time. A grant or token is **live** if it
has neither expired nor been revoked.

A **share link** points at your app, never at the store. It carries a long
random token. On each request the app reads the primary, not a replica that
may lag, and checks two things. The file is `clean`. And the caller owns it,
has a live grant or holds a live token. Then it redirects to a signed address that expires in
**60 seconds**. Mark the redirect `private, no-store`, so that no cache keeps it.

So after a revoke commits, the app signs nothing new, and the last address
dies within a minute. That meets the brief, with two limits:

- **A running download finishes.** S3 checks expiry when a request starts. On
  our test store (not S3), a download begun before expiry delivered all its
  bytes afterwards, while a new request got 403.
- **A saved copy is gone.** Revoking cannot reach it.

**A failover can undo a revoke or a delete.** In a failover, the replica takes
over from a failed primary. If the replica is behind when it
takes over, a revoked link or a deleted file works again, with no time limit. A
database restore does the same. So both should wait for the replica to confirm
them ([replication](../blocks/replication.md) covers that wait), and be re-applied after a restore from a record kept elsewhere.

**Resuming a download** asks the app again, so permission is checked again. It
then requests only the missing bytes with a `Range` header, which the store in
our test honoured. A browser's own resume button might retry the old address;
we did not test browsers.

**Serving strangers' files.** Our rule: never serve them from your app's
domain, so that an uploaded page cannot run as your app. The web.dev guide calls a separate domain the established approach, and
says that for downloads strict headers can be enough, with a separate subdomain
as extra defence. We use a separate domain anyway, which the store's address
gives us. Cookies do not follow there, so the address itself must carry the
permission. Sign each download so that the store sends it as an attachment with
a neutral content type; our test store obeyed both.

Do not trust the client's file name or content type. OWASP, a web security
project, advises allowing only listed extensions and renaming files. Here the
key is random, and the name is a column.

</details>

### Step 8: delete, restore and count copies

Decide what "delete" does, and whether two identical uploads are stored once.

<details>
<summary>Our answer on deletion and deduplication</summary>

**Delete** moves `clean` to `deleted` and records the time. The app signs no
new downloads; one already signed lives up to 60 seconds. **Restore** moves it
back. Only a `clean` file can be deleted this way: an unfinished upload expires,
and a file rejected on its first scan is purged after 7 days. After 30 days the purge job claims it with the update in step 5, so
restore and purge cannot both win.
Deleting frees no space for 30 days; say so where you show quota.

**Deduplication** means storing identical content once. We leave it out.

- **It can leak.** A 2011 study showed that if a service skips an upload
  because it already has that hash, someone who knows only the hashes can
  link to the data, and learn that it exists. Its authors propose that the
  client prove it holds the file.
- **It makes deletion dangerous.** Now several owners share the bytes. Sujay
  Jayakar, an early engineer on Dropbox's sync engine, recalled in an
  interview that it saved less than one might expect and made clean-up hard: a
  block could be uploaded again just as it was being deleted.

If the storage bill later forces it, deduplicate within one account, keep a
reference table, and test "delete one of two owners" first. We have no
trustworthy figure for what it would save.

</details>

### The whole design

Draw it first.

<details>
<summary>The drawing of the whole design</summary>

![The client asks the app for permission; the app checks a database holding file rows, grants and scan jobs, and starts, lists and completes uploads at a private object store. The client sends parts to, and downloads from, that store using signed addresses. Scan workers take jobs from the database and read files from the store; a clean-up job purges.](../assets/file-sharing/whole-design.svg)

*Figure: the parts, derived from the steps above.*

A few app processes, one database with a replica, one private bucket, a pool
of scanners and one clean-up job. No queue broker, cache or CDN.

</details>

## Where designs go wrong

<details>
<summary>Mistakes, and four real incidents</summary>

In the exercise:

- **Counting requests and missing the bytes.** 35 uploads and 174 downloads a second look
  small.
- **Signing one upload for the final key,** then scanning it.
- **Checking permission when the link is made,** not when it is used.
- **A clean-up that lists the bucket and deletes what it does not recognise.**
  After a database restore, newer files have no rows. Stop such jobs after a
  restore, and move suspects aside instead of deleting.

In production:

- **Deleting what others still use.** Zulip, a team chat product, reported in
  2023 that deleting one message also deleted attachments other messages used.
  After 30 days this was permanent, and with no extra copies most could not be
  recovered. *Defence, ours:* test the shared case, and delay the real delete.
- **The link layer fails.** UploadThing, a file upload service, reported that
  on 10 September 2024 a rewrite of addresses in an edge cache corrupted its
  entries, and all file addresses failed for 53 minutes. No data was lost.
- **Holding transactions over file work.** Uploadcare, a file service, reported
  that in December 2025 a monitoring agent listing a shared file system slowed
  workers that held database transactions open during file work. The
  connections ran out and uploads were failing or slow for about ten hours. Orphaned files
  were removed by hand.
- **The check itself breaks.** Dropbox reported that in 2011 a code change let
  logins succeed without the right password for about four hours.
  *Defence, ours:* test that revoked and uninvited callers are refused.

</details>

## Going deeper

### At ten times the load

<details>
<summary>What changes first</summary>

The app sees about 350 uploads and 1,740 downloads a second at peak, and the
database about 1,750 writes plus 1,740 checks. Measure before changing it.
Scanners need at least 70 workers. Rows reach 3.65 TB a year, so plan
[splitting the table](../decisions/shard-a-database.md) by file ID.

Storage is 36.5 PB a year, and that bill, not the request rate, is what forces
new choices: limits on how long files live, and cheaper storage classes for
old ones.

**Abandoned uploads** matter too. Suppose 5% of the 10,000,000 daily uploads
stop half way, each leaving 5 MB of parts on average: 2.5 TB a day. A 7-day
limit holds about 17.5 TB. No limit would add about 910 TB a year. Cap
unfinished uploads per account.

**A link that goes viral** sends every download to the store. A CDN that
checks signed requests at the edge could help; we have not designed that.

</details>

### What a senior colleague would push on

<details>
<summary>Objections and our replies</summary>

**"Sixty-second addresses are still a minute of leak."** Yes. If revoking must
cut a running transfer, the bytes must pass through something of yours that
checks as it sends, and you pay the 4.2 GB/s.

**"A grants table will not survive folders, groups and inheritance."** Agreed
that it gets hard. Google's Zanzibar paper describes a central service that
stores access rules as relations between people and objects. Its decisions
respect the order of changes, so a removed user does not see content added
afterwards. With one level of sharing we would not build that.

**"The database and the store can still drift."** They can: someone deletes by
hand, or a restore rewinds the rows. Run a regular comparison both ways that
reports and does not delete.

</details>

## Check yourself

**1. Why does the design use multipart upload even for small files?**

<details>
<summary>Answer</summary>

One path gives resume by part and a checksum per part. It also means no
address can replace a finished object: once the upload is completed, its part
addresses stop working, so the scanned bytes are the downloaded bytes.

</details>

**2. A customer wants revocation to take effect in 5 seconds. What changes,
and what stays?**

<details>
<summary>Answer</summary>

Signed downloads expire in under 5 seconds, so clients must start promptly and
ask again to resume. New downloads then stop in time. Running ones still
finish; stopping those needs the bytes to pass through your servers.

</details>

**3. Users report files that show as ready but fail to download with "not
found". People used the restore button that day. What do you suspect?**

<details>
<summary>Answer</summary>

Restore and purge both acting: one of them read the state and wrote it later,
without the condition. Make both conditional updates. Also check for a bucket
rule or a hand-run clean-up deleting objects that rows still name.

</details>

## Read or watch next

- **Dropbox, "Streaming File Synchronization"** (short). The upload and commit
  protocol for blocks.
  [Read](https://dropbox.tech/infrastructure/streaming-file-synchronization)
- **tus, the resumable upload protocol** (short; we read parts). Resume in
  plain terms. [Read](https://tus.io/protocols/resumable-upload)
- **web.dev, "Securely hosting user data"** (medium). Serving files from
  strangers. [Read](https://web.dev/articles/securely-hosting-user-data)
- **Zulip's data loss report** (a few minutes). Why deletion is hard.
  [Read](https://blog.zulip.com/2023/08/25/uploaded-file-data-loss-incident/)

## Sources

We watched and listened to nothing. Figures in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| [tus resumable upload protocol 1.0](https://tus.io/protocols/resumable-upload) | partial read | Asking for the offset and resuming |
| Google Cloud Storage, [Resumable uploads](https://docs.cloud.google.com/storage/docs/resumable-uploads) | partial read | The store's own upload session |
| AWS, [Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | partial read | Reuse until expiry, replacing an existing key, expiry checked at the start, checksums |
| AWS, [Multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) | partial read | Parts and completion |
| AWS, [Multipart upload limits](https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html), read 2026-12-25 | full text read | Part sizes and count |
| AWS, [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-upload.html), read 2026-12-26 | partial read | No full-object SHA-256 on multipart |
| AWS, [Conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html), read 2026-12-26 | partial read | Preventing overwrites |
| ClamAV, [clamd.conf sample](https://github.com/Cisco-Talos/clamav/blob/main/etc/clamd.conf.sample), read 2026-12-26 | partial read | File size limits, and the limit and encrypted-file alert defaults |
| AWS, [Lifecycle rule for incomplete uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html), read 2026-12-25 | partial read | The abort rule |
| Dropbox, [Streaming File Synchronization](https://dropbox.tech/infrastructure/streaming-file-synchronization), 2014 | partial read | Blocks by hash |
| Sujay Jayakar, [localfirst.fm episode 23](https://www.localfirst.fm/23/transcript), transcript | partial read | Deduplication savings and clean-up |
| Mulazzani and others, [Dark Clouds on the Horizon](https://www.usenix.org/legacy/event/sec11/tech/full_papers/Mulazzani.pdf), 2011 | partial read | The deduplication attack and defence |
| Pang and others, [Zanzibar](https://storage.googleapis.com/gweb-research2023-media/pubtools/5068.pdf), 2019 | partial read | Central permission checks |
| OWASP, [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | partial read | Extensions and renaming |
| web.dev, [Securely hosting user data](https://web.dev/articles/securely-hosting-user-data) | partial read | Separate domain or strict headers; cookies and capability addresses |
| [Zulip incident](https://blog.zulip.com/2023/08/25/uploaded-file-data-loss-incident/), 2023 | full text read | Deleted attachments |
| [UploadThing incident](https://docs.uploadthing.com/blog/incident-report-2024-09-10), 2024 | full text read | Failed file addresses |
| [Uploadcare incident](https://status.uploadcare.com/incidents/wbb64j910d6l), 2025 | partial read | Transactions held over file work |
| Dropbox, [Yesterday's Authentication Bug](https://blog.dropbox.com/topics/company/yesterdays-authentication-bug), 2011 | full text read | The login bug |

**Our own reasoning, not taken from a source:**

- The brief, its numbers and assumptions, all sizing, the 8 MB part and the
  comparison table.
- The three calls, the states, the conditional updates, the jobs, their
  limits, and the crash table.
- Using multipart to close the replace-after-scan gap, and the whole scan
  gate.
- The grants table, the 60-second address, the redirect header and the
  attachment download.
- The advice on failover and database restore, the signed part length and the
  ETag check.
- Leaving deduplication out, and what to do if it is added.
- The tests described in steps 4 to 7. They ran on one machine against Versity
  S3 Gateway 1.12 and PostgreSQL 16, not against a cloud service.

**Left out because we could not verify it:** scanner speeds and detection
rates; how S3 treats a repeated completion; deduplication savings; storage
prices.
