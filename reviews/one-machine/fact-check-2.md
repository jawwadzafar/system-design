# Fact check 2: one-machine

Page: `content/blocks/one-machine.md`. Date: 2026-12-24.

**Verdict: PASS.**

No claim is `not supported`. Nothing is `could not verify`. The ledger is
honest. Three small fixes are listed; none blocks the pass.

Scope, as set for this round: the five claims round 1 failed (65, 71, 76,
88, 97), the new several-server claim, every other statement of fact new
in `changes-after-round-1.diff`, whether round 1's replacements were
applied as worded, and the ledger and "Our own reasoning" list. Unchanged
text was not checked again.

| Verdict | Count |
|---|---|
| supported | 29 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference (reasoning holds; 8 labelled, 1 not named in the list) | 9 |
| Total | 40 |

## How the check was done

Seven sources were downloaded again today with a plain request and read as
extracted text: the napkin-math README, the Adan and Resing notes, the
Cloudflare post, Gregg's USE Method page, Gregg's 2012 slides, Gunther's
page and the NGINX post. None refused. Passages were found in the source
text, not in the research notes or in round 1's report. Table 5.1 of the
queueing notes was recomputed from the Erlang C formula. Nothing was
watched. Pictures inside the sources were not seen.

## Claims

### (a) The five claims round 1 failed

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The napkin-math table has a row for a switch between threads, 1 microsecond | Rough numbers | supported | README: "CPU Context Switch, 1 μs". The row says "context switch"; "between threads" is the page's plain wording for it. The page gives no percentile for this row, which is right: "CPU and memory rows time a tight loop, which has only a mean" | None |
| 2 | Rows for reading 8 KiB from a solid-state drive in order and at random, 150 and 200 microseconds, slowest 1 in 100 | Rough numbers | supported | "SSD Sequential Read (8 KiB), 1 thread, 150 μs"; "SSD Random Read (8 KiB), 1 thread, 200 μs"; "Disk, network, blob storage and service latencies are p99" | None |
| 3 | "We did not check how those were measured" | Rough numbers | supported | A statement about the project. The README points to a separate BENCHMARKING.md, which is not in the ledger | None |
| 4 | Tracing showed that thread was waiting for its own pages to be read back from disk | How it fails | supported | Slides, "Performance Issue, cont.": "using both microstate accounting and dynamic tracing to confirm that anonymous page-ins were hurting the database; worst case app thread spent 97% of time blocked on disk (data faults)" | None |
| 5 | Writes to the disk were slow as well | How it fails | supported | Same slide: "disk: using dynamic tracing to confirm synchronous latency at the application / file system interface; included up to 1000 ms fsync() calls" | None |
| 6 | The service was down for 27 minutes | How it fails | supported | "how the Cloudflare service went down for 27 minutes" | None |
| 7 | It recovered within two minutes of the whole firewall being switched off worldwide | How it fails | supported | "a team member executed the global WAF termination at 14:07 and by 14:09 traffic levels and CPU were back to expected levels worldwide"; 'global terminate' is "a mechanism built into Cloudflare to disable a single component worldwide" | None |
| 8 | Gregg's rule of thumb, on a page last updated in 2017: utilisation of any resource beyond 70% can begin to be a problem | Going deeper | supported | USE Method, general suggestions for interpreting metric types: "High utilization (eg, beyond 70%) can begin to be a problem for a couple of reasons". Footer: "Last updated: 24-Aug-2017". The page no longer dates the figure to 2017 | None |
| 9 | His 2012 slides say 60% or more is often a bottleneck for input and output resources such as disks | Going deeper | supported | Slide "USE Method, cont.": "60%+ often a bottleneck for I/O resources, especially when high priority work cannot easily interrupt lower priority work (eg, disks)". Slides dated December 13, 2012 | None |
| 10 | Both are one practitioner's rules of thumb | Going deeper | supported | Same author on both. "Five years apart" is gone | None |
| 11 | Gunther applies the law as a regression on at least six measured points, to estimate scaling beyond the loads tested | Going deeper | supported | "applying it as a statistical regression model"; section 2.1: "a sparse set of load measurements—at least half a dozen data points—and from those data determine how your application will scale under larger user loads than you may be able to generate in your test lab" | None |
| 12 | He warns that it is "not a crystal ball" | Going deeper | supported | Section 2.2: "Equation (3) is not a crystal ball. It cannot foretell the onset of broken measurements or intrinsic pathologies." The quotation is exact | None |

