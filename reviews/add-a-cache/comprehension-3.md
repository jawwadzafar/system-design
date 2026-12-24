# Comprehension review, round 3 (confirming round): add-a-cache

- Date: 2026-12-24
- Reviewer: a fresh agent following `.claude/skills/comprehension-review/SKILL.md`
- Saw: the skill file, the final page, and eleven light-mode screenshots of
  the page at 390 pixels wide. Nothing else.
- Saved by the orchestrator from the reviewer's reply, unedited apart from this header.

**Verdict: PASS**

No blocking confusion from the top through "How it fails". My restated short answer is right and all three self-check answers matched. There are eight `slowing` points, listed below; the first three matter most.

## Short answer restated (without looking)

Do not reach for a cache first: try to make the slow thing fast, and only add a cache when the same answers are read far more often than they change and a slightly old answer is fine. Start with cache-aside and an expiry time on every entry, and ask whether the database could take the full load if the cache were empty; if not, the system depends on the cache and the database must be protected.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "the cache holds the system up" | "Holds up" also means "delays". On first read I took it as "the cache slows the system down", which is the opposite of the point. The same words are the title of the dashed box in the decision picture. | slowing |
| 2 | The short answer | "the database needs protecting" | Protecting from what, and how? Nothing answers this until "The decision in one picture". | minor |
| 3 | Before you read | "Redis and caching" | "Redis" is an unknown word here. It is optional, so I moved on. | minor |
| 4 | Then: which kind (table) | "The cache fetches on a miss" | Fetches from where? I did not see how a cache would know about my database. | slowing |
| 5 | Then: which kind | "Their cache updates can arrive in the opposite order" | Why would two things sent in order arrive out of order? It is asserted without a reason. I also had to work out that "cache updates" means the replace-with-new-value approach being argued against. | slowing |
| 6 | Then: which kind, against "An entry is wrong and stays wrong" | "A deleted entry cannot be wrong. The next read refills it." | Later the page shows a case where the write deleted the entry, exactly as told, and the cache still ends up wrong (42 against 43). I went back to check whether I had misread the earlier bullet. It reads as a promise that is then broken. | slowing |
| 7 | Where it lives | "such as Redis or Memcached" | Unknown product names. Clearly flagged as examples, so harmless. | minor |
| 8 | The decision in one picture | "multiply your usual database load as shown under "Rough numbers"" | Forward reference: multiply by what? I could not answer question 3 at the point the page asked it. | slowing |
| 9 | The decision in one picture; How it fails | "limit how many requests may reach the database at once" | What happens to the requests over the limit: do they wait, or get an error? How is it done? The hint ("turning away some requests") comes much later, and the "how" never comes. | slowing |
| 10 | What it costs | "shrink the database to match" | I first read "shrink" as "hold less data". It means a less powerful database. | minor |
| 11 | What it costs | "harder to reproduce" | Reproduce what? Presumably a fault while debugging. | minor |
| 12 | Rough numbers | "(Live systems, published in 2013, including time spent in the application's own code.)" | A cryptic fragment. I could not tell whether it makes the figures better or worse than they look. | minor |
| 13 | Rough numbers | "If 5 in every 100 requests miss, the slowest 1 in 100 are almost certainly misses." | Took two reads. I got the logic but not why I should care about the slowest 1 in 100. | slowing |
| 14 | The cache empties and cannot refill | "A routine upgrade of another program on its cache servers caused many of them, one after another, to be swapped for empty ones" | What other program, and why would upgrading it swap a server for an empty one? I got the gist (caches emptied at a busy time) but the mechanism is a blur. | slowing |
| 15 | The cache empties and cannot refill | "Bring traffic back gradually after an outage" | How does one bring traffic back gradually? | minor |
| 16 | An error deletes good entries | "treated a database error as a sign that a cached value was bad" | I could not picture what error, or why software would conclude that. The lesson (keep the old value) was clear. | minor |
| 17 | Going deeper | "everything above 300 is at risk" | At risk of what, exactly? I assume of the empty-cache loop. | minor |
| 18 | Going deeper | "Vendor documentation presents falling back as resilience" | Vendor of what? "Falling back" is used as a known term but was never introduced. | minor |
| 19 | Going deeper | "a token given to a reader that misses" / "Leases also limit stampedes" | "Token" is unexplained. How leases limit stampedes is not said; only a number is given. | slowing |
| 20 | Going deeper | "one simple formula gives the best trade-off … among methods that need no knowledge of the request rate" | The formula is not given, and the last clause lost me. | slowing |

## Terms used before being explained, or never explained

