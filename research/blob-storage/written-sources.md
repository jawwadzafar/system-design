# Research notes: "Where do large files go?" (written sources)

Researcher pass over written sources for step 25 of the path (slug `blob-storage`), a decision
page: keep large binary files (images, video, documents, backups) in database rows, on a server's
file system, or in an object store, and what each costs. Talks and first-party accounts of things
going wrong are in the companion file `talks-and-incidents.md`; its IDs (T-rows, I-rows) are used
here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Two web searches were used only to
find candidates; nothing is cited from a search digest. Where only part of a document was read the
level is `partial read` and the row says which part. Diagrams and charts did not survive text
extraction, so nothing that lives only in a picture is cited. This matters most for W14, W17 and
W18, whose graphs were not seen: only numbers stated in their prose are used.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `docs.aws.amazon.com` (its
  disallow lines cover old dated API folders only), `aws.amazon.com`, `www.postgresql.org`,
  `wiki.postgresql.org`, `arxiv.org`, `www.usenix.org`, `www.allthingsdistributed.com`,
  `cloud.google.com` and `docs.cloud.google.com`, `www.sqlite.org`, `learn.microsoft.com`,
  `devcenter.heroku.com`, `dev.mysql.com`, `guides.rubyonrails.org`, `docs.gitlab.com`,
  `www.infoq.com`, `mailpace.com`, `www.tinybird.co` (disallows a few unrelated blog folders).
- `dropbox.tech` and `12factor.net` have no robots file (not-found). Not a refusal.
- `blog.cloudflare.com` carries content signals set to yes for search, AI input and AI training.
  Not a refusal. Used in the talks file.
- **No host refused.** `www.backblaze.com`, `docs.ceph.com`, `engineering.fb.com`, `github.blog`
  and `developers.cloudflare.com` were checked and allow access, but nothing was fetched from
  them in the end.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say BLOB, object, file, block, needle. These notes use "file" for the thing a
user uploads, "object" for a file held in an object store, and "key" for its name there. Sizes
keep each source's own unit (kB, KB, MiB, TiB) because the difference is sometimes the point.
Spelling is British; product names keep their own.

