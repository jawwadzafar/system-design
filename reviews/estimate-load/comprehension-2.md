# Comprehension review: estimate-load, round 2

**Verdict: PASS.** 0 blocking, 9 slowing, 8 minor. All in the sections from the top through "How it fails" unless marked.

Read from `content/decisions/estimate-load.md` and the phone screenshots `site/.shots/decisions-estimate-load/01-light.png` to `13-light.png` only.

## Short answer restated

Before designing, multiply a few guesses to get rough figures for requests a second, bytes stored a year and bytes sent a second, and compare each with what one machine can do. If a figure is more than ten times under the limit it fits, if more than ten times over the design must change, and in between the estimate cannot tell you, so you measure; and you size for the busiest moment, not the average.

I believe this matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "a limit you either know or get from a test" | I do not know what "a test" is here or how one is run. The page leans on it five times (short answer, step 4, the requests bullet, the picture, "measure") and never describes one, even in a sentence. I can follow the rule; I could not act on the "measure" branch. | slowing |
| 2 | Then: the method, step 5 | "Round guesses up" | No reason given. I guessed "to be safe". It is also the heading of the step, but the rest of the step is about units. | minor |
| 3 | Then: the method, worked sum | "2e6 × 1 KB = 2e6 KB = 2 GB" | The jump from 2e6 KB to 2 GB took me three goes: I had to turn KB into bytes, then bytes into GB, using the definitions two lines above. The same for "230 × 10 KB = 2.3 MB". The intermediate step is not shown. | slowing |
| 4 | Then: the method, worked sum | "2.3 MB × 8 = about 18 Mbps" | Megabytes become megabits with no word in between. I worked it out from "Mbps is megabits per second", but the line reads as if MB and Mb are the same thing with a different number. | minor |
| 5 | Then: the method, Disk bullet | "730 GB a year is about five times under the disk" | A yearly amount is compared with a fixed size. I had to stop and work out that this means "the disk is full in about five years". Is five years bad? The ten-times rule says "too close to call", but I could not see why a disk that lasts five years is a worry, or what number of years I am supposed to size for. | slowing |
| 6 | Then: the method, Requests bullet and next paragraph | "use the 230 to compare one design with another" | I do not see how. The 230 comes from the people and their actions, not from the design, so it would be the same for every design. The short answer promised three comparisons; the example finishes with one clear, one unclear and one that cannot be made. I accept that is honest, but I was left unsure what to do with the request number at all. | slowing |
| 7 | The decision in one picture | whole example | Nothing in the worked example lands on "more than ten times over", so I never see the "change the design" branch happen, or what changing the design would look like. | minor |
| 8 | The decision in one picture | "a chain of guesses is good to about one power of ten" | "Good to" needed a re-read. I took it as "could be wrong by up to ten times either way". "Power of ten" was only introduced as a way of writing numbers (2e7), not as a measure of error. | slowing |
| 9 | Average and peak are two numbers | "compare twice: at the average, and at ten times the average" | Clear as a rule, but it is not applied to the notes example sitting just above. When I did it myself, the network came out at about 180 Mbps, about five times under the link, so the "It fits. Stop." verdict turns into "too close to call". The page does not say so, and I was unsure whether I had misread. Also unsure whether peak applies to storage (I guessed not). | slowing |
| 10 | Rough numbers, How long operations take | "Count the slow steps it makes and add up their times." | A second kind of estimate arrives in two sentences with no example. I do not know what counts as a "step" of a request, and the table gives me four rows whose names I only half understand. I could not use this. | slowing |
| 11 | Rough numbers | "rented cloud machines with 48 virtual CPUs", "one run on each of three machine types", "Each figure is for one request of a fixed size, from 64 bytes for the memory read to about a megabyte across the Atlantic" | I got "these are approximate, measured recently". The detail went past me: "virtual CPUs", why the sizes differ between rows, and whether "request" here means the same as a request to a server. | minor |
| 12 | Rough numbers, table | "Random read", "solid-state drive", "spinning disk" | None explained. I guessed two kinds of disk and that "random" means "from anywhere". | slowing |
| 13 | Rough numbers, A real day | "209 million HTTP requests at its load balancers", "meta sites and staging", "over-provisioned on purpose" | "Load balancers", "HTTP", "meta sites", "staging" and "over-provisioned" are all unexplained. I still got the point (about 270 a second per server, and that is not a limit), but only from the last clause. | slowing |
| 14 | Rough numbers, A real day | "at most about 270 each" | Why "at most"? I guessed because the other two servers took some of the requests. | minor |
| 15 | How it fails, One request becomes many | "fetched 521 separate items from its cache" | I do not know what a cache is. There is a link, but I am told to know only what this page says. I read it as "some kind of storage" and the point survived. | minor |
| 16 | How it fails, One request becomes many | "estimate each layer separately" | "Layer" is not defined; the words after the colon (web servers, then the database) rescued it. | minor |
| 17 | How it fails, The reference numbers are old | "The best-known table of operation times" | Fine, but I could not tell whether the table I was just given in "Rough numbers" is this old one or the good one. I had to go back and check the dates (2026, so the good one). | minor |
| 18 | Going deeper | "ms", "ns", "one thread", "an idealised model", "1 − 0.99^100", "a ratio that once held can change with a release", "extrapolates" | Lost in several places. "ms" and "ns" are never tied to the "milliseconds" and "nanoseconds" spelled out earlier. I do not know what a thread is. I could not follow the 63% sum. The paragraph on which copy of whose table appeared when did not seem to be for me. Reported, not counted against the page. | (going deeper) |
| 19 | Sources | "by the fact checker in round 1", "so the ledger gives no year" | These read like notes from the people making the page. I do not know what "the ledger" is. | minor (outside the judged sections) |

