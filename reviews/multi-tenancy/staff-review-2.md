**Verdict: FAIL**

# Staff review 2: multi-tenancy

Read the revised page, the picture's text and `code-run-1.md`. Ran one more
test on a throwaway `postgres:16` container. I could not render the SVG here.

## The errors from review 1

- **E1, `FORCE` and empty backfills: fixed.** The paragraph after the code says
  it and gives both ways out. The code run shows `UPDATE 0` and `UPDATE 3`.
- **E2, bypass list: fixed.** The view bullet, the new bullets, self-check 3
  and "Tested by us" now cover what was missing, and the code run reproduces
  each.
- **E3, picture against table: fixed.** The box, the alt text, the table, the
  short answer and self-check 1 agree.

## New error

### E4. Loading one tenant back rewinds the shared sequence

A data-only `pg_dump` includes `setval` for the table's sequence, with the
value at the time of the dump. The `code-run-1.md` output shows the line.

Scenario: follow "Restoring many tenants can be slow". Restore a side copy,
export tenant 1 with `--inserts`, load it into the live database. The load
also sets `parcels_id_seq` back to the backup's value. Tested: the next
ordinary insert, for tenant 2, failed with `duplicate key value violates
unique constraint "parcels_pkey"`. Every tenant's inserts fail until the
sequence passes the highest id again, in the database the page says never to
rewind.

The sentence "A data-only load may also need rights on sequences" makes this
worse: those rights are what let the `setval` run. It came from my gap 1 in
review 1, which was wrong to stop there.

Smallest fix: replace that sentence with "A data-only dump also carries
`setval` lines that put shared sequences back to the old value: delete them
before loading." Add this to "Tested by us" only after it is in a code run
(dump the side copy, add rows to the live table, load, insert).

## Other changed text

The session-setting sentences, the role requirements, the index advice,
`TRUNCATE`, "may take longer", "resume" and the comparison table are right.
The gaps and notes from review 1 are closed.

## Note

A materialised view stores rows, and readers of it get no row security. One
refreshed by a bound owner with `app.tenant` set would show that tenant's rows
to everyone. "When the policy does not bind that owner" is therefore slightly
narrow. Dropping that clause is enough.