**What this page must not repeat or decide.** Content delivery networks (step 31), backups and
recovery (55), cost in general (59) and the file-sharing case study (71) belong to other pages.
They appear here only where a source draws the boundary: W17 says a CDN alone did not remove the
load from the photo store, and storage classes are covered only as "they exist and have rules".

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W31 (thirty-one rows), plus T1, T2 and I1 to I5 in the talks file. The gate is met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Amazon S3 User Guide, "What is Amazon S3?" | Amazon Web Services | undated; as served 2026-12-25 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html | 1 | `partial read` | "How Amazon S3 works" (buckets, objects, keys, versioning, bucket policy, access points, ACLs, Regions), the whole "data consistency model" section and "Concurrent applications". The feature list at the top and everything after "Accessing Amazon S3" were not read. The three timing diagrams were not seen; only their captions and prose. |
| W2 | Amazon S3 User Guide, "Data protection in Amazon S3" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html | 1 | `full text read` | The whole page. |
| W3 | Amazon S3 User Guide, "Naming Amazon S3 objects" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html | 1 | `partial read` | The opening and "Choosing object key names". The character tables were skimmed only. |
| W4 | Amazon S3 User Guide, "Uploading and copying objects using multipart upload" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html | 1 | `partial read` | From the top through "Multipart upload and pricing": process, initiation, parts, completion, the sample call count, listings, checksums, concurrent operations, conditional writes, pricing. The API, CLI, SDK and permissions tables were not read. |
| W5 | Amazon S3 User Guide, "Amazon S3 multipart upload limits" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html | 1 | `full text read` | The whole page (one paragraph and one table). |
| W6 | Amazon S3 User Guide, "Uploading objects" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html | 1 | `partial read` | The introduction: object definition, the three upload options and their size limits, the paragraph on the transfer manager. The console and SDK walkthroughs were not read. |
| W7 | Amazon S3 User Guide, "Download and upload objects with presigned URLs" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html | 1 | `partial read` | From the top through "Limiting presigned URL capabilities", including the signature-age policy example and the start of "Network path restriction". The FAQ and the rest were not read. |
| W8 | Amazon S3 User Guide, "Managing the lifecycle of objects" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html | 1 | `partial read` | From the top through "Managing the complete lifecycle of objects". |
| W9 | Amazon S3 User Guide, "Configuring a bucket lifecycle configuration to delete incomplete multipart uploads" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html | 1 | `partial read` | The opening, the example rule and the paragraph explaining it. |
| W10 | Amazon S3 User Guide, "Understanding and managing Amazon S3 storage classes" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html | 1 | `partial read` | From the top through the first two entries under "rarely accessed objects". The comparison table at the end was **not** read. |
| W11 | PostgreSQL documentation, "TOAST" | PostgreSQL Global Development Group | "current" docs; the page said version 19 when fetched | https://www.postgresql.org/docs/current/storage-toast.html | 1 | `partial read` | The introduction and "Out-of-Line, On-Disk TOAST Storage" down to the paragraph on why the scheme keeps the main table small (the last sentence of that paragraph was cut off in my reading). The in-memory section was not read. |
| W12 | PostgreSQL documentation, "Large Objects: Introduction" | PostgreSQL Global Development Group | "current" (19) | https://www.postgresql.org/docs/current/lo-intro.html | 1 | `full text read` | The whole (short) page. The `bytea` data type page was also opened but only its heading and table were read; nothing is cited from it. |
| W13 | PostgreSQL wiki, "BinaryFilesInDB" | PostgreSQL community (wiki; one main author, unnamed) | last edited 5 May 2021 | https://wiki.postgresql.org/wiki/BinaryFilesInDB | 2 | `full text read` | The whole page. It is a community wiki on the project's own site, not the reference manual: treated as tier 2. Some entries are dated (it mentions versions 8.4 and 9.3). |
| W14 | "To BLOB or Not To BLOB: Large Object Storage in a Database or a Filesystem?" (technical report MSR-TR-2006-45) | Russell Sears, Catharine van Ingen, Jim Gray | April 2006 | https://arxiv.org/abs/cs/0701168 (PDF from the same site) | 1 | `partial read` | Abstract; sections 1, 2 (fragmentation, safe writes, web services), 3.1 and part of 3.2; 4.1 to 4.6; 5.1, 5.2 and most of 5.3; part of 6; the conclusions. Not read: most of 3.3, the rest of 6, section 8. **No chart was seen**; figure captions were read as text. |
| W15 | "Internal Versus External BLOBs in SQLite" | SQLite project | measurements 2011; page last updated 2022-04-18 | https://www.sqlite.org/intern-v-extern-blob.html | 1 | `full text read` | The whole page, including the results table (it is a text table, not a picture). |
| W16 | "35% Faster Than The Filesystem" | SQLite project | measurements June 2017; page last updated 2025-11-13 | https://www.sqlite.org/fasterthanfs.html | 1 | `partial read` | Summary, caveats and related studies (sections 1 to 1.2) and the first lines of section 2. The method detail, the charts and the findings list were not read. |
| W17 | "Finding a needle in Haystack: Facebook's photo storage" | Beaver, Kumar, Li, Sobel, Vajgel | OSDI 2010 | https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf | 1 | `partial read` | Abstract; sections 1, 2 (background, NFS-based design, discussion) and 3 up to the start of 3.1; the short "Compaction" passage. The rest of section 3 and all of section 4 (evaluation) were not read. |
| W18 | "f4: Facebook's Warm BLOB Storage System" | Muralidhar, Lloyd, and others | OSDI 2014 | https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-muralidhar.pdf | 1 | `partial read` | Abstract; section 1 up to the contributions list; the "Fault tolerance" and "Storage efficiency" paragraphs about Haystack and the design goals; the start of "Individual f4 Cell"; the paragraph that derives the 2.1 figure. Not read: the workload analysis, the rest of the design, the evaluation. |
| W19 | "Erasure Coding in Windows Azure Storage" | Huang, Simitci, Xu, Ogus, Calder, Gopalan, Li, Yekhanin | USENIX ATC 2012 | https://www.usenix.org/system/files/conference/atc12/atc12-final181_0.pdf | 1 | `partial read` | The abstract and the first page of the introduction, read in full. Beyond that only single lines found by searching for the code parameters and overhead figures (around the comparison of the 6+3 code with the 12+2+2 code). The construction of the code and the evaluation were not read. |
| W20 | "Diving Deep on S3 Consistency" | Werner Vogels | 20 April 2021 | https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html | 1 | `partial read` | From the top through the first three paragraphs of "Cache Coherence". The rest (verification, closing) was not read. |
| W21 | Google Cloud Storage documentation, "Cloud Storage consistency" | Google | last updated 2026-12-14 | https://cloud.google.com/storage/docs/consistency | 1 | `partial read` | Strongly consistent operations, eventually consistent operations, cache control, and the first paragraph of "Atomic operations". |
| W22 | Google Cloud Storage documentation, "Signed URLs" | Google | last updated 2026-12-14 | https://cloud.google.com/storage/docs/access-control/signed-urls | 1 | `partial read` | Overview, "When should you use a signed URL?", and the line stating the longest expiry. The signing detail was not read. |
| W23 | Google Cloud Storage documentation, "Resumable uploads" | Google | last updated 2026-12-16 | https://cloud.google.com/storage/docs/resumable-uploads | 1 | `partial read` | The introduction and the bullet list under it; the first two client-library entries. |
| W24 | MySQL 8.4 Reference Manual, "Packet Too Large" and "The BLOB and TEXT Types" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/packet-too-large.html ; https://dev.mysql.com/doc/refman/8.4/en/blob.html | 1 | `partial read` of both | First page: the body paragraphs on packet size and defaults. Second page: the last three bullets and the closing paragraphs (temporary tables, transmit size, storing media). |
| W25 | Microsoft Learn, "Azure Storage redundancy" | Microsoft | last updated 2026-08-11 | https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy | 1 | `partial read` | The introduction, "Redundancy in the primary region" and the first paragraph on locally redundant storage. For the other options only the single lines stating their durability figures were read. |
| W26 | Heroku Dev Center, "Dynos" and "Using AWS S3 to Store Static Assets and File Uploads" | Heroku (Salesforce) | last updated 2026-08-21 and 2026-12-18 | https://devcenter.heroku.com/articles/dynos ; https://devcenter.heroku.com/articles/s3 | 1 | `partial read` of both | First: the "Ephemeral Filesystem" paragraph only. Second: from the top through "Pass-Through Uploads". |
| W27 | The Twelve-Factor App, "VI. Processes" | Adam Wiggins | last updated 2017 | https://12factor.net/processes | 2 | `full text read` | The whole page. |
| W28 | Ruby on Rails Guides, "Active Storage Overview" | Rails contributors | as served 2026-12-25 | https://guides.rubyonrails.org/active_storage_overview.html | 1 | `partial read` | The start of "Removing Files", the start of "Direct Uploads" and its closing note, and the whole of "Purging Unattached Uploads". The rest of this long guide was not read. |
| W29 | GitLab documentation, "Using NFS with GitLab" | GitLab | as served 2026-12-25 | https://docs.gitlab.com/administration/nfs/ | 1 | `partial read` | The opening paragraphs and the sections on required features, recommended options and server delegation. |
| W30 | GitLab documentation, "Clean up Rake tasks" | GitLab | as served 2026-12-25 | https://docs.gitlab.com/administration/raketasks/cleanup/ | 1 | `partial read` | Only the lines that describe each orphan-cleaning task (found by searching the page text for "orphan", "unreferenced", "untracked" and "database"). The page was not read top to bottom. |
| W31 | "Inside the Magic Pocket" | James Cowling (Dropbox) | 6 May 2016 | https://dropbox.tech/infrastructure/inside-the-magic-pocket | 1 | `partial read` | From the top through "Block Index": requirements, data model, the zone overview. The protocol sections (put, get, repair) were not read. |
| M1 | *Designing Data-Intensive Applications* | Martin Kleppmann | 2017 | publisher's page not opened | 2 | `model memory` | Nothing opened. Supports no claim. |
| M2 | *System Design Interview, Volume 2*, the object storage chapter | Alex Xu, Sahn Lam | 2022 | not opened (paid) | 2 | `model memory` | Nothing opened. Supports no claim. A possible further-reading mention only if the owner has a copy. |
| M3 | "The Google File System" | Ghemawat, Gobioff, Leung | SOSP 2003 | not opened this session | 1 | `model memory` | Not opened. It is mentioned inside W14 and W17, which is all these notes use. |

