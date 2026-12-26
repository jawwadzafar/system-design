---
title: "A URL shortener"
slug: url-shortener
type: case-study
stage: case-studies
learned:
  - "Size a short code from how many links you will store and how often guesses should succeed."
  - "Choose a redirect status and cache headers that keep your promises about edits, takedowns and click counts."
  - "State the longest a removed link can still work, and when that promise fails."
summary: "Design a URL shortener yourself, then compare: codes, redirects, caching, takedown, click counts, abuse and what changes at ten and a hundred times the load."
minutes: 21
status: published
fact_check: pass          # round 4, 2026-12-26, reviews/url-shortener/fact-check-4.md
comprehension: pass       # round 2, 2026-12-26, reviews/url-shortener/comprehension-2.md
last_reviewed: 2026-12-26
---

# A URL shortener

## The brief

Design a service that shortens web addresses and sends anyone who opens a
short one to the long one.

Say 100 million links are made a month, total clicks a month are 100 times
that, the peak is 5 times the average, and 20 million different links are
clicked a day.

Owners can pick a short name, set an expiry, change the destination, delete
the link and see click counts, a few minutes late. A blocked or changed link
must take effect within one minute. Keep links at least five years.

## Before you start

It leans on these earlier steps:

- [What must you know before you design?](../decisions/requirements-first.md)
- [How big is it? Estimating load](../decisions/estimate-load.md)
- [What makes a good identifier?](../decisions/choose-ids.md)
- [Which database?](../decisions/which-database.md)
- [How does a cache work?](../blocks/how-caches-work.md) and
  [Should you add a cache?](../decisions/add-a-cache.md)
- [How do copies of data stay in step?](../blocks/replication.md) and
  [Should you add read replicas?](../decisions/read-replicas.md)
- [What belongs at the edge?](../decisions/use-a-cdn.md)
- [How do queues and logs work?](../blocks/queues-and-logs.md)
- [How is traffic spread across machines?](../blocks/load-balancing.md) and
  [How do you make a retry safe?](../decisions/idempotency.md)

## Your turn

Take 45 minutes and paper, before opening anything.

1. What would you ask, or assume, that the brief does not say?
2. How many clicks and new links a second, on average and at peak? How many
   bytes after five years, at 500 bytes a link?
3. How is a short code made, how long is it, and what stops two links
   getting the same one? What about names that owners pick? Aim for 1,000
   guesses a second to find at most about 3,000 live links a day.
4. Where do the links live, and what happens when that machine dies?
5. What does your server send back for a click, including its caching
   instructions?
6. Draw the path of one click. What happens when one link draws a quarter of
   all clicks, or any copies you keep vanish?
7. An owner deletes a link. What is the longest anyone can still be sent to
   the old address?
8. How do you count clicks?
9. How does someone misuse this service, and what would you do about it?
10. Would you run it in a second region?

## A worked answer

One reasonable design. Decide each step before opening it.

### Step 1: fix the promises

Decide what the service promises that the brief leaves out.

<details><summary>Assumptions to add before designing</summary>

- **A short link is public.** Anyone who has or guesses it can follow it.
  Private content needs its own sign-in.
- **Clicks matter more than creation.** Say 99.9% of clicks succeed over four
  weeks. Making links may fail for longer.
- **A code is never reused,** because it ends up in emails and on paper.
- **Click counts may be slightly off.** Nobody is billed from them.

</details>

### Step 2: size it

Work out the rates, the bytes stored at 500 a link, and what is hard.

<details><summary>Rates, storage and what they decide</summary>

Take a month as 30 days, which is 2,592,000 seconds.

**New links.** 100,000,000 ÷ 2,592,000 = about 39 a second. At peak,
39 × 5 = about 190.

**Clicks.** 100,000,000 × 100 = 10,000,000,000 a month.
10,000,000,000 ÷ 2,592,000 = about 3,860 a second. At peak,
3,860 × 5 = about 19,300.

**Stored links.** 100,000,000 × 60 months = 6,000,000,000 links. Suppose a
link with its indexes takes 500 bytes: 6,000,000,000 × 500 = 3 TB
(terabytes), before copies.

So creation is small, and the effort goes into the click path.

</details>

### Step 3: make the codes

Decide how a code is made, how long it is, and how custom names fit in.
Target: someone making 1,000 guesses a second finds at most about 3,000 live
links a day.

<details><summary>How codes are made, their length and custom names</summary>

