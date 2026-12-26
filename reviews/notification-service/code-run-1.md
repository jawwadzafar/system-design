Code run 1: a notification service

PostgreSQL 16 (postgres:16) in a throwaway container, removed with `docker rm -fv`.
Table `sends` partitioned by `request_day`, 30 daily partitions, 2.9 million
sent rows and 5,000 waiting, primary key (request_day, id), partial indexes on
waiting rows (channel, lane, due_at) and on `claimed_at` of `sending` rows.
`opt_outs` held 500,000 rows. Both SQL blocks were taken from the final page.

| Statement | Result |
|---|---|
| Claim, matching request_day and id, 100 rows | 2.5 ms; index scans; one partition updated per row |
| Old claim, matching id only | 245 ms; sequential scans of the partitions |
| Clean-up (sweep), nothing stale | 0.6 ms; `claimed_at` index in every partition |

Behaviour, all as the page says:

- Version upsert per (team, key): 2 saved, late 1 rejected, another team's 9 separate.
- Claim: plain row `sending`, opted out `suppressed`, past expiry `expired`,
  older version `superseded`, newest and other team's `sending`.
- A row put back to `waiting` after a newer version was saved: `superseded`.
- Sweep: code with 1 attempt `waiting`, code with 3 `unknown`, other kind
  `unknown`, fresh claim left `sending`.

Not rerun: the step 3 throughput test (scripts now in
`research/notification-service/throughput-test.sql`). Page arithmetic was not
simulated.
