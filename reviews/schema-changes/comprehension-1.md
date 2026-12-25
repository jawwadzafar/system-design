**Verdict: PASS**

Comprehension review, round 1. Page: `content/decisions/schema-changes.md` (step 26).
Read: the page, its three SVGs, and the phone screenshots `01` to `16` (light), plus the dark versions of `02`, `03`, `05` and `07`.
No blocking confusion from the top through "How it fails". Eight slowing confusions, listed below.

## Short answer restated

Change a live schema in small steps that the code already running can live with. If running code would break, add the new shape next to the old, move the code over across several deploys and drop the old shape last. If it would not break, run one statement when only the table's description changes, or a background form when every row is read or rewritten. Always set a short lock timeout and retry.

This matches the page.

## Do the short answer, table, picture and self-check agree?

Yes on the instruction, with two loose joints.

- **Short answer, "In words", the decision picture and self-check 1** say the same thing in the same order: break means six steps; otherwise one statement or a background form; always a lock timeout and retries.
- **Self-check 2** matches the PostgreSQL bullet under "work in the background" exactly.
- **Self-check 3** matches the six-step section (step 6 destroys data; drop late).
- **Loose joint 1: a type change.** The table files "Change a column's type" under question 2 (rewrite or copy). The PostgreSQL bullet then says "For a new type, copy in batches: steps 1 to 6", which is the question-1 answer. The picture bridges it with "or copy rows in batches" inside the background box. So a type change ends at the six steps whichever branch you take, but the page never says that the two branches meet there.
- **Loose joint 2: a column made required.** Question 1 calls "a column made required" destructive, which is the six-step branch. The table and self-check 2 handle it on the background branch. Self-check 2 covers itself with "All running code sets it", but the body never states that condition.

## Confusions

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "A change to the table's description alone" | "Description" is not explained until "In plain words" ("the table's stored description"), and then only by contrast with touching rows. I guessed "metadata". | minor |
| 2 | In plain words | "columns, indexes or rules" | "Rules" is the page's word for constraints, and it is never said which rules (required, foreign key, check). It matters later, at "Add a rule as `NOT VALID`". | minor |
| 3 | Sort the change, question 1 | "A rename, a split table or a column made required is, in their word, destructive." | Why does making a column required break running code? Presumably old code that leaves it empty. Not said. Then the table and self-check 2 treat the same change as a question-2 case. I had to work out that it depends on whether running code already sets the value. | slowing |
| 4 | Table | "In place, writes allowed"; "In place, but rebuilds the table"; "Can be instant, with limits" | "In place" and "instant" are never defined. The heading asks "must the database read or rewrite every row?" and the MySQL column answers in different words. For "In place, but rebuilds the table" I cannot tell whether writes are blocked, or which branch of the picture I am on. | slowing |
| 5 | Table and "work in the background" | "Change a column's type ... Usually rewrites" and "For a new type, copy in batches: steps 1 to 6." | Is a type change a question-1 case or a question-2 case? On MySQL the answer is a shadow-table tool, on PostgreSQL the six steps. Could I use the six steps on MySQL as well? I had to re-read both sections and the picture. | slowing |
| 6 | Expand, migrate, contract | "batch it, throttle it, and keep it outside the transaction that changed the schema" | Three rules with no reason. "Throttle" is not defined. I guess the reasons are locks held for the whole transaction, and replicas falling behind, which "Before you read" lists but the main text never uses. | slowing |
| 7 | Expand, migrate, contract | "each step up to 4 is undone by redeploying the previous code ... After step 5 it goes stale. Step 6 destroys data." | Step 5 is left hanging. Can I still go back after it? I think I can redeploy step-4 code, but rows written since then have no `weight_kg`, so anything older is unsafe. The "learned" list says I should be able to say which steps can be undone, and for step 5 I am guessing. | slowing |
| 8 | Work in the background, PostgreSQL | "Add a rule as `NOT VALID` ... Once a validated check proves no value is missing, `SET NOT NULL` skips its scan." | It does not say the rule you add is a check that the column is not empty. I only confirmed that from the self-check answer ("add a not-null check"). | slowing |
| 9 | Work in the background, MySQL | "copies rows in small chunks while applying new changes" | How does the tool learn of new changes while it copies? Asserted. | minor |
| 10 | Always: a short lock timeout | "a short limit", "Retry after a pause." | How short, how long a pause, how many tries? "Rough numbers" answers honestly (50 ms to 10 s, nobody measured), so I got there, but at this point I could not act. | minor |
| 11 | What it costs | "tables with triggers or foreign keys (rules that a row points at an existing row)" | Foreign keys are glossed; triggers are not until "Going deeper". | minor |
| 12 | How it fails, GoCardless | "GoCardless's account is undated; its page shows a last edit in June 2024, and its footnotes discuss PostgreSQL 9.4." | The story opens with provenance before I know what happened. I had to read on and come back. | minor |
| 13 | How it fails, GoCardless | "GoCardless says the statement took the strongest lock. The PostgreSQL 19 manual gives a weaker one, which blocks writes to both tables but not plain reads." | The paragraph ends on a disagreement and leaves it open. Would this incident still happen today? Would reads still queue? I do not know what to take away. | slowing |
| 14 | How it fails, Pulumi | "did not meet the conditions for running in place"; "requires each change to name its method and lock level, so the statement fails where it would have fallen back to a copy" | "In place" is undefined again. I do not know how one "names a method" in a statement, or on which database this works, so I could not act on the defence. | slowing |
| 15 | How it fails, old code | "tell the code to ignore it, drop it, then remove the ignore rule" | Why must code be told to ignore a column it no longer uses? I suspect frameworks that list every column, but the page does not say. It is also unclear how this fits with steps 5 and 6. | slowing |
| 16 | How it fails, Autumn | "After the second, the main query stopped using its indexes"; "its attempts ended in deadlocks" | Why would the indexes stop being used after two of four tables? Asserted. "Deadlocks" is not taught here or listed in "Before you read". The point of the heading still came through. | minor |
| 17 | Going deeper | "A new element is first delete-only, then write-only" | I do not know what a delete-only column is. The last sentence (the four ordering rules) rescued the paragraph. | minor (Going deeper) |
| 18 | Going deeper | "a large share of its read replicas deadlocked internally and crashed" | No mechanism given. Fine as a warning only. | minor (Going deeper) |