No fetch failed and no host refused.

---

## 2. Findings

### 2.1 What the question is, and why it is a decision

- The choice is old and was once mostly folklore: small things in the database, big things in
  files, with a fuzzy line between. W14 was written to find that line by measurement.
  `[verified: read in source]` (W14, abstract and 3.1)
- The same paper names the cost that performance arguments leave out: once the bytes live outside
  the database, the application must keep the database's record of a file and the file itself in
  step, and the usual symptom is files that were "deleted" in the database but still sit in
  storage. It also lists replication, backup and recovery as operational questions the folklore
  ignores. `[verified: read in source]` (W14, 3.1)
- A third place has since become the default answer for large files: an object store. One
  platform's documentation tells application authors outright to put uploads there because its
  servers' local disks do not last. `[verified: read in source]` (W26)

### 2.2 Option one: in database rows

What it gives you:

- One interface, one set of access controls, and the file takes part in transactions. A file
  written to a primary flows to replicas and into backups with no extra machinery.
  `[verified: read in source]` (W13)
- The PostgreSQL wiki's rule for when this is right: when the file must be atomic and consistent
  with its record. Its example is inspection photographs that are part of the inspection record;
  record and photograph are each worthless without the other, and a moved file server would break
  a stored path. `[verified: read in source]` (W13)
- For small files it can also be faster. SQLite measured small blobs read and written about 35%
  faster from a database file than as individual files, and about 20% less disk used for 10 kB
  blobs, because one file is opened once instead of one per blob and blobs pack more tightly than
  file-system blocks. The page hedges this heavily (hardware, cold caches, some reviewers saw the
  opposite). `[verified: read in source]` (W16)

What it costs:

- **How rows hold it.** PostgreSQL pages are a fixed size (commonly 8 kB) and a row cannot span
  pages, so a large value is compressed and/or cut into chunks of about 2,000 bytes, each stored
  as its own row in a side table, with an 18-byte pointer left in the main row. The mechanism
  starts when a row passes about 2 kB. `[verified: read in source]` (W11)
- This design is why a large column does not bloat ordinary queries as much as one might fear:
  the main row stays small, more rows fit in the buffer cache, and the big value is fetched only
  if selected, when results are sent. `[verified: read in source]` (W11) The consequence for the
  page: the classic harm comes from queries that do select it (`SELECT *`), which MySQL's manual
  also warns about, noting that such columns in a result can force a temporary table onto disk.
  `[verified: read in source]` (W24)
- **Hard ceilings.** A TOASTed field is limited to 1 GB. PostgreSQL's separate large-object
  facility allows up to 4 TB and can read or write part of a value, where most operations on a
  TOASTed field handle the whole value. `[verified: read in source]` (W11, W12) In MySQL the
  largest packet (one statement, one row, or one replication event) is 1 GB, the server default
  limit is 64 MB and the command-line client's is 16 MB; a larger packet is an error and the
  connection closes. `[verified: read in source]` (W24)
