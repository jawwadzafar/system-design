# Talks, videos and incidents: "How big is it? Estimating load on the back of an envelope"

Researcher pass over conference talks, slide decks and first-party incident accounts. Written
sources are in `written-sources.md` (IDs S1 to S15 there). Date of access for every URL:
2026-12-24.

## How to read this file (honesty notes)

- **Nothing here was watched or listened to.** No video was opened. No talk is recorded as
  watched. The strongest level reached for any talk is `slides read`.
- Slides and pages were downloaded and their text extracted with `pdftotext -layout` or
  `w3m -dump` and read as raw text. No summarising tool's digest was used for any claim in this
  file. Slide images, photos and charts were not seen.
- No official transcript was found for any of the talks, so no source is at `transcript read`.
- Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written
  notes.

---

## 1. Source access log

| ID | Title | Speaker / author | Event | Year | URL | Length stated on a fetched page | Tier | Access level | How it was read |
|----|-------|------------------|-------|------|-----|--------------------------------|------|--------------|-----------------|
| T1 | "Designs, Lessons and Advice from Building Large Distributed Systems" (keynote slides) | Jeff Dean, Google | LADIS 2009 (event name from the URL and file name; the title slide shows only title and speaker) | 2009; PDF creation date 13 Oct 2009 | https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf | not stated | 1 | slides read | Raw text of the PDF. Read the title slide, the hardware-failure slides ("The Joys of Real Hardware"), "Numbers Everyone Should Know", the three "Back of the Envelope Calculations" builds, "Write Microbenchmarks!", "Know Your Basic Building Blocks" and "Encoding Your Data". The rest of the deck (about 1,060 extracted lines) was not read closely. Video not watched. |
| T2 | "Software Engineering Advice from Building Large-Scale Distributed Systems" (slides) | Jeff Dean, Google | Hosted file name is `stanford-295-talk.pdf`, which suggests a Stanford class talk; the event is not stated on the slides | PDF creation date 18 Mar 2009 (metadata, not printed on a slide) | https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf | not stated | 1 | slides read | Raw text of the 8-page PDF (several slides per page). Read the opening context slides, "Numbers Everyone Should Know", the "Back of the Envelope Calculations" builds including the quicksort example, and "Write Microbenchmarks!". Video, if any exists, not watched. |
| T3 | "Advanced Napkin Math: Estimating System Performance from First Principles" | Simon Eskildsen, Shopify | SREcon19 Europe/Middle East/Africa, Dublin | 3 Oct 2019 | https://www.usenix.org/conference/srecon19emea/presentation/eskildsen | Programme slot 09:00 to 09:45 (a 45-minute slot; the video's own length is not stated) | 2 | abstract only | Raw text of the USENIX presentation page: title, date, speaker, abstract, speaker bio. The slides PDF linked from the page (10 pages, https://files.usenix.org/s3fs-public/cdn/srecon19emea_slides_eskildsen.pdf) was downloaded, but it is almost entirely images: text extraction returned only chart axis labels. No claim rests on the slides. Video not watched. The speaker's own written companion is the napkin-math README (S8 in the written notes, full text read). |
| I1 | "Bringing Pokémon GO to life on Google Cloud" | Luke Stone, Director of Customer Reliability Engineering, Google | Google Cloud blog (first-party: the cloud provider that ran the launch with Niantic) | 30 Sep 2016 | https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud | not stated for this post | 1 | partial read | Raw text. Read the section "Creating the Pokémon game world", the container section and the closing bullet list. The opening graph is an image and was not seen. |
| I2 | "Slack's Outage on January 4th 2021" | Laura Nolan, Senior Staff Engineer, Slack | Slack Engineering blog (first-party) | 1 Feb 2021, updated 3 Feb 2021 | https://slack.engineering/slacks-outage-on-january-4th-2021/ | "9 min read" | 1 | partial read | Raw text. Read the narrative from the first page through the root cause and the follow-up actions (most of the article body, by keyword-matched passages with context). Two timeline images not seen. |
| I3 | "New Tweets per second record, and how!" | Raffi Krikorian, VP Platform Engineering, Twitter | Twitter engineering blog (first-party) | 16 Aug 2013 | Original URL returned HTTP 403; read from the Internet Archive capture of 2016-01-04: https://web.archive.org/web/20160104122129/https://blog.twitter.com/2013/new-tweets-per-second-record-and-how | not stated | 1 | partial read | Raw text of the archived page, first screen only: the record, the average, the 2010 World Cup paragraph. Same source as S10 in the written notes. |

