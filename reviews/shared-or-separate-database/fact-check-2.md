# Fact check 2: shared-or-separate-database

**Verdict: PASS**

No claim in the revised text is `not supported` and none is `could not
verify`. Both blocking errors of round 1 are gone. Six wording fixes and four
ledger fixes are listed; none blocks the pass, and all should be applied.

- Page: `content/decisions/shared-or-separate-database.md` (step 23)
- Date: 2026-12-25
- Scope: what `changes-after-round-1.diff` changed (the page and its two
  pictures), the ledger, and the "Our own reasoning" list. Unchanged text was
  not re-checked, except where a new definition changes what an old sentence
  means (claims 27 and 28).
- Claims checked: 51

| Verdict | Count |
|---|---|
| supported | 26 |
| supported with a wording fix | 4 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 19 |
| own inference (needs a label in place or a wording fix) | 2 |

## How this check was done

I am a different checker from round 1. The robots file of every host was read
first. Then each source that a changed sentence rests on was downloaded again
today, one plain request per page under the command-line client's default
name, and its text was read directly (a text browser for HTML, a text
extractor for the one PDF). No summarising tool was used. No host refused and
no disallowed path was opened.

Opened today: Fowler (Integration Database, Reporting Database), Dehghani,
Richardson (both pattern pages), Microsoft (Data considerations; Challenges
and solutions), the AWS shared-database page, GitLab's Multiple Databases
documentation, GitLab blog part 1, both GitHub posts, the Shopify post,
Newman's transcript and Helland's paper. Not reopened, because no changed
sentence rests on them: the two manuals, the other GitLab blog parts and the
announcement, the AWS database-per-service page, Microsoft's data sovereignty
page, Fowler's Application Database, and Shoup's transcript.

## Round 1's fixes, one by one

| Round 1 item | Applied as worded? |
|---|---|
| B1: GitHub, not GitLab, kept tables in one group | Yes. GitLab's one-phrase introduction moved to its new first mention, in "Draw it before you need it". "GitLab's developer documentation is blunt" now carries the word "developer" |
| B1 ledger: GitLab documentation row loses the use; GitHub partitioning row gains it | Yes, both |
| B2: the Defence line | Yes |
| B2: the Defence bullet in "Our own reasoning" | Yes |
| Claim 1: server for "a service or a table group" | Yes, in the short answer. The summary, table row 3, the picture and self-check 1 now say the same |
| Claim 12: Fowler reports a view | Yes (see claim 9 below for one word) |
| Claim 13: coordination from all three, slowing from Richardson | Yes |
| Claim 15 (optional) | Moot: the lock paragraph is cut |
| Claim 16: the table is not Richardson's list | Yes |
| Claim 20: Microsoft's note, reworded | Yes |
| Claim 22: "tempted past the interface" | Yes |
| Claim 23: "one of the hardest parts to split" | Yes |
| Claim 23a: Shopify, "though not yet everywhere" | Yes (see claim 20 below) |
| Claim 25: "may be in the wrong place" | Yes |
| Claim 33: Fowler's reporting database | Yes |
| Claim 37: "included every write", and the ledger phrase | Yes, both |
| Claim 46b: the 27 February event, reworded | Yes |
| Claim 46c: durations split two and two | Yes |
| Claim 47: "pull every matching identifier into memory" | Yes |
| Claim 50: "Their pace is then set by the shared store" | Yes |
| Claim 53: "expecting new crossings" | Yes |
| Claim 56: "eased" | Yes (see claim 47 below for one word) |
| Ledger 3: "a path named `exp`" | Yes |
| Ledger 4: Microsoft row's warning sign | Yes, as worded. It leaves a small mismatch: see ledger finding 1 |

## Claims

