**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/denormalise.md` (step 22).
Read: the page, and phone screenshots 01 to 15 (light) plus 02, 03, 05 and 07
(dark). The three pictures were judged from the screenshots; the SVG files
themselves were not opened. No blocking confusion from the top through "How it
fails". Eleven slowing findings, listed below.

## Short answer restated

Keep each fact in one place and let the database join at read time, until one
specific read that you have measured is still too slow after an index and a
better query. Then store one copied or precomputed value, update it in the
same transaction as the original write, and keep a job that can rebuild it.
(The exceptions: a database with no joins, and a copy that is meant to be a
snapshot of a past moment.)

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "The verdict flips when your database cannot combine rows" | The snapshot half of this sentence gets its own section ("A copy that is the truth"). The no-joins half is not picked up again until "Going deeper" (Cassandra). In the main layers I never learn what to do when the database has no joins; the "Embedded record" table row is the nearest thing and does not say so. | slowing |
| 2 | Then: which form | "In a document database, child records kept inside their parent" | "Document database", "child" and "parent" are not in "Before you read" (only "join" is credited to the previous step). I guessed from the previous step's title. | minor |
| 3 | Then: which form | "Materialised view ... or your database updates it for you" | "Updates it for you" how and when? The next section only describes a scheduled refresh that redoes the whole query. I could not tell when a materialised view beats a plain extra column, other than "the result may be hours old". | slowing |
| 4 | Then: who keeps the copy current | "From freshest to oldest: In the same transaction as the write ... By a trigger" | The list is ordered by freshness and the trigger is second, so I assumed a trigger is less fresh than the same transaction. The page never says whether a trigger runs inside the writing transaction. If it does, the two bullets are equally fresh and differ only in who writes the code, and the ordering misleads. | slowing |
| 5 | Then: who keeps the copy current | "By a scheduled refresh" versus "By a background job. The write only notes that something changed, and a job recomputes later." | I could not tell these two apart in practice. Where does the write "note" the change? Why is a job older than a nightly refresh (it is listed last, so "oldest")? A job could run seconds later. | slowing |
| 6 | Then: who keeps the copy current | "because nothing yet enforced a limit from the figure" | Read three times. I think it means: no feature blocked a group for exceeding a storage quota based on this total, so a stale total harmed nobody. The sentence does not say that. Also "each group" and "projects" are GitLab words the page does not gloss. | slowing |
| 7 | Then: who keeps the copy current / short answer / picture | "Update the copy in the same transaction as the write" (short answer) versus "Prefer a method the database runs over one your code must remember." | These pull in different directions for a reader who must act. The short answer and the picture say same transaction (my code). The closing advice says prefer what the database runs (a trigger? a materialised view?). The picture has no trigger box at all. I do not know which is the default recommendation. | slowing |
| 8 | What it costs | "Oracle's says its update-on-commit mode may not suit" | "Update-on-commit mode" is not explained. I guessed: the view is refreshed when the writing transaction commits. | minor |
| 9 | What it costs | "A count on a parent row turns many separate inserts into updates of that one row." | Why this makes writers queue is asserted, not explained. One sentence is missing: two transactions cannot update the same row at once, so the second waits. I guessed it from experience of locks. | slowing |
| 10 | Rough numbers | "replayed the page mix", "before 16 processor cores were saturated", "storage held in memory, and no forced write to disk" | I got the headline (50 times) but the conditions are a list of benchmark phrases with no hint of which way each one biases the result. "A benchmark by the authors of a competing system": competing with what? I worked out MariaDB. | slowing |
| 11 | Rough numbers | "Storing the results of all the site's queries took 789 MB" | The previous paragraph was about one stored count per story in MariaDB. This one silently switches to storing every query result, presumably in the research database. I could not tell whether 5.8 times is what a count column costs me (surely not) or something else. "which the authors say understates the tables" needed a re-read to see which way it moves the ratio. | slowing |
| 12 | Rough numbers | "searching every join order", "planning can be slow" | The idea that the database plans a query by trying orders of joining is used, not taught, and is not in "Before you read". I could follow the conclusion ("a cost of many tables, not of one join") without it. | minor |
| 13 | How it fails: the second write fails | "Defence: put both writes in one transaction. Keep a rebuild task anyway" | Why anyway? If the transaction makes the two writes all-or-nothing, what is left to drift? The answer to self-check 3 hints at it ("or was skipped"), and "More code that must be right" hints at a code path that forgets the copy, but this section does not say what a transaction fails to cover. | slowing |
| 14 | How it fails: the second write fails | "Changes arriving during a recount are ignored, so a run can itself be wrong, and running it again eventually corrects it." | "Ignored" by what? I think it means the recount does not see messages that arrive while it is counting. Got there on the second read. | minor |
| 15 | How it fails: two writers race | "With the copy in a second store ... One store applies their writes in one order and the other store in the opposite order." | Too abstract to picture. What is a "second store" here (a cache, a search index)? No values are given, so I had to invent my own example (A sets x=1, B sets x=2; the database ends at 2, the other store at 1) to believe it. Every other failure on the page has a concrete case; this one does not. | slowing |
| 16 | How it fails: a refresh blocks readers | "needs a unique index on the view" | "Unique index" not explained. Minor: I know it from work. | minor |
| 17 | How it fails: the copy was never complete; an embedded list keeps growing | (no "Defence" line) | The first three failures end with a "Defence". The backfill one has none: do I backfill before switching reads over? The page stops at the warning. | minor |

Nothing above stopped me or left me with a wrong idea of the main point.

### Going deeper (does not affect the verdict)

- "Views fed from a log": "an ordered log" is used as a known thing. Probably
  taught in an earlier step, but it is not in "Before you read". I followed
  the paragraph anyway.
- "It adds that needing to denormalise a relational database makes one
  question that choice." I parsed "makes one question" wrongly twice ("one
  question" as a noun phrase). It means "is a reason to doubt the choice of a
  relational database".
- "raised throughput": "throughput" is not glossed on this page.
- "Is drift overstated?" states both sides and does not say which the page
  believes, although the main text plainly treats drift as expected.

## Terms used before explained, or never explained

- document database; child / parent record (which-form table)
- update-on-commit mode
- contention / "contending" (What it costs)
- saturated cores; page mix; "forced write to disk" (Rough numbers)
- join order; planning (Rough numbers)
- "second store" (How it fails)
- unique index
- mebibyte (guessable)
- ordered log; throughput (Going deeper)
- "group", "projects" in the GitLab paragraph

Taught well on the page: normalised, denormalising, derived value, trigger,
materialised view, drifted, backfill.

## Check yourself

1. Mine: when one specific read, measured, is still too slow after an index
   and a query rewrite, and the value is read much more often than it is
   written. **Matches.**
2. Mine: store the average (better: a running sum and a count) on the product
   row; update them in the same transaction that inserts a review, or by a
   job if a slightly stale rating is fine and say how stale; keep a recompute
   task. **Matches.**
3. Mine: the stored unread count drifted from the messages, because the
   second write failed or some code path changed a message without touching
   the count. Recount from the messages, put the two writes in one
   transaction, run the recount on a schedule. **Matches.**

## Pictures

- **One fact or a copy** (slice 02): two tables joined by a blue line on top;
  below, `parcels` with an outlined `last place` column and an arrow from the
  newest scan row labelled "each scan also writes the copy". Clear and fully
  readable at phone width, light and dark. The blue join bracket on top links
  the parcel row to both scan rows; it took a second to read it as "join",
  not "pick the newest". Minor.
- **Three questions** (slice 05): a flowchart, two "no" exits to "Keep one
  copy", third question splitting into "Same transaction" and "Refresh
  later", with "Either way, keep a way to rebuild the copy". Readable in both
  themes. It has no place for a trigger (see confusion 7). The sentence "In
  words:" after it is a good fallback.
- **Second write fails** (slice 07): step 1 succeeds, step 2 in a dashed red
  box fails, and the two tables below show "Leeds depot" against "delivered".
  The clearest picture on the page. Readable in both themes.
- **Which-form table** (slice 03): three columns fit at phone width; the
  first column is tight ("Materialised view" nearly touches the next column)
  but nothing is cut off or needs sideways scrolling.

No picture is blank or unreadable.

One note on the screenshots: slice 05 reads "suffered contention between
writers" where the page file reads "had writers contending for the same
rows". The shots are one edit behind the file; nothing else differed.

## Where I would have stopped

After "The decision in one picture". By then I had the rule, the forms, the
four ways to keep a copy current and the snapshot exception, which is
complete enough to act on and consistent with the rest. On a second sitting I
would read "How it fails" as far as the first defence and skim the rest.
"Rough numbers" is where attention dropped: the benchmark conditions are
dense and the storage paragraph is hard to place.

## Layers

I could follow everything down to and including "How it fails", with the
slow spots listed. "Going deeper" lost me only at the sentence about
questioning the relational choice; the rest was readable.

## The three changes that would help most

1. Settle the keep-current advice: say whether a trigger runs inside the
   writing transaction, say what really separates a scheduled refresh from a
   background job, and make "same transaction" versus "prefer a method the
   database runs" one recommendation, not two (confusions 4, 5, 7).
2. Give the race failure a concrete case with values and name what the
   "second store" is, and say in the first failure what a transaction does
   not protect against, so "keep a rebuild task anyway" has a reason
   (confusions 13, 15).
3. In "Rough numbers", say which system the 789 MB belongs to and that it is
   every query result, not one count column; and rewrite the GitLab clause
   "nothing yet enforced a limit from the figure" in plain words (confusions
   6, 10, 11).
