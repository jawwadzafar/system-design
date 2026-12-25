# Research notes: "Where do large files go?" (talks, videos and incidents)

Researcher pass over conference talks and first-party accounts for step 25 of the path (slug
`blob-storage`). Written sources are in `written-sources.md` and are cross-referenced here as
W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For one talk the speaker's
own written version was read in part; for another the official transcript was read in part. No
talk below is recorded as watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Two web searches were used only to find candidates; nothing is cited from a search digest.
Pictures, slides and charts inside the pages were not seen.

**Robots files** were read first for every host. `www.allthingsdistributed.com`, `www.infoq.com`,
`www.usenix.org`, `aws.amazon.com`, `mailpace.com`: no rule against AI clients or the paths used.
`www.tinybird.co`: disallows a few unrelated blog folders, not the post used.
`blog.cloudflare.com`: content signals set to yes for search, AI input and AI training, so not a
refusal. No host used here refused.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Building and Operating a Pretty Big Storage System (My Adventures in Amazon S3)" | Andy Warfield (Amazon) | USENIX FAST '23 keynote, 2023; written version published 27 July 2023 as a guest post on Werner Vogels's site | https://www.allthingsdistributed.com/2023/07/building-and-operating-a-pretty-big-storage-system.html ; event page https://www.usenix.org/conference/fast23/presentation/warfield | not stated on either page (the post gives its own length as 6,277 words) | `partial read` of the speaker's own written version | Raw page text. Read: the introduction, "How S3 works", "Two early observations", the opening of the section on hard drives and its paragraph of drive figures, "Replication: data placement and durability", "The impact of scale on data placement strategy", and the start of "The human factors" (durability reviews). Not read: most of the hard-drive history, the heat-management section beyond single lines, and the last third of the post. The USENIX page was read for title, speaker and abstract only. The video was not watched. |
| T2 | "Magic Pocket: Dropbox's Exabyte-Scale Blob Storage System" | Facundo Agriel (Dropbox) | QCon Plus, November 2022; posted on InfoQ 7 July 2023 | https://www.infoq.com/presentations/magic-pocket-dropbox/ | 49:07 (stated on the InfoQ page) | `partial read` of the official transcript | Raw page text of InfoQ's transcript, from the start through the "Operations" section (architecture, zones, cells, buckets and volumes, finding a blob, erasure coding, cold storage, release cycle, verifications, the start of operations). Not read: the remaining operations stories, the lessons and the questions at the end. The video and slides were not opened. |

### First-party accounts and incident reports

| ID | Title | Author / organisation | Date | URL | Access level | How it was read |
|----|-------|----------------------|------|-----|--------------|-----------------|
| I1 | "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region" | Amazon Web Services | event of 28 February 2017 | https://aws.amazon.com/message/41926/ | `partial read` | Raw page text: the account of the event, the recovery timeline and the first paragraph of changes (through the mention of cells). The remaining paragraphs (the status dashboard's own dependency, the apology) were not read. |
| I2 | "Cloudflare incident on February 6, 2025" | Matt Silverlock, Javier Castro (Cloudflare) | February 2025 | https://blog.cloudflare.com/cloudflare-incident-on-february-6-2025/ | `partial read` | Raw page text: the summary, "What was impacted?" and most of the impact table. The timeline and remediation list were not read. |
| I3 | "Cloudflare incident on March 21, 2025" | Phillip Jones (Cloudflare) | March 2025 | https://blog.cloudflare.com/cloudflare-incident-march-21-2025/ | `partial read` | Raw page text: the summary paragraphs and the start of the impact section. The timeline and remediation list were not read. |
| I4 | "Hunting orphan objects: 45% off our ClickHouse storage bill (and a near data-loss incident)" | Irene Martínez (Tinybird) | 19 May 2026 | https://www.tinybird.co/blog/how-we-deal-with-cloud-orphan-objects | `full text read` | Raw page text of the whole article body. One chart of storage use was not seen. |
| I5 | "We used to store files as base64 strings in Postgres, but not anymore" | MailPace | 9 September 2023 | https://mailpace.com/blog/guides/we-used-to-store-files-as-strings-in-the-database-but-no-more | `full text read` | Raw page text of the whole post, including its code samples. |

### Discarded or not opened

