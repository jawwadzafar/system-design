FAIL

# URL shortener: staff review 1

The main arithmetic recomputes correctly. The failures are in the one-minute
promise, failover and one "Check yourself" answer. No fix needs a new source.

## Errors

**E1. Failover can undo a takedown for good (step 4, "primary fails").**
Replicas are asynchronous. A block, delete or custom-name claim is
acknowledged, the primary dies before shipping it, a replica is promoted: the
phishing link is active again with no time limit, and a lost custom name can
be claimed by someone else, breaking "a code is never reused". Lost writes are
mentioned only for the second region. Fix: commit synchronously to at least one
replica before acknowledging (cheap at 190 writes a second; say what happens
when that replica is down), or keep a separate durable record of blocks,
deletes and names and replay it before serving from a promoted copy.

**E2. The 60 seconds is not held by the stated mechanism (step 6, step 7,
figure).**
- 5 + 50 + 5 leaves no margin.
- "Measure each replica's delay" is a periodic sample. A replica measured at
  4.9 s stalls and is read until the next sample: lag is 5 s plus the sampling
  interval.
- A replica cut off from the primary can report zero lag if lag is measured as
  received but not yet applied.
- "Count from the moment the database was read" fails if a remaining TTL is
  computed and the cache write then stalls.

Fix: budget below 60 (for example 5 + 45 + 5); measure lag as the age of a
heartbeat row the primary writes each second, read on the replica; stamp copies
with an absolute expiry taken from the query start.

**E3. The outage exception is wrong under partition (step 7).** The page covers
"servers cannot reach the primary" and implies takedowns stop too. If only the
second data centre is cut off, owners and the checker still block links
successfully, while servers there serve the old row from their local replica
indefinitely. Fix: state this case; either shift traffic away from the cut-off
site, or say plainly that the promise is void there and alert on it.

**E4. Check yourself 2, "add reliable deletes".** A delete that succeeds still
loses: change commits, entry is deleted, a click misses, reads a replica 3 s
behind, and add-if-absent stores the old row for 10 minutes. "A failed one
leaves up to 10 minutes" is therefore false. Step 6 names a similar race but
not this one. Fix: write the new state with a version (or a tombstone lasting
longer than the lag bound) instead of deleting, or say the answer is unsafe.

**E5. Custom-name retry rule returns success for a dead link (step 3).** Owner
deletes `sale`, later creates `sale` with the same destination: "same owner and
destination, answer success", and the link shows "removed". The same applies to
blocked and expired rows, or a different expiry. Worse, if this success path
writes the request into the shared cache as creation does, the owner of a
blocked link can replay create every 50 s and keep it live. Fix: succeed only
if the row is active and all settings match; never fill the cache from a
request on this path.

**E6. Ten-times server count drops the redundancy rule.** Step 6 needs 4 and
runs 8. "39 at peak" is the bare minimum; by the same rule it is about 78.

## Gaps

- **Counts are never sized or given a store.** "Per link per minute", kept with
  no limit: traffic is thin across links, so rows can approach one per click,
  up to 10 billion a month, far larger than the 3 TB of links. Roll up to hours
  and days, state retention, estimate it, name the store.
- **Change path is unspecified.** Say that destination change, delete and block
  write the cache how, and that owner updates are conditional on owner and on
  not being blocked (`WHERE code=? AND owner_id=? AND state<>'blocked'`), so an
  edit cannot unblock.
- **"A new link works at once" is not quite true.** Someone tries `/sale` just
  before it is created: that server's memory holds "not found" for up to 5 s.
- **Removed, expired, blocked and unknown answers** have no status code or
  header, although step 5 says to state caching on errors.
- **Shared cache hit rate** is never discussed. 965,000 is a ceiling; a link
  clicked less than once per 50 s always misses. Say the hit rate may be low,
  so replicas may carry most of the peak even when warm.
- **Shared cache and two data centres:** one cache or one each? It changes
  creation, deletes and the site-loss case. Check yourself 3 assumes clusters
  the design never mentions.
- **Abuse:** links to other shorteners or to itself (the final target can
  change after the check); what creation does when the threat lookup is down
  (refuse or accept and check later); the per-client miss limit needs counters
  shared across servers and does little against the many-address scanner that
  step 3 itself assumes.
- **100x edge plan** puts an unstated edge lifetime into a budget already fully
  spent. Say which lifetime shrinks. Same for the 30 s alternative in step 5.

## Nits

- "To the second" for expiry assumes synchronised server clocks.
- "My links" as a second table after sharding is a two-shard write; say how it
  is repaired.
- Whole-design figure omits the redirect server's fallback read of the primary.
- Check yourself 1 repeats step 5 almost word for word; it tests recall only.
