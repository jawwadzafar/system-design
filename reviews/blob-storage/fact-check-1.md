# Fact-check 1: `blob-storage` (step 25, "Where do large files go?")

**Verdict: FAIL**

Date: 2026-12-25. Page checked: `content/decisions/blob-storage.md` and its
three pictures in `content/assets/blob-storage/`.

Three claims are `not supported`. All three have a one-sentence fix (F1 to
F3), each no longer than the text it replaces:

1. "We found no measurement on solid-state disks" (claim 41). A source in the
   page's own ledger, SQLite's 2017 study, says in its section 2.1 that every
   test machine but one used a solid-state disk. What we did not find is a
   size threshold for such disks.
2. "Our 100 KB is the lowest measured figure" and, in the ledger, "the lowest
   crossover any source measured" (claim 43). SQLite's own 2011 table shows
   lower crossovers at smaller page sizes. 100 KB is the lowest rule of thumb
   a source states, at its two best page sizes.
3. "Tinybird now checks that the list is complete and stops when a phase
   fails" (claim 60). The post lists its improvements in four short bullets.
   None says the collector stops when a phase fails.

Counts by verdict (83 claims): supported 47; supported with a wording fix 12;
not supported 3; could not verify 2 (both are statements that we found
nothing, labelled as such on the page); own inference 19 (all hold; two need
a label, F15 and F16).

Every link resolves. The ledger's access levels match the research log.

## How sources were read

Every source in the ledger was downloaded again with one plain request under
the default client name and read as raw text (HTML through a text browser,
PDFs through a text extractor). No summarising tool was used. The robots file
of each host was read first. No source picture was opened.

Robots findings:

- No host used by the page refuses. No file names AI clients with a rule
  against the paths used.
- `blog.cloudflare.com` carries content signals: yes to search, AI input and
  AI training. Not a refusal.
- `12factor.net` and `dropbox.tech` have no robots file (not-found).
- `www.tinybird.co` disallows a few unrelated blog folders, not the post.
- The f4 paper's address on `www.usenix.org` now redirects to a file host of
  the same publisher, which has no robots file (not-found). The paper was
  read from the host that serves it. The ledger link still works.
- `arxiv.org` and `www.usenix.org` ask for a delay between requests; it was
  kept.

## Arithmetic, redone

| Sum on the page | Recomputed | Result |
|---|---|---|
| 20,000 × 2 MB = 40,000 MB = 40 GB a day | 40,000 MB | correct |
| 20,000 × 500 bytes = 10,000,000 bytes = 10 MB a day | 10,000,000 | correct |
| 40,000 ÷ 10 = 4,000 | 4,000 | correct |
| 10,000,000 ÷ 2,000 = 5,000 chunk rows | 5,000 | correct |
| 14 ÷ 10 = 1.4 | 1.4 | correct |
| 800 × 60 KB = 48 MB a year | 48,000 KB | correct |

## The points the writer asked about

**The 100 KB line.** It is labelled as ours in four places: under "Small
files" ("we take the lower end"), under the table, in "Rough numbers" and in
the ledger. It is not labelled in the short answer, where it first stands
(F15). The 2006 study carries its date, products, one machine and spinning
disks. The 2011 study carries its date and machine but drops the condition
that decides the figure: page size. In SQLite's table the database wins at
100 KB only at page sizes of 8,192 and 16,384 bytes, and narrowly (ratios of
about 1.03). At 4,096 bytes separate files already win at 100 KB; at 1,024
bytes the crossover is near 20 KB. So "lowest measured" is wrong (F2), and
the condition must be stated (F4). The page does say the figure is not a
current fact. That part is right.

**The write-order rule.** Labelled as ours in the first sentence of its
section and in the ledger, and the picture is captioned "Illustrative". The
reasoning holds: bytes then row, and row then bytes on delete, both leave an
orphan after a crash. It assumes each upload gets a new key. No source read
states this ordering. MailPace's delete hook happens to follow it.

