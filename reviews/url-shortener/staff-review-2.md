FAIL

# URL shortener: staff review 2

The arithmetic recomputes, including the 55 second bound, the click-count
sizing and the 10x and 100x figures. Review 1's errors E1 to E6 and its gaps are
fixed in the text and images. The new replication rule has a hole that would
mislead a reader. No fix needs a new source.

## Errors

**E1. The heartbeat stops when site B is lost or cut off (steps 4, 6).** The
heartbeat is a write, and every write is acknowledged only after a replica in B
has it, "with no falling back". With B gone, the heartbeat commit waits and the
next update queues behind it. A's healthy replica then looks more than 5
seconds stale, so every miss goes to the primary: up to 19,300 reads a second,
because the page says to assume the cache catches nothing. Losing the standby
site, described only as "writes stop", can take down clicks. Fix: the heartbeat
commits on the primary without waiting for B (it needs no durability), and say
so.

**E2. After site A is lost, writes never resume (step 4).** "The new primary now
waits for a replica in A", but A's replica went with A. "B holds every
confirmed write" is true, yet creation and takedowns stay blocked. Fix: in this
case a person relaxes the rule, or a new replica at another site is built first
(3 TB), and say takedowns are off until then.

## Gaps

- **A dead primary slows every miss.** The heartbeat stops, all replicas turn
  stale, and each miss reads a replica, waits on the dead primary, then serves
  the stale row, uncached in the shared cache. "Clicks continue from the
  replicas" needs a short timeout and a circuit breaker that stops asking the
  primary.
- **"Nothing newer exists" when split (step 7) is too strong.** Only one of B's
  two replicas must hold a write. The other can be minutes behind, and with the
  primary unreachable it serves a link whose block was confirmed. The same
  holds with a dead primary. Fix: when falling back, read the replica with the
  newest heartbeat, or say the promise can fail here.
- **Promotion can strand on one dead B replica.** "If you can see only one ...
  wait" has no end if the other is destroyed. Say a person decides, and what
  may be lost.
- **A's replica can be ahead of the promoted one,** holding writes that were
  never confirmed. It cannot simply follow the new primary, which now waits for
  it. Say it may need rebuilding, during which writes stop.
- **Waiting is not the same as never exposing.** Some databases show a commit
  locally if the wait for the replica is interrupted (restart, cancelled
  call). The custom-name retry, which reads the primary, could then answer
  success for a write B never got. Say a retry answers success only once the
  row is confirmed. Naming a particular database's behaviour would need a
  source.

## Nits

- Takedown should be shown bumping `version`; otherwise the versioned cache
  write refuses it (the bound still holds through lifetimes). The cache must
  compare and set atomically.
- The `UPDATE` lets an edit that sends `state = 'active'` revive a deleted
  link. Say whether undelete is meant.
- Step 8 rejects a count column for 19,300 writes a second, while its own worst
  case is the same rate, twice (hourly and daily rows). The real differences
  are batching, the hot row and the separate database; say so.
- The warning page for a blocked link has no status code.
- Check yourself 1 still only tests recall of step 5.
