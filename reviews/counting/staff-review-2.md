**Verdict: FAIL**

# Staff review 2: counting (step 64), confirming fixes

Read: the revised page, `code-run-1.md`, `decision.svg` (text and geometry; not
rendered, no renderer here), the batching section of `hot-keys.md`. One query
run on a PostgreSQL 16 container started for this review, since stopped.

## Errors from review 1

- **E1, repair on batched or split totals: fixed.** The repair is now limited to
  one existing total row per video, changed in the same transaction as its
  event, and both failures are named.
- **E2, event time lost: fixed.** The statement stores `happened_at` and
  `arrived_at`, and the text says to send `happened_at` unchanged. Run A in
  `code-run-1.md` shows it.
- **E3, bill run not repeatable: fixed.** The page says to wait longer than the
  longest writing transaction. Run E shows the fault without the wait and none
  with it.

## New error

### E4. The batched path counts an id sent twice

New paragraph: "Keep the views in a queue, and save the total with the queue
position it covers, in one transaction." The position skips a view the queue
delivers again. It does not skip the same id **sent** twice, which sits at two
positions. It also stores no event, against the page's first rule.

Scenario: the viewer's send times out and it sends id `a` again; the queue holds
`a`, `b`, `a`. Run: saving total and position gives 3. Inserting the events and
adding only the new ones gives 2. This is the retry the page promises to stop.
My G1 suggestion in review 1 was incomplete on this.

Smallest fix, one added sentence: "In that transaction, also store the batch's
events as above and add only the number newly inserted: the position skips a
redelivery, not an id sent twice."

The statement form that was run, if wanted:

```sql
WITH new AS (INSERT INTO views ... ON CONFLICT (event_id) DO NOTHING
             RETURNING video)
INSERT INTO totals AS t SELECT video, count(*) FROM new GROUP BY video
ON CONFLICT (video) DO UPDATE SET n = t.n + excluded.n;
```

## Gaps from review 1

G2, G3, G4 and G5 are addressed. G1 is addressed except for E4. The picture's
boxes and arrows still line up after the height change, and its alt text and
description match it.

## New gap and note

- **Spending limit.** "Check it in the writing transaction" is not enough by
  itself at Read Committed: two writers can both read the same balance, both
  pass, and both spend. Say "check and subtract in one conditional update, or
  lock the row first".
- **Note.** "Longer than the longest writing transaction can last" assumes there
  is a longest one. A transaction timeout makes it true.
