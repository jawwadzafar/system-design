**Verdict: FAIL**

Comprehension review, round 1, of `content/decisions/shared-or-separate-database.md`.
Read: the page, its two SVGs, and phone screenshots 01 to 15 (light), plus 02, 04 and 05 (dark). Nothing else.

One blocking confusion sits in the sections above "Going deeper": the page gives two
incompatible instructions for the commonest case, one application that deploys together.
Everything else is slowing or minor. My restated short answer and my self-check answers
matched.

## Short answer restated

Keep one database while everything deploys as one unit, but have each part of the code be
the only reader and writer of its own tables. Once a second, separately deployed service
needs that data it must ask the owning service instead of reading the tables, and a
separate database server is only worth it when one service's load or failures must be kept
away from the rest.

This matches the page's short answer.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Short answer; Three arrangements; The decision in one picture; Check yourself 2 | "let each part of the code own its tables ... one owner: the only code that reads or writes it" against the table row "**Shared tables** — Choose it when: Everything deploys together", and answer 2: "stop modules reading each other's tables ... without losing joins and transactions today" | These disagree. The short answer and the picture say that inside one application every module owns its tables and nobody else reads them. The table says that when everything deploys together I should choose shared tables. Answer 2 then says both at once: stop modules reading each other's tables, and keep joins. If the orders module may not read the customers table, it cannot join to it. I cannot tell which rule applies to my single application: may modules join across each other's tables, or not? May one transaction span two modules' tables if each module does its own writes? This is the first decision the page asks me to make, and I could not act on it. | blocking |
| 2 | In plain words; first picture; Three arrangements | "This is a **database per service**" and the picture's two boxes each labelled "its database" | "Database" means three things on this page: a set of tables, a logical database, and a server. "Database per service" is defined as billing keeping invoices "in tables of its own", but the picture draws two separate databases, and I took that to mean two machines. Two screens later the page says owning tables does not need a separate machine. The arrangement the page actually recommends first (private tables on a shared server) is never drawn. I had to go back to work out that "database per service" covers rows 2 and 3 of the table. | slowing |
| 3 | Three arrangements | "Private tables can also be put in a named group per service" | What is a named group? A naming prefix, a folder, a database feature? It is explained only in "Going deeper" (PostgreSQL's "schema"), which I am told I may skip. "Also" suggests a fourth arrangement but it is not in the table. | slowing |
| 4 | Three arrangements | "The trouble starts when they share a schema or the same tables." | The page defined schema as "the layout of a database's tables and columns". Sharing a layout versus sharing the same tables: I could not see the difference between the two halves of this sentence. | slowing |
| 5 | When one transaction must cover both; decision picture, question 2 | "Keep those tables under one owner." | Advice I could not act on. Billing and tracking are two teams. If one transaction must cover `parcels` and `invoices`, who becomes the owner? Do the two services merge, does one table move, does the other service then ask through the interface? The picture ends at this box with no next step, so I do not know where those tables then live (questions 3 is never reached). | slowing |
| 6 | What sharing costs | "one service's long transaction holds a lock that blocks another service" | Understood. But the page never says whether private tables on a shared server remove this, or only a separate server does. I guessed private tables remove it, since nobody else touches the rows. | minor |
| 7 | Short answer; table; picture question 3 | "its load or failures must not reach the others" | How would I know that this is the case for my system? The only help is far below in "Rough numbers" and "How it fails", and it is about very large companies. No sign I could look for on an ordinary system (for example, primary near capacity on writes). | slowing |
| 8 | Rough numbers | "**The write side fills first.**" ... "The primary's share was what could not be spread." | I had to assemble the argument myself: reads can go to copies, writes cannot, so the only way to spread writes is to move tables to another primary, which is the "server per service" row. The page never says that last step, so the paragraph reads as two facts without a conclusion. Also "replicas" is used here; "Before you read" calls them copies and never gives the word. | slowing |
| 9 | Rough numbers | "**Separating takes far longer than moving.**" | I did not know what "separating" and "moving" each meant until the end of the paragraph; I guessed separating is untangling the code and moving is copying the data. | slowing |
| 10 | What it costs | "says it only avoids orphaned rows. It does not restore the guarantee." | "Orphaned rows" is not explained; guessable. What the lost guarantee means in practice (a row can briefly point at nothing) is not said. | minor |
| 11 | How it fails, One query slows every feature | the whole GitHub story | The story is about one overloaded primary. I was not sure whether this is a failure of services sharing tables or simply of having one big database; the page does not tie it back to row 3 of the table in so many words. The defence "move a group out before the primary is full" gives no way to tell what "full" looks like. | minor |
| 12 | How it fails, Another team's change | "billing's query fails at the next deploy" | Whose deploy, tracking's or billing's? If tracking's, say so. | minor |
| 13 | How it fails, A join replaced carelessly | "removing a transaction to get past a cross-database check" | What check? Nothing above "Going deeper" has told me a check exists. It is explained two screens later in the optional section. | slowing |
| 14 | How it fails, A join replaced carelessly | "can load an unbounded list of identifiers into memory if the first query has no limit" | The mechanism is assumed: the first query fetches ids, the second query uses that list. One clause would do. I guessed it. | minor |
| 15 | How it fails, The services split | "eBay built a service layer in 2008 that went unused" | "Service layer" is not explained; I read it as "services in front of the databases". | minor |
| 16 | Throughout | "part of the code", "module", "component" | Three words for what seems to be one thing. "Module" first appears in "Draw it before you need it" and in the picture without a definition. | minor |
| 17 | Going deeper | "a separate PostgreSQL database rules out a plain join across services, while a named group relies on grants" | Followable only after re-reading, and it finally explains confusion 3. "A plain join" implies there are other kinds; not said. I was not lost, only slowed. | minor (deeper layer) |

## Terms used before explained, or never explained

- **module / component**: never defined; used as a synonym of "part of the code".
- **named group (of tables)**: used in "Three arrangements", explained only in "Going deeper".
- **replica**: used in "Rough numbers" and "How it fails"; "Before you read" gives "primary" but only "copies".
- **cross-database check**: used in "How it fails", explained in "Going deeper".
- **orphaned rows**: never explained.
- **service layer**: never explained.
- **database user**: never explained (I know it; a reader who has only used an ORM may not).
- **rolled back**: assumed from the transactions step; not in "Before you read".
- **database** versus **database server**: never distinguished in so many words, though the whole decision turns on the difference.

Defined well where first used: service, shared database, interface, schema, lock, grant, foreign key, cluster, CI, merge request.

## Check yourself: my answers before opening

1. *When do you share, and when not?* Share one database while everything deploys together, with each part owning its tables. Once a service deploys on its own, it asks the owner instead of reading the tables, and gets its own server only for load or failure isolation. **Matched.**
2. *Five servers for five modules?* No. Nothing deploys separately, so the trigger has not happened; five servers cost joins, transactions and operations work now for nothing. Mark which module owns which tables so a later split is cheaper. **Matched**, but the model answer's "stop modules reading each other's tables ... without losing joins" is where confusion 1 bites: I would not have written both halves, because I do not see how both can hold.
3. *Notifications fails after a tracking deploy?* Tracking changed a column or table that notifications read directly. Lasting fix: notifications asks the tracking service through its interface, and its database permission on `parcels` is removed. **Matched.**

## Pictures

- **Shared or owned tables** (slice 02, light and dark). Shows two services over one database with a coloured arrow for billing reading `parcels`, then the same two services each over their own database with billing asking tracking. Fully readable at phone width in both themes; labels are large enough; the legend line explains the coloured arrow. Two remarks: the coloured arrow ends on the edge of the "one database" box near `parcels`, not on `parcels` itself, so the legend is doing the work; and the lower half draws two separate databases, which fed confusion 2. The middle arrangement is not shown.
- **Three questions** (slices 04 to 05, light and dark). A three-question flow with yes/no arrows and four outcomes. Readable at phone width in both themes; text is not cramped. The two outcomes the page prefers are outlined in colour, which helps. The "yes" outcome of question 2 is a dead end (confusion 5). The sentence under it ("In words: ...") is a good summary.
- **Table "Three arrangements"** (slices 03 to 04). Three columns fit at phone width without sideways scrolling; readable in both themes. The header row falls at a slice boundary, which is an artefact of the screenshots only.
- No picture is blank or unreadable. The sources table renders as stacked cards and reads well.

## Where I would have stopped

After "The decision in one picture" and its one-line summary. By then I had the rule, the
three arrangements and the trigger for each, and as far as I can tell it was complete and
true, apart from the unresolved question of what "own" allows inside one application
(confusion 1). I would have skimmed "What it costs", which is clear and worth it, and
probably skipped "Rough numbers", whose first paragraph did not tell me why I was reading
it until I worked it out.

## Layers

I could follow everything down to and including "How it fails" except confusion 1; the
others cost re-reading, not understanding. "Going deeper" did not lose me. Its first
paragraph ("How a shared database is taken apart") is the clearest practical passage on
the page, and its fourth paragraph answers a question the main text raised and left open.

## The three changes that would help most

1. Settle what happens inside one application. Say in one place whether modules that
   deploy together may join and transact across each other's tables, and make the short
   answer, the first table row, the first outcome box of the picture and answer 2 say the
   same thing. At present "shared tables when everything deploys together" and "each part
   is the only code that reads its tables" cannot both be followed.
2. Separate "database" from "database server" early, and show the middle arrangement.
   The first picture makes "a database per service" look like two machines; the
   recommended first move is private tables on one server, and it is the only arrangement
   with no drawing. Explain "named group" where it is first used, and fix the sentence
   "share a schema or the same tables", which does not parse with the page's own
   definition of schema.
3. Make the two thin pieces of advice actionable: what "keep those tables under one
   owner" means for two teams (who owns, what the other does), and how a reader would
   recognise that "load or failures must not reach the others" on an ordinary system.
   Give "The write side fills first" its concluding sentence, and explain the
   "cross-database check" where "How it fails" mentions it.
