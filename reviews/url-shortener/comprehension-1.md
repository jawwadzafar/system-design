FAIL

Round 1, `content/cases/url-shortener.md`. One blocking confusion (step 3, the retry paragraph). Separately, the drill leaks answers through parts of the page that are visible before anything is opened.

A limit on this review: I read the Markdown source, answers included, before the closed screenshots. My "attempts" were therefore not blind. The notes on whether each prompt is answerable come from checking what the prompt and the visible page supply against what the answer uses.

## Short answer restated

Give each link a random 8-character code, unique in one relational database with replicas, and answer a click with an uncached 302 found in server memory, then a shared cache, then a replica or the primary. The short cache lifetimes add up to under a minute while the primary is answering, and clicks are counted afterwards through a log.

## Prompts: answerable, and given away?

| Step | Answerable from what is visible? | Given away? |
|---|---|---|
| 1 promises | Yes. | No. |
| 2 size | Yes. All inputs are there. | No. |
| 3 codes | Mostly. No target is set for how often a guess may succeed, so "its length against 1,000 guesses a second" has no pass mark. | Yes. The closing note under Sources says "the choice of 8 characters". "Encoding is not encryption" rules out counting. |
| 4 store | Partly. Nothing visible in the brief or prompt mentions two data centres, and the answer is built on them. | Partly. Check yourself 3 says "one data centre". The closing note says "replication and promotion rules". |
| 5 redirect | Yes. | Yes. Sources shows "302; clicks after the response" and "Default lifetimes for 301, 302 and 404". "What you can do now" points at it too. |
| 6 click path | Yes for the path. The exact lifetimes depend on the minute, which the step 6 prompt does not mention. | Yes. Check yourself 2 names "the shared cache lifetime". Sources shows "heartbeat, lifetimes" and "Coalescing, negative caching, testing an empty cache, shedding load". |
| 7 end a link | Yes. | Partly. "Add up every copy on a read path" gives the method, and Sources shows "the 60-second budget". |
| 8 counting | No, not for the sizes. The answer's 42 GB and 800 GB need "hours for a week" and "days for 400 days", which appear only inside the answer. "A stored count" is also unclear before opening. | Partly. "Each in 3 different hours" says to keep hourly rows. "Clicks after the response" (Sources) gives the rest. |
| 9 abuse | Yes. | Yes. The prompt's "20 million different links clicked a day" announces "recheck only clicked links". Sources shows Web Risk and "no response-time promise". |
| 10 second region | Thinly. Nothing says where users are or what must survive. It also has no matching question in "Your turn". | No. |
| Whole design | Yes. | No. |

Opening one step also gives away later ones. Step 3 reveals data centre B, the replica rule and caching. Step 5's last alternative reveals step 6's shared cache, its 45 seconds and the whole 55-second sum.

## Confusions

