# Fact check: read-replicas, round 1

**Verdict: FAIL**

One claim is `not supported`: the date on GitHub's five-second rule ("before
2017"). The source does not give that date. It is a one-word fix. Five more
claims are true but need a wording fix, two of them on points the writer
flagged (Shopify's "permanent damage" and the PostgreSQL pause-or-cancel
paraphrase). Nothing is `could not verify`. Every link resolves. The ledger's
access levels match the research log, with two small notes.

Checked on 2026-12-24. Page: `content/decisions/read-replicas.md`. Images:
the three SVG files in `content/assets/read-replicas/`.

## Counts

| Verdict | Count |
|---|---|
| supported | 62 |
| supported with a wording fix | 5 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 21 |
| Total | 89 |

Twenty of the 21 own inferences are labelled on the page and hold. One
(claim 18) holds but is not in the "Our own reasoning" list.

## How sources were opened

All nineteen ledger sources were downloaded again this round, in a temporary
directory outside the repository, and converted to text (`w3m` for HTML,
`pdftotext` for the lecture notes). I read the passages in the source text
itself. No summarising tool was used. The MySQL manual refused a plain
scripted request and answered a second request that sent ordinary browser
headers. For Datadog I read the markdown rendition the site serves, as the
researcher did. I also opened the InfoQ transcript of the Cloudflare talk,
only to check the page's closing note about it. Figures and charts inside the
sources were not seen. No video was watched.

## Claims

