# Fact check 2: shard-a-database

**Verdict: FAIL**

Two pieces of the page's own reasoning do not hold as worded. The count of
shards under "Rough numbers" contradicts its own rule: three shards also
meet the half-full target, so "the smallest count" is three, not four. And
the page now says when to start in two incompatible ways: "Not before" in
the short answer, the table and the picture, and "the latest day" in the
paragraph under the table and in the ledger. Seven more claims are true but
drop a condition or blur who said it. Every round 1 fix was applied as
worded. All five new sourced sentences are supported by their sources.

Checked 2026-12-25 by a fresh checker. Scope: what
`changes-after-round-1.diff` changed, the ledger and the "Our own
reasoning" list. Unchanged text was not re-checked.

| Verdict | Count |
|---|---|
| supported | 33 |
| supported with a wording fix | 7 |
| not supported (own reasoning that does not hold as worded) | 2 |
| could not verify | 0 |
| own inference, holds and is labelled | 12 |
| Total | 54 |

## The diff

The diff has two parts and no more: the page, and `when-to-shard.svg`.
Applied in reverse to copies of the two current files, both parts apply
cleanly, so the diff is of this page and the current files are its "after"
side. The other two pictures are not in it.

## Fixes

Line breaks inside "Replace" follow the page's wrapping; match on the
words. Each "With" is no longer than its "Replace".

### Blocking

**B1. The count of shards.** "Rough numbers" says the count is "the
smallest count that leaves each shard at most half full", tries two and
four, and concludes four. Three is skipped. Three shards give
5,760 ÷ 3 + 640 = 1,920 + 640 = 2,560, and 2,560 ÷ 6,400 = 40%, which is
under half. By the rule as written the answer is three. Self-check 3 plans
three shards, so the page does not confine itself to doublings. Pick one:

| Option | Replace | With |
|---|---|---|
| B1a, keep four | `the smallest count that` | `the first doubling that` |
| B1b, follow the rule | `four give 2,080 ÷ 6,400 = 32.5%. So four.` | `three give 2,560 ÷ 6,400 = 40%. So three.` |

B1a keeps the chart's counts (1, 2, 4, 8, 16) and every figure already on
the page. B1b uses 2,560, a figure the page does not work out; the sum is
above.

**B2. When to start is said two ways.** The short answer says "Start the
split the day ... Not before." The table's first row says "Database not
full: Do not split". The picture says "Do not split." and its description
says "Before that day, do not split". Against these, the paragraph under
the table says Intercom "began sooner than our rule, which names the
latest day", and the ledger lists "that our day is the latest" as our
reasoning. A rule that names the latest day allows an earlier start. "Not
before" forbids one.

The page's own evidence sides with "latest". Intercom was already on the
largest servers on offer, had about two years of room, and still took
about 18 months. A team in that position that waits until the database is
full, as "Not before" tells it to, has no larger size to carry the load
and a year or more of work ahead. The table's third row covers only the
case where a larger size is left. Pick one:

Option B2a, the day is the latest (earlier is allowed):

| Where | Replace | With |
|---|---|---|
| Short answer | `Not before.` | `No later.` |
| Table, first row | `Do not split` | `No need yet` |
| Picture's alt text on the page | `If no, do not split:` | `If no, no need yet:` |
| Picture, the box at top right | `Do not split.` | `No need yet.` |
| Picture's description | `Before that day, do not split:` | `Before that day, no need yet:` |

Option B2b, exactly that day (earlier is not allowed):

| Where | Replace | With |
|---|---|---|
| Under the table | `began sooner than our rule, which names the latest day.` | `began sooner than our rule allows.` |
| Ledger, own reasoning | `that our day is the latest; and` | `and` |

B2b leaves the gap above unanswered: the page would then tell a team with
no larger size left to wait, and report a company that did not.

