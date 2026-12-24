# Comprehension review: estimate-load, round 1

**Verdict: PASS** (0 blocking, 12 slowing, 8 minor)

Page: `content/decisions/estimate-load.md`. Read as a phone reader, with the
13 light screenshots in `site/.shots/decisions-estimate-load/`. Nothing else
was read.

## Short answer restated

Before designing, multiply a few guesses to get rough numbers for requests a
second, storage a year and network traffic a second, and compare each with
what one machine can do. If a number is more than ten times under the limit it
fits, more than ten times over it does not and the design must change, and
anything in between has to be measured; and the number to size for is the
busiest moment, not the average.

I believe this is right. It matches the page's own summary.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Compare each with what one machine can do" / "the limit" | I am told to compare requests a second with a machine's limit. Much later the page says no such limit exists to compare with. At this point I assumed all three numbers had a known limit. | slowing |
| 2 | Then: the method, step 3 | "Network links are sold in bits, so multiply by 8" | Nothing says a byte is eight bits. I could follow the instruction but not the reason. | slowing |
| 3 | Then: the method, step 4 | "Disk, memory, network" | "In plain words" named the three loads as requests, bytes stored and bytes sent. Here the three are disk, memory and network. Memory is never estimated or checked in the example, and requests have dropped off the list. I did not know which list of three to carry. | slowing |
| 4 | Then: the method, step 5 | "Round up" | Round what up, and to what? The example shows "about 230" and "about 18", which look rounded down or to nearest. | minor |
| 5 | Then: the method, step 5 | "Units that do not cancel show you a mistake" | "Cancel" is not explained and the example does not show any units cancelling. I could not have applied this. | slowing |
| 6 | Worked example | "stored/day: 2e6 × 1 KB = 2 GB" | Where 2e6 comes from is not shown (I worked out it is one million people × 2 saves). Then KB to GB happens in one jump: I had to work out that a million KB is a GB, using a definition that only arrives after the block. | slowing |
| 7 | Worked example | "sent/s: 230 × 10 KB = 2.3 MB" and "2.3 MB × 8 = about 18 Mbps" | MB is never defined. GB and Mbps are defined right after; MB is skipped. I also had to guess that "mega" in megabits is the same million as in MB. | slowing |
| 8 | Compare | "before any spare copies" | Spare copies of what, and why would there be any? Not explained anywhere on the page. | minor |
| 9 | Compare | "Too close to call. Measure real notes." | Measure what about them? I guessed their size. And if nothing is built yet, I have no real notes. | slowing |
| 10 | Compare | "there is no limit to compare it with yet" ... "Get that limit from a test of your own system." | The page says estimate "before you build anything", then says the request limit comes from testing my own system. I do not know what to do with the 230 figure in the meantime. It feels like one of the three promised numbers leads nowhere. I got the honest point (no general figure exists) but not the action. | slowing |
| 11 | The decision in one picture | "puts it as getting the exponent right, because the leading digit matters much less" | "Exponent" and "leading digit" are not explained. I guessed exponent is the number after the `e` in `2e7`. | slowing |
| 12 | Average and peak | "choose a multiplier, label it a guess" | No hint of what size of multiplier is sensible. Two? A hundred? The only figure on the page (25 times) is labelled extreme. I understand that no typical figure was found, but I am left unable to do the step. | slowing |
| 13 | What it costs | "It is three guesses multiplied, and the earliest guesses dominate the result" | I count two guesses behind 230 (people and requests each); the third is not obvious. And in a multiplication every factor counts the same, so I do not see why the earliest dominate. | slowing |
| 14 | What it costs | "makes each request more expensive" / "cost in CPU and memory" | "Expensive" meaning money or machine work? CPU is not spelled out (I know "processor"). | minor |
| 15 | Rough numbers | the whole "How long operations take" table | The method never uses an operation time. I could read the table but had no idea what to do with it or why it is in a page about counting requests and bytes. | slowing |
| 16 | Rough numbers | "rented cloud machines with 48 virtual CPUs", "same zone of a cloud region", "at random", "solid-state drive", "spinning disk" | Several unexplained terms in a row. I skimmed. | minor |
| 17 | Rough numbers | "the time that 99 in 100 operations beat" | Had to re-read. I think it means 99 of 100 were faster than this. | minor |
| 18 | Rough numbers | "HTTP requests", "over-provisioned on purpose" | HTTP is not explained. Over-provisioned I guessed means more servers than needed. The heading says "to practise on" but no exercise follows. | minor |
| 19 | How it fails: one request becomes many | "fetched 521 separate items from its cache" / "estimate each layer separately" | "Cache" and "layer" are not explained. The front-door sentence rescued the idea. | minor |
| 20 | How it fails: reference numbers | "Jeff Dean's talks", "Peter Norvig's site" | Names with no introduction. I do not know why this failure matters to me when the method does not use the table (see 15). | minor |

