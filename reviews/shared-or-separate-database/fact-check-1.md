# Fact check 1: shared-or-separate-database

**Verdict: FAIL**

Three rows are `not supported`. They come down to two errors, both about
what GitLab's developer documentation says. Everything else stands or needs
only a wording fix.

- Page: `content/decisions/shared-or-separate-database.md` (step 23)
- Date: 2026-12-25
- Claims checked: 69

| Verdict | Count |
|---|---|
| supported | 39 |
| supported with a wording fix | 13 |
| not supported | 3 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 11 |
| own inference (labelled, reasoning has a gap) | 3 |

## How this check was done

Every source in the ledger was downloaded again today with one plain request
per page under the command-line client's default name, and its text was read
directly (HTML through a text browser, the one PDF through a text extractor).
No summarising tool was used. The robots file of every host was read first.
Nothing was fetched from a disallowed path and no host refused.

## The fixes that block a pass

### B1. "Keep those tables under one owner" is not in GitLab's documentation (claim 24)

The page says GitLab "lists that among the fixes in its developer
documentation". The Multiple Databases page, as served today, offers these
for a transaction that crosses databases: a temporary ignore for existing
code, removing the transaction block, a background job, and switching the
check off in tests with a follow-up issue. Keeping the tables in one group is
not among them. The source that does say it is GitHub's partitioning post:
where the guarantee is crucial, data is moved into tables of the same group
so they stay on one cluster.

Replace:

> GitLab, which makes a code-hosting
> product, lists that among the fixes in its developer documentation.

with:

> GitHub did this where consistency was crucial, moving data into tables of one group.

This removes GitLab's one-phrase introduction; its next mention ("GitLab's
documentation is blunt") then needs the phrase. Three ledger changes follow:

- GitLab documentation row, "Used for": delete `Keeping tables together when
  one transaction must cover them; `.
- GitHub partitioning row, "Used for": replace `joins in code that performed
  better` with `joins in code that performed better; keeping tables together
  for a transaction` (this one is necessarily longer: it adds a use).
- "Our own reasoning", the Defence bullet: see B2.

### B2. "Limit the first query" is advice GitLab warns against (claims 47, 59)

The warning itself is supported: the documentation says two queries in place
of a join can pull an unlimited number of identifiers into memory when the
first has no limit and no filter on a unique column. But the page's defence,
credited to GitLab in the ledger, is "limit the first query". The same
documentation says that simply adding a limit to the fetched identifiers
"introduces unpredictable results for users" and that "we advise against it".
Its advice is to use the two-query form only where the first result is known
to be bounded, and otherwise choose another fix.

Replace:

> *Defence:* limit the first query. If the work truly needs one transaction,
> keep the tables together.

with:

> *Defence:* split only joins with a bounded first query. For one transaction, keep tables together.

And in "Our own reasoning", replace:

> the query limit and keeping tables together, which come from Richardson and GitLab.

with:

> bounded queries and keeping tables together, from Richardson, GitLab and GitHub.

## Claims

