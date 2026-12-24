# Comprehension review: one-machine, round 1

**Verdict: PASS.** Blocking confusions: 0. Slowing: 8. Minor: 9.

Read: the page source and phone screenshots 01 to 15 (all that exist). Nothing else.

## Short answer restated (without looking)

A machine is a processor, memory, disk and network; requests wait in line for
each, and whichever runs out first is the machine's limit, which you find by
measuring and not by guessing. It slows down well before anything is full: in
the simplest queueing model the response time is the work time divided by the
idle fraction, so ten times longer at 90% busy.

That matches the page.

## The formula, table and chart, worked by hand

- **Formula in words**: every term is defined before use. "Utilisation" is
  defined in the sentence before; "service time" is glossed just after as "the
  time the work takes". Usable.
- **Symbols line**: `E(S) = (1/μ) / (1 − ρ)`. `1/μ` and `ρ` are defined.
  `E(S)` is not: the reader must infer it is the mean response time by lining
  it up with the worded formula. `S` reads as "service", which points the wrong
  way. `μ` on its own is never said to be anything. See confusion 6.
- **Table**: all six rows check. 10 ÷ 0.5 = 20; 10 ÷ 0.3 = 33.3 (shown as 33);
  10 ÷ 0.2 = 50; 10 ÷ 0.1 = 100; 10 ÷ 0.05 = 200; 10 ÷ 0.01 = 1,000.
- **A new row, by me**: 60% busy gives 10 ÷ 0.4 = 25 ms; 75% gives
  10 ÷ 0.25 = 40 ms. I could do this from the page alone.
- **Chart against table**: the chart is in multiples of the work time, the
  table in milliseconds for 10 ms of work. 2× at 50% = 20 ms, 5× at 80% =
  50 ms, 10× at 90% = 100 ms, 20× at 95% = 200 ms. They agree. Reading the
  curve at 75% gives about 4×, which matches my 40 ms. The curve starts at 1×
  at 0%, as it should.
- **Chart against the short version**: "ten times as long as an idle one" at
  90% agrees.
- **The 12.5% step**: 0.9 ÷ 0.8 = 1.125 is right, but calling that "12.5% more
  work" uses a fact the page never states: that utilisation rises in
  proportion to the rate of arriving work. See confusion 7.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | In plain words / picture | "Some do work and can keep a queue of work waiting: ... a network link" against the picture's "Network ... full: packets dropped, resent" | The text puts the network in the "queues" kind, the picture labels it "full" like the capacity kind. I could not tell which kind the network is. | minor |
