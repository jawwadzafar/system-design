**Verdict: FAIL**

# Staff review 1: hot-keys (step 53), 26 December 2026

Run: the page's Python, extracted to the session scratchpad, with `N` changed
between attempts. Read: the DynamoDB transactions page, "Capacity management
for transactions"
(https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html).

The sample dedupes correctly while `N` is fixed and no split is being started.
Errors 1 and 3 come from one choice: the record of a request id is tied to the
part (`(slot, request_id)`), so it moves when the part does.

## Errors

### E1. Changing the number of parts, or starting a split, counts retries twice

Scenario: request r1 is counted with `N = 10` and the reply is lost. `N` is
raised to 20, r1 is retried, lands on another part, is not in `seen` there and
is counted again. Run: `add` r1, set `N = 20`, `add` r1 gives a total of 2.
Retrying 10,000 counted ids after 10 to 20 gives 15,007. It also happens
during a rolling deploy (old writers use 10, new use 20), and when a split
starts: an id first counted on the unsplit key is not recorded on any part.
The page's advice for both ("update every reader before any writer"; "tell
readers to read the parts before writers start") protects the sum, not the
dedupe, and the text says the calculated suffix means a retry "is recognised".

Smallest fix: record the id without the part: `if (key, request_id) not in
seen: seen.add((key, request_id))`, with the unsplit writer recording ids the
same way before the split. The suffix then no longer matters for retries, so
rewrite the paragraph under the code ("With a random suffix it could land
elsewhere and count twice" is true only when the record lives with the part).
If the record must stay with the part (a store with no transaction across
parts), say instead: do not change `N`, or start a split, while an earlier
request can still be retried.

### E2. "Update every reader before any writer" is wrong when lowering the number

Scenario: a viral post cools and someone goes from 20 parts to 10. Following
the advice, readers change first and add only parts 0 to 9. The total drops at
once, and stays low after the writers change, because parts 10 to 19 still hold
counts. Run: 10,000 writes with `N = 20`, read with `N = 10`, gives 4,993.

Smallest fix: narrow it. "To raise the number, update every reader before any
writer. Do not lower it unless you first move the counts out of the dropped
parts."

### E3. "Try another part" can sell the same item twice

Scenario (self-check 3): a buy's id maps to part 3, which is sold out. It is
tried on part 4 and succeeds; the reply is lost. Meanwhile stock is moved into
part 3, as the page suggests. The retry goes to part 3 first, finds no record
of the id there, finds stock, and sells a second unit.

Smallest fix: the same as E1 (check the id across the whole key, in the
transaction that takes the stock). Otherwise delete "Try another part".

### E4. The part count in "Rough numbers" is half what the page's design needs

The page says one transaction holds the id record and the count, and that
storing the id "at least doubling the writes" gives 10 parts. In DynamoDB, the
store whose limit is used, each item in a transaction costs two write units
(AWS, link above). So a request is 2 units for the counter and 2 for the id
record. With the record on the same partition as its part, as `(slot,
request_id)` implies, that is 5,000 x 4 = 20,000 units, or 20 parts at the very
least. A reader who provisions 10 is throttled at about half the load.

Smallest fix: with E1's fix the id records spread by their own key, and each
part carries 5,000 x 2 = 10,000, so 10 parts stands. Change the reason to "a
transaction costs two units per item" and say the id records must be keyed by
request id. If they stay with the part, write 20.

### E5. "Split when every write must be stored at once" breaks values that are overwritten

Scenario: a hot key holds a current value (an auction's highest bid, a match
score, a parcel's status), written often and needed at once. It is not
additive, so the reader passes "Combine" and splits. Ten parts now hold ten
values; with a random suffix, or a suffix from the request id, a reader cannot
tell which is current, and no check across them holds. The code and picture
assume a count; the rule, the short answer and `decision.svg` do not say so.

Smallest fix: narrow the rule. "Split only what can be put back together when
read, such as a count or a list of items. A single current value cannot be
split this way."

### E6. Self-check 2 contradicts the rule

The page says combine first if writes add up, and split when every write must be
stored at once. Likes add up and the question does not say each must be stored
at once, yet the answer says split, with combining as the alternative. The
suffix from a request id is also wrong for likes if a user may like once: two
taps with two ids count twice.

Smallest fix: "Combine them: add each server's count once a second. If no like
may be lost and each must be stored at once, split, taking the part and the
duplicate check from the user id."

## Gaps

- **Combining through a queue.** "Make sure a retry cannot add it twice" is not
  met by giving each flush an id: after a crash the events are redelivered in
  different batches. Add: save the count together with the queue position it
  covers, in one transaction.
- **"Writes the total once a second"** can be read as setting the stored value,
  so 100 servers overwrite each other. Say "adds its count to the stored total".
- **The id records grow for ever.** `seen` has no expiry. One clause: keep ids
  longer than any caller retries, then delete (the idempotency page).
- **"Check where they landed"** and "refusals on one partition": as far as I
  know DynamoDB does not show which partition a key is on. Say "watch for
  refusals while the table has room".
- **Copies for reads.** 3 copies at 20,000 leaves 40,000 for 50,000 reads when
  one dies, the case "The fix moves the hot spot" is about. Say "3, and a
  fourth to lose one".
- **Reads that must be current.** "Mostly read: keep copies" has no branch for
  them. One clause: if a reader may not see an old value, copies are not the
  answer (the how-consistent page).

## Notes

- The same AWS page says a cancelled transaction, including a failed duplicate
  check, still uses capacity, and that conflicting transactions on one item are
  cancelled. Retries on a hot part therefore cost more than the sum shows.
- `redis-cli --hotkeys` needs the server's eviction policy to be LFU; changing
  that in production changes what is evicted.
- The collision sum (58% and 42%), 20 to 2,000 part reads, and C(52,4) =
  270,725 are correct. The pictures agree with the text apart from E5.
