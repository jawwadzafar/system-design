# Comprehension review, round 1: add-a-cache

- Date: 2026-12-24
- Reviewer: a fresh agent following `.claude/skills/comprehension-review/SKILL.md`
- Saw: the skill file, the page, and ten light-mode screenshots of the page at
  390 pixels wide. Nothing else. Dark mode was not covered by this reviewer.
- Saved by the orchestrator from the reviewer's reply, unedited apart from this header.

**Verdict: PASS** (no blocking confusion from the top through "How it fails"; 13 slowing confusions, listed below)

## Short answer, restated without looking

Do not reach for a cache first: make the slow thing fast, and add a cache only when the same answers are read far more often than they change and a slightly old answer is fine. Start with cache-aside and an expiry on every entry, then ask whether the database could take all the load if the cache were empty, because if it could not, the cache is holding the system up.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Start with **cache-aside**" | Bold term with no meaning given. It is first explained in the table three sections later, so a reader who stops here has an instruction they cannot act on. | slowing |
| 2 | The short answer | "must be run that way" | Run what way? The page never says concretely what running a cache "that way" involves. | slowing |
| 3 | The short answer | "every entry", "it can disappear" | "Entry" is never defined, and why a copy would disappear is not said until much later. | minor |
| 4 | Before you read | "Redis and caching in Zero to Prod" | I know neither name. It reads as a prerequisite I have not met. | minor |
| 5 | First: whether | "a missing index or a wasteful query" | I do not know what an index is. This is the "cheaper fix" I am told to try first, so I cannot follow the page's first piece of advice. | slowing |
| 6 | First: whether | "A cache is worth considering when all three hold" | This list of three (slow thing, same answers, stale is fine) differs from the short answer's three (read more than changed, stale is fine, already tried the fix) and from the later "three questions" (read more than changed, stale is fine, database survives empty). I went back twice to work out which three count. | slowing |
| 7 | Then: which kind | "The cache product offers it, or many clients share one data source" | "Clients" and "data source" are unclear here, and I am not told why either makes read-through the better choice. | slowing |
| 8 | Then: which kind / How entries stay fresh | "A read right after a write must see the new value" and "Add delete-on-write ... when people must see their own changes straight away" | These read as the same need with two different answers (write-through, or cache-aside with delete). I cannot tell when I would pick write-through. | slowing |
| 9 | Then: which kind (code) | "cache.set(key, v, ttl)" | "ttl" appears in the code two sections before TTL is defined. "key" is never defined. | slowing |
| 10 | Then: which kind | "Write the database first, then the cache. And **delete** the cached entry; do not overwrite it." | Two rules with no reasons. "Repeating a delete does no harm" does not tell me what harm overwriting does, or what goes wrong if the cache is touched first. "Then the cache" followed by "do not overwrite" also reads oddly for a moment. | slowing |
| 11 | Where it lives | "it survives your deployments" | "Deployment" is not explained. The bullet also assumes I know one application runs on several servers. | minor |
| 12 | How entries stay fresh | "Give every entry a **TTL**" | Nothing gives a starting value (seconds? hours?). "You choose how old" comes later with no help choosing. The short answer says "expiry time" and this says TTL, and nothing says they are the same. | minor |
| 13 | The three questions (picture) | "Add database capacity, or run it as critical" | This is the outcome box for the page's main question, and "run it as critical" is explained nowhere. The defences in "How it fails" seem to be the answer, but nothing connects them. | slowing |
| 14 | Rough numbers: Speed | "a median of 333 microseconds and a 95th percentile of 1.135 ms for a cache round trip in production ... including time spent in the client" | I do not know percentile, round trip or "in production", and the units switch between microseconds and ms. "Under a millisecond" was all I took away. | slowing |
| 15 | Rough numbers | "the miss share" | New name for something not named before. I worked it out from the example. | minor |
| 16 | Rough numbers | "With 5% misses, your slowest 1% of requests are all misses." | I had to stop and reason it out, and I am still not sure why 5% and 1% were chosen. | minor |
| 17 | The cache empties and cannot refill | "queries time out", "Timed-out queries fill nothing" | "Time out" is never explained, and "fill nothing" is very terse. I guessed that a query given up on never puts its answer in the cache. The whole loop depends on this step. | slowing |
| 18 | The cache empties and cannot refill | "it usually takes cutting traffic to break it" | Cutting traffic how? Turning users away? Only the Slack sentence hints at it. | minor |
| 19 | An entry is wrong and stays wrong | "Then the slow read saves 42." | It took a second read to see that two requests are running at once and to follow their order. | slowing |
| 20 | An error empties the cache | "Clients treated a database error as a sign that their cached value was bad, deleted it, and asked the database again" | Who are "clients" here: users' devices or the application's servers? Why were they talking to the database if they had a cached value? I got the lesson (keep the old value) but not the story. | slowing |
| 21 | Going deeper | "Google's SRE book", "Metastable Failures in Distributed Systems" | Undefined acronym and jargon title. The 300 and 3,000 example itself was clear. | minor |
| 22 | Going deeper | "A cache that sits in the request path makes its own outage look like an outage of the data source, and the caller cannot work around it." | Lost here. Is this cache-aside or read-through? Who is "the caller"? | blocking (allowed in this section) |
| 23 | Going deeper | "Instead of locks", "Version numbers on entries are the other approach", "a set of keys prone to them" | Locks were never mentioned before. Version numbers are named and dropped. | slowing |
| 24 | Going deeper | "The dangerous change is in which keys are requested, not how many requests arrive." | I do not know what a load test is, and I cannot see why which keys are requested is dangerous. | blocking (allowed in this section) |
| 25 | Check yourself, Q3 | "even though the database is healthy again" | The answer says the database is overloaded. Healthy and overloaded at once made me doubt my answer. | minor |
| 26 | Check yourself, A2 | "restart a part at a time" | A part of what? This idea is not taught on the page. | minor |