**Draw 8 characters** from the 62 letters and digits with a secure random
source, and insert the code as a **unique key**. If the database refuses, draw
again.

This is a short [random identifier](../decisions/choose-ids.md).

**Why 8.** The count of codes is 62 to the power of the length. The share in
use is the chance that a random guess opens somebody's link. Turned round, it
is the guesses needed for each hit.

| Length | Codes | Guesses per hit |
|---|---|---|
| 6 | 57 billion | about 9 |
| 7 | 3.5 trillion | about 590 |
| 8 | 218 trillion | about 36,000 |

For 8: 62⁸ is about 218 trillion, and ÷ 6 billion is about 36,400.

The target's 1,000 guesses a second is 86,400,000 a day: about 147,000 live
links at 7 characters, about 2,400 at 8.

That is still not secret. In a paper published in 2016, Georgiev and
Shmatikov reported sampling 6-character bit.ly links and finding private
documents among them. Their advice was 10 characters or more.

We stop at 8: it meets the target, and step 1 declared links public. A per-client limit on
unknown codes slows a single scanner, but needs a counter shared by all
servers and does little against many addresses. Offer 12-character codes on request.

**Why the unique key is not optional.** With no check, n random draws from N
codes give about n² ÷ (2 × N) matching pairs: (6 × 10⁹)² ÷ (2 × 2.18 × 10¹⁴) = about
82,000. With it, at most one insert in 36,400 retries.

**Custom names** share that column and unique key, so the first claim wins. Allow 3 to 32
characters from lower-case letters, digits and the hyphen. Keep a list of
reserved words such as `login`, `admin` and `help`.

For random codes, a retry after a lost reply can leave one spare link, which
we accept; if callers cannot, give them an
[idempotency key](../decisions/idempotency.md).

**Alternative: count, then encode.** The database hands out 1, 2, 3, written
in base 62 (digits and both cases of letters): short, with no collisions. Flickr's 2010 "ticket server", a
dedicated database (Flickr ran two, for safety) whose only job was issuing
numbers, shows how plain the issuer can be. It loses here because anyone can
walk the codes in order; the authors of Sqids, an encoding library, say such
encoding is not encryption. It wins behind a sign-in.

**Alternative: hash the long address.** Two owners would share a link, and
cut hashes still collide. It wins without owners.

</details>

### Step 4: choose the store

Decide where the links live, and what must survive a machine or a data centre
dying. Assume one region with two data centres, A and B.

<details><summary>Our answer on storage</summary>

One table, keyed by the code:

```text
links
  code        text, primary key
  url         text
  owner_id    number, indexed
  state       active, blocked, deleted
  version     number, +1 on each change
  expires_at  time, may be empty
```

**Relational** is the [default](../decisions/which-database.md): 190 writes a second, lookups by
primary key, and an index for "show me my links".

Run one primary that takes writes, in data centre A, and three
[read replicas](../decisions/read-replicas.md): one in A, two in data centre
B. **Acknowledge a write only after one of the two in B has it on disk**, with
no falling back if that is slow. This is
[synchronous replication](../blocks/replication.md). It adds a trip
between data centres to each write, which 190 writes a second can afford.

Without it, a dying primary could take a confirmed block or name claim with
it.

**Promotion is a person's job.** First make sure the old primary is off, or
take its whole site out of service. Then stop both B replicas receiving changes from it,
and promote the one further ahead. If only one can be reached, a confirmed
write may be only on the other: promoting may lose it, so reapply recent
blocks from the takedown reports.

The new primary confirms writes once the other B replica has them. That works
even if all of A is gone. A's replica may hold writes that were never
confirmed, so rebuild it afterwards. Until then A has no usable copy, so
losing B loses everything.

**Given up:** if B is lost or cut off, creation and takedowns stop. A person
may drop the wait for B:

- First take B's redirect servers out of service. A cut-off B gets no more
  changes and would serve old rows.
- Writes then exist only in A. Losing A loses them, and promoting a B replica
  means reapplying them.

A promotion that leaves no second B replica also stops writes until one is
built.

The price of this store is its size: 3 TB, held in four copies. Restoring a
backup or [changing the schema](../decisions/schema-changes.md) takes a long
time.

**Alternative: a partitioned key-value store**, which splits the codes across
machines by itself and has a conditional write ("put only if absent"), as
Amazon's DynamoDB documents. It wins for fast growth; it loses narrowly, as you need no split yet.

</details>