### Fetches that failed

- `https://static.googleusercontent.com/media/research.google.com/en//people/jeff/Stanford-DLS-2010.pdf`
  and `https://research.google.com/people/jeff/Stanford-DLS-2010.pdf` (Jeff Dean's 2010 Stanford
  talk slides, a commonly cited third version of the numbers): HTTP 404 at both. `could not
  access`. No claim rests on it.
- `https://blog.x.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how` and the
  `blog.twitter.com` form: HTTP 403 to direct download and to the fetch tool. Read from the
  Internet Archive instead (I3).

### Candidates considered and not used

- The YouTube recording of T3 (linked from the napkin-math README): not opened, cannot be
  watched, no transcript sought from unofficial sources.
- InfoQ and QCon talks on capacity estimation: none was confirmed by title, speaker and URL
  within the source budget, so none is listed. `[unverified]` that a suitable one exists.
- Educational channels (tier 3) covering "back-of-the-envelope estimation" for interviews: not
  opened. None is recommended, because none was confirmed beyond a title.

---

## 2. What each accessed source teaches

### T1. Jeff Dean, LADIS 2009 keynote (slides)

- States that being able to estimate a design's performance without building it is an important
  skill, on the slide immediately before the numbers. `[verified: read in source]`
- Gives the table "Numbers Everyone Should Know" (values in the written notes, section 3.1).
  The slide gives no hardware, method or date for any row. `[verified: read in source]`
- Works one example in three builds: how long to generate an image results page of 30 thumbnails.
  Design 1 reads serially: 30 seeks at 10 ms each plus 30 × 256K at 30 MB/s, 560 ms. Design 2
  issues the reads in parallel: one seek plus one read, 18 ms, annotated as ignoring variance and
  "really more like 30-60 ms, probably". Then lists variations (caching single images or whole
  sets, precomputing thumbnails) and concludes the calculation identifies the most promising
  option. `[verified: read in source]`
- Advises writing microbenchmarks because they build intuition for these calculations.
  `[verified: read in source]`
- Advises knowing how the basic building blocks are implemented, since without that "you can't do
  decent back-of-the-envelope calculations". `[verified: read in source]`
- Gives compression reference points: Zippy encodes at about 300 MB/s and decodes at about
  600 MB/s with 2 to 4 times compression; gzip encodes at about 25 MB/s and decodes at about
  200 MB/s with 4 to 6 times. Conditions not stated; 2009. `[verified: read in source]`
- Gives a "typical first year for a new cluster" list (for example about 1,000 individual machine
  failures, about 20 rack failures each taking 40 to 80 machines offline for 1 to 6 hours, and
  1 to 5% of disk drives dying per year). Relevant to estimating how many machines are actually
  available, which belongs mostly to `capacity-headroom`. `[verified: read in source]`

### T2. Jeff Dean, "Software Engineering Advice..." (slides, PDF dated March 2009)

- The earliest dated version of the numbers table opened in this research. It differs from T1 in
  three rows: mutex lock/unlock 100 ns (T1: 25 ns), compress 1K bytes with Zippy 10,000 ns
  (T1: 3,000 ns), read 1 MB sequentially from disk 30 ms (T1: 20 ms). It also has a row T1 lacks:
  read 1 MB sequentially from network, 10 ms. `[verified: read in source]`
- Has the same thumbnail example, and a second one: how long to quicksort 1 GB of 4-byte numbers.
  About 2^33 comparisons, about half mispredicted, at 5 ns per mispredict gives about 21 seconds;
  28 passes over 2^30 bytes at a memory bandwidth of about 4 GB/s gives about 7 seconds; so about
  30 seconds on one CPU. `[verified: read in source]`
- The pattern in both examples: count the dominant operations, multiply by the unit cost from the
  table, add the terms, and state what was ignored. `[derived]`

### T3. Simon Eskildsen, "Advanced Napkin Math" (abstract only)