| 2 | How it works, Processor | "A processor can be interrupted at almost any moment, and a disk cannot be interrupted in the middle of an operation. Gregg gives that as the reason a processor copes better with being busy." | Asserted, not explained. Why does being interruptible help at high utilisation? I guess: a short job can jump in ahead of a long one, so it does not wait behind it. The page does not say, and does not connect it to the later 70% against 60% figures, which I think it is meant to explain. | slowing |
| 3 | How it works, Memory | "moves some pages of memory out to disk" | "Pages" is used as if known. Guessable (fixed-size chunks), never said. | minor |
| 4 | How it works, Disk | "Solid-state drives have narrowed the gap to memory and have not closed it." | The paragraph before was about a different gap: reading in order against jumping about on one disk. "The gap to memory" has not been introduced at this point; its number is only in "Rough numbers". I had to stop and work out which gap. | slowing |
| 5 | Throughput and latency / next section | "Latency is how long one request takes" then "response time", "mean response time", "takes ... to answer" | Four names. The page never says response time and latency are the same thing here. I assumed so. | minor |
| 6 | A busier machine | "In their symbols this is E(S) = (1/μ) / (1 − ρ)" | `E(S)` is not defined, and `S` suggests "service". `μ` alone is not defined (it is presumably a rate). The line adds nothing I can use and made me doubt the worded formula for a moment. | slowing |
| 7 | A busier machine | "Going from 80% to 90% busy is 0.9 ÷ 0.8 = 1.125, or 12.5% more work" | The step from "busy" to "work arriving" is silent. The page never states that utilisation = arrival rate × service time, or even "twice the requests, twice as busy". I inferred it. Self-check 2 (400 ÷ 0.8 = 500) depends on the same unstated link, so does "At 100% ... work arrives as fast as it can be done". | slowing |
| 8 | A busier machine | "Requests come in clumps. A clump has to wait, and a busy machine has little idle time in which to catch up." | This is the whole explanation of the mechanism, and it is the central idea of the page. I got it, but only on the second read. What I wanted to know: if the machine is idle half the time, why is the mean double? One small worked case (two 10 ms requests arriving together: the second takes 20 ms, and the idle gap later gives nothing back to it) would have made it land. As written it is closer to an assertion with a hint than an explanation. | slowing |
| 9 | A busier machine | "A machine with many cores is more than one server, and we could not source the result for that case. So take the shape and not the digits." | Every server I have used has many cores, so the formula applies to no real machine's processor. I am not told which way the error goes (do many cores wait less or more at the same utilisation?), nor what the formula does fit (one disk? one single-threaded process?). Honest, but it left me unsure what I may do with the table. Self-check 2 then applies the formula to "processors", plural, anyway. | slowing |
| 10 | A thread is usually waiting | whole subsection | It describes two designs and one weakness, then stops. I was not told what this has to do with a machine's limit: which of the four resources each design spends, or which holds more connections. "Going deeper" says it is not settled, but the body gives me nothing to take away. The heading states a fact; the section never says "so what". | slowing |
| 11 | A thread is usually waiting | "such a worker spends most of its time blocked" | "Worker" appears for "thread" with no bridge. | minor |
| 12 | The limit is found by loading | "sends a machine more and more work until it shows strain" then "run the test for a long time at a steady rate" | These read as opposite instructions: ramp up, or hold steady? I guess: hold each rate steady for a long time, then raise it. Also "strain" is never pinned down, and neither is "the limit": is it the rate at which something saturates, or the rate at which response time breaks what I promised? The self-check answer says the second ("Decide the response time you need, then run a load test to find the rate that still meets it"), and that procedure is nowhere in the body. This is the page's third stated outcome and the thinnest part. I could roughly act on it, by guessing. | slowing |
| 13 | The limit is found by loading | "check utilisation, saturation ... and errors" | Utilisation was defined as "share of time a resource is busy". For memory, a capacity, that does not apply; I assume it means share used. "Errors" of what kind is not said until one line much later. | minor |
| 14 | What it costs | "runs replicas beside that one primary server" | "Replicas" and "primary" are not taught here or in "Before you read". I have used a replica, so I followed; the link forward helps. | minor |
| 15 | How it fails, first item | "the median API request took about 90 ms" | The formula was firmly about a mean; this evidence is a median. Not said whether that matters. | minor |
| 16 | How it fails, average | "It reported five-minute averages, and they were at 100% for seconds at a time." | "They" reads as the averages; it means the processors. | minor |
| 17 | Foot of page | "Next on the path · step 21" from step 10 | The note beneath explains that steps 11 to 20 are not written. Fine, but for a moment it looked like a mistake. | minor |

Nothing from the top through "How it fails" stopped me or left me with a wrong
idea.

### Going deeper (does not affect the verdict)

- "The formula has no knee": "knee" not explained. Guessable from the chart.
- Kingman: followed. "Halves the wait" is about the waiting part, not the
  whole response time; a reader may take it as halving the table. One clause
  would prevent that.
- "0.78 instructions a cycle where it could do 4.0": I do not know what a
  cycle is in this sense, so the figure is only "much less than possible".
- "Coherency, the delay to keep data consistent between the parts": vague.
  Which parts, what data? I got "contention" and lost "coherency".
- "Current lightweight threads": undefined; the paragraph tells me only that
  something was not read.

## Terms used before being explained, or never explained

- `E(S)`, `μ` (symbols line)
- pages (of memory)
- worker (for thread)
- strain; "the limit" as a measurable quantity
- replicas, primary server
- logical processors
- response time as a synonym of latency
- Going deeper only: knee, instructions a cycle, coherency, lightweight threads