"Where" gives the page section. Every fix is exact replace-this-with-that
wording, no longer than what it replaces.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The rule: one database with shared tables while everything deploys together; one owning service per table once services deploy separately | Short answer, summary | own inference | Listed first under "Our own reasoning". Holds against Shopify (code deployed as one application, so data can live in one shared database) and Newman (no shared databases, stated right after independent deployability) | none |
| 2 | A separate server for a service or a table group, only for load or failure | Short answer | own inference | Listed (the verdict). Now covers GitHub and GitLab, single applications that moved a table group for load | none |
| 3 | The primary takes every write; replicas answer reads | Before you read | supported | The site's own replication page, which the line links to and which uses both terms | none |
| 4 | A database is a set of tables; a database server is the running system that holds them; a primary and its replicas count as one server | In plain words | own inference | Listed as our definitions. They hold, and the page uses them consistently for GitHub ("a server of its own": the report says a new cluster) and GitLab. Two older sentences need adjusting to fit: claims 27 and 28 | see 27, 28, 47 |
| 5 | "Database per service" is about who owns the tables, not machines | In plain words | supported | Richardson, Database per service: the first of his three options is private tables, with no second server | none |
| 6 | First picture, its alt text, `desc` and caption | In plain words | own inference | See "Pictures" below. All four agree with the text | none |
| 7 | Fowler noted in 2004 that every part sees a commit at once with no extra layer | What sharing gives you | supported | Shortened only; substance as in round 1 | none |
| 8 | Shopify counted the shared database among the advantages of one application, 2019 | same | supported | Shopify post: the paragraph on one deployment and one shared database | none |
| 9 | Fowler "reports that architects he respects avoid them" | What sharing costs | supported with a wording fix | Integration Database, last paragraph: it is "most" of those architects, and they hold a view that such databases should be avoided. The page drops "most" | Replace `He reports that architects he respects avoid them.` with `Most architects he respects, he says, shun them.` |
| 10 | Richardson, Microsoft and AWS: a change to a shared table must be coordinated with every team using it; Richardson adds that work slows | same | supported | Richardson, Shared database, first drawback (coordination, and that it slows development). Microsoft, Data considerations, opening. AWS shared-database page, second paragraph. Optional: "must be coordinated ... every" tracks Microsoft's sentence | Optional: replace `a change to a shared table must be coordinated with every team using it.` with `a change to a shared table needs agreement from every team using it.` |
| 11 | Richardson lists three levels; the table merges two and adds sharing | Three arrangements | supported | Richardson, Database per service: private tables, a schema per service, a server per service | none |
| 12 | A table group is a set of tables used together | same | own inference | Listed as our definition | none |
| 13 | Table row 1: shared tables while everything deploys together; the cost is checking every reader | same | own inference | "Choose it when" is labelled ours above the table | none |
| 14 | Table row 3: a separate server when a service's or table group's load or failures must be kept apart; joins and transactions are lost across servers | same | own inference | Labelled. Consistent with Richardson (some high-throughput services may need their own server), the GitHub post (no join or transaction across clusters) and GitLab's documentation | none |
| 15 | Inside one application the first row "is the rule": modules may join and change each other's tables; owning tables "is a rule only" between things that deploy separately | same | own inference, needs a label in place | Listed in the ledger, but the body states it as settled fact, and "is a rule only between" is wider than the sources allow: Shopify made data ownership a goal inside one application (claim 20). It is our rule and should read as ours where it stands | Replace `Inside one application the first row is the rule: its` with `Inside one application we apply the first row: its`. Replace `Owning tables` / `is a rule only between things that deploy separately.` with `We require owned tables` / `only between things that deploy separately.` |
| 16 | Microsoft accepts one physical server for several services and objects to a shared schema or shared tables; "either way, two services would depend on one layout" | same | supported | Microsoft, Data considerations: the note after the first figure. The last sentence is ours and is listed | none |
| 17 | Signs that a separate server is due: a primary nearly full although replicas take the reads, or one group's queries slowing everything else | same | own inference | Labelled in place ("as we read the accounts below") and listed. Holds: GitLab's primary near its ceiling; GitHub's 95% of queries already on replicas; GitHub's February events | none |
| 18 | Richardson: a database user and grants per service; without a barrier developers are tempted past the interface | Make the line real | supported | Database per service: the paragraph on barriers | none |
| 19 | Newman, 2020 talk: one application whose modules keep their own data; a hedge; data is one of the hardest parts to split | Draw it before you need it | supported | Transcript, the passage on variations of the modular monolith: "a hedging architecture", and the data tier as "one of the most difficult things" | none |
| 20 | Shopify had each component own its data exclusively, though not yet everywhere | same | supported with a wording fix | True to the post ("Isolating Dependencies"). But it sits directly after Newman's hedge under "Draw it before you need it", so it reads as a hedge towards services. Shopify says the opposite: it chose to stay one application, and components took ownership of their data to decouple business domains. This is the one source that practised, inside one application, what the page's rule makes optional, and its reason is not the one the section gives | Replace `Shopify had each component own its data exclusively, though not yet everywhere. Component is its word for module.` with `Shopify, staying one application, had its components (modules) own their data to decouple them, not everywhere.` |
| 21 | Modules that may not read each other's tables cannot join across them | same | own inference | Labelled in place and listed. Follows from the terms | none |
| 22 | A first step is to record which group each table belongs to, as GitHub and GitLab did | same | supported | GitHub post, "Virtual partitions" (schema domains). GitLab documentation, "GitLab Schema". "Cheaper" is our judgement and is not listed | Replace `A cheaper first step is` with `A first step is` |
| 23 | GitHub kept tables under one owner where consistency was crucial, moving data into tables of one group | When one transaction must cover both | supported | GitHub post, the paragraph after the transaction check: data is extracted into new tables of the same domain so they stay on one cluster. "Crucial" is the post's own word | Optional: replace `where consistency was crucial,` with `where consistency was vital,` |
| 24 | Between two services, the one whose rule the transaction protects takes both tables, and the other asks it to make the change | same | own inference | Labelled in place ("our reading") and listed. Sound | none |
| 25 | Microsoft: if you keep combining data from several services, the line may be in the wrong place | same | supported | Microsoft, Challenges and solutions, end of challenge 2 ("might be a symptom") | none |
| 26 | The three questions, their outcomes, the alt text, the `desc` and "In words" | The decision in one picture | own inference | Labelled. See "Pictures" below. All agree | none |
| 27 | "Work that spans two databases cannot be undone as one"; GitLab: if the second update fails, the first stays | What it costs | supported with a wording fix | GitLab documentation, "Removing cross-database transactions": the first update is not rolled back because the other record is on a different database server. The page now defines a database as a set of tables and shows two sets on one server; by that definition the sentence is too wide. The source's own condition is a different server | Replace `Work that spans two databases cannot` with `Work that spans two servers cannot` |
| 28 | A foreign key "cannot span two databases" | same | supported with a wording fix | Same reason as 27. The sentence is unchanged, but the new definition changes what it says: the page's own "Going deeper" notes that named groups on one PostgreSQL database are reached by grant alone | Replace `It cannot span two databases.` with `It cannot span two servers.` |
| 29 | Orphaned rows are rows that point at nothing; the clean-up only avoids them | same | supported | GitLab documentation, "Foreign keys that cross databases". The gloss is listed as ours; it sits close to the source's own phrase | Optional: replace `rows that point at nothing` with `rows whose target is gone` |
| 30 | Helland, 2005: what a service sends you may have changed since | same | supported | CIDR paper, section 2.2 | none |
| 31 | Fowler describes a reporting database copied from the operational one, which must be kept fresh | same | supported | Reporting Database: first paragraph and the paragraph on its downside | none |
| 32 | More servers to run, once you add them | same | own inference | Follows from the page's own split of tables from servers | none |
| 33 | GitHub 2019: 950,000 queries a second, 900,000 on replicas, 50,000 on the primary, about 95%; what stayed on the primary included every write | Rough numbers | supported | Partitioning post, "Results", first bullet. 900,000 ÷ 950,000 = 94.7%. The last clause is ours, listed, and true by what a primary is | none |
| 34 | Replicas take reads, not writes, so one way to unload a primary's writes is to move a table group to a second server | same | own inference | Listed. Holds; "one way" leaves room for others | none |
| 35 | GitLab: 96 virtual processors, near the ceiling; CI tables 48.98% of writes and 17.87% of reads in one sample; moving them would take about half the primary's writes | same | supported | Blog part 1: "How it began" and the table | none |
| 36 | "Untangling the code takes far longer than moving the data": about a year for GitLab; months against four hours for GitHub | same | own inference | Listed as our summary. Blog part 1 (application changes took almost a year); February report (months for the first two steps, four hours for the rest). The 600 figure is unchanged text and was not reopened | none |
| 37 | One shared server fails this way, whoever owns the tables | How it fails | own inference | Listed ("a cost of sharing one server"). Matches the "shared server still shares load" paragraph | none |
| 38 | In another event, new application code sent a different mix of queries and load on the primary jumped; every service relying on the cluster suffered | same | supported | February report, timeline, 27 February. No longer tracks the report's wording | none |
| 39 | Those two lasted 52 and 263 minutes; the other two, with other triggers, 47 and 132 | same | supported | Timeline: 52 minutes; 47 minutes (a planned promotion); two hours 12 minutes (a connection threshold); four hours 23 minutes | none |
| 40 | Days later GitHub moved one heavily used table group to a server of its own; load on the old primary fell 20% | same | supported | February report, "Immediate changes": a new cluster, and load on the old primary down 20 percent | none |
| 41 | Billing's query fails "at tracking's next deploy" | same | own inference | Our example; the added word makes clear whose deploy | none |
| 42 | Dehghani, 2018: services extracted, data left shared; their pace is set by the shared store | same | supported | Article, the section on decoupling data early | none |
| 43 | GitLab: a join replaced by two queries, the first fetching identifiers, can pull every matching identifier into memory if the first has no limit | same | supported | GitLab documentation, the worked example under removing joins. The source's condition is no limit and no filter on a unique column; the Defence line's "bounded" covers both | none |
| 44 | GitLab: removing a transaction because it spans two databases can leave half-finished writes | same | supported | Same page, "Removing the transaction block": consistency is given up, and the second update may never run | none |
| 45 | Defence: split only joins with a bounded first query; for one transaction, keep tables together | same | supported | GitLab documentation: fetching identifiers first is not advisable unless the result is guaranteed bounded. GitHub post for the second half (claim 23) | none |
| 46 | GitLab listed existing crossings and failed the build for new ones, expecting new ones to appear faster than old ones were fixed | Going deeper | supported | Blog part 1: an expectation, stated as one | none |
| 47 | The two accounts "were both eased by moving tables to separate databases" | same | own inference, wording fix | Labelled. "Eased" is right. By the page's new definitions the move was to separate servers; a separate database on the same server would not have taken load off the primary | Replace `moving tables to separate databases.` with `moving tables to separate servers.` |
| 48 | "Here 'database' is each product's own term" | same | own inference | A needed guard now that the page has its own definition; accurate for both manuals | none |
| 49 | Self-check answer 1 | Check yourself | own inference | Restates the short answer | none |
| 50 | Self-check answer 2: one database with shared tables; five servers would cost joins and transactions today; to prepare, record which module each table belongs to | same | own inference | Agrees with the short answer, table row 1, the picture's first outcome and claim 22 | none |
| 51 | Ledger: the grants, bounded queries and keeping tables together come from Richardson, GitLab and GitHub | Our own reasoning | supported | Claims 18, 45 and 23 | none |