## Terms used before they were explained, or never explained

Never explained, in the judged sections:

- test (as in "get from a test", "what a test shows it can serve")
- network link
- backup copies
- traffic, traffic graphs
- random read
- solid-state drive, spinning disk
- virtual CPUs, cloud machines
- HTTP
- load balancers
- meta sites, staging
- over-provisioned
- cache (linked to another page, not explained here)
- layer
- scheduled jobs

Never explained, in "Going deeper": ms, ns, thread, variance (half explained in brackets), idealised model, release, extrapolates, capacity plan.

Explained well at first use: back-of-the-envelope estimate, load, constraint, 2e7, KB, MB, GB, Mbps, microsecond, millisecond, fan-out.

## Check yourself: my answers before opening

1. It has done its job when the number is clearly on one side: more than ten times under the limit (it fits, stop) or more than ten times over (it cannot fit, redesign). Within ten times either way it cannot decide and you measure. **Matches.**
2. 50 million ÷ 86,400 is a bit under 600 a second, about 580. Storage is 50 million KB, which is 50 GB a day. **Matches.** (The KB to GB step was again the slow part.)
3. It was sized for the average. Something happens on the hour, such as reminders or scheduled jobs, and makes a peak that the daily total does not show. The peak should have been estimated as its own number. **Matches.**

## Pictures

- **Four-box flow (In plain words), screenshot 02.** Shows the method as a chain: people times actions gives things per day, divide by 86,400 for per second, multiply by size for bytes per second, compare with one machine. Fully readable at phone width; text is large. It only shows the path to bytes sent; storage is not on it. Fine.
- **The decision in one picture, screenshot 04.** Two questions down the left, each with a "yes" exit to the right ("It fits" and "It cannot fit"), and a dashed "Too close to call" box at the bottom. Readable at phone width, every label legible. The best thing on the page: I could have got the rule from this alone.
- **Twitter average and peak bars, screenshots 06 and 07.** Two bars: a tiny one for the average (about 5,700) and a full-width one for the busiest second (143,199, about 25 times the average). Readable. The screenshot break falls through the average bar, so I cannot fully confirm the first bar and its label render cleanly, but what is visible is legible. The difference in bar lengths makes the point at once.
- **Tables.** The operation-times table fits the width. The sources table is three narrow columns and very long on a phone (nearly three screens); readable but tiring. Not in the judged sections.

No picture was blank or unreadable.

## Where I would have stopped

After "Average and peak are two numbers", at the end of "When to choose what" (about screenshot 05). By then I had the method, a worked example, the ten-times rule, the picture and the warning about peaks. As far as I can tell that is complete and true as a first pass: it is the short answer, shown once. What I would have missed by stopping is fan-out and the wrong-demand-guess failure, which are the two most useful things after the rule. "Rough numbers" is where my attention actually dropped: the section felt like it was written for someone else.

## Layers

I could follow everything down to and including "How it fails". "In plain words" and the method are easy. "Rough numbers" is the weakest judged section: the operation-times part is a second topic, compressed, with the most undefined words on the page, and the Stack Overflow paragraph needs four unknown terms to deliver one simple point. "How it fails" is clear, concrete and well paced; each failure has a real case and a one-line defence.

"Going deeper" lost me at "Typical values understate" (the 63% sum, "idealised model"), and again in "The famous table has no single version", which is a history of a table I do not use. "An estimate is not a capacity plan" was clear.

## The three changes that would help most

1. **Say what "a test" and "measure" mean in one or two plain sentences, and resolve the requests number.** The undecided branch of the rule and the whole requests comparison rest on a thing the page never describes, and "use the 230 to compare one design with another" does not explain how.
2. **Finish the worked example.** Show the unit steps (KB to GB, MB to megabits), say what "five times under the disk" means in years, and apply the "ten times the average" peak check to the notes application, since it changes the network verdict.
3. **Make "Rough numbers" readable by this reader.** Explain or drop "random read", "solid-state drive", "spinning disk", "load balancers", "HTTP", "staging", "over-provisioned" and the measurement conditions, and give one small example of adding up a request's slow steps, or move that estimate out of the judged sections.
