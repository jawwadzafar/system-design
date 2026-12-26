**Verdict: FAIL**

# Fact check 1: multi-tenancy

Page as modified 2026-12-26 16:26 (md5 `dda34383e2c53ad6a475ccd1a132263a`).
All cited pages were fetched again with curl's default client after a robots
check. No code was run: the checker's shell is limited to downloading and
extracting text (a local image listing was made before deciding this, and
nothing was started).

Counts over 62 claims: supported 34, supported with a wording fix 9, not
supported 2, could not verify 2, own inference (holds) 15.

## Fixes that matter most

1. **Record the tests (#60, #61).** `research/multi-tenancy/` has no script,
   output, version or mention of any PostgreSQL run, yet the page says "ran as
   shown", "in our test" and "Tested by us on 16.15". Save the script and
   output in the research notes, or cut the claims that lack a record.
2. **Picture against table (#21).** A tenant whose rules demand separation is
   sent to "own database", but the table and text say rules can require
   separate servers, network or country. Change the box and the alt text.
3. **"That run takes longer than 2 minutes" (#33)** is false for many schema
   changes. Say it may take longer.
4. **Complete "Our own reasoning"** (ledger finding 2).
5. **Disclose that Citus belongs to Microsoft** (ledger finding 3).

## Claims

S = supported, W = wording fix, NS = not supported, CNV = could not verify,
Own = project's inference that holds.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A tenant is one customer of a shared system | Short answer | S | Microsoft tenancy models, "Define a tenant" (B2B case; a customer can also be several tenants) | none |
| 2 | Pool by default, database enforces, limit each tenant; move on law, contract or failed limits | Short answer, summary | Own | Matches AWS noisy-neighbour and regulation reasons; listed as the picture's questions | none |
| 3 | With few large customers, separate all from the start | Short answer, picture | Own | Microsoft says with few customers you might consider single-tenant; "large" is ours. Covered by the picture line in the list | Optional: "consider separating" |
| 4 | Heavy customer can be capped then isolated; rate limiting; sharding | Before you read | S | Linked pages exist and say so (hot-keys, "limit, then isolate") | none |
| 5 | Pool shares servers and tables with a tenant id | In plain words | S | AWS pool model; Microsoft, tenant identifier in the database | none |
| 6 | Silo has its own resources; sign-up and operations usually shared | In plain words | S | AWS: a SaaS silo still relies on shared identity, onboarding and operations | none |
| 7 | Amazon calls the mix a bridge; chosen part by part | In plain words | S | AWS SaaS Lens, bridge model, per microservice | none |
| 8 | Picture 1, its alt text and caption | In plain words | S | SVG matches the alt text and the definitions | none |
| 9 | Pooling costs less, is simpler, one release reaches all | In plain words | S | Citus introduction (three efficiencies); Microsoft, fully multitenant | none (see ledger 3) |
| 10 | In a pool you must build the separation, on every path | In plain words | S | Microsoft: separation rests on application code and tenant id | none |
| 11 | Isolation is a scale; web and queues shared, databases separate; differs by customer class | Choose for each part | S | Microsoft, "Tenant isolation" and "Vertically partitioned deployments" | none |
| 12 | Few customers or strict requirements favour dedicated; very many favour sharing | Choose for each part | S | Microsoft, "Decide which model to use" | none |
| 13 | "Few" has no number | Choose for each part | S | None given in the article | none |
| 14 | Table "Choose it when": pool default; own database for one tenant's rules or load; stamp for servers and network | Table | Own | Reasonable, but not in the "Our own reasoning" list | Add to the list |
| 15 | A stamp is a full copy of the system | Table | S | Microsoft: dedicated deployments, also called stamps | none |
| 16 | Table "Main price" column | Table | Own | Consistent with Microsoft's risks of each model | Add to the list with #14 |
| 17 | "Rules" means law, regulator, contract; each separation is a different bill | Under picture | Own | Holds | Add to the list with #14 |
| 18 | Few large customers: a silo each | Picture 2 | Own | As #3 | none |
| 19 | Still hurting others despite limits: own resources | Picture 2 | Own | Microsoft noisy neighbour: quotas, then stronger isolation | none |
| 20 | Otherwise pool, tenant id on every row, limits | Picture 2 | Own | Holds | none |
| 21 | Rules demand separation: give it its own database | Picture 2, alt text | NS | Contradicts the page's table ("own stamp" when servers and network must be separate) and text (a separate country). A second database in the same place need not satisfy such a rule | "Separate what the rules name: database or whole stamp" |
| 22 | One forgotten filter shows another courier's parcels | Database checks too | Own | Holds | none |
| 23 | RLS policy decides which rows a query may see or write | Same | S | PostgreSQL "Row Security Policies", opening | none |
| 24 | Enabled with no matching policy: no rows | Same | S | Default deny. Owner, superuser and `BYPASSRLS` are excepted, covered later | none |
| 25 | "This setup ran as shown on PostgreSQL 16" | Same | W | SQL is consistent with the docs. No research record; `staff-review-1.md` (another reviewer) reports running it on 16.15 | Record the writer's run |
| 26 | `set_config(..., true)` lasts for the transaction | After second block | S | PostgreSQL 16 functions-admin, `set_config` | none |
| 27 | A session-wide setting stayed on for the next transaction | Same | S | Follows from the same entry; staff review saw it | none |
| 28 | After a local setting ends the value reads as empty; `nullif` avoids an error | Same | W | Not in the pages cited; staff review saw it. It holds only if no session-wide value was set, which would return instead | Add "if nothing set it for the session" |
| 29 | Identity from sign-in; ordinary non-owner role | Same | Own | Holds; owner bypass is documented | "Ordinary" should say not superuser and no `BYPASSRLS` (the bypass list does) |
| 30 | Rules for cache, jobs, files, search, logs, admin tools | Carry the tenant id | Own | Cache check also matches OpenAI's fix. Listed | none |
| 31 | Pool costs: every path can leak, shared fate, single-tenant work picks rows from every table | What it costs | S | Microsoft, shared-model risks; Atlassian, pieces extracted by hand from shared stores. "Slow migration, full disk" are examples of ours | none |
| 32 | Silo costs: idle capacity, repeated upgrades, drift, routing; mix costs both; automate early | What it costs | W | Microsoft: low cost efficiency, slow updates, tenant mapping. "Money for idle machines. Small tenants pay" blurs who pays. Drift is not in the sources and not listed | "You pay for capacity small tenants rarely use"; list drift as ours |
| 33 | The single pooled run takes longer than 2 minutes because the table is larger | Rough numbers | NS | PostgreSQL 16 `ALTER TABLE`: some changes, such as adding a column with a non-volatile default, rewrite nothing whatever the table size; others grow with the table | "may take longer" |
| 34 | 300 x 2 = 600 min = 10 h; ten at once 1 h | Rough numbers | S | Redone | none |
| 35 | 500 total; 495 + 600 = 1,095; limit 100 gives 595, refuses 500, 405 unused | Rough numbers | S | Redone | none |
| 36 | Amazon's fairness article accepts rejecting work the service had room for | Rough numbers | S | "Load shedding plus fairness". It also describes letting a tenant burst into spare capacity | Optional: mention bursting |
| 37 | 100 x 100 = 10,000, ten times capacity; no promise of the limit to all at once | Rough numbers | S | Redone | none |
| 38 | Inputs are made up | Rough numbers | S | Labelled | none |
| 39 | No trustworthy measured cost comparison found | What it costs | S | Research notes record "not found" | none |
| 40 | `BYPASSRLS`, superuser, owner without `FORCE` read across tenants; documented | Skips the policy | S | Row Security Policies | none |
| 41 | A view owned by a superuser or non-`FORCE` owner does too; `security_invoker` fixes it | Skips the policy | W | PostgreSQL 16 `CREATE VIEW`: the view owner's policies apply unless `security_invoker`. A `BYPASSRLS` owner also qualifies. The documentation covers this, so it is not only our test | Add `BYPASSRLS`; say documented. See also staff review E2 (materialised views, definer functions) |
| 42 | The application role can set another tenant's id; RLS does not stop a taken-over application | Skips the policy | S | Follows from the policy and `set_config` | none |
| 43 | Test as production connects; check roles and policies automatically | Skips the policy | Own | Microsoft also advises testing isolation | none |
| 44 | OpenAI, March 2023: Redis client bug, cancelled requests, another request's data; others' chat titles | Shared cache | S | OpenAI post: redis-py asyncio cluster client; exposed after a server change raised cancellations | none |
| 45 | Payment details of 1.2% of Plus subscribers active in a nine-hour window may have been visible | Shared cache | S | Same post; wording of the condition matches | none |
| 46 | Defence: check cached data belongs to the asker | Shared cache | S | Same post, actions taken | none |
| 47 | April 2022: script deleted 883 sites, 775 customers; single restore only; up to 14 days | Restored alone | S | Atlassian review, summary, cause and restoration | none |
| 48 | Heading "One tenant cannot be restored alone" | Restored alone | W | The incident shows the opposite: Atlassian could restore one site and could not restore many together | "Restoring tenants is slow without rehearsal" or similar |
| 49 | Rehearse one then many; side copy, rows and files back; never rewind the shared database | Restored alone | Own | Consistent with backup-and-recovery and Atlassian; not in the list | Add to the list |
| 50 | Noisy neighbour definition; averages can hide one failing client; count per tenant; limit expensive work; retries amplify | Noisy neighbour | S | Microsoft noisy neighbour; Chandramouli abstract; Jindal transcript (tagged metrics, retries) | none |
| 51 | Unique and foreign key checks ignore row security; existence leak | Going deeper | S | Row Security Policies, referential integrity paragraph | none |
| 52 | Make uniqueness and foreign keys include the tenant id | Going deeper | Own | Holds; listed | none |
| 53 | Subject role: `pg_dump` errors; with `--enable-row-security` and no tenant it succeeds with no rows; with a tenant, that tenant's rows | Going deeper | W | PostgreSQL 16 `pg_dump` supports the error and the flag; the empty success follows from the policy. "Dumped no rows" is true of the protected table only; unprotected tables are dumped | "no rows from the protected table". Record the run (#61) |
| 54 | Tenant move steps | Going deeper | Own | Holds; list of things to carry is labelled. Writes and jobs are paused and never said to resume | Add "resume" |
| 55 | Chandramouli, Google, 2026: isolating removes shared spare capacity and recovery coordination | Going deeper | W | Abstract says shared capacity and recovery coordination, drawn from Google's indexing systems; "spare" is added | Drop "spare"; name the setting |
| 56 | Shuffle sharding limits how many tenants a bad one takes down | Going deeper | W | Builders' Library: holds when clients retry around the shared worker | Add "if clients retry" |
| 57 | Wiz, 2021: notebook flaws in Cosmos DB let its researchers get other customers' primary keys, full read and write | Going deeper | S | Wiz post. Finder's account, not Microsoft's; the page says Wiz reported it and that it is a security company. Wiz also says Microsoft disabled the feature within 48 hours | Optional: add that it was disabled |
| 58 | Self-check answers 1 to 3 | Check yourself | W | 1 and 2 follow the page. 3 omits materialised views, definer functions and a table never enabled (staff review E2, not rerun here) | Widen answer 3 |
| 59 | Watch-next: titles, authors, lengths, transcript part read | Read or watch | S | InfoQ: 40:15, Jindal, QCon New York 2023; Microsoft and PostgreSQL pages exist. Reading times are labelled estimates | none |
| 60 | Tested by us: empty string, session setting, policy code | Sources | CNV | No research record. Corroborated only by `staff-review-1.md`, a separate run | Save script and output |
| 61 | Tested by us on 16.15: view and `security_invoker`, another tenant's id, the two `pg_dump` results | Sources | CNV | No research record; the staff review does not set out all of these. Behaviour agrees with the docs (#41, #42, #53) | Save script and output, or cite the docs instead |
| 62 | "We watched no video" | Sources | S | Research log: nothing watched | none |

## Ledger findings

1. **Tests unrecorded.** See #60 and #61. This alone fails the honesty check.
2. **"Our own reasoning" is incomplete.** Missing: the comparison table's "when"
   and "price" columns; what "rules" means and the four kinds of separation;
   copies drifting; the restore defence (side copy, never rewind); testing as
   production connects and checking policies automatically; connecting as a
   non-owner role. "The three questions in the second picture" is accurate.
3. **Vendor ties.** The Citus documentation footer says Citus Data is a
   Microsoft company. Citus sells the pooled multi-tenant design it praises,
   and Microsoft also supplies two other sources and the service in the Wiz
   incident. Say so in the Citus row. AWS, Amazon and Microsoft are cloud
   sellers writing about their own platforms; a short note would help. Wiz is
   described as a security company, and its row says Microsoft did not write it.
4. **Access levels** match what was opened or are lower. Jindal: this checker
   also read several full transcript paragraphs (strategies, retries, metrics,
   slowing a tenant); `partial read` stays. AWS `full text read` is right.
5. **First-party incidents.** Atlassian and OpenAI are the operators' own
   accounts. ChaosDB is the finder's, disclosed.
6. **Sources used but not listed:** PostgreSQL `CREATE VIEW`, `pg_dump` and
   `set_config` pages support #26, #41 and #53. Listing them would replace some
   reliance on unrecorded tests.

## Link findings

All 13 ledger links and the three watch-next links returned 200 and show what
the page says. The linked pages within the site exist. Robots files of the ten
hosts allow the paths fetched.

## Not checked

- Nothing was executed, so no SQL or `pg_dump` behaviour was confirmed by
  running it.
- The talk slides and video for Chandramouli were not opened.
- Copied text: none seen in the passages compared.
