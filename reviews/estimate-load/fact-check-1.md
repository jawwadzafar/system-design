# Fact check: estimate-load, round 1

**Verdict: FAIL**

Two claims are `not supported`, both in one sentence of "The reference numbers
are old": that Jeff Dean's talks were "at Google", and that "an earlier form"
of the table "sits on Peter Norvig's site". Internet Archive copies of
Norvig's page show the opposite order for the table that is there today. One
further claim in the same paragraph could not be verified and should be
removed. Everything else holds: the arithmetic is right, every quoted figure
matches its source, all links resolve and the ledger's access levels match the
research log. Eight wording fixes are listed.

Checked on 2026-12-24. Page: `content/decisions/estimate-load.md`. Images:
`content/assets/estimate-load/fits-or-measure.svg` and `average-vs-peak.svg`.
The Mermaid diagram was checked as text; its rendering was not seen.

## Counts

| Verdict | Count |
|---|---|
| supported | 49 |
| supported with a wording fix | 8 |
| not supported | 2 |
| could not verify | 1 |
| own inference | 8 |
| Total | 68 |

All eight own inferences are in the page's "Our own reasoning" list and the
reasoning holds. One of them (the ten-times rule) deserves a label in the body
as well; see claim 1.

## How sources were opened

Every ledger source was downloaded again on 2026-12-24 and read as raw text
(`w3m -dump` for pages, `pdftotext -layout` for PDFs, the raw README for
napkin-math). No summarising tool was used. The research notes were used only
to find passages. PDF dates are from `pdfinfo`. Beyond the ledger I opened:

- eight Internet Archive captures of `norvig.com/21-days.html`, 2003 to 2011
  (the timing table only);
- the preface, foreword and contents pages of *Site Reliability Engineering*
  on `sre.google` (for the year);
- the USENIX page for the SREcon19 EMEA napkin-math talk (for the author's
  name).

## Fixes that matter most

1. **Claims 40, 41, 42, 50 (blocking).** Replace the first paragraph of "The
   reference numbers are old" with:

   > The best-known table of operation times appears in the slides of two
   > talks that Jeff Dean of Google gave in 2009. Peter Norvig's site carries a
   > near-identical table with no date on it. The 2009 slides have no row for
   > solid-state drives at all.

   And in "Going deeper", replace "Norvig's table is undated on the page, so
   we cannot say who was first." with:

   > Norvig's table is undated on the page. Internet Archive copies of his
   > page from 2003 to June 2010 show a different table of five rows, labelled
   > 2001. The table there now first appears in a copy from May 2011, after
   > Dean's 2009 slides. That shows when it reached the page, not who first
   > compiled the numbers.

   Add a ledger row for the archive copies (wording under "Ledger findings").
   If the writer prefers not to add the archive evidence, the minimum fix is
   the first replacement above plus deleting "so we cannot say who was first"
   in favour of "Norvig's table is undated on the page."

2. **Claim 28.** "Nine main web servers carried that" drops two servers that
   the source says also took traffic. Replacement below.

3. **Claim 53.** "Still about 100 ns" contradicts the page's own table
   (150 ns). Replacement below.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | More than ten times under the limit it fits; more than ten times over it cannot; within ten times, measure | Short answer; "The decision in one picture"; self-check 1 | own inference | Labelled in "Our own reasoning". napkin-math README, Techniques: "Your goal is to get within an order of magnitude right--that's just `e`. `c` matters a lot less." The three-way rule follows from that and is applied consistently in the worked example (50 times: stop; five times: measure). | Not blocking. The body states the rule in bold with no label. Suggested: change "Why ten: a chain of guesses" to "Why ten (our rule, not a source's): a chain of guesses". |
