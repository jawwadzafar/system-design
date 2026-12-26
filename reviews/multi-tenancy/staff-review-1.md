**Verdict: FAIL**

# Staff review 1: multi-tenancy

Ran on a throwaway `postgres:16` container (16.15): the printed SQL, a
non-superuser table owner, an `app` role on a reused connection, views,
materialised views, a `SECURITY DEFINER` function and `pg_dump`.

The printed policy does what the page says. The reused connection returned
tenant 1 only, then an empty setting and no rows. An insert for another tenant
was refused. The sums in "Rough numbers" are correct.

## Errors

### E1. `FORCE` silently empties the owner's migrations and backfills

Scenario: follow the page. `app` does not own the tables, so a separate owner
role runs migrations, and `FORCE` is on. A backfill
`UPDATE parcels SET status='x'` run as that owner, with no tenant set, returns
`UPDATE 0` and no error (tested). The migration is recorded as done and no row
changed. A materialised view the owner creates is likewise empty (tested).
This is common where the migration role is not a superuser, as on managed
databases. The page warns about this for dumps only, and there for a different
role setup.

Smallest fix, after the code: "`FORCE` binds the owner too. A data fix or
backfill run by the owner with no tenant set changes no rows and reports no
error. Run it as a role that bypasses row security, or tenant by tenant, and
check the row count." (A `BYPASSRLS` role also needs ordinary grants, and the
application must never use it.)

### E2. The bypass list misses the usual way a report leaks

Scenario: a team builds a reporting materialised view, refreshed by a
superuser, and grants `SELECT` on it to `app`. All tenants' rows come back
(tested: 3 of 3). A `SECURITY DEFINER` function owned by a superuser does the
same (tested: 3 of 3). So does a view owned by a `BYPASSRLS` role (tested),
which the view bullet leaves out. `security_invoker` does not apply to the
first two, and "check role attributes and policies on every table" finds
neither. Self-check 3 asks exactly this question and its answer misses them.

Smallest fix:
- View bullet: "a view whose owner is a superuser, has `BYPASSRLS`, or,
  without `FORCE`, owns the table".
- Add a bullet: "a materialised view or `SECURITY DEFINER` function, which
  reads with its refresher's or owner's rights".
- Add to self-check 3: "or a materialised view or definer function, or a table
  where row security was never switched on". A new table with no
  `ENABLE` returned every row to `app` (tested).
- Extend "Tested by us" to match.

### E3. The picture contradicts the table and the text on "rules"

Scenario: a contract requires separate servers and network, or a law requires
another country. The picture says "Do this tenant's rules demand separation?
Give it its own database". A reader following it creates a second database in
the same place and is in breach. The table sends the first case to "Own
stamp", and the text says a separate country is a different bill. The short
answer also allows either a database or a copy.

Smallest fix: change that box to "Separate what the rules name: database or
whole stamp". Update the alt text to match.

## Gaps

1. **Loading one tenant back.** The `--enable-row-security` export uses `COPY`.
   Loading it as the subject role fails: `COPY FROM not supported with row-level
   security` (tested). This bites during a restore. Add "use `--inserts` if you
   load it back through row security", or load with a bypass role. A data-only
   load also needs sequence rights.
2. **Index.** The policy adds a `tenant_id` filter to every query. Say that
   large tables need an index that starts with `tenant_id`, or one tenant's
   query scans everyone's rows.
3. **Session-level setting.** `set_config(..., true)` does not clear a
   session-wide value set by other code. After `COMMIT` the session value
   returns, and a query outside a transaction read tenant 2's row (tested).
   "Never set `app.tenant` for the session" would close it.

## Notes

- "That run takes longer than 2 minutes" is not true of every schema change:
  some only change the catalogue. "May take longer" is enough.
- "Moving a tenant" pauses writes and jobs and never says to resume them.
- A second permissive policy on the same table widens access, since permissive
  policies are OR-ed.
- `TRUNCATE` is not subject to row security (PostgreSQL's Row Security Policies
  page), so do not grant it to the application role.
- The table gives "load" as a reason for "Own database". A tenant that hurts
  others through shared application servers is not helped by that. The
  picture's "own resources" is the better wording.