## The points the writer asked about

**The rule.** It is ours and is listed as ours in the ledger, twice over (the
verdict, and "the rule that inside one application tables are shared and
owning them is optional"). The short answer, the summary, table row 1, the
first outcome box of the decision picture, "In words" and self-check answers
1 and 2 all say the same thing: shared tables while everything deploys
together. I found no disagreement between them.

It does not misstate any source. Two things keep it from being clean:

- In the body it is stated as settled ("the first row is the rule", "is a
  rule only between"), with no mark that it is ours at that spot (claim 15).
- Shopify is the counter-example the page itself cites. It stayed one
  application and still had components take ownership of their data, to
  reduce coupling, not as a step towards services. Placed after Newman's
  hedge with no reason given, it reads as a second hedge (claim 20). With
  the two fixes the page says plainly: this is our rule, and one large
  application chose stricter.

Newman's account does fit "an optional hedge": he calls it that himself.
GitHub and GitLab fit "record the groups first": both did, and then enforced
the groups only because they meant to move them.

**New content said to be labelled ours.** Each holds and each is listed:

| Item | Labelled in place | Listed in the ledger | Holds |
|---|---|---|---|
| Which service takes both tables | yes ("our reading") | yes | yes |
| Signs that a separate server is due | yes ("as we read the accounts") | yes | yes |
| Barred modules cannot join | yes ("by our reasoning") | yes | yes |
| Moving a table group is one way to unload writes | no | yes | yes |
| Definitions of database and database server | no (definitions) | yes | yes, with claims 27, 28 and 47 |

Not listed: the judgement "cheaper" (claim 22) and the gloss "Component is
its word for module" (it goes with the fix for claim 20).

**What was cut.** No dangling reference was found.

- Lock paragraph: the word "lock" no longer appears, and it is gone from the
  list of definitions and from the Richardson and AWS rows.
- Newman's "safe to change" point: gone from the body and from his row. His
  full introduction now sits at his first mention.
- Named groups: gone; no row lists it. The PostgreSQL paragraph still
  explains named groups on its own.
- Shoup's two passages: gone. His name appears only under "Read or watch
  next" and in his row, which says so.
- GitLab's 120 and 93 minutes and its near-identical second database: gone
  from the body and from the blog row. "GitLab chose planned downtime
  because rollback was simpler" stands without them.
- GitHub and GitLab each keep a one-phrase introduction at their new first
  mention. "The accounts below" in the signs paragraph points forward
  correctly.

## Pictures

**`shared-or-owned-tables.svg`.** The picture, its `desc`, the alt text, the
caption and the body agree: the lower half shows a dashed outline labelled
"one database server" holding "tracking's tables" and "billing's tables";
the alt text and caption say one server holds both; the body says "in the
picture, one server holds both". (The `desc` says the tables "can sit" on one
server and the alt text says "sit"; both are true of the picture.)

Still our own design. I opened Richardson's database-per-service diagram
again today. His has two dashed outlines, one round each service and its
table, with interface symbols and tables showing columns and sample rows.
Ours has one dashed outline, with a different meaning (a server, enclosing
both sets of tables), a different domain, no column detail, an arrow between
the services and a contrasting shared half. The dashed outline is ordinary
notation, not his figure.

**`three-questions.svg`.** The picture, `desc`, alt text and "In words"
agree: two questions about tables with three outcomes, a rule, "Then,
whatever the answer above", and a third question about servers that applies
to all three. The first outcome box now reads "One database, shared tables".
The third question names "one service or table group", which closes round
1's gap. No source has a decision picture; it is ours.

Not a fact matter, for the writer: in the first picture's dark-mode rules the
dashed server outline keeps its light-mode grey, and the `.rule` line there
is indented differently from its neighbours.

## Wording that follows a source

No run of copied wording was found in the changed text. All five runs listed
in round 1 are gone. Three light echoes remain, each a single word or a
common phrase, with optional fixes in the table:

1. Claim 23: "crucial", the GitHub post's word.
2. Claim 10: "must be coordinated ... every", close to Microsoft's sentence.
3. Claim 29: "rows that point at nothing", close to GitLab's phrase for
   orphaned records.

Two ledger cells also repeat a source's phrase; see ledger findings 2 and 3.
The one marked quotation ("a few tens of milliseconds") is exact and short.

## Ledger findings

1. **The warning sign sits in the wrong row.** The page states one warning
   sign: data that keeps needing to be combined. That is the .NET guide
   (Challenges and solutions). After round 1's fix, the Data considerations
   row lists a different sign, services that keep exchanging data, which is
   in that source but is not on the page; and the next row's "the same
   warning sign" now points at it. Fix both rows together (the pair is
   shorter than before):
   - Data considerations row: replace `the warning sign of services that
     keep exchanging data; avoiding shared data stores` with `avoiding
     shared data stores`.
   - Challenges and solutions row: replace `the same warning sign` with
     `the warning sign of constant combining`.
