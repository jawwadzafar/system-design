**Verdict: FAIL**

# Staff review 1: counting (step 64)

Read: the page, `decision.svg`, `research/counting/written-sources.md`, parts of
`hot-keys.md`. Run on a PostgreSQL 16 container started for this review (since
stopped): the printed upsert with a repeated id, the locked repair against a
batched and a split total, and a bill cut-off race. The 16-client run claimed in
Sources was not repeated. The sums under Rough numbers check out.

## Errors

### E1. The repair corrupts a batched or split total

The short answer and the table send readers to batch or split. "The repair
loses counts" then gives the locked repair, scoped only to Read Committed and
"a total whose row exists".

- **Batched.** An event is committed and its +1 is still waiting in the batch.
  The repair counts the event, then the flush adds it again. Run: 2 events,
  total 3. The one-statement drift check also reports false drift while a batch
  is pending, which invites the repair.
- **Split** (parts keyed by video and slot). The printed `UPDATE ... WHERE
  video = 'v1'` sets every part to the full count. Run: 10 parts, 2 events, sum
  20. `FOR UPDATE` does not save it.

Smallest fix: narrow the scope. "This check and repair are for one total row per
video, changed in the same transaction as its event. On a batched total they
count waiting events twice; on a split one they write the full count into every
part."

### E2. The printed SQL loses the time the late-event defence needs

The SQL stores one time, `at`, set to `now()`: when the row arrived. The defence
under "A late event changes a finished number" says to store when it happened
and when it arrived. A reader who copies the SQL dates Monday's offline views to
Wednesday, bills them in the wrong period, and cannot recover Monday afterwards.

Smallest fix: two columns in the statement, for example `happened_at` from
`:'happened_at'` (sent unchanged on retries, like the id) and `arrived_at` from
`now()`.

### E3. "A run you can repeat" can give a different figure and never bill an event

"A bill is worked out from the events, after a stated cut-off... Set a figure
from the events and a second run gives the same figure." A database arrival time
of `now()` is the start of the transaction, not the commit. A writer that starts
before the cut-off and commits after the run is invisible to the run, yet dated
before the cut-off.

Run: bill run 1 counted 0, run 2 counted 1, and the next statement's adjustment
query (arrived at or after the cut-off) counted 0. So the event is never billed
if the bill is not rerun, and the rerun disagrees with the bill.

Smallest fix, one sentence: "Run it only after every write that began before the
cut-off has finished: wait longer than the longest writing transaction can
last." (Recording which events each bill included also works, but is more
machinery.)

## Gaps

- **G1. Batching and retries.** The page's promise is a counter a retry cannot
  raise twice, and it says "add in batches" without saying that a batch held in
  memory is lost in a crash and a retried flush adds twice. `hot-keys.md` already
  says how (keep views in a queue, save the total with the queue position); one
  sentence and the link would do.
- **G2. Repair on a big video.** No index on `views (video)` is shown, though the
  table's own condition for counting is "found by an index". Without it, the
  check and repair scan every event while the row is locked. Writers to that
  video queue, holding connections, and can exhaust the pool for all videos. Say
  to have the index and to expect the stall to last as long as the count.
- **G3. Deleting ids deletes events.** "Delete an id and a later repeat counts
  again, so keep ids longer..." reads as if ids can be expired. In this schema
  the id and the event are one row. A reader who prunes old rows and later runs
  the repair sets an all-time total to the count of what is left. One sentence:
  the repair is only safe while every event behind the total is still there.
- **G4. The picture's question 2.** "Per-item counts" describes views per video,
  the page's main example, and it is asked before "store a total". A reader whose
  counting is too slow can answer "exact too costly" and pick Count-Min where a
  stored total is exact and cheap. The table says sketch comes last. Suggest
  "even a stored exact total or list costs too much".
- **G5. Money that gates an action.** A prepaid balance or spending cap is money,
  and the table sends money to "total later, exact but late", which lets a user
  overspend. Narrow "money" here to bills and payouts, or say that a limit is
  checked in the writing transaction.

## Notes

- "Start at the top of the table and move down" sits oddly with money, which goes
  straight to row 4. "For display" or "except money" would settle it.
- `:'id'` and `:'video'` are psql variables. A few words would tell a reader to
  use their driver's parameters.
- The summary, short answer, self-check and picture otherwise agree.
