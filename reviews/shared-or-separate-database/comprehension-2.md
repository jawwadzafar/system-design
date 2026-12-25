**Verdict: PASS**

Comprehension review, round 2, of `content/decisions/shared-or-separate-database.md`.
Fresh reader; round 1 not seen. No blocking confusion from the top through
"How it fails". Six slowing findings and some minor ones below.

Read: the page, both SVGs, light screenshots 01 to 12, dark screenshots 02 to
05 (every slice with a diagram or the arrangements table). Slice 12 is already
inside the Sources list; I did not open slices after 12, so the rendering of
the rest of Sources and the closing notes is unchecked.

## The short answer, restated without looking

While everything is one application that deploys together, keep one database
and let any code read, join and change any table. As soon as a second,
separately deployed service needs the data, every table gets exactly one
owning service and the others ask that service through its interface; a
separate database server is a different question, answered only by load or
failure isolation.

That matches the page.

## The question I was asked to look hardest at

**Can I say exactly what a one-application team should do?** Yes: one
database, shared tables, modules may join and change each other's tables. Do
not add servers per module. As cheap preparation, record which module (group)
each table belongs to.

**What changes when two things deploy separately?** Each table gets one owning
service, the only one that reads or writes it. The other service asks through
the interface. Enforce it with one database user per service and grants. If one
transaction must cover both sets of data, put both tables under one service.
All of this can stay on one server.

**Do the four places agree?**

| Place | One application | Two things deploy separately | Separate server |
|---|---|---|---|
| Short answer | one database, any code joins any table | second service asks the owner; one owner per table | only for load or failures |
| Arrangements table | row 1, "everything deploys together" | row 2, private tables on a shared server | row 3, load or failures kept apart |
| Decision picture | Q1 no: one database, shared tables | Q1 yes, then Q2: one owner of both, or private tables per service | Q3, "whatever the answer above" |
| Self-check answers | Q2: shared tables are right, five servers cost joins today | Q1 and Q3: ask the owner, remove the grant | Q1: only for load or failures |