**Tinybird.** The whole article body was read again. The scope label
("analogous case", an engine's own storage layer) is right. The three phases
and the silent time-out are in the post. Two problems: the fixes are
overstated (F3), and the page does not say the deleted objects were all
restored from backups, which the post stresses (F10).

**Cloudflare.** Summary and impact section read again. The disabled gateway,
"all operations" failing, 59 minutes, and no loss or corruption of stored
data are all there. Nothing on the page goes beyond the parts read. Supported.

**"No atomic update across two keys."** The guide's note says there is
"no way to make atomic updates across keys", unless the application builds
it. Supported. "No transaction covers both" and "rows and bytes can disagree"
are our step from that, and they hold.

**Heroku's daily restart.** Supported, but not by the Dynos page. Its
paragraph on the temporary file system says files are not visible to other
dynos and are discarded when a dyno stops or restarts. "Which happens daily"
is in the S3 article, in the part the log says was read. The ledger row
covers both pages, so it is honest.

**Azure: slower reads.** Supported. The introduction calls performance the
trade-off against three full copies, and says the hit comes with a lost or
offline fragment (and with hot storage nodes, which the page leaves out),
when the store reads enough other fragments to reconstruct the data.

**The 2017 S3 outage.** Supported. The summary says an input to a command was
entered incorrectly, the removed servers supported the index and placement
subsystems, both needed a full restart, and S3 "was unable to service
requests" meanwhile. The sentence is already scoped to one region. A detail
the page may ignore: reads began to return before the index had fully
recovered.

## Claims

Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Object store plus a row is the default | Short answer | own inference | Labelled in the ledger; holds | |
| 2 | Row only if under about 100 KB, small in total, changes with its record | Short answer, summary | own inference | Labelled later, not here | F15 |
| 3 | Server's disk only for files you can lose | Short answer | own inference | Follows from claims 18 and 19 | |
| 4 | Bytes outside the database can drift from rows | Short answer | supported | Wiki, minuses of external files; 2006 study, 3.1 | |
| 5 | Blob means binary large object | l. 46 | supported | 2006 study, abstract | |
| 6 | Object is bytes plus labels such as content type; bucket; key | l. 55 | supported | S3 guide, "Objects", "Buckets", "Keys" | |
| 7 | S3 launched in 2006 | l. 59 | supported | Warfield, introduction: 14 March 2006 | |
| 8 | No real folders; a slash is a character | l. 60 | supported | S3 guide, object key naming: flat structure, prefixes and delimiter | |
| 9 | A write replaces the whole object | l. 61 | supported | S3 guide, consistency model: a PUT overwrites or replaces an existing object | See claim 33 |
| 10 | A reader gets the old or the new, never a mixture | l. 61 | supported | Same section; for a concurrent read of an existing key | |
| 11 | Wiki, 2006 study and Dropbox "all describe this split" | l. 65 | supported with a wording fix | The wiki and the study keep the bytes on a file system, not an object store; Dropbox's index maps block hashes | F6 |
| 12 | Picture 1: row with parcel, key, size; one object | image | own inference | Our illustration; values match the text | |
| 13 | The study warns the application must keep them in step | l. 72 | supported | 2006 study, 3.1 | |
| 14 | Table of four places; middle column ours | l. 79 | own inference | Labelled under the table | |
| 15 | Wiki's test: record and file never seen apart | l. 90 | supported | Wiki, "When should files be stored in the database?" | |
| 16 | In a row: transaction, replicas, backups, no extra machinery | l. 91 | supported | Wiki, pluses overall and the inspection example | |
| 17 | "The measurements" put the line between 100 KB and 1 MB | l. 93 | supported with a wording fix | The studies' stated rules do; SQLite's raw table goes lower | F5 |
| 18 | Twelve-Factor: do not assume local files last | l. 98 | supported with a wording fix | VI. Processes, fourth paragraph. Last clause tracks the source | F12 |
| 19 | Heroku: invisible to other servers, discarded at restart, daily | l. 101 | supported | Dynos, temporary file system; S3 article, opening | |
| 20 | GitLab: NFS can stand in, not typically recommended | l. 106 | supported with a wording fix | NFS page, opening. Wording tracks the source | F11 |
| 21 | Shared file system only for programs needing paths | l. 108 | own inference | Labelled | |
| 22 | Heroku: large pass-through uploads can delay requests, cause timeouts | l. 113 | supported | S3 article, pass-through uploads; timeouts named for single-threaded servers | |
| 23 | Signed address: one action, one object, limited time | l. 115 | own inference | Our definition; agrees with S3 guide on presigned URLs | |
| 24 | Heroku: harder to build; app "cannot alter" the file | l. 117 | supported with a wording fix | Source says it "can be more complex" and "limits" changes | F7 |
| 25 | S3: multipart from about 100 MB; failed part re-sent alone | l. 118 | supported | Multipart overview, opening; limits page | |
| 26 | Order of the two writes | l. 124 | own inference | Labelled; reasoning holds | |
| 27 | Picture 2: crash between two writes | image | own inference | Captioned "Illustrative" | |
| 28 | Picture 3 and "in words" | image, l. 139 | own inference | Agrees with the table | |
| 29 | S3: no atomic update across two keys | l. 148 | supported | S3 guide, note under the consistency model | |
| 30 | A clean-up job can delete the wrong data | l. 150 | own inference | Labelled | |
| 31 | Wiki: in-database backup has nothing external to track | l. 152 | supported | Wiki, pluses overall | |
| 32 | Wiki: two sets of permissions for external files | l. 155 | supported | Wiki, minuses of external files | |
| 33 | "No partial change" | l. 157 | own inference | The pages read describe whole-object PUTs; none says a partial change is impossible. Not in the list of our reasoning | F16 |
| 34 | Store unreachable: no uploads, no downloads | l. 159 | own inference | Labelled | |
| 35 | 2006 study: data logged too, so generally written twice | l. 162 | supported | 2006 study, 2.2 | |
| 36 | 40 GB a day against 10 MB; 4,000 times | l. 167 | supported | Recomputed | |
| 37 | 2006: SQL Server 2005, Windows file system, one machine, spinning disks | l. 172 | supported | 2006 study, table 1 and 4.2 (a beta release; 7,200 rpm disks) | |
| 38 | Database better under 256 KB, files over 1 MB | l. 174 | supported | 2006 study, abstract | |
| 39 | SQLite 2011: reads faster in the database below about 100 KB | l. 175 | supported with a wording fix | True only at page sizes 8,192 and 16,384; lower at smaller pages | F4 |
| 40 | Both old; only reading and writing speed | l. 177 | supported | Both pages (the 2011 one measures reads only) | |
| 41 | "We found no measurement on solid-state disks" | l. 177 | not supported | SQLite 2017 study, section 2.1: all machines but one used a solid-state disk | F1 |
| 42 | No measurement of backup time or replication | l. 178 | could not verify | A negative. Nothing in the ledger sources contradicts it | |
| 43 | "Our 100 KB is the lowest measured figure" | l. 179, ledger | not supported | SQLite 2011 table: crossover near 20 KB at 1,024-byte pages, 50 to 100 KB at 4,096 | F2 |
| 44 | PostgreSQL: chunks of about 2,000 bytes, own rows, side table, 1 GB a field | l. 181 | supported | TOAST page, introduction and on-disk section; version 19 | |
| 45 | 5,000 chunk rows for 10 MB | l. 183 | supported | Recomputed | |
| 46 | S3 standard: eleven nines, 99.99% over a year, "designed to provide" | l. 186 | supported | Data protection page, list of features | |
| 47 | Vendor design targets, not measurements | l. 188 | own inference | Holds; the source's own verb is "designed" | |
| 48 | MailPace: attachments as text in rows, 30 MB, gigabytes a day, disk filled | l. 194 | supported | Post, opening and "Growing pains". Source: some rows "could have" a 30 megabyte string | |
| 49 | Attachments one contributing factor | l. 196 | supported | Post, first paragraph | |
| 50 | MailPace's fix: background job after delivery, then clear the column | l. 199 | supported | Post, the job and its trigger | |
| 51 | Local file vanishes at restart or is on another server | l. 204 | supported | As claims 18 and 19 | |
| 52 | Three sources of orphans | l. 211 | supported | Rails guide; 2006 study 3.1; multipart overview | |
| 53 | Parts "stay stored and billed indefinitely", never an object | l. 212 | supported with a wording fix | Guide: parts are kept and billed until the upload is completed or stopped | F8 |
| 54 | Rails: removes files "left unattached for more than two days" | l. 217 | supported with a wording fix | The example selects unattached files created more than two days ago | F9 |
| 55 | The age limit protects uploads in flight | l. 218 | own inference | Labelled; holds | |
| 56 | S3 bucket rule aborts unfinished uploads after set days | l. 219 | supported | Lifecycle page for incomplete multipart uploads | |
| 57 | Tinybird: analogous case, engine's own storage | l. 224 | supported | Post, opening sections | |
| 58 | Three phases: gather, work out, delete | l. 225 | supported | Post, "Building a garbage collector" | |
| 59 | Gathering timed out silently; live objects deleted | l. 226 | supported with a wording fix | Post, "When cleanup goes wrong". Omits that everything was restored; "timed out silently" is the source's phrase | F10 |
| 60 | Tinybird now checks completeness and stops when a phase fails | l. 230 | not supported | Post, "Lessons learned": stronger snapshot validation, safer orchestration between phases. No more detail | F3 |
| 61 | GitLab's clean-up tasks default to a dry run; lost-and-found | l. 231 | supported with a wording fix | True of four tasks read; the task that removes unreferenced large files at once shows no dry run | F13 |
| 62 | Cloudflare, February 2025: gateway disabled, 59 minutes, no data lost | l. 236 | supported | Post, summary and impact | |
| 63 | Keeping and serving are separate promises; the defence | l. 238 | own inference | Labelled | |
| 64 | S3 calls signed addresses "bearer tokens" | l. 244 | supported | Presigned URL page, limiting capabilities | |
| 65 | No published incident of a leaked signed address found | l. 245 | could not verify | A negative, stated as ours | |
| 66 | At most seven days | l. 247 | supported | Same page: up to 7 days with the current signature version | |
| 67 | Erasure coding: k pieces, m extra, any k rebuild | l. 253 | supported | Warfield, replication section | |
| 68 | f4: 10 + 4 inside a data centre, 1.4 times | l. 255 | supported | f4 paper, section 1 and the 2.1 derivation | |
| 69 | Azure paper: reads slower when a piece is missing | l. 256 | supported | Introduction, trade-off paragraph | |
| 70 | Haystack: one photo per file on NFS; over ten disk operations; packed files, one operation | l. 260 | supported | Paper, sections 1 and 2.2 | |
| 71 | Dropbox: MySQL index; checkers compare it with the machines | l. 267 | supported | Cowling, "Block Index"; Agriel transcript, "Verifications" | |
| 72 | 2017 S3 outage: mistyped command, index servers, nothing read | l. 269 | supported | AWS summary, first two paragraphs | |
| 73 | S3: a read after a successful write returns the new object | l. 273 | supported | S3 guide, consistency model | |
| 74 | Vogels 2021: earlier, rare reads of an older version | l. 274 | supported with a wording fix | Post, opening sections. Wording tracks the source | F14 |
| 75 | Infrequent-access classes: 128 KB and 30 days minimum | l. 277 | supported | Storage classes page | |
| 76 | A deleting rule applies to existing objects | l. 278 | supported | Lifecycle page, "Existing and new objects" | |
| 77 | SQLite 2017: 10 kB blobs about 35% faster, heavy caveats | l. 282 | supported | Summary and caveats | |
| 78 | Wiki advises against rows only from 100 MB | l. 284 | supported with a wording fix | Wiki adds: where performance is critical | F17 |
| 79 | Self-check 1 | l. 292 | own inference | Agrees with the short answer | |
| 80 | Self-check 2: payroll forms, 48 MB a year | l. 301 | own inference | Our scenario; sum correct | |
| 81 | Self-check 3: rising bill, flat count | l. 309 | own inference | Our scenario; the "stops if incomplete" advice is ours and holds | |
| 82 | Read-next lengths: 4 minutes; one page; about 10 pages; about 14 pages | l. 317 | supported | Post's own label; 11 pages with the title page; 14 pages | |
| 83 | Ledger: authors, titles, dates, venues | ledger | supported | Each page's own header or footer | |

## Fixes

Each replacement is no longer than the text it replaces.

**Blocking (not supported):**

- **F1** (claim 41). Replace
  `We found no measurement on solid-state disks, and none of backup time or replication.`
  with
  `We found no size line for solid-state disks, and none for backup time or replication.`
- **F2** (claim 43). Replace
  `Our 100 KB is the lowest measured figure, not a current fact.`
  with
  `Our 100 KB is the lowest stated rule, not a current fact.`
  In the ledger's list of our reasoning, replace
  `It is the lowest crossover any source measured, chosen by`
  with
  `It is the lowest threshold any source states, chosen by`
- **F3** (claim 60). Replace
  `Tinybird now checks that the list is complete and stops when a phase fails.`
  with
  `Tinybird reports stricter list checks and safer hand-offs between phases.`

**Wording (do not block, but F4 and F10 matter):**

- **F4** (claim 39). Replace
  `The SQLite project, measuring its own database on one Linux workstation in 2011, found reads faster from the database below about 100 KB.`
  with
  `SQLite's 2011 test on one Linux workstation found database reads faster below about 100 KB at its best page sizes, lower at smaller ones.`
- **F5** (claim 17). Replace `The measurements under` with `The studies under`.
- **F6** (claim 11). Replace
  `The PostgreSQL community wiki, a 2006 Microsoft Research study and Dropbox's storage engineers all describe this split.`
  with
  `The PostgreSQL wiki and a 2006 Microsoft study describe it for files, Dropbox's engineers for blocks.`
- **F7** (claim 24). Replace
  `it is harder to build, and your application cannot alter the file before it is stored.`
  with
  `it can be harder to build, and limits altering the file before it is stored.`
- **F8** (claim 53). Replace `stay stored and billed indefinitely` with
  `stay stored and billed till aborted`. In the ledger row for multipart
  upload, replace `stored and billed indefinitely` with
  `stored and billed till aborted`.
- **F9** (claim 54). Replace
  `removes files left unattached for more than two days`
  with
  `removes unattached files created over two days ago`.
- **F10** (claim 59). Replace
  `On some runs the gathering timed out silently, the picture was incomplete, and live objects were deleted.`
  with
  `Some gathering runs timed out unnoticed, so live objects looked unused and were deleted, then restored.`
- **F13** (claim 61). Replace `GitLab's clean-up tasks default to a dry run`
  with `Most GitLab clean-ups default to a dry run`.
- **F17** (claim 78). Replace
  `The PostgreSQL wiki advises against rows only from 100 MB.`
  with
  `The wiki warns off rows only from 100 MB if speed matters.`

**Wording that follows a source too closely (see next section):**

- **F11** (claim 20). Replace
  `but is not typically recommended, for performance reasons`
  with
  `but usually advises against it, citing performance`.
  In the ledger row, replace
  `NFS as a stand-in that is not typically recommended`
  with
  `NFS as a stand-in GitLab usually advises against`.
- **F12** (claim 18). Replace `and a restart usually wipes local files` with
  `and restarts tend to clear local files`.
- **F14** (claim 74). Replace
  `that earlier, on rare occasions, a read could return an older version.`
  with
  `that earlier, very occasionally, a read could get a stale object.`

**Labels for our own reasoning:**

- **F15** (claim 2). In the short answer, replace
  `each file is under about 100 KB, the total will stay small beside your other data,`
  with
  `each file is under about 100 KB (our line), the total stays small beside the rest,`
- **F16** (claim 33). In the ledger's list of our reasoning, replace
  `"sending 2 MB again"` with `"no partial change"`.

## Wording that follows a source closely

No sentence is copied. The two marked quotations ("designed to provide",
"bearer tokens") are short and exact. Four runs sit close to a source's own
words without quotation marks:

| Where | Page | Source's words (short) | Fix |
|---|---|---|---|
| l. 108 and ledger | "not typically recommended, for performance reasons" | "isn't typically recommended for performance reasons" | F11 |
| l. 100 | "a restart usually wipes local files" | "will usually wipe out all local ... state" | F12 |
| l. 227 | "timed out silently" | "timed out silently" | F10 |
| l. 275 | "on rare occasions ... return an older version" | "on rare occasions"; "return an older version" | F14 |

Also noted, no fix needed: "which happens daily" (l. 102) is Heroku's
three-word phrase; it is a bare fact with no other natural wording.

## Pictures, worked examples and scenarios against the sources

Plainly: none follows a source closely. They are ours.

- **Picture 1** (a row pointing to an object). No source read has a drawing
  of this; the sources' figures, by their captions, are a photo-serving path
  through a delivery network, timing diagrams of concurrent writes, and
  performance charts. The key name and parcel number are invented.
- **Picture 2** (a crash between two writes). No source states this ordering
  or draws it.
- **Picture 3** (three questions). The questions and their order are the
  page's own verdict. No source has a decision tree.
- **The parcel tracker** (2 MB proof-of-delivery photo, 20,000 a day,
  500-byte row). Ours. The wiki's example is also a photo tied to a record
  (inspection photos), but it argues for keeping the photo in the row; the
  page's example is a different business and reaches the opposite placement.
  Not a retelling.
- **Self-check 2** (payroll forms). Ours. It applies the wiki's test to an
  invented case with invented numbers.
- **Self-check 3** (bill rising, file count flat, abandoned uploads). Ours.
  Tinybird's post is also about orphans found through cost, but its cause
  (references left behind when a replica is removed) and setting are
  different, and no detail is carried over. Not an incident with the name
  removed.
- The incidents on the page (MailPace, Tinybird, Cloudflare, Amazon) are all
  named, dated and first-party.

## Ledger findings

- Access levels match the research log for every row.
- Nothing rests on a source at `model memory` or `secondary summary`. The
  three memory-only rows in the log are not on the page.
- No talk is implied to have been watched. Both talk rows say "Not watched".
- The Heroku row is honest about which page gave what, taken as a pair; the
  daily restart comes from the S3 article, not the Dynos page.
- The SQLite 2017 row says the method detail was not read. That unread part
  holds the sentence that defeats claim 41. I read that one sentence of
  section 2.1 and no more; the level stays `partial read`.
- The Tinybird row is `full text read` and I confirm it: the whole article
  body was read again in this check.
- The ledger's "Left out" paragraph says no size threshold for solid-state
  disks was found. That wording is accurate and can stay.
- The f4 link redirects to another host of the same publisher. No change
  needed.

## Link findings

All 31 outside links answered with success and point to what the page says.
The three links under "Before you read" resolve to pages with the titles
given. Backups and cost are both later steps in the topic map, as the page
says.

## What I could not check, and why

- Claims 42 and 65 are statements that nothing was found. They cannot be
  proved; nothing in the sources read contradicts them, and the page words
  them as ours.
- Charts and diagrams in the sources were not opened. The page rests on no
  figure, and the comparison above uses captions and prose only.
- Parts of sources the page does not use (the Cloudflare timeline in full,
  the rest of the two Facebook papers, the Azure paper past its first page)
  were not read.
