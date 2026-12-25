**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/shard-a-database.md` (step 30).
Read: the page, its three pictures as rendered, and phone screenshots 01 to 15
(light), plus dark 02, 03, 05 and 06. Nothing else.

No blocking confusion from the top through "How it fails". Seven slowing
findings, the first of which is close to blocking and should be fixed.

## Short answer restated

Do not split a database until it has filled its machine and you cannot buy a
machine twice as big; then first move self-contained groups of tables to their
own servers, and only cut one group's rows across servers (sharding) if that
group alone still fails the same test. Shard by the id of whoever owns the
rows, usually the customer, after making every query carry that id, because
the work takes years and the key is very hard to change later.

I believe this is what the page means.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Short answer | "The accounts we read took one to three years." | On a page about customers and accounts ("a company, an account, a shop"), "accounts" first read as customer accounts. It also does not say what took one to three years: the sharding project. I worked it out from "Rough numbers", ten screens later. | minor |
| 2 | Short answer, against "One test, asked twice" | "Not until your database fills its machine" against "Do not wait for the last machine size: the work is long. Intercom ... judged it had about two years of room, began at once" | The rule says wait until the machine is full. The next paragraph says do not wait, and its example started with two years of room, which is not full. If the work takes one to three years and I start when the machine is already full, what carries the load meanwhile? "If a larger machine is left, move to it" covers only the case where one is left. I ended up reading it as "start when no machine twice as big exists, even if a somewhat bigger one does", but the word "full" in the rule and "two years of room" in the example pull opposite ways. "Full" is also never defined on this page. | slowing (nearly blocking) |
| 3 | Try the cheaper moves first | "used automated checks to find the queries and transactions that crossed between groups. With those removed" | How do you remove a query that joins two groups? Rewritten in the application? This is the whole work of the step and it is one clause. Also "main cluster" and "host" are used without a word on what they are here. | minor |
| 4 | Try the cheaper moves first | "tables that are joined or changed together, and with nothing else" | I got it, but the page never says which of the tracker's tables form a group. The first picture implies billing is one and parcels plus scans another; one sentence would confirm it. | minor |
| 5 | The table | "A customer too big for a shared shard" | No test for "too big". The self-check expects me to judge that 40% of writes qualifies. I guessed right, but the page gave me no rule. The page also never says how many shards to make. | slowing |
| 6 | The table; Two cases | "Use a finer key for its busiest tables" | "Finer key" is never defined. It appears in the table, is repeated in "Two cases" with a pointer forward, and only Slack's example (by channel, by user) shows what it means. It also quietly breaks the page's main promise, that one customer's rows sit on one shard, and that is not said until the Slack paragraph. | slowing |
| 7 | The key is whoever owns the rows | "whether it would still work with a filter on that id added to every table" | Had to re-read. I think it means: add `where customer_id = X` to each table the query touches and see whether the result is still right. | minor |
| 8 | Two cases | "keep the map as a **directory**: a table from key to shard. A rule that only hashes cannot place one customer specially" | "Hashes" is not taught here and not listed in "Before you read"; I am assuming step 15 covered it. The page also never said what the alternative to a directory was before telling me not to use it. | slowing |
| 9 | Two cases | "keep a **lookup table** from the column it does have to the key" | Where does this table live? It cannot be on a shard, since I do not know the shard yet. So it is a single unsharded table with one row per parcel: does it not fill up like the database did? Asserted, not explained. Also two mapping tables are introduced in adjacent paragraphs (directory: key to shard; lookup table: column to key) and they are easy to mix up. | slowing |
| 10 | Two cases | "uses a separate system fed from every shard" | What kind of system, fed how? I could not act on this. | minor |
| 11 | Short answer against the table | "make every query name it" against "Add the key, or a lookup table, or a separate system" | The short answer and self-check 1 are absolute: every query names the key. The table, picture and self-check 3 allow two outs. I reconciled them (after a lookup the query does name the key; analysis queries leave the shards), but the page does not do this for me. | minor |
| 12 | What it costs | "Citus rejects a primary key or uniqueness rule that leaves out the shard key column." | Why? No mechanism. I guess that no single server can check a value against rows on other servers. And the consequence for the running example (can a tracking number still be unique?) is not drawn. | slowing |
| 13 | How it fails, One customer outgrows | "*Defence:* the two customer rows of the table." | The table is four screens up on a phone. I had to scroll back to learn the defence. | minor |
| 14 | How it fails, One shard down | "assigns each request to one shard and its other stores before application code runs, and lets nothing reach across" | "Its other stores" is unclear: the shard's? The request's? What stores? And if nothing may reach across, what became of the actions that had to run on every shard? | slowing |
| 15 | How it fails, A write to two shards | "two-phase commit, which keeps the promise and commits more slowly" | Named, not explained. Acceptable because a later step is promised, but it is a term of art I do not know. | minor |
| 16 | Going deeper | "a router that speaks the database's protocol"; "managed Vitess"; "replay the changes made since from the database's log"; "cutover"; "collection" | Followed the gist. "Cutover" and "collection" are not explained. "Read that with care: it is a vendor's customer writing mid-move" took two reads. Does not count against the verdict. | minor |

## Terms used before being explained, or never explained

- "full" (of a machine): the rule's first condition, never defined here.
- "finer key": never defined; shown by one example late.
- "hashes" / a rule that only hashes: assumed from step 15, not listed.
- "main cluster", "host": GitHub paragraph.
- "tenant": defined where used, then used only twice more. Fine.
- "two-phase commit": named, deferred to a later step.
- "its other stores": Shopify defence.
- "cutover", "collection", "managed": Going deeper only.
- "scatter query": defined in "Two cases", but the idea is used from "In plain words" on. Fine.

## Check yourself: my answers before opening

1. Not until the database is full and no machine twice as big is on offer;
   move table groups out first, then shard a group that meets the same test,
   by the owning customer's id, after every query names it. **Matches.**
2. 96 cores is not twice 64, so the test is met and there is one group: shard
   by chain id. Start now and move to the 96-core machine in the meantime.
   Keep a directory so the 40% chain can have its own shard. Add a lookup
   table from phone number to chain id. **Matches.** Two notes: I had to guess
   that 40% counts as "too big for a shared shard" (finding 5), and one phone
   number could belong to bookings at several chains, which the answer does
   not mention.
3. Some queries carry no key and hit all four shards. k/4 + (1 − k) = 0.4
   gives k = 0.8, so 20% are scatter queries. List them and fix each: add the
   key, a lookup table, or a separate system. **Matches.**

## Pictures

- **Move tables or shard rows.** One full server; then billing on server 1
  and parcels plus scans on server 2; then the same two tables on two shards,
  rows cut by sender, with a router pointing sender 12 at shard 1. Clear at
  phone width, light and dark. Nothing blank or clipped.
- **The table.** Two columns, six rows, no sideways scroll, readable in both
  themes.
- **The decision in one picture.** Two numbered questions, two side exits, and
  a "Shard that group" box with the three edge cases. Readable in both themes;
  the smallest text (the edge-case lines) is still legible. "Then ask 1 again"
  is clear.
- **Load on each shard.** Five bars; the orange part (640, no key) is the same
  length in each, the blue part shrinks. Totals are labelled. Legend readable.
  Makes the floor obvious. Readable in both themes.

## Do the short answer, table, picture and self-check agree?

Yes on the main rule and on all three edge cases. The same wording is used in
each place: scale up if a machine twice as big exists; otherwise move a table
group; shard a single group by its owner's id; a shard of its own for a
customer too big for a shared shard; a finer key for one too big for the
largest machine; add the key, a lookup table or a separate system for a
keyless query. Self-check 2 and 3 apply exactly those rows.

Small mismatches, none of which changes the instruction:

- The picture and self-check 2 say "keep a directory". The short answer and
  the table do not mention it.
- The short answer, the picture and self-check 1 say "first make every query
  name the key". The table's shard row does not, and its last row offers two
  alternatives to naming the key (finding 11).
- The picture has a "not full: do not split" exit and "then ask 1 again". The
  table has neither; it starts at "Database full".
- "Start now" and "move to the larger machine meanwhile" are in the prose and
  self-check 2 only, and sit awkwardly with "not until ... full" (finding 2).

## Where I would stop

After "The decision in one picture". By then I had the rule, the key, the two
cases and the picture, and as far as I can tell it was complete and true to
the rest of the page. What I would have missed by stopping there: that
keyless queries put a floor under the gain (Rough numbers), and what "finer
key" means, which is only shown under "How it fails".

## Layers

I followed everything down to and including "How it fails", with the slowing
points above. "Going deeper" lost me a little in the first paragraph (where
routing can live; the caveat about the vendor's customer) and at "cutover" and
"collection"; the third paragraph was clear.

## The three changes that would help most

1. Resolve "not until the database fills its machine" against "do not wait"
   and Intercom starting with two years of room. Say plainly when to start,
   and what "full" means.
2. Say what a "finer key" is where the table first uses it, and that it gives
   up keeping one customer's rows on one shard.
3. Say where the lookup table lives and why it does not become the next full
   database; and give a test for "too big for a shared shard".