- "cache-aside": used in the short answer with a one-clause explanation; adequate.
- "holds the system up": an idiom, never clarified (see row 1).
- "Redis", "Memcached", "memcache": product names, never explained. The first two are flagged as examples. "memcache" appears in "Going deeper" and "Read or watch next" as if known.
- "application": used alongside "your code" and "server" without saying they are the same thing.
- "permission check": not explained; guessable.
- "ttl": appears in the code before its section, but the page says "explained below", so that is fine.
- "fallback" / "falling back": never defined ("Going deeper").
- "token", "Metastable": never explained ("Going deeper").
- In "Sources" only: "race" ("the wrong-entry race", "the stale-entry race"), "stale set", "delete-on-write", "lazy loading", "cold-caching", "a cache in the request path", "NSDI", "HotOS", "VLDB". None of these appears in the body.

Defined well at first use: cache, hit, miss, entry, hit ratio, index, key, release, TTL, timeout, cache stampede, stale, latency, lease.

## Self-check answers (written before opening the answers)

1. **Mine:** When the same answers are read far more often than they change, a slightly old answer is acceptable, and you have already tried to make the slow thing fast. **Match.**
2. **Mine:** Whether the database can carry about 20 times its usual read load (95% hits means 1 in 20 reaches it now). If not, do not empty it all at once: restart a few servers at a time, or limit what reaches the database. **Match.**
3. **Mine:** The empty-cache loop. Everything misses, the database overloads, requests time out, and a timed-out request saves nothing, so the cache never refills. Turn away some traffic until it does. **Match.**

One caution on question 1: the decision picture's "three questions" are not the same three things as the short answer's three conditions. The picture drops "fix the slowness first" and adds the database-load question. I answered from the short answer, but a reader who remembers the picture could give a different three.

## Pictures (as rendered at 390 px, light mode)

- **Hit/miss flowchart ("A read arrives").** Shows a read checking the cache: a hit returns fast; a miss goes to the database, saves a copy, then returns. Readable, with small but legible text. It is tall, so it took more than one screen.
- **Pattern table.** Readable. Three narrow columns make the rows tall, with nothing cut off.
- **Pseudocode block.** Fits the width with no sideways scrolling.
- **"The decision in one picture".** Three questions in a column with "no" exits to "Do not cache" and two outcome boxes. Clear, and the best picture on the page.
  - The title "It holds the system up" in the right-hand box runs into the dashed border; the "p" touches it.
  - The solid blue and dashed brown borders are not explained, though I guessed "fine" and "warning".
- **Bar chart "If the cache empties, database load is multiplied by".** Five bars from 2× at 50% to 100× at 99%. Instantly readable, and the labelled values make it work without an axis. The footnote "1 ÷ (1 − hit ratio)" needs the ratio as a fraction, which is not said, but the bars carry the point.
- **Empty-cache loop.** Four boxes down, with a dashed red arrow back up labelled "So the cache stays empty and it goes round again". Clear and readable; the caption "The loop keeps going after the cause is gone" is the key sentence and lands well.
- **Sources table.** Readable but about two and a half screens of three narrow columns. Tedious on a phone.

## Where I would have stopped

- **First natural stop:** after "The decision in one picture", about four screens in. What I had by then was complete and, as far as I can tell, true: whether, which kind, where, an expiry, and the database question. The gap was that I could not yet answer question 3 or say what "protect the database" means.
- **Likely actual stop on a phone:** the end of "How it fails". I had no reason to go on to "Going deeper", which is labelled for experienced readers.

## Layers

- **Top through "How it fails":** I could follow everything. The slowing points cost re-reads, not understanding.
- **"Going deeper":**
  - The first two items (latency or capacity cache, fallback) I followed.
  - "Cache-aside or read-through under failure" I followed and found useful.
  - The lease paragraph lost me at "token" and at how it limits stampedes.
  - "Refreshing early at random" lost me at "among methods that need no knowledge of the request rate".
  - The write-through note was fine.

## Front matter and Sources

- **Front matter:** nothing confusing. `minutes: 11` feels low for the full page with its tables.
- **Sources, internal process showing:**
  - "full text read (completed by the fact checker in round 2)" means nothing to a reader.
  - "charts not seen" raises a doubt without resolving it.
  - "The research notes and review reports for this page are kept in the project repository" points somewhere a reader cannot go.
- **Sources, vocabulary:** the section uses words the body never does (listed under terms above). "The stale-entry race" and "stale set" refer to what the body calls "An entry is wrong and stays wrong", and I had to guess that.
- **"We did not watch any video"** sits oddly under a section headed "Read or watch next" that offers a talk link.

## The three changes that would help most

1. **Reconcile "A deleted entry cannot be wrong" with "An entry is wrong and stays wrong".** As written, the page promises that delete-on-write is safe and then shows it failing, with no signpost between the two.
2. **Make "protect the database" and question 3 answerable where they are asked.** At the decision picture I knew neither what to multiply by nor what limiting requests means in practice, including what happens to the requests over the limit.
3. **Remove the double meaning of "holds the system up"** in the short answer and the decision picture, and say why two cache updates can arrive in the opposite order. Both made me stop and guess at the two most important points of the page.