### Wording fixes (do not block, must be applied or answered)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| F1 | "What it costs", uniqueness | `So a tracking number can be kept unique within one sender, not across all; that consequence is ours.` | `So the parcels table can keep a tracking number unique per sender only; that consequence is ours.` | The flat "not across all" is too wide. The limit is on the table sharded by sender. The page's own lookup table, split by tracking number, carries tracking number as its key and so can refuse a repeat across all senders. Citus's example makes the narrow point itself: a rule is enforced "only per account when we distribute by account id". |
| F2 | Self-check 2, the question | `One chain makes 40% of the writes.` | `One chain makes 60% of the writes.` | The answer gives the big chain its own shard, but the page's test is "more than an equal share", the total over the number of shards, and no count is given. With two shards an equal share is 50%, and 40% does not pass. The half-full rule gives two shards here. At 60% the chain passes at any count. |
| F3 | "One shard down", defence | `a rule in Shopify's load balancer assigns` | `rules in Shopify's load balancers assign` | Shopify describes software in its load balancers that uses "a list of rules" to match each request to a pod. Not one rule, not one balancer. |
| F3 | Ledger, Shopify 2018 row | `each request assigned by a rule in the load balancer` | `each request assigned by rules in the load balancers` | Same. |
| F4 | "One shard down", defence | `A shard that is down then fails only its own requests; that step is ours.` | `Shopify says a request then needs only its own shard online.` | The step is the source's. Shopify says serving a request "only requires a single pod to be online", and that it isolated each shard so a failure could not spread to the platform. Calling it ours takes credit the source is owed. |
| F4 | Ledger, own reasoning | `The defence for a customer that outgrows its shard; "a shard that is down then fails only its own requests"; and "judge` | `The defence for a customer that outgrows its shard; and "judge` | Goes with F4. The Shopify row then gains the use "a request needing only its own shard online"; the two ledger changes together are shorter than before. |
| F5 | Ledger, own reasoning | `That the directory has one row per customer and sits in the router follows step 15.` | `One row per customer is ours; the router is one of step 15's three places.` | Step 15's map has one entry per partition, and it puts the map in three places: a router, every node, or the client. One row per customer is this page's choice. Microsoft's lookup strategy maps by shard key and names no router. |
| F6 | "What 'no downtime' means" | `The manual of MongoDB, a document database, caps blocked writes at two seconds.` | `MongoDB, a document database, caps a re-split's blocked writes at two seconds.` | Round 1's wording was applied, but the cut for length removed the condition. The two seconds is for re-splitting a collection by a new key, not for any move. A number carries its condition. |
| F7 | Ledger, Microsoft row | `a preference for many small shards over a few large` | `a preference for more, smaller shards` | The source's sentence is "Prefer many small shards over few large ones". The row follows it word for word but one, with no quotation marks. |
| F8, optional | Ledger, Spanner row | `and what that gave up` | `and what it weakened` | Goes with round 1's W13. The body now says "weakened"; the row still says "gave up". |

No other run of five or more words in the changed text matches a source.
A program compared every added line with the ten source texts opened in
this round. Apart from titles it found one run, "divided by the number of
shards", an ordinary phrase that occurs in the MongoDB page on an unrelated
point.

## The five new sourced sentences

| # | Sentence on the page | Source passage | Verdict |
|---|---|---|---|
| 1 | Intercom was already on its managed service's biggest servers | The 2020 post: "running on the very biggest servers offered by Amazon RDS". The same post gives the two years and the 18 months, and dates the start to late 2018 | supported |
| 2 | Citus does not check uniqueness between its machines | The constraints section: Citus "will not cross-reference uniqueness constraints or referential integrity between worker nodes". The note below it says primary keys and uniqueness constraints "must include the distribution column" | supported |
| 3 | Each lookup adds a round trip; the lookup row and the data row sit under different keys and are written in separate transactions | The lookup-tables post: consulting a lookup "is an extra round trip to the database"; the entry and the data "have different sharding keys", so they are updated "in separate transactions" | supported |
| 4 | A rule in Shopify's load balancer assigns each request | The 2018 post: software "in our load balancers" that uses "a list of rules" to match every request to a pod and add a header, which the application servers then use | supported with a wording fix (F3) |
| 5 | Microsoft's page prefers many small shards (ledger only) | "Prefer many small shards over few large ones", in the considerations. The page gives no way to pick a count; the ledger says so | supported; close wording (F7) |