- **Memory.** The wiki lists steep server memory needs "even on a small record set" for `bytea`
  and text storage, and the need to encode or escape binary data on the way in and out. Text
  encodings such as base64 can cost about 30% more space. `[verified: read in source]` (W13)
  MySQL says the largest value you can actually move is bounded by available memory and buffer
  sizes. `[verified: read in source]` (W24)
- **Backups and replication.** The wiki lists longer backups and higher database memory needs as
  the general minuses, against easier backups (nothing external to track) as a plus. Both are
  true at once: simpler, and bigger. `[verified: read in source]` (W13) Note that a MySQL
  replication event is a packet too, so one huge row is one huge event. `[verified: read in
  source]` (W24)
- **Writes are logged.** A database that guarantees transactions logs data changes as well as
  metadata, so in the general case large object data is written twice (log, then pages), and
  large objects fill the log faster, forcing more frequent truncation and checkpoints.
  `[verified: read in source]` (W14, 2.2)
- **Fragmentation over time.** In W14's test the database's read throughput fell faster than the
  file system's as objects were overwritten, and its fragmentation kept climbing with no sign of
  levelling off, most clearly for 10 MB objects. The database offered no tool to report or repair
  fragmentation of large-object data. `[verified: read in source]` (W14, 5.2)
- The wiki's plain rule for when not to: very large files (it says 100 MB and up) where
  performance matters. `[verified: read in source]` (W13)
- A first-party account of this going wrong (a database volume filled, with attachments held as
  30 MB strings a contributing cause) is I5 in the talks file.

Where the line falls, by measurement:

- W14 (SQL Server 2005 against NTFS, one machine, 2006): objects under 256 KB were handled better
  by the database; over 1 MB by the file system; in between it depends on how write-heavy the
  workload is and on "storage age". On a freshly loaded store the crossover was about 1 MB;
  after the store had been overwritten a few times it moved down to about 256 KB.
  `[verified: read in source]` (W14, abstract, 5.1, 5.2, 7)
- W15 (SQLite 3.7.8 against ext4, 2011): reads were faster from the database below about 100 KB
  and faster from separate files above it, at page sizes of 8 or 16 kB.
  `[verified: read in source]` (W15)
- W16 explains why its own threshold is lower than W14's: in W14 the database is consulted for
  every file anyway to find the file name, which favours the database.
  `[verified: read in source]` (W16, 1.2)
- All three are old, single-machine, spinning-disk measurements of read and write speed. None
  measures backup time, replication lag or memory. They support "small files are fine in the
  database; the threshold is somewhere between 100 KB and 1 MB on the systems measured", and no
  more. `[derived]`

### 2.3 Option two: a server's file system, local or shared

- **Local disk stops working with more than one server, or with one server that restarts.** The
  twelve-factor text says an app should not assume anything on local disk will be there for a
  later request: with several processes a later request is probably served by a different one,
  and a restart usually wipes local state. `[verified: read in source]` (W27) Heroku states the
  same as platform fact: each dyno has its own file system, files written are not visible to
  other dynos, and they are discarded when the dyno stops or restarts, which happens daily.
  `[verified: read in source]` (W26)
- **A shared file system (NFS) removes that problem and brings others.** GitLab's documentation
  says NFS can stand in for object storage but is not typically recommended, for performance
  reasons, and recommends object storage for uploads, large-file storage and build artefacts.
  The same page lists the care NFS needs: file locking support, synchronous export to avoid
  losing data on failure, identity mapping, and a kernel bug that makes clients slow unless a
  feature is disabled. `[verified: read in source]` (W29)
- **At large scale the cost is metadata, not bytes.** Facebook's first photo store kept one photo
  per file on NFS appliances. Reading one photo took several disk operations: find the file name
  in the directory, read the file's metadata record, then read the data. With thousands of files
  per directory it was commonly more than ten disk operations per photo; with hundreds per
  directory, generally three. Caching file handles helped little, because unpopular photos are
  rarely in any cache. `[verified: read in source]` (W17, sections 1 and 2.2)
- Their fix was to stop storing one photo per file: pack many photos into very large files and
  keep a small in-memory index, so a read costs at most one disk operation. They report each
  usable terabyte costing about 28% less and serving about four times the reads per second of
  the NFS appliances. `[verified: read in source]` (W17, abstract, 1 and 3) This is, in effect,
  how an object store is built, which is why the page can say "an object store is what you get
  when you redesign file storage for this workload". `[derived]`
- A file-plus-database design has the same drift problem as an object store plus database (2.5).
  The wiki lists it for files: missing database entries for files, and database entries pointing
  at files that were moved or deleted outside the database's control; plus two separate sets of
  permissions. `[verified: read in source]` (W13)
- Safe replacement of a whole file on a file system takes a write to a temporary name, a flush
  and an atomic rename; file contents are otherwise not protected against a crash mid-write.
  `[verified: read in source]` (W14, 2.2)

### 2.4 Option three: an object store

What it is:

- An object is the file's bytes plus metadata (name-value pairs, some set by the system such as
  the modification date and content type, some custom, set when the object is stored). A bucket
  is a container. A key names one object in a bucket. S3's own summary is that the service is a
  map from bucket, key and version to an object. `[verified: read in source]` (W1)
