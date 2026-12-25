# Fact-check 2: `blob-storage` (step 25, "Where do large files go?")

**Verdict: PASS**

Date: 2026-12-25. Scope: what `changes-after-round-1.diff` changed in
`content/decisions/blob-storage.md` and in two pictures
(`crash-between-two-writes.svg`, `three-questions.svg`), plus the ledger and
the list of our own reasoning. Unchanged text was not checked again.

No claim in scope is `not supported`. Three wording fixes are listed (W1 to
W3). They do not block, but W3 should be applied before publishing: the list
of our own reasoning still names a defence that was cut from the page.

Counts by verdict (52 claims in scope): supported 30; supported with a
wording fix 3; not supported 0; could not verify 2 (both are statements that
we found nothing, labelled as such on the page); own inference 17 (all hold
and all are labelled, in place or in the list).

## The diff

The diff covers three files and no others: the page and the two pictures
named above. Every added line in the diff is present in the files as they
stand, so the diff describes the page that was checked. The third picture,
`row-points-to-object.svg`, is not in the diff and was not re-checked.

## How sources were read

Twelve sources were downloaded again, each with one plain request under the
default client name, and read as raw text (HTML through a text browser, PDFs
through a text extractor). No summarising tool was used. No source picture
was opened. The robots file of each host was read first.

Robots findings, with the three rulings applied:

- No host opened in this round refuses. None has a block naming AI clients,
  none carries content signals against AI training, and no page opened was
  only a redirect to another host.
- `12factor.net` has no robots file (not-found). Not a refusal.
- `docs.gitlab.com` disallows review apps and numbered old versions; the two
  pages used are neither.
- `www.tinybird.co` disallows a few unrelated blog folders, not the post.
- `arxiv.org` and `www.usenix.org` ask for a delay between requests; it was
  kept.

Opened in this round: the PostgreSQL wiki page (all of it), GitLab's NFS page
(opening, required features, recommended options), the Rails guide (the
closing note of the direct-uploads section and the section on purging
unattached uploads), the Haystack paper (abstract, sections 1 and 2.2), the
2006 study (sections 2.1, 2.2 and 3.1), SQLite's 2011 page (all), Heroku's S3
article (opening and the two upload sections), Tinybird's post (the failure
and lessons sections), the Twelve-Factor page, Vogels's 2021 post (opening),
the S3 multipart overview (top through pricing), and GitLab's clean-up page
(the task descriptions).

## Round 1's fixes, one by one

| Fix | Applied as worded? | Checked against the source this round |
|---|---|---|
| F1 "no size line for solid-state disks" | yes | A negative; nothing read contradicts it |
| F2 "lowest stated rule"; list: "lowest threshold any source states" | yes, both places | SQLite 2011 states the 100 KB rule; the 2006 study 256 KB; the wiki 100 MB |
| F3 "stricter list checks and safer hand-offs between phases" | yes | Tinybird, "Lessons learned", first two bullets |
| F4 SQLite sentence with page sizes | yes | SQLite 2011 table and rules of thumb. See W2 |
| F5 "The studies under" | yes | |
| F6 "describe it for files, Dropbox's engineers for blocks" | yes | Wiki and 2006 study seen; Dropbox not reopened |
| F7 "can be harder to build, and limits altering the file" | yes | Heroku: "more complex to implement"; it "limits the ability to modify files" |
| F8 "stored and billed till aborted", page and ledger | yes, both places | Multipart overview: parts kept and charged until the upload is completed or stopped |
| F9 "unattached files created over two days ago" | yes | Rails example selects unattached blobs by creation time, two days back |
| F10 "timed out unnoticed ... then restored" | yes | Tinybird: the collection step timed out; "we did recover everything" |
| F11 "usually advises against it, citing performance", page and ledger | yes, both places | GitLab NFS page, opening |
| F12 "restarts tend to clear local files" | yes | Twelve-Factor, VI, fourth paragraph |
| F13 "Most GitLab clean-ups default to a dry run" | yes | Clean-up page: dry run named as the default for the upload tasks; the task that removes unreferenced large files at once shows none |
| F14 "very occasionally, a read could get a stale object" | yes | Vogels: in rare circumstances a call could return an older version |
| F15 "(our line), the total stays small beside the rest," | yes | |
| F16 list: "no partial change" | yes | |
| F17 "warns off rows only from 100 MB if speed matters" | yes | Wiki, last section: very large files where performance is critical |

All seventeen are applied as worded.

## Arithmetic, redone

| Sum on the page | Recomputed | Result |
|---|---|---|
| Files under your other data, so at most double | files F < other data D, so D + F < 2 × D | correct; "almost double" in the table is the same bound |
| 800 × 60 KB = 48,000 KB = 48 MB a year | 48,000 KB; 48 MB | correct |
| 2 GB = 2,000 MB | 2,000 MB, decimal units as elsewhere on the page | correct |
| 48 MB against 2,000 MB | 48 < 2,000; 2,000 ÷ 48 = 41.7 | correct; see the note on claim 47 |