## The new reasoning said to be ours

| Reasoning | Labelled | Holds | Agrees with steps 29 and 15 |
|---|---|---|---|
| "Full": at peak it cannot take more work and still answer in the promised time | In the list, as a restatement of step 29 | Yes | Yes. Step 29 defines capacity as the most work done "while still meeting the response time you promised". "At peak" is added here and is harmless |
| "Twice as big": twice as much of the resource that is full | In the list, as step 29's | Yes | Yes, step 29's words |
| Start the split the day the database is full and no affordable machine twice as big is on offer | In place ("The table is our rule", the caption) and in the list | Yes | Yes. Step 29: "Start the split that day", with the larger size "only to carry the load" |
| That day is the latest, not the earliest | In the list | The reasoning holds. The page contradicts it elsewhere (B2) | Step 29 does not say "not before". Its summary says to start "before the machine sizes run out" |
| The test counts doubles, so a smaller step up may be left | In the list | Yes | Yes |
| The directory holds one row per customer and lives in the router | In the list, but as following step 15 | Yes as a design | Only in part (F5) |
| A rule alone cannot place one customer specially | In place and in the list | Yes | Yes. Step 15: under hash modulo N there is "no separate map" |
| Equal-share test for a customer too big for a shared shard | In place ("Our test") and in the list | Yes as a rule of thumb. Self-check 2 does not meet it at every count (F2) | Not in either step |
| What a finer key is, and what it gives up | In the list | Yes. Slack's channel and user keys are in the talk transcript, opened again | Agrees with step 15's note on Slack |
| A lookup table is one more sharded table, split by the column searched by | In place ("Our reading") and in the list | Yes for Cash App's case. Its footnote says the two rows are "most likely" on separate servers | Agrees with step 15: a row of such a table is most likely on another shard |
| What the uniqueness rule means for tracking numbers | In place and in the list | With a condition (F1) | Not in either step |
| A count of shards from a half-full target | In place ("is ours") and in the list | No, the sum skips three (B1) | Not in either step |
| A shard that is down fails only its own requests | In place and in the list | Yes, but the source says it (F4) | Not in either step |

## Self-check 3

| Sum | Check |
|---|---|
| 9,000 − 2,700 = 6,300 | right |
| 6,300 ÷ 3 + 2,700 = 2,100 + 2,700 = 4,800 | right |
| 4,800 ÷ 9,000 = 53% | 53.3%, right |
| "each a third full" as the plan | 9,000 ÷ 3 = 3,000, a third, right |

It is our own invention and the ledger's last item says so. No company is
named or implied. Its values match no source: Cash App's illustration uses
10,000 queries a second and 70%, and its measured share is a quarter; here
the share is 2,700 ÷ 9,000 = 30% on three shards. It tests the page's own
sum from "Rough numbers", and its answer, a lookup table for a query that
cannot know the key, is the body's.

Other sums in the changed text: 2 × 64 = 128, right. 3,520 ÷ 6,400 = 55%,
right. 2,080 ÷ 6,400 = 32.5%, right. The cut sum (6,400 ÷ 1,000 = 6.4)
leaves nothing behind.

## Do the short answer, table, picture and self-checks agree?

On the main instruction the wording is the same in the summary, the short
answer, the table's third row, the picture's "yes" branch, its alt text,
its description, the caption, self-check 1 and self-check 2: start the
split the day the database is full and no affordable machine twice as big
is on offer; a larger size, if left, only carries the load.

