# Fact check: add-a-cache, round 3

**Verdict: PASS** (a confirming round, scoped to what changed since the text
round 2 checked)

Every round 2 fix was applied correctly. No changed or added claim is
`not supported`, nothing is `could not verify`, all fourteen links resolve and
the ledger's access levels are honest. Two small wording fixes remain. Neither
blocks the pass.

Checked on 2026-12-24. Page: `content/decisions/add-a-cache.md`. Image
changed: `content/assets/add-a-cache/three-questions.svg`.

## Scope

- **Checked against the sources:** every sentence, table cell, heading, SVG
  text and ledger entry that differs between commit `33e24a9` (the text round
  2 checked) and the current page. That is 40 items, listed below.
- **Read once more as a whole:** the full page, for contradictions between
  sections, claims resting on the wrong ledger row, the "Our own reasoning"
  list, and the self-check answers.
- **Not re-opened:** claims that are unchanged since round 2 and that round 2
  marked `supported`. Their verdicts stand on round 2's evidence, not on this
  round. The two unchanged diagrams (`load-if-cache-empties.svg` and
  `empty-cache-loop.svg`) were read for consistency only.

## Counts (changed and added items only)

| Verdict | Count |
|---|---|
| supported | 34 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 4 |
| Total | 40 |

All four own inferences are labelled on the page and hold.

## How sources were opened

All thirteen ledger sources and the Zero to Prod page were downloaded again
this round, in a temporary directory outside the repository, and converted to
text (`w3m` for HTML, `pdftotext` for PDFs). I read the passages in the source
text itself; no summarising tool was used. Passages read this round: the
Amazon Builders' Library article (introduction, local caches, external caches,
inline and side caches, expiration, soft and hard TTL, errors, thundering
herd, closing list); Microsoft Cache-Aside ("Staleness after writes" and the
lifetime paragraph); ElastiCache (lazy loading, write-through, adding TTL);
Oracle Coherence (write-through, write-behind, write-behind requirements); the
memcache paper (3.2.1 leases and stale values, 6.4 software upgrades);
Bronson et al. (2.2 and the read-through paragraph of section 3); the SRE
chapter (cold-caching section); Slack (trigger, cascading failure, recovery,
learnings); Meta (the race example and the version paragraph); Facebook 2010
(whole post); Vattani et al. (introduction). Figures inside sources were not
seen. No video was watched.

## Round 2 fixes: were they applied?

| Round 2 fix | Status |
|---|---|
| 1. Claim 52: add the condition to "a few at a time" | Applied: "slowly enough for each to refill, and not at the busiest hour". Self-check 2 now says "letting each refill" |
| 2. Claim 76: "memcache's leases" | Applied |
| 3. Claim 57: heading "An error empties the cache" | Applied: "An error deletes good entries" |
| 4. Claim 47: not all of Slack's cache servers | Applied: "many of them, one after another" |
| 5. Claim 63: "which lets a system climb out" | Applied |
| 6. Claim 27: "normally" | Applied |
| 6. Claim 35: "can answer" in under a millisecond | Applied |
| 7. Ledger: credit the Amazon article for testing with the cache off, choosing a TTL, serving the old value and limiting requests to the database | Applied, all four |
| 7. Ledger: Nishtala row, add stampede defences | Applied |
| 7. Own-reasoning list: cache-aside as the default; the latency-cache conclusion | Applied, both |
| 7. Slack row may be raised to `full text read` | Applied, with the fact checker named, as `docs/sources.md` asks |
| Optional, claim 40: "plus the cache lookup and write" | Not applied. Still a minor mismatch with "What it costs", which says a miss costs a lookup, a read and a write |
| Optional, claims 36, 45, 66 and the chart alt text | Not applied. Still accurate |
| SRE row lists "testing" | Unchanged. See ledger findings |

## Changed and added items

ABL is the Amazon Builders' Library article.

