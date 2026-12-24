# Comprehension review: how-caches-work, round 1

**Verdict: PASS.** Blocking confusions: 0. Non-blocking items listed: 8 (5 slowing, 3 minor).

Read: the page source and phone screenshots 01 to 15 (light). Nothing else.

## Short answer restated (without looking)

A cache is a small, fast copy of answers that are expensive to fetch. It pays
off because a few items get most requests and recently requested items are
requested again, and the price is that a copy can be out of date and that
something must be thrown out when it is full. The fraction of requests it
answers (the hit ratio) is work the store behind stops doing, so the store can
end up too small to cope if the cache empties.

This matches the page.

## Arithmetic redone

| Claim on the page | My working | Agrees |
|---|---|---|
| h = 0.90, hit 1 ms, miss 51 ms: 6 ms | 0.9 + 5.1 = 6.0 | yes |
| h = 0.99: 1.5 ms | 0.99 + 0.51 = 1.5 | yes |
| h = 0: 51 ms against 50 ms with no cache | 0 + 1 × 51 = 51 | yes |
| 1,000/s at 90% leaves 100/s; at 99% leaves 10/s | 1,000 × 0.1; 1,000 × 0.01 | yes |
| 99% to 98% doubles the store's load | 10 to 20 per 1,000 | yes |
| Chart: 1,000 / 500 / 100 / 50 / 10 | 1,000 × (1 − h) for each | yes |
| 1% miss ratio: empty cache multiplies load by 100 | 1 ÷ 0.01 | yes |
| Stampede: 10/s for 3 s is 30 recomputations | 10 × 3 | yes |
| 17,000 against 1,300 is about 13 times | 17 ÷ 1.3 = 13.08 | yes |
| Self-check 2: 100/s, then 400/s, four times | 2,000 × 0.05; 2,000 × 0.20 | yes |

A different ratio, from the page alone: h = 0.95 gives 0.95 + 0.05 × 51 =
3.5 ms, and 50 requests in every 1,000 reach the store. The formula and its
worked example are enough to do this.

## Mechanisms: can I say who does what, when, and what is not prevented?

| Mechanism | Who, what, when | What it does not prevent | Followed? |
|---|---|---|---|
| LRU eviction | The cache, when full and admitting a new entry, removes the entry whose last use is oldest (tail of a list; reads move entries to the head) | Not stated, minor | yes |
| LFU eviction | The cache counts uses and removes the lowest count | Stated: stale popularity keeps its place; counts cost memory | yes |
| Redis sampling | Redis, at eviction, picks a few random keys and removes the longest idle | Stated: victim may not be the oldest overall | yes, one gap (item 3) |
| TinyLFU admission | When full, the usual rule names a victim; the newcomer gets in only if it was requested more often lately | Stated in "Going deeper": a sparse newcomer is shut out | mostly; the counter table is asserted (item 1) |
| TTL | Whoever writes the entry sets a lifetime; after it, a read is a miss | Stated: does not guarantee fresh, caps the age | yes |
| Delete on write | The writer updates the store, then deletes the entry; the next read refills | Stated: the stale-set race, in three steps | yes |
| Lease (stale set) | Cache server gives the reader a token on a miss; a delete cancels it; a save with a cancelled token is refused | Stated: does not keep the entry fresh | yes |
| Write through | Every write updates store and cache | Costs listed | yes, one gap (item 6) |
| Coalescing | One pending fetch per uncached key; others wait for its result | Stated: only inside one process or one cache | got there by guessing (item 2) |
| Lease (stampede) | Cache server hands out the refill token at most once per 10 s; others wait and retry | Not stated | yes, one tension (item 4) |

## Blocking confusions

None. Every mechanism from the top through "How it fails" can be followed, and
no step needed for the three learning goals is missing.

## Non-blocking confusions (the eight most useful, in order of value)