## Terms used before explained, or never explained

- "description" of a table (short answer; half-explained later)
- "rules" for constraints (never pinned down)
- "in place", "instant" (table, Pulumi; never explained)
- "throttle" (never explained)
- "split table" (never explained)
- "triggers" (used in "What it costs", explained in "Going deeper")
- "deadlock" (not explained, not in "Before you read")
- "connection pool" (not explained, not in "Before you read"; I happen to know it)
- "index" (not in "Before you read"; I know it as a user)
- "InnoDB engine" (table header; never explained, harmless)
- "delete-only", "write-only" (Going deeper)

## Self-check answers

1. **Mine:** If running code would break, add the new shape, move the code over in several deploys, drop the old shape last. If not, one statement for a description-only change, a background form if every row is touched. Short lock timeout and retries on every statement. **Matched.**
2. **Mine:** Do not run it directly. Nothing would break in the code, but the statement scans 300 million rows while holding its lock. Add a check as `NOT VALID`, `VALIDATE` it separately, then `SET NOT NULL`, which skips the scan. Lock timeout and retries on each. **Matched.** I guessed that the check is a not-null check (confusion 8).
3. **Mine:** Last week's code still reads `weight_kg`. The column is gone and a drop cannot be undone, so the rollback fails. The drop came too soon; keep the column until no code you might roll back to needs it. **Matched.**

## Pictures

- **Two versions, one table.** Old code points at `weight_kg`, new code at `weight_g`, one row with 2 and 2000. Clear at phone width, light and dark. The best picture on the page.
- **The decision picture.** Two questions, three blue outcome boxes, one orange "always" box. Readable in light and dark. It spans two screens on the phone, so the "yes → Expand, migrate, contract" box is off-screen by the time I reach the lock-timeout box, but each part stands alone. The "In words" paragraph below repeats it accurately.
- **Lock queue.** Report running, schema statement waiting, every later request waiting, with a green tick line for the defence. Clear in light and dark. The red cross beside "waiting" in box 3 is small but legible.
- No picture is blank or cut off. The table fits the phone width without sideways scrolling in the screenshots.

## Where I would stop

After "The decision in one picture" and its "In words" paragraph. By then I had the whole decision and it was complete and consistent as far as I can tell. On a second sitting I would read "How it fails" for the first failure and its picture, which is where the lock-timeout rule finally made sense.

## Layers

I could follow everything down to and including "How it fails". The first failure (the lock queue) is well explained. The other three are incident summaries whose mechanisms are partly asserted (confusions 14 to 16). "Going deeper" lost me at "delete-only, then write-only"; the rest of it was readable.

## The three changes that would help most

1. Say where a type change and a column made required belong: state that the two branches meet (a rewrite you cannot do in the background becomes the six steps) and that "required" breaks code only when some running code leaves the value empty (confusions 3 and 5).
2. Define "in place" and "instant" once, and make the MySQL column of the table answer the same question as its heading, including whether writes are blocked for the `NOT NULL` row (confusions 4 and 14).
3. Give the reasons that are missing from the six steps: why the backfill is batched, throttled and outside the schema transaction, and what can and cannot be undone after step 5 (confusions 6 and 7).