## Claims

Line numbers are those of the page file as revised.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Summary: row only when under about 100 KB, small beside your other data, changes with its record | front matter | own inference | Agrees with the short answer and table | |
| 2 | Row only if all three hold; 100 KB is "our line" | l. 25 | own inference | Labelled in place (F15) and in the list | |
| 3 | Shared directory only for software that demands file paths | l. 29 | own inference | Labelled under its section (l. 120) and in the list | |
| 4 | Row and bytes can drift apart | l. 32 | supported | Wiki, minuses of external files: files and database can get out of sync | |
| 5 | Wiki and 2006 study describe the split for files, Dropbox for blocks | l. 66 | supported | Wiki, second method; 2006 study, 3.1. Dropbox on round 1's reading | |
| 6 | The 2006 study warns the application must keep them in step | l. 72 | supported | 2006 study, 3.1: applications face keeping metadata and file data synchronized | |
| 7 | Table: row when under about 100 KB, files total less than other data, change together | l. 82 | own inference | Labelled under the table | |
| 8 | Table: a row costs database size, "files can almost double it" | l. 82 | own inference | In the list; arithmetic holds | |
| 9 | Table: a shared file system costs speed and the care it needs | l. 84 | supported | GitLab NFS page: performance; required features and options | |
| 10 | In a row the file joins the transaction, replicas and backups, nothing more to build | l. 91 | supported | Wiki, pluses overall; the inspection example (replicates and flows to backups by itself) | |
| 11 | "Each byte gets a row's treatment"; every replica and backup then carries it | l. 94, 97 | own inference | In the list as our summary; holds from claims 10 and 12 | |
| 12 | 2006 study: a transactional database logs data too, so a large value usually goes to disk twice | l. 95 | supported | 2006 study, 2.2: logging guarantees correctness "at the cost of writing all data twice" | |
| 13 | Wiki lists longer backups and more database memory as minuses | l. 97 | supported | Wiki, "Minuses overall": higher memory needs for the database; backups can take much longer | |
| 14 | The studies put the per-file line between about 100 KB and 1 MB | l. 100 | supported | SQLite 2011 rule (100 KB); 2006 study abstract (256 KB, 1 MB) | |
| 15 | Files under your other data, so at most double the database | l. 102 | own inference | Labelled "our own rule of thumb" in place and in the list; arithmetic above | |
| 16 | Twelve-Factor: another process will probably serve it; restarts tend to clear local files | l. 109 | supported | VI. Processes, fourth paragraph | |
| 17 | GitLab: NFS can stand in, usually advised against, citing performance | l. 115 | supported | NFS page, opening | |
| 18 | GitLab's page lists the care NFS needs: file locking, a setting against losing data in a failure | l. 117 | supported | "Required features": advisory file locking. "Recommended options": the synchronous option, since the default "could lead to data loss if a failure occurs" | |
| 19 | Shared file system only for programs that need paths: our rule | l. 120 | own inference | Labelled in place | |
| 20 | Heroku: direct upload can be harder to build and limits altering the file | l. 128 | supported | S3 article, "Direct Uploads" | |
| 21 | The application never sees the bytes; the client reports, and the row is written only then | l. 131 | own inference | Labelled "Our answer, not a source's" and in the list; the "Left out" paragraph says no source was found. Holds as an ordering (bytes, then row). The row then rests on the client's word | |
| 22 | With no report the bytes stay with no row, "an outcome" the Rails guide "also notes" | l. 133 | supported with a wording fix | The guide notes a file that uploads but "never attaches to a record". In Rails that file still has a row of its own (the guide finds such files by querying for unattached records); what is missing is the owning record. Similar, not the same | W1 |
| 23 | Orphan and dangling reference; picture 2 now says "a clean-up job" | l. 140, image | own inference | Labelled; picture, alt text and description agree | |
| 24 | Picture 3, its alt text and "in words" | l. 151 | own inference | Picture text, description, alt text and table agree. See the next section | |
| 25 | S3: no all-or-nothing update even across two keys | l. 162 | supported | A plain-words rewording of round 1's claim 29; S3 guide not reopened | |
| 26 | A database backup holds rows and not bytes, so "restoring it brings back no file" | l. 166 | own inference | In the list; holds | |
| 27 | Wiki counts the reverse as a plus of rows: nothing outside for a backup to track | l. 167 | supported | Wiki, pluses overall: no external files to track | |
| 28 | Database and store each have access rules; "you keep both right" | l. 170 | own inference | In the list; holds | |
| 29 | Wiki lists two sets of permissions as a minus of files kept outside | l. 171 | supported | Wiki, minuses of external files: security settings independent of each other | |
| 30 | SQLite 2011: database reads faster below about 100 KB at its best page sizes, "lower at smaller ones" | l. 188 | supported with a wording fix | True, but the table shows the line also falls below 100 KB at the two largest page sizes (ratios about 0.98 at 100 KB) | W2 |
| 31 | No size line found for solid-state disks, backup time or replication | l. 190 | could not verify | A negative, labelled as ours | |
| 32 | 100 KB is the lowest stated rule | l. 192 | supported | The three stated rules are 100 KB, 256 KB and 100 MB | |
| 33 | S3 advises multipart from about 100 MB; a failed part is sent again alone | l. 209 | supported | Multipart overview, opening. Moved, not changed | |
| 34 | Parts of an unfinished upload stay stored and billed till aborted, never an object | l. 211 | supported | Multipart overview, pricing and the note on charges | |
| 35 | Rails documents a sweep of unattached files created over two days ago | l. 215 | supported | Rails guide, "Purging Unattached Uploads" | |
| 36 | Facebook's 2010 paper describes one photo per file on NFS | l. 221 | supported | Haystack, 2.2: each photo "in its own file" on network storage appliances | |
| 37 | With thousands of files in a directory, one read commonly took more than ten disk operations | l. 222 | supported | Haystack, 2.2. Figure, year and condition are carried. See the note below | |
| 38 | Heading: "A shared file system slows down" | l. 219 | supported | Haystack abstract: the old design incurs excessive disk operations; the new one is "higher performing" | |
| 39 | Defence: keep the shared file system for the few files that need paths | l. 225 | own inference | Labelled "Defence, ours" and in the list; consistent with claim 19 | |
| 40 | Tinybird: some gathering runs timed out unnoticed; live objects deleted, then restored | l. 232 | supported | Post, "When cleanup goes wrong" | |
| 41 | Tinybird reports stricter list checks and safer hand-offs | l. 236 | supported | Post, "Lessons learned" | |
| 42 | Most GitLab clean-ups default to a dry run; lost-and-found | l. 237 | supported | Clean-up page | |
| 43 | Facebook's replacement: many photos per large file, index in memory, one disk operation at most | l. 266 | supported | Haystack, abstract and section 1 | |
| 44 | Vogels 2021: earlier, very occasionally, a stale read | l. 277 | supported | Post, opening | |
| 45 | Wiki warns off rows only from 100 MB if speed matters | l. 282 | supported | Wiki, last section | |
| 46 | Self-check 1, now with the shared file system | l. 290 | own inference | Same instruction as the short answer | |
| 47 | Self-check 2: 60 KB forms, 800 staff, 2 GB of other data | l. 298 | own inference | Our scenario, in the list. Sums correct. It sets a yearly 48 MB against a 2,000 MB stock; the answer stays right for about 41 years | |
| 48 | Self-check 3, question reworded | l. 307 | own inference | No change of substance | |
| 49 | Reading picks: three remain, each link resolves | l. 317 | supported | The removed pick left nothing behind | |
| 50 | Ledger rows changed: multipart, wiki, GitLab NFS | ledger | supported | Each use is on the page and in the source | |
| 51 | List of our reasoning: 'the "scratch files only" and "short expiry" defences' | l. 387 | supported with a wording fix | The failure that carried "scratch files only" was cut. The words are no longer on the page | W3 |
| 52 | "Left out": how an application should learn that a direct upload has finished | l. 397 | could not verify | A negative, labelled as ours; consistent with claim 21 | |

