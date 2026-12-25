# Fact check 3: shard-a-database

**Verdict: PASS**

No claim in the changed text is unsupported, both blocking findings of
round 2 are closed, and the three source links opened in this round
resolve. Three wording fixes must still be applied. All three sit in the
Shopify sentence and its ledger row: one is a ledger cell that the round 2
edit left scrambled, one is a verb and an attribution that the plural
"rules" broke, and one is "shard" where the source says more.

Checked 2026-12-25 by a fresh checker. Scope: only what
`changes-after-round-2.diff` changed. Unchanged text was not re-checked.

| Verdict | Count |
|---|---|
| supported | 5 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference, holds and is labelled | 8 |
| Total | 16 |

## The diff

Two parts and no more: the page, and `when-to-shard.svg`. The other two
pictures are not in it. Every added line of the diff is present in the
current page and picture.

## Fixes

Each "With" is no longer than its "Replace". Line breaks follow the page's
wrapping; match on the words.

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| W1 | Ledger, Shopify 2018 row, "Used for" | `each request assigned by rules in the load balancers; a request needing only its own shard online to one shard and its datastores before application code runs` | `each request assigned by rules in the load balancers to one shard and its datastores before application code runs; a request needing only those online` | The new use was put in the middle of the old one. As it stands the cell reads "online to one shard and its datastores before application code runs", which says nothing. The same words in the right order. |
| W2 | "One shard down", defence | `before application code runs, and lets nothing reach across. Shopify says a request` | `before application code runs. Shopify lets nothing reach across, and says a request` | Two faults from one edit. "Rules ... assign ... and lets" no longer agrees. And the rules do not do the forbidding: Shopify writes that it does not allow any action to reach across, as a property of the whole design, in a different paragraph from the load balancer's rules. |
| W3 | "One shard down", defence | `needs only its own shard online.` | `needs only those online.` | Shopify's sentence is that serving a request "only requires a single pod to be online". Its unit is the shard together with its other isolated datastores, which the page's sentence before already calls "one shard and its datastores". "Its own shard" names less than the source requires. "Those" points back to that phrase. W1 carries the same change into the ledger. |

After W2 and W3 the defence reads: rules in Shopify's load balancers assign
each request to one shard and its datastores before application code runs.
Shopify lets nothing reach across, and says a request then needs only those
online.

Optional, outside this round's scope because the text did not change:

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| O1 | "Our own reasoning", the half-full item | `prefers many small shards to a few large` | `prefers more, smaller shards` | Round 2's F7 reworded the ledger row because it followed the source's sentence, "Prefer many small shards over few large ones", too closely. This list item follows it just as closely and was left. |

## Round 2's fixes, one by one

| Fix | Applied as worded | Note |
|---|---|---|
| B1a | Yes: "the first doubling that" | Closed. See below |
| B2a, short answer | Yes: "No later." | |
| B2a, table | Yes: "No need yet" | |
| B2a, alt text | Yes: "If no, no need yet:" | |
| B2a, picture box | Yes: "No need yet." | Twelve characters where thirteen stood; the box is unchanged |
| B2a, description | Yes: "Before that day, no need yet:" | |
| F1 | Yes, word for word | |
| F2 | Yes: 60% | See below |
| F3, body | Yes | The verb after it now disagrees (W2) |
| F3, ledger | Yes | |
| F4, body | Yes, word for word | W3 |
| F4, list | Yes: the quoted phrase is gone from the list | |
| F4, the added use | Added, but in the wrong place in the cell | W1 |
| F5 | Yes, word for word | Step 15's heading names the three places: a router, every node, the client |
| F6 | Yes, word for word | |
| F7 | Yes | The list item still has the close wording (O1) |
| F8 | Yes | The row now matches the body's "weakened" |

## B1a: the count of shards