| # | Changed or added text (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A cache earns its place "when the database is still slow after that, or would be expensive to make more powerful" | First: whether | supported | ABL introduction: calls "are slow or ... the database is expensive to scale out as call volume increases". "Make more powerful" is a loose plain-words reading of "scale out" | none |
| 2 | Read-through: "Your cache software offers it" | Pattern table | supported | Wording only. Oracle, "Read-Through Caching"; Microsoft: "Many commercial caching systems provide read-through and write-through" | none |
| 3 | Write-through: choose it when "a read straight after a write should be a hit with the new value" | Pattern table | supported | Microsoft, "Staleness after writes": write-through "updates the data store and the cache in the same write operation so that readers see the new value immediately after a successful write". ElastiCache: "Data in the cache is never stale". Oracle: the put changes the cache entry and does not return until the data source is written | none |
| 4 | Write-behind: "Almost never, in our judgement. A write can be lost after the cache has said it succeeded" | Pattern table | own inference | Labelled in the cell and in the list. Oracle, "Write-Behind Requirements": "the cache transaction usually completes before the database transaction(s) begin. This implies that the database transactions must never fail"; the cache is "effectively ... the system-of-record (until the write-behind queue has been written to disk)". The new wording is closer to the source than the old | none |
| 5 | Delete, do not replace: one write sets 1, another just after sets 2; "their cache updates can arrive in the opposite order, leaving 1 in the cache" | Cache-aside in full | own inference | Labelled ("overlapping writes"), with the paper's different reason recorded. Redone: database gets 1 then 2; if the first writer's cache update lands last, the cache holds 1 and the database 2. Holds. Consistent with the memcache paper's stale set, where "concurrent updates to memcache get reordered" | none |
| 6 | "Most applications run on several servers" | Where it lives | supported | Shortened, not changed in substance; round 2 passed the longer form. It is an unsourced frequency word on a framing sentence | Optional: "Many applications" |
| 7 | "each release (a new version of your code going live) briefly sends more load to the database" | Where it lives | supported | ABL, local caches: a new server "launches with a completely empty cache ... a significant issue during deployments". The gloss on "release" is a definition | none |
| 8 | Shared cache "(such as Redis or Memcached)"; "it survives a release"; "one more system to run, monitor and upgrade, with failures of its own" | Where it lives | supported | ABL, external caches: "for example using Memcached or Redis"; "the external cache remains populated throughout the deployment"; "an additional fleet to monitor, manage, and scale"; "can often be less available, for example, if it doesn't have support for zero-downtime upgrades". This absorbs the deleted "Something else to run" cost without losing a fact | none |
| 9 | "Start from how old an answer your users can accept: if five minutes old would be fine, start at five minutes" | How entries stay fresh | supported | ABL, expiration: the TTL "is chosen based on client requirements, such as how tolerant the client can be to stale data". The five minutes is a conditional illustration, not a recommended or measured value, and it follows: an entry cannot outlive its TTL. The ABL row now lists "choosing a TTL" | none |
| 10 | The delete "is what normally lets people see their own changes straight away" | How entries stay fresh | supported | Round 2 fix. Microsoft: after the invalidation "a reader can experience a cache miss or briefly see stale data" | none |
| 11 | `three-questions.svg`: "It holds the system up" (was "It holds you up") | The decision in one picture | supported | Now matches the alt text ("it holds the system up"), the SVG description ("the cache is holding the system up") and the short answer ("the cache holds the system up"). No other text in the file changed | none |
| 12 | "To answer question 3, multiply your usual database load as shown under 'Rough numbers', or test with the cache switched off" | The decision in one picture | own inference | The multiplication is the page's own arithmetic (1 ÷ miss share), shown and labelled. The test is ABL: "Run load tests with caches disabled". The pointer is accurate: "Rough numbers" does show the multiplier. One caveat from the page's own Slack story: a miss can cost more than a normal read (Slack's load rose "superlinearly in relation to the percentage of cache misses"), so the multiplication is a floor and the test is the safer of the two | Optional: none needed; the second half of the sentence covers it |
| 13 | "If the answer is no ... Make the database more powerful until the answer is yes. Or ... limit how many requests may reach the database at once, and never empty the whole cache at once" | same | supported | SRE book: "Overprovision the service". ABL: "cap the maximum rate of requests sent to the downstream service". "Never empty the whole cache at once" is the labelled own-reasoning item. "Refill it gradually" was dropped; nothing depends on it | none |
| 14 | "What it costs" now has four items | What it costs | supported | The removed item's facts are in claim 8. The four that remain are unchanged | none |
| 15 | "A shared in-memory cache on the same network can answer in under a millisecond" | Rough numbers | supported | Round 2 fix. Memcache paper, 7.1: median 333 microseconds, 75th percentile 475 microseconds | none |
| 16 | "(Live systems, published in 2013, including time spent in the application's own code.)" | Rough numbers | supported | Reworded only. All three conditions are still carried | none |
| 17 | "6 ms, against 50 ms with no cache" | Rough numbers | supported | Arithmetic: with no cache every read costs the database time, 50 ms in the example. Covered by the "illustrative, not measured" label | none |
| 18 | "So if the cache empties, the database gets ten times its usual load at once" | Rough numbers | supported | Reworded only. 1 ÷ 0.1 = 10 | none |
| 19 | "misses go from 1 in 100 to 2 in 100" | Rough numbers | supported | 100 − 99 = 1; 100 − 98 = 2. Correct | none |
| 20 | "the slowest 1 in 100 are almost certainly misses" (trailing clause removed) | Rough numbers | supported | A cut. The hedge is kept | none |
| 21 | "about 30 copies of the same query" ("each slowing the others" removed) | Many requests miss at once | supported | Vattani et al., introduction: "accessed 10 times per second, and the recomputation of the item takes 3 seconds, then 30 requests will recompute the item" | none |
| 22 | "Or keep an expired entry a little longer, and serve the old value while one request refreshes it" | same | supported | Two sources together. Memcache paper, 3.2.1, "Stale values": a removed value is held in "a data structure that holds recently deleted items, where it lives for a short time"; a get "can return a lease token or data that is marked as stale", so one client refreshes while others use the old value. ABL: a soft TTL triggers the refresh and the entry is kept until a hard TTL. Note the paper holds *deleted* values and ABL's hard TTL is framed around an unavailable service; applying the same mechanism to an entry that expired is the page's synthesis, and it is sound | none required |
| 23 | "It usually takes turning away some requests for a while to break the loop" | The cache empties and cannot refill | supported | Slack: such states "do not normally return to a stable state without a significant reduction in load or increase in capacity". Facebook 2010: "we had to stop all traffic to this database cluster". The deleted sentence ("continues after the original cause is gone") is still stated in the loop diagram's footer, so self-check 3 still has support on the page | none |
| 24 | Slack: the upgrade "caused many of them, one after another, to be swapped for empty ones at a busy time" | same | supported | Round 2 fix. Slack: the step "updated Consul on 25% of the fleet"; "As cache nodes were removed sequentially from the fleet, Mcrib continued ... promoting spare nodes ... and flushing nodes that left and rejoined"; "as we hit peak traffic for the day"; "a significant portion of the cache unavailable" | none |
| 25 | "Empty or restart cache servers a few at a time, slowly enough for each to refill, and not at the busiest hour" | same | own inference | Round 2 fix. Labelled. It now fits the Slack story above it: there the restarts were "sequential (and fairly slow)" and still failed at peak. Memcache paper, 6.4: a server "can reach 90% of its peak hit rate within a few hours", which is why pace matters | none |
| 26 | "nothing will correct it until that value is written again" | An entry is wrong and stays wrong | supported with a wording fix | The added clause is right for the page's design: the next write deletes the entry. Meta: "'x=43' in the database and 'x=42' in the cache indefinitely". But "nothing" is now a precise claim and it is a little too strong: the entry also goes if the cache evicts it or is restarted, which the page itself discusses | "and nothing is certain to correct it until that value is written again" |
| 27 | Heading: "An error deletes good entries" | How it fails | supported | Round 2 fix. Facebook 2010: "every time a client got an error ... it interpreted it as an invalid value, and deleted the corresponding cache key. This meant that even after the original problem had been fixed, the stream of queries continued" | none |
| 28 | "keep serving the value you have. Stale (out of date) is usually better than empty" | same | supported | ABL: "reply to clients using the last cached good value"; "it is important that we ensure something is in the cache in error cases". "Usually" remains the page's judgement, as round 2 noted | none |
| 29 | "A latency cache cuts latency (delay), and the service still copes without it" | Going deeper | supported | SRE book: "when a latency cache is employed, the service can sustain its expected load with an empty cache". The book does not spell out "cuts latency"; it is the plain meaning of the name | none |
| 30 | A read-through cache can keep filling an entry, "which lets a system climb out of the empty-cache loop" | Going deeper | supported | Round 2 fix. Bronson et al., section 3: "although the web application will give up on the request, the cache will still be filled, which steadily increases the hit rate until the system is healthy again" | none |
| 31 | Heading: "Fixing the wrong-entry problem properly" | Going deeper | supported | Renamed to match the section "An entry is wrong and stays wrong". The body under it is unchanged | none |
| 32 | "Refreshing early at random": opening sentence ("needs no waiting") removed | Going deeper | supported | A cut. What remains matches Vattani et al.: "an independent probabilistic decision"; the probability "increases as the request time gets closer to the expiration" | none |
| 33 | "'Write-through' has two meanings. Above, the cache writes the database. Some documentation means your code writes both" | Going deeper | supported | Moved from under the table. Oracle: the put "does not return" until Coherence has stored the data. ElastiCache: write-through "adds data or updates data in the cache whenever data is written to the database", with the application doing both. "Above" is correct: the table row says the cache writes the database | none |
| 34 | Self-check 2: "restart the cache servers a few at a time, letting each refill" | Check yourself | supported | Consistent with claim 25. 1 ÷ 0.05 = 20 is unchanged | none |
| 35 | "The source for memcache's leases and much of today's practice" | Read or watch next | supported | Round 2 fix. Memcache paper: "We introduce a new mechanism we call leases" | none |
| 36 | "Reading times are our estimates" | Read or watch next | supported | Shortened. True of the three figures given | none |
| 37 | ABL row, added: "choosing a TTL; serving the old value; limiting requests to the database; testing with the cache off" | Sources | supported | Each rests on an ABL passage read this round: the expiration paragraph; soft and hard TTL and "last cached good value"; "cap the maximum rate of requests"; "We test service behavior with caching disabled" and "Run load tests with caches disabled" | none |
| 38 | Nishtala row, changed and added: "the wrong-entry race; stampede defences; ... replacing cache servers gradually" | Sources | supported with a wording fix | "The wrong-entry race" and "stampede defences" are right (3.2.1). The third is not what the paper describes. Section 6.4, "Software Upgrades", is about *upgrading* memcached servers: "it can take us over 12 hours to upgrade a set of memcached servers as the resulting database load needs to be managed carefully". It does not describe replacing servers; replacement is what happened at Slack | "upgrading cache servers slowly". The same word in the own-reasoning list: "the memcache paper's account of slow upgrades" |
| 39 | Slack row: `full text read (completed by the fact checker in round 2)` | Sources | supported | Matches the round 2 report, which records reading the whole post including "Learnings". The form follows `docs/sources.md`: a reviewer may raise a level and the ledger says who did | none |
| 40 | Own-reasoning list, added: cache-aside as the default; "a few at a time" as our advice drawing on the memcache paper and Slack's practice; the latency-cache conclusion | Sources | supported | All three are the project's own and are now labelled. Slack's practice is real: the restarts were sequential "to avoid a coordinated wave of restarts". The memcache wording needs the fix in claim 38 | See claim 38 |

## Whole-page read: did the edits break anything?

- **Contradictions between sections:** none found. The pattern table (a read
  after a write-through is a hit with the new value) and "normally lets people
  see their own changes" (cache-aside) now agree with each other and with the
  42 and 43 race.
- **Claims resting on the wrong ledger row:** none. "Test with the cache
  switched off" now appears twice (under the picture and under the Slack
  story) and the ABL row carries it. Every changed claim has a row or a line
  in the own-reasoning list.
