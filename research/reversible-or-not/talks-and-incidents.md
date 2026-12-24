# Research notes: "Which decisions are hard to reverse?" (talks, migration accounts and incidents)

Researcher pass over conference talks and first-party accounts of what reversing a decision cost.
Written sources are in `written-sources.md` in the same folder. Date of access for every URL:
2026-12-24.

**The honest limit.** No video was watched or listened to. Talks were read as the official
transcript, the speaker's own written version, or a news report, and the level says which.
First-party posts were downloaded with ordinary requests and their text (converted with `w3m`) was
read directly, not through a summarising tool. Charts and diagrams are images and were not seen.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Lines beginning **Check:** are short quotations for the fact checker, not for the page.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|--------|------|--------------|-----------------|
| T1 | Netflix Play API: An Evolutionary Architecture | Suudhan Rangarajan | QCon San Francisco 2018 (InfoQ page dated 12 Dec 2018) | 2018 | https://www.infoq.com/presentations/netflix-play-api/ | 42:02 (stated on the InfoQ page) | 2 | partial read | Raw text of the official InfoQ transcript. Read in full: the opening, the "Identity" section, all of "Type 1/2 Decisions", the start of "Evolvability" and the closing summary. Not read: the rest of "Evolvability". Slides not seen. The transcript has transcription errors (for example "Microsoft's code" where the speaker plainly means his own company's). |
| T2 | Choose Boring Technology (spoken-word version) | Dan McKinley | Speaker's own annotated slides; he says he gave it most recently at the Wikimedia Foundation's developer conference. Year not stated on the page read | undated | https://boringtechnology.club/ | not stated | 2 | partial read | Raw text of the speaker's own written version of the talk. Keyword-matched passages on innovation tokens, known and unknown unknowns, the cost function, and the Etsy activity-feed example. About 4,100 words in total; not read end to end. Slide images not seen. |
| T3 | Keynote on architecture in agile development | Molly Dishman, Martin Fowler | O'Reilly Software Architecture Conference 2015 | 2015 | https://www.infoq.com/news/2015/05/agile-architecture (InfoQ news report by Daniel Bryant, 4 May 2015) | not stated | 2 | secondary summary | Raw text of a reporter's account of the talk. The talk itself, its video and slides were not accessed. Used only as a lead. |
| M1 | New global ID format coming to GraphQL; GraphQL global ID migration update; GraphQL Legacy Global ID Deprecation Message; docs guide "Migrating GraphQL global node IDs" | GitHub | GitHub blog (10 Feb 2021; 16 Nov 2021, updated 23 Jul 2024), changelog (10 Nov 2022), current docs | 2021 to 2026 | https://github.blog/news-insights/product-news/new-global-id-format-coming-to-graphql ; https://github.blog/news-insights/product-news/graphql-global-id-migration-update ; https://github.blog/changelog/2022-11-10-graphql-legacy-global-id-deprecation-message/ ; https://docs.github.com/en/graphql/guides/migrating-graphql-global-node-ids | n/a | 1 | partial read | Raw text. First post: the whole body. Second post and docs guide: keyword-matched passages on the reason, decoding of IDs, and the migration header. Changelog entry: whole body. |
| M2 | Heads-Up: Longer EC2 & EBS Resource IDs Coming in 2016; Longer Resource IDs in 2018 for Amazon EC2, Amazon EBS, and Amazon VPC | Jeff Barr with Angela Chapman (4 Nov 2015); Nathan Taber (14 Dec 2017) | AWS News Blog; AWS Compute Blog | 2015, 2017 | https://aws.amazon.com/blogs/aws/heads-up-longer-ec2-ebs-resource-ids-coming-in-2016 ; https://aws.amazon.com/blogs/compute/longer-resource-ids-in-2018-for-amazon-ec2-amazon-ebs-and-amazon-vpc | n/a | 1 | partial read | Raw text. The opening sections of each post: what changes, who is affected, the opt-in periods. Not read: the API details and FAQ parts. |
| M3 | How Discord Stores Trillions of Messages | Discord (author name not captured) | Discord blog, 6 Mar 2023 | 2023 | https://discord.com/blog/how-discord-stores-trillions-of-messages | n/a | 1 | partial read | Raw text. Keyword-matched passages: the state of the Cassandra cluster, the decision to migrate, "A Very Big Migration", "Several Months Later". Not read: the data-services and hot-partition sections in full. |
| M4 | Upgrading GitHub.com to MySQL 8.0 | Jiaqi Liu, Daniel Rogart, Xin Wu | GitHub blog, 7 Dec 2023 (updated 21 May 2024) | 2023 | https://github.blog/engineering/infrastructure/upgrading-github-com-to-mysql-8-0/ | "12 minutes" (stated on the page) | 1 | partial read | Raw text. Keyword-matched passages: fleet size, duration, the upgrade plan, "Ability to Rollback", and the conclusion. Not read end to end. |
| I1 | Update on Basecamp 3 being stuck in read-only as of Nov 8, 9:22am CST | David Heinemeier Hansson | Signal v. Noise, 8 Nov 2018 | 2018 | https://signalvnoise.com/svn3/update-on-basecamp-3-being-stuck-in-read-only-as-of-nov-8-922am-cst/ | n/a | 1 | full text read | Raw text of the whole post, including the timeline and the "Further insight" note. The promised full postmortem was not looked for. |
| D1 | Evolutionary architecture talk (address guessed) | Neal Ford or Rebecca Parsons | InfoQ | n/a | address guessed from memory | n/a | 2 | could not access | The guessed InfoQ address returned 404. Not searched further. Supports no claim. |
| D2 | X developer documentation on post IDs | X | docs | n/a | https://developer.x.com/en/docs/x-ids | n/a | 1 | could not access | The page returned script and no readable text. Supports no claim. |
| D3 | It's time to upgrade Docker Engine (GitLab); Scaling Datastores at Slack with Vitess | GitLab; Slack | blogs | n/a | fetched by guess | n/a | 1 | discarded | Downloaded while looking for migration accounts, not read, not used. |

