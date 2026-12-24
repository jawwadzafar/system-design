# Fact check: estimate-load, round 2

**Verdict: FAIL**

One claim is `not supported`, and it is new in this revision: "The table
there now first appears in a copy from May 2011". Internet Archive copies
show the present table on Norvig's page in a capture of 19 June 2010, eleven
months earlier. The sentence came from round 1's suggested wording, so the
error is the round 1 checker's, carried onto the page. The conclusion the
page draws from it (the table reached Norvig's page after Dean's 2009 slides)
still holds. The fix is one sentence in the body and one ledger row; exact
wording is below.

Everything else in scope holds. All round 1 findings other than this one were
fixed correctly. Two wording fixes are listed, neither blocking.

Checked on 2026-12-24. Page: `content/decisions/estimate-load.md` as it
stands after `reviews/estimate-load/changes-after-round-1.diff`.

## Scope

A confirming round. Checked: every round 1 finding; every claim, number, name
and ledger row that is new or changed in the diff; every link on the page.
Claims that round 1 marked supported and the diff did not touch were not
re-checked. The two images are not in the diff and were not re-checked.

## Counts

| Verdict | Count |
|---|---|
| supported | 28 |
| supported with a wording fix | 2 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 8 |
| Total | 39 |

All eight own inferences hold. Each is either labelled in the body or covered
by the "Our own reasoning" list.

## How sources were opened

Downloaded again on 2026-12-24 and read as raw text (`w3m -dump` for pages,
`pdftotext -layout` for PDFs, the raw README for napkin-math). No summarising
tool was used. Opened: the napkin-math README; both Dean decks (with
`pdfinfo` for dates); Norvig's live page; Craver's post; the workbook
chapter; both SRE book chapters; the Memcache paper (the one line).

For the archive claim I opened fourteen Internet Archive captures of
`norvig.com/21-days.html` and read the timing table in each: 2003-10-08,
2007-05-27, 2007-12-28, 2008-12-06, 2009-02-03, 2009-11-02, 2010-06-04,
2010-06-11, 2010-06-19, 2010-11-24, 2011-01-13, 2011-04-26, 2011-05-16 and
2011-05-23. I also read the Internet Archive's capture index (CDX) for the
page from June 2010 to June 2011, which lists eighteen captures and the
content digest of each.

## Fixes that matter most