Abbreviations: "PG standby" is the PostgreSQL page "Log-Shipping Standby
Servers"; "PG hot standby", "PG failover" and "PG comparison" are the other
three PostgreSQL pages in the ledger; "freno" is the 2017 GitHub post.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A read replica is a second server that keeps a copy and answers from it; the copy is always slightly behind | Short answer | supported | PG standby: a standby "can also be used for read-only queries"; in asynchronous replication "there is always a short window where changes on the primary may not yet be visible on the standby". freno: "nonzero delay" | none |
| 2 | Add replicas when a tuned database still cannot answer its reads; send only reads that can be slightly old; the rest stay on the primary by default | Short answer | own inference | Labelled ("Fix the query first"; "Start with every read on the primary"). Consistent with RDS ("scaling beyond the compute or I/O capacity of a single DB instance for read-heavy database workloads") and MongoDB's default | none |
| 3 | Replicas do not help with too many changes or too much data | Short answer | supported | freno: a replica must "manage both read traffic and massive changes coming from the replication stream". PG comparison: log shipping "can only be done for the entire database server" | none |
| 4 | Replicas do not help with one slow query | Short answer, table | own inference | Labelled in the body and the list. Holds: a physical replica is a copy of the same data and indexes | none |
| 5 | "A replica is not a backup" | Short answer | supported | GitLab postmortem: replication "primarily used for failover purposes and not for disaster recovery". PG standby: restoring from a base backup "only offers a solution for disaster recovery, not high availability", so the two are separate things | none |
| 6 | The stock book comparison | In plain words | own inference | Labelled. It matches the mechanism: changes go to the original first and reach the copies later | none |
| 7 | The primary takes every write and sends each change, in order, to the others, which apply them in the same order | In plain words | supported | Kleppmann notes, "Database leader replica": the leader "commits those transactions in a total order" and "the followers apply those changes in commit order" | none |
| 8 | "Your application cannot write to it" | In plain words | supported | PG hot standby: connections are "strictly read-only; not even temporary tables may be written". RDS: a read replica "allows only read-only connections" | none |
| 9 | Diagram 1: writes to the primary, reads to replicas, changes arrive a moment later, that delay is the lag | `primary-and-replicas.svg`, alt text | supported | Same passages as claims 1 and 7. All text in the file agrees with the alt text and the page | none |
| 10 | By default in PostgreSQL and MySQL the primary does not wait for replicas; it confirms once it has saved the write itself | In plain words | supported | PG standby: "Streaming replication is asynchronous by default". MySQL manual: "MySQL replication by default is asynchronous ... The source does not know whether or when a replica has retrieved and processed the transactions" | none |
| 11 | So a replica is always a little behind: replication lag | In plain words | supported | As claim 1. freno defines replication lag in the same words | none |
| 12 | Every replica must apply every write, so replicas add room for reads only | In plain words | supported | PG hot standby: a huge data load on the primary "will generate a similar stream of WAL records on the standby". freno, as claim 3 | none |
| 13 | Table: more reads than one server can answer, yes | When to choose | supported | RDS use cases: "You can direct this excess read traffic to one or more read replicas" | none |
| 14 | Table: big reports, yes, on a replica of their own | When to choose | supported | RDS: "business reporting queries to run against a read replica, rather than your production DB instance". "Of their own" is the page's labelled advice | none |
| 15 | Table: the primary might die, yes as a standby; a standby is a replica kept ready to take over | When to choose | supported | PG comparison: the standby "can be quickly made the new primary database server" | none |
| 16 | Table: too many writes, no; every write goes to one server and each replica applies it too | When to choose | supported | Kleppmann (single leader commits all transactions); freno and PG hot standby as claim 12. Datadog also calls its PostgreSQL "a single-writer system" | none |
| 17 | Table: too much data, no; each replica is a full copy | When to choose | supported | PG comparison: "can only be done for the entire database server" | none |
| 18 | Table: a replica copies a mistaken delete as faithfully as anything else. Keep backups | When to choose | own inference | Holds: it follows from claim 7. But no source read says it in this form (GitLab's deletion was of files on the primary, not a replicated delete), and it is not in the "Our own reasoning" list | Add to the list: "A replica copies a mistaken delete: it follows from replicas applying every change" |
| 19 | Every read on the primary is what MongoDB does by default | Then: which reads | supported | MongoDB manual: "By default, an application directs its read operations to the primary member" | none |
| 20 | Shopify "points out that an old answer used this way does permanent damage" | Then: which reads | supported with a wording fix | Shopify: a result assembled from several queries that hit replicas with different lag can be inconsistent, and "if these mangled datasets are used to inform future writes, then we're really in trouble". Two problems. Shopify does not say "permanent damage"; that phrase comes from the research notes' gloss. And Shopify's case is a mismatched result from several replicas, not one old answer | "Shopify, the online shop platform, warns of real trouble when mismatched replica data feeds a write." (one word shorter). If "permanent" is wanted, it must go in the own-reasoning list |
| 21 | A read inside a group of steps that also writes: a PostgreSQL replica refuses the write | Then: which reads | supported | PG hot standby: the list of statements a standby rejects, including data changes and row locks | none |
| 22 | A user's reads straight after their own write: otherwise people save a change and do not see it | Then: which reads | supported | Kleppmann notes: "you post an update on a social network, then refresh the page, and don't see the update" | none |
| 23 | "The usual first tool": send that user's reads to the primary for a short, fixed time | Then: which reads | own inference | Labelled ("suggesting a fixed window as the place to start"). Two first-party examples (GitHub, GitLab) support "usual" well enough | none |
| 24 | GitHub "used five seconds before 2017" | Then: which reads | not supported | freno (published October 2017): "Before freno, web and API GET requests were routed to the replicas only if the last write happened more than five seconds ago." The five seconds is right. The date is not in the source. The post says "before freno" and never says when freno went live; its own examples are dated 2017, so the rule may well have been in use during 2017 | "GitHub, the code hosting site, once used five seconds." (one word shorter). The ledger row already carries the year of the post |
| 25 | GitLab's built-in load balancer uses up to 30 seconds and goes back to replicas sooner if they have caught up | Then: which reads | supported | GitLab docs, "Primary sticking": "for up to 30 seconds. GitLab reverts to using replicas as soon as they have caught up". "Built in": "no external load balancer required" | none |
| 26 | "A standby and a read replica want opposite settings." PostgreSQL says a standby should never fall far behind | Give each replica one job | supported | PG hot standby: for high availability "it's best to set the delay parameters relatively short, so that the server cannot fall far behind the primary"; for long-running queries "a high or even infinite delay value may be preferable". "Opposite settings" is a fair summary of short against long | none |
| 27 | A replica for long queries "may need to pause copying while a query runs". Everyone on it then sees older data. "If the pause is capped, the long query is cancelled instead" | Give each replica one job | supported with a wording fix | PG hot standby: the standby "must either delay application of the WAL records ... or else cancel the conflicting query"; a long query "could cause other sessions on the standby server to not see recent changes"; "Once the delay ... has been exceeded, conflicting queries will be canceled". Two slips. What pauses is applying changes, not copying: the standby keeps receiving them. And a capped pause does not cancel the query "instead"; the pause runs first and the query is cancelled when the cap is reached | "...may need to hold back changes while a query runs. During that pause, everyone reading from that replica sees older data. If the pause is capped, the query is cancelled at the cap." (two words longer; the fixes to claims 20, 24 and 79 each give one back) |
| 28 | Do not run reports on the replica users read from; do not count a busy read replica as your standby | Give each replica one job | own inference | The first is labelled. The second follows from claim 26 and holds | none |
| 29 | Diagram 2: three questions in order, with the four outcomes | `three-questions.svg`, alt text | own inference | Labelled ("the order of the three questions"). The SVG text, its description and the alt text agree. One loose pointer: the box says "keep a spare replica: see How it fails", but the spare-replica advice is in the paragraph under the picture; "How it fails" gives the related defence (size "the replicas that would remain") | Optional: none needed |
| 30 | To answer question 3, add up reads and writes; if no, keep one more replica than the reads need and know the rebuild time | The decision in one picture | own inference | Labelled. Consistent with the Cloudflare case | none |
| 31 | Amazon RDS bills a replica as a full database server | What it costs | supported | RDS: "Read replicas are billed as standard DB instances at the same rates as the DB instance class used for the replica" | none |
| 32 | Google's documentation warns that a replica smaller than its primary can fall behind | What it costs | supported | Cloud SQL for MySQL, "Ensure replica is adequately provisioned": "A replica instance that is smaller than the primary instance ... can experience replication lag" | none |
| 33 | Budget one more server of the primary's size for each replica | What it costs | own inference | Labelled. Follows from claims 31 and 32 | none |
| 34 | Stale answers: some readers will see old data; you choose which | What it costs | supported | MongoDB: non-primary modes "may return stale data ... Ensure that your application can tolerate stale data". Shopify: any application using replicated data "has to accept that it will be somewhat out of date" | none |
| 35 | A decision for every read | What it costs | own inference | Labelled ("This cost is our judgement") | none |
| 36 | More to run: measure lag, a practised rebuild, a plan for a dead primary | What it costs | supported | PG failover: regular switching "serves as a test of the failover mechanism"; "Written administration procedures are advised". GitLab postmortem: the rebuild was manual and poorly documented | none |
| 37 | PostgreSQL does not include software that notices a dead primary and puts a standby in its place | What it costs | supported | PG failover: "PostgreSQL does not provide the system software required to identify a failure on the primary and notify the standby database server". The source says "notify"; the page says "puts a standby in its place", which is the purpose of the notice | Optional: "notices a dead primary and tells the standby" (shorter) |
| 38 | A hidden dependency: once replicas carry most reads, losing them takes the site down | What it costs | own inference | Labelled. Holds with the page's "may". Note that in the Cloudflare case the service was degraded, not fully down | none |
| 39 | PostgreSQL: lag typically under one second if the replica is powerful enough to keep up | Rough numbers | supported | PG standby: "typically under one second assuming the standby is powerful enough to keep up with the load" | none |
| 40 | GitHub, 2017, MySQL: under a second expected; one snapshot of four groups showed 0.04 to 0.39 seconds | Rough numbers | supported | freno: "we commonly expect sub-second replication lag"; the chat example lists four clusters at 0.095, 0.070, 0.042 and 0.393 seconds | none |
| 41 | Aurora replicas share one set of disks with the primary; lag usually much less than 100 milliseconds | Rough numbers | supported | Aurora guide: all instances "see the data in the cluster volume as a single logical volume"; "This lag is usually much less than 100 milliseconds after the primary instance has written an update" | none |
| 42 | None is a limit; Amazon and GitHub say lag rises under heavy writes; no independent measurement found | Rough numbers | supported | Aurora: with "a large amount of write operations ... you might see an increase in replica lag". freno: large operations "may easily introduce replication lag". The last part is a statement about the project's own search and matches the research log | none |
| 43 | 100 + 0.3 × 1,000 = 400, down from 1,100; 700 reads to replicas; 350 each on two; each also applies 100 writes | Rough numbers | own inference | Labelled as illustrative. Redone: 400; 1,000 + 100 = 1,100; 1,000 − 300 = 700; 700 ÷ 2 = 350. Correct | none |
| 44 | At 90%, the primary keeps 100 + 0.9 × 1,000 = 1,000 of 1,100 | Rough numbers | own inference | Redone. Correct | none |
| 45 | Losing one replica: 2 to 1 doubles (350 becomes 700); 3 to 2 adds half; 5 to 4 adds a quarter | Rough numbers | own inference | Redone as N ÷ (N − 1): 2, 1.5, 1.25. Correct | none |
| 46 | A saved change seems to vanish: the four steps, and diagram 3 | How it fails; `change-seems-to-vanish.svg` | own inference | Labelled (the saved-name example). The mechanism is Kleppmann's. The SVG labels match the four steps; "The wait between steps 1 and 4 is the lag" is right | none |
| 47 | Defence: send a user's reads to the primary for a short time after that user writes | How it fails | own inference | As claim 23 | none |
| 48 | A change to very many rows at once is slow to copy; GitHub's example is 100,000 rows | How it fails | supported | freno: "while a replica is busy applying a change to some 100,000 rows, its data quickly becomes stale" | none |
| 49 | Software that shares reads among replicas often stops using one that lags | How it fails | supported | freno: "Our automation removes lagging replicas from the serving pool after a few seconds". GitLab docs, "Stale reads" | none |
| 50 | GitLab's, by default, skips a replica more than 60 seconds behind, "and sends reads to the primary if none is left" | How it fails | supported with a wording fix | GitLab docs, defaults table: the maximum lag time before a secondary "is skipped" is 60 seconds. The fallback is in a different passage, "Failover handling": "If no secondaries are available, reads fall back to the primary." That sentence is about unavailable secondaries. The docs do not say in the passages read that a secondary skipped for lag counts as unavailable. The page's wording makes the docs say that | "...and sends reads to the primary if none is available." (same length). The step from "skipped for lag" to "not available" then sits under "That last step is our reasoning", where it belongs |
| 51 | A big write delays all replicas together, so all reads can land on the primary at once | How it fails | own inference | Labelled on the page and in the list. Holds, given the step named in claim 50 | none |
| 52 | Defence: small batches, pause while lag is high; GitHub used batches of 50 to 100 rows | How it fails | supported | freno: "small segments, subtasks, of some 50 or 100 rows"; "If lag is higher than desired, we throttle" | none |
| 53 | Cloudflare described this in 2020 | How it fails | supported | Post dated November 27, 2020, about November 2, 2020 | none |
| 54 | After a fault, two groups of database servers each put a standby in place of the primary, with no data lost | How it fails | supported | Cloudflare: "two clusters were unable to communicate that they had a healthy primary database. This triggered the automatic promotion of a synchronous database replica ... without error or data loss" | none |
| 55 | A defect then meant every replica had to be rebuilt | How it fails | supported | Cloudflare: "a defect in our cluster management system that requires a rebuild of all database replicas when a new primary database is promoted" | none |
| 56 | One group handled authentication, "mostly reads", and had relied on a replica to take load off its primary | How it fails | supported with a wording fix | Cloudflare: the database "handles authentication for API calls and dashboard activities, it takes a lot of reads, and one replica was heavily utilized to spare the primary the load". "A lot of reads" is not "mostly reads"; the post gives no share | "many reads" in place of "mostly reads" (same length) |
| 57 | The new primary took every read and write, and was overloaded | How it fails | supported | Cloudflare: "no replicas were available, the primary was overloaded, as it had to take all of the load" | none |
| 58 | The rebuild took hours | How it fails | supported | Cloudflare: "it would take several hours for a replica to be fully rebuilt"; the promotion is at 14:45 UTC and the replica is back at 21:20 UTC | none |
| 59 | The dashboard and API were degraded for six hours and 33 minutes | How it fails | supported | Cloudflare: the incident "impacted the availability of the API and dashboard for six hours and 33 minutes" | none |
| 60 | Defence: size the primary, or the replicas that would remain; decide which reads to turn away | How it fails | own inference | Labelled. Cloudflare's own mitigation was to shed load | none |
| 61 | GitLab, 2017: a burst of load made its one standby fall behind | How it fails | supported | GitLab postmortem (February 10, 2017): "a single primary and a single secondary"; "Due to the increased load, our PostgreSQL secondary's replication process started to lag behind" | none |
| 62 | The primary discarded records the standby still needed, so the standby had to be rebuilt from a full copy | How it fails | supported | Postmortem: "WAL segments needed by the secondary were already removed from the primary"; the fix was to wipe the secondary and copy the database over. PG standby says the same in general | none |
| 63 | During the manual rebuild, an engineer meaning to clear the standby's data deleted the primary's | How it fails | supported | Postmortem: an engineer wiped the database directory "errantly thinking they were doing so on the secondary ... executed on the primary instead" | none |
| 64 | The standby was already empty, and the daily backups had been failing unnoticed | How it fails | supported | Postmortem: the secondary's data "was wiped as part of restoring database replication"; the backup "failed silently"; "we were never aware of the backups failing" | none |
| 65 | Down for about 18 hours; lost about six hours of database changes | How it fails | supported | Postmortem: "GitLab.com was down for about 18 hours"; data created between 17:20 and 23:30 UTC was lost (six hours and ten minutes). The summary paragraph gives the end as 00:00 UTC (six hours and 40 minutes). "About six hours" fits the later, more specific section and the "roughly 6 hours" snapshot | none |
| 66 | Defence: keep backups and test restoring them; write down the rebuild and practise it | How it fails | supported | The postmortem's follow-up list (tested backups, documented procedures); PG failover as claim 36 | none |
| 67 | PostgreSQL can hold each commit until a standby has the change; only `remote_apply` waits until the standby can show it to readers; "in simple cases" | Going deeper | supported | PG standby: `remote_apply` makes each commit wait until standbys "have replayed the transaction, making it visible to user queries. In simple cases, this allows for load balancing with causal consistency." The quotation is three words and exact. "Strictest" is labelled as the page's own word | none |
| 68 | Every write waits at least one network round trip; if the standby is unreachable commits can wait indefinitely unless other standbys are listed | Going deeper | supported | PG standby: "The minimum wait time is the round-trip time between primary and standby"; such commits "may never be completed if any one of the synchronous standbys should crash"; the remedy is "naming multiple potential synchronous standbys" | none |
| 69 | Datadog, 2026, one benchmark: average latency rose 53% at `remote_apply`; baseline and hardware not stated | Going deeper | supported | Datadog (dated 2026-06-04): "The percentage increase in average latency ... 53% for `remote_apply`". I read the whole benchmark section: it names the tool, the workload and the Patroni version, and gives no baseline and no hardware. The page's caveat is accurate | Optional, if a word can be spared: the same post says production clusters showed no significant change afterwards |
| 70 | MySQL semi-synchronous mode waits for a replica to receive a change, not apply it, so it does nothing for stale reads; after a timeout it falls back to not waiting | Going deeper | supported | MySQL manual: the source "requires only an acknowledgement from the replicas, not that the events have been fully executed and committed"; "If a timeout occurs without any replica having acknowledged the transaction, the source reverts to asynchronous replication". The stale-reads conclusion is the page's; freno says the same of semi-sync | none |
| 71 | GitHub ran it with a 500 millisecond timeout in 2018 | Going deeper | supported | GitHub high-availability post (June 20, 2018): "We have set our timeout at a reasonably low value: 500ms" | none |
| 72 | Datadog and Amazon RDS both describe synchronous standbys kept for failover with read replicas left asynchronous | Going deeper | supported | Datadog: "synchronous replication for failover candidates"; "Read replicas continue to use asynchronous replication". RDS: "Replication with the standby replica is synchronous"; updates go "asynchronously to a read replica" | none |
| 73 | GitHub replaced its five seconds with a check of measured lag, which moved about 30% of the requests that had been going to the primary over to replicas | Going deeper | supported | freno: the app asks "for the maximum replication lag across the cluster"; "we managed to route to the replicas ~30% of the requests that before were routed to the master". The page's wording keeps the right base (requests that went to the primary, not all requests) | none |
| 74 | PostgreSQL's current documentation: note the log position of your commit and make the replica wait until it has replayed that far | Going deeper | supported | PG standby, "Read-Your-Writes Consistency": fetch a WAL location from the primary after commit, then issue `WAIT FOR LSN` on the standby. "Current" is version 19, as the ledger says | none |
| 75 | Two reads can land on replicas with different lag, so the second shows an older state | Going deeper | supported | Terry and others, "Monotonic Reads" and its calendar example | none |
| 76 | Shopify sends related reads to the same replica, which stops that but does not let you read your own writes | Going deeper | supported | Shopify: "any series of related reads to be routed to the same server"; successive reads follow one timeline, "though not necessarily reading the latest data in real time" | none |
| 77 | 2018: GitHub lost a network link for 43 seconds; software put replicas in another region in place of the primaries | Going deeper | supported | GitHub incident post: connectivity "was restored in 43 seconds"; the failover manager began "failing over clusters to direct writes to the US West Coast data center" | none |
| 78 | The old primaries held a few seconds of writes never copied, 954 on one busy group | Going deeper | supported | Incident post: "a brief period of writes that had not been replicated"; "one of our busiest clusters had 954 writes in the affected window" | none |
| 79 | "By the time engineers responded", the new primaries had taken nearly 40 minutes of writes, so neither side could follow the other | Going deeper | supported with a wording fix | Incident post: engineers were responding two minutes after the fault (22:54 UTC). The "nearly 40 minutes" belongs to the later entry in which database engineers were paged and "began investigating". "Neither could follow the other" is right: each side held "writes that were not present in the other" | "When database engineers investigated," in place of "By the time engineers responded," (one word shorter) |
| 80 | Service was degraded for 24 hours and 11 minutes | Going deeper | supported | Incident post: "degraded service for 24 hours and 11 minutes" | none |
| 81 | Self-check 1 | Check yourself | own inference | Restates the short answer and question 2 of the picture. Consistent | none |
| 82 | Self-check 2: 200 + 0.5 × 2,000 = 1,200, down from 2,200; replicas take 1,000 | Check yourself | own inference | Redone. Correct | none |
| 83 | Self-check 3: a nightly job, changes saved "hours ago" go missing and come back | Check yourself | own inference | Consistent with "One big write makes every replica fall behind". It needs lag of hours. That is possible (GitHub's 2018 replicas were "multiple hours" behind) but far outside the lag figures the page itself gives | Optional: "minutes ago" (same length) is closer to the page's own numbers |
| 84 | Read next: freno, about 15 minutes; what lag is and why big writes cause it | Read or watch next | supported | The post shows "15 minutes" and covers both | none |
| 85 | Read next: GitLab postmortem, about 15 minutes (our estimate), plain language | Read or watch next | supported | About 4,900 words as extracted, including page furniture; the estimate is labelled as ours | none |
| 86 | Read next: Cloudflare, about 10 minutes; closing paragraphs not read | Read or watch next | supported | The post shows "10 minute read". The admission matches the research log | none |
| 87 | Read next: PostgreSQL chapter, about 30 minutes (our estimate); those sections read, not the whole chapter | Read or watch next | supported | Matches the log. Both topics named are on the linked page | none |
| 88 | Ledger: titles, authors, years and publishers of the nineteen rows | Sources | supported | Each checked against the page's own title and byline. Fernández and Noach; Noach; Saunders; Sampath; Warner; Lianza and Snook; Kleppmann; Terry and five others at Xerox Palo Alto Research Center. PostgreSQL pages are version 19. All correct | none |
| 89 | Closing notes: the Terry copy shows no year; a later Cloudflare talk tells the incident slightly differently; no video watched | Sources | supported | The course-page copy has no year in its header. The InfoQ transcript says the new primary suffered "a second failure", which the written post does not say. The page follows the post | none |

## Ledger findings

- **Access levels match the research log** for all nineteen rows. Nothing on
  the page rests on `model memory` or `secondary summary`. The three paid
  books in the log support no claim and are rightly absent. No talk is
  implied to have been watched; the page says so in words.
- **GitLab load-balancing row.** The "Access" cell lists "stale reads,
  balancing queries, primary sticking". The fallback to the primary is in a
  fourth passage, "Failover handling", which the log records as read (its
  first lines). Add "failover handling" to the cell, since claim 50 rests on
  it.
- **GitLab postmortem row says `full text read`.** The log says the analysis
  was read whole and the troubleshooting questions at the end "only in part".
  Nothing on the page rests on that last part. To be exact: "full text read;
  closing FAQ read in part". I read the summary, timeline, recovery, the two
  "five whys" lists and the follow-up section this round, not the FAQ, so I
  cannot raise it.
- **Shopify row, "Old answers used to decide a write".** After the fix to
  claim 20 this should read "mismatched reads used to decide a write".
- **freno row lists "the five-second rule".** Correct. The row's year (2017)
  is the year of the post, which is all the source supports (claim 24).
- **Own-reasoning list.** Complete apart from claim 18. Nothing in it is
  taken from a source and presented as the project's own.
- **I read no source more fully than the log records**, with one exception
  that changes nothing: I read the whole of Datadog's benchmark section and
  can confirm the baseline and hardware are not stated there.

## Honesty rules

- **Copied text:** none. One marked quotation of three words ("in simple
  cases"), exact.
- **Copied figures:** none. The three diagrams are the project's own.
- **Invented numbers:** none. Every figure in "Rough numbers" and "Check
  yourself" that is not sourced is labelled illustrative and the arithmetic
  is right.
- **Numbers carry their conditions:** yes for the lag figures (who said it,
  year, the "powerful enough" condition, one snapshot), for Datadog's 53%
  (one benchmark, no baseline, no hardware) and for GitHub's 30% (share of
  requests that had gone to the primary). No for the five-second date
  (claim 24).
- **Incidents are first-party:** yes, all three (Cloudflare, GitLab, GitHub).

## Link findings

- All nineteen external links returned HTTP 200 on 2026-12-24 and point to
  what the page says they do.
- The three GitHub links answer with a permanent redirect to the same
  articles on a second GitHub blog host. The articles are the right ones.
  Worth a re-check before release in case the canonical address has changed.
- The MySQL manual link returns 403 to a plain scripted request and 200 to a
  request with browser headers. A reader's browser will get the page. A link
  checker in the build may report it as broken.
- The four PostgreSQL links use the "current" address, which today is
  version 19, as the ledger states. They will move to version 20 when it is
  released; the read-your-writes section is recent, so it will still be
  there.
- The two internal links (`estimate-load.md`, `add-a-cache.md`) and the three
  image paths resolve to files in the repository.

## What I could not check, and why

- **Figures and charts inside the sources.** Text extraction does not show
  them. No claim depends on one: Datadog's 53% and GitHub's 30% are stated in
  the text.
- **When GitHub stopped using the five-second rule.** The source does not
  say. This is why claim 24 fails; it is not a gap in access.
- **Whether GitLab's load balancer treats a secondary skipped for lag as
  unavailable for the purpose of the fallback.** The documentation passages
  read do not say. The fix to claim 50 removes the need to know.
- **The closing paragraphs of the Cloudflare post** beyond the first three of
  its last section, and the end of the GitLab postmortem's FAQ. Nothing on
  the page rests on them.
- **How the SVG files render.** I read their source text, not a rendered
  image.
- **Reading time and word budget.** A rough count of the prose above
  "Sources" came to about 2,330 words by one method, at or just over the
  2,300 limit, and the short answer to 99 words. The fixes below are a net
  one word shorter if all are taken.

## Fixes, most serious first

1. **Claim 24 (blocks the pass).** Replace "used five seconds before 2017"
   with "once used five seconds". The source says "before freno", not
   "before 2017".
2. **Claim 20.** Replace the Shopify sentence with: "Shopify, the online shop
   platform, warns of real trouble when mismatched replica data feeds a
   write." Shopify does not say "permanent damage", and its case is a
   mismatched result, not one old answer.
3. **Claim 27.** "...may need to hold back changes while a query runs. During
   that pause, everyone reading from that replica sees older data. If the
   pause is capped, the query is cancelled at the cap." Applying pauses, not
   copying; and the query is cancelled when the cap is reached, not instead
   of the pause.
4. **Claim 50.** "...and sends reads to the primary if none is available."
   The documentation states the fallback for unavailable secondaries, in a
   different passage from the 60-second rule.
5. **Claim 79.** "When database engineers investigated," in place of "By the
   time engineers responded,". Engineers responded within two minutes.
6. **Claim 56.** "many reads" in place of "mostly reads".
7. **Claim 18 and the ledger.** Add the mistaken-delete reasoning to the
   own-reasoning list; add "failover handling" to the GitLab documentation
   row; reword the Shopify row; note the part-read FAQ on the GitLab
   postmortem row.
8. **Optional.** Claim 37 ("tells the standby"), claim 83 ("minutes ago"),
   claim 69 (Datadog's production result).