Written sources that also bear on incidents (Stripe's two posts, McKinley's essay) are logged in
`written-sources.md` as W10, W11 and W7.

---

## 2. What each accessed source teaches

### T1. Netflix Play API (transcript, partial read)

- The speaker takes Bezos's two types and applies them to service design, quoting the 2015 letter.
  `[verified: read in source]`
- He names three decisions his team treated as Type 1 when rebuilding one service: how tightly
  services are coupled (shared libraries and client libraries), synchronous versus asynchronous
  request handling, and the data architecture. `[verified: read in source]`
  **Check:** "The third Type 1 Decision is around data architecture."
- On coupling: one shared library had 121 dependencies and was used by almost 80% of their
  microservices, which he calls a distributed monolith. `[verified: read in source]`
- On data: if you will not isolate a data source into its own service now, at least put an
  abstraction layer in front of it so it can be moved later. `[verified: read in source]`
  **Check:** "at least ensure that there is a layer of abstraction."
- Within a Type 1 decision he splits out the reversible part: they made input and output
  non-blocking (costly to change later) and kept request processing blocking (simpler, and
  extendable later). `[verified: read in source]`
- For Type 2 decisions: pick a path, experiment, iterate. They built one of about 20 APIs first to
  learn the integration, migration and shadow-testing pattern. `[verified: read in source]`
- His rule of thumb for effort: spend 80% of the debating time on the Type 1 choices.
  `[verified: read in source]`
  **Check:** "spend 80% of the time debating and aligning on the Type 1 choices."
  This is one speaker's guidance, not a measurement.

### T2. Choose Boring Technology, spoken-word version (partial read)

- Same argument as the essay (W7): a limited number of innovation tokens; new technology has more
  known unknowns and many more unknown unknowns. `[verified: read in source]`
- States the cost comparison directly: choosing new technology is a claim that its near-term benefit
  outweighs the cost of operating it indefinitely. `[verified: read in source]`
  **Check:** "Costs to operate a technology in perpetuity tend to outstrip the convenience you get by using something different."
- Etsy built activity feeds on its existing stack instead of adding a new database, then did not
  touch the feature for years. `[verified: read in source]`

### T3. Dishman and Fowler keynote (secondary summary only)

- The reporter says Fowler called irreversibility the core driver of complexity and that the speakers
  asked architects to find what is hard to change and make it easier. `[unverified: a reporter's
  account; the talk was not accessed]` This matches W3 and W4, which were read, so the page should
  cite those and not this.

---

## 3. Real incidents and migration accounts

### I1. Basecamp 3, 8 November 2018: an integer primary key ran out

- **What happened.** Basecamp 3 was read-only for "almost five hours". `[verified: read in source]`
- **Mechanism.** An ID column on a large tracking table was a 32-bit integer and reached its maximum,
  2147483647. `[verified: read in source]`
  **Check:** "we had run out of ID numbers on an important tracking table in the database."
- **Fix.** A migration changing the column to a big integer, tested on staging, then run on
  production. It was estimated at about one hour and forty minutes; the post logs the start at
  7:52am and the database upgrade complete at 10:56am. Verification across 8 databases (4 in each of
  two data centres) followed before going back online at 12:22pm, then a second short outage from a
  cache server overwhelmed by returning load, resolved at 12:41pm. `[verified: read in source]`
- **Why it is on this page.** The author says the limit was a known problem and that the framework's
  default had moved to big integers two years earlier; the change was cheap to make at any earlier
  time and cost an outage when forced. `[verified: read in source]`
  **Check:** "We've let you down on an avoidable issue that we should have been on top of."