| Shards | Sum | Share of 6,400 |
|---|---|---|
| Two | 5,760 ÷ 2 + 640 = 2,880 + 640 = 3,520 | 55%, over half |
| Four | 5,760 ÷ 4 + 640 = 1,440 + 640 = 2,080 | 32.5%, under half |
| Three, not a doubling | 5,760 ÷ 3 + 640 = 2,560 | 40% |

"The first doubling" that is at most half full is four. The rule and the
conclusion now agree. The worked example uses four; the chart's bars are
one, two, four, eight and sixteen, all doublings; the paragraph tries two,
then four. Three is no longer a counter-example, because the rule no longer
claims the smallest count.

Self-check 3 plans three shards for a different site. It does not apply the
count rule or say three is the right count: it asks what is wrong with a
plan, and the answer is the load sum (6,300 ÷ 3 + 2,700 = 4,800;
4,800 ÷ 9,000 = 53.3%). No contradiction remains. The page nowhere says a
count must be a doubling for other reasons; "is ours" and the list item
"the half-full way to pick a number of shards" label the rule.

## B2a: when to start

| Place | What it says now | Agrees |
|---|---|---|
| Summary in the front matter | Start the split the day the test is met | Yes |
| Short answer | Start that day. "No later." | Yes |
| Section heading | "Start the day the test is met" | Yes |
| Table, row 1 | Not full: "No need yet" | Yes |
| Table, row 3 | Start the split that day; a larger size only carries the load | Yes |
| Paragraph under the table | "Why not later"; the rule "names the latest day"; Intercom began sooner | Yes |
| Picture, "no" branch | "No need yet. If it is full, scale up." | Yes |
| Picture, "yes" branch | Start the split that day | Yes |
| Alt text | Same words as the picture, line for line | Yes |
| Description in the picture | "Before that day, no need yet" | Yes |
| Caption | The rule, said to be ours, with no source stating it | Yes |
| Self-check 1 | Start the split the day the test is met | Yes |
| Self-check 2 | "Start the split today"; the 96 only carries the load | Yes |
| Self-check 3 | Does not speak of when | |
| "Our own reasoning" | "that our day is the latest" | Yes |

Nothing on the page now forbids an earlier start, and nothing permits a
later one. "No need yet" and "names the latest day" say the same thing from
two sides, and the Intercom account, which began before the database was
full, no longer contradicts the rule.

Against step 29 as published: it says to "start the split that day" when
the database fills and no machine twice as big is on offer, to move to a
larger size if one is left "only to carry the load", and in its summary to
start "before the machine sizes run out". Its second self-check does the
same. Step 29 has no "not before". "No later" agrees with all of it.

## F2: self-check 2

| Test from the page | Applied | Holds |
|---|---|---|
| The start rule | Full on 64 cores; 2 × 64 = 128; the largest on offer is 96, so no machine twice as big | Yes: start today; the 96 only carries the load |
| One table group | Shard it, by the owner's id, with a directory | Yes: chain id |
| Equal share | An equal share is 50% at two shards and less at any higher count. 60% is more at every count | Yes: a shard of its own |
| Too big for the largest machine | 60% of a full 64-core machine is 0.6 × 64 = 38.4 cores' worth, under 64 and under 96 | Not met, so no finer key. The answer rightly gives none |
| Query with no shard key | Patients have a phone number and no chain id | Yes: a lookup table from phone number |

The answer follows from the page's own tests. Round 2's objection is
closed: no count of shards makes 60% an equal share or less.

One limit, for the writer, not a fault in the answer. The half-full way to
pick a count cannot be met for this chain on machines like the full one:
its own shard would be 60% full whatever the count. The self-check does not
ask for a count and the answer gives none, so nothing on the page is
contradicted. On the 96 it would be 38.4 ÷ 96 = 40% full.

## The changed sentences against the sources

Three sources were opened again and the passages found.