The three edge cases use the same words in the table, the picture, the alt
text and the description: a shard of its own; a finer key for its busiest
tables; add the key, or a lookup table, or a separate system. Self-check 2
applies the first and third, self-check 3 the third. The defence under
"One customer outgrows its shard" agrees.

The order agrees: table groups first, ask again, then shard one group by
its owner's id, first making every query name the key, with a directory.

Two things do not agree: when starting earlier is allowed (B2), and
whether 40% of the writes earns a shard of its own (F2).

The picture as redrawn: question 1 now has four lines and "affordable";
the "yes" branch carries the start and the note; the boxes below moved
down by the same amount and none overlaps by its coordinates. Its text
matches the alt text line for line. It was read as markup, not rendered.

## Round 1's fixes, one by one

| Fix | Applied as worded | Where else the phrase occurred |
|---|---|---|
| N1 | Yes: "It reports no row splits for them." | Nowhere |
| N2 | Yes: "The lookup or directory-based strategy" | Body now credits Microsoft for the name |
| W1 | Yes | Ledger: "a year or more" |
| W2 | Yes | Ledger: "only splitting listed to add write capacity" |
| W3 | Yes | Nowhere |
| W4 | Yes | Nowhere |
| W5 | Yes | Ledger, with L3 |
| W6 | Yes | Nowhere |
| W7 | Yes | Ledger: "one shard and its datastores" |
| W8 | Yes | Ledger: "the seasonal low" |
| W9 | Yes, word for word | With L1, L2 |
| W10 | Yes, word for word | With L2 |
| W11 | Yes | Ledger list: "the moves we read share a shape" |
| W12 | Yes, but the condition was then cut (F6) | Ledger row unchanged, correct |
| W13 | Yes | Ledger row not changed (F8) |
| C1 | Yes | Ledger row too |
| C2 | Yes | Ledger row too |
| C3 | Yes | Nowhere |
| C4 | Yes | Ledger: "breaking an action for every shop" |
| L1 to L5 | Yes, all five | |
| Access levels | Yes: the 2018 Shopify post, the 2024 Intercom post and the Buildkite report are raised and each says the round 1 fact checker read the added part | |

## What was cut

- The failure about writing to two shards: gone, with its defence. Its
  ledger row (the Vitess page on distributed transactions) is gone, the
  forward pointer from "What it costs" is gone, and the own-reasoning item
  on keeping a transaction inside one key value is gone. Cash App's refusal
  moved to "What it costs" and its row still lists it.
- Microsoft's key properties: gone from the body and from the row.
- The restored shard: gone from the body and from the row.
- The Buildkite reading pick: gone. The row stays, rightly, because the
  failure section still uses the report.
- "Tenant": gone from the body and from every "Used for" cell. It survives
  twice in the "Access" column, where it names the parts of the Citus pages
  that were read. That is the source's section name and is correct.
- "The two customer rows of the table", "described under 'How it fails'",
  "as Slack found under 'How it fails'", the "four-shard" scenario: all
  replaced. No pointer on the page leads to something that is gone.
- No ledger row lists a use that is gone.

One note for the writer, not a fact finding: Slack is now first named under
"Too big for the largest machine", with no gloss; "the workplace chat
service" comes only under "How it fails".

## Claims in the changed text