## Fixes

Each replacement is no longer than the text it replaces.

- **W3** (claim 51; apply before publishing). In the list of our own
  reasoning, replace
  `it, and the "scratch files only" and "short expiry" defences.`
  with
  `it, and the "short expiry" defence.`
- **W1** (claim 22). Replace
  `the bytes stay with no row, an outcome the guide to Rails, a web framework, also notes.`
  with
  `the bytes stay with no row. The guide to Rails, a web framework, notes a similar case.`
- **W2** (claim 30). Replace `lower at smaller ones` with
  `lower at the others`.

## The four new sourced sentences

1. **Wiki: longer backups and more database memory.** Both are in the wiki's
   list of overall minuses of database storage, next to a general performance
   hit. Supported.
2. **GitLab: the care NFS needs.** File locking is the page's one required
   feature. The setting is the export option that forces synchronous
   behaviour, which the page recommends because the default can lose data in
   a failure. Supported. The page describes; it does not quote.
3. **Rails "also notes" an outcome.** The outcome on the page is bytes with
   no row after a direct upload whose completion is never reported. The guide
   notes, twice, that a direct upload can leave a file never attached to a
   record. That is the same kind of leftover, not the same one: W1.
4. **More than ten disk operations.** The figure, the 2010 paper, the
   one-photo-per-file design and the condition (thousands of files in a
   directory) all match section 2.2. The new failure section claims no more
   than the paper. Two things the paper adds and the page leaves out, neither
   needed: the cause was how the storage appliances handled directory
   metadata, and with hundreds of files per directory a read still took about
   three operations. The page does not present this as an incident, and the
   "Left out" paragraph still says no shared-file-system incident was found.
   The two agree.