- **The "Our own reasoning" list:** complete for what changed. The two items
  round 2 asked for are there. The "a few at a time" item now names its two
  sources. Nothing in the list is taken from a source and presented as ours,
  apart from the one word in claim 38.
- **Self-check answers:** all three agree with the body. Answer 1 matches the
  short answer and "First: whether". Answer 2 matches the chart (20 at 95%)
  and the revised defence. Answer 3 matches the loop section; its premise that
  the loop outlasts its cause is no longer in the prose but is still in the
  diagram footer ("The loop keeps going after the cause is gone").
- **Small inconsistencies of terms, not of fact:**
  - The own-reasoning list still says "the stale-entry race" while the ledger
    row and the "Going deeper" heading now say "wrong-entry". Use one term.
  - "A miss is as slow as before, plus the cache lookup" against "a miss costs
    a cache lookup, a database read and a cache write" (carried over from
    round 2, optional).

## Ledger findings

- **Access levels:** unchanged except Slack, which was raised correctly
  (claim 39). No row was lowered or raised without a record. Nothing on the
  page rests on `model memory` or `secondary summary`. No talk is implied to
  have been watched.
- **"Used for":** the ABL and Nishtala additions are accurate except the word
  "replacing" (claim 38).
- **SRE row still lists "testing".** Round 2 found that the SRE passage is
  about adding load gradually, not about testing with the cache off. The claim
  is now credited to ABL, so no claim rests on the wrong row, but "testing" on
  the SRE row points at nothing on the page. Optional: remove it.
