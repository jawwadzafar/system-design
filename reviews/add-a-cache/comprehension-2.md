# Comprehension review, round 2: add-a-cache

- Date: 2026-12-24
- Reviewer: a fresh agent following `.claude/skills/comprehension-review/SKILL.md`
- Saw: the skill file, the revised page, and eleven light-mode screenshots of
  the page at 390 pixels wide. Nothing else.
- Saved by the orchestrator from the reviewer's reply, unedited apart from this header.

**Verdict: PASS** (no blocking confusion from the top through "How it fails"; 13 slowing points and several minor ones listed below)

Reviewed as the basics-only reader, from the page source and the eleven 390-pixel light-mode screenshots only. Facts were not checked.

## Short answer restated (without looking)

Do not reach for a cache first: fix the slow thing, and only add a cache when the same answers are read far more often than they change and slightly old answers are fine. Start with cache-aside (code asks the cache, and only asks the database on a miss), put an expiry on every entry, and check whether the database could cope alone if the cache were empty, because if it could not, the database needs protecting.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "the database needs protecting" | Protecting from what, and how? It is only answered much later. I carried the question, which is tolerable in a summary. | minor |
| 2 | Before you read | "Redis and caching" | "Redis" is a product name I do not know; it is not explained until "Where it lives". | minor |
| 3 | In plain words | "A read arrives" (diagram), "repeated reads" | "Read" as a noun is never defined. I guessed it means a request that fetches data. | minor |
| 4 | First: whether | "still slow, or expensive to make bigger, after that" | What does making "the thing behind it" bigger mean? I guessed a bigger database machine. | slowing |
| 5 | Then: which kind | "Your cache product offers it" | "Cache product" appears before I have been told a cache is a separate product you install; that comes in "Where it lives". | slowing |
| 6 | Then: which kind | "a read straight after a write must be fresh" (write-through row) | I could not see why this distinguishes write-through. Later the page says the delete in cache-aside "is what lets people see their own changes straight away". So both seem to give fresh reads, and I do not know when I would pick write-through. | slowing |
| 7 | Then: which kind | "Writes it has confirmed can be lost" | Had to re-read to work out that "it" is the cache and "confirmed" means it told the client the write succeeded. | minor |
| 8 | Then: which kind | "Some documentation uses "write-through" differently..." | I have just been told to use cache-aside; I do not know why I need this aside, and it made the table feel less reliable. | minor |
| 9 | Then: which kind | "If two writes overlap, their cache updates can land in the opposite order to their database writes, and the older value stays." | Took three reads. There is no worked example here, unlike the 42/43 example later. I got it only by inventing my own. | slowing |
| 10 | Then: which kind / How it fails | "A deleted entry cannot be wrong." then later "An entry is wrong and stays wrong" | The two rules read as if they make cache-aside safe. Then a later section shows it still going wrong with both rules followed. Nothing at the rules warns me a gap remains. | minor |
| 11 | Where it lives | "each release briefly sends more load", "survives releases of your code" | "Release" is never defined. I guessed: putting out a new version of the code, which restarts servers. | slowing |
| 12 | How entries stay fresh | "We found no trustworthy rule for choosing the value." | I am left with no sense of scale at all. Seconds? Hours? Days? One example would let me act. | slowing |
| 13 | How entries stay fresh | "how old an answer your readers can accept" | "Readers" is ambiguous: readers of this page, or users of my application? Elsewhere "readers" means users ("Some readers will see old data") and, in "Going deeper", a request ("a reader that misses"). | minor |
| 14 | The decision in one picture | "It holds you up" (box in the picture) | The idiom has two meanings; on first read I took it as "it delays you". The short answer's "holds the system up" is clearer. | slowing |
| 15 | The decision in one picture | Question 3 itself | The picture asks whether the database could carry the full load, but nothing here tells me how I would find out. The means ("Rough numbers" arithmetic, "Test with the cache switched off") come later and are not pointed to. | slowing |
| 16 | The decision in one picture | "and refill it gradually" | How do you refill a cache gradually? The matching defence later says "Bring traffic back gradually", which is a different-sounding thing. I could not tell if they are the same. | slowing |
| 17 | Rough numbers | "Suppose the cache takes 1 ms and the database 50 ms... the average is 6 ms" | The page never says the comparison is 50 ms without a cache. I inferred it. | minor |
| 18 | Rough numbers | "includes time spent in the application's own code" | I do not know why this matters or which way it shifts the figure. | minor |
| 19 | Rough numbers | "Dropping from 99% hits to 98% doubles the load" | Correct once I worked out misses go from 1 in 100 to 2 in 100, but the page does not say so; I had to stop and do it. | slowing |
| 20 | Many requests miss at once | "let one request rebuild the entry while the others wait for its result" | I understand the idea but have no notion how requests would know about each other. Reads as something I could not do. | slowing |
| 21 | Many requests miss at once; An error empties the cache | "serve the old value while one request refreshes it"; "keep serving the old value" | The TTL section said that after expiry "the cache discards the entry". So where does the old value come from? This reads as a contradiction. The nearest thing to blocking on the page; I continued by assuming the entry can be kept somehow. | slowing |
| 22 | The cache empties and cannot refill | "turning away some traffic" | "Traffic" is not defined; guessed it means incoming requests. | minor |
| 23 | The cache empties and cannot refill | "A routine upgrade of another program on its cache servers caused them to be swapped for empty ones" | Re-read twice. Which program, and why would upgrading it swap the servers? I took away only "cache servers were replaced with empty ones at a busy time", which is enough. | slowing |
| 24 | The cache empties and cannot refill | "limit how many requests may reach the database at once" | What happens to the requests over the limit? I assume they are refused, but it is not said. | minor |
| 25 | An entry is wrong and stays wrong | "nothing will correct it" | Would the next write to that value not delete the entry again? "Nothing" seems too strong; I think it means "nothing until someone writes again". | minor |
| 26 | An error empties the cache | "treated a database error as a sign that a cached value was bad" | I do not see why software would connect the two, so the story feels thin. I got the moral (do not delete on error). | slowing |
| 27 | Going deeper | "Latency cache" | "Latency" is never defined. Guessed "delay" from "makes things faster". | slowing (does not count against pass) |
| 28 | Going deeper | "unlimited fallback", "resilience", "Vendor documentation" | "Fallback" only half explained by the heading. I followed the conclusion, not the argument. | slowing (does not count) |
| 29 | Going deeper | "the stale-entry race" | "Race" is never defined; I had to connect it to the 42/43 section myself. | slowing (does not count) |
| 30 | Going deeper | "among methods that need no knowledge of the request rate" | Lost me. | expected in this layer |
| 31 | Check yourself, Q3 | "A brief database fault has been fixed... the cache is nearly empty" | The loop picture says the cache is emptied by "a restart, release or fault". The page does not spell out how a database fault empties a cache (I guessed: entries expire during the fault and cannot be refilled). | minor |