"Where" gives the page section. Fixes are exact replace-this-with-that
wording, none longer than what it replaces unless marked.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The verdict: one database while everything deploys together; one owner per table once services deploy separately; a separate server only for load or failure | Short answer, summary, picture | own inference, gap | Labelled in the ledger. The test holds against Shopify (code deployed as one application, so data can share a database), Microsoft (.NET guide: each service owns its data under independent deployment) and Newman (no shared databases, stated right after independent deployability). Gap: the page's own two case studies, GitHub and GitLab, are single applications that split a database for load with no second service involved. The verdict's "give a service its own server" and the picture's first "no" branch do not cover them | Replace `Give a service its own database server only when its load or failures must not reach the others.` with `Give a service or a table group its own server only when load or failures must be kept apart.` The picture's first outcome box needs the same thought from the writer |
| 2 | A service is a program one team deploys on its own schedule | Short answer | own inference | Listed as our definition | none |
| 3 | Shared database: more than one service reads or writes the same tables; joins and one transaction are possible | In plain words | supported | Richardson, Shared database: solution paragraph and transaction example | none |
| 4 | Database per service: only the owner touches the tables; others ask through its interface | In plain words | supported | Richardson, Database per service: solution | none |
| 5 | "The whole schema is the promise"; with an interface only the answers are promised | In plain words | own inference | Wording ours, idea credited to Newman in the ledger. Newman transcript: an explicit contract, and freedom to change what is behind it | none |
| 6 | What one part commits every other part sees at once, with no extra layer; Fowler, 2004 | What sharing gives you | supported | Fowler, Integration Database, third paragraph (in the 2004 text; the 2015 update added only the last paragraph) | none |
| 7 | A rule spanning several tables is one ordinary transaction | same | supported | Richardson, Shared database: benefits | none |
| 8 | A question spanning them is one join | same | supported | Microsoft, Data sovereignty: the paragraph on the two benefits of one relational database | none |
| 9 | One database to run | same | supported | Richardson, Shared database: benefits; AWS shared-database page: third condition | none |
| 10 | Shopify, 2019, kept its main application in one piece and counted the shared database among the advantages | same | supported | Shopify post, paragraph on the advantages of one codebase and one deployment | none |
| 11 | Fowler: the schema must suit every program that uses it, so changes are negotiated | What sharing costs | supported | Fowler, Integration Database, second paragraph | none |
| 12 | Fowler "concluded that such databases are best avoided" | same | supported with a wording fix | The last paragraph (added 2015) says such databases cause serious problems and reports the view of "most software architects that I respect" that they should be avoided. He reports a view he sides with; the page makes it his own conclusion | Replace `He concluded that such databases are best avoided.` with `He reports that architects he respects avoid them.` |
| 13 | Richardson, Microsoft and AWS agree: a change to a shared table must be coordinated with every team using it, "and both sides slow down" | same | supported with a wording fix | Coordination: all three (Richardson drawbacks; Microsoft, Data considerations, opening; AWS shared-database page, second paragraph). The slowdown is stated by Richardson only | Replace `agree: whoever changes a shared table must coordinate with every other team that uses it, and both sides slow down.` with `agree: a change to a shared table must be coordinated with every team using it. Richardson adds that work slows.` |
| 14 | Newman, 2020 talk: once another team reads your tables you cannot tell what is safe to change | same | supported | InfoQ transcript, closing section on data: the shipping-service passage | none |
| 15 | Richardson and AWS give the same example: one service's long transaction holds a lock that blocks another service | same | supported | Richardson, Shared database: runtime-coupling drawback. AWS shared-database page: second paragraph. Both are a long transaction in one service locking a table another service needs. The attribution is right for both | Optional: both sources speak of a lock on a table, and the page's definition says "a row". Replace `wait for a row.` with `wait for data.` |
| 16 | Richardson lists three levels of separation for a relational database | Three arrangements | supported with a wording fix | Richardson, Database per service: private tables, a schema per service, a server per service. The page's table has three rows too, but they are not his three: row one (shared tables) is not on his list, and his first two are merged into row two. A reader will take the table for his list | Replace `Richardson lists three levels of separation for a relational database. The "choose it when" column is our reading.` with `Richardson lists three levels of separation; the table merges two and adds sharing. "Choose it when" is ours.` |
| 17 | The "choose it when" column | same | own inference | Labelled above the table and in the ledger. Consistent with Richardson's remark that some high-throughput services may need their own server | none |
| 18 | "What you give up" column: joins and transactions across services; one more database to run | same | supported | Richardson, Database per service: drawbacks | none |
| 19 | A named group per service makes ownership clearer, says Richardson | same | supported | Same page, paragraph after the three options | none |
| 20 | Microsoft: services can safely share one physical server; trouble starts with a shared schema or the same tables | same | supported with a wording fix | Microsoft, Data considerations: the note after the first diagram. True, but the page's two sentences track the note's two sentences in order and largely in its words. See "Wording that follows a source" | Replace `Microsoft's guide says services can safely share one physical server. The trouble starts when they share a schema or the same tables.` with `Microsoft's guide accepts one physical server for several services. Its objection is to a shared schema or shared tables.` |
| 21 | Richardson: a database user per service, granted its own tables only | Make the line real | supported | Database per service: the paragraph on barriers | none |
| 22 | Without the barrier "developers will reach past the interface" | same | supported with a wording fix | The source says developers will be "tempted to" go round the interface. The page turns a temptation into a certainty | Replace `Without that barrier, he warns, developers will reach past the interface.` with `Without one, he warns, developers are tempted past the interface.` |
| 23 | Newman: one application whose modules keep their own data, a hedge, "since data is the hardest part to separate later" | Draw it before you need it | supported with a wording fix | Transcript, the passage on variations of the modular monolith. He calls it a hedging architecture and says the data tier is "one of the most difficult things" | Replace `since data is the hardest part to separate later.` with `since data is one of the hardest parts to split.` |
| 23a | Shopify "required each component of its application to own its data exclusively" | same | supported with a wording fix | Shopify post, "Isolating Dependencies": each component took exclusive ownership of its data, but the same sentence says the team could not achieve this for the whole codebase. The page drops that condition | Replace `Shopify required each component of its application to own its data exclusively.` with `Shopify had each component own its data exclusively, though not yet everywhere.` |
| 24 | GitLab's documentation lists keeping the tables under one owner among its fixes | When one transaction must cover both | **not supported** | See B1 | See B1 |
| 25 | Microsoft's warning sign: if you keep combining data from several services, the line is "probably" in the wrong place | same | supported with a wording fix | Microsoft, Challenges and solutions, end of challenge 2: constant aggregation "might be a symptom of a bad design" and might be a reason to merge services. "Might", not "probably" | Replace `line between them is probably in the wrong place.` with `line between them may be in the wrong place.` |
| 26 | The three questions and their outcomes | Decision picture, alt text, the sentence after it | own inference | Labelled. Picture, alt text, `desc` and body agree with each other. See claim 1 for the gap in the first branch | none beyond claim 1 |
| 27 | No join across services: several calls combined in code, or a kept copy | What it costs | supported | Richardson, Database per service: the two ways to query across services. Microsoft, Challenges and solutions, challenge 2. AWS database-per-service page: disadvantages and note | none |
| 28 | No transaction across services; work spanning two databases cannot be rolled back as one | same | supported | Microsoft, Data sovereignty: no single transaction across services. GitLab documentation, "Removing cross-database transactions" | none |
| 29 | GitLab: if the second update fails, the first stays | same | supported | GitLab documentation, same section, the sentence after the code example | none |
| 30 | A foreign key cannot span two databases | same | supported | GitLab documentation, "Foreign keys that cross databases", second sentence | none |
| 31 | GitLab built a background clean-up that only avoids orphaned rows and does not restore the guarantee | same | supported | Same section: it says they cannot and should not try to reproduce the guarantee | none |
| 32 | Helland, 2005: what a service sends you may have changed since it was sent | same | supported | CIDR paper, section 2.2 | none |
| 33 | "Fowler's answer is a separate reporting database fed from the services" | same | supported with a wording fix | Fowler, Reporting Database, describes a copy of one application's operational data and the cost of keeping it up to date. He does not write about services or about reports having no single place to query. The page puts a services framing in his mouth | Replace `Fowler's answer is a separate reporting database fed from the services, which then has to be kept fresh.` with `Fowler describes a reporting database copied from the operational one, which must then be kept fresh.` |
| 34 | GitLab made its second database nearly identical to the first so tooling carried over | same | supported | Announcement post: the paragraph on added complexity | none |
| 35 | GitHub, 2019: 950,000 queries a second on average, 900,000 on replicas, 50,000 on the primary | Rough numbers | supported | Partitioning post, "Results", first bullet | none |
| 36 | 900,000 ÷ 950,000 = about 95% | same | supported | Redone: 94.7% | none |
| 37 | "The primary's share was what could not be spread" | same | own inference, gap | Labelled. But GitHub's own February 2020 report says it was auditing reads sent to the primary so as to lower them, because replicas held the same data. So some of the primary's share could be spread. What is safe to say is that every write stayed there | Replace `The primary's share was what could not be spread.` with `What stayed on the primary included every write.` In the ledger replace `the reading that the primary's share could not be spread,` with `the reading that every write stayed on the primary,` |
| 38 | GitLab's primary: one virtual machine with 96 virtual processors, near the practical ceiling, by its 2022 account | same | supported | Blog part 1, "How it began" | none |
| 39 | In one sample, CI tables took 48.98% of writes and 17.87% of reads | same | supported | Blog part 1, the text table. The page's "in one sample" carries the condition | none |
| 40 | Moving that group would take about half the writes off the primary | same | supported | 48.98% is about half. The ledger files this under our own reasoning, but GitLab says it itself: the prose beside the table gives "around 40% to 50%" of write traffic and speaks of splitting the database in half by write traffic. The derivation is sound and more modest than it needs to be | Optional: none needed |
| 41 | About a year once the approach was chosen; more than 600 merge requests | same | supported | Blog part 1, opening; announcement, "How we are preparing" | none |
| 42 | A planned stop of up to 120 minutes that finished in 93 | same | supported | Announcement, second paragraph; blog part 2, end of the rehearsal section | none |
| 43 | GitHub: preparing one table group took months; copy and switch took four hours | same | supported | February report, the sentence after the five numbered steps | none |
| 44 | "Separating takes far longer than moving" | same | own inference | Labelled. Follows from 41 to 43 | none |
| 45 | No measured comparison of team speed was found | same | own inference | A statement about our search, matching the research notes. GitLab's "little-to-no impact" remark in part 3 is a judgement with no measure, so it does not contradict this | none |
| 46 | February 2020: four disruptions, all centred on the original main MySQL cluster | How it fails | supported | February report, summary paragraph and timeline | none |
| 46a | One: a costly query meant for replicas went to the primary by mistake and overloaded it | same | supported | Timeline, 19 February. The report adds that the pressure overloaded the connection-pooling layer | none |
| 46b | Another: a change in application logic altered query patterns and raised load; that slowed the cluster enough to affect every dependent service | same | supported with a wording fix | Timeline, 27 February. True, but both sentences follow the report's two sentences closely. See "Wording that follows a source" | Replace `In another, a change in application logic altered the pattern of queries and quickly raised load on the primary. GitHub says that slowed the cluster enough to affect every service that depended on it.` with `In another, new application code sent a different mix of queries and load on the primary jumped. By GitHub's account, every service relying on the cluster then suffered.` |
| 46c | The four events lasted 52, 47, 132 and 263 minutes: 494 minutes, or 8 hours 14 minutes | same | supported with a wording fix | Arithmetic redone: correct, and it matches the report's total. But the section is headed "One query slows every feature" and describes two events. The other two (47 and 132 minutes) were a planned promotion of a new primary and a connection threshold with a wrongly low file limit. Giving the total under this heading credits all 494 minutes to queries | Replace `The four events lasted 52, 47, 132 and 263 minutes: 494 minutes, or 8 hours 14 minutes.` with `Those two lasted 52 and 263 minutes; the other two, with other triggers, 47 and 132.` |
| 46d | Days later GitHub moved one heavily used table group to its own database; load on the old primary fell 20% | same | supported | February report, "Immediate changes" | none |
| 46e | Reading these events as a cost of sharing one database | same, and ledger | own inference | Labelled in the ledger, with an honest note that the report describes load and a connection-layer fault. The reading holds for the two events the page describes, and is backed by the later post's remark that any incident on that cluster hit every feature stored there. It is a cost of one shared primary, not of tables shared between teams: GitHub was one application. The page's "a shared server still shares load" paragraph says as much, so the reading is consistent | none beyond 46c |
| 47 | GitLab warns that two queries in place of a join can load an unbounded list of identifiers if the first has no limit; *Defence:* limit the first query | same | warning supported; defence **not supported** | See B2 | See B2. Also replace `load an unbounded list of identifiers into memory if the first query has no limit.` with `pull every matching identifier into memory if the first query has no limit.` (close wording) |
| 48 | GitLab warns that removing a transaction to pass a cross-database check can leave half-finished writes | same | supported | GitLab documentation, "Removing the transaction block" | none |
| 49 | "Another team's change breaks your service": no published incident found; treat as common experience | same | own inference | Labelled on the page. I found none either in the sources read | none |
| 50 | Dehghani, 2018: teams extract services but leave data shared, and "can then move only as fast as the shared store allows" | same | supported with a wording fix | Article, section on releasing the data early. True; the phrase echoes the source's own | Replace `They can then move only as fast as the shared store allows.` with `Their pace is then set by the shared store.` |
| 51 | Shoup, 2017 talk: eBay built a service layer in 2008 that went unused because the databases stayed open to every application | same | supported | InfoQ transcript, end of the definition section. Presented as his account, as the notes asked | none |
| 52 | GitHub and GitLab followed the same order: group tables in code, add checks, list existing crossings and fail new ones, remove crossings, move the data | Going deeper | own inference | Labelled "the synthesis is ours". Each step is in the sources: GitHub post, "Virtual partitions"; GitLab part 1, "Chasing a moving target"; GitLab documentation, "GitLab Schema" | none |
| 53 | GitLab "says new crossings would otherwise have appeared faster than old ones were fixed" | same | supported with a wording fix | Part 1: they "knew we would likely" see problems arrive faster than they could be removed. An expectation, not an observed result | Replace `and says new crossings would otherwise have appeared faster than old ones were fixed.` with `expecting new crossings to appear faster than old ones were fixed.` |
| 54 | GitHub's switch paused writes for "a few tens of milliseconds"; GitLab chose downtime because rollback was simpler | same | supported | GitHub post, after the cut-over steps (the quoted phrase is exact and marked). GitLab part 2, the reasons list | none |
| 55 | Shoup at Stitch Fix, where he led engineering: build the service, repoint every program, then move the table; repointing is the hardest part | same | supported | Transcript, "Extracting Microservices"; the speaker's page lists him as VP Engineering | none |
| 56 | A shared server still shares load; the two accounts "were both resolved" by moving tables | same | own inference, gap | Labelled. Sound as logic. "Resolved" is too strong for GitHub, whose report says this kind of partitioning buys time and is not sufficient | Replace `which were both resolved by moving tables to separate databases.` with `which were both eased by moving tables to separate databases.` |
| 57 | PostgreSQL: a connection reaches one database; inside it a user can reach any schema it has been granted. So a separate database rules out a plain join, and a schema relies on grants. MySQL: one statement can name tables in two databases, so only grants stop it | same | manual facts supported; conclusions own inference | PostgreSQL, Managing Databases overview, second paragraph; Schemas, introduction. MySQL, Identifier Qualifiers, the paragraph on two databases in one statement. The inference holds. "Plain" correctly leaves room for the foreign-data wrappers the PostgreSQL page mentions. It is listed as ours in the ledger | none |
| 58 | Joins in code: Newman says round trips and delay; GitHub says some performed better; neither gives a measurement | same | supported | Newman transcript, the top-ten example; GitHub post, the second approach under the query check | none |
| 58a | Fowler, Microsoft, Newman and Richardson say avoid sharing between services; AWS lists it for cases where reworking code is not wanted; Newman accepts direct reads only for a short period | same | supported | AWS shared-database page, first condition; Newman transcript, "for a short period"; Richardson's other page links to it as an anti-pattern | none |
| 59 | Ledger: the grants, the query limit and keeping tables together "come from Richardson and GitLab" | Ledger | **not supported** in two of three | Grants: Richardson, yes. Query limit: see B2. Keeping tables together: GitHub, see B1 | See B2 |
| 60 | One-phrase introductions: GitHub "the code-hosting company", GitLab "which makes a code-hosting product", Shopify "an online-shop platform", Fowler "a software author", Shoup "an engineering leader who had worked at eBay" | several | supported | Shoup: the speaker note on the talk page and his own opening remarks. The others are plain descriptions no source disputes | none |
| 61 | Read next: Fowler entries "stated plainly in 2004"; GitHub post "10 minutes by the page"; Shoup "52:47 by the page", transcript read in part, not watched | Read or watch next | supported | Dates and stated lengths seen on each page | none |
| 62 | Self-check answers | Check yourself | own inference | They restate the page's verdict and add nothing new. Answer 1 inherits the gap in claim 1 | none |