| Fix | Sentence on the page | Source passage | Verdict |
|---|---|---|---|
| F3 | Rules in Shopify's load balancers assign each request to one shard and its datastores before application code runs | The 2018 post, request lifecycle: a piece of software "in our load balancers" that, "using a list of rules", matches every request to a pod and adds a header, which the application servers then use to connect | supported |
| F3 | "and lets nothing reach across" | The same post, earlier: "we don't allow any actions to reach across pods". Said of the design, not of the rules | wording fix (W2) |
| F4 | Shopify says a request then needs only its own shard online | The same post: every unit of work is assigned to one pod, so serving a request "only requires a single pod to be online". A pod is a set of shops on "a fully isolated set of datastores" | wording fix (W3) |
| F6 | MongoDB caps a re-split's blocked writes at two seconds | The manual page on resharding a collection. Before you begin: the application must tolerate "a period of two seconds where the affected collection blocks writes". In the procedure, after the resharding command: MongoDB sets the maximum time to block writes to two seconds | supported. The cap applies to resharding, which is the page's "re-split", and the sentence now says so |
| F7 | Ledger: "a preference for more, smaller shards, cited only under our own reasoning" | Microsoft's considerations: "Prefer many small shards over few large ones", with reasons and no way to pick a count | supported; no longer follows the source's wording |

F1, F5 and F8 rest on nothing outside the page and the published steps.
F1: the lookup table the page itself describes is keyed by tracking number,
so limiting the claim to the parcels table is right. F5: step 15 lists
three places for the map, and one row per customer is not in it.

## Ledger and reasoning list

- **Shopify 2018 row.** The access level is unchanged and right. The "Used
  for" cell is scrambled (W1). Every use in it is on the page.
- **Microsoft row.** The reworded use matches the list item it points to.
- **Spanner row.** Now matches the body. The paper was not opened again;
  the body's sentence was checked in round 1 and did not change.
- **MongoDB row.** It says the procedure was not read. In this round the
  fact checker read the sentence in the procedure that sets the two
  seconds, directly after the resharding command. The use rested already on
  "before you begin", which the row lists, so no change is needed; the row
  may add that sentence with the round 3 fact checker named.
- **"Our own reasoning" list.** The item on the directory now says what is
  ours and what is step 15's. The item on the defence no longer claims the
  Shopify step. "That our day is the latest" stays and now agrees with the
  body. No item lists a use absent from the page, and no changed sentence
  of reasoning is missing from the list: the tracking-number consequence,
  the half-full count, the latest day and the clinic scenario each have an
  item.
- Nothing in the changed text rests on a source at `abstract only`,
  `secondary summary`, `model memory` or `could not access`. No talk is
  implied to have been watched.

## Close wording

A program compared every added line of the diff with the three source
texts opened in this round, looking for runs of four or more words. It
found only the title of the Shopify post and a web address. By eye: "reach
across" is two words shared with Shopify's sentence and is ordinary;
"needs only its own shard online" does not follow "only requires a single
pod to be online"; "blocked writes at two seconds" does not follow the
manual. No marked quotation was added. O1 above is the one close run left,
in unchanged text.

## Link findings

The three source links behind the changed sentences answered 200 and serve
the named works: the 2018 Shopify post, the MongoDB manual page and the
Microsoft pattern page. The internal link to step 29 resolves and step 15's
page exists. Other links are unchanged and were not requested.

Robots files were read before any page. The Shopify engineering host has
one block for all clients, disallowing an error page and one query
parameter. The Microsoft host has one block for all clients, disallowing
parts of its questions-and-answers area and some tool folders; the
architecture folder is not among them. The MongoDB host names several
search and SEO crawlers, no AI client, and for everyone disallows a few
documentation subfolders and file types; the manual page is not among them.
None says no to AI training. No source recorded as refused was opened.

## What could not be checked

- The picture as rendered. Its markup was read; the changed label is
  shorter than the one it replaced and the box is unchanged.
- Pictures inside the sources. Only text was read.
- Sources whose sentences did not change in this round, the Spanner paper
  among them.
- Unchanged text of the page, by the scope of the round.
- The refused accounts, by rule.