### Step 5: choose the redirect

Decide the status code and what browsers and caches may keep.

<details><summary>Our answer on the redirect</summary>

```text
HTTP/1.1 302 Found
Location: https://example.com/long/page
Cache-Control: private, no-store
```

Status **301** means "moved for good" and **302** means "found elsewhere for
now". The difference is not "cached or not cached". The HTTP standard says a
cache may keep a 301 for a time of its own choosing when the response states
none, and may not choose one for a 302 (unless it is marked public); either
can be cached when you state a lifetime.

Cloudflare's documentation says that with
no caching header it keeps a 301 for 120 minutes, a 302 for 20 minutes and
a "not found" for 3 minutes, for responses it treats as cacheable (by default
chosen by file extension; a rule can widen that). So **always state it
yourself**.

That includes the refusals: 404 for an unknown code, 410 (gone) for a deleted
or expired one, and a warning page (status 200) for a blocked one, all with
the same header.

`no-store` asks every cache to keep nothing, and `private` rules out shared
ones such as a CDN (content delivery network). Check your CDN does not override this. Your servers then decide how soon a change takes effect,
and see every click, at the price of serving each one.

**Alternative: 301 that browsers may keep.** Repeat visits never reach you,
and are fast. Bitly's FAQ says it issues a 301 and does not reuse or modify
short links, though the same page also advertises changing where links lead.
The code of Dub, an open-source shortener, answers 302. It loses here because you cannot recall a copy from a browser.

**Alternative: let the CDN keep redirects for a few seconds.** A header such
as `public, max-age=0, s-maxage=30` asks shared caches to keep the answer 30
seconds and browsers to check each time. It wins for very hot links or
far-off users, but clicks are counted from CDN logs, and the 30 seconds come
out of the minute.

</details>

### Step 6: build the click path

Decide how a click is looked up, keeping the one-minute limit. Take 5,000
clicks a second per server, and one link with a quarter of the peak.

<details><summary>Our answer on the click path</summary>

![One click: the server looks in its own memory, then a shared cache, then a read replica, or the primary if the replica is stale. It answers from whichever has the link, with a 302 or a refusal, and records clicks afterwards.](../assets/url-shortener/redirect-path.svg)

*Figure: the path of one click.*

Add redirect servers behind a
[load balancer](../blocks/load-balancing.md). At 5,000 clicks a second each,
19,300 needs 4, and you run 8 across the two data centres so that half can fail. Each data centre
has its own shared cache.

Both caches use [cache-aside](../decisions/add-a-cache.md). The copy holds
the destination, state, expiry and version, so a server can refuse an expired
link on time, within its clock error.

**Each copy gets an age limit,** so that a blocked link cannot linger. Step 7
checks the limits against the minute.

**Refuse a stale replica, on every read.** The primary writes the current time
into a one-row heartbeat table each second. **That one write does not wait for
B**; choose a database that allows this. If it waited, losing B would stop the
heartbeat, and A's healthy replica would look stale. A miss reads the link and the
heartbeat from a replica in one query. If the heartbeat is more than 5
seconds old, the server asks the primary instead. A replica cut off from the
primary fails this test by itself, assuming it applies changes in the order
the primary logged them.

Give the primary a short timeout. After repeated failures, stop asking it for
a few seconds (a **circuit breaker**), so a dead primary does not slow every
miss.

**Stamp each shared copy with a fixed end time:** the moment the query began,
plus 45 seconds. Readers check the stamp, so a slow cache write cannot
stretch it. A server keeps its own copy 5 seconds from the moment it asked.

**The shared cache stays small:** from clicks, about 19,300 × 45 = 870,000
entries, under 0.5 GB at 500 bytes each.

**It may rarely hit.** Suppose 20 million different links are clicked a
day. 333 million daily clicks ÷ 20 million is about 17 each, one every 86
minutes on average, so most such links miss every time. The cache is for busy
links; plan the replicas as if it caught nothing.

**One very hot link.** Say it takes a quarter of the peak, about 4,800
clicks a second. Server memory answers almost all of them, and the caches
hear from each of 8 servers once per 5 seconds, or 1.6 reads a second. When
the shared copy expires, let each server send only one read per code and make
other requests wait for it: at most 8 replica reads.

**Codes that do not exist.** Cache "not found" for 5 seconds. A scanner that
never repeats a code still reaches the replicas.