Count note: the 69 claims are the table rows (1 to 62 plus 23a, 46a to 46e
and 58a). Rows 47 and 57 hold a supported part and a second part; each is
counted once, 47 as `not supported` and 57 as own inference. Row 59 is the
ledger's statement of the errors in rows 24 and 47.

## The points the writer asked about

- **The verdict test.** Labelled, and well grounded. Shopify comes closest to
  stating it outright. The gap is the load case (claim 1).
- **The table column.** Labelled; holds. The sentence above the table should
  say the rows are not Richardson's list (claim 16).
- **February 2020 as a cost of sharing.** Labelled honestly; holds for two of
  the four events. The total duration should not sit under that heading
  (claim 46c).
- **Joins in PostgreSQL and MySQL.** Holds (claim 57).
- **The introductions.** All fine (claim 60).
- **"About half the writes".** Sound; GitLab says nearly the same itself
  (claim 40).
- **Locks, Richardson and AWS.** The attribution is correct for both
  (claim 15).

## Wording that follows a source

Runs that track a source closely without quotation marks. Fixes are in the
table; they are listed here together.

1. Claim 20, Microsoft's note on sharing a server: same two sentences, same
   order, several of the same words.
2. Claim 46b, GitHub's 27 February entry: the page's two sentences mirror the
   report's two sentences, including a run of six words almost unchanged.