| 2 | Size for the busiest moment, not the average; estimate the peak as its own number | Short answer; "Average and peak are two numbers" | own inference | Labelled. Consistent with the Twitter and Slack evidence below. | None |
| 3 | A day has 86,400 seconds; people × actions ÷ 86,400 × size | Mermaid diagram; method step 2 | supported | Arithmetic: 24 × 3,600 = 86,400. The workbook uses "8.64 × 10^4 seconds/day". | None |
| 4 | The workbook uses arithmetic to show one machine cannot carry the workload, then sizes the next design, and repeats | "First: what the estimate is for" | supported | Workbook ch. 12, section "One Machine" through "We need to evolve our design to use more than one machine", then the sharded and multi-datacentre rounds. | None |
| 5 | More than about six guesses means the sum is harder than it should be | Method step 1 | supported | napkin-math, Techniques: "If you are basing your calculation on more than 6 assumptions, you're likely making it harder than it should be." | None |
| 6 | Rate × size gives bytes per second; multiply by 8 for bits | Method step 3 | supported | Workbook: "(10^4 clicks/sec) × (8 bytes) = 8 × 10^4 = 80 KB/sec = 640 Kbps". | None |
| 7 | Check disk, memory, network against one machine; the one that runs out first is the constraint | Method step 4 | supported | Workbook tests the same load against HDD IOPS, then RAM, then a "standard machine footprint of 16 cores, 64 GB RAM, and 1 Gbps". The word "constraint" is the page's own. | None |
| 8 | Round up; keep units; write powers of ten | Method step 5 | supported | Workbook: "we aggressively round up"; "we can use scientific notation to limit errors caused by arithmetic on inconsistent units". napkin-math: "Keep the units. They're good checksumming." | None |
| 9 | Notes example: 2e7 requests a day, about 230 a second, 2 GB a day, 730 GB a year, 2.3 MB a second, about 18 Mbps | Worked example | own inference | Labelled. Redone: 2e7 ÷ 86,400 = 231.5; 2e6 × 1 KB = 2 GB; × 365 = 730 GB; 230 × 10 KB = 2.3 MB/s; × 8 = 18.4 Mbps. | None |
| 10 | 18 Mbps is about 50 times under 1,000 Mbps; 730 GB is about five times under 4,000 GB | Worked example | own inference | 1,000 ÷ 18.4 = 54; 4,000 ÷ 730 = 5.5. | None |
| 11 | "We found no trustworthy general figure for how many requests one server or one database can handle" | Worked example; ledger note | supported | A statement about the project's research. Matches research notes, open question 9. I saw no such figure in any source opened. | None |
| 12 | Decision diagram: two questions, three outcomes, wording | `fits-or-measure.svg`, its title, desc and alt text | own inference | Matches the body rule word for word in substance. No number in the image beyond "ten times". | None |
| 13 | napkin-math "puts it as getting the exponent right, because the leading digit matters much less" | "The decision in one picture" | supported | Same passage as claim 1. | None |
| 14 | napkin-math is a maintained set of estimation numbers | Same | supported | README: "Last measured in October-November 2026". | None |
| 15 | "We found no published typical ratio for an ordinary service" | "Average and peak" | supported | A statement about the project's research; matches notes, open question 7. | None |
| 16 | "It is three guesses multiplied, and the earliest guesses dominate the result" | "What it costs" | supported with a wording fix | Workbook: "Early assumptions heavily influence calculation results". The source says "heavily influence", not "dominate", and in a plain product of three guesses no one factor dominates. | Replace with: "It is three guesses multiplied, so an error in any one of them carries straight into the answer." |
| 17 | An estimate goes out of date: people sign up faster, or code makes each request more expensive | "What it costs" | supported | SRE book ch. 18, "Brittle by nature": "A service undergoes a decrease in efficiency, and needs more resources than expected to serve the same demand"; "Customer adoption rates increase". The source is about capacity plans; "a new version of the code" is the page's gloss, and is not attributed in the body. | None |
| 18 | For a running system, Google's reliability engineers advise measuring what requests cost in CPU and memory | "What it costs" | supported | SRE book ch. 21: "A better solution is to measure capacity directly in available resources. For example ... 500 CPU cores and 1 TB of memory"; "the cost of a request ... how much CPU time it has consumed". | None |
| 19 | 1 million a day is about 12 a second; 1 billion is about 11,600; rounding to 100,000 seconds is about 14% low; a year is about 32 million seconds | "Rough numbers: Time" | supported | 1e6 ÷ 86,400 = 11.57; 1e9 ÷ 86,400 = 11,574; 86,400 ÷ 100,000 = 0.864 (13.6% low); 365 × 86,400 = 31,536,000. | None |
| 20 | Measured October and November 2026 by napkin-math, on rented cloud machines with 48 virtual CPUs; "most are a single run"; disk and network figures are the 99th percentile | "How long operations take", lead-in | supported with a wording fix | README: "Last measured in October-November 2026, averaged over GCP C4 and AWS m8i (x86) and m8g (Graviton4), 48 vCPU each ... Most cells are one run per machine"; "Disk, network, blob storage and service latencies are p99". Two conditions are dropped: the figures are averaged over three machine types (one run on each), and each row is for one request of a stated size. | Replace "Most are a single run, so trust the power of ten, not the digit." with: "Most are one run on each of three machine types, so trust the power of ten, not the digit. Each figure is for one request of a fixed size, from 64 bytes for the memory read to about a megabyte across the Atlantic." |
| 21 | Read from memory, at random: 150 nanoseconds | Table | supported | README: "Memory Random Read (64 B), 1 thread: 150 ns" (and the same for all cores). A mean of a tight loop, not p99; the page's lead-in claims p99 only for disk and network, so it is consistent. | None |
| 22 | Read from a solid-state drive, at random: 200 microseconds | Table | supported | README: "SSD Random Read (8 KiB), 1 thread: 200 μs". Local SSD, p99. | None |
| 23 | Network, same zone of a cloud region: 250 microseconds | Table | supported | README: "Network Same-Zone (32 KiB): 250 μs". p99, one request at a time. The row label and value match. | None |
| 24 | Read from a spinning disk, at random: 25 milliseconds | Table | supported | README: "HDD Random Read (256 KiB), 1 thread: 25 ms". "HDDs on an AWS d3". | None (size covered by the fix in claim 20) |
| 25 | Network, across the Atlantic: 100 milliseconds | Table | supported | README: "Network Cross-Region, Cross-Atlantic (1 MiB): 100 ms". | None |
| 26 | Unit definitions; memory to spinning disk is five powers of ten | Below the table | supported | 25 ms ÷ 150 ns = 1.7 × 10^5. Note the two rows use different request sizes (64 B and 256 KiB); fine at this precision. | None |
| 27 | "Stack Overflow published its figures for 9 February 2016: 209 million HTTP requests" | "A real day to practise on" | supported with a wording fix | Craver: "here's a day of statistics from February 9th, 2016 ... 209,420,973 HTTP requests to our load balancer". The post is on the author's own blog, not a company page. | Replace with: "Nick Craver of Stack Overflow published the site's figures for 9 February 2016: 209 million HTTP requests at its load balancers." |
| 28 | About 2,400 a second on average; "Nine main web servers carried that, about 270 each" | Same | supported with a wording fix | 209,420,973 ÷ 86,400 = 2,424; ÷ 9 = 269. But Craver: "The load balancers feed traffic to 9 servers we refer to as 'primary' (01-09) and 2 'dev/meta' (10-11, our staging environment) web servers ... all Stack Exchange sites except meta.stackoverflow.com and meta.stackexchange.com, which run on the last 2 servers." The nine did not carry all of it. | Replace "Nine main web servers carried that, about 270 each." with: "The load balancers fed nine 'primary' web servers, and two more that ran the meta sites and staging. Spread over the nine alone, that is at most about 270 each." |
| 29 | The author says they were over-provisioned on purpose | Same | supported | Craver: "I'll go into why we're so overprovisioned in future posts, but the highlight items are: rolling builds, headroom, and redundancy." He also writes "we're down to needing only 1 web server", which backs "not what a server can do". | None |
| 30 | In 2013 Twitter reported more than 500 million tweets a day, about 5,700 a second on average | "The average hides the peak" | supported | Post dated 16 August 2013: "we normally take in more than 500 million Tweets a day which means about 5,700 Tweets a second, on average". | None |
| 31 | During a television broadcast in Japan that August, one second brought 143,199 | Same | supported | "On Saturday, August 3 in Japan, people watched an airing of Castle in the Sky ... a one-second peak of 143,199 Tweets per second." | None |
| 32 | Chart: about 5,700; 143,199; "about 25 times the average"; note on the broadcast | `average-vs-peak.svg`, title, desc, alt text | supported | Post: "around 25 times greater than our steady state". Bar widths redone: 5,700 ÷ 143,199 × 300 = 11.9 units, drawn 12; long bar 300. The bars are in proportion. | None |
| 33 | Caption: "Twitter's own post, 2013. An extreme case, not a typical ratio." | Below the chart | supported | First-party post; the page's caution is correct. | None |
| 34 | Twitter absorbed that peak; the same post says 2010 World Cup surges made the site unavailable for short periods | Same | supported | "During this spike, our users didn't experience a blip"; the 2010 World Cup "repeatedly took its toll and made Twitter unavailable for short periods of time". | None |
| 35 | Slack wrote in 2021 of small peaks at the top of every hour and half hour, from reminders and scheduled jobs | Same | supported | Post dated 1 February 2021: "a traffic pattern of mini-peaks at the top of each hour and half hour, as reminders and other kinds of automation trigger and send messages (much of this is external — cronjobs from all over the world)". | None |
| 36 | Slack's first working Monday of the year goes from the quietest time to one of the busiest days overnight | Same | supported | "On the first Monday back ... We go from our quietest time of the whole year to one of our biggest days quite literally overnight." | None |
| 37 | 209 million HTTP requests caused 505 million database queries, about 2.4 each | "One request becomes many" | supported | Craver: "504,816,843 SQL Queries (from HTTP requests alone)". 504.8 ÷ 209.4 = 2.41. | None |
| 38 | "At Facebook in 2013, loading one popular page fetched 521 separate items from its cache on average" | Same | supported with a wording fix | NSDI '13 paper, section 3: "loading one of our popular pages results in an average of 521 distinct items fetched from memcache". 2013 is the paper's year; it gives no date for the measurement. | Replace with: "Facebook reported in 2013 that loading one of its popular pages fetched 521 separate items from its cache on average." |
| 39 | Pokémon GO: Google's account says the teams planned for a target, with a worst case of roughly five times that; actual traffic reached 50 times the target; the launch had stability problems | "The demand guess is wrong" | supported | Google Cloud blog, 30 September 2016: "the teams targeted 1X player traffic, with a worst-case estimate of roughly 5X this target. Pokémon GO's popularity quickly surged player traffic to 50X the initial target, ten times the worst-case estimate"; "Not everything was smooth sailing at launch! When issues emerged around the game's stability ...". The wording is faithful, including "roughly". | None |
| 40 | The table "was made popular by Jeff Dean's talks at Google in 2009" | "The reference numbers are old" | not supported | Neither deck says the talk was given at Google. The October file sits under Cornell's `ladis2009` directory and the March file is named `stanford-295-talk.pdf`; the title slides say only "Jeff Dean, Google Fellow". "Made popular" is a claim about history that no ledger source makes. | See fix 1 at the top. |
| 41 | "an earlier form sits on Peter Norvig's site" | Same | not supported | The table on Norvig's page today has no date, and the page itself says later "we cannot say who was first", so the two passages contradict each other. Internet Archive copies settle the order for the page: captures of 2003-10-08, 2007-05-27, 2007-12-28, 2008-12-06, 2009-02-03, 2009-11-02 and 2010-06-04 all show a different table of five rows ("on a typical 1GHz PC in summer 2001": instruction 1 ns, L1 2 ns, main memory 10 ns, consecutive disk 200 ns, seek 8 ms). The present table (0.5 ns, 5 ns, 7 ns, 25 ns, 100 ns ...) first appears in the capture of 2011-05-23. What sits on the site now is later than Dean's 2009 decks, not earlier. | See fix 1 at the top. |
| 42 | "It is often copied without its date" | Same | could not verify | No ledger source says this. The one widely copied version in the research log (a gist, not in the ledger) carries "~2012" in its title. | Remove the sentence (done in fix 1). |
| 43 | The 2009 slides have no row for solid-state drives | Same | supported | Both decks' "Numbers Everyone Should Know" slides read row by row; no SSD or flash row in either. | None |
| 44 | SRE book: request rate is a weak unit of capacity, learned the hard way; cost varies widely, the mix shifts with client and time of day, a ratio can change with a release | "Going deeper" | supported | Ch. 21, "The Pitfalls of 'Queries per Second'": "Different queries can have vastly different resource requirements ... the code in the client that issues them ... or even the time of the day"; "We learned this lesson the hard way"; "the ratios can change ... a new version of the software". | None |
| 45 | Rates for the first design, measured cost per request after that | Same | own inference | Labelled in the body ("Our reading is") and in the list. Reasonable. | None |
| 46 | Dean's 2009 slides estimate 18 ms for 30 thumbnails read in parallel, then note this ignores variance and is "really more like 30-60 ms, probably" | Same | supported | LADIS deck: "Design 2: Issue reads in parallel: 10 ms/seek + 256K read / 30 MB/s = 18 ms (Ignores variance, so really more like 30-60 ms, probably)". The quotation is exact. The March deck has the same example. | None |
| 47 | "The Tail at Scale": each server slow, over a second, for 1 request in 100; a request needing 100 servers is slow 63% of the time; 1 − 0.99^100 | Same | supported | "consider a system where each server typically responds in 10ms but with a 99th-percentile latency of one second ... If a user request must collect responses from 100 such servers in parallel, then 63% of user requests will take more than one second". 1 − 0.99^100 = 0.634. | None |
| 48 | The workbook assumes about 25 ms for one agreement step between distant data centres; 40 a second; 10,000 a second needs at least 250 processes | Same | supported | "each operation needs roughly 25 milliseconds ... datacenters at least a few hundred kilometers apart ... one operation per 25 milliseconds or 40 operations per second ... 10^4 times per second (click logs), we need at least 250 processes per datacenter". The source says "per datacenter"; the page's shorter form is not wrong. | None |
| 49 | The two 2009 decks disagree in three rows; reading 1 MB from disk is 30 ms in one and 20 ms in the other | Same | supported | March deck: mutex 100 ns, Zippy 10,000 ns, disk 30,000,000 ns. October deck: 25 ns, 3,000 ns, 20,000,000 ns. The March deck also has one row the October deck lacks (1 MB from network, 10 ms). | None |
| 50 | "Norvig's table is undated on the page, so we cannot say who was first" | Same | supported with a wording fix | The table and footer ("Copyright 2001—2014") carry no date for the table: true. But the archive copies in claim 41 do say when the present table reached the page. | See fix 1 at the top. |
| 51 | A popular interactive "by year" version is a model that extrapolates from older inputs | Same | supported | Page title "Numbers Every Programmer Should Know By Year"; the script computes each value from an anchor and a growth rule ("y = a*b^x"), with cited inputs dated 1998 to 2012. | None |
| 52 | 250,000 ns for 1 MB from memory implies 4 GB a second; the 2026 measurement is about 30 GB a second on one thread, seven to eight times faster | "How far the old table has drifted" | own inference | Labelled. 1 MB ÷ 250,000 ns = 4 GB/s. README: "Memory Sequential Read (64 B), 1 thread: 30 GiB/s" (32 GB/s); ÷ 4 = 7.5 to 8. The 2009 figure has no stated conditions, so this is a rough comparison, which the page's label admits. | None |
| 53 | "A random memory read is still about 100 ns" | Same | supported with a wording fix | 2009: "Main memory reference 100 ns". 2026: 150 ns, which the page's own table gives. Same power of ten, but not "still about 100". | Replace with: "A random memory read has hardly moved: 100 ns in the 2009 table, 150 ns measured in 2026." |
| 54 | Self-check 1 answer | "Check yourself" | own inference | Restates the rule in claim 1 consistently. | None |
| 55 | Self-check 2: 50 million a day is about 580 a second; 50 GB a day | Same | supported | 5e7 ÷ 86,400 = 578.7; 5e7 × 1 KB = 50 GB. | None |
| 56 | Self-check 3: sized for the average; a scheduled peak on the hour | Same | supported | A hypothetical consistent with claim 35. | None |
| 57 | Workbook ch. 12, about 25 minutes, one design estimated, rejected and redone several times | "Read or watch next" | supported | The chapter is "Chapter 12 - Introducing Non-Abstract Large System Design". The reading time is labelled as the project's estimate. | None |
| 58 | napkin-math: one long page, current measured numbers, costs, four short rules | Same | supported | README has "Numbers", "Cost Numbers" and four bullets under "Techniques". | None |
| 59 | Dean 2009 keynote slides: the numbers table and one example worked in three steps; slides read, talk not watched | Same | supported | Three successive "Back of the Envelope Calculations" slides in the LADIS deck. | None |
| 60 | Slack post: 9 minutes by the page's own label; "we read most of it" | Same | supported | The page shows "9 min read". | None |
| 61 | The two SRE book chapters are dated 2016 | Ledger | supported | Not from the chapter pages, which both show "Copyright © 2017 Google, Inc." in the footer. The book's own preface on `sre.google` gives the citation "(O'Reilly). Copyright 2016 Google, Inc., 978-1-491-92912-4", and the foreword is signed "March 2016". 2016 stands; I read those two pages. The chapter pages also confirm "Chapter 21", "Chapter 18" and the authors. | None required. The year is no longer from memory. |
| 62 | Dean decks: files dated October 2009 and March 2009 | Ledger | supported | `pdfinfo`: creation dates 13 October 2009 and 18 March 2009. | None |
| 63 | napkin-math is by Simon Eskildsen | Ledger | supported | The name is not on the README or the repository page (account `sirupsen`; README says "my talk at SRECON"). The USENIX page for that talk names "Simon Eskildsen, Shopify". | None |
| 64 | Titles and years of the other sources: Craver 2016, Twitter 2013, Slack 2021, Google Cloud 2016, NSDI 2013, Tail at Scale 2013 | Ledger | supported | Each title and date read on the page or PDF ("© 2013 ACM 0001-0782/13/02" for Tail at Scale). | None |
| 65 | "The publication year of the workbook is not shown on the page we read, so the ledger gives none" | Ledger note | supported with a wording fix | The page footer reads "Copyright © 2018 Google, Inc. Published by O'Reilly Media, Inc." A year is shown, though it is a copyright year (and the first book's chapter footers show 2017 for a 2016 book, so the caution is fair). | Replace with: "The workbook page shows a copyright year of 2018 and no publication date, so the ledger gives no year." |
| 66 | "About 25 times" is the post's own figure; 143,199 ÷ 5,700 confirms it | "Our own reasoning" | supported | "around 25 times greater than our steady state"; 143,199 ÷ 5,700 = 25.1. | None |
| 67 | Three well-known books were not opened and support nothing | Ledger note | supported | Matches the research log (S13 to S15, `model memory`, "Supports no claim"). No claim on the page traces to them. | None |
| 68 | Colin Scott's page is titled "Latency Numbers Every Programmer Should Know" | Ledger | supported | The page heading. The browser title is "Numbers Every Programmer Should Know By Year". | None |

## Ledger findings

- **Access levels match the research log** for all fourteen rows. Nothing on
  the page rests on a source at `model memory` or `secondary summary`. No talk
  is implied to have been watched: the page says twice that slides were read
  and no video was watched, and the napkin-math talk (abstract only in the
  log) is neither cited nor recommended.
- **Norvig row.** "The earlier form of the numbers table, undated" in the
  "Used for" column repeats claim 41. Change it to: "A near-identical table,
  undated on the page".
- **Suggested new row**, if the archive wording in fix 1 is used. I read these
  myself in this round, so the level can be recorded with the fact checker's
  name on it:

  | Source | Access | Used for |
  |---|---|---|
  | Internet Archive copies of Peter Norvig's page, captures of 2003-10-08, 2007-05-27, 2007-12-28, 2008-12-06, 2009-02-03, 2009-11-02, 2010-06-04 and 2011-05-23, for example [June 2010](https://web.archive.org/web/20100604192131/http://www.norvig.com/21-days.html) and [May 2011](https://web.archive.org/web/20110523233144/http://www.norvig.com/21-days.html) | partial read: the timing table only, by the fact checker in round 1 | When the present table reached Norvig's page |

- **SRE book year (claim 61).** Raised from memory to read: the preface and
  foreword of the book on `sre.google` were opened by the fact checker in
  round 1. No change to the ledger text is needed.
- **Workbook year (claim 65).** Wording fix above.
- **Own-reasoning list.** Complete for what I found. "Estimating the peak as a
  separate number", the ten-times rule, the 2009-versus-2026 comparison and
  the notes example are all listed.
- **Honesty rules.** One short quotation, marked and exact (claim 46). No
  copied figures: both images are the project's own drawings from published
  numbers. No invented numbers: every example number is labelled a guess or
  an assumption. All three incidents (Twitter, Slack, Pokémon GO) are
  first-party accounts. Conditions are attached to the napkin-math figures
  except the two noted in claim 20.

## Link findings

All fourteen ledger links returned HTTP 200 on 2026-12-24 and point to what
the page says they do. The four "Read or watch next" links are among them.
Both image paths exist. The Twitter link is the Internet Archive capture named
in the ledger; I did not retest the live Twitter page, which the research log
records as refusing access.

## What I could not check, and why

- Charts and images inside the sources (the workbook's figures, the Pokémon
  GO graph, Craver's dashboards, the Tail at Scale figure, the rendered
  interactive page): text extraction only.
- napkin-math's `BENCHMARKING.md`: not opened. Whether "Network Same-Zone"
  is a round trip or a one-way transfer is not stated in the README; the page
  does not claim either.
- Any video. None was watched.
- The parts of long sources away from the cited passages (most of both Dean
  decks, most of the Memcache paper and Tail at Scale, the later sections of
  the Twitter post) were searched by keyword, not read through.
- Claim 42 ("often copied without its date"): no source in the ledger speaks
  to it.
- How the Mermaid diagram renders on the site. Its text was checked.
- The archive copies show what was on Norvig's page on each date. They do not
  show who first compiled the numbers, and the page should not claim that
  either way.