### (b) The several-server claim and the model sentence

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 13 | With every server 90% busy, the mean wait is 9 service times with one server, about 1.5 with five and about 0.3 with twenty | A busier machine | supported | Notes, Table 5.1, "M/M/c with µ = 1 and ρ = 0.9": c = 1, E(W) 9.00; c = 5, 1.53; c = 20, 0.28. ρ is "the occupation rate per server". E(W) is the wait before service, and the page says "wait", not response time. Recomputed with the Erlang C formula: 9.00, 1.52, 0.28 (the table's 1.53 is rounding). The table also has 2 servers (4.26) and 10 (0.67), which the page leaves out | None |
| 14 | A machine with many cores is more than one server; the same notes work that case | A busier machine | supported | Chapter 5, "M/M/c queue": "c parallel identical servers". The first half is ours and is in the list | None |
| 15 | The simplest model: one server, random arrivals, exponential service times, order of arrival, no limit on the queue, work arriving more slowly than it can be done | A busier machine | supported | Chapter 4 opening: "exponential interarrival times with mean 1/λ, exponential service times with mean 1/µ and a single server. Customers are served in order of arrival. We require that ρ = λ/µ < 1". Section 3.1: "there is always room". Chapter 5 uses the same exponential assumptions, so claim 13 carries them too | None |

### (c) Other statements of fact new in the diff

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 16 | A machine's limit is the highest rate of work at which it still meets the promised response time | The limit is found | own inference | Labelled in the list. Holds as a definition | None |
| 17 | The load test steps: send at one rate, record, raise, repeat; the limit is the last rate that kept the promise | The limit is found | own inference | Labelled in the list. Holds, and agrees with Gregg's steady-rate advice in the next paragraph | None |
| 18 | "The resource that saturates first is the one that sets the limit." | The limit is found | own inference | Not named in the list, and it sits directly after two sentences credited to Gregg. Gregg says only that either kind of resource "can become a system bottleneck". The reasoning holds and repeats the short version | In the list, replace "The definition of a machine's limit as the highest rate that still meets a promised response time, and the steps of the load test." with "Defining a machine's limit by a promised response time, the load test steps, and that the first resource to saturate sets it." |
| 19 | "The notes define utilisation as the rate at which work arrives times the mean service time" | A busier machine | supported with a wording fix | Section 3.2: "arrival rate λ and mean service time E(B) the amount of work arriving per unit time equals λE(B) ... ρ = λE(B) ... ρ is called the occupation rate or server utilization". In the notes "work arriving per unit time" is the product itself. The factor is the rate at which customers arrive | "the rate at which requests arrive times the mean service time" |
| 20 | So utilisation rises in step with arrivals: 10% more requests, 10% busier | A busier machine | own inference | Derived in the sentence from ρ = λE(B). Holds below 100% and with the service time unchanged. It is a relative 10%, which matches the next sentence (0.9 ÷ 0.8 = 1.125) | None |
| 21 | At 100% the notes say the queue grows without limit | A busier machine, answer 2 | supported | Section 3.2: "the mean queue length also explodes when λE(B) = 1"; chapter 4: "otherwise, the queue length will explode" | None |
| 22 | Two 10 ms requests arrive together at an idle machine: answered in 10 ms and 20 ms, mean 15 ms | A busier machine | own inference | Labelled in the list. Redone for one server: the first finishes at 10 ms, the second waits 10 and finishes at 20; (10 + 20) ÷ 2 = 15 | None |
| 23 | The idle time afterwards gives the second request nothing back | A busier machine | own inference | Part of the same labelled example. Holds | None |
| 24 | A processor copes better with being busy: urgent work need not wait behind work already under way | Processor | supported | USE Method: hard disks "cannot be interrupted during an operation, even for higher-priority work ... Compare this to CPUs, which can be interrupted ("preempted") at almost any moment". The slides say the same of disks | None |
| 25 | The estimating page: the part that runs out first is the constraint | Before you read | supported | `content/decisions/estimate-load.md`, line 87: "The one that runs out first is the **constraint**" | None |
| 26 | Such a thread is mostly blocked; the design spends memory and switching on connections that are only waiting | A thread is usually waiting | supported | NGINX: "Each process or thread ... spends most of its time 'blocked' – waiting for the client"; "They each use memory and other OS resources, and they need to be swapped on and off the cores"; "It's a programming convenience, but it's massively wasteful" | None |
| 27 | Kegel's "1999 page" | A thread is usually waiting | supported | The ledger row keeps "first written 1999, updated to 2014" | None |
| 28 | E(S) is the notes' name for the mean response time | A busier machine | own inference | The notes call it the mean sojourn time. The reading is labelled in the list | None |
| 29 | Answer 1, shortened: work arrives in clumps, so requests queue | Check yourself | own inference | Labelled in the list. Holds | None |
| 30 | Answer 2: in the single-server model the response time doubles; with several processors the digits differ | Check yourself | own inference | Labelled. 50 ms to 100 ms on the page's table. Table 5.1 confirms that the digits differ with several servers | None |

### Ledger rows changed in the diff

| # | Row | Verdict | Finding | Fix |
|---|---|---|---|---|
| 31 | Gregg, The USE Method | supported | "errors hiding as slowness" removed; the sentence was cut | None |
| 32 | Gregg, Active Benchmarking | supported | "why X and not twice X" removed; the sentence was cut | None |
| 33 | Gregg, 2012 slides | supported | Added use, "high-priority work that cannot interrupt, as on disks", is on the 60% slide and is used by claim 24 | None |
| 34 | Adan and Resing | supported | Access now lists 3.1, 3.2, the chapter 4 opening and section 5.2 with its table, each marked as read by the fact checker. The research log still says chapter 5 was not read by the writer, and the row does not claim otherwise. All eight uses are on the page. Section 5.2 and Table 5.1 were read again today for this report | None |
| 35 | Gunther | supported | "a regression model; not a crystal ball" matches claims 11 and 12 | None |
| 36 | Kegel | supported | "a blocking call stops all clients" matches the sentence that survives; the disk-read example is gone from both | None |
| 37 | Google Cloud | supported | Row removed with the bullet. No trace left on the page | None |
| 38 | WhatsApp post | supported with a wording fix | The sentence about WhatsApp's settings was cut. What survives is the general sentence that an operating system limits sockets and open files, which rests on the settings this post prints. "Its limits" names the cut use | Used for: replace "its limits on sockets and files" with "that sockets and files are limited" |
| 39 | Cloudflare | supported | Access wording as round 1 gave it. The timeline passages for 13:42, 14:02, 14:07 and 14:09 were read again today | None |
| 40 | napkin-math | supported | Access and uses as round 1 gave them. Table and notes read again today | None |

## Round 1 replacements

Applied as worded where the sentence survives: claims 16, 17, 20, 29, 36,
42, 43, 54, 55, 59, 65, 71, 74, 76, 79, 83, 84, 86, 89, 94, 97, 102, 106,
110, 112, 115, 117, 122, 123, the two list additions (claim 8 and ledger
finding 6), and the optional several-server text.

Departures, all sound:

- Claim 88. The writer moved the 70% and 60% sentences into "Going
  deeper" in the wording of claims 42 and 43 and closed with "Both are one
  practitioner's rules of thumb." This says no more than the sources do
  (claims 8 to 10).
- Claim 22. The replacement was not used. The sentence was cut, and the
  list entry with it.
- Claim 25. The replacement was not used. The sentence was cut (see
  row 38).
- Claim 62. The bullet was cut, and the ledger row with it.

The two ledger dates from round 1 ("last updated 2013", "last updated
2014") were applied as worded. Those two pages were not opened again
today.

## Ledger findings

**No use that was cut is still listed.** Checked: the WhatsApp settings
sentence (see row 38 for the one loose word), the 1999 disk comparison
with a solid-state drive (never added), the Google Cloud drive row
(removed), Kegel's disk-read example (reworded), the Kingman halving
(removed from the list), "a machine kept at 50% busy does half the work"
(no entry needed), and "errors hiding as slowness" and "why X and not
twice X" (both removed). The closing line that the several-server chapter
was not read is gone, as it should be.

**"Our own reasoning", both directions.**

- Listed as ours but stated by a source: none. "What happens at 100%" has
  been removed and the sentence now credits the notes.
- Ours but not listed: one, claim 18. Fix given there.
- Every other list item was matched to a sentence on the page: the four
  resources and three properties; the processor and network link as
  Gregg's first kind; response time, throughput and their moving
  together; the idle fraction, table, chart and 12.5% step; clumps and
  the two requests; shape not digits; both ratios; out-of-memory as a
  busy disk; the limit and the load test; no knee; the Let's Encrypt
  caveat; the Cloudflare reading; spare capacity; the WhatsApp and
  Gunther match; the three self-check answers.

**Access levels.** Nothing on the page rests on `model memory` or a
`secondary summary`. No talk is implied to have been watched. Section 5.2
of the queueing notes is on the page on the strength of a fact checker's
reading, and the row says so with a date.

**Honesty rules.** Two short marked quotations in the changed text
(Gunther's "not a crystal ball", and Gregg's benchmark line, unchanged).
Both exact. No invented number: every new figure is in a source (claims 1,
2, 13) or is arithmetic shown on the page (claims 20, 22). The new figures
carry their conditions: read size and percentile for the drive, "every
server 90% busy" for the several-server waits. The Cloudflare incident is
first-party.

## Link findings

The seven addresses fetched today returned the documents the page says
they are. No address was added by the diff. The Google Cloud address is
gone from the page. Other links were checked in round 1 and are unchanged.

## What could not be checked, and why

- Unchanged text, by instruction.
- How the napkin-math figures were measured. The page says this itself.
- Whether the 70% figure was on Gregg's page before 2017. The page no
  longer makes a claim that depends on it.
- `minutes: 14` is an estimate and was not checked.

## The fixes that matter most

None blocks the pass.

1. Claim 18: name "the first resource to saturate sets the limit" in the
   "Our own reasoning" list. It reads as Gregg's where it stands.
2. Claim 19: "the rate at which requests arrive", not "work arrives".
3. Row 38: the WhatsApp row's use should name the sentence that survives.