- The abstract frames the talk around answering "would this be fast enough" at a whiteboard by
  combining base rates, with example questions such as whether a cache can be snapshotted and
  restored to another region inside a 5-second failover window, and how much overhead a proxy
  should add. `[verified: read in source]` (abstract only)
- What the talk itself says beyond the abstract is not known to this researcher. The README the
  speaker maintains (S8) is the readable substitute and is cited for all content claims.

### I1, I2, I3

See section 3.

---

## 3. Real incidents

### I1. Pokémon GO launch, 2016 (first-party; partial read, raw text)

- **What happened.** The teams "targeted 1X player traffic, with a worst-case estimate of roughly
  5X this target". Actual traffic went to 50 times the target, ten times the worst case. The
  post's author says the game "would go on to shatter all prior estimates of player traffic".
  `[verified: read in source]`
- **Mechanism.** Demand, not arithmetic: the forecast of popularity was wrong by more than an
  order of magnitude. Cloud Datastore load is described as a direct proxy for popularity because
  it was the game's primary database. `[verified: read in source]`
- **Response.** Google's reliability engineers provisioned extra capacity on the customer's
  behalf; the container cluster was upgraded in place to allow more than a thousand additional
  nodes before the Japan launch; "many tens of thousands of cores" were provisioned in total.
  The post says stability problems did occur at launch and were worked through in sequence.
  `[verified: read in source]`
- **Lesson for this page.** A worst case set at a small multiple of the target can be wrong by
  10 times for a consumer launch. An estimate should be paired with a plan for being wrong, not
  only a bigger number. `[derived]`
- **Caution.** The 1X, 5X and 50X figures are relative; the post gives no absolute request rate.
  The graph was not seen. The post is written by the vendor and has a promotional tone.

### I2. Slack, 4 January 2021 (first-party; partial read, raw text)

- **What happened.** On the first working Monday of the year, error rates rose during the
  Americas' morning and Slack became unavailable. Network packet loss between parts of the
  infrastructure saturated the web tier. `[verified: read in source]`
