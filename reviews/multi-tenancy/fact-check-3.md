**Verdict: PASS**

# Fact check 3: multi-tenancy

Page md5 `1c59167f3ee55eb6a521e2134ed9ee7b`. Narrow scope: the five passages
named by the fixes in `fact-check-2.md`. There is no earlier copy of the page to
compare against, so other edits would not be detected.

Counts over 5 claims: supported 5, supported with a wording fix 0, not
supported 0, could not verify 0, own inference 0.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 29 | Fairness article used for "Shared resources; refusing with spare capacity" | Sources | supported | Article, fetched again: the shared-database account; "the service might have had plenty of capacity to serve those requests" | none |
| 14 | "tables without row security are not filtered" | Dumps can lie quietly | supported | PostgreSQL 16 Row Security Policies (a table with row security on and no policy is default-deny, so the old wording is correctly gone); `code-run-1.md` for the dump | none |
| 8 | Materialised view filled with its owner's rights, serving stored rows; definer function reads with owner's rights | A query skips the policy | supported | PostgreSQL REL_16 `matview.c`, refresh switches to the owner's user id; PostgreSQL 16 Materialized Views, "the data is returned directly from the materialized view" | none |
| 6 | With no tenant set, the forced owner's update or delete changes no rows and reports no error | Database checks too | supported | Row Security Policies, default deny and `FORCE`; `code-run-1.md`, `UPDATE 0` | none |
| 28 | "Our own reasoning" now lists the backfill advice and not granting `TRUNCATE` | Sources | supported | Matches the body text | none |

## Ledger findings

The one fault from round 2 (#29) is fixed.

## Link findings

The fairness article link returned 200. Other links were not rechecked.

## Not checked

- No code was run; tested behaviour rests on `code-run-1.md` as checked in round 2.
- Passages outside the five above.