3. Claim 50, Dehghani: "move only as fast as" repeats the source's phrase.
4. Claim 47, GitLab documentation: "load an unbounded ... into memory".
5. Claim 22, Richardson on barriers: the sentence shape follows his. The fix
   for accuracy also moves it further from the source.

No other run was found. The one marked quotation ("a few tens of
milliseconds") is exact and short.

## Pictures, examples and scenarios against the sources

To make this comparison I opened three source pictures that the page's
research did not see: Richardson's database-per-service diagram, Microsoft's
figure comparing the two approaches, and the AWS shared-database
illustration. The page's ledger line "Pictures and charts in the sources were
not seen" stays true of the research.

- **`shared-or-owned-tables.svg`: our own.** Its lower half has the same bare
  layout as Richardson's diagram (two services side by side, each above its
  own table), which is the ordinary way to draw the idea. Richardson's shows
  an order service and a customer service with interface symbols and tables
  with column headings and sample rows. Ours has a different domain, no
  column detail, an arrow between the services, and a contrasting shared
  panel that his diagram lacks. Microsoft's figure is a tiered-architecture
  slide and the AWS one is a cloud-product diagram; neither resembles ours.
- **`three-questions.svg`: our own.** No source has a decision picture.
- **The "Three arrangements" table: ours in form.** The source has a
  three-item list, credited. See claim 16 on how the rows differ.