- **Open point.** The post title says 9:22am CST; the timeline inside starts at 7:21am CST. I could
  not reconcile the two from the post. Do not state a start time on the page without re-checking.

### M1. GitHub GraphQL global IDs, 2021 to at least 2026: an identifier format exposed to users

- **What happened.** In February 2021 GitHub said the format of its global IDs "will not support our
  projected growth" and announced a new format in three phases of three months each.
  `[verified: read in source]`
  **Check:** "Overall, the whole process should take 9 months"
- **Mechanism.** The old IDs encoded data. Clients had stored them in caches and records, and some
  decoded them to learn an object's type, although GitHub says IDs are opaque and "should not be
  decoded". `[verified: read in source]`
- **How it went.** 16 Nov 2021: phase one declared complete (new objects get new IDs). 10 Nov 2022:
  deprecation warnings begin for queries that use legacy IDs. The docs guide read on 2026-12-24
  still says both formats are supported and the legacy one "will be closing down", with no date.
  `[verified: read in source]`
- **Technique used.** Both formats accepted in parallel; a request header that returns the new ID
  for an old one so clients can convert stored values; warnings before removal.
  `[verified: read in source]`

### M2. AWS EC2 resource IDs, 2015 to 2018: lengthening an identifier customers parse and store

- **What happened.** In November 2015 AWS announced IDs would grow from 8 characters after the prefix
  to 17, for instances, reservations, volumes and snapshots, with an opt-in period through December
  2016. In December 2017 it announced the same for the remaining EC2 resource types, opt-in January
  to June 2018, default from July 2018. `[verified: read in source]`
- **Mechanism of the cost.** Only systems that parse or store the IDs are affected, which is why the
  change needed years of notice. `[verified: read in source]`
  **Check:** "Only systems that parse or store resource IDs might be impacted."
- **Technique used.** Existing resources keep their short IDs indefinitely; new format is opt-in per
  account, region and resource type before it becomes the default. `[verified: read in source]`
- AWS does not say in the parts read why the longer format was needed. `[verified: absence noted]`

### M3. Discord messages store, Cassandra to ScyllaDB, 2022: replacing the primary datastore

- **What happened.** Discord's message store grew from 12 Cassandra nodes in 2017 to 177 at the
  start of 2022, holding trillions of messages, and had become high-toil. They moved it to ScyllaDB.
  `[verified: read in source]`
- **How long.** The decision to migrate all databases came first; by 2020 every database but this
  one had moved. For this one, the first tool gave an estimate of three months; a rewritten migrator
  gave nine days and ran at up to 3.2 million messages a second. The cutover was in May 2022.
  `[verified: read in source]`
  **Check:** "by 2020, we had migrated every database but one to ScyllaDB."
- **Technique used.** Dual writes of new data to both stores while history was copied; a data
  service layer in front of the database, built before the migration. `[verified: read in source for
  dual writes; the data-service section was only skimmed by keyword]`
- **Result stated.** 177 Cassandra nodes became 72 ScyllaDB nodes. `[verified: read in source]`
- **What the post does not give.** Total engineer time, or the elapsed time from the decision to the
  May 2022 cutover.

### M4. GitHub MySQL 5.7 to 8.0, 2023: keeping a way back during a large change

- This is an upgrade, not a reversal, but it shows what it costs to keep a change reversible.
- The fleet was 1200+ hosts, 300+ TB, 50+ clusters, 5.5 million queries per second; the work "took
  over a year". `[verified: read in source]`
- They kept replicas on the old version, fed by replication from the new primary, so they could go
  back without data loss. On clusters with many kinds of client that backward replication broke
  "in a matter of hours", closing the window for going back. `[verified: read in source]`
  **Check:** "we still needed the ability to rollback at every step"
- Lesson for the page: a way back has an expiry. Once new writes use something the old system cannot
  represent, the door closes. `[derived]` from the passage above.

### Stripe (logged as W10, W11 in the written notes)

- API contract: every version since 2011 still served as of August 2017; almost a hundred breaking
  changes absorbed by per-account version pinning. `[verified: read in source]`
- Data model: Subscriptions moved out of the Customer record by a four-step dual-write migration
  over hundreds of millions of objects, with no downtime. `[verified: read in source]`

---

## 4. Numbers

