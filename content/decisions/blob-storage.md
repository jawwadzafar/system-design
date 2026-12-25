---
title: "Where do large files go?"
slug: blob-storage
type: decision
stage: decisions
learned:
  - "Choose between a database row, a server's disk, a shared file system and an object store for a file."
  - "Order the two writes so that a crash leaves an orphan and not a broken link."
  - "Find where rows and stored bytes have drifted apart, and clean up without deleting live files."
summary: "Put the bytes in an object store and keep a small row in the database that records the key; keep a file in a row only when it is under about 100 KB, small beside your other data and must change with its record; then plan for rows and bytes drifting apart."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/blob-storage/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/blob-storage/comprehension-1.md
last_reviewed: 2026-12-25
---

# Where do large files go?

## The short answer

**In an object store, with a database row that records where.** An
**object store** is a service that keeps whole files, each under a name.

Use a database row only if all three hold: each file is under about 100 KB
(our line), the total stays small beside the rest, and the file must change
in the same transaction as its record.

Use a server's own disk only for files you can lose, and a directory shared
between servers only for software that demands file paths.

Row and bytes can drift apart. Plan the clean-up from day one.

## Before you read

- A transaction makes several changes all-or-nothing, in one database. See
  [What does a transaction promise?](../blocks/transactions.md)
- A database keeps rows in fixed-size pages. See
  [How does a database store and find data?](../blocks/how-databases-work.md)
- Each write reaches every replica. See
  [How do copies of data stay in step?](../blocks/replication.md)

## In plain words

A courier photographs each parcel on the doorstep. The parcel tracker must
keep that photo, say 2 MB, and show it to the customer.
To the database the photo is a **file**: a run of bytes it never looks
inside, often called a blob (binary large object).

Three kinds of place could hold it.

- **In a database row**, as one more column beside the parcel's other fields.
- **On a file system.** Either a directory on the server's own disk, or a
  **shared file system**: one directory that several servers reach over the
  network.
- **In an object store.** You hand it the bytes and a name, called a **key**.
  It keeps them as an **object**: the bytes plus a few labels, such as the
  content type. Objects sit in a named container, a **bucket**.

The guide to Amazon S3, the object store Amazon launched in 2006, gives the
contract. A write replaces the whole object, and a reader gets the old
object or the new one, never a mixture.

The usual design splits the photo in two. The bytes go to the object store.
The database keeps a small row: the key, the size, the type and the parcel.
The PostgreSQL wiki and a 2006 Microsoft study describe it for files, Dropbox's engineers for blocks.

![The application writes a small row to the database and sends the photo's bytes to the object store. The row holds the parcel number, the object's key and the size. The object store holds one object under that key. An arrow from the key in the row to the object is marked as the only link between the two systems.](../assets/blob-storage/row-points-to-object.svg)

*A small row, a large object, one key.*

The catch: row and bytes now live in two systems. The 2006 study warns that
your application must keep them in step.

## When to choose what

### Four places, one default

| Place | Choose it when | What you give up |
|---|---|---|
| **Object store, key in a row** | Nothing below applies: the default | One transaction over row and bytes |
| **Database row** | Each file is under about 100 KB, the files total less than your other data, and file and record must change together | Database size: files can almost double it |
| **Server's own disk** | You can afford to lose the file at the next restart | The file, sooner or later |
| **Shared file system** | A program you cannot change needs file paths | Speed, and the care it needs to run |

The middle column is our reasoning.

### Small files that belong to a record can stay in rows

The PostgreSQL wiki's test is whether a record and its file must never be
seen one without the other. In a row, the file joins the transaction, the
replicas and the backups with nothing more to build.

That is also why large files hurt a database: each byte gets a row's
treatment. By the 2006 study, a database that guarantees transactions logs
data as well as storing it, so a large value usually goes to disk twice.
Every replica and backup then carries it; the wiki lists longer backups and
more database memory as minuses.

So two limits. The studies under "Rough numbers" put the per-file line
between about 100 KB and 1 MB on the systems tested; we take the lower end.
In total, our own rule of thumb: the files take less space than your other
data, so they at most double the database's size.

### A server's own disk is scratch space

The Twelve-Factor App, Adam Wiggins's guide to building web applications,
says not to assume a file on local disk will be there for a later request:
another process will probably serve it, and restarts tend to clear local
files. On Heroku, a hosting platform, files written to one server are
invisible to the others and discarded at each restart, which happens daily.