Sources: SQ1, SQ2 the Square posts; GH GitHub; IC1 Intercom 2020; T the
talk transcript; SH1 Shopify 2018; C2d, C3d the Citus pages on cluster
management and on distributed objects; MG MongoDB; MS Microsoft; S29, S15
this handbook's published steps 29 and 15.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Start the split the day the database is full and no affordable machine twice as big is on offer | Summary, short answer, caption | own inference, labelled | S29 "Start the split that day" | |
| 2 | "Not before", against "the latest day" | Short answer, table, picture; paragraph under the table; ledger | **not supported**: the two cannot both stand | The page itself; IC1 | B2 |
| 3 | "Full" defined | Short answer | own inference, labelled | S29's "capacity" | |
| 4 | "Twice as big" defined | Under the heading | supported | S29 | |
| 5 | The accounts took a year or more | Short answer | supported | Round 1's W1 | |
| 6 | Step 15: key names one machine; a hash rule or a map | Before you read | supported | S15 | |
| 7 | Step 29: scale up while a machine twice as big is on offer | Before you read | supported | S29; the link resolves | |
| 8 | Vitess lists only splitting to add write capacity | In plain words | supported | Round 1's W2 | |
| 9 | A shard is step 15's partition | In plain words | supported | S15: "partitioning, also called sharding" | |
| 10 | GitHub removed crossing queries and transactions, found by automated checks, then moved groups; no row splits reported; hosts half as loaded | Cheaper moves | supported | GH: two linters; a domain with no violations is ready to move; "the average load on each host halved" | |
| 11 | The table, eight rows | The table | own inference, labelled | Row 1 is part of B2 | |
| 12 | The test counts doubles, so a smaller step up may be left | Under the table | own inference, labelled | Follows from the test | |
| 13 | Intercom began sooner than the rule's day | Under the table | own inference, holds | IC1: not full, two years of room | |
| 14 | Intercom: on the biggest servers, about two years, began at once, about 18 months | Under the table | supported | IC1 | |
| 15 | Citus: name the customer, a company or an account; the filter test | The key | supported | Round 1's W3, C3 | |
| 16 | Step 15 gave two ways: a rule alone or a looked-up map | A directory | supported | S15: modulo has "no separate map"; fixed slots have one | |
| 17 | The map: one row per customer, in the router | A directory; ledger | wording fix | S15: three places, one entry per partition | F5 |
| 18 | Microsoft names the lookup or directory strategy | A directory | supported | MS: "also called the directory-based strategy" | |
| 19 | A rule alone cannot place one customer specially | A directory | own inference, labelled | | |
| 20 | Citus: a few huge customers among many small; a function gives one its own shard | A directory | supported | C2d: "a few very large tenants, and many smaller ones"; the isolating function | |
| 21 | Equal-share test | A directory | own inference, labelled | | |
| 22 | What a finer key is and gives up | A directory | own inference, labelled | | |
| 23 | Slack used channels and users | A directory | supported | T: tables sharded by user id and by channel id | |
| 24 | Scatter query; two fixes; the lookup table is not the directory; AWS | Every query | supported; the separation is ours and labelled | SQ2 | |
| 25 | The picture, its alt text, description and caption | One picture | supported: they agree with the table | Compared line by line | B2 |
| 26 | Cash App's unit; full promise inside; no transactions across shards for money | Costs | supported | SQ2 entity group; SQ1 "fully ACID" | |
| 27 | Citus rejects a key without the shard key column and does not check uniqueness between machines | Costs | supported | C3d | |
| 28 | Microsoft: counting columns can hand out the same value | Costs | supported | MS note on autoincrement | |
| 29 | A tracking number unique within one sender, not across all | Costs | wording fix | C3d example comment; the page's own lookup table | F1 |
| 30 | A lookup adds a round trip; different keys; separate transactions | Costs | supported | SQ2 | |
| 31 | A lookup table is one more sharded table | Costs | own inference, labelled | SQ2 footnote | |
| 32 | Microsoft: schema changes, backups, monitoring | Costs | supported | MS | |
| 33 | The shortened sums | Rough numbers | supported | Redone | |
| 34 | "It wrote in 2018" | Rough numbers | supported | Round 1's W4 | |
| 35 | The smallest count at most half full is four | Rough numbers | **not supported**: three gives 40% | Redone | B1 |
| 36 | Cash App about a year; Slack three years to 99% on Vitess | Rough numbers | supported | Round 1's W5 | |
| 37 | Slack: a burst lands on one machine; a user depends on many servers | How it fails | supported | T: "each user is dependent on many more of the backend servers" | |
| 38 | Defence: a directory, own shard over an equal share, finer key only past the largest machine | How it fails | own inference, labelled | | |
| 39 | Shopify: loops; one shard down broke the action for every shop | How it fails | supported | SH1 opening | |
| 40 | A rule in Shopify's load balancer assigns each request before application code runs; nothing reaches across | How it fails | wording fix | SH1 request lifecycle | F3 |
| 41 | A down shard fails only its own requests; "that step is ours" | How it fails | wording fix | SH1: a request "only requires a single pod to be online" | F4 |
| 42 | What replaced the loops, we did not read | How it fails | supported | SH1 does not say | |
| 43 | Buildkite paragraph, shortened; seasonal lull | How it fails | supported | Words removed only, plus round 1's W8. The report was not opened again | |
| 44 | Build it or adopt it, as reworded | Going deeper | supported | Round 1's W9, W10 applied word for word; IC1 opened again | |
| 45 | The moves share a shape; Vitess a few seconds; Cash App under a second | Going deeper | supported | Round 1's W11, C2 | |
| 46 | MongoDB caps blocked writes at two seconds | Going deeper | wording fix | MG: the cap is set when a collection is re-split by a new key | F6 |
| 47 | Spanner: weakened transactions and whole-data queries | Going deeper | supported | Round 1's W13 | |
| 48 | Self-check 1 | Check yourself | own inference, labelled | Restates 1 | |
| 49 | Self-check 2 | Check yourself | wording fix | The page's own equal-share test | F2 |
| 50 | Self-check 3 | Check yourself | own inference, labelled | Sums redone | |
| 51 | Reading picks, three left | Read next | supported | | |
| 52 | Ledger "Used for" cells match the page after the cuts | Sources | supported | All 20 rows compared | F3, F8 |
| 53 | Microsoft prefers many small shards and gives no way to pick a count | Sources | wording fix | MS considerations | F7 |
| 54 | The "Our own reasoning" list covers every new piece of reasoning | Sources | supported | Each item above found in it | F4, F5 |