**A new link** is written into both shared caches on creation, so it usually
works at once. A server that was asked for that custom name just before may
say "not found" for 5 more seconds. A refill after a miss writes only if the
entry is absent, so it cannot overwrite what creation wrote.

**Replica load.** With no cache hits, 19,300 lookups a second over three
replicas is about 6,400 each, or 9,650 with one gone. We have no trustworthy
figure for what one database server does, so load-test that. Also test one
replica plus the primary (B lost), and the primary alone (all replicas
stale).

**Alternative: keep copies a day and delete on change.** It wins when the database cannot take
the misses, and loses here because one lost delete leaves the old answer for
a day.

**Alternative: an edge key-value store** holds copies near users, as
Cloudflare's Workers KV does. Cloudflare says a change can take 60 seconds or
more to spread. It wins when distance matters more than prompt changes; it
loses here because that spends the whole minute.

</details>

### Step 7: end a link

Decide what happens on expiry, deletion and takedown, and prove the minute.

<details><summary>Our answer on ending a link</summary>

Never remove a row: its code could be reissued.

- **Expiry:** the server compares `expires_at` with the time on every click.
- **Delete:** set the state to deleted.
- **Takedown:** set the state to blocked. The warning page does not link to
  the destination.

**The write.** An owner's edit or delete applies only to an active link, so it
can neither unblock nor undelete one:

```sql
UPDATE links
SET url = ?, state = ?,
    version = version + 1
WHERE code = ? AND owner_id = ?
  AND state = 'active'
```

A takedown sets `blocked` and adds 1 to `version`, with no such condition.
After the commit, the API writes the new row into both shared caches, only if
its version is higher than what is there, compared and set in one atomic step. Its stamp ends 45 seconds after a time
taken before the commit, so a delayed cache write cannot extend it.

The races: a stale refill after this write is refused, as refills only fill
empty entries. One that arrived before is replaced.
Two changes whose cache writes cross keep the higher version. A cache write
that is lost, or an entry evicted, falls back on the lifetimes.

![The worst case is 5 seconds of replica delay, 45 seconds in the shared cache and 5 seconds in server memory, 55 seconds in all, leaving 5 spare, while the primary answers.](../assets/url-shortener/staleness-budget.svg)

*Figure: the takedown budget while the primary answers, from our limits.*

**Where the promise fails.** When neither a fresh replica nor the primary
answers, as when the primary dies or the sites split, we serve the stale row,
keeping it out of the shared cache (server memory still holds it 5 seconds),
because clicks matter more. That replica
may lack a block confirmed any time since it fell behind, so **there is then
no time limit**, until the primary is back or replaced and lost blocks reapplied. Alert, and if only one
site is affected, take it out of the load balancer.

**A retried request for a custom name** must not be told that the owner's own
first attempt took it. Answer success only if the primary's row is active,
not expired, and matches the owner, destination and expiry, and a B replica
has that version, so it is safely stored. If B lacks it, say "try again
later". If a person has dropped the wait for B, the primary is enough.

A retry writes no cache, or repeating it could put a just
blocked link back. A deleted or blocked name stays taken.

</details>

### Step 8: count the clicks

Decide how a click becomes a count. Owners need hourly counts for a week and
daily counts for 400 days. Take 200 bytes a click record, 100 a stored count,
and each clicked link active in 3 different hours a day.

<details><summary>Our answer on counting</summary>

After answering, the redirect server puts an event on a
[log](../blocks/queues-and-logs.md), and a worker adds events up. This is
[work you queue](../decisions/sync-or-async.md).

**Raw events.** A month is 10,000,000,000 × 200 = 2 TB,
and the peak is 19,300 × 200 = about 3.9 MB a second. Keep them 30 days.

**Counts** go in a database of their own, say a second relational one.

- Hourly: 20 million × 3 × 7 days × 100 bytes = 42 GB.
- Daily: 20 million × 400 days × 100 bytes = 800 GB.

The worker batches minutes of events. At worst every click is a different
link: 19,300 row updates a second at peak for hourly rows, and as many for
daily. Load-test that.

Counts can be wrong both ways. A server that dies loses the events
it had not sent. A worker that repeats a batch counts it twice, unless it
saves its place in the log in the same transaction as the counts.

If the log is down, the server drops events rather than wait.

**Alternative: a count column in the link's row.** It wins at low traffic.
Here every click would write to the links database, and a popular link's clicks
would all update one row (a **hot row**). Our worker may write as many rows at
worst, but to a separate database, after adding a busy link's clicks together.