### A shared file system is for software that insists on paths

GitLab, which makes a code-hosting product, documents that NFS (Network File
System, a common shared file system) can stand in for object storage, but
usually advises against it, citing performance. Its page lists the care NFS
needs, such as file locking and a setting against losing data in a failure.

Keeping a shared file system only for programs that need paths is our rule.

### Let the bytes skip your application

Heroku warns that large uploads passing through your application can delay
other requests and cause timeouts. The other way: your application creates a
**signed address**, a web address carrying a signature that permits one
action on one object for a limited time, and the client sends the bytes
straight to the store. Heroku names the price: it can be harder to build,
and limits altering the file before it is stored.

Your application never sees those bytes arrive. Our answer, not a source's:
the client reports when the upload is done, and only then does your
application write the row. If no report comes, the bytes stay with no row. The guide to Rails, a web framework, notes a similar case.

### Order the two writes so a crash leaves litter, not a broken link

This ordering is our reasoning. To store, put the bytes in the store first
and write the row second. To delete, remove the row first and the bytes
second. A crash between the two then leaves an **orphan**: stored bytes
that no row points to. The opposite
order leaves a **dangling reference**: a row pointing at bytes that are not
there.

![Two orders for storing a file, each interrupted by a crash after the first write. Bytes first, then the row: the crash leaves an orphan, bytes that no row points to, which no user sees and a clean-up job removes later. Row first, then the bytes: the crash leaves a dangling reference, a row pointing at nothing, and the user sees a broken photo.](../assets/blob-storage/crash-between-two-writes.svg)

*Illustrative: the same crash, two leftovers.*

### The decision in one picture