No blocking confusion from the top through "How it fails".

## Terms used before explained, or never explained

- bit / why a byte is 8 bits (never)
- MB (never; KB, GB, Mbps are defined)
- "cancel", for units (never)
- exponent, leading digit (never)
- spare copies (never)
- CPU, virtual CPU (never)
- cloud, zone, region (never)
- solid-state drive, spinning disk (never)
- nanosecond, microsecond, millisecond (explained after the table, not before)
- HTTP (never)
- over-provisioned (never)
- cache (never)
- layer (never)
- traffic, traffic graphs (never; guessable)
- Going deeper only: SRE (spelled out), variance, latency, throughput,
  "agreement step", data centre, process, thread, ms, ns, extrapolates

## Self-check answers

Answered before reading the answers in the source.

1. *Mine:* It is done when the number is more than ten times below the limit
   (fits) or more than ten times above (redesign). It cannot decide inside
   that band; then measure. **Matches.**
2. *Mine:* 50 million ÷ 86,400 is roughly 580 a second. 50 million × 1 KB is
   50 billion bytes, 50 GB a day. **Matches.** (I did not mention the peak;
   the page's answer adds it.)
3. *Mine:* It was sized for the average. Something happens on the hour, such
   as scheduled jobs, so the peak is above 600. The peak should have been
   estimated separately. **Matches.**

## Pictures

- **Flowchart (people × actions → per second → bytes per second → compare).**
  Shows the chain of arithmetic. Readable at phone width, text is large
  enough. It shows only the network path; bytes stored does not appear, so it
  covers one of the three numbers and a half.
- **The decision in one picture.** Two yes/no questions leading to "It fits",
  "It cannot fit", or "Too close to call". Fully readable on the phone, and
  the clearest thing on the page. I understood the rule from it alone.
- **Twitter bars.** A tiny bar for the average and a long one for the busiest
  second. Readable; the point lands at a glance. The picture's own footnote
  and the italic source line under it say nearly the same thing twice.
- **Tables and code block.** The worked sum fits the screen without sideways
  scrolling. The operation-times table wraps cleanly. The sources table is
  readable but very long in three narrow columns.
- Nothing blank or broken in any screenshot. Self-check answers are closed.

## Where I would have stopped

After "Average and peak are two numbers", just before "What it costs". By
then I had the method, a worked example, the ten-times rule and the warning
about peaks. That is complete and consistent as far as I can tell, with one
gap: I would not have known that one request can turn into many behind it,
which seems to matter as much as the peak and is only in "How it fails".

## Layers

I could follow everything through "How it fails". "Rough numbers" is the
weakest part of the core: I could read it but not use it.

"Going deeper" lost me at the second paragraph, "Typical values understate"
(variance, "1 − 0.99^100"), and I did not recover at "A latency is also a
throughput ceiling". The first paragraph and the last were followable.

## The three changes that would help most

1. **Make the worked example carry its own definitions and steps.** Say a
   byte is eight bits, define MB next to KB and GB, show where 2e6 comes
   from, and show at least one line where units cancel, since step 5 depends
   on it.
2. **Settle what to do with the request rate.** The short answer promises a
   comparison for requests a second; the example then says there is no limit
   to compare with and to test a system that, per the page, is not built yet.
   Say plainly what the reader does with the 230 until then, and reconcile
   the two lists of three (requests/storage/network versus
   disk/memory/network).
3. **Connect or cut the operation-times table.** Either show one use of it in
   an estimate a beginner can follow, or say in a sentence what it is for.
   As it stands it brings six unexplained terms and no task, and the
   "reference numbers are old" failure depends on it.