## Terms used before they were explained, or never explained

- **Used before explained:** cache-aside (short answer; explained in the table), ttl (code; defined two sections later), expiry or "expires" (short answer; tied to TTL later).
- **Never explained, top through "How it fails":** entry, key, index, deployment or deploy, time out, "run as critical", median, 95th percentile, microsecond, round trip, "in production", "miss share", "cutting traffic", "cold", "clients" in the Facebook story, "data source".
- **Product names:** Redis, Memcached (labelled "common choices", which is enough), Zero to Prod.
- **Never explained, "Going deeper":** SRE, metastable, distributed systems, fallback, vendor documentation, request path, caller, memcache, token, locks, version numbers, request rate, load test.

## Check yourself: my answers before opening

1. **Mine:** When the same answers are read much more often than they change, a slightly old answer is acceptable, and I have already tried to make the slow thing itself faster. **Matches.**
2. **Mine:** Whether the database can take the full load with no cache, which at 95% hits is 20 times its usual load. **Matches.** I had the number from the chart. The page's answer adds partial restarts, which I could not have known.
3. **Mine:** The empty-cache loop: every request misses and hits the database, it overloads, queries time out and so never refill the cache. Cut traffic until it refills. **Matches.**

## Pictures

1. **Hit and miss flowchart (In plain words).** A read arrives, the cache is checked, a hit returns fast, a miss goes to the database, saves a copy and returns. It is clear and all text is readable at phone width, and it is the best picture on the page.
2. **Three questions flowchart.** Three questions top to bottom, with "no" exits to "Do not cache" and two final boxes, "A speed-up" and "Holding you up". It is readable, though the "no" and "yes" labels are small and grey. Problems: "run it as critical" is unexplained, the dashed orange border is unexplained, and the "holding you up" box does not say whether I still use cache-aside with a TTL.
3. **Bar chart (load if the cache empties).** Five bars showing how much database load multiplies at each hit ratio: 2, 5, 10, 20 and 100 times. It is fully readable and the caption beneath makes the point. The formula line "1 ÷ (1 − hit ratio)" is small but legible.
4. **Empty-cache loop.** Cache emptied, every request goes to the database, the database overloads, timed-out queries fill nothing, then a dotted arrow goes back up. Box text is readable. The return arrow is thin and dotted, and its label "cache stays empty" floats to the right away from the line. It took me a moment to see this was a loop and where it re-enters. The boxes also zigzag left and right for no reason I could see.

The three-column pattern table is readable at phone width, but its cells are tall and narrow. It is the densest stretch of the page.

## Where I would have stopped

- **First temptation:** the four-pattern table. I had been told to use cache-aside, so three rows about patterns I will not use felt like a detour on a phone.
- **Where I would actually stop:** after the chart and its caption in "Rough numbers". By then I had a complete, consistent picture: when to cache, which kind, where, expiry, the costs, and why an empty cache is dangerous.
- **What I would be missing:** what to do if the answer to question 3 is "no". That is only in the defences under "How it fails".
- **True as far as I can tell:** nothing I had by then contradicted itself, apart from the three different lists of three.

## Layers

- **Top through "How it fails":** I could follow it all, with re-reading at confusions 6, 10, 14, 17, 19 and 20.
- **"Going deeper":** the first two paragraphs were fine. I was lost at "Cache-aside or read-through under failure" and at "Load tests miss it". Leases I half followed. The last paragraph, on the two meanings of write-through, was clear.

## Front matter and Sources

- **Front matter:** `minutes: 10` felt low for the full page on a phone. It is about right if "Going deeper" and Sources are excluded. Nothing else there would confuse a reader, if it is shown at all.
- **Sources table:** it runs to more than two full phone screens of narrow three-column text.
- **Sources wording:** "Research notes with the full access log are in `research/add-a-cache/`" points to a path a reader cannot open. "(figures not seen)" and "Nothing here was watched" read as notes to the authors.

## The three changes that would help most

1. **Say what "run that way" and "run it as critical" mean.** This is the page's main question, and its "no" branch ends in a phrase with no content. The defences under "How it fails" look like the answer but are not connected to it.
2. **Reconcile the three lists of three.** The short answer, "all three hold" and "the three questions" each give a different set. A reader on a phone cannot hold three overlapping lists and will not know which is the decision.
3. **Give reasons and definitions around the cache-aside code.** `ttl` and `key` appear before they are explained, and "database first" and "delete, do not overwrite" are stated as rules without the harm they prevent.

Runners-up: define "time out" where the loop is introduced (17), say who "clients" are in the 2010 Facebook story (20), and cut the Facebook latency sentence down to what a beginner can use (14).