- **Optional:** the write-through "Choose it when" cell is best supported by
  Microsoft's "Staleness after writes". The Microsoft row could add
  "write-through for reads after writes". Oracle's mechanism supports it too,
  and Oracle's row lists write-through, so this is not a gap.

## Honesty rules

- **Copied text:** none in the changed text. No quotations.
- **Copied figures:** none. The SVG change is one line of the page's own text.
- **Invented numbers:** none. The new numbers are a hypothetical (1 and 2), a
  conditional illustration (five minutes) and arithmetic (50 ms, 1 in 100 and
  2 in 100).
- **Numbers carry their conditions:** yes. The Facebook latency figures keep
  company, year, live systems and what is included.
- **Incidents are first-party:** yes, both, unchanged.

## Link findings

No link address changed. All fourteen distinct links returned HTTP 200 on
2026-12-24 when downloaded again. The Amazon link still redirects to the same
article on another AWS site, as the page says. The NSDI page still offers
slides and a video. The Zero to Prod chapter is still "6.7 Redis & caching".
The three image paths resolve to files in `content/assets/add-a-cache/`.

## Reading time and word budget

Counted as `docs/writing-standard.md` defines it: prose above "Sources",
without code blocks, the mermaid source, image alt text, link addresses and
HTML tags. Headings, table cells and the self-check questions and answers are
counted, because a reader reads them.

