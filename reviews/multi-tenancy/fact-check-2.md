**Verdict: FAIL** (one ledger row; a one-line fix)

# Fact check 2: multi-tenancy

Page md5 `809ca44d7eb3453e6dc16c88b4d0e063`. Scope: round 1's `not supported`,
`could not verify` and wording fixes, plus claims added or changed since.
Sources were fetched again with curl. Tests were checked against
`code-run-1.md` (not rerun).

Counts over 29 claims: supported 19, supported with a wording fix 4, not
supported 1, could not verify 0, own inference (holds) 5.

## Fix that blocks the pass

**Ledger, Amazon fairness row (#29).** It says the article was used for "Shared
resources and one change for all". The article supports shared resources. The
fetched text says nothing about one change or release reaching all tenants. The
research note "What it is" cites it (M5) for that too, and is wrong. Change the
cell to "Shared resources; refusing with spare capacity". The body's "one
release reaches all" stands on the Citus introduction.

## Wording fixes (do not block)

- **#14, "tables without a policy are not filtered"** (Dumps can lie quietly).
  A table with row security on and no policy returns no rows. Say "tables
  without row security".
- **#8, materialised view** (A query skips the policy). It serves stored rows,
  read with the owner's rights when it was filled or refreshed. It leaks only if
  that owner is not held by the policy (the run's forced owner got 0 rows).
  "Can" keeps the bullet true; "filled with its owner's rights" is exact.
- **#6, "changes no rows and reports no error"**: true of update and delete, as
  tested. An insert errors. Say "An update or delete run by that owner".
- **#28, "Our own reasoning"**: add the advice on backfills (bypass role or
  tenant by tenant, check the row count) and on not granting `TRUNCATE`.

## Claims

S = supported, W = wording fix, NS = not supported, Own = inference that holds.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Separate what the rules name: database or whole stamp (was R1 #21) | Short answer, picture, alt, self-check 1 | Own | SVG, alt text, table and text now agree; listed as ours | Optional: the text also names tables and keys, which the box does not |
| 2 | A single pooled run "may take longer" (R1 #33) | Rough numbers | S | Matches the R1 finding from `ALTER TABLE` | none |
| 3 | Policy and request code "ran as shown on 16.15" (R1 #25, #60) | Database checks too | S | code-run-1, run 1: same SQL, 16.15 | none |
| 4 | Session setting persists; local one reads empty "if nothing had set it"; session value returns (R1 #27, #28) | Same | S | Run 1: `empty_string` t; "the session value is back" | none |
| 5 | Ordinary role: not superuser, not owner, no `BYPASSRLS` (R1 #29) | Same | Own | Row Security Policies, bypass paragraph | none |
| 6 | `FORCE` binds the owner; a backfill with no tenant changes nothing silently; bypass role or per tenant | Same | W | Row Security Policies; run 1: `UPDATE 0`, bypass `UPDATE 3` | See #6 above |
| 7 | Start large-table indexes with `tenant_id`; never set it for the session | Same | Own | Holds; listed | Optional: "in request code", since the dump test sets it for a session |
| 8 | Materialised view and `SECURITY DEFINER` function read with owner's rights | Skips the policy | W | PostgreSQL 16 `CREATE FUNCTION`, `SECURITY DEFINER`; run 1: 3 rows from each when superuser-owned | See #8 above |
| 9 | Views: superuser, `BYPASSRLS` or unforced owner; `security_invoker` (R1 #41) | Skips the policy | S | PostgreSQL 16 `CREATE VIEW`, Notes; run 1 | none |
| 10 | Table never enabled; second permissive policy combined with OR | Skips the policy | S | Row Security Policies ("combined using either OR"); run 1: 3 rows each | none |
| 11 | "PostgreSQL documents the role, owner and view cases; we tested all" | Skips the policy | S | Both pages; run 1 covers each bullet | none |
| 12 | Check roles, policies, views, definer functions; do not grant `TRUNCATE`, which ignores row security | Skips the policy | S | Row Security Policies ("TRUNCATE and REFERENCES, are not subject to row security"); run 1 | none |
| 13 | "Restoring many tenants can be slow"; single sites yes, large batch no (R1 #48) | Heading, Atlassian | S | Atlassian review: "What we have not (yet) automated is restoring a large subset of customers"; 883, 775, 14 days | none |
| 14 | With a tenant set the flag exports that tenant; "tables without a policy are not filtered" | Going deeper | W | PostgreSQL 16 `pg_dump`; run 1 | See #14 above |
| 15 | Empty dump reports success, no rows from the protected table (R1 #53) | Going deeper | S | Run 1: exit 0, `new_table` dumped, `parcels` empty | none |
| 16 | As a subject role, loading with `COPY` fails; export with `--inserts` | Restore defence | S | PostgreSQL 16 `COPY` and `pg_dump`; run 1 error and `INSERT` load | Optional: load with the tenant set |
| 17 | Or load with a role that bypasses row security | Restore defence | S | Not run. PostgreSQL REL_16 source: `rls.c` returns not-enabled for `BYPASSRLS`; `copy.c` raises the error only when enabled | none |
| 18 | Data-only dump's `setval` lines set sequences back; delete before loading | Restore defence | S | `pg_dump` `-a` dumps sequence values; `setval` docs; run 2: duplicate key, then clean load | none |
| 19 | Move ends by resuming (R1 #54) | Going deeper | Own | Holds | none |
| 20 | Chandramouli: isolating removes shared capacity and recovery coordination, Google indexing (R1 #55) | Going deeper | S | USENIX abstract | none |
| 21 | Shuffle sharding, "if clients retry" (R1 #56) | Going deeper | S | Builders' Library: "fault tolerant ... with retries" | none |
| 22 | You pay for capacity small tenants rarely use; copies drift (R1 #32) | What it costs | Own | Drift now listed as ours | none |
| 23 | Self-check answers 2 and 3 (R1 #58) | Check yourself | S | Follow the body and run 1 | none |
| 24 | Ledger: `CREATE VIEW`, partial read, `security_invoker` | Sources | S | Page opened and passage found again | none |
| 25 | Ledger: Citus is a Microsoft company that sells this design | Sources | S | Citus footer "Citus Data, a Microsoft Company"; page offers the managed service | none |
| 26 | AWS, Amazon and Microsoft sell cloud services, write about their own platforms | Sources | S | The cited pages | none |
| 27 | "Tested by us" list (R1 #61) | Sources | S | Each item is in code-run-1, run 1 or 2 | none |
| 28 | "Our own reasoning" list is complete | Sources | W | Round 1's missing items are added | See #28 above |
| 29 | Ledger: fairness article used for "one change for all" | Sources | NS | Article, "The case for multitenancy" and the rest of the fetched text: not there | See blocking fix |

## Ledger findings

Tests are now recorded, Citus's owner is disclosed and `CREATE VIEW` is listed.
The one fault is #29. `COPY`, `pg_dump` and sequence-function pages are not
listed; the page's claims about them rest on the recorded runs, and it says so.

## Link findings

The ledger and watch-next links returned 200. The six linked pages in the site
exist and are published.

## Not checked

- No code was run by this checker.
- The pictures were checked from SVG text and coordinates, not rendered.
- Round 1 claims that passed and have not changed were not rechecked, apart
  from the ledger row in #29.
