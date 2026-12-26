# Cost (step 59): talks and incidents

Researched 2026-12-26. Robots files checked; pages fetched with curl (default
client name). Nothing was watched or listened to.

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | Erik Peterson (CloudZero), *Beyond Million Dollar Lines of Code*, InfoQ, 2024, 46:59, https://www.infoq.com/presentations/cost-effective-cloud-systems/ | partial read | Transcript passages on unit cost and code-level cost. The speaker sells a cost product |
| T2 | Molly Junck (Pinterest), *Optimizing Efficiency and Capacity Management at Web Scale on the Cloud*, QCon Plus 2021, 36:30, https://www.infoq.com/presentations/pinterest-cloud-optimization/ | partial read | Transcript passages on data, governance and projects |
| I1 | Troy Hunt, *How I Got Pwned by My Cloud Costs*, 2022, https://www.troyhunt.com/how-i-got-pwned-by-my-cloud-costs/ | partial read | Story, cause, cost, fixes (images not seen) |
| I2 | HubSpot, *Saving Millions on Logging*, part 1, 2023, https://hubspot.engineering/blog/savings-logging-part1/ | partial read | Attribution and discovery |
| I3 | HubSpot, part 2, https://hubspot.engineering/blog/savings-logging-part2/ | partial read | Retention, conversion, results |
| I4 | Dropbox, *How we optimized Magic Pocket for cold storage*, https://dropbox.tech/infrastructure/how-we-optimized-magic-pocket-for-cold-storage | partial read | Access pattern, design, savings passages |
| I5 | Amplitude, *Reducing costs with AZ-awareness*, https://amplitude.com/blog/reducing-costs-with-az-awareness | full text read | A short summary; the longer article it links to was not read. Problem and results. Robots file disallows only certain folders for AI clients |
| X1 | Prime Video Tech, monitoring cost post, https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90 | could not access | The address now serves other content. No archive copy was fetched |
| X2 | Segment, Kafka and "10 million dollar" posts, segment.com | could not access | Addresses serve a vendor home page |

## What the talks teach
- A total bill means little without a demand driver; report cost per order,
  transaction or user (T1). [verified]
- Small code details can double a bill: a DynamoDB write just over 1 KB costs
  two write units (T1, the speaker's example). [verified as said; check AWS
  docs before stating as fact]
- Debug logging is a common surprise cost (T1). [verified]
- Attribute spend to teams with named owners, take high-impact low-effort
  work first (storage tiering was one), and watch for regressions such as data
  transfer monthly (T2). [verified]

## Real incidents and cases
- **Troy Hunt, December 2021 to January 2022** (I1). A download file grew
  past the CDN's 15 GB cacheable limit, so every download came from cloud
  storage and was billed as egress at AU$0.1205 per GB. Extra cost over AU$11k
  in about a month. Found from the invoice. Fixes: firewall rule, removed
  direct links, egress alert, budget alerts.
- **HubSpot logs** (I2, I3). S3 was 45 to 50 percent of daily cost in the
  month studied; compaction to ORC kept up with only about 30 percent of
  files. Raw JSON was kept 730 days against 460 for ORC. A backfill turned
  34.7 PB of JSON into 1.47 PB of ORC in just over 8 days with 140 instances.
  Reported net savings: seven figures a year or total; re-check which.
- **Dropbox cold storage** (I4). Over 90 percent of retrievals are for data
  uploaded in the last year; cold data is erasure coded across regions instead
  of fully replicated in each, trading wide-area reads for less disk.
- **Amplitude** (I5). Cross-zone transfer had become the largest AWS expense;
  it set out to reduce data size and volume, which by the company's
  account cut it up to 70 percent for some and near zero for others.

## Numbers
From I1, I3, I4, I5 as above, read in raw page text. All are one company's
account under its own conditions and prices.

## Watch or read next
Not watched.
- Beginner: I1, a bill traced to its cause.
- Intermediate: I2 and I3, find, hypothesise, measure.
- Senior: I4, a design change that trades network for disk; T2 (36:30).

## Open items for the fact checker
- I3 says the retention change removes 63 percent of days; 460 of 730 days is
  63 percent kept, so about 37 percent removed. Do not repeat the figure.
- Dates of I4 and I5 were not confirmed from the page text.
- I5 savings figures: read the whole post.
