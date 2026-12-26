**Verdict: FAIL**

Staff review of `content/decisions/overload.md`, round 1, 2026-12-26.

Checked and correct: the arithmetic (1,000 a second, 900 waiting at 4.5 s,
0.05 s, 120 s drain, 10,000 / 500 = 20 s); the sketch's thresholds (75, 120,
150, with no float rounding surprise); and the goodput chart, which I
reproduced with my own simulation (unlimited queue falls to zero at about 5 to
6 s; 150 places holds 1,000 and refuses about 196 to 200 a second).

## Errors

### E1. "The same request is accepted or refused everywhere" is not true of this design

Under "Random shedding compounds": "Shedding by a priority fixed at entry means
the same request is accepted or refused everywhere."

Scenario: a normal request calls service A, which holds 60 of 150 places, then
service B, which holds 130. The page's own `admit` accepts it at A and refuses
it at B. The priority is the same everywhere; the fullness is not. A reader who
believes the sentence will not expect work done at A to be thrown away at B,
or will think the three classes remove the (1 - p)^K effect.

Smallest fix: narrow it. "With a priority fixed at entry, servers tend to
refuse the same kinds of request first, instead of each choosing at random. A
busier server can still refuse what an idle one accepted."

### E2. The "queue it" branch has no answer to overload that does not end

"Nobody is waiting, and the result is still useful later ... Keep it in a
queue ... drop items once they are too old to matter." The short answer says
the same.

Scenario: work that stays useful for days or for ever (invoices, partner
updates) arrives at 1,200 a second and is done at 1,000. Nothing becomes too
old soon. The backlog grows by 200 a second, about 17 million a day, until the
queue or the database disk is full. The drain sum under "Rough numbers" has a
negative divisor here. The page's own source, Hebert, says a queue only delays
this.

Smallest fix: one sentence in that bullet. "This works only if arrivals later
fall below what you can do. If they stay above it, add workers or refuse at the
door; a queue only delays the choice." The picture can stay.

## Gaps

- **Retries after a 503.** The page says to send 503, "temporarily unable".
  The timeouts page treats a server error as possibly worth retrying and says
  to agree a distinct "overloaded, do not retry" signal. Say that the refusal
  should carry that agreed signal. Also state that the "Rough numbers" run
  assumes refused callers do not retry.
- **Which number the load test sets.** The text says to set "it" (requests
  accepted and not finished, which includes queued ones) "a little below where
  goodput peaks", then adds a queue. The sketch and the example use 100 slots
  plus 50 queued, so the limit on accepted requests is above the working peak.
  Say the load test sets the slots, and the queue is added on top.
- **Where the caller's time limit comes from.** `still_wanted` needs `limit`.
  A server does not know it unless the caller sends a deadline (the timeouts
  page covers this) or the server assumes one. Say which.
- **Work nobody waits for and that is not useful later** (prefetch, stale
  refreshes) fits none of the three bullets under "is anyone waiting?". "Drop
  it" is enough. The third bullet (sender can be told to wait) also overlaps
  the other two; a word such as "also" would show it is not a third case.
- **All one class.** The 150-place run lets every request use all 150. With
  the table above it, ordinary (normal) traffic would stop at 120. Say the run
  treats all requests as critical, or that it has one class. The result still
  holds.

## Notes

- In a threaded server, `admit` followed by adding to `present` is a
  check-then-act race, and `present` must be reduced on every exit, including
  errors and timeouts, or the server slowly refuses everything. A half
  sentence by the sketch would help.
- "Shed at the server that is the bottleneck": when the bottleneck is a shared
  database, the refusing is done by the services calling it. The dependency
  limit in "Going deeper" covers this but is not linked from there.
- The server cannot see whether an answer was used, so "goodput" in "How you
  know" means answers sent within the time limit.
- The summary, short answer, table, both pictures and self-check agree with
  one another.