2. **Fowler, Integration Database row.** The body now says he reports a
   view; the row still calls it his. Replace `his view that such databases
   are best avoided` with `the view he reports, that they are avoided`.
3. **Dehghani row.** The body was reworded away from the source's phrase;
   the row still carries it. Replace `moving only as fast as the shared
   store` with `pace set by the shared store`.
4. **GitHub February row (optional).** The page now gives the causes of two
   events and the durations of four. Replace `their causes and durations`
   with `two causes, all durations`.
5. **No row lists a use that is gone.** Checked row by row against the body
   for the lock example, the "safe to change" point, named groups, Shoup's
   passages, the downtime minutes and the identical second database.
6. **Shoup row.** "Recommended under 'Read or watch next' only; no statement
   on the page rests on it" is accurate. The talk is not implied to have been
   watched, here or in the read-next entry.
7. **GitLab blog row and the robots file.** Read again today. The file has a
   block naming AI clients that disallows four folders: the search folder,
   the `api` folder, the `exp` folder and one resources folder that the
   file's own comment says holds partner papers. The blog path is disallowed
   for no one. The row describes this accurately and says what the block
   disallows, as `docs/sources.md` requires. By that rule the block refuses
   those folders only. I opened one blog page and no disallowed path. The
   reading remains the orchestrator's; if the owner rules otherwise, claims
   35, 36 (in part) and 46 come out with the row.