- **Mechanism relevant to estimation.** Slack's yearly traffic shape is unusual: lowest over the
  holidays, then one of the biggest days "quite literally overnight", with client caches cold so
  each client pulls more data than usual on first connection. A provider-managed network
  component (transit gateways linking the company's private networks) did not scale up fast
  enough for that step. `[verified: read in source]`
- Slack also describes regular "mini-peaks at the top of each hour and half hour" from reminders
  and scheduled automation, and sizes its web tier for them. The 7am Pacific mini-peak combined
  with the network problem tipped the web tier into saturation. `[verified: read in source]`
- **Secondary effect.** Autoscaling keyed on CPU first scaled down (threads were waiting, so CPU
  fell), then tried to add 1,200 servers between 7:01 and 7:15am Pacific, which overloaded the
  provisioning service. `[verified: read in source]`
- **Fix.** The provider raised the gateway capacity manually; by 10:40am Pacific the network was
  normal. Follow-ups include asking for pre-emptive upscaling before the next post-holiday return
  and load testing the provisioning service. `[verified: read in source]`
- **Lesson for this page.** Peak is not one number: there is an hourly shape, a yearly shape, and
  a cold-start multiplier on per-user work. A component sized by someone else for "normal" growth
  can be the one that misses the step. `[derived]`

### I3. Twitter, 3 August 2013 and the 2010 World Cup (first-party; partial read via archive)

- **What happened in 2013.** During a television broadcast in Japan, Twitter reached a one-second
  peak of 143,199 tweets per second against an average of about 5,700 per second (more than
  500 million a day): "around 25 times greater than our steady state". The post presents this as
  a peak that was absorbed, not an outage. `[verified: read in source]`
- **What happened in 2010.** The same post says the 2010 World Cup "repeatedly took its toll and
  made Twitter unavailable for short periods of time" as tweets surged with events in matches.
  `[verified: read in source]`
- **Lesson for this page.** The clearest first-party figure found for how far a short peak can
  sit above a daily average. It is an extreme, event-driven case and should be presented as one.
  `[derived]`
- The architecture changes described later in the post were not read.

---

## 4. Numbers stated in these sources

All were read in raw source text, not through a digest.

| Number | Source | Date | Context and conditions |
|---|---|---|---|
| Numbers table, October 2009 version (see written notes 3.1) | T1 | PDF dated 13 Oct 2009 | No hardware or method stated. |
| Numbers table, March 2009 version (see written notes 3.1) | T2 | PDF dated 18 Mar 2009 | No hardware or method stated. Date is file metadata. |
| 560 ms serial versus 18 ms parallel for 30 thumbnails | T1, T2 | 2009 | 10 ms seek, 256K images, 30 MB/s disk read. Slide says the 18 ms ignores variance and is "more like 30-60 ms". |
| About 30 s to quicksort 1 GB of 4-byte numbers on one CPU | T2 | 2009 | 5 ns per branch mispredict, about 4 GB/s memory bandwidth. |
| Zippy about 300 MB/s encode, 600 MB/s decode, 2 to 4 times; gzip about 25 MB/s encode, 200 MB/s decode, 4 to 6 times | T1 | 2009 | Conditions not stated. |
| About 1,000 machine failures, about 20 rack failures, 1 to 5% of disks dying, in a new cluster's first year | T1 | 2009 | Google cluster; cluster size not stated on the slides read. |
| Target 1X, worst case about 5X, actual 50X player traffic | I1 | post 30 Sep 2016 (launch month, July 2016, is from memory) | Relative figures only. |
| More than a thousand additional nodes; "many tens of thousands of cores" | I1 | 2016 | Vendor's statement. |
| 1,200 servers attempted in 14 minutes | I2 | 4 Jan 2021 | Web tier autoscaling during the incident. |
| Message send success usually over 99.999% | I2 | 2021 | Stated as the normal baseline. |
| 143,199 tweets/s one-second peak; about 5,700/s average; about 25 times | I3 | 3 Aug 2013 (JST) | See I3. |

Derived, not in any source: 143,199 ÷ 5,700 = 25.1; 50X ÷ 5X = 10 (the post states this itself).
`[derived]`

---

## 5. Watch / read next

None of the videos below was watched by this researcher. Slides and pages were read as stated.

### Beginner friendly

- **Jeff Dean, LADIS 2009 keynote slides (T1).** Slides only, read here. The numbers slide and the
  three thumbnail slides can be read in a few minutes and show the whole method on one example.
  Length of the talk not stated on any fetched page.
- **Nick Craver, "Stack Overflow: The Architecture - 2016 Edition"** (S9 in the written notes).
  Not a talk; a long first-party post with a real day's figures to practise on.

### Senior

- **Simon Eskildsen, "Advanced Napkin Math", SREcon19 EMEA (T3).** Not watched; recommended on
  the strength of the official abstract and of the speaker's maintained README (S8), which was
  read in full. A 45-minute programme slot. The ledger must say `abstract only`.
- **Laura Nolan, "Slack's Outage on January 4th 2021" (I2).** A 9-minute read by the page's own
  label. Shows peak shape, cold-start load and a dependency that did not scale.
- **Luke Stone, "Bringing Pokémon GO to life on Google Cloud" (I1).** Short post. The cleanest
  first-party statement of an estimate missed by 10 times.

---

## Open items for the fact checker

1. Re-open T1 and T2 and confirm each row of both numbers tables against the written notes'
   section 3.1; the two decks differ in three rows and a copying slip is easy.
2. The dates for T1 and T2 are PDF creation metadata. T1's event (LADIS 2009) is inferred from the
   URL and file name. If the page prints a date for either, say "slides dated 2009".
3. T2's venue is not stated on the slides; do not call it "the Stanford talk" as a fact.
4. The 2010 Stanford deck was not accessible; nothing may be attributed to it.
5. T3 is `abstract only`. The slides are images; nothing from the talk body is verified.
6. I1: the graph was not seen and the figures are relative. Check the exact wording "roughly 5X"
   and "50X" again before quoting.
7. I3 was read from an Internet Archive capture, not the live page. The byline renders in
   decorative Unicode on the page; the author's name should be checked against another first-party
   page before it is printed.
8. I2: only passages were read; confirm nothing later in the article qualifies the traffic-pattern
   description.
9. No transcript of any talk was read. If the owner watches T1 or T3, record that as "watched by
   owner" with the date.