| Candidate | Why it is not used |
|-----------|--------------------|
| Conference presentations of the Haystack (OSDI '10) and f4 (OSDI '14) papers | The presentation pages were not fetched. The papers themselves are W17 and W18. Not recommended as videos. |
| A post about moving documents out of a relational database, on a general blogging platform | Seen only as a search result. Not opened; nothing is used from it. |
| A post about encrypted media and large database values, on a developer community site | Seen only as a search result. Not opened; tier 3 at best. |
| Vendor bug-tracker entries about garbage collection in an open-source object store | Seen only as search results. Not opened. |
| re:Invent talks on S3 | Not searched for in depth; no official transcript was located. Nothing is listed. |

---

## 2. What each accessed source teaches

### T1: Warfield on S3

- At the top level S3 is a web front end with a REST interface, a namespace (index) service, a
  fleet of storage machines full of hard disks, and a fleet doing background work such as
  replication and tiering; in total hundreds of small services. `[verified: read in source]`
- The physics that shape an object store: hard disks have grown enormously in capacity while
  random access has barely improved. He gives about 120 random operations a second for a drive
  worked as hard as possible, about the same as when S3 launched in 2006. So capacity is cheap
  and requests per disk are scarce. `[verified: read in source]`
- Redundancy does two jobs: it protects against disk failure and it gives a choice of where to
  read from, which spreads load. Full copies are expensive in space and efficient for reads;
  erasure coding (he names Reed-Solomon: k data shards plus m parity shards, any k of the total
  suffice) cuts the space while surviving the same number of failures. He gives no parameters
  for S3. `[verified: read in source]`
- One customer's objects are deliberately spread over a very large number of disks, so one
  workload cannot make one disk hot and a burst can be served by far more disks than the
  customer could own. This is an argument for a shared store over a private file server that a
  small system cannot reproduce. `[verified: read in source]`
- S3 launched on 14 March 2006. `[verified: read in source]`
- Durability is treated as a human process as well as a statistical model: changes that could
  affect it go through a written "durability review" listing threats. `[verified: read in
  source]`

### T2: Agriel on Magic Pocket

- Magic Pocket is described as a very large key-value store whose values are blobs. Writes are
  immutable and tuned for blobs of about 4 MB; the key is a hash of the content.
  `[verified: read in source]`
- **The index is a database; the bytes are elsewhere.** A sharded MySQL index maps each hash to
  a cell and a bucket with a checksum; storage machines keep an in-memory index from hash to
  disk offset. This is the page's "key and metadata in the database, bytes in the store" design
  at exabyte scale. `[verified: read in source]`
- New data is written as full copies (four in a zone, in two zones, so eight in all), and a
  write is acknowledged only when all the storage machines have it. Once a volume fills and
  closes it becomes eligible for erasure coding. `[verified: read in source]`
- Coding examples he gives: a 6+3 Reed-Solomon code at 1.5 times, and a locally repairable code
  at about 1.33 times, with the Azure paper (W19) named as the model. Cross-zone replication
  doubles whatever the in-zone figure is. `[verified: read in source]`
- **Cold data.** Their observation: about 90% of retrievals are for data uploaded in the last
  year and about 80% happen within the first 100 days. A cold tier splits a blob across three
  regions (two halves and their XOR), cutting cross-region overhead from 2 times to 1.5 times,
  with any two regions enough for a read. `[verified: read in source]` (The retrieval
  percentages were stated in the transcript while describing a chart that was not seen.)
- **Verification never stops.** He lists a verifier that checks the upstream file-to-hash
  records against the store, an index verifier that asks every storage machine whether it holds
  each indexed blob, a sampling "watcher" that fully validates blobs a minute, an hour, a day and
  a week after write, a check that deleted extents really held only deleted hashes, and a disk
  scrubber. Background traffic of this kind is most of their disk load.
  `[verified: read in source]` This is the defence against drift between metadata and bytes
  (W-notes 2.5), practised continuously instead of as an occasional clean-up. `[derived]`
- Repair: about four extents (1 to 2 GB each) repaired every second, against a target of under
  48 hours that is built into the durability model. `[verified: read in source]`

---

## 3. Real incidents

### I1: Amazon S3, Northern Virginia, 28 February 2017

- **What happened.** While debugging slow billing, an engineer ran a command from an established
  playbook to remove a few servers; a mistyped input removed many more. The removed servers
  supported the index subsystem (metadata and location of every object in the region, needed
  for every read, list, write and delete) and the placement subsystem (allocating storage for
  new objects). Both had to be fully restarted, and S3 in that region could serve nothing while
  they were. `[verified: read in source]`