8. **Access levels** match the research log for every row. Nothing rests on
   `model memory` or `secondary summary`.
9. **Read more fully than the log records, by the fact checker, round 2,
   2026-12-25:** Shopify's post from "Isolating Dependencies" through the
   paragraphs on its tracking tool and planned enforcement; Richardson's
   database-per-service diagram (seen, to compare with our picture). The
   ledger's "diagrams not seen" stays true of the research. No level needs
   raising.
10. **"Our own reasoning"** lists every new item the reviser reported. The
    Defence bullet is now correct.

## Link findings

No link was added or removed by the revision. The fifteen ledger addresses
I requested today answered normally and hold what the page says. (One more
page, from the MySQL manual and not in the ledger, was fetched and not used.) The two
GitHub addresses still redirect to the same paths on the company's other
blog host. The three links to other pages of the site point at files that
exist; the replication page uses the terms "primary" and "replica" that this
page now takes from it.

## Honesty rules

- Copied text: none beyond the three light echoes above.
- Copied figures: none; both pictures are our own.
- Invented numbers: none. The numbers the revision kept were found again in
  their sources (claims 33, 35, 39, 40); the one sum left, 900,000 ÷ 950,000,
  was redone.
- Conditions on numbers: carried ("on average", "in one sample"). The two
  and two split of the February durations now matches the heading.
- Incidents: first-party.

## What I could not check

- Microsoft's figure on the Data considerations page: the file was
  downloaded but is drawn as outlines with almost no text, and I had no tool
  to display it. Round 1 compared the source pictures; the only thing new in
  ours is the dashed server outline, which I compared against Richardson's
  diagram only.
- The parts of Newman's talk shown only on slides.
- Unchanged text and the sources behind it, which were outside this round.