## Terms used before explained, or never explained

- **read** (as a noun): never defined.
- **Redis**: named in "Before you read"; identified as a cache product only in "Where it lives".
- **cache product**: used in the table before the idea of a separate cache system is introduced.
- **release**: never defined.
- **load**: never defined (guessable).
- **traffic**: never defined.
- **capacity** ("database capacity", "monitoring, capacity and upgrades"): never defined.
- **stale**: bolded in "Stale answers" and glossed only by the next sentence; adequate, but used again later as if known.
- **ttl**: used in the pseudocode with a forward reference ("explained below"); acceptable.
- **timeout**: defined in place. Fine.
- **latency**, **fallback**, **race**, **token**, **request rate**, **idealised**: "Going deeper" only; never defined.
- Sources section only: **lazy loading**, **cold-caching**, **stale set**, **delete-on-write**, **NSDI**, **HotOS**, **VLDB**.

Defined well at first use: cache, hit, miss, entry, hit ratio, cache-aside, index, key, TTL, cache stampede, lease.

## Check yourself: my answers before opening

1. *When should you add a cache?* When the same answers are read far more often than they change, slightly old answers are acceptable, and you have already tried to make the slow thing fast. **Matches.**
2. *95% hit ratio, about to restart empty; check first?* Whether the database can take the full load alone: at 95% hits it normally sees 1 in 20 reads, so it would get 20 times its usual load. If it cannot, restart a few cache servers at a time or limit requests. **Matches**, including the 20 times figure (the chart has a 95% bar, which helped).
3. *Fault fixed, site still down, cache nearly empty?* The empty-cache loop: everything goes to the database, it overloads, requests give up, requests that gave up save nothing, so the cache stays empty. Turn away some traffic until it refills. **Matches.**