Defined well where used: run queue, paging, seek, throughput, utilisation,
event loop, load test, USE method, saturation, contention.

## Self-check answers (written before opening)

1. Work does not arrive evenly. Requests bunch up and have to wait for the one
   in front even though the machine is idle at other moments; the busier it
   is, the less idle time there is to clear a bunch. Mean response time =
   work time ÷ idle fraction: 2× at 50%, 10× at 90%. **Matches.**
2. 400 at 80% means 500 would be 100%, where the queue never drains. The 20%
   is not free: even 450 a second is 90% busy and roughly doubles the response
   time. Load test it against the response time we need. **Matches.** (Needed
   the unstated link in confusion 7.)
3. Memory. Out of memory means paging, which shows up as a busy disk. Check
   for paging first. **Matches.**

## Pictures

- **Four resources** (screenshot 02): four stacked boxes, each with what the
  resource does and what running out looks like, and a red arrow from Memory
  to Disk with a note that a machine out of memory starts working its disk.
  Fully readable at phone width. Clear. Only quibble is the busy/full wording
  for Network (confusion 1).
- **Response time against utilisation** (screenshots 04 to 05): a curve nearly
  flat on the left that climbs steeply near 100%, with four labelled points
  and a dashed "full" line. Readable at phone width; labels do not collide;
  the x-axis title and the "Derived ... Not measured" note are legible. It
  agrees with the table. It then repeats "Derived ... Not measured" a second
  time as the caption directly below, which is redundant on a phone.
- **Tables**: both fit the phone width without scrolling.

## Where I would stop

I would read to the end of "How it fails". The likeliest place to drift is
"Rough numbers", which is a list of figures without a thread; I skimmed it.
Had I stopped after "A busier machine makes every request wait", what I had
was complete and true as far as I can tell: four resources, the formula, the
curve and its limits.

## Layers

Everything down to and including "How it fails" was followable. "How it fails"
is the strongest section: each item is a real case tied back to something
taught above. "Going deeper" lost me at "coherency" and at "instructions a
cycle"; the rest held.

## Non-blocking items, most useful first (eight)

1. **Load test procedure (confusion 12).** Say what the limit is and how the
   test finds it, in the body: for example "hold one rate steady, record
   response time and the USE checks, raise the rate, repeat; the limit is the
   highest rate that still meets the response time you promised, and the
   resource that saturates first is what sets it." This also puts the
   self-check 2 answer's last sentence on the page.
2. **State the link from load to utilisation (confusion 7).** One sentence
   before the 12.5% step: "utilisation rises in step with the work arriving:
   ten percent more requests, ten percent busier."
3. **Make the clump mechanism concrete (confusion 8).** Add a two-request
   example in numbers: two 10 ms requests arriving together take 10 ms and
   20 ms; the idle gap afterwards does not give the second one its time back.
4. **Say what the many-cores caveat does to the table (confusion 9).** State
   what the single-server formula does fit (one disk, one single-threaded
   process), and say plainly that the direction of the error for many cores
   is not known from what was read, if that is the case.
5. **Give the thread section a conclusion (confusion 10).** One sentence tying
   it to the four resources: a thread per connection spends memory and
   processor switching on connections that are only waiting; an event loop
   spends neither but stalls on one blocking call.
6. **Fix or drop the symbols line (confusion 6).** Either add "E(S) is their
   name for the mean response time" or cut the sentence and keep only "In
   plain words".
7. **Explain why interruptible helps (confusion 2).** One clause, such as "so
   a short job need not wait for a long one to finish", and point forward to
   the 70% and 60% figures.
8. **Name the gap (confusion 4).** Replace "the gap to memory" with words that
   introduce it, for example "A solid-state drive has no arm, and is still
   about a thousand times slower than memory for a random read (see Rough
   numbers)."

## The three changes that would help most

1. Spell out the load test procedure and what "the limit" is.
2. State that utilisation rises in proportion to arriving work, before the
   12.5% step.
3. Add a two-request worked example to the clumps explanation.