1. **Claim 32 (blocking).** In "Going deeper", replace

   > The table there now first appears in a copy from May 2011, after Dean's
   > 2009 slides.

   with

   > The table there now first appears in a copy from 19 June 2010; a copy
   > from 11 June 2010 still shows the old one. That is after Dean's 2009
   > slides.

   The sentence before it ("from 2003 to June 2010 show a different table of
   five rows, labelled 2001") and the sentence after it ("That shows when it
   reached the page, not who first compiled the numbers.") are correct and
   can stay.

2. **Claim 39 (ledger, goes with fix 1).** Replace the Internet Archive row
   with:

   | Source | Access | Used for |
   |---|---|---|
   | Internet Archive copies of Peter Norvig's page, fourteen captures from 2003-10-08 to 2011-05-23, for example [11 June 2010](https://web.archive.org/web/20100611205824/http://www.norvig.com/21-days.html) and [19 June 2010](https://web.archive.org/web/20100619021128/http://www.norvig.com/21-days.html) | partial read: the timing table only, by the fact checkers in rounds 1 and 2 | When the present table reached Norvig's page |

   Both replacement links returned HTTP 200 on 2026-12-24 and show the old
   and the present table respectively.

3. **Claim 24 (not blocking).** "two talks that Jeff Dean of Google gave in
   2009" dates the March talk from the PDF's file date alone. Replacement
   below.

## Round 1 findings: were they fixed?

| Round 1 claim | Finding | Now |
|---|---|---|
| 1 | Ten-times rule unlabelled in the body | Fixed. "Why ten (our rule, not a source's)". |
| 16 | "earliest guesses dominate" | Fixed. See claim 11. |
| 20 | Two napkin-math conditions dropped | Fixed. See claim 16. |
| 27 | Attribution of the Stack Overflow figures | Fixed. See claim 19. |
| 28 | "Nine main web servers carried that" | Fixed. See claim 20. |
| 38 | "At Facebook in 2013" | Fixed. See claim 21. |
| 40 | "Jeff Dean's talks at Google", "made popular" | Fixed, with a small wording fix left. See claim 24. |
| 41 | "an earlier form sits on Peter Norvig's site" | Removed. But the replacement text carries a wrong date. See claim 32. |
| 42 | "often copied without its date" | Removed. Not on the page. |
| 50 | "so we cannot say who was first" | Removed and replaced. See claims 30 to 34. |
| 53 | "still about 100 ns" | Fixed. See claim 35. |
| 65 | Workbook year note | Fixed. See claim 38. |
| Ledger: Norvig row | "The earlier form" | Fixed. See claim 37. |

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Compare with what one machine can do, "a limit you either know or get from a test" | Short answer | own inference | The page's own framing. Consistent with the body ("no trustworthy general figure ... test your own system") and with the ledger note that no general figure was verified. | None |
| 2 | Network speeds are given in bits; a byte is 8 bits; multiply by 8 | Method step 3 | supported | Workbook: "(10^4 clicks/sec) × (8 bytes) = 8 × 10^4 = 80 KB/sec = 640 Kbps". 80 × 8 = 640. | None |
| 3 | Bytes stored against disk, bytes sent against the network link, requests against what a test shows; the first to run out is the constraint | Method step 4 | supported | Workbook checks the load against disk, RAM and "a standard machine footprint of 16 cores, 64 GB RAM, and 1 Gbps". "Requests against what a test shows" is the page's own and agrees with claim 1. | None |
| 4 | Round guesses up; units multiply like numbers; a line whose units come out wrong is wrong | Method step 5 | supported | Workbook: "we aggressively round up to treat each query log entry as 2 KB"; "we can use scientific notation to limit errors caused by arithmetic on inconsistent units". napkin-math: "Keep the units. They're good checksumming." | None |
| 5 | KB is a thousand bytes, MB a million, GB a billion; Mbps is a million bits each second | Worked example | supported | Standard decimal definitions, used consistently in the sum below them. | None |
| 6 | saves/day: 1e6 × 2 = 2e6; 2e6 × 1 KB = 2e6 KB = 2 GB | Worked example, code block | own inference | Labelled ("The notes application example, and every number in it"). Redone: 2e6 × 1e3 bytes = 2e9 bytes = 2 GB. The other lines are unchanged and still right: 2e7 ÷ 86,400 = 231; 2 × 365 = 730; 230 × 10 KB = 2.3 MB; × 8 = 18.4. | None |
| 7 | Disk is about five times under, "before any backup copies"; check the guess by writing realistic notes | Worked example | own inference | 4,000 ÷ 730 = 5.5. Advice, consistent with the rule. | None |
| 8 | Until you can test, use the 230 to compare designs and treat "does it fit on one machine" as open | Worked example | own inference | Follows from the page's statement that it found no general figure. Makes no factual claim beyond that. | None |
| 9 | napkin-math "puts it as getting the power of ten right, because the digits in front of it matter much less" | "The decision in one picture" | supported | README, Techniques: "Your goal is to get within an order of magnitude right--that's just `e`. `c` matters a lot less." | None |
| 10 | Without traffic graphs, compare twice: at the average and at ten times the average; if the verdicts differ, find out the peak first | "Average and peak are two numbers" | own inference | Labelled in the list: "checking the decision at ten times the average when you have no traffic graphs". The body introduces it with "We found no published typical ratio ... So", which marks it as the page's answer to a gap, not a source's figure. The reasoning holds as a sensitivity test and matches the ten-times rule. It does not claim ten is a ceiling, and the page's own Twitter case (25 times) is captioned "An extreme case, not a typical ratio". | Not blocking. If the writer wants the label in the body as well: change "So without graphs, compare twice" to "So without graphs, our suggestion is to compare twice". |
| 11 | "2.3 MB a second" is three guesses multiplied, so an error in any one carries straight into the answer | "What it costs" | supported | The three guesses are people (1e6), requests each (20) and response size (10 KB); 86,400 and 8 are not guesses. The count is now right (round 1's "230 a second" had two). In a product, a factor's error passes through unchanged. | None |
| 12 | A new version of the code makes each request "more work for the machine" | "What it costs" | supported | SRE book ch. 18: "A service undergoes a decrease in efficiency, and needs more resources than expected to serve the same demand." | None |
| 13 | Google's reliability engineers advise measuring what requests cost "in processor time and memory" | "What it costs" | supported | SRE book ch. 21: "A better solution is to measure capacity directly in available resources ... 500 CPU cores and 1 TB of memory"; "the cost of a request ... how much CPU time it has consumed". | None |
| 14 | At 86,400 seconds a day, 1 million a day is about 12 a second and 1 billion is about 11,600 | "Rough numbers: Time" | supported | 1e6 ÷ 86,400 = 11.57; 1e9 ÷ 86,400 = 11,574. | None |
| 15 | The operation times serve a second kind of estimate: count a request's slow steps and add their times; Dean's 2009 slides work their examples this way | "How long operations take"; own-reasoning list | own inference | Labelled ("the wording is ours"). The claim about the slides is supported: LADIS deck, "Design 1: Read serially ... 30 seeks * 10 ms/seek + 30 * 256K / 30 MB/s = 560 ms". The March deck has the same slide. | None |
| 16 | Most figures are one run on each of three machine types; each is for one request of a fixed size, from 64 bytes for the memory read to about a megabyte across the Atlantic; for disk and network, 99 in 100 were faster | "How long operations take" | supported | README: "averaged over GCP C4 and AWS m8i (x86) and m8g (Graviton4), 48 vCPU each ... Most cells are one run per machine"; "Memory Random Read (64 B)"; "Network Cross-Region, Cross-Atlantic (1 MiB)"; "Disk, network, blob storage and service latencies are p99; CPU and memory rows time a tight loop, which has only a mean". | None |
| 17 | Table: random read from memory 150 ns; solid-state drive 200 microseconds; spinning disk 25 ms; across the Atlantic 100 ms | Table | supported | README: "Memory Random Read (64 B), 1 thread: 150 ns"; "SSD Random Read (8 KiB), 1 thread: 200 μs"; "HDD Random Read (256 KiB), 1 thread: 25 ms"; "Network Cross-Region, Cross-Atlantic (1 MiB): 100 ms". The same-zone row was removed; nothing on the page still refers to it. | None |
| 18 | A microsecond is 1,000 nanoseconds; a millisecond is 1,000 microseconds | Below the table | supported | Definitions. | None |
| 19 | Nick Craver of Stack Overflow published the site's figures for 9 February 2016: 209 million HTTP requests at its load balancers; about 2,400 a second | "A real day" | supported | Craver: "here's a day of statistics from February 9th, 2016 ... 209,420,973 (+61,336,090) HTTP requests to our load balancer". ÷ 86,400 = 2,424. | None |
| 20 | The load balancers fed nine "primary" web servers and two more that ran the meta sites and staging; over the nine alone, at most about 270 each | "A real day" | supported | Craver: "The load balancers feed traffic to 9 servers we refer to as 'primary' (01-09) and 2 'dev/meta' (10-11, our staging environment) web servers ... all Stack Exchange sites except meta.stackoverflow.com and meta.stackexchange.com, which run on the last 2 servers." 2,424 ÷ 9 = 269. "At most" is right, since some traffic went to the other two. | None |
| 21 | Facebook reported in 2013 that loading one of its popular pages fetched 521 separate items from its cache on average | "One request becomes many" | supported | NSDI '13 paper, section 3: "loading one of our popular pages results in an average of 521 distinct items fetched from memcache". | None |
| 22 | Defence: estimate each layer separately, the web servers, then the database behind them | Same | own inference | Labelled ("estimating each layer separately"). | None |
| 23 | Our reading: rates for the first design, measured resource cost per request after that | "Going deeper" | own inference | Labelled in the body ("Our reading") and in the list. The shortened wording says the same as before. | None |
| 24 | The table "appears in the slides of two talks that Jeff Dean of Google gave in 2009" | "The reference numbers are old" | supported with a wording fix | Both decks have a "Numbers Everyone Should Know" slide. "Of Google": the October deck's title slide reads "Jeff Dean, Google Fellow"; the March deck gives `labs.google.com/people/jeff`. The October deck is under Cornell's `ladis2009` directory, file created 13 October 2009. The March deck carries no date or venue in its text; 2009 is from the PDF's creation date (18 March 2009) only, which is how the ledger already words it. | Replace with: "The best-known table of operation times appears in two sets of talk slides by Jeff Dean of Google, both dated 2009." |
| 25 | Norvig's site carries a near-identical table with no date on it | Same | supported | Norvig's live table has eleven rows. Nine match the October deck's values exactly (0.5 ns, 5 ns, 7 ns, 25 ns, 100 ns, 20,000 ns, 250,000 ns, 20,000,000 ns, 150 ms). It differs in one (disk seek 8 ms against 10 ms), adds "execute typical instruction", and lacks the Zippy and same-datacentre rows. The heading is "Approximate timing for various operations on a typical PC", with no date; the footer is "Copyright 2001—2014". | None |
| 26 | The 2009 slides have no row for solid-state drives | Same | supported | Unchanged claim, reread because the paragraph was rewritten. Neither table has such a row; a search of both decks for "ssd", "flash" and "solid" finds nothing. | None |
| 27 | Dean's slides "note that this ignores variance (some reads are slower than typical)" | "Going deeper" | supported | LADIS deck: "(Ignores variance, so really more like 30-60 ms, probably)". The bracketed gloss is a fair plain reading of "variance" and is not presented as the slide's words. The quotation is still exact. | None |
| 28 | The two 2009 decks disagree in three rows; 1 MB from disk is 30 ms in one and 20 ms in the other | Same | supported | Unchanged; reread with the paragraph. March: mutex 100 ns, Zippy 10,000 ns, disk 30,000,000 ns. October: 25 ns, 3,000 ns, 20,000,000 ns. | None |
| 29 | A random memory read has hardly moved: 100 ns in the 2009 table, 150 ns measured in 2026 | "How far the old table has drifted" | supported | Both decks: "Main memory reference 100 ns". README: "Memory Random Read (64 B), 1 thread: 150 ns". | None |
| 30 | Norvig's table is undated on the page | "Going deeper" | supported | As claim 25. | None |
| 31 | Internet Archive copies of his page from 2003 to June 2010 show a different table of five rows, labelled 2001 | Same | supported | Captures of 2003-10-08, 2007-05-27, 2007-12-28, 2008-12-06, 2009-02-03, 2009-11-02, 2010-06-04 and 2010-06-11 all show five rows: single instruction 1 ns, L1 cache 2 ns, main memory 10 ns, consecutive disk location 200 ns, seek 8 ms. Headed "on a typical 1GHz PC in summer 2001" up to February 2009 and "in 2001" from November 2009. | None |
| 32 | "The table there now first appears in a copy from May 2011" | Same | not supported | The capture of **2010-06-19** already shows the present table: "Approximate timing for various operations on a typical PC", eleven rows, 0.5 ns, 5 ns, 7 ns, 25 ns, 100 ns, 20,000 ns, 250,000 ns, 8,000,000 ns, 20,000,000 ns, 150 ms. So do the captures of 2010-11-24, 2011-01-13, 2011-04-26 and 2011-05-16. The capture of 2010-06-11 still shows the old table. The capture index agrees: the content digest changes between 2010-06-11 and 2010-06-19. The change is therefore between 11 and 19 June 2010. Round 1 opened the captures of 2010-06-04 and 2011-05-23 and nothing between them. | See fix 1 at the top. |
| 33 | The present table reached the page "after Dean's 2009 slides" | Same | supported | Still true with the corrected date: June 2010 is after March and October 2009. | None |
| 34 | "That shows when it reached the page, not who first compiled the numbers." | Same | supported | A correct limit on what archive copies can show. | None |
| 35 | Self-check 2: about 580 a second; 50 GB a day | "Check yourself" | supported | 5e7 ÷ 86,400 = 579; 5e7 × 1 KB = 50 GB. Only the last sentence was removed. | None |
| 36 | Workbook row: "early guesses weigh heavily"; the 25 ms and 250 processes example no longer listed | Ledger | supported | Workbook: "Early assumptions heavily influence calculation results". The paragraph that used the 25 ms example was removed from the page, and no trace of it remains in the page or the images, so the row is right to drop it. | None |
| 37 | Norvig row: "A near-identical table, undated on the page" | Ledger | supported | As claim 25. Access level unchanged and matches the research log (S5, partial read). | None |
| 38 | "The workbook page shows a copyright year of 2018 and no publication date, so the ledger gives no year." | Ledger note | supported | Page footer: "Copyright © 2018 Google, Inc. Published by O'Reilly Media, Inc." No other date on the page. | None |
| 39 | Archive row: eight captures listed, examples June 2010 and May 2011, "When the present table reached Norvig's page" | Ledger | supported with a wording fix | The eight captures exist and show what round 1 said they show; the access wording is honest about who read them. But with May 2011 as the "after" example the row backs the wrong date in claim 32. | See fix 2 at the top. |

## Ledger findings

- **Archive row.** Wording fix above. I read these captures more fully than
  the row records: fourteen captures and the capture index, in this round. The
  access level stays "partial read: the timing table only"; add round 2 to
  the credit as in the replacement row.
- **Research log.** The archive copies are not in
  `research/estimate-load/written-sources.md`; they entered through the
  round 1 fact check, and the ledger row says so. That is honest. The log's
  open question 1 ("Who originated the latency table ... Not resolved") is
  still right: the archive shows when the table reached Norvig's page, not who
  compiled it.
- **Other changed rows** (workbook, Norvig) match the page and the log.
- **Own-reasoning list.** The two new entries (ten times the average; counting
  slow steps) match what the body now says. The "14% effect of rounding the
  day" entry was removed along with the sentence it covered.
- Nothing new on the page rests on `model memory` or `secondary summary`. No
  talk is implied to have been watched.
- **Honesty rules.** One short marked quotation, still exact. No new numbers
  without a source or a "guess" label. Conditions on the napkin-math figures
  are now complete.

## Link findings

All sixteen external links on the page returned HTTP 200 on 2026-12-24,
including the two archive links added in this revision. Both archive links
point to what the row says (the old table in the 2010-06-04 capture, the
present table in the 2011-05-23 capture); the second should be replaced as in
fix 2 because it is not the first appearance.

The new internal link `add-a-cache.md` resolves to
`content/decisions/add-a-cache.md`, a published page titled "Should you add a
cache?", which matches the link text.

## What I could not check, and why

- Whether a capture between 11 and 19 June 2010 exists outside the Internet
  Archive. The index lists none between those two, so the change can be
  placed only within that week.
- The live Twitter page, which the research log records as refusing access.
  The archived copy the ledger names returned 200.
- Images, the Mermaid rendering and unchanged claims: out of scope for this
  round.
- Any video. None was watched.
