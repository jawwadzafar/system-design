**Verdict: PASS**

# Staff review 2: hot-keys (step 53), 26 December 2026

Read the revised page, both pictures' text and `code-run-2.md`. Re-ran the
page's Python: 10,000 ids, `N` raised from 10 to 20, all retried, total 10,000.

## Errors from review 1

- **E1, retries counted twice after a change:** fixed. The id is recorded under
  the whole key, and a split now says to record ids first.
- **E2, lowering the number of parts:** fixed.
- **E3, selling twice on "try another part":** fixed. The id is checked under
  the whole key in the transaction that takes the stock.
- **E4, part count:** fixed. 10 with id records partitioned by request id.
- **E5, splitting an overwritten value:** fixed in text, short answer and
  picture.
- **E6, self-check 2:** fixed. It combines first.

The gaps from review 1 on the queue position, "adds its count", id expiry,
partition placement, the spare copy and current reads are closed.

No new error stands. The points below are in the changed text and are worth
one edit each.

## Gaps

- **"The rest must be refused"** (tenant step 2) can be read as refusing all of
  a heavy tenant's live requests. The research note says they are throttled.
  Write: "Work that cannot wait can only be limited, as in step 1."
- **Moving stock without a transaction.** "Take it from one before you give it
  to the other" avoids overselling only if each step happens once. A crash
  between them loses the units, and a retried "give" adds them twice. Delete
  the clause and keep the transaction.
- **User-id duplicate records** (self-check 2) must not expire with the retry
  window set under the code, or a later tap counts again. Add: "and keep that
  record".
- **"Kept with their part, it is 20"** describes the layout in which a change
  of `N` moves the record, which the code now avoids. Delete the sentence.

## Notes

- With several servers adding through a queue, the transaction should also
  check that the saved position has not already moved past the batch.
- A hot current value that must be stored at once now has no remedy named. One
  clause saying so would be enough.
