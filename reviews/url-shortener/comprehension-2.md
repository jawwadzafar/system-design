PASS

# Comprehension review, round 2: A URL shortener

No blocking confusion from the top through "Where designs go wrong" (the page's
"How it fails"). There are several slowing ones. The most important: step 10
never says whether to add the second region, and the step 6 answer gives away
step 7.

## Short answer, restated

Make random 8-character codes, keep them under a unique key in a relational
primary with replicas across two data centres, and answer each click with an
uncached 302 from server memory, a shared cache or a replica. Keep the copy
lifetimes short enough to add up to under a minute, count clicks afterwards
through a log, and accept that the minute fails when neither a fresh replica nor
the primary can be reached.

## Drill: prompts, blind attempts and leaks

The closed screenshots were read first, and the design was attempted before any
answer or the Markdown.

| Prompt | Answerable? | My blind attempt | Visible giveaway |
|---|---|---|---|
| 1 promises | Yes | Public links, anonymity, code reuse, same URL twice | None |
| 2 size | Yes | 40 and 3,800 a second, five times at peak, 3 TB. Matched | None. "What is hard" gets only one closing line in the answer |
| 3 codes | Yes, with the step's target. The "Your turn" version has no target, so length there is a free choice | Random, 8, unique constraint. Matched | None |
| 4 store | Yes | Primary and standby in the other data centre. Close | None |
| 5 redirect | Yes, for someone who knows HTTP | 302, not stored. Matched | None |
| 6 click path | Yes. The heartbeat was beyond me, which is fair for a worked answer | Cache under a minute, local copy for the hot link. Broadly matched | Minor: "any copies you keep" assumes a cache |
| 7 end a link | Yes | Sum of lifetimes. Matched in part; I missed the unlimited case | Nothing while closed. But the **step 6 answer** has "Budget the minute" with the whole 5 + 45 + 5 sum, so opening step 6 answers step 7's "prove the minute" |
| 8 counting | Yes | Events to a log, added up later. Matched | Minor: the prompt's "click record" and "stored count" suggest the design. The step 6 figure's "Then note the click" also does |
| 9 abuse | Yes | | None |
| 10 second region | Yes, but the answer does not reply to it (below) | Not yet | None |

Visible while everything is closed, lower on the page, and mild:

- "What you can do now": "Size a short code from how many links you will store
  and how often guesses should succeed" is the method for step 3.
- "Read or watch next": "why code length is a security choice", "a very small
  number issuer", "what a cache does to you when it fails".
- Sources: "What encoding does not hide" hints that encoded counters are
  rejected.

None of these states a number or a chosen design. The fold titles give nothing
away.

The "Your turn" list also lacks the givens that appear only at the steps (the
3,000-link target, 5,000 clicks a server, the retention and byte sizes). A
reader doing the 45 minutes first solves a looser problem than the one answered.

## Confusions