## One instruction, said six ways

| Where | Row | Server's disk | Shared file system | Default |
|---|---|---|---|---|
| Short answer | under about 100 KB, total small beside the rest, same transaction | files you can lose | software that demands file paths | object store plus row |
| Table | under about 100 KB, files total less than other data, change together | can afford to lose at next restart | a program you cannot change needs file paths | nothing else applies |
| Picture and alt text | same three, "files total under your other data" | same | same as table | same, with the write order |
| "In words" | small files tied to a record | scratch | software that demands paths | everything else |
| Self-check 1 | same three as the table | if you can lose it | if software demands paths | object store plus row |
| Summary | under about 100 KB, small beside your other data, changes with its record | not stated | not stated | object store plus row |

They give the same instruction. Two differences of detail, neither a
contradiction: the short answer says "small beside the rest" where the table
gives the measure (less than your other data), and "a program you cannot
change" appears only in the table and the picture.

The picture's visible text, its description and its alt text match. The
decision picture has no italic caption; the "In words" line under it serves
and agrees. The crash picture says "a clean-up job" in its text, description
and alt text, which is right now that "sweep" is defined later on the page.

Both changed pictures are our own design. The changes are label text only. No
source opened in this round has a decision tree or a drawing of a crash
between two writes.

## What was cut

- **Chunk rows and the TOAST row.** No mention left. The list of our
  reasoning no longer names the 5,000 chunk rows.
- **What a store promises; the durability row.** No figure left. "Keeping
  data and serving it are separate promises" stands on the Cloudflare account
  and is labelled ours.
- **Cheaper storage classes; two ledger rows.** No mention left, and "Cost is
  a later step" went with them.
- **The sentence about folders; the key-naming row.** No mention left. The
  one remaining "folder" is GitLab's lost-and-found.
- **"The file is gone after a restart."** Its defence is still named in the
  list of our reasoning: W3. That is the only dangling reference found.
- **The wiki reading pick.** Nothing points to it. The wiki stays in the
  ledger, where it is used.
- **Claims resting on a removed row.** None. Every sourced sentence left on
  the page rests on a row that is still in the ledger.
- **Ledger rows listing a use that is gone.** None in the table. Each "used
  for" entry was matched to text still on the page, including the moved
  ones (large values written twice; the multipart advice).

## Wording that follows a source closely

No copied sentence was found in the changed text. The new sourced sentences
paraphrase.

| Where | Page | Source's words (short) | Finding |
|---|---|---|---|
| l. 222 | "commonly took more than ten disk operations" | "common to incur more than 10 disk operations" | A bare figure with its condition; no fix |
| l. 267 | "one disk operation at most" | "at most one disk operation per read" | Six words of bare fact; no fix |
| l. 96 | "usually goes to disk twice" | "writing all data twice" | Paraphrase; no fix |

The four runs round 1 flagged (F10, F11, F12, F14) are reworded and no longer
track their sources.

## Ledger findings

- Access levels of the changed rows match the research log. The wiki is
  `full text read`, and I confirm it: the whole page was read again.
- The GitLab NFS row names the two sections where the locking and
  synchronous-export passages sit. Honest.
- The Rails row names the sections where both passages used sit. Honest.
- The Haystack row is unchanged and still right for both places the paper is
  now used.
- Nothing rests on `model memory` or `secondary summary`. No talk is implied
  to have been watched.
- The GitLab clean-up row still says "Dry run by default" while the page now
  says "most". The row is a short label, not a claim; no fix asked.
- I read no source more fully than the log records.

## Link findings

The twelve outside links opened in this round answered with success and
point to what the page says. The links removed with the cut rows and the cut
reading pick leave no reference behind. Links in unchanged rows were checked
in round 1 and not again.

## Notes that are not fact findings

- Line 169 holds a single space between two list items. It renders as a
  blank line and makes the list loose.
- Line 216 runs two sentences on one long line, and the list item at lines
  380 to 382 breaks after "the". Layout only.

## What I could not check, and why

- Claims 31 and 52 are statements that nothing was found. They cannot be
  proved. Nothing read contradicts them and the page words them as ours.
- Claim 5's Dropbox half and claim 25 rest on round 1's reading. Those
  sources were not reopened because only the page's wording changed.
- Unchanged text, the unchanged picture and the unchanged ledger rows were
  out of scope.
- No chart or diagram in any source was opened.