- **Flat keys.** There are no real folders. A key is a string of up to 1,024 bytes; slashes in it
  are just characters, which consoles and tools present as folders by treating a prefix and a
  delimiter as hierarchy. `[verified: read in source]` (W3)
- **Whole-object writes.** A write replaces the object at a key; an update to one key is atomic,
  so a concurrent reader sees the old object or the new one, never a mixture. There is no atomic
  update across two keys, and no locking: of two simultaneous writes to one key, the later
  timestamp wins. `[verified: read in source]` (W1) Google's store states the same: an
  interrupted upload leaves no partial object, and the object appears only when the upload has
  fully succeeded. `[verified: read in source]` (W21)
- Both the systems behind the two Facebook papers and Dropbox's treat stored data as immutable
  (written once, read often, never modified); Dropbox handles "changes" to a file in a separate
  metadata system above the block store. `[verified: read in source]` (W17, W18, W31)

Durability, by copies or by coding:

- S3's standard classes store objects redundantly on multiple devices across at least three
  availability zones, are "designed to provide" eleven nines of durability and 99.99%
  availability over a year, detect and repair lost redundancy, and check integrity with
  checksums. `[verified: read in source]` (W2) Azure's cheapest option quotes at least eleven
  nines within one data centre; its geo-replicated options quote sixteen. `[verified: read in
  source]` (W25) These are design targets stated by the vendor, not measurements. `[derived]`
- **Copies cost space.** Haystack kept three copies, each on RAID-6 hardware, for an effective
  3.6 physical bytes per logical byte. `[verified: read in source]` (W18)
- **Erasure coding buys the same protection for less space.** Split the data into k pieces,
  compute m extra parity pieces, and any k of the k+m pieces rebuild the data (T1 states this in
  one paragraph). f4 uses a 10+4 Reed-Solomon code inside a data centre (1.4 times), plus a
  cross-region XOR scheme, for an overall 2.8 or 2.1 instead of 3.6; at the time of writing it
  held over 65 PB of logical data and saved over 53 PB. `[verified: read in source]` (W18)
  Azure reports an erasure-coded extent costing 1.33 times the data with its own code, against
  1.5 for a 6+3 Reed-Solomon code, and says coding cut storage cost by over 50% against three
  full copies. `[verified: read in source]` (W19; the 1.33 and 1.5 lines were read as single
  lines, see the log)
- **The price of coding is slower reads when a piece is missing**, because the store must fetch
  several other pieces and reconstruct. Azure names this as the trade-off, and both Azure and
  Dropbox write new data as full copies first and code it later in the background once the
  container is full and sealed. `[verified: read in source]` (W19, W31)
- **Hot and cold.** Requests fall steeply with age: for eight of nine kinds of content at
  Facebook, week-old items were requested an order of magnitude less often than items under a
  day old. That is the basis for moving older data to cheaper encodings (and, for a customer,
  the reasoning behind storage classes). `[verified: read in source]` (W18, abstract)

Consistency of reads after writes:

- Today S3 gives strong read-after-write consistency for writes, overwrites and deletes of
  objects in all regions, including listings: a read or list that starts after a successful
  write returns the new state. Bucket configuration (deleting a bucket, first enabling
  versioning) is still eventually consistent; the page advises waiting 15 minutes after first
  enabling versioning. `[verified: read in source]` (W1)
- It was not always so. Until the change described in W20, S3's metadata cache meant that on
  rare occasions a read could return an older version, and customers built their own tracking
  layers on top to detect it (the post names two such tools). `[verified: read in source]` (W20)
  The year of the change is not stated in the part of W20 that was read; the post is dated April
  2021. Lesson for the page: old advice about "S3 is eventually consistent" is out of date for
  object reads, and the consistency of whatever store is chosen should be read from its current
  documentation. `[derived]`
- Google's store documents the same strong guarantees for objects and listings, with access
  changes eventually consistent (typically about a minute), and one trap: an object that is
  publicly readable and cacheable can be served stale from caches until its cache lifetime ends,
  by default up to 60 minutes. `[verified: read in source]` (W21) That last point is the boundary
  with step 31.

### 2.5 The usual design: bytes in the store, key and metadata in the database

- The split is described the same way by every source that describes it: the database holds a
  small record (name, type, description, date, and where the bytes are) and the store holds the
  bytes. `[verified: read in source]` (W13 for the metadata list; W14 4.2 for the experiment's
  own design; W31 for Dropbox's block index, a sharded MySQL cluster mapping each block's hash to
  its location and checksum)
- W14 notes a benefit of the indirection: because clients get the location from the database,
  the storage layout can change by changing the pointer. `[verified: read in source]` (W14, 4.2)
- **The two cannot be updated in one transaction, so they drift.** There are two directions:
  - *Orphans*: bytes in the store that no database row points to. They cost money and are
    invisible. They arise when an upload succeeds and the record is never written, or when a row
    is deleted and the delete of the bytes fails or never runs. `[verified: read in source]`
    (W14 3.1 for the delete case; W28 for the upload case: with direct uploads a file can be
    uploaded and never attached to a record)
  - *Dangling references*: a row that points at bytes that are gone. `[verified: read in
    source]` (W13)