- **The parcel tracker with tracking, billing and notifications: our own.**
  It is the site's running example. Richardson uses orders and customers with
  a credit limit, AWS uses sales and customers in an insurance database,
  Microsoft uses drone deliveries. Newman's talk has an invoicing function
  that needs data held elsewhere and a shipping service; the likeness to
  "billing needs a parcel's weight" stops at common business nouns.
- **The `weight` column split and self-check 3: our own.** Not an incident
  retold: the page says no published incident of this kind was found, and I
  found none in the sources.
- **Self-check 2 (four engineers, five modules, a server each): our own.** It
  is near the opposite of Newman's hedge and is not taken from him.
- **GitHub's February 2020 incident** is told under GitHub's name, first
  party, not disguised as a scenario.

## Ledger findings

1. **GitLab documentation row** claims a use the source does not support
   (B1).
2. **"Our own reasoning", Defence bullet** credits GitLab with two things it
   did not say (B2).
3. **GitLab blog row, robots wording.** Checked against the file as served
   today. Accurate: one block names AI clients and disallows four folders
   (the search folder, the `api` folder, the `exp` folder and one resources
   folder that the file's own comment says holds partner papers). The blog
   path is not disallowed for anyone. The row says what the block disallows,
   as `docs/sources.md` requires. One small thing: "an experiments path" is a
   guess at what `exp` means; the file does not say. Replace `an experiments
   path` with ``a path named `exp` ``. No disallowed path was opened in this
   check. The reading that the block refuses those folders only is the
   orchestrator's, recorded in `docs/sources.md`; if the owner rules
   otherwise, claims 34, 38 to 42, 53 and the second half of 54 come out.
4. **Microsoft, Data considerations row.** "The warning sign of data that
   keeps needing to be combined" is in the .NET guide (challenge 2), not
   here. This page's sign is two services that continually exchange
   information. Replace `the warning sign of data that keeps needing to be
   combined` with `the warning sign of services that keep exchanging data`.
5. **Access levels match the research log** for every row. No claim rests on
   `model memory` or `secondary summary`. Neither talk is implied to have
   been watched; both say "Not watched" and the page's read-next entry
   repeats it.
6. **Read more fully than the log records, by the fact checker,
   2026-12-25:**
   - GitLab blog part 1: read without dropping short lines from the opening
     through the phased-rollout section, including the whole table. The level
     stays `partial read`.
   - GitLab announcement: its date (2 June 2022) is in the page text. The
     research log had it from a search listing only.
   - GitLab documentation: every heading under removing joins, and the
     transaction and foreign-key sections, read in full. This is how B1 and
     B2 were found.
   - Microsoft, Challenges and solutions: challenge 2 read in full, including
     the paragraph on central reporting databases.
7. **"Left out because we could not verify it"** matches the research notes.

## Link findings

All 25 external addresses in the body and ledger answered normally today
and hold what the page says they hold. The two GitHub addresses redirect to
the same paths on the company's other blog host. The three links to other
pages of the site point at files that exist. The first one's link text,
"Relational, document or key-value?", shortens that page's title
("Relational, document or key-value: which database?").

## Honesty rules

- Copied text: none beyond the runs listed above, all short.
- Copied figures: none.
- Invented numbers: none. Every number was found in its source and the
  arithmetic was redone.
- Conditions on numbers: carried ("on average", "in one sample", "up to").
  Claim 46c is the one place where a number sits under a heading it does not
  fully belong to.
- Incidents: first-party.

## What I could not check

- Whether any measured comparison of team speed, or any published incident
  caused by another team's schema change, exists anywhere. I can confirm
  only that none is in the sources read.
- The parts of both talks outside the passages named, and anything shown only
  on slides.
- GitLab's linked transaction-guidelines page, which the Multiple Databases
  page points to. It is not in the ledger and was not opened. If the writer
  wants to keep GitLab as a source for "keep the tables together", that page
  would have to be read and added; nothing in the page read today supports
  it.
