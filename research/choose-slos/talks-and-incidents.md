# Research notes: "What should you promise? Choosing targets for speed and uptime" (talks and incidents)

Slug: `choose-slos`. Step 3 of the path. Companion to `written-sources.md` in this folder. Date of
access for every URL: 2026-12-24.

**The honest limit.** No video or audio was watched or listened to. For each talk the strongest
thing read is named: an official transcript, the slide text, or the abstract. Pages were
downloaded with a plain request and converted to text (`w3m`); the text itself was read, not a
tool's digest. Web search was used only to find addresses. Slide charts and images were not seen:
slide text only.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]` as in the written file.
Short quotations are **for the fact checker, not for the page**, each under 25 words.

---

## 1. Source access log

| ID | Title | Speaker / author | Event, year | URL | Length (if a fetched page states it) | Access level | How it was read |
|----|-------|------------------|-------------|-----|------|--------------|-----------------|
| T1 | How NOT to Measure Latency | Gil Tene (Azul Systems) | QCon San Francisco 2015 | https://www.slideshare.net/InfoQ/how-not-to-measure-latency-60111840 | n/a | slides read | Slide text as extracted on InfoQ's own SlideShare upload, raw text. All text slides read; every chart and plot not seen, so any point made only by a chart is missing. Slides carry "©2015 Azul Systems" and "Presented at QCon San Francisco". |
| T1a | same talk, InfoQ recording page | Gil Tene | QCon SF 2015; page dated 2016 per the library survey | https://www.infoq.com/presentations/latency-response-time/ | 54:23 | abstract only | Page opened: it gives the length and a summary, and has no transcript. Video not watched. |
| T1b | same talk, conference page | Gil Tene | QCon SF 2015 | https://qconsf.com/sf2015/presentation/how-not-measure-latency.html | 50-minute slot (10:35 to 11:25) | abstract only | Abstract read. Confirms title, speaker and event. |
| T1c | same talk, community captions | n/a | n/a | amara.org (subtitle files found by search) | n/a | not used | Captions on a community subtitle site are not the official source. Not fetched, per the talks skill. |
| T2 | Cultivating Production Excellence | Liz Fong-Jones (Honeycomb, formerly Google SRE) | InfoQ Live; page dated 2 Jan 2021 | https://www.infoq.com/presentations/measuring-service-level-objectives/ | 22:50 | partial read | Official InfoQ transcript, raw text. Read the sections from "We Need Service Level Indicators" through "Perfect SLO > Good SLO >>> No SLO", and the risk-analysis passage near the end. Opening and observability sections skimmed only. Video not watched. |
| T3 | Stop Talking & Listen; Practices for Creating Effective Customer SLOs | Cindy Quach (Google, Customer Reliability Engineering) | QCon (city and year not read on page; URL slug says 2019) | https://www.infoq.com/presentations/slo-pitfalls-2019/ | 50:09 | partial read | Official InfoQ transcript, raw text. Only passages found by searching for the target rule of thumb, dependencies and contracts were read, plus the summary. Most of the transcript not read. Video not watched. |
| T4 | Embrace Complexity; Tighten Your Feedback Loops | Fred Hebert | InfoQ (event not read) | https://www.infoq.com/presentations/complexity-feedback-loops/ | 35:49 | abstract only | Page opened and confirmed to have a transcript; transcript not read. Listed as a lead only. A search digest says he argues against treating budget attainment as a goal: `secondary summary`, supports no claim. |
| I1 | Incident Report: Running Dry on Memory Without Noticing | Liz Fong-Jones (Honeycomb) | incident of 6 Nov 2019; page "Updated: February 23, 2023" | https://www.honeycomb.io/blog/incident-report-running-dry-on-memory-without-noticing | n/a | full text read | Whole post, raw text. Two graphs not seen. First-party. |
| I2 | The Global Chubby Planned Outage (sidebar in SRE book ch. 4) | Marc Alvidrez (Google) | 2016/2017 book | https://sre.google/sre-book/service-level-objectives/ | n/a | full text read | Whole sidebar. First-party. |
| I3 | Evernote's SLO Story; The Home Depot's SLO Story (SRE Workbook ch. 3) | Evernote and Home Depot engineers | 2018 (from memory) | https://sre.google/workbook/slo-engineering-case-studies/ | n/a | partial read | See row W9 of the written file for exactly which parts. First-party accounts published by Google. |
| I4 | Challenges with Implementing SLOs | Danyel Fisher (Honeycomb) | page "Updated: March 26, 2020" | https://www.honeycomb.io/blog/challenges-with-implementing-slos | n/a | partial read | See row W20 of the written file. First-party. |

Failed or discarded:

- Two guessed InfoQ addresses for Fong-Jones talks returned 404 (wrong addresses, not refusals);
  the right page (T2) was then found by search.
- A guessed Brendan Gregg blog address returned 404; his Frequency Trails pages were used instead
  (written file).
- No SREcon talk was researched: USENIX pages were not opened in this pass. Listed under
  "Could not source".
- Educational channels (tier 3): none consulted.

---

## 2. What each accessed source teaches

### T1, Tene, slides only

- Latency is a property of each operation, and what matters is how the whole set behaves, not one
  summary number. `[verified: read in source]` (slide "Latency Behavior")
- Latency is not normally distributed; standard deviation misleads. One slide's example: mean
  0.06 ms, standard deviation 0.21 ms, 99.999th percentile 38.66 ms, labelled about 184 standard
  deviations from the mean. `[verified: read in source]` The data set behind it is not described
  in the slide text.
- "You can't average percentiles. Period." The slide's demonstration: per-minute maximums of
  [1, 0, 3, 1, 601, 4, 2, 8, 0, 3, 3, 1, 1, 0, 2] average to 42, a number that describes nothing.
  Also: an hour's 99.999th percentile cannot be rebuilt from many ten-second 99th percentile
  reports. `[verified: read in source]`
- The 99th percentile is not rare from a user's point of view. The slide's worked example: a
  session of 5 page loads averaging 40 resources each. Share of users who see nothing worse than
  the 95th percentile: about 0.003%. Share who see at least one response beyond the 99.9th: about
  18%. Slide headline: "MOST page loads will experience the 99%'lie server response".
  `[verified: read in source]`
- The median is close to useless for user experience: the slide calls it the number that
  "99.9999999999% of page views can be worse than". `[verified: read in source]` (The exact basis
  of that figure is not on the slide text.)
- Always plot the maximum: "If you are not measuring and/or plotting Max, what are you hiding
  (from)?" `[verified: read in source]`
- Coordinated omission: a load generator or monitor that waits for a slow response before sending
  the next request stops measuring exactly when the system is stalled. Slide example: a system
  that answers in 1 ms for 100 seconds then stalls for 100 seconds. Measured naively: 10,000
  results at 1 ms and one at 100 s, overall average 10.9 ms, 99.99th percentile 1 ms. Measured
  properly the median is 1 ms, the 75th percentile about 50 s and the 99.99th about 100 s, overall
  average about 25 s. The slides say this "usually" turns a response-time metric into a
  service-time metric. `[verified: read in source]`
- Requirements should be stated as percentile goals at a load, for example "99%'ile < 5msec" or
  "99.9%'ile < 10msec", and capacity judged as the throughput sustained while meeting them
  ("Sustainable Throughput"). `[verified: read in source]`
- Anything Tene said aloud beyond the slide text is `[unverified: memory]` and supports no claim.

### T2, Fong-Jones, transcript sections

- A target needs three parts: what a good event is, a window, and a percentage. Her example:
  99.9% of events good over the past 30 days, where good means HTTP 200 served in under 100 ms.
  `[verified: read in source]`
- Why a window of weeks and not a day: "If I were 100% down yesterday and I said I'm 100% up
  today, you wouldn't believe me." `[verified: read in source]`
- Availability as good events over eligible events: some events are excluded from the count
  altogether. `[verified: read in source]`
- How to find the latency threshold when nobody knows: ask product or user-research colleagues, or
  slow the system artificially for internal users and note when it feels sluggish.
  `[verified: read in source]`
- "A good SLO barely keeps your users happy." Setting it higher wastes money and delivery speed;
  very high nines are incompatible with shipping on a regular cadence. `[verified: read in source]`
- Error budget is one minus the target. Her arithmetic: 99.99% allows 1 failure in 10,000; at 10
  million requests a day that is 1,000 failures a day. `[verified: read in source]`
- Using the budget: if it will run out in hours, wake someone; if in days, wait for the working
  day. Leftover budget can be spent on experiments and speed; a blown budget means slowing feature
  work. `[verified: read in source]`
- Budget-based measurement catches brownouts (partial failure) that up-or-down probes miss.
  `[verified: read in source]` Her own incident report (I1) is the worked case.
- Start with what you can measure today, even load balancer logs; revise later, in either
  direction. `[verified: read in source]`
- Risk example: a database server that fails every two months and takes every user down for two
  hours "seriously impairs" four nines. `[verified: read in source]` `[derived]`: two hours is
  120 minutes against a yearly four-nines allowance of 52.6.

### T3, Quach, transcript passages only

- Rule of thumb from Google's customer reliability team: the target should capture the level
  that, "if they're barely met, would keep most customers happy". `[verified: read in source]`
- On dependencies, in answer to an audience question: "you can't build a five nines service on a
  three nines dependency." `[verified: read in source]`
- Everything else in this talk was not read.

---

## 3. Real incidents and first-party accounts

### I1. Honeycomb, 6 November 2019: a brownout the uptime check missed

- **What happened.** For four periods of about 20 minutes each, Honeycomb rejected 1% to 3% of
  customer telemetry at ingest. `[verified: read in source]`
- **Mechanism.** A slow memory leak grew at the same rate on every ingest server, so they all
  crashed within minutes of each other, failing in-flight requests and leaving new ones without a
  healthy backend; then it repeated hours later. `[verified: read in source]`
- **Why it matters for this page.** The end-to-end up-or-down probe did not catch it (it fired
  only when two probes happened to land in the failing 1%, then "recovered"). The measurement of
  the objective on customer response codes did, within minutes, and gave an immediate damage
  estimate against a quarterly budget of under 0.1% errors. `[verified: read in source]`
- **What went wrong anyway.** The budget alert was not set to page, because the feature was still
  in beta. An engineer who was not on call noticed it; nobody declared an incident; the team
  fixed on the wrong cause (the cloud provider's load balancers) and it took several hours to find
  the leak. `[verified: read in source]`
- **Fix.** Reverted the commit. Process changes: believe budget alerts, declare incidents sooner,
  and make user-facing budget alerts page the on-call engineer. `[verified: read in source]`
- **Lesson usable on the page.** A target does nothing unless missing it triggers an agreed
  action by a named person. `[derived]`
- `[derived]` arithmetic for scale only: 3% errors against a 0.1% quarterly budget is a burn rate
  of 30, which would use a 90-day budget in 3 days if sustained. The post does not state this.

### I2. Google Chubby: too reliable for its users' good

- **What happened.** Google's global lock service failed so rarely that other teams built on it as
  though it never would. When it did fail, their services failed visibly to end users.
  `[verified: read in source]`
- **Fix.** The team holds the service to its target and no better: in a quarter where real
  failures have not used the allowance, they take it down on purpose, to expose unsafe
  dependencies soon after they are added. `[verified: read in source]`
- No dates, durations or figures are given in the sidebar.

### I3. Evernote and The Home Depot: setting first targets

- **Evernote.** After moving to a cloud provider, set a first target of 99.95% uptime over a
  calendar month, chosen from discussions with support and product staff and from user feedback.
  Measured by an outside prober polling a status page every minute, with a second location
  confirming before counting a node down. Maintenance windows count as downtime. Reviewed monthly
  with the provider; the target definition is revisited every six months and was already on its
  third version after about nine months. Guiding principle: "Perfect is the enemy of good."
  `[verified: read in source]`
- Evernote used the measure to settle a dispute: asked for five release windows in a compressed
  period in 2017, the teams computed the customer impact against the target and cut it to two.
  `[verified: read in source]`
- **Home Depot.** Before: no targets at all; the nearest thing to a customer-facing measure was
  the count of support tickets; teams could not tell whether a dependency could support their own
  target. After: every service publishes availability and latency targets for the calls other
  services make to it, percentiles and not averages, server errors only. Summed up as VALET
  (volume, availability, latency, errors, tickets). `[verified: read in source]`
- Neither account reports a missed target with numbers.

### I4. Honeycomb on its own targets

- An internal objective shown in the post had burned almost three times its budget (the display
  reads minus 176% remaining), partly from a crash weeks earlier, and the team says it had not met
  its 99.5% goal at any time in the previous 30 days. `[verified: read in source]` (The sentence in
  the post is worded "never exceeded our goal of 99.5%"; fact checker should re-read it.)
- Their early indicators "tested the wrong things"; counting every status of 400 or above mixed
  users' mistakes with their own failures. `[verified: read in source]`
- Teams were slow to adopt the objectives until an incident that the objective caught long before
  ordinary alarms (I1). `[verified: read in source]`

---

## 4. Numbers

| Number | Source | Date | Context |
|---|---|---|---|
| 5 page loads x 40 resources: about 0.003% of users see nothing worse than the 95th percentile; about 18% see something beyond the 99.9th | T1 slides | 2015 | Tene's illustrative session, requests assumed independent |
| Stalled-system example: naive average 10.9 ms and 99.99th percentile 1 ms, against a true average of about 25 s | T1 slides | 2015 | constructed example |
| Mean 0.06 ms, standard deviation 0.21 ms, 99.999th percentile 38.66 ms | T1 slides | 2015 | unnamed data set; a chart I could not see sits behind it. Use with care or not at all |
| 99.99% at 10 million requests a day allows 1,000 failures a day | T2 transcript | 2021 | spoken example |
| 1% to 3% of ingest rejected, four periods of about 20 minutes; quarterly budget under 0.1% errors | I1 | incident 6 Nov 2019 | Honeycomb's own report |
| 99.95% over a calendar month, probed every minute | I3 (Evernote) | about 2017 to 2018 | |
| 99.5% goal; display at minus 176% budget remaining | I4 | 2020 | Honeycomb internal objective |
| Talk lengths: 54:23 (T1a), 22:50 (T2), 50:09 (T3), 35:49 (T4) | the InfoQ pages | read 2026-12-24 | |

Derived checks `[derived]`:

- 5 x 40 = 200 requests. 0.95^200 = 0.0035%, matching "about 0.003%". 1 minus 0.999^200 = 18.1%,
  matching "about 18%".
- Naive average in the stall example: (10,000 x 1 ms + 100,000 ms) / 10,001 = 11.0 ms; the slide
  says 10.9. Close; the slide's exact count is not stated.
- 10,000,000 x 0.0001 = 1,000.

No number in this file was seen only through a tool's digest.

---

## 5. Watch or read next

None of the talks below was watched by the researcher. Recommendations rest on the transcript,
slides or abstract as stated.

Beginner friendly:

1. Liz Fong-Jones, "Cultivating Production Excellence", InfoQ, 22:50, with full transcript. The
   shortest complete statement of indicator, target, window and budget found. Basis: transcript
   sections read.
2. Honeycomb, "Incident Report: Running Dry on Memory Without Noticing". A 5-minute read. A real
   case of a budget measure seeing what an uptime check missed, and of an alert nobody owned.
   Basis: full text read.
3. SRE Workbook ch. 3, the Evernote story. About 10 minutes. A first target chosen and revised by
   a real company. Basis: partial read.

Senior:

4. Gil Tene, "How NOT to Measure Latency", QCon SF 2015, 54:23 on InfoQ. Why percentile figures
   are often wrong before any target is set on them. Basis: slide text only; the charts carry
   much of the argument and were not seen.
5. Cindy Quach, "Stop Talking & Listen; Practices for Creating Effective Customer SLOs", InfoQ,
   50:09, with transcript. Basis: a few passages and the summary only; recommended on the
   strength of the official summary, and the ledger should say so.

---

## 6. Open items for the fact checker

- Re-read the Honeycomb sentence about the 99.5% goal (I4); its wording is ambiguous.
- T1 is `slides read`. Any claim about what Tene "says" must be limited to slide text. The
  SlideShare upload is by InfoQ, the recording's publisher; confirm that counts as an official
  slide source.
- T2 and T3 are `partial read` of official transcripts, not `transcript read`. A checker who reads
  either whole may raise the level.
- T3's event year and city were not read on the page.
- The burn-rate figure for I1 is my arithmetic, not Honeycomb's.
- I2 has no dates or numbers; do not add any.

## 7. Could not source

- A transcript of the Tene talk from an official source. InfoQ publishes none for it; community
  captions exist and were deliberately not used. The talk stays at `slides read`.
- Any SREcon talk on choosing targets: none opened in this pass.
- A first-party postmortem in which a company states that it missed a contractual figure and paid
  credits, with numbers.
- A first-party account with figures of a team that set a target too high and had to lower it.
  Evernote and Honeycomb describe revising targets but give no before-and-after numbers.
- The Strange Loop recording of the Tene talk: not checked.