## Pictures at phone width

1. **Read flow (hit or miss)**. Shows a read arriving, the question "Is the answer in the cache?", and two paths: hit returns fast; miss asks the database, saves a copy, returns. Fully readable; text is small but legible. It repeats the paragraph above it exactly, which is what I wanted.
2. **Three questions**. Shows the decision as three yes/no questions with two "Do not cache" exits and two outcomes. Readable at 390 pixels, numbered, bold yes/no labels. Problems: the "It holds you up" wording (confusion 14); the dashed orange border on that box is presumably a warning but nothing says so.
3. **Bar chart, load if the cache empties**. Shows the load multiplier at 50, 80, 90, 95 and 99 percent hit ratio (2, 5, 10, 20, 100 times). The clearest picture on the page; title states the point, every bar is labelled, the "Derived... Not measured" note is honest and legible. I could read it with no surrounding text.
4. **Empty-cache loop**. Shows the cache emptied, every request going to the database, overload and giving up, nothing saved, and a red dashed arrow back to the second box labelled "So the cache stays empty and it goes round again". Readable, and it made the hardest idea on the page click. The small caption under it duplicates the sentence that follows.

No picture needed zooming. The comparison table in "Then: which kind" also fits the width, though its narrow columns run to about one and a half screens.

## Where I would have stopped

Honestly, on a phone with interruptions: at the "Then: which kind" table. It offers four patterns when the short answer already told me which one to use, and it is the densest stretch on the page. Had I stopped there, what I had (short answer, plain words, the two conditions, "make the slow thing fast") was complete and, as far as I can tell, true; I would have missed TTL detail and all failure modes, but the short answer had already warned me about the empty cache.

If I pushed past the table, the next natural stop is after "The decision in one picture", which works as a full summary.

## Layers

I could follow everything down to and including "How it fails", with the re-reads noted. "How it fails" is the strongest part: each failure is a short story with a defence. "Going deeper" lost me partly at "latency cache" (term), mostly at "unlimited fallback", and fully at the last sentence of "Refreshing early at random". It is labelled "For readers with more experience", so I did not feel cheated.

## Front matter and Sources

- Front matter: nothing confusing if shown. The summary agrees with the short answer. "minutes: 11" feels right for the body down to "Check yourself", but the Sources table adds roughly three more phone screens.
- "Read or watch next": nothing in the list is actually offered to watch with confidence; the one talk carries "we read its slides and have not watched the video". Honest, but odd under a heading that promises watching.
- Sources: the column heading "Access" is a strange word for "how much we read". "charts not seen" made me wonder what I was missing. Conference abbreviations and terms like "lazy loading", "cold-caching" and "stale set" appear nowhere else on the page. "The research notes and review reports for this page are kept in the project repository" points me somewhere with no link. None of this harms comprehension of the page proper; the "Our own reasoning" list is clear and I trusted the page more for it.

## The three changes that would help most

1. **Resolve the "serve the old value" contradiction (confusion 21).** The page says an expired entry is discarded, then twice offers serving the old value as a defence. A reader cannot reconcile these.
2. **Lighten or repair "Then: which kind" (confusions 5, 6, 8, 9).** "Cache product" arrives before the idea of a separate cache; the write-through row does not say what it gives that cache-aside's delete does not; the overlapping-writes rule has no example. This is also where I would have stopped reading.
3. **Make question 3 answerable and consistently worded (confusions 14, 15, 16, plus 12).** Say at the decision picture how a reader would find out whether the database can carry the full load, fix "It holds you up", and make "refill it gradually" agree with the later defence. Giving any sense of scale for a TTL belongs to the same problem: the page tells me what to decide but not how to start.