They give the same instruction. The trigger is worded four slightly different
ways ("a second service needs that data", "services deploy separately", "a
second service, deployed on its own, need this data", "a second service
deploys on its own") but, given the definition of a service in the first
lines, they mean the same thing. I found two places where the page wobbles
around that instruction; both are slowing, listed as findings 3 and 4.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Three arrangements | "Richardson lists three levels of separation; the table merges two and adds sharing." | I am never told what his three levels are, so I cannot tell which two were merged or why it matters to me. The sentence is about where the table came from and I cannot decode it. I skipped it and lost nothing, but I re-read it twice first. | slowing |
| 2 | Three arrangements | "Its objection is to a shared schema or shared tables. Either way, two services would depend on one layout." | The page defined schema as the layout of a database's tables and columns. With that definition I cannot see how "a shared schema" differs from "shared tables", so "either way" has nothing to contrast. | slowing |
| 3 | Draw it before you need it | The heading itself, then "describes one application whose modules each keep their own data. He calls it a hedge" | The heading is an order. Two paragraphs earlier the page said that inside one application "the first row is the rule" and modules may join and change each other's tables. So for my one application: do I keep module-private tables or not? The section reports Newman and Shopify doing it, names the price, then offers "a cheaper first step". I had to reach self-check 2 to be sure the page's own advice is "share, and only record the grouping". The section never says which of the two it recommends. | slowing |
| 4 | Three arrangements, row 3; the decision picture, question 3 | "The same across servers, and one more server to run"; "Then, whatever the answer above" | "The same" needs the row above to mean anything; on a phone the row above has scrolled by the time I parse it. More important: question 3 applies even when the answer to question 1 was "shared tables". So one application can end up with a table group on a second server, where it can no longer join it. That sits awkwardly beside the bold "One database for one application" and "let any code join any table". GitHub and GitLab later turn out to be exactly this case. Nowhere before "Rough numbers" does the page say plainly that a single application that outgrows one server gives up joins to the moved group. | slowing |
| 5 | When one transaction must cover both | "the service whose rule the transaction protects takes both tables, and the other asks it to make the change" | Abstract, with no example. I cannot tell from this which of tracking and billing would take both tables in the page's own parcel example, or what "whose rule" means when both teams think the rule is theirs. Advice I could not yet act on. | slowing |
| 6 | Three arrangements; How it fails | "a primary nearly full although replicas take the reads"; "before the primary is full" | Full of what? I first read disk space. "Rough numbers" later suggests it means processing capacity for writes ("The write side fills first", "near the practical ceiling"). The sign I am told to watch for is not something I could put on a dashboard from this wording. | slowing |
| 7 | The short answer | "Once a second service needs that data, it asks the owner" | "The owner" is used one sentence before it is defined. Resolved immediately. | minor |
| 8 | In plain words | "This is a **database per service**." against the first picture | The top panel labels its outer box "one database". The bottom panel has two outer boxes with no such label, only "tracking's tables" and "billing's tables". I inferred these are the two databases of "a database per service", but the picture does not say so. | minor |
| 9 | What sharing costs as teams multiply | "Richardson adds that work slows." | Which work, and why does he add it if the sentence before already said changes must be coordinated? Reads as a dangling fragment. | minor |
| 10 | What it costs | "a reporting database copied from the operational one" | "Operational" is not explained; I guessed "the one the application uses". | minor |
| 11 | When one transaction must cover both | "GitHub did this where consistency was crucial" | "Consistency" is used as a term without explanation here or under "Before you read". I guessed "the data must agree". | minor |
| 12 | How it fails, A join replaced carelessly | "split only joins with a bounded first query" | Understandable from the sentence before ("if the first query has no limit"), but "bounded" is a new word for the same idea. | minor |
| 13 | How it fails, One query slows every feature | "Those two lasted 52 and 263 minutes; the other two, with other triggers, 47 and 132." | Four numbers in a row at phone width; I could not keep which was which, and the point (all four hit one cluster) does not need them. | minor |
| 14 | Going deeper | "PostgreSQL also calls this a 'schema'"; "Here 'database' is each product's own term" | The page redefines both "database" and "schema" for one paragraph. I followed it, slowly. Not counted against the page. | minor (deeper) |

## Terms used before explained, or never explained

- "the owner" (short answer): one sentence early.
- "table group" (short answer): used there, defined under "Three arrangements".
- "commits" (What sharing gives you): never explained here; I assume the transactions step taught it, but "Before you read" does not say so.
- "consistency" (When one transaction must cover both): never explained here.
- "operational" database (What it costs): never explained.
- "full" for a primary: never said what fills.
- "rollback" (Going deeper): not explained; deeper layer only.

Explained in place and fine: service, database, database server, shared
database, interface, database per service, schema, table group, modules,
grant, foreign key, orphaned rows, cluster, CI, merge requests, component.

## Self-check answers, written before opening the answers

1. Share one database and all its tables while there is one application that
   deploys as a unit. When a second separately deployed service needs the data
   it must ask the owning service and not read the tables; a second server is
   only for keeping load or failures apart. **Matches.**
2. No. Nothing deploys separately, so shared tables are right; five servers
   would throw away joins and transactions between modules now, and add
   servers to run, for no gain. If you want to prepare, note which module each
   table belongs to. **Matches.**
3. Tracking changed a column in `parcels` that notifications relied on;
   because it read the table directly, the whole table layout was something it
   depended on. Lasting fix: notifications asks the tracking service through
   its interface, and its database permission on `parcels` is taken away.
   **Matches.**

## Pictures

**Sharing the tables, or asking the owner** (`shared-or-owned-tables.svg`).
Top: both services point into one database; a coloured arrow from billing to
`parcels` is the thing to notice, with a legend line under it. Bottom: billing
points sideways at tracking ("asks for weight"), each service points only at
its own tables, and a dashed outline marked "one database server" surrounds
both. I read it correctly at phone width in light and dark. All text is
legible; nothing overlaps. The dashed server outline is faint in dark mode but
visible. See finding 8 for the missing "database" label on the lower boxes.
The picture is taller than one screen slice, so the lower panel's server and
tables are seen apart from its two service boxes; it still read fine.

**The decision in one picture** (`three-questions.svg`). Three questions:
question 1 no gives shared tables, yes leads to question 2; question 2 yes
gives one owner for both tables, no gives private tables per service; then,
under a rule and the words "Then, whatever the answer above", question 3 about
load or failures, no gives "Stay on one server", yes gives its own server.
Fully legible at phone width in light and dark, and it fits one screen. It
agrees with the short answer, the table and the "In words" line under it.
Small point: "Stay on one server" is bare text while every other outcome is a
box, so for a second I did not read it as an outcome.

**The arrangements table.** Three columns fit at phone width in both themes;
the middle column wraps to six lines in row 2 but stays readable.

## Where I would have stopped

After "The decision in one picture" and its "In words" line. By then I had the
rule, the three arrangements, how to enforce the line and what to do when a
transaction spans two services. That is complete and, as far as I can tell,
consistent with everything after it. "What it costs" is the next thing I would
have wanted on the day I actually split something.

## Layers

I followed everything down to and including "How it fails". "Going deeper"
held up except the PostgreSQL and MySQL paragraph (finding 14), which I
followed only on a second read.

## The three changes that would help most

1. In "Draw it before you need it", say outright what the page recommends for
   one application: share tables and record the grouping, with module-owned
   data as an option that costs joins. At present the heading orders one thing
   and the preceding paragraph and self-check 2 say another.
2. Say once, near the table or question 3, that a single application can also
   reach the third row, and that the moved table group can then no longer be
   joined or covered by one transaction; and say what "full" means for a
   primary.
3. Give "the service whose rule the transaction protects" a concrete case from
   the parcel example, and drop or decode the two sentences that cannot be
   read without the sources ("merges two and adds sharing"; "a shared schema or
   shared tables. Either way").