| Measure | Result | Limit | Finding |
|---|---|---|---|
| Prose words | about 2,270 | 1,700 to 2,300 | Within budget, with about 30 words to spare |
| Minutes at 200 words a minute | 11.4, rounds to 11 | `minutes: 11` | Correct |
| "The short answer" | 100 words | at most 100 | At the limit exactly. Any added word puts it over |

Without headings the count is about 2,200. A plain count of everything above
"Sources" is about 2,540, which is not the standard's measure.

The fix in claim 26 adds two words and stays inside the budget.

## What I could not check, and why

- **Figures and diagrams inside the sources.** Text extraction does not show
  them. No changed claim depends on one.
- **The NSDI talk video and slides.** Not watched and not re-read; no claim
  rests on the talk.
- **Unchanged claims.** Not re-opened this round, by scope. They rest on
  round 2.
- **How the SVG renders.** I read its source text, not a rendered image. "It
  holds the system up" is longer than the text it replaced, in a box 164 units
  wide; whether it fits is for the diagram or comprehension review.

## Fixes that remain

1. **Claim 38 (ledger and own-reasoning list).** The memcache paper describes
   slow *upgrades* of cache servers, not replacing them. Say "upgrading cache
   servers slowly" and "the memcache paper's account of slow upgrades".
2. **Claim 26.** "nothing is certain to correct it until that value is written
   again": eviction or a restart would also remove the entry.
3. **Optional tidying.** One term for the race ("wrong-entry" or
   "stale-entry") in the own-reasoning list; drop "testing" from the SRE row;
   "plus the cache lookup and write".