- **Timeline as stated.** Command at 9:37 AM Pacific. Reads, lists and deletes began to recover
  at 12:26 PM and were normal by 1:18 PM. Writes needed the placement subsystem and recovered by
  1:54 PM. `[verified: read in source]`
- **Why recovery was slow.** Those subsystems had not been fully restarted in the larger regions
  for many years; the system had grown, and restart plus integrity checks on the metadata took
  longer than expected. `[verified: read in source]`
- **Fix.** The tool now removes capacity more slowly and refuses to take a subsystem below its
  minimum; further partitioning into smaller cells to speed recovery. `[verified: read in
  source]`
- **Lesson for the page.** An object store is also a metadata system: the bytes were never at
  risk, yet nothing could be read because the index was down. And other services that used the
  store fell with it. Handing files to a store moves the dependency; it does not remove it.
  `[derived]`

### I2: Cloudflare R2, 6 February 2025

- **What happened.** During routine handling of an abuse report about a site hosted on the
  object store, an operator's action disabled the production gateway service that fronts the
  store's API, instead of the one site. All operations against the store failed for 59 minutes
  (08:14 to 09:13 UTC). `[verified: read in source]`
- **Knock-on effects.** Services built on the store failed with it: video and image products saw
  all uploads fail; a vector index lost all writes and three quarters of queries; log delivery
  dropped some logs (up to 13.6% for jobs writing to the store) because buffers filled. On
  recovery, the rush of reconnecting clients loaded the store's metadata layer for another 23
  minutes. `[verified: read in source]`
- **No data was lost or corrupted;** only the front end was affected. `[verified: read in
  source]`

### I3: Cloudflare R2, 21 March 2025

- **What happened.** During a credential rotation for the gateway that authenticates to the
  storage back end, the new credentials were deployed to a development instance instead of
  production. When the old credentials were deleted, the production gateway could no longer
  authenticate. For 1 hour 7 minutes (21:38 to 22:45 UTC) all writes failed and about 35% of
  reads failed globally. No data was lost; uploads that had returned success were kept.
  `[verified: read in source]`
- **Lesson shared by I2 and I3.** Both were operator errors against the access path, not
  failures of durability. Durability and availability are separate promises, which matches the
  separate figures vendors quote for each (W2). `[derived]`

### I4: Tinybird, orphaned objects and a cleanup that deleted live data, 2026

- **The orphan problem.** Their database clusters keep data in object storage, with references
  to each object tracked in a separate coordination service, in effect a reference count. When a
  replica was removed, some references were left behind, so some objects could never reach a
  count of zero and were never deleted. This built up to several petabytes; cleaning it cut
  their object storage bill by roughly 45%. `[verified: read in source]`
- **The cleanup incident.** Their collector worked in three phases: gather metadata from all
  clusters, work out which objects look unused, delete. On some runs the gathering step timed
  out silently and produced an incomplete picture of what was live; later phases carried on, and
  live objects were classed as garbage and deleted. They found out when the database tried to
  read them and the store answered not found. `[verified: read in source]`
- **Recovery** was possible from backups but hard: object names in the store are opaque
  identifiers unrelated to the original paths, backup layout differed from runtime layout, and
  restoring one object often revealed more missing ones. Everything was recovered.
  `[verified: read in source]`
- **Their lessons.** The hard part is proving data is unused before deleting it, not finding
  garbage; a deletion process is only as reliable as the snapshot of live data it starts from.
  Fixes: validate that the snapshot is complete, make phases refuse to continue after a failed
  one, better visibility, rehearsed recovery. `[verified: read in source]`
  **Quote for checking:** "It was proving that data was truly unused before we dared to delete
  it."
- **Scope caution.** This is a database engine's own metadata drifting from an object store, not
  an application's rows drifting from uploads. The mechanism (references in one system, bytes in
  another, a sweep that trusts an incomplete list) is the same; the page should say it is an
  analogous case. `[derived]`

### I5: MailPace, attachments in PostgreSQL rows, 2023

- **What happened.** The service stored e-mail attachments in the database as base64 text, so
  some rows held a 30-megabyte string. The database grew by several gigabytes a day and an
  outage followed when the database machine's disk filled; the post calls the attachments one
  contributing factor. `[verified: read in source]`
- **Why they had done it.** Attachments arrive base64-encoded and are sent that way, so keeping
  them in the database avoided decoding and re-encoding and kept one source of truth. The post
  defends this as a reasonable early choice. `[verified: read in source]`