## Ledger findings

- 20 rows. Access levels are as round 1 left them, with the three raises it
  offered. No row claims more than was read. No talk is implied to have
  been watched.
- The new uses rest on parts the rows say were read: the Intercom post is
  at full text; Microsoft's preference sits in the considerations, inside
  the stated span; the Citus sentence on uniqueness between machines opens
  the constraints part, directly above the note the row names.
- Nothing on the page rests on a source at `abstract only`, `secondary
  summary`, `model memory` or `could not access`. The refused accounts are
  still not named or used.
- Rows that need a change: Shopify 2018 (F3, F4), Microsoft (F7), Spanner
  (F8, optional). List items that need a change: B2 if option B2b is
  taken, F4, F5.
- No level is raised in this round. Passages were opened, not whole works.

## Link findings

The one new link, to step 29's page, resolves and carries the title the
page gives it. The other three internal links and the three image paths
exist. Ten source links were requested again and answered 200 with the
named work: both Square posts, GitHub, Intercom 2020, the 2018 Shopify
post, the three pages used from Citus and Microsoft, MongoDB and the talk
transcript. The GitHub address is still served by another host of the same
owner, whose robots file has no rule. The other ten source links were
checked in round 1 today and their text on the page is unchanged or only
shortened.

Robots files read before any page: nine hosts and the one redirect target.
None refuses AI clients for the whole site and none says no to AI
training. One names AI clients and disallows only reference and tool
folders; the blog folder used here is not among them. One disallows a few
documentation subfolders for everyone; the page used is not in them. No
source recorded as refused was opened.

## What could not be checked

- Pictures and charts inside the sources. Only text was read.
- The talk's video. Only the official transcript was read.
- The redrawn picture as rendered. Its markup was read and its text and
  coordinates checked.
- Sources whose text on the page did not change were not opened again:
  both later Intercom posts, the Slack post, the 2021 Shopify post, the
  Buildkite report, the Vitess pages, the first Citus page, the AWS guide
  and the Spanner paper.
- The refused accounts, by rule.