| # | Section | Words | Problem | Severity |
|---|---|---|---|---|
| 1 | Step 3 | "A retry must not tell the owner..." to "the primary alone is enough. Write nothing to any cache" | It relies on data centre B, a replica rule, a row "version" and a cache, none of which exist yet. "Once step 4's rule is dropped" reads as if a rule I have not met will certainly be dropped. "Repeating the request could keep a blocked link alive" cannot be worked out here. I could not follow the paragraph. | blocking |
| 2 | Step 3 | "The share in use is the chance that a random guess opens somebody's link" then column "Guesses per hit" | The sentence defines a share, and the table shows its inverse without saying so. | slowing |
| 3 | Step 3 | "n² ÷ (2 × N) matching pairs" | The formula is asserted. n and N are not named. | slowing |
| 4 | Step 4 | "If only one can be reached, promoting it may lose confirmed writes" | I had to reconstruct why: the write may be only on the other one. | slowing |
| 5 | Step 4 | "A person may drop the rule, after taking B's redirect servers out of service" | No reason is given for removing B's redirect servers first. The paragraph packs four cases together. | slowing |
| 6 | Step 5 | "cutting step 6's shared cache from 45 seconds to 15: 5 + 15 + 5 + 30 = 55" | None of the terms in the sum has been introduced. | slowing |
| 7 | Step 6 | "plus 45 seconds", "5 seconds", "more than 5 seconds old" | The numbers are stated with no reason. The reason is in step 7. | slowing |
| 8 | Step 6 | "That one write does not wait for B... So a lost B does not make A's replica look stale" | I had to re-read: the link is that a heartbeat waiting for B would stop when B is lost. | slowing |
| 9 | Step 7 | "Its stamp ends 45 seconds after a time taken before the commit" | Why before the commit rather than at the cache write is not said. | minor |
| 10 | Step 7 | "keeping it out of the shared cache" | Server memory is not mentioned here. Does it keep the stale row? | minor |
| 11 | Step 8 | "row updates still equal clicks, so load-test that" | No rate to test to, and no kind of store is named for counts beyond "a database of their own". | slowing |
| 12 | Step 9 | "found flaws in 22 of the 88" | "Flaws" of what kind? I cannot tell how parsing the address addresses them. | slowing |
| 13 | Your turn and steps | Question 7 is counting, 8 is deletion | The steps have them as 8 and 7, and there are 9 questions for 10 steps. Comparing my paper to the answer took hunting. | minor |
| 14 | Step 10 | "so make those wait for it" | "Those" and "it" took a second read. "Region" versus "data centre" is never explained. | slowing |
| 15 | Going deeper, 100x | "about 1 GB a second going out" | No response size is given, so I cannot reproduce it. | minor |

## Terms used before or without explanation

- Data centre B, replica rule, "version" (used in step 3, introduced in step 4 or later).
- Cache lifetimes and server memory (step 5, introduced in step 6).
- Base 62 (guessable only).
- Idempotency key (link only, and not in "Before you start").
- Load balancer (link only, not in "Before you start").
- Region (step 10).
- Atomic step, evicted, hot row (guessed from ordinary programming knowledge).

## Check yourself

Not a blind attempt, as noted above.

1. Lagging replica (5 s by heartbeat), shared cache (45 s), server memory (5 s), none in browsers or the CDN, and no limit if the primary is unreachable. Matches.
2. No: the worst case becomes 610 s. Add replicas or change the promise. Matches on the main point. The answer's point about delete-on-change and versioned writes is harder and I would not have produced it unprompted.
3. The creation write is not reaching that site's cache, so its servers read a lagging replica and cache "not found". Matches.

All three questions are visible while closed, and 2 and 3 reveal parts of the design (see the table above).

## Pictures

- Click path: a top-to-bottom lookup chain. Readable and clear at phone width. But every "found" leads to "Answer 302, no-store", while step 5 says a deleted, expired or blocked link gets 410 or a warning page. There is also no branch for a code found nowhere.
- Takedown budget: 5 + 45 + 5 with 5 spare. Readable and the best picture on the page. The grey notes are small but legible.
- Whole design: parts and arrows. Readable, though it spans more than one screen. Redirect servers are shown to "look" in the cache but not to fill it. The primary fallback is a footnote with no arrow. "Copies flow right" reads like a note to the artist.
- Length table (screenshot open 04): its rules run past the right edge of the box. The text is still readable.
- No picture was blank.

## Where I would have stopped

On a phone, at the step 3 retry paragraph, or at the latest in step 4's promotion and "Given up" paragraphs. What I had by then (sizing and code length) was complete on its own.

## Layers

There is no section called "How it fails"; I took "Where designs go wrong" as that layer. It is easy to follow. Steps 1, 2, 5, 8 and 9 read well. Step 3's end and steps 4, 6 and 7 are dense. Going deeper did not lose me.

## Three changes that would help most

1. Move the custom-name retry rules out of step 3, to after the store and caches exist, and explain them there. Remove the other forward reference too (step 5's 55-second sum).
2. Keep answers off the closed page: Sources "Used for" lines and the "Our own reasoning" note, the Check yourself questions that name the cache and data centres, and the revealing wording in the step 9 prompt.
3. Give each prompt what its answer assumes: two data centres for step 4, the minute for step 6, count retention for step 8, and a guessing target for step 3.
