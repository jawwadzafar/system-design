**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/queue-or-log.md` (step 39).
Read: the page, its two SVGs, and phone screenshots 01 to 15 (light), plus dark
02, 03, 05 and 06. Nothing else.

No blocking confusion from the top through "How it fails". Eleven slowing
findings, most of them around the sign for leaving the jobs table.

## Short answer restated

Work whose result the caller needs is not queued; work for one handler starts
as a row in a jobs table in the database I already run, and moves to a queue
broker only when claiming a job at peak takes ten times as long as in a quiet
hour and no long transaction explains it. Events that several readers need, or
that must be re-read, go to a log, and a reader that must retry or set aside
single messages turns each event into a job.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "with long transactions ruled out" | Opaque on first read. What it means comes four screens later ("The sign"), and why it matters only in "How it fails". I carried the phrase as a blank through summary, short answer, table and picture. | slowing |
| 2 | In plain words | "a task's sender names the handler, and a published message's sender does not know who receives it" | Two new words (task, published message) for what the page has just named job and event. I had to map them myself. | minor |
| 3 | First picture | "3. A log: a separate system that keeps" | The heading stops mid-sentence. In the screenshot it reads as cut off; I looked for the rest. The words below it are a caption, not its continuation. | slowing |
| 4 | A job starts in a jobs table | "Suppose the tracker's database is PostgreSQL" | All SQL is PostgreSQL. The page later says HEY's table ran on MySQL, but never says whether the claim works there. | minor |
| 5 | A job starts in a jobs table | "A sends the email, then runs `DELETE`" | Only success and a crash are covered. If the handler fails without crashing (the mail server refuses), what does the worker do: set the row back to waiting, leave it for the sweep, mark it failed? I could not write the worker from the page. | slowing |
| 6 | A job starts in a jobs table | "So set the limit well above your longest job" | Which limit? The page has two numbers: five attempts and five minutes. I guessed the five minutes. | slowing |
| 7 | A job starts in a jobs table | "Five minutes after A's claim, job 1 is waiting again" | The sweep runs every minute, so it is five to six minutes. | minor |
| 8 | The sign | "Note the usual time in a quiet hour" / "a claim at peak takes ten times" | "Usual" is not defined (median? average?). At peak: one slow claim, the usual claim, for how long? I could measure, but I would be inventing the rule's edges. | slowing |
| 9 | The sign | "Set a timeout so that no transaction on that database stays open longer than 30 seconds" | Every other instruction comes with exact SQL; this one names no setting. I cannot do it from the page. It also does not say what happens to legitimate long work (a report, a migration) on that database. | slowing |
| 10 | The sign | "Then move the jobs to a queue broker." | Asserted, not explained. Why would claims slow at peak when no long transaction is open, and why does a broker cure it? At this point the page has not said what makes a claim slow at all. | slowing |
| 11 | Events several readers need go to a log | whole rule | An event that only one reader needs and nobody re-reads has no row in the table and no branch in the picture. "What is the message?" offers a job, events for several readers, or both. I do not know where this one goes. | slowing |
| 12 | Both needs | "the tracker writes each scan event once, to the log" | "Scan event" is new; until now the event was "parcel 81 delivered". Bigger: the log is a separate system, so this write no longer commits with the parcel update. The page says a broker needs the outbox for this reason, but says nothing for the log. Is the outbox needed here too? | slowing |
| 13 | Both needs | "inserts a job for each 'delivered' event" | If the reader crashes and re-reads an event, it inserts the job twice. Not mentioned. | minor |
| 14 | What it costs | "Every finished job is a deleted row to clean up" | I had just read that the worker runs DELETE, so I thought the clean-up was done. The explanation (vacuum) is two sections later. | minor |
| 15 | What it costs | "the outbox from step 34" | Not glossed and not in "Before you read". | minor |
| 16 | Rough numbers | "Rate is not what breaks it" and "Our 'ten times' borrows that ratio" | Two tensions with the sign. (a) The sign compares peak with quiet hour, which is a rate signal, yet this heading says rate is not the problem. (b) Leach's tenfold rise was caused by a long transaction, and the sign applies only when long transactions are ruled out. So the ratio comes from the very case the sign excludes. I re-read both sections and still cannot say what a tenfold slowdown without a long transaction is evidence of. | slowing |
| 17 | How it fails, jobs table | "the queue passed 10,000 jobs" | I took it as "10,000 jobs were waiting", but "passed" could mean "processed". | minor |
| 18 | How it fails, jobs table | "The queue stayed near empty ... but deleted rows still piled up steadily" | Left me unsure whether the fault still matters on a current PostgreSQL. | minor |
| 19 | How it fails, jobs table | "no other team's queries on that database" | Sits oddly beside "a jobs table in the database you have", whose point is sharing the database. I assume "your own application only". | minor |
| 20 | How it fails, log | "set the message aside in a second topic" | "Topic" is never defined and is not in "Before you read". | slowing |
| 21 | Check yourself, Q2 | "the new feature must read old ones" | The page says a log keeps events only for its retention period and that the default is seven days. A feature built next year cannot read this year's events unless retention is set to over a year. The answer does not say so, and I could walk away believing a log keeps everything. | slowing |

Going deeper lost me at "share groups" (I got the gist: a log acting like a
queue), "Several partitions had no leader", and "order within a key". None is
explained. That is allowed there, and I report it only.

## Terms used before explained, or never explained

- "long transactions ruled out": used in summary and short answer, defined in "The sign".
- "task", "published message": never tied to job and event.
- "scan event": never introduced.
- "outbox": pointer to step 34 only.
- "topic": never explained.
- "cluster size": never explained (What it costs).
- "inner query": assumed; fine for me.
- Going deeper only: "share groups", "leader", "order within a key", "replay".

## Check yourself

1. Mine: needs the result, no queue; a job, jobs table; claim ten times slower
   at peak with long transactions ruled out, broker; events for several readers
   or to re-read, log; both, log then jobs. **Matched.**
2. Mine: "visit booked" events go once to a log, since billing, reports and the
   future feature all read them; the reminder sender reads the log and inserts
   a job per event, so one bad number does not stop the rest. **Matched**, with
   the retention doubt in finding 21.
3. Mine: no. Thirty times is over the mark, but a two-hour query is open, so
   long transactions are not ruled out. Kill it, set the timeout, measure
   again. **Matched.**

## Do all the statements of the rule agree?

Yes. The summary, the short answer, the "What you have / Do" table, the
decision picture and answer 1 use the same five lines in the same order with
the same wording. Answers 2 and 3 apply the both-needs line and the
long-transaction exclusion consistently with them.

The same edge cases are missing from all of them (so they agree, but all share
the gap): an event with a single reader and no re-reading (finding 11), and
what "usual" and "at peak" mean precisely (finding 8).

## Can every instruction be acted on from the page alone?

- Insert, table, claim, delete, sweep: yes. I could type them in. The
  walk-throughs (first row, two workers, crash) made the claim clear, and the
  attempt counts agree with the sweep.
- Gaps: the handler-failed-without-crash path (5), "the limit" (6), "alarm on
  it" has no query (obvious enough: count rows in `failed`).
- The sign: partly. Timing the claim is clear. The 30-second timeout is not
  actionable, since no setting is named (9). "Usual" and "at peak" are loose
  (8). The page does not say how to see whether a long transaction is open
  right now; question 3 hands me that fact.
- "Move the jobs to a queue broker": no how, beyond "you need the outbox".
  Acceptable for a decision page, but noted.

## Pictures and tables

- **Three places for waiting work** (light and dark): readable at phone width,
  nothing blank or clipped. I read it as: table inside my database with
  workers pulling rows; broker as a separate box between tracker and workers;
  log as a separate box with three readers. Heading 3 is cut short (finding 3).
  Panel 1 shows no tracker writing to the table, unlike panels 2 and 3; minor.
- **The decision in one picture** (light and dark): readable, text large
  enough, branches clear. It says exactly what the table says.
- **"What you have / Do" table**: renders as a real two-column table in light
  and dark, no sideways scroll, no cut-off text.
- **Sources table**: on the phone it renders as stacked blocks (source line,
  then "Access:", then "Used for:"), separated by rules, not as a grid. It is
  readable and nothing is lost. If a grid is expected, it is not one.
- Code blocks: all fit the phone width without scrolling.

## Where I would stop

After "The decision in one picture". By then I had the whole rule and the SQL,
and as far as I can tell it is complete and true, except that I would not know
why a long transaction matters. That is in "How it fails", which I would have
skipped, and the short answer leans on it.

## Layers

I could follow everything through "How it fails". The fail section is the
clearest part of the page: the vacuum paragraph finally explains the sign.
"Going deeper" lost me in the places listed above.

## The three changes that would help most

1. Make the sign usable and explained where it is stated: name the timeout
   setting, say what "usual" and "at peak" mean, say in one sentence why a long
   transaction slows claims (now only in "How it fails"), and resolve the
   tension with "Rate is not what breaks it" and with a ratio borrowed from a
   long-transaction fault (findings 1, 8, 9, 10, 16).
2. Close the gaps in the worked job: what a worker does when the handler fails
   without crashing, and which "limit" to set above the longest job (5, 6).
3. Fix the log edges: the truncated heading in the first picture, the event
   with one reader, whether writing to the log needs the outbox, "topic", and
   retention in answer 2 (3, 11, 12, 20, 21).
