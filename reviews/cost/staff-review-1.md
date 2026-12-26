**Verdict: FAIL**

# Staff review 1: cost (step 59)

## Errors

### E1. Unused things are stopped before anyone asks what they protected
The short answer says "Before each cut, ask what it protected". The picture puts
"2. Stop the unused" before that question, and only large items that repay the
work ever reach "4. Spend protected". The alt text and the SVG desc say the same.

Scenario: a warm standby in another region serves no traffic, and last month's
snapshots are never read. The reader treats both as unused at step 2, deletes
them, and has no failover or restore.

Smallest fix: in the picture, make step 2 read "Stop the unused" plus "spares
and backups are not unused" (or send every cut through the protection question).
In "Unused things", add one sentence: stop or detach first, and delete only
after a waiting period, because a forgotten user shows up late. Update alt and
desc.

### E2. The Spot defence cancels the saving
"keep enough ordinary machines to serve without the spot ones." If ordinary
machines can carry all the work, Spot machines are extra spend. A reader who
follows this for a batch fleet pays for a full on-demand fleet and then pays for
Spot on top.

Smallest fix: "keep enough ordinary machines for the work that cannot wait".

### E3. "Never read" is offered as enough to shorten retention
The table says "Keep data for less time | Old data is never read". Audit
records, invoices and security logs are often never read and still have to be
kept by law or contract. The short answer and the picture ask only about failure
and data loss, so nothing on the page stops the deletion, and it cannot be
undone.

Smallest fix: "Old data is never read, and nothing obliges you to keep it".

## Gaps

- **"Busy half the hours" (self-check 2).** The break-even is about hours you
  would otherwise pay for on demand, not how busy a machine is. A server that
  runs all day at low load is paid for all day, so a commitment can pay for it
  (after resizing). Say "needed only half the hours, and switched off the rest".
  In "Rough numbers", "use it" has the same ambiguity: "would otherwise pay on
  demand for more than (1 - discount) of the term".
- **Existing commitments.** Most readers already have some. Stopping or shrinking
  usage that a commitment covers saves nothing until usage falls below the
  committed amount. One sentence under "Commitments" or "weigh the work" would
  stop an overstated saving.
- **The picture has no step that makes the cut.** Step 4 "no" goes straight to
  "Then commit", and the risk owner's answer (which may be no) flows there too.
  "Leave it" is a dead end, although a large item left alone is often the steady
  use worth committing to. Label the joining line "cut if agreed" and say "Leave
  it" means leave that item as it is.
- **Unit cost can hide the waste returning.** The page says unit cost falls with
  growth on its own, then offers "a unit cost on a chart" as the defence against
  savings coming back. With growth, the unit cost can fall while waste rises.
  Add "and the largest items in total" to that defence. The 0.6 to 0.5 cent
  example has the same limit.
- **Gateway endpoint.** "A free-standing route" does not mean anything here, and
  the point is lost: the endpoint lets traffic to object storage skip the NAT
  gateway and its per-GB processing charge (C8; check the wording against it).

## Notes

- Sums checked and correct: 0.6 and 0.5 cents, a third and a sixth; 2,000 a
  month; break-even at use above (1 - discount), 70% and 60%; 24,000 / 1,500 =
  16 months; 36,000 and 72,000 GB; month-end sums 234,000 and 666,000 GB-months,
  ratio 2.85; 9,000 GB; 12.8 times; 34.7 / 1.47 = 23.6.
- "Commit to the level you expect to use nearly all the time" is more cautious
  than the break-even (at 30% off, 70% of hours is enough). Safe, but "as a
  cautious start" would make the two agree.
- "Spot machines can all be needed back at once": "taken back" is clearer.
- The storage chart matches its numbers. I read both pictures as SVG source and
  did not render them (no renderer here).
- The page has no code, SQL or settings to run.