| # | Section | Exact words | What I did not understand | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | When full, the cache guesses | "Each key is hashed several ways, each hash picks one counter to raise, and the smallest of a key's counters is its estimate." | What happens is stated; why is not. Nothing says the counters are shared between keys, so I could not see why there are several, why the smallest is the right one, or how this answers the LFU weakness given three paragraphs earlier ("the counts cost memory"). This is the one place on the page that is asserted and not explained. | slowing (closest to blocking) | Add one or two sentences: the table has far fewer counters than keys, so keys share them; a shared counter can only read too high, so the smallest is the closest. Say that this is what makes the counts cheap. Or cut the paragraph down to "it keeps approximate counts in a small table that fades over time". |
| 2 | Many requests miss one key at once | "Coalescing: the caller decides." then "MDN ... describes a shared HTTP cache doing it" | "The caller" is never identified (the application process that calls the cache, I guessed), and the only example is a cache doing it, not a caller. The mechanism itself is one phrase, "one pending request for each uncached key"; I had to infer that the process remembers which keys have a fetch in flight and makes later requests wait for that result. | slowing | Say who and how in one sentence: the program that missed keeps a note of keys being fetched, and a second request for the same key waits for the first fetch. Then give the HTTP cache as a second place the same idea appears. |
| 3 | A few items draw most requests | "The other is that the favourites change over time." and later "Soonest is likeliest." | The short version and self-check 1 name the two patterns as skew and recency. Here the paper's second pattern is "favourites change", and recency arrives a paragraph later as something else. I ended with three candidates for "the two patterns" and no sentence linking shifting favourites to "recent ones come back". | slowing | Name the two patterns in the same words as the short version, then say the link: because favourites shift, what was asked for recently is the better guide than what was popular long ago. |
| 4 | A copy goes stale / Many requests miss | "On a miss, the cache server gives the reader a token tied to that key." against "gives out the token to refill a key at most once every 10 seconds" | The first description reads as every missing reader getting a token; the second says most do not. I had to work out that the second is an added limit on the first. Also unstated: what the lease does not prevent in the stampede case (a holder that is slow or dies; presumably the 10 seconds runs out and another reader gets a token). | slowing | In the stampede bullet, say this is the same token as above with a rate limit added, and add one sentence on what happens if the token holder never saves. |
| 5 | What it costs / hit ratio example | "counts three trips for a miss: ask the cache, query the store, write the cache. At a hit ratio of zero, our example averages 51 ms" | The example's 51 ms is two trips (1 ms lookup + 50 ms query). The sentence right before it says a miss is three trips. I stopped to check whether 51 should be 52. | slowing | Either say in the example that the write-back is not counted (or happens after the answer is returned), or make the miss 52 ms and redo the three results. |
| 6 | A copy goes stale | "Writing through ... each write is two trips" | Deleting on write is also two trips per write (store, then delete), so this cost does not distinguish the two. The page also never says why one would delete and not simply update, which is the first question I had. | minor | One sentence on the difference: delete leaves the refill to the next reader, write-through puts the new value in at once; drop or qualify "two trips" as a cost peculiar to write-through. |
| 7 | When full, the cache guesses | "Redis keeps no true LRU order ... removes the one among them that has been idle longest." | If it keeps no order, how does it know which is idle longest? I assumed a last-used time stored on each key, but the page does not say, and "it costs more memory" then sounds contradictory. Same paragraph family: the page never says what happens to a TinyLFU newcomer that loses (I assume the answer is returned but not cached). | minor | Add "each key carries the time of its last use; what Redis avoids is keeping all keys sorted by it". Add "otherwise the newcomer is not stored". |
| 8 | Rough numbers | "25% to 40% of documents drew 70% of requests" | The headline claim is "a few items draw most requests". A quarter to two fifths of the documents is not a few, and no comment reconciles the two. Related small terms on the same theme are in the list below. | minor | Add a clause saying this is the mild end of skew (α under 1), or pick a figure that shows the "few". |

## Terms used before or without explanation

- "dear" (short version, In plain words): means costly; understood, but it is an unusual word to carry the first sentence for a reader whose first language may not be English.
- "web proxies", "traces" (first How it works subsection): not explained.
- "the DNS answers of step 9" and "Step 12 met it under writes": steps 9 and 12 are referred to by number; "Before you read" lists pages by title and only step 14 by number, so I could not tell which listed page is step 12, and step 9 is not listed at all.
- "a cache of memory address translations": named, not explained. It did not stop me.
- "cluster" (Rough numbers, cold cache): not explained.
- "modal behaviour": explained in the same sentence, but "trouble starts when the mix shifts" does not say what trouble until "How it fails".
- "origin", "LRU window" (Going deeper): not explained.
- "1/i^α": readable on the phone as typed, with a caret. Fine for a programmer.

## Check yourself: my answers before opening

1. Requests are uneven: a few items get most of them, and something just asked for is likely to be asked for again. It trades freshness for speed. **Matches.**
2. Before: 2,000 × 0.05 = 100 a second. After: 2,000 × 0.20 = 400 a second, four times as much. **Matches.**
3. A stampede: when the entry expires, every request arriving in the two seconds of rebuild misses and runs the same query. Coalescing in the calling process, or a lease from the cache server, lets one request rebuild while the rest wait. **Matches.**

Note: the second learning goal says "work out average response time", but no
question asks for one. Question 2 could ask for the average at both ratios.

## Pictures

1. **Read flowchart (screenshot 02).** A read arrives; a hit returns the copy; a miss asks the store, saves a copy, returns the answer. Fully readable at phone width. Agrees with the text. It shows two steps on the miss side after the lookup, which is the "three trips" of "What it costs", not the two-trip 51 ms of the example (item 5).
2. **Bar chart of store load (screenshots 03 to 04).** Requests reaching the store per 1,000 at 0, 50, 90, 95, 99% hits, with a bracket "From 90% to 99%: a tenth of the work". Readable; values printed beside bars; the 99% bar is a sliver but the number carries it. Agrees with the text and with my arithmetic.
3. **Stampede timelines (screenshot 09).** Top: overlapping dashed three-second queries starting every half second, "every fifth request is drawn", all 30 query the store. Bottom: one solid bar from 0 to 3 s, other requests as lines waiting until 3 s, "30 requests, 1 query". Readable, including the small grey notes. Agrees with the text. Two small mismatches with the words: the top panel shows every refill taking exactly 3 s while the text says the load slows each one; the bottom panel shows waiters holding until the answer lands, while the lease text says they are told to wait briefly and retry. Neither misled me.

No picture is blank or unreadable in the screenshots.

## Where I would have stopped

At the end of "How it fails" (the Slack incident). What I had by then was
complete for the three stated goals and, as far as the page lets me judge,
consistent with itself: the arithmetic checks, and each failure follows from
the load formula earlier. A hurried reader would stop after the bar chart; that
reader has the trade and the load arithmetic but no staleness or stampede.

## Layers

Everything down to and including "How it fails" could be followed, with the
re-reads listed above. "Caches sit at every layer" is a list with no mechanism
and could be skimmed without loss. "Going deeper" did not lose me; "origin" and
"a small LRU window in front" needed a guess.

## The three changes that would help most

1. Explain the TinyLFU counter table (shared counters, so the smallest is the best estimate, and that is why it is cheap), or cut it to one plain sentence.
2. In the coalescing bullet, say who "the caller" is and what it actually does with the second request for a key, before the HTTP cache example.
3. Use one consistent pair of names for the two request patterns, and link "favourites change" to "recent ones come back"; and reconcile the 51 ms miss with the "three trips" sentence beside it.