- **Defences seen in sources.**
  - A periodic sweep. Rails documents a task, to be run regularly, that deletes stored files
    that have been unattached for more than two days, and warns the query behind it can be slow
    and disruptive on large databases. `[verified: read in source]` (W28) The age threshold is
    what stops the sweep deleting an upload that is still in flight. `[derived]`
  - Shipping the sweeps as product. GitLab documents separate tasks for files on disk with no
    database row, files in object storage with no row, and rows whose reference should be
    dropped. They default to a dry run, and the object-storage ones move suspects to a
    lost-and-found folder instead of deleting unless told otherwise. One class of unreferenced
    file is collected once a day. `[verified: read in source]` (W30, selected lines)
  - Delete the row's file when the row is deleted, as a background job (I5 shows this pattern).
    The order of the two steps decides which kind of drift a crash leaves. Deleting the row
    first leaves an orphan, which a sweep can fix; deleting the bytes first leaves a dangling
    reference, which a user sees. `[derived]`
  - Storage-side expiry for the leftovers of unfinished uploads (2.6). `[verified: read in
    source]` (W4, W9)
- **A sweep is itself dangerous.** A garbage collector that decides from an incomplete list of
  what is live will delete live data. See I4 in the talks file for a first-party account.
- Dropbox runs continuous verifiers that compare what the upstream metadata says exists with what
  the store's index says, and the index with what the storage machines hold (T2). That is the
  large-scale form of the same defence. `[verified: read in source]` (T2)

### 2.6 Uploads and downloads that go straight to the store

- **Why.** If the file passes through the application, the application server spends its time
  and memory relaying bytes. Heroku describes the two shapes: "direct" (browser to the store,
  less work for the app, harder to build, and the app cannot alter the file before it is stored)
  and "pass-through" (via the app, which can process the file but may hold up other requests;
  large uploads can block single-threaded servers and cause timeouts). `[verified: read in
  source]` (W26)
- **How.** A pre-signed address (S3's term) or signed URL (Google's) is an ordinary web address
  carrying a signature that grants one specific action on one object for a limited time. The
  application creates it with its own credentials and hands it to the client; the client needs
  no account. `[verified: read in source]` (W7, W22)
- **What it really is.** S3's page says it plainly: such addresses are "bearer tokens", so
  anyone who holds one can use it until it expires, and it can be used many times within that
  time. `[verified: read in source]` (W7) Google says the same. `[verified: read in source]`
  (W22)
  **Quote for checking** (W7): "presigned URLs are bearer tokens that grant access to those who
  possess them".
- **Limits.** Maximum lifetime is 7 days on both (S3 with its current signature version; the
  console allows 1 minute to 12 hours). An address signed with temporary credentials dies when
  those credentials do, even if a later expiry was asked for. Expiry is checked when the request
  starts, so a download in progress continues past it but cannot be resumed after it.
  `[verified: read in source]` (W7, W22)
- **Upload caveats.** A pre-signed upload to a key that already exists replaces the object.
  Integrity can be checked with a checksum sent with the upload. A bucket policy can refuse
  signatures older than a chosen age (the example uses ten minutes) or from outside a network.
  `[verified: read in source]` (W7) Conditional writes can refuse to overwrite an existing key.
  `[verified: read in source]` (W4)
- **Large files: multipart upload.** The object is sent as parts, in any order and in parallel;
  a failed part is re-sent alone; the store assembles the object when told the upload is
  complete. Three steps: start (get an upload identifier), send parts (keep each part's number
  and returned tag), complete (send the list). S3 advises it from about 100 MB.
  `[verified: read in source]` (W4, W5) Google's equivalent is the resumable upload: a session
  address, data sent in one or more requests, resumable from the last stored offset, with the
  session living up to a week. `[verified: read in source]` (W23)
- **The trap.** In S3 an upload that is started and never completed or aborted does not expire:
  its parts stay stored and billed indefinitely and do not appear as an object. The documented
  defence is a lifecycle rule that aborts incomplete uploads after a set number of days (the
  example uses seven). `[verified: read in source]` (W4, W9) These are orphans the database
  cannot even know about. `[derived]`
- Direct uploads create the orphan problem of 2.5 by design, because the file reaches the store
  before the record that will own it exists. `[verified: read in source]` (W28)

### 2.7 Storage classes and lifecycle rules, at a high level

- Every object has a storage class. Classes trade a lower storage price for retrieval fees,
  minimum storage periods, minimum billable sizes, slower access, or less resilience.
  `[verified: read in source]` (W10)
- Examples of the rules, as read: the infrequent-access classes still answer in milliseconds but
  charge per retrieval, bill a minimum of 128 KB per object and a minimum of 30 days; the
  one-zone variant is cheaper and does not survive the loss of its zone; archive classes range
  from millisecond access to ones that need a restore step first. `[verified: read in source]`
  (W10) Prices were not read and are out of scope (step 59).
- A lifecycle configuration is a set of rules on a bucket with two kinds of action: move objects
  to another class after a time, or delete them after a time. Rules apply to existing objects as
  well as new ones, and transitions carry per-request charges. `[verified: read in source]` (W8)
