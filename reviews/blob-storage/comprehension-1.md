**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/blob-storage.md` (step 25).
Read: the page, and phone screenshots 01 to 16 (light) plus 02 to 05 (dark).
The three pictures were judged from the rendered screenshots; the SVG files
were not opened separately. Nothing else was read. Facts were not checked.

No blocking confusion from the top through "How it fails". Seven slowing
findings, listed below, are worth fixing before publishing.

## Short answer restated

Put the file's bytes in an object store and keep a small database row that
records the key; keep a file inside a row only when each file is under about
100 KB, the total stays small and the file must change together with its
record, and use a server's own disk only for files you can lose. Because the
row and the bytes then live in two systems with no shared transaction, they
can drift apart, so plan a clean-up job from the start.

This matches the page.

## Do the short answer, table, picture and self-check agree?

Yes, with one omission and one soft spot.

- The short answer, the table, the decision picture, the "In words" line and
  self-check answer 1 all give the same default and the same three conditions
  for a row, in matching words (about 100 KB, small in total, must change
  with its record). The server-disk rule is the same everywhere.
- **Omission:** the shared file system is the fourth place in the table, the
  picture and the "In words" line, but it is absent from the short answer and
  from self-check answer 1. Not a contradiction, but a reader who stops at
  the short answer learns three places, and one who reads on finds four.
- **Soft spot:** the short answer says the total must stay small "beside your
  other data". The table, the picture and the self-check drop that
  comparison and say only "small". Self-check 2 calls 48 MB a year small
  without comparing it with anything.
- The write order (bytes first, then row; delete row first, then bytes) is
  the same in the text, the crash picture and the decision picture.
- Self-check 3 agrees with "Rows and bytes disagree" and "The sweep deletes
  live files".

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "the total will stay small beside your other data" | How small is small? There is no number, ratio or test anywhere on the page. I could apply "under about 100 KB" but had to guess at this one. The self-check treats 48 MB a year as small without saying beside what. | slowing |
| 2 | The short answer | "Bytes outside the database can drift from their rows." | "Drift" is not explained until "Order the two writes". I guessed roughly right, but at this point it is a metaphor, not a statement. | minor |
| 3 | In plain words | "The study warns that your application must keep them in step." | "The study" is the 2006 Microsoft Research study, named a paragraph and a picture earlier. On a phone the picture sits between, and I had to scroll back. | minor |
| 4 | When to choose what, table | "What you give up: A small database" | Read first as "what you get is a small database". It also sits beside a condition that says the total stays small, so I wondered how I lose a small database by keeping the total small. | slowing |
| 5 | Small files that belong to a record can stay in rows | "Size is the limit." | Why is size the limit? The page never says plainly what goes wrong when a database holds large files. The pieces are scattered: speed measurements and chunk rows in "Rough numbers", the double write at the end of "What it costs", a full disk in "How it fails". "Before you read" reminds me about pages and about writes reaching every replica, but the body never uses either to explain the cost. The central trade-off of the page is asserted here, not explained. | slowing |
| 6 | A shared file system is for software that insists on paths | "not typically recommended, for performance reasons"; table: "Speed, and effort to run it" | Why is it slower, and what is the effort? Both are asserted. (The reason turns up in "Going deeper", which I am told I may skip.) Also not said: why such a program cannot simply use the server's own disk; I had to work out that the file must survive restarts and be seen by several servers. | slowing |
| 7 | Let the bytes skip your application | "the client sends the bytes straight to the store" | With a direct upload, who writes the row, and how does my application learn the upload finished? The next section tells me to store the bytes first and write the row second, but here my application never sees the bytes arrive. I guessed the client reports back. This is the join between two pieces of advice and it is left to me. | slowing |
| 8 | Let the bytes skip your application | "a web address carrying a signature that permits one action on one object for a limited time" | Who checks the signature, and against what? Enough to use the idea, but the mechanism is asserted. Also unclear here whether downloads use signed addresses too; "A signed address leaks" later implies they do. | minor |
| 9 | Order the two writes (crash picture) | "A sweep removes it later." | "Sweep" is used in the picture three sections before it is defined in "How it fails". Guessable from "clean-up" in the short answer. | minor |
| 10 | Order the two writes | whole section | Covers store and delete. What about replacing a file? The page said a write replaces the whole object; if I overwrite under the same key, which order applies, or should I always use a new key? Not said. | minor |
| 11 | What it costs | "The wiki counts it for in-database storage that a backup has nothing external to track." | Had to read this three times. It states a benefit of the other option, in a list of costs of this one, in a tangled sentence. The next sentence is the actual cost and is clear. | slowing |
| 12 | What it costs | "Two sets of permissions. The wiki lists this for files kept outside the database." | Tells me who said it, not what it means or why it costs me anything. I guessed: database access rules and store access rules must both be kept right. | slowing |
| 13 | What it costs | "no atomic update even across two keys" | "Atomic" is not on this page; "Before you read" says "all-or-nothing". I guessed they are the same. | minor |
| 14 | What it costs | "a database that guarantees transactions logs the data too" | "Logs" relies on an earlier step that "Before you read" does not list. | minor |
| 15 | Rough numbers | "5,000 chunk rows" | A number with no consequence. So what? Is 5,000 chunk rows slow, or wasteful, or neither? I could not tell what I was meant to conclude. | slowing |
| 16 | Rough numbers | "S3's standard class"; "99.99% availability" | "Class" is not explained until "Going deeper" (and only loosely there). "Availability" is not defined here, though "durability" is. | minor |
| 17 | Rows and bytes disagree | "a sweep, a regular job that deletes stored files no row points to" | How does it find them? I assume it lists the bucket and compares with the rows, but the page does not say until the Tinybird story hints at it. | minor |
| 18 | The sweep deletes live files | "an analogous case: a database engine's own storage layer, not application uploads" | I was not sure what system this was or why it is here until the end of the paragraph. The honesty is welcome, but the sentence makes me stop. | minor |
| 19 | The sweep deletes live files | "move suspects to a lost-and-found folder" | The page said earlier there are no real folders in an object store. Small jolt. | minor |
| 20 | The store cannot be reached | "decide what each page shows without the file" | Covers showing. Says nothing about what to do with an upload that arrives while the store is down. | minor |

No finding in the list is blocking.

## Terms used before they were explained, or never explained

- **sweep**: used in the crash picture; defined later in "How it fails".
- **atomic**: never explained on this page ("Before you read" says
  all-or-nothing).
- **logs** (the database's log): not explained, not listed in "Before you
  read".
- **class / standard class** (storage class): never explained.
- **availability**: not defined here; durability is.
- **dry run**: not explained (most engineers know it).
- **gateway**: not explained (guessable).
- **content type**: not explained (most engineers know it).
- **base64**: appears only in a link title; fine.
- Going deeper only: **block** (Dropbox), **region**, **stale read**.

Well handled: object store, key, object, bucket, blob, shared file system,
NFS, signed address, multipart upload, orphan, dangling reference, bearer
token and erasure coding are each defined where they first matter.

## Self-check answers

1. **Mine:** in an object store with a row holding the key; in a row only if
   under about 100 KB each, small in total and it must change with its
   record; on the server's disk only if I can lose it. **Matches.**
2. **Mine:** in a database row: 60 KB is under 100 KB, 800 a year is tiny,
   and form and flag must never disagree, which is the transaction
   condition. **Matches.** (I could only say "tiny" by instinct; see
   finding 1.)
3. **Mine:** orphans, from abandoned uploads: unfinished multipart parts that
   stay billed, and uploaded bytes whose row was never written. Add the
   bucket rule that aborts unfinished multipart uploads, and a sweep that
   skips recent files, starts as a dry run and stops if its list of live
   files is incomplete. **Matches.**

## Pictures

1. **Row points to object** (slice 02): the application sends a small row to
   the database and the bytes to the object store; a red arrow from the
   `photo_key` field to the object is the only link. Readable at phone width
   in light and dark; the monospace fields are legible. Minor: the text says
   the row holds "the key, the size, the type and the parcel" and the
   decision picture says "key, size and type", but this picture's row has no
   type field.
2. **Crash between two writes** (slices 04 to 05): two orderings, each
   stopped by a crash at step 2; bytes-first leaves a harmless orphan,
   row-first leaves a dangling reference the user sees as a broken photo.
   Clear and readable in both themes; green solid against red dashed carries
   the point without relying on colour alone. It shows storing only, not
   deleting, which the text covers. It uses "sweep" before the page defines
   it.
3. **Three questions** (slice 05): a top-to-bottom flow of three yes/no
   questions ending in the default. Readable in both themes, text large
   enough, and it agrees with the table and short answer. This is the best
   thing on the page.

The table (slice 03) fits the phone width in three columns without
horizontal scrolling, light and dark. No picture is blank or cut off.

## Where I would have stopped

After the "In words" line under the decision picture. By then I had a
complete rule for where a file goes and the order of the two writes, and it
was consistent. What I would have lacked: how to do the clean-up that the
short answer tells me to plan from the first day. The sweep, its age limit
and the danger of it deleting live files are all in "How it fails". A
stopping reader has been told to plan something the page has not yet
described.

## Layers

I could follow everything down to and including "How it fails". "What it
costs" is the weakest stretch: several bullets cite who said a thing in
place of saying what it means. "Going deeper" was followable almost
throughout; I lost the thread slightly at "A store is an index plus bytes"
("block", "servers under the index") and could not see what "Old advice
about stale reads" wanted me to do.

## The three changes that would help most

1. Say plainly, in one place, why large files hurt a database (finding 5),
   and give "small in total" something to measure against (finding 1). At
   present the main trade-off is asserted and the second of three conditions
   cannot be applied.
2. Join the direct upload to the write order (finding 7): with a signed
   address, say who writes the row and when, so "bytes first, then the row"
   still makes sense.
3. Repair the "What it costs" bullets on backups and permissions (findings
   11 and 12), and say what the 5,000 chunk rows imply (finding 15), so each
   states the cost itself and not only its source.

Also worth a line: name the shared file system in the short answer or accept
that it is deliberately left to the table, and define "sweep" where the
crash picture first uses it.