</details>

### Step 9: keep abuse out

Decide what you check, when, and what you do with a bad link.

<details><summary>Our answer on abuse</summary>

- **Parse the address properly** and allow only `http` and `https`. In a 2025
  study of company-run shorteners, Fudan University researchers found flaws
  in 22 of the 88 they located (they could test APIs for only some of them),
  such as URL checks that let links point away from the company's sites.
- **Refuse links to yourself and other shorteners,** whose target can change.
- **Check a threat list** when a link is made and every time its destination
  changes. Google's Web Risk service is its offering for commercial use. Its
  lookup call gives no promise of response time, so keep it out of the click
  path. If it is down, refuse to create: creation may fail for a while.
- **Check again later,** because a safe page can turn harmful. Rechecking all
  6 billion links daily is about 69,000 lookups a second. Recheck the links
  that were clicked recently: say 20 million a day, about 230 a second.
- **Limit how fast** one account or address may create links.
- **Take reports,** and block through step 7.

</details>

### Step 10: decide about a second region

Decide whether to add a second region, and what it would break. Assume some
users are far away and a whole region can fail.

<details><summary>Whether and how to run in two places</summary>

**Not yet.** A **region** is a group of data centres in one area, and ours has
two. The brief promises no speed for far-off users, and a second region is a
second copy of everything to run. The price: if the whole region fails, the
service is down.

If that is unacceptable, add one, with **one region that writes** and one that
only reads. On "not found", the reader asks the writer, with a limit against
scanners.

If the writing region is lost, the other still answers clicks from its copy,
as in step 7's failure case. Creation and takedowns stop until a person
promotes it. That copy can lack recent blocks and name claims, so if you may
promote it, confirm those writes only once it has them.

**Alternative: accept writes in both regions.** It wins when creation must
survive a region loss, and loses here because both could give one custom name
to two owners.

</details>

### The whole design

Draw it first.

<details><summary>The drawing of the whole design</summary>

![Owners call the link API, which writes the primary database. Visitors call redirect servers, which read the shared cache and replicas, or the primary when a replica is stale, then send click events to a log that becomes counts.](../assets/url-shortener/whole-design.svg)

*Figure: the parts and who talks to whom.*

</details>

## Where designs go wrong

<details><summary>Mistakes and failures</summary>

- **Treating a quiet link as dead.** Google said in 2024 that all links made
  with its shortener would stop working, noting that over 99% had no activity
  in the previous month. In August 2025 it changed course and dropped only
  those with no activity in late 2024.

In production:

- **The shared cache empties.** Replica load and response time jump together.
  Defend with step 6's load test and, past it, refuse some requests early.
- **The primary fails.** Clicks continue from the replicas, given step 6's
  timeout and breaker; creation and takedowns stop until the promotion of
  step 4. Rehearse it.
- **A store behind the cache fails.** Cloudflare reported that when Workers
  KV's central store failed on 12 June 2025, only cached values were served.
- **Redirects break and nothing tells you.** Buttondown reported that in July 2026 most of its tracking links on custom
  domains broke for over six hours, with monitoring misconfigured. Follow real
  links from outside and alert when they stop.

</details>

## Going deeper

### At ten times the load

<details><summary>The larger numbers and what gives way</summary>

Say a billion new links a month.

- Clicks: 38,600 a second, 193,000 at peak. Creation: 1,930 at peak.
- Links after five years: 60 billion, about 30 TB.
- Raw click events: 20 TB a month. Daily counts: up to 8 TB.
- Redirect servers at 5,000 each: 39 needed, so 78 to survive losing half.
- 8 characters: about 3,600 guesses per live link,
  missing the target. Issue 9.

The single database is what gives way. Split the links by a hash of the code,
[the key every click names](../decisions/shard-a-database.md), or move to a
partitioned store. "My links" then needs its own table keyed by owner, written
after the link, with a job that repairs misses. Start
issuing 9 characters: old codes keep working, so this is
[easy to reverse](../decisions/reversible-or-not.md).

</details>

### At a hundred times

<details><summary>The larger numbers and what gives way</summary>

Say ten billion links monthly: 1.9 million clicks a second at peak, 600
billion links, 300 TB and 200 TB of raw events a month.

One region now means nearly 800 redirect servers and about
1 GB a second going out, at 500 bytes a response. Answer at the edge, near
users: let the CDN keep redirects 30 seconds and cut the shared cache to 15,
so 5 + 15 + 5 + 30 = 55. A purge (a
command to drop a cached copy) is a speed-up outside the budget.
Count from edge logs, or add up events on each server before sending them.