- Two things the page should carry: a bucket policy cannot stop a lifecycle rule from deleting
  (so a wrong expiry rule is a data-loss risk), and the small-object minimums mean a class that
  looks cheaper can cost more for many small files. `[verified: read in source]` (W8 for the
  first; W10 for the minimums) The second sentence's conclusion is `[derived]`.
- There is an automatic class that moves objects between tiers by observed access (after 30 and
  90 days without access) for a monitoring fee, and does not manage objects under 128 KB.
  `[verified: read in source]` (W10)

### 2.8 Failure modes (summary for the page)

| Failure | Mechanism | Source |
|---|---|---|
| Database grows until its disk fills | Files stored in rows; growth of gigabytes a day | I5 (talks file) |
| Queries slow down or connections drop on large values | Whole value moved per statement; packet and memory limits | W24, W13 |
| File vanishes after a deploy or restart | Local disk is per-server and temporary | W26, W27 |
| Shared file system becomes the bottleneck | Several disk operations per read for metadata; operational care NFS needs | W17, W29 |
| Orphaned objects pile up, unseen, on the bill | Upload without record; row deleted without bytes; unfinished multipart uploads | W28, W14, W4; I4 |
| Dangling reference | Bytes deleted or moved while a row still points to them | W13; I4 |
| Cleanup job deletes live data | Garbage collector works from an incomplete list of live objects | I4 |
| Leaked or over-long signed address | It is a bearer token until expiry | W7, W22 |
| Lifecycle rule deletes data still needed | Expiry applies to existing objects and cannot be blocked by bucket policy | W8 |
| The store itself is unavailable | One regional outage takes uploads and downloads down for hours | I1, I2, I3 |
| Stale public object after update | Caches hold the old copy for its cache lifetime | W21 |

---

## 3. Numbers

Only numbers with a source, date and conditions.

| Number | Conditions | Source |
|---|---|---|
| Database better below 256 KB; file system better above 1 MB; in between depends | SQL Server 2005 beta vs NTFS on one machine (single 1.8 GHz processor, 2 GB memory, four 400 GB 7,200 rpm disks), whole-object overwrites, 64 K write buffer, bulk-logged mode; published April 2006 | W14 |
| Reads of 256 KB objects 2 times faster from the database on a clean store; parity at 1 MB | Same set-up, immediately after bulk load | W14, 5.1 |
| Bulk-load write throughput with 512 KB objects: 17.7 MB/s database, 10.1 MB/s file system | Same set-up | W14, 5.1 |
| Advice: keep at least 10% of a volume free | Same study; effect negligible at 10% free on a 40 GB volume of 10 MB objects | W14, 5.3 and 6 |
| Crossover about 100 KB (read speed) | SQLite 3.7.8, ext4, Linux workstation of about 2011, 100 MB of blobs per test, page sizes 8,192 or 16,384, about 2 MB of page cache, random read order | W15 |
| About 35% faster and about 20% less disk for 10 kB blobs in the database | SQLite between 3.19.2 and 3.20.0, week of 2017-06-05; the page says the figure is approximate and varies by system | W16 |
| TOAST: page commonly 8 kB; trigger about 2 kB; chunks about 2,000 bytes; pointer 18 bytes; field limit 1 GB | PostgreSQL defaults, manual for version 19 | W11 |
| PostgreSQL large object limit 4 TB | Manual for version 19 | W12 |
| "Very large" for in-database storage: 100 MB and up | A community rule of thumb, wiki last edited 2021, not a measurement | W13 |
| MySQL: largest packet 1 GB; server default 64 MB; command-line client default 16 MB | MySQL 8.4 manual | W24 |
| Over 260 billion images, over 20 PB; 1 billion new photos a week (about 60 TB); over 1 million images a second at peak | Facebook, as published at OSDI 2010 | W17 |
| More than 10 disk operations per photo with thousands of files per directory; about 3 with hundreds | Facebook's NFS-based design before Haystack | W17, 2.2 |
| About 28% cheaper per usable terabyte and about 4 times the reads per second per terabyte | Haystack against the NFS appliances it replaced | W17, 1 |
| About 25% of photos deleted over a year | Facebook, 2010 | W17, compaction passage |
| Effective replication 3.6 (three copies, each on RAID-6 at 1.2), reduced to 2.8 or 2.1; 10+4 Reed-Solomon within a data centre; over 65 PB logical stored, over 53 PB saved | Facebook f4, as published October 2014, after 19 months in production | W18 |
| Over 400 billion photos | Facebook, February 2014 | W18 |
| Erasure coding at 1.33 times, against 1.5 for a 6+3 code and 3 for full copies; cost reduced by over 50% | Azure Storage, as published 2012 | W19 |
| Eleven nines of durability and 99.99% availability over a year; at least three availability zones | S3 standard class, "designed to provide"; page as served 2026-12-25 | W2 |
| At least eleven nines (single data centre option) to sixteen nines (geo-replicated options) | Azure Storage, page updated 2026-08-11 | W25 |
| Well over 100 trillion objects; tens of millions of requests a second | S3, April 2021 | W20 |
| Multipart: advised from 100 MB; parts 5 MiB to 5 GiB (no minimum for the last part); at most 10,000 parts; maximum object 48.8 TiB; single request upload up to 5 GB | S3 documentation as served 2026-12-25 | W4, W5, W6 |
| 100 GB file as 1,000 parts of 100 MB takes 1,002 calls | S3's own worked example | W4 |
| Signed address lifetime: at most 7 days (604,800 seconds); S3 console 1 minute to 12 hours | S3 and Google Cloud Storage documentation, December 2026 | W7, W22 |
| Resumable upload session lives up to a week | Google Cloud Storage | W23 |
| Infrequent-access classes: minimum billable object 128 KB, minimum 30 days; automatic tiering moves after 30 and 90 days without access and ignores objects under 128 KB | S3 documentation, December 2026 | W10 |
| Key length up to 1,024 bytes | S3 | W3 |
| Unattached uploads purged after 2 days in the documented example | Rails guide example, not a recommendation with evidence behind it | W28 |
| Blocks up to 4 MB, grouped into 1 GB buckets | Dropbox Magic Pocket, May 2016 | W31 |