![Three questions. First: can you afford to lose the file at the next restart? If yes, a server's own disk will do, as scratch. If no: are all three true, that each file is under about 100 KB, the files total less than your other data, and the file must change with its record? If yes, keep it in a database row. If no: does a program you cannot change need file paths? If yes, use a shared file system. If no, the default: bytes in an object store, with the key, size and type in a database row. Store the bytes first, then write the row. Delete the row first, then the bytes.](../assets/blob-storage/three-questions.svg)

In words: scratch on the server's disk; small files tied to a record in
rows; a shared file system only for software that demands paths; everything
else in an object store.

## What it costs

These are the costs of the default: bytes in an object store, a row in the
database.

- **No transaction covers both.** S3's guide says there is no all-or-nothing
  update even across two keys. So rows and bytes can disagree.
- **A clean-up job to own.** It deletes data, so it can delete the wrong
  data.
- **Backups come apart.** A database backup now holds the rows and not the
  bytes, so restoring it brings back no file. The wiki counts the reverse as
  a plus of rows: nothing outside for a backup to track.

- **Two sets of permissions.** The database has its access rules and the
  store has its own; you keep both right. The wiki lists this as a minus of
  files kept outside the database.
- **No partial change.** A write replaces the whole object, so changing one
  byte of a 2 MB photo means sending 2 MB again.
- **One more service to depend on.** With the store unreachable, there are
  no uploads and no downloads.

## Rough numbers

**Files outgrow rows quickly.** Suppose the tracker delivers 20,000 parcels a
day, each with a 2 MB photo and a 500-byte row. Photos: 20,000 × 2 MB =
40,000 MB = 40 GB a day. Rows: 20,000 × 500 bytes = 10,000,000 bytes = 10 MB
a day. The photos are 40,000 ÷ 10 = 4,000 times the rows.

**Where the size line falls.** A 2006 Microsoft Research study compared SQL
Server 2005 with the Windows file system on one machine with spinning disks.
The database handled objects under 256 KB better, and the file system those
over 1 MB. SQLite's 2011 test on one Linux workstation found database reads
faster below about 100 KB at its best page sizes, lower at the others.
Both are old and measure only reading and writing speed. We found no size
line for solid-state disks, and none for backup time or replication.
Our 100 KB is the lowest stated rule, not a current fact.

## How it fails

### The database fills with files

By MailPace's own 2023 account, this e-mail sending service kept attachments
in PostgreSQL rows as text, some 30 MB long. The database grew by several
gigabytes a day, and an outage followed when its disk filled. MailPace calls
the attachments one contributing factor.

*Defence:* MailPace added a background job that copies each attachment to an
object store after delivery, then clears the column.

### Rows and bytes disagree

Orphans come from an upload whose row was never written, and from a delete
that never reached the bytes. S3 adds a third source. It advises sending
files over about 100 MB as a **multipart upload**: in parts, where a failed
part is sent again alone. Its guide says the parts of an unfinished upload
stay stored and billed till aborted and never appear as an object.

*Defence:* a **sweep**, a regular job that deletes stored files no row points
to. Rails documents one that removes unattached files created over two days
ago. By our reading, the age limit protects uploads still in flight. For unfinished multipart uploads, S3 documents a bucket rule that
aborts them after a set number of days.

### A shared file system slows down

Facebook's 2010 paper on its photo store describes one photo per file on
NFS. With thousands of files in a directory, one read commonly took more
than ten disk operations.

*Defence, ours:* keep the shared file system for the few files that need
paths.

### The sweep deletes live files

Tinybird's 2026 account is an analogous case: a database engine's own
storage layer, not application uploads. Its clean-up gathered what was live,
worked out which stored objects looked unused, then deleted them. Some
gathering runs timed out unnoticed, so live objects looked unused and
were deleted, then restored.

*Defence:* Tinybird reports stricter list checks and safer hand-offs between
phases. Most GitLab clean-ups default to a dry run, and those for
object storage move suspects to a lost-and-found folder.

### The store cannot be reached

By Cloudflare's account, in February 2025 an operator's action disabled the
gateway in front of R2, its object store. Every operation failed for 59
minutes. No data was lost. Keeping data and serving it are separate promises.

*Defence, ours:* decide what each page shows without the file.

### A signed address leaks

S3's guide calls these addresses "bearer tokens": whoever holds one can use
it until it expires. We found no published incident.

*Defence:* short expiry. S3 allows at most seven days.

## Going deeper

For readers with more experience.

**Copies or codes.** Three full copies cost three times the space. **Erasure coding** cuts
the data into k pieces and computes m extra ones, such that any k of the
k + m rebuild it. Facebook's f4 store, as published in 2014, used 10 + 4
inside a data centre: 14 ÷ 10 = 1.4 times the space. Microsoft's 2012 paper
on Azure Storage names the price: a read is slower when a piece is missing,
because the store must fetch several others and rebuild.

**What replaced one file per photo.** By its 2010 paper, Facebook's
replacement packed many photos into large files with an index in memory, so
a read needs one disk operation at most.

**A store is an index plus bytes.** Dropbox's engineers describe a MySQL
index mapping each block to its location, and checkers that continuously
compare it with what the storage machines hold. By Amazon's account of a
2017 S3 outage in one region, a mistyped command removed servers under the
index, and nothing could be read until it restarted.

**Old advice about stale reads.** S3's guide says a read that starts after a
successful write returns the new object. Werner Vogels of Amazon wrote in
2021 that earlier, very occasionally, a read could get a stale object.

**Still argued: the size line.** SQLite reported in 2017 that 10 kB blobs
read and wrote about 35% faster inside its database file than as separate
files, with heavy caveats. The wiki warns off rows only from 100 MB if speed
matters.

## Check yourself

<details>
<summary>1. Where does a file go?</summary>

In an object store, with a database row holding its key. In a row only if
each file is under about 100 KB, the files total less than your other data
and it must change with its record; on a server's disk only if you can lose
it; on a shared file system only if software demands paths.

</details>

<details>
<summary>2. A payroll tool keeps one 60 KB signed form a year for each of 800 staff, beside 2 GB of other data. The form and its "form received" flag must never disagree. Where does it go?</summary>

In a database row. Each file is under 100 KB, the total is 800 × 60 KB =
48,000 KB = 48 MB a year against 2 GB (2,000 MB) of other data, and the file
must change with its record.

</details>

<details>
<summary>3. Your storage bill rose all year, yet the database's count of files is flat. Users often abandon large uploads. What happened, and what now?</summary>

Orphans: unfinished multipart uploads, and uploads with no row. Add a bucket
rule that aborts unfinished uploads, and a sweep with an age limit that
stops if its list of live files is incomplete.

</details>

## Read or watch next

- **MailPace, "We used to store files as base64 strings in Postgres, but not
  anymore"** (4 minutes by the page). Files in rows working, then not.
  [Read](https://mailpace.com/blog/guides/we-used-to-store-files-as-strings-in-the-database-but-no-more)
- **Sears, van Ingen and Gray, "To BLOB or Not To BLOB"** (about 10 pages; we
  read most). The measurement, and why the line moves as storage ages.
  [Read](https://arxiv.org/abs/cs/0701168)
- **Beaver and others, "Finding a needle in Haystack"** (about 14 pages; we
  read the first third). Why one file per photo stopped working.
  [Read](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf)

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources were
not seen, so nothing here rests on a figure.

| Source | Access | Used for |
|---|---|---|
| Amazon Web Services, S3 User Guide, [What is Amazon S3?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html), as served December 2026 | partial read: how S3 works, the data consistency model and concurrent applications; timing diagrams not seen | Bucket, key and object; whole-object writes and old-or-new reads; no atomic update across keys; reads after a successful write |
| AWS, S3 User Guide, [Uploading and copying objects using multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) and [multipart upload limits](https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html) | partial read of the first: from the top through pricing; the second in full | Multipart upload in parts with single-part retry; advised from about 100 MB; unfinished uploads stored and billed till aborted |
| AWS, S3 User Guide, [Configuring a bucket lifecycle configuration to delete incomplete multipart uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html) | partial read: the opening, the example rule and its explanation | The bucket rule that aborts unfinished uploads after a set number of days |
| AWS, S3 User Guide, [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | partial read: from the top through limiting presigned URL capabilities | What a signed address is; "bearer tokens"; repeated use until expiry; the seven-day maximum |
| PostgreSQL community wiki, [BinaryFilesInDB](https://wiki.postgresql.org/wiki/BinaryFilesInDB), last edited 2021 | full text read | When a file belongs in a row; transactions, replicas and backups with no extra machinery; longer backups and more database memory as minuses; nothing external for a backup to track; the metadata kept in the row; two sets of permissions; 100 MB as the bad-idea mark |
| Sears, van Ingen and Gray, [To BLOB or Not To BLOB](https://arxiv.org/abs/cs/0701168), Microsoft Research technical report, 2006 | partial read: abstract, sections 1 and 2, parts of 3, sections 4.1 to 4.6, most of 5, part of 6, the conclusions; no chart seen | The 256 KB and 1 MB figures and their conditions; the application keeping database and files in step; deletes that leave files behind; large values written twice; the row-and-bytes split |
| SQLite project, [Internal Versus External BLOBs in SQLite](https://www.sqlite.org/intern-v-extern-blob.html), measured 2011 | full text read | The crossover near 100 KB for reads |
| SQLite project, [35% Faster Than The Filesystem](https://www.sqlite.org/fasterthanfs.html), measured 2017 | partial read: the summary, caveats and related studies | 10 kB blobs about 35% faster in the database file, and its caveats |
| Heroku Dev Center, [Dynos](https://devcenter.heroku.com/articles/dynos) and [Using AWS S3 to Store Static Assets and File Uploads](https://devcenter.heroku.com/articles/s3), 2026 | partial read: the paragraph on the temporary file system in the first; the second from the top through pass-through uploads | Local files invisible to other servers and discarded at the daily restart; uploads through the application or direct, and the cost of each |
| Adam Wiggins, The Twelve-Factor App, [VI. Processes](https://12factor.net/processes), last updated 2017 | full text read | Not relying on local disk across requests |
| Rails Guides, [Active Storage Overview](https://guides.rubyonrails.org/active_storage_overview.html), as served December 2026 | partial read: the starts of the sections on removing files and direct uploads, and all of the section on purging unattached uploads | Direct uploads that are never attached to a record; the two-day sweep |
| GitLab documentation, [Using NFS with GitLab](https://docs.gitlab.com/administration/nfs/) | partial read: the opening and the sections on required features and recommended options | NFS as a stand-in GitLab usually advises against; the care NFS needs |
| GitLab documentation, [Clean up Rake tasks](https://docs.gitlab.com/administration/raketasks/cleanup/) | partial read: only the lines describing each orphan-cleaning task | Dry run by default; the lost-and-found folder |
| Beaver and others, [Finding a needle in Haystack](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf), OSDI 2010 | partial read: abstract, sections 1 and 2, the start of 3 | One photo per file on NFS; more than ten disk operations a read; packing photos into large files with an in-memory index |
| Muralidhar and others, [f4: Facebook's Warm BLOB Storage System](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-muralidhar.pdf), OSDI 2014 | partial read: abstract, the start of section 1, the passages on fault tolerance and storage efficiency | The 10 + 4 code and its 1.4 times |
| Huang and others, [Erasure Coding in Windows Azure Storage](https://www.usenix.org/system/files/conference/atc12/atc12-final181_0.pdf), USENIX ATC 2012 | partial read: the abstract and the first page of the introduction | Slower reads when a piece is missing |
| James Cowling, Dropbox, [Inside the Magic Pocket](https://dropbox.tech/infrastructure/inside-the-magic-pocket), 2016 | partial read: from the top through the block index | The MySQL index from block to location |
| Facundo Agriel, Dropbox, [Magic Pocket: Dropbox's Exabyte-Scale Blob Storage System](https://www.infoq.com/presentations/magic-pocket-dropbox/), QCon Plus 2022 | partial read of the official transcript, from the start through the start of operations. Not watched | The continuous checkers |
| Andy Warfield, [Building and Operating a Pretty Big Storage System](https://www.allthingsdistributed.com/2023/07/building-and-operating-a-pretty-big-storage-system.html), written version of a USENIX FAST 2023 keynote | partial read: the introduction, how S3 works, the drive figures, replication and placement. Not watched | The 2006 launch; any k of k + m pieces rebuilding the data |
| Werner Vogels, [Diving Deep on S3 Consistency](https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html), 2021 | partial read: from the top through the start of the section on cache coherence | The earlier rare reads of an older version |
| MailPace, [We used to store files as base64 strings in Postgres, but not anymore](https://mailpace.com/blog/guides/we-used-to-store-files-as-strings-in-the-database-but-no-more), 2023 | full text read | The attachments in rows, the growth, the full disk and the fix |
| Irene Martínez, Tinybird, [Hunting orphan objects](https://www.tinybird.co/blog/how-we-deal-with-cloud-orphan-objects), 2026 | full text read; one chart not seen | The clean-up that deleted live objects, and the fixes |
| Cloudflare, [Cloudflare incident on February 6, 2025](https://blog.cloudflare.com/cloudflare-incident-on-february-6-2025/) | partial read: the summary and the impact section; timeline and remediation not read | The disabled gateway, the 59 minutes, no data lost |
| Amazon Web Services, [Summary of the Amazon S3 Service Disruption in the Northern Virginia Region](https://aws.amazon.com/message/41926/), 2017 | partial read: the account of the event, the recovery timeline and the first paragraph of changes | The mistyped command, the index servers removed, nothing readable until restart |

**Our own reasoning, not taken from a source:**

- The verdict as a whole, the "choose it when" column of the table and the
  three questions in the picture. The sources give the ingredients; none
  states this rule.
- The 100 KB mark. It is the lowest threshold any source states, chosen by
  us as a cautious line. "Small beside the rest", measured as the files
  taking less space than your other data, is our rule of thumb, prompted by
  MailPace's account; that the files then at most double the database
  follows by arithmetic.
- "Each byte gets a row's treatment" and "every replica and backup then
  carries it": our summary of what the wiki and the replication step say.
- How a direct upload joins the write order: the client reporting that it
  has finished, and the row written only then. No source read covers this.
- Keeping a shared file system only for programs that need file paths, and
  the defence under "A shared file system slows down".
- The order of the two writes, and the picture of a crash between them. The
  terms orphan and dangling reference are common; the 2006 study, the wiki
  and the Rails guide describe the leftovers, not this ordering.
- The reading that the Rails sweep's age limit protects uploads in flight.
- The parcel tracker's proof-of-delivery photo, its sizes and counts, and
  the
  arithmetic in "Rough numbers".
- "It can delete the wrong data", "restoring it brings back no file", "you
  keep both right", "no partial change" and "no uploads and no downloads" in
  "What it costs".
- "Keeping data and serving it are separate promises", the defence beside
  it, and the "short expiry" defence.
- "A store is an index plus bytes" as a summary, and the plain definitions
  of file, object store, shared file system, sweep and signed address.
- The payroll and storage-bill scenarios in "Check yourself".

**Left out because we could not verify it:** any size threshold for
solid-state disks or managed cloud databases; any measured effect of large
rows on backup time or replication lag; any incident caused by a leaked
signed address, by a row pointing at a missing upload, or by a shared file
system; how S3 codes data internally; how an application should learn that a
direct upload has finished; storage prices. The fixes Cloudflare
made after its 2025 incident are not described because that part of its
report was not read. The research notes for this page are kept in the
project repository.