| Number | Source and date | Context |
|---|---|---|
| 2147483647, the largest value of the integer column | I1, 8 Nov 2018 | Stated in the post. Equals 2^31 − 1 `[derived]`. |
| "almost five hours" read-only | I1 | Author's own summary on the day. |
| Migration estimated at "about one hour and forty minutes" | I1 | Estimate before it ran, for one very large table. |
| 8 databases to verify (4 per data centre, two data centres) | I1 | As stated. |
| Three phases of 3 months, 9 months overall, planned | M1, 10 Feb 2021 | A plan, not an outcome. |
| 8-character IDs become 17-character | M2, 4 Nov 2015 and 14 Dec 2017 | Characters after the resource prefix. |
| "about 13 months" from announcement to default for the first resource types | M2, 4 Nov 2015 | A plan at the time. I did not verify the date it took effect. |
| 12 Cassandra nodes in 2017; 177 at the start of 2022; 72 ScyllaDB nodes after | M3, 6 Mar 2023 | One cluster, the messages store. |
| Migration estimate three months, then nine days after a rewrite; up to 3.2 million messages per second | M3 | The data copy only, not the project. |
| 1200+ hosts, 300+ TB, 50+ clusters, 5.5 million queries per second; over a year | M4, 7 Dec 2023 | GitHub's MySQL fleet at the time of the upgrade. |
| 121 dependencies in one shared library; used by almost 80% of microservices | T1, QCon SF 2018 | Spoken figures in a transcript with known transcription errors. Re-check before use. |
| About 20 APIs in the rebuilt service | T1 | Spoken; the transcript reads "maybe 20 or APIs". |
| 80% of debating time on Type 1 choices | T1 | Advice, not measurement. |

Derived arithmetic:

- I1: 7:52am to 10:56am is 3 hours 4 minutes for a change estimated at 1 hour 40 minutes, nearly
  double. `[derived]` The post does not say the 10:56 entry covers only that migration, so treat the
  comparison as approximate.
- I1: 7:21am (first alert) to 12:22pm (back online) is 5 hours 1 minute, consistent with "almost
  five hours". `[derived]`
- M1: 10 Feb 2021 to 16 Nov 2021 is about nine months for phase one alone, the time planned for all
  three phases. 10 Feb 2021 to 10 Nov 2022 is 21 months to the first deprecation warnings.
  10 Feb 2021 to 24 Dec 2026 is about five years ten months with the old format still accepted
  according to the docs guide. `[derived]`
- M2: 4 Nov 2015 (first announcement) to July 2018 (all new EC2 resources on long IDs) is about 32
  months. `[derived]` Old IDs were never changed.

---

## 5. Watch or read next

None of these talks was watched. Lengths are given only where a fetched page states them.

Beginner friendly:

1. Dan McKinley, "Choose Boring Technology", spoken-word version (T2). Length not stated. The
   speaker's own annotated slides, readable as text; the clearest case that a technology choice is
   paid for long after it is made. Read in part.
2. David Heinemeier Hansson, the Basecamp read-only post (I1). About 900 words. A plain account of a
   one-line decision that became a five-hour outage. Read in full.

Senior:

3. Suudhan Rangarajan, "Netflix Play API: An Evolutionary Architecture" (T1). 42:02 per the InfoQ
   page, with a full transcript. A team naming which of its own decisions were one-way and why.
   Transcript read in part.
4. GitHub, "Upgrading GitHub.com to MySQL 8.0" (M4). "12 minutes" per the page. What keeping a way
   back costs at scale, and how the way back can close by itself. Read in part.
5. Discord, "How Discord Stores Trillions of Messages" (M3). Length not stated. A primary datastore
   replaced under load, with the dual-write step shown. Read in part.

---

## 6. Open items for the fact checker

- I1: the title's 9:22am against the timeline's 7:21am. Check the post, and look for the later full
  postmortem if a start time or duration is to be stated precisely.
- M1: confirm on the day of checking that the docs guide still describes the legacy format as not
  yet removed. I found no sunset date; absence of one is not proof that the old IDs still work.
- M1: the second blog post carries an "Updated July 23, 2024" note; I did not find what changed.
- M2: the parts read do not say when the 2016 deadline actually took effect, or why longer IDs were
  needed. Do not state either.
- M3: the sentence about a data service layer in front of the database was read by keyword only.
  Re-read "Data Services Serving Data" before the page leans on it.
- T1: figures are from a machine or human transcript with visible errors. Re-check 121 and 80%
  against the slides (downloadable from the InfoQ page; not opened).
- T2: the event and year of the talk are not stated on the page read.
- T3 supports nothing; it is a lead only.

---

## 7. Could not source

- Any talk on this subject at `transcript read` level in full: T1 was read in part, T2 in part, T3
  only through a reporter.
- A talk by Fowler on irreversibility in his own words: only the InfoQ report of the 2015 keynote.
- X (Twitter) on its move to 64-bit and string IDs: the documentation page returned no readable
  text.
- A first-party account of retiring a public API version with the elapsed time and effort stated.
  Stripe (W10) says only that it expects to retire old versions eventually.
- A first-party account that gives engineer-months for a datastore or identifier migration. M3 and
  M4 give elapsed time and fleet size, not effort.
- Basecamp's full postmortem for I1.
- A first-party account of changing a tenancy model, a region model or a promised consistency level
  after launch.
