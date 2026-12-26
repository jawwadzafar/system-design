**Verdict: PASS**

Round 1, step 60. Restatement and self-check match, and nothing from the top through "How it fails" stopped me. Several passages there made me re-read or guess.

## Short answer, restated

Put all customers on shared servers and tables, mark each row with its owner, have the database enforce that, and cap what each one can use. Give a customer its own database or full copy only when a law or contract requires it or it still hurts others despite the cap; with just a few big customers, maybe separate them all from the start.

## Confusions

| # | Section | Words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Choose for each part (table) | "or it still hurts others elsewhere" | Elsewhere than what? I guessed "through something other than the database". | slowing |
| 2 | Choose for each part | "separate tables, a separate database, a separate key or a separate country are different bills" | The table and chart offer only database or stamp. I don't know what I would do for "separate tables" or "a separate key", or which key is meant. | slowing |
| 3 | Database checks too (policy) | "decides which rows a query may see or write" | The policy has only `USING`. I could not tell from the page whether it also stops tenant 1 inserting a row labelled tenant 2, or whether I need something more for writes. | slowing |
| 4 | Paragraph after the two SQL blocks | "read back as an empty string if nothing had set it for the session"; "that value returns after each transaction" | Three behaviours (session setting stays, transaction setting reads as empty, session value comes back) are packed into one paragraph. "Session" is never tied to "connection". I read it three times. The instruction "never set it for the session" was clear. | slowing |
| 5 | Same section | "`FORCE` binds an ordinary owner too. ... is filtered too. An update or delete run by that owner then..." | Two "too"s and "that owner" twice. "Ordinary" owner as opposed to which? I worked out it means not superuser or bypass. | minor |
| 6 | Database checks too | "start the indexes on large tables with that column" | Followed it as "first column of a composite index", but "start the indexes" first read as "begin building indexes". | minor |
| 7 | Rough numbers, limits | "A limit of 100 a second per tenant" | No hint of how to pick the number, given that the limits add to ten times capacity. | minor |
| 8 | How it fails, bypass list | "a second permissive policy" | "Permissive" is not explained. Is there another kind? Was mine permissive? "Combined with OR" let me guess the danger. | slowing |
| 9 | Same list | "create views with `security_invoker`" | What it does is not said on the page. I guessed "run with the caller's rights". | minor |
| 10 | Restoring | "restore a side copy, take that tenant's rows and files, and write them back" | How do I take one tenant's rows? The method (a dump with a tenant set) appears only in "Going deeper". "Write them back" does not say what happens to rows that still exist or changed since the backup. | slowing |
| 11 | Restoring | "loading with `COPY` fails, so export with `--inserts`"; "A data-only dump also carries `setval` lines" | No tool is named. `pg_dump` first appears in "Going deeper". The step from "take rows" to flags, dumps and sequences is abrupt, and I could not turn it into a procedure without guessing. | slowing |
| 12 | Restoring | "side copy" | Carried by a link to another page and not listed in "Before you read". I guessed "restore the backup into a separate database". | minor |
| 13 | Restoring | "It could restore single sites" | "It" means Atlassian, but reads at first as the script. | minor |
| 14 | Going deeper, moving | "apply the changes made since" | How are changes captured? The linked shard move may say; this page does not. Moving a tenant is also one of the three "What you can do now" promises, yet it sits only in the optional layer. | slowing |
| 15 | Going deeper, slack | "shared coordination during recovery" | Lost. I don't know what is coordinated. The next sentence, about room for a spike, was clear. | slowing |
| 16 | Going deeper, between pool and silo | "Shuffle sharding ... if clients retry around the failed server" | Lost. Not explained here and not in "Before you read". | slowing |
| 17 | Going deeper, provider | "obtain other customers' primary keys" | I first read this as database primary keys and could not see why that gives write access. It seems to mean account access keys. | slowing |

## Terms used before or without explanation

- isolate / isolation (in "Before you read" and throughout; clear enough)
- stamp (in the short answer as "a whole copy"; named and defined in the table, fine)
- session (for a database setting)
- key, as in "a separate key"
- permissive policy
- `security_invoker`
- side copy
- `--inserts`, data-only dump, `setval` (tool not named at that point)
- noisy neighbour ("noisy company" early; defined only in "How it fails", fine)
- shuffle sharding
- shared coordination
- primary keys (Cosmos DB sense)

## Check yourself

1. Mine: pool by default with tenant id and limits; leave when rules demand it (database or stamp) or it still hurts others despite limits; few large customers may each get a silo. **Matched.**
2. Mine: carry the tenant id in each job's message, set it inside the transaction, one tenant per job, ordinary role, and limit per tenant so a big courier does not hog workers. **Matched.** I did wonder how the job gets the list of couriers when a query with no tenant set returns nothing (presumably from a table without the policy).
3. Mine: superuser, bypass role, owner without `FORCE`, such a view, materialised view or definer function, a table never switched on, or a second policy. **Matched.**

## Pictures

- **Pool, silo, mixed:** the same three customers as fully shared, fully copied, and one application with A's database apart. Easy to read at phone width in light and dark.
- **Where a tenant goes:** a chain of three yes/no questions ending in "Pool it". Readable in light and dark. The first question is about the whole customer base and the next two about one tenant; the change is easy to miss. "Consider a silo for each" does not say where to go if I consider it and decline.
- **Tables:** both fit the width. The three-column one is narrow but readable.

I looked at screenshots 01 to 10 in light and 02 to 04 in dark.

## Where I would stop

At the end of "How it fails". By then I had the choice, the policy setup, the other paths, the costs and the failures, and it felt complete for choosing and protecting a pool. Restoring one tenant felt like a list of traps more than a procedure, and moving one had not been covered yet.

## Layers

I could follow everything down to and including "How it fails". "Going deeper" lost me at "shared coordination during recovery" and at shuffle sharding. Uniqueness leaks and dumps were clear.

## Three changes that would help most

1. In "Restoring", give the one-tenant restore as ordered steps with the tool named: how to get only that tenant's rows out of the side copy, how to load them, and what happens to rows that still exist.
2. In the policy section, say whether the policy also controls inserts and updates, and untangle the session and transaction paragraph.
3. Make the choice table and "rules" paragraph agree: explain "elsewhere", and say what to do for "separate tables" and "a separate key" or drop them.