Derived arithmetic (`[derived]`, from the rows above):

- Space overhead of a k+m code is (k+m)/k: 10+4 gives 1.4; 6+3 gives 1.5; Azure's 12+2+2 gives
  16/12, about 1.33. Three full copies give 3.0.
- 10,000 parts of 5 GiB is 50,000 GiB, which is about 48.8 TiB. This is why one S3 page says
  48.8 TiB and another says "50 TB" (see section 4).
- A 10 MB value held by TOAST without compression is about 5,000 chunk rows of 2,000 bytes.
- 60 TB over 1 billion photos is about 60 KB per uploaded photo (the paper says each photo is
  kept as four images of different sizes, so each image is smaller still).
- f4's 2.1: two volumes at 1.4 each plus one XOR block set at 1.4, shared between the two, is
  (1.4 × 2 + 1.4) / 2 = 2.1. The paper states this sum itself.

---

## 4. Disagreements and open questions

- **Where the size threshold is.** W14 says 256 KB to 1 MB; W15 says about 100 KB; W16 says its
  lower figure is expected because it does not consult the database for external files; W13
  says 100 MB for "bad idea". These measure different things (read speed on one machine in
  2006, 2011 and 2017; a rule of thumb). No source read gives a threshold for modern solid-state
  storage or for a managed cloud database, and none measures backup time or replication lag.
  The page should give a range with its conditions, not one number.
- **S3's maximum object size.** W5 says 48.8 TiB; W6 says "50 TB" and also "5 MB to 50 TB";
  these agree once units are converted. Many older descriptions say 5 TB.
  `[unverified: memory]` for the older figure: I did not find a dated statement of the change.
  The fact checker should re-read W5 and W6, since vendor limits move.
- **Was S3 ever eventually consistent, and for what?** W20 says inconsistency occurred "in
  extremely rare circumstances"; common older descriptions are stronger. Only W20 was read. The
  date strong consistency became the default is not in the part read.
- **Durability figures are design targets.** W2 says "designed to provide". No source read
  reports measured object loss rates. The only loss-rate figure read is for S3's deprecated
  reduced-redundancy class (expected annual loss of 0.01% of objects), which is itself a design
  figure. `[verified: read in source]` (W10)
- **How S3 stores data internally.** T1 says S3 uses erasure coding as well as replication and
  gives no parameters. No code parameters for S3 are cited anywhere in these notes.
- **Not sourced at all:** measured cost of large rows on replication lag or backup duration; a
  first-party account of a shared file system failing in production as a cause of an outage (W17
  describes a performance and cost ceiling, W29 gives vendor advice); any incident caused by a
  leaked signed address; storage-class prices (out of scope).
- **Dated material.** W13 was last edited in 2021 and mentions very old versions. W17 and W18
  describe Facebook in 2010 and 2014. W31 describes Dropbox in 2016. All are used for mechanisms
  and for numbers explicitly dated, never as statements about today.
- **For the fact checker to re-check:** every row of section 3 against its page, especially the
  S3 limits (W4, W5, W6), the 7-day lifetimes (W7, W22), the storage-class minimums (W10), and
  the two W19 overhead figures, which I read as single lines and not in their full context.

---

## 5. Further reading picks

1. **"To BLOB or Not To BLOB"** (W14). About 10 pages. The only careful measurement of the
   database-or-files question, and it explains why the answer changes as storage ages. Old
   hardware; read for the method.
2. **"Finding a needle in Haystack"** (W17). About 14 pages. Why one file per photo on a shared
   file system stopped working, and the simple design that replaced it. The best single
   explanation of what an object store is for.
3. **PostgreSQL wiki, "BinaryFilesInDB"** (W13). One page, five minutes. A balanced list of
   pluses and minuses from the database side, with a good example of when in-database is right.
4. **Amazon S3 User Guide: the consistency section of "What is Amazon S3?" and the multipart
   upload overview** (W1, W4). Two web pages, twenty minutes. The contract an application
   actually programs against.
5. **"f4: Facebook's Warm BLOB Storage System"** (W18). About 16 pages. Senior reading: copies
   against erasure coding with real figures, and why data is moved as it cools.
6. **"Diving Deep on S3 Consistency"** (W20). About 1,900 words by the page's own count. How a
   store moved from eventual to strong read-after-write consistency, and what customers had built
   to cope before.