- **Fix.** Leave the send path alone; after an e-mail is delivered, a background job copies each
  attachment to an object store and clears the column. Deleting the e-mail row triggers a
  background delete of the stored file. Within an hour about 500 MB had left the database and
  its growth stopped. `[verified: read in source]`
- **Lesson for the page.** In-database storage was right while small and wrong at their growth
  rate, and the move did not have to be all at once: the bytes moved when they went cold. The
  delete-on-row-delete hook is the simplest orphan defence, and it is not transactional with the
  row. `[derived]`

---

## 4. Numbers

| Number | Context | Source | Seen in |
|---|---|---|---|
| About 120 random operations a second per hard disk, roughly unchanged since 2006 | Warfield, 2023 | T1 | source text |
| S3 launched 14 March 2006; millions of drives; hundreds of microservices | Warfield, 2023 | T1 | source text |
| Over 600,000 storage drives; about 100 disks and over 2 PB per storage machine; over four nines of availability; tens of millions of requests a second (much of it background) | Dropbox, talk recorded November 2022 | T2 | source text |
| Four copies in a zone, two zones: 8 times before coding; 6+3 code 1.5 times; locally repairable code about 1.33 times | Dropbox, 2022 | T2 | source text |
| Cold tier: cross-region overhead from 2 times to 1.5 times | Dropbox, 2022 | T2 | source text |
| About 90% of retrievals are for data under a year old; about 80% within 100 days of upload | Dropbox, 2022; spoken about a chart that was not seen | T2 | source text (transcript); **re-check wording** |
| About 4 extents of 1 to 2 GB repaired a second; repair target under 48 hours | Dropbox, 2022 | T2 | source text |
| Outage from 9:37 AM; reads back by 1:18 PM; writes by 1:54 PM Pacific | S3, one region, 28 February 2017 | I1 | source text |
| 59 minutes, 100% of operations failed | Cloudflare R2, 6 February 2025 | I2 | source text |
| 1 hour 7 minutes; 100% of writes and about 35% of reads failed | Cloudflare R2, 21 March 2025 | I3 | source text |
| Several petabytes of orphaned objects; roughly 45% off the object storage bill | Tinybird, May 2026 | I4 | source text |
| Rows with a 30 MB string; database growing several gigabytes a day; 500 MB freed in the first hour | MailPace, September 2023 | I5 | source text |

Derived (`[derived]`): in I1, reads were unavailable for about 3 hours 40 minutes and writes
for about 4 hours 17 minutes, counting from the command to full recovery of each.

No number here was seen only in a tool's digest.

---

## 5. Watch or read next

None of the videos was watched. Recommendations rest on the written versions that were read.

Beginner friendly:

1. **I5, the MailPace post** (4-minute read by its own label). A small, honest story of files in
   database rows working until they did not, with the fix shown in a few lines.
2. **I1, the S3 2017 summary** (one page). Shows that an object store has an index, and what its
   absence looks like.

Senior:

3. **T1, Warfield's written keynote** (6,277 words by the page's count; the video's length is
   not stated). Why disks, redundancy and scale make a shared object store behave as it does.
   Read the written version; the recording is embedded at the end of the post.
4. **T2, Agriel's Magic Pocket talk** (49:07 on InfoQ, with a full transcript). A concrete
   architecture: index in a database, immutable blocks, copies first and coding later, cold
   tiering, and constant verification.
5. **I4, the Tinybird post** (length not stated). The best account found of the risk in cleaning
   up orphans.

---

## 6. Open items for the fact checker

- T1 and T2 are `partial read`. Anything the page takes from them should be re-read in place;
  the unread parts are listed in the log.
- T2's retrieval percentages (90% within a year, 80% within 100 days) come from a transcript
  sentence about a chart. Check the exact wording before the page uses them.
- T2 gives the event as QCon Plus November 2022 in the page's topic tags and 7 July 2023 as the
  posting date. Confirm both.
- I1: only the first three paragraphs were read. Check the timeline figures and whether the
  unread paragraphs add anything about dependent services.
- I2 and I3: the timelines and remediation lists were not read. The page should not describe
  their fixes without reading them.
- I4 concerns a database engine's storage layer, not application uploads. If the page uses it,
  it must say so.
- Not found: a first-party incident report about application-level dangling references (a row
  pointing at a missing upload), about a leaked signed address, or about a shared file system
  causing an outage. Any such claim on the page would be unsupported by these notes.
