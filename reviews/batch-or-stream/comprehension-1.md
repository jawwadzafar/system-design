**Verdict: PASS** (round 1). My restatement and self-check answers match, and nothing from the top through "How it fails" blocked me. There are several slowing points, mostly in "What it costs".

## Short answer, restated

Default to a job that runs on a schedule: it is enough if the longest wait you accept is at least four times the time one run takes. If not, make the run smaller or give it more machines, and only if that still fails run a job that never stops, keeping the raw records either way.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Short answer | "started at least every F − 2R" | "At least every" took a second read. It is a longest gap, and the shortest gap (2R) appears only later. | minor |
| In plain words | "it is a job" | The batch job and the stream job are also called jobs, so "it is a job" does not set this case apart. I had to lean on step 39. | slowing |
| If it still fails | "Hold the stream to the same test" | The test just taught is 4R, or T + 2R. A stream has no T or R as defined. What I measure is only "F while it restarts and catches up", with no way to find that figure. | slowing |
| What it costs, SQL | "ISOLATION LEVEL REPEATABLE READ", "Two runs at once cannot both commit a day" | The result is asserted. Nothing says the first line causes it, or what the losing run sees. "Before you read" only promises "all or nothing". | slowing |
| What it costs | "to catch slow commits" | I had to work out that a row can be stamped before a run starts but commit after that run has read. | slowing |
| What it costs | "A repeat with the same scan time counts once" | Why does the scan time matter when the query counts distinct parcel_id? I guessed that a different time could put it on another day. | slowing |
| What it costs | "To fix the totals query" | Read at first as "to repair a query that is broken now". I think it means "after you correct the query, rebuild old totals". | slowing |
| What it costs | "one row per upload" | "Upload" is new here; elsewhere it is a scan. | minor |
| What the stream makes you keep | "Records behind it are late" | "Behind" could mean arriving after the guess, or having an earlier event time. | slowing |
| What the stream makes you keep | "after a window's grace period", "Apache Beam allows none" | "Window" is never explained, and the grace period only through it. I got "late records can be thrown away", not when. "None" also needed a re-read. | slowing |
| What the stream makes you keep | "Waiting longer means holding more state" | State of what? Nothing says the stream keeps unfinished totals in memory or on disk until it stops waiting. | slowing |
| Rough numbers | "ignoring queueing for machines" | Earlier, R includes "waiting for machines". These sums seem to contradict that definition. | slowing |
| Timeline picture | "On time if nothing fails: T + R = 70" | "On time" against what? No F is given. I read it as "appears at 70". | minor |
| How it fails | "alarm when R passes half of T, which is our test failing" | The test had two conditions; this is only the second. | minor |
| How it fails | "end-to-end exactly-once promise" | Used here, and only half explained later in "Going deeper". | slowing |

## Undefined or late-defined terms

- window (never)
- grace period (only through "window")
- exactly-once (used in "How it fails", glossed in "Going deeper")
- REPEATABLE READ (never)
- streaming engine (never, though guessable)
- state, replay (never, guessable for a programmer)

## Self-check

1. F is at least 4R, with R counted from the scheduled start; run every 2R to F − 2R. **Match.**
2. Full run: 24 > 15, fails. Changed rows: 8 ≤ 15, passes. Batch every 4 to 11 minutes. **Match.**
3. Records arrived after the stream stopped waiting and were dropped. Count the drops and recompute from raw records. **Match.**

## Pictures

All three appear in the light and dark screenshots I opened (02, 04, 06), and none is blank.

- **Two ways:** batch piles up then runs; stream updates per scan. Clear and readable.
- **Decision flow:** three questions leading to job, batch or stream. Clear and readable, and the most useful of the three. "It is a job." is a dead end with no pointer to step 39.
- **Worst wait timeline:** a scan just misses a run, the next run at 60 fails, the rerun ends at 80. Readable. The dot, arrow and first blue block are crowded at 0, and the block is not labelled as the run that missed the scan.

## Where I would stop

After "The decision in one picture". By then I had a complete, usable rule, and nothing later seemed to overturn it. I would not yet know that a stream can silently drop late records, which matters when choosing one.

## Layers

I could follow everything through "How it fails", with the slowing points above. "Going deeper" did not lose me. "The 99th percentile of the batch result" needed the page's own gloss, and "a batch join, which could wait a day" is brief.

## Three changes that would help most

1. In "What the stream makes you keep", explain window and grace period with one parcel-scan example, and say what state is held while waiting.
2. Under the SQL, say why two runs cannot both commit and what "slow commits" means, and reword "To fix the totals query".
3. Make R and the stream test consistent: resolve "ignoring queueing for machines" against R's definition, and say how to measure a stream against F.