Use 10 characters: 1.4 million guesses per live link at 600 billion. Nine
would miss the target.

</details>

### What a senior colleague would push on

<details><summary>The objection and our reply</summary>

**"No-store means a viral link is all yours."** Yes. A CDN that may not keep a
response cannot absorb it either, and Fastly documents that requests queued
for an uncacheable response can be served one at a time, unless the service is
set to pass them around the cache. Set it so, or allow the short shared
lifetime of step 5.

</details>

## Check yourself

**1. A link is blocked. What decides how long it can still redirect?**

<details><summary>Answer</summary>

A lagging replica (refused when its heartbeat is over 5 seconds old), a shared
cache entry (stamped 45 seconds) and server memory (5 seconds). Browsers and
the CDN hold none, because of `no-store`. With the primary unreachable, the
replica limit is lifted and there is no time limit.

</details>

**2. To protect the database, someone proposes reusing anything already read
for 10 minutes. What do you say?**

<details><summary>Answer</summary>

It breaks the one-minute promise: the worst case becomes 5 + 600 + 5 = 610
seconds. Deleting on change does not rescue it, since a refill from a replica
a few seconds behind can store the old row again. Add a replica instead,
change the promise, or rely on the versioned writes of step 7 and accept that
one lost write leaves about 10 minutes.

</details>

**3. New links show "not found" for some seconds, but only to some visitors.
What would you check?**

<details><summary>Answer</summary>

Whether they share a data centre. If so, creation is probably not reaching its
shared cache. Its servers miss, ask a
replica that has not applied the row yet, and remember "not found". Repair
the cache write, or ask the primary before caching "not found", with a limit.

</details>

## Read or watch next

- Flickr, [Ticket Servers](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/),
  5 minutes: a very small number issuer that ran in production.
- Georgiev and Shmatikov,
  [Gone in Six Characters](https://arxiv.org/pdf/1604.02734v1), 20 minutes for
  sections 3 and 6: why code length is a security choice.
- Amazon,
  [Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/),
  25 minutes: what a cache does to you when it fails.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Flickr, Ticket Servers](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/), 2010 | full text read | Issuing numbers |
| [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), 2022 | partial read | Redirect status codes |
| [RFC 9111, HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html), 2022 | partial read | HTTP caching rules |
| [Georgiev and Shmatikov, Gone in Six Characters](https://arxiv.org/pdf/1604.02734v1), 2016 | partial read | Guessing short links |
| [Sqids FAQ](https://sqids.org/faq) | partial read | What encoding does not hide |
| [AWS, condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) | partial read | One DynamoDB feature |
| [Cloudflare, default cache behaviour](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) | partial read | A CDN's defaults |
| [Cloudflare, How KV works](https://developers.cloudflare.com/kv/concepts/how-kv-works/), 2026 | full text read | How an edge store behaves |
| [Bitly, URL shortener page](https://bitly.com/pages/products/url-shortener/) | partial read | What Bitly says about its links |
| [Dub, redirect code](https://github.com/dubinc/dub), read 2026-12-26 | partial read | An open-source redirect path |
| [Zhang and others, Misdirection of Trust](https://www.ndss-symposium.org/wp-content/uploads/2025-927-paper.pdf), 2025 | partial read | Flaws found in shorteners |
| [Google, Web Risk](https://cloud.google.com/web-risk/docs/overview) and [Safe Browsing](https://developers.google.com/safe-browsing) | partial read | Terms of two threat lists |
| [Fastly, request collapsing](https://www.fastly.com/documentation/guides/concepts/cache/request-collapsing/) | partial read | How one CDN handles bursts |
| [Amazon, caching challenges](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/) | partial read | Operating a cache |
| [Cloudflare, outage of 12 June 2025](https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/) | full text read | A dependency failure |
| [Buttondown, incident report](https://buttondown.com/blog/incident-0032), 2026 | full text read | A redirect outage |
| [Google, goo.gl notice](https://developers.googleblog.com/en/google-url-shortener-links-will-no-longer-be-available/), 2024, updated 2025 | full text read | One shortener's ending |

**Our own reasoning, not taken from a source:** the brief and all its
inputs; every calculation; every choice and limit in the worked answer and how
it compares with the alternatives; the larger-scale changes; and the check
yourself cases.