| Section | Words | What I did not get | Severity |
|---|---|---|---|
| The brief | "each brings 100 clicks a month in total traffic" | Per link for ever, or total monthly clicks equal to 100 times that month's new links? Only step 2 settles it | slowing |
| Step 3 | "The share in use ... Turned round, it is the guesses needed" | Had to re-read to see "one divided by the share". The table also does not say it assumes 6 billion links | slowing |
| Step 3 | "n² ÷ (2 × N) matching pairs" | Asserted formula. I took it on trust | minor |
| Step 4 | "with no falling back if that is slow" | Falling back to what? | minor |
| Step 4 | "Stop both B replicas taking its changes" | First parsed as "stop both replicas, which are taking its changes" | slowing |
| Step 4 | "take its whole site out of service" | "Site" means data centre, a new word for it | minor |
| Step 4 | "reapply recent blocks from the takedown reports" | What happens to the lost new links and name claims? | minor |
| Step 4 | "The cost is 3 TB, kept four times, with slow restores and schema changes" | Cost of what, and are both restores and schema changes slow? Reads as a fragment | slowing |
| Step 6 | "Both caches use cache-aside" | It follows "Each data centre has its own shared cache": both data centres' caches, or memory and shared? | slowing |
| Step 6 | "a scanner that never repeats a code gets past" | Past to where? | minor |
| Step 6 | "Alternative: an edge key-value store ... Cloudflare says" | No "it wins when" or "it loses because", unlike every other alternative. "Workers KV" is never introduced | slowing |
| Step 7 | "A retried request for a custom name" | This is about creation, inside "ending a link". I thought I had missed a heading | slowing |
| Step 8 | "Our worker can write as often, but it merges ... no row is hot" | Very compressed. "Write as often" as what? "Hot row" is not explained | slowing |
| Step 8 | "Keep them 30 days" | Why keep raw events at all? | minor |
| Step 10 | "A second brings clicks nearer ... Later, keep one place that writes" | **The prompt asks whether, and there is no yes, no or "not yet", and no reason to wait.** I inferred "not now" from "Later" | slowing, close to blocking |
| Step 10 | "survives the loss of the first" and "one place that writes" | How does it survive if only the first writes? Promotion is only hinted at. "Asks home" is not introduced | slowing |
| Whole design figure | arrow from Click log to Click counts | Unlabelled, and the worker named in step 8 is missing. No server memory, and the primary fallback is a footnote with no arrow | minor |
| Where designs go wrong | "only cached values were served" | What should I do about it? The other items give a defence | slowing |
| Where designs go wrong | "Treating a quiet link as dead" | A story with no stated advice; the heading has to carry it | minor |

"Going deeper" (does not count): "the single database is what gives way" names
no number that breaks it. In the colleague's objection, "requests queued ...
served one at a time" assumes I know what request collapsing is.

## Terms used before explained, or never explained

- "region": in "Your turn" 10, step 4 and step 10's prompt; defined only inside
  step 10's answer.
- "takedown": used in step 4, made concrete in step 7. Minor.
- "Workers KV": never explained.
- "hot row" (step 8), "home" (step 10): never explained.
- "request collapsing": only in the source list; the idea is not explained where
  it is used (Going deeper).

## Check yourself

This was not a clean blind test. I saw the three questions in the closed
screenshots, but did not write answers to them before opening the answers, so I
cannot claim a match. What I can report is whether the page supplies each one.

1. Supplied: replica lag, shared cache and server memory, and no limit when the
   primary is unreachable. It repeats step 7 closely, so it tests recall.
2. Supplied: 5 + 600 + 5 is straightforward. The refill race that defeats
   delete-on-change takes more thought and is a good question.
3. Derivable from "written into both shared caches" plus replica lag. My first
   guess from the question alone would have been the 5-second "not found" in
   server memory; the answer looks at the data centre instead and does not say
   why the other explanation is not enough.

## Pictures

- Click path: three places tried in order, then answer, then record. Readable at
  phone width. The clearest picture. It has no "not there" exit from the
  replica.
- Takedown budget: a 60-second bar split 5, 45, 5 and 5 spare. Readable; the
  grey footnotes are small but legible.
- Whole design: who calls what. Readable. Gaps as in the table above.
- Step 3 table: readable, but its row lines run past the right edge of the fold
  box in the phone screenshot.
- No blank pictures. The last closed screenshot is an empty tail slice.

## Where I would stop

After step 7. By then I would have a complete and, as far as I can tell,
consistent design for making, following and ending links, including the case
where the promise fails. I would be missing counting, abuse and the region
decision.

## Layers

I could follow everything down to and including "Where designs go wrong". Steps
4 and 6 are dense on a phone: long folds with many bold lead-ins and no place to
pause.

## Three changes that would help most

1. In step 10, say the decision and its reason first, then how a single writing
   region survives the loss of that region.
2. Take the minute sum out of the step 6 answer, or change the two prompts, so
   step 7 is still a question; move the retried custom name to the step about
   creating codes.
3. Unpack the compressed sentences: the brief's traffic line, "Stop both B
   replicas taking its changes", "The cost is 3 TB ...", the count-column
   alternative, and give the edge key-value alternative its verdict.
