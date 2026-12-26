---
title: "How do you keep tenants apart?"
slug: multi-tenancy
type: decision
stage: strategies
learned:
  - "Choose pooled, siloed or mixed for each part of a system, and say what moves a tenant."
  - "Set up PostgreSQL row security for reused connections, and name what gets past it."
  - "Plan how to restore or move one tenant without rewinding or stopping the others."
summary: "Pool tenants by default, make the database enforce the separation, limit each tenant, and separate one when its rules demand it or it still hurts others despite limits."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/multi-tenancy/fact-check-3.md
comprehension: pass       # round 1, 2026-12-26, reviews/multi-tenancy/comprehension-1.md
last_reviewed: 2026-12-26
---

# How do you keep tenants apart?

## The short answer

**Share by default, separate by exception.** A **tenant** is one customer of a
system that serves many. Start with all tenants on the same servers and
tables, label every row with its owner, have the database enforce that label,
and limit what each tenant can use.

When a tenant's rules demand separation, separate what they name: its database
or a whole copy of the system. When it still hurts others despite limits, move
it to its own resources. With only a few large customers, consider separating
them all from the start.

## Before you read

- One heavy customer can be
  [capped and then isolated](hot-keys.md).
- [Rate limiting](rate-limiting.md) refuses a caller's excess requests.
- [Sharding](shard-a-database.md) spreads rows over several database servers.

## In plain words

An office block can give every company its own floor, or seat them all in one
open hall. The hall is cheaper to run. It also means a noisy company disturbs
the rest, and a document left on a desk can be read by a stranger.

Software has the same choice. Suppose your parcel tracker is now sold to many
courier companies. Each courier is a tenant, and none may ever see another's
parcels.

In a **pool**, tenants share resources: the same servers, the same tables,
with a **tenant id** column saying who owns each row. In a **silo**, a tenant
has resources of its own, although sign-up and operations are usually still
shared. A mix of the two, which Amazon calls a **bridge**, chooses part by
part: shared web servers, say, with a separate database for one courier.

![Pool: one application and one database hold tenants A, B and C. Silo: each tenant has its own application and database. Mixed: one application, a database for tenant A alone, and one shared by B and C.](../assets/multi-tenancy/pool-silo-mixed.svg)

*The same three customers, divided three ways.*

Pooling costs less, is simpler to operate, and lets one release reach
everyone. What you give up is separation for free. In a pool, something you
build has to keep tenants apart, on every path the data takes.

## When to choose what

### Choose for each part, not once for the system

Microsoft's guidance treats isolation as a scale. Your web servers and queues
can be shared while databases are separate, and you can draw the line
differently for different classes of customer. It also says few customers or
strict requirements favour dedicated copies, and very many customers favour
sharing. "Few" has no number; count what you would have to run.

| Choice | Choose it when | Main price |
|---|---|---|
| **Pool** | Default. Many tenants, most of them small | You enforce separation yourself |
| **Own database** | Rules name the database, or its database load still hurts others | One more thing to patch, back up and watch |
| **Own stamp** (a full copy of the system) | Rules name servers, network or country, or load outside its database still hurts others | A whole deployment to run and update |

![Only a few large customers: consider a silo for each. Otherwise, if a tenant's rules demand separation, separate what they name: database or whole stamp. If it still hurts others despite limits, move it to its own resources. All other tenants are pooled, with a tenant id on every row and a limit per tenant.](../assets/multi-tenancy/where-a-tenant-goes.svg)

"Rules" here means a law, a regulator or a signed contract. Ask what they
actually require: a separate database and a separate country are different
bills.

### In a pool, the database checks too

Your code should filter every query by tenant. One forgotten filter then shows
a courier someone else's parcels, so add a second check underneath.

PostgreSQL has **row-level security**: a rule on a table, called a policy,
decides which rows a query may see or write. With it switched on and no
matching policy, you get no rows. The one below covers both reading and
writing. This setup ran as shown on PostgreSQL 16.15:

```sql
ALTER TABLE parcels
  ENABLE ROW LEVEL SECURITY;
ALTER TABLE parcels
  FORCE ROW LEVEL SECURITY;

CREATE POLICY one_tenant ON parcels
  USING (tenant_id = nullif(
    current_setting('app.tenant', true),
    '')::bigint);
```

Each request then names its tenant inside its transaction:

```sql
BEGIN;
SELECT set_config('app.tenant', '1', true);
SELECT * FROM parcels;  -- tenant 1 only
COMMIT;
```

The last `true` makes the setting end with the transaction. This matters
because connections are reused between requests. A session is the life of one
connection, and in our test a setting made for the whole session stayed on for
the next transaction. Never set `app.tenant` for the session: that value
returns after each transaction.

After a transaction-only setting ends, with nothing set for the session, the
value reads back as an empty string. `nullif` turns that into "no tenant, no
rows" instead of an error.

Take the tenant id from the signed-in identity, never from a field the caller
can edit. Connect as an ordinary role: not a superuser, not the table owner,
and without `BYPASSRLS`.

`FORCE` binds an ordinary owner too. A data fix or backfill run by that owner
with no tenant set is filtered too. An update or delete run by that owner then
changes no rows and reports no error. Run it as a role that
bypasses row security, or tenant by tenant, and check the row count.

The policy filters every query by `tenant_id`, so start the indexes on large
tables with that column.

### Carry the tenant id everywhere else

The policy guards one database. Everything else needs its own rule.

| Path | Rule |
|---|---|
| Cache | Tenant id in every key; check the owner of what comes back |
| Background job | Tenant id in the message; set it per job |
| Files and search | Tenant id in the path or filter, added by the server |
| Logs | Tag with tenant id; leave customer data out |
| Admin tools and exports | Name one tenant, and record who ran them |

## What it costs

A pool costs you:

- **Care on every new path.** Each new table, cache or report can leak, so test
  that tenant 1 cannot read tenant 2's data through it.
- **Shared fate.** A bad release, a slow migration or a full disk reaches
  everyone at once.
- **Harder single-tenant work.** Restoring or moving one courier means picking
  its rows out of every table.

A silo costs you:

- **Money for idle machines.** You pay for capacity small tenants rarely use.
- **Repetition.** Every upgrade and [schema change](schema-changes.md) runs once
  per copy, and copies drift when one run fails.
- **Routing.** Something must send each request to the right copy, and a wrong
  entry there hands a tenant another's database.

A mix costs you both sets of habits. Automate creating, upgrading and removing
a tenant before the second silo, not after the twentieth.

We found no trustworthy measured comparison of what pooled and siloed systems
cost, so price both with your own numbers.

## Rough numbers

These inputs are made up to show the arithmetic.

**Repeated work.** Suppose you have 300 tenants in silos and a schema change
takes 2 minutes per database. One at a time that is 300 × 2 = 600 minutes, or
10 hours. Ten at once, it is 1 hour, if nothing fails. A pool runs it once,
though on a far larger table, so that run may take longer than 2 minutes.

**Limits in a pool.** Suppose a database serves 1,000 queries a second, and
100 tenants average 5 each: 500 in total. One tenant starts sending 600. The
total is now 495 from the others plus 600, which is 1,095, and more than the
database can serve.

A limit of 100 a second per tenant brings the total to 595. It also refuses
500 of that tenant's queries while 405 a second of capacity sit unused.
Amazon's article on fairness accepts this: a limit can reject work the service
had room for.

The same limits add up to 100 × 100 = 10,000 a second, ten times what the
database serves. A limit stops one tenant taking everything. It does not
promise every tenant its limit at once.

## How it fails

### A query skips the policy

Each of these can read rows across tenants (PostgreSQL documents the role,
owner and view cases; we tested all on version 16.15):

- a role marked `BYPASSRLS`;
- a superuser;
- the table's owner, unless `FORCE` is on;
- a view whose owner is a superuser, has `BYPASSRLS` or, without `FORCE`, owns
  the table (create views with `security_invoker`);
- a materialised view, filled with its owner's rights and serving those stored
  rows, or a `SECURITY DEFINER` function, which reads with its owner's rights;
- a table where row security was never switched on;
- a second policy written like the one above: both are *permissive*, and a row
  that passes either one gets through;
- the application role after setting `app.tenant` to another id.

The last one matters: an attacker who can run their own SQL can pick any
tenant. Row security catches forgotten filters, not a taken-over application.

*Spot it:* a test that connects exactly as production does and tries to read
another tenant. *Defence:* check role attributes, policies, views and definer functions
automatically. Do not grant the application `TRUNCATE`, which ignores row
security.

### A shared cache or connection answers the wrong person

OpenAI reported that in March 2023 a bug in a Redis client library let
cancelled requests leave a shared connection returning another request's data.
Some ChatGPT users saw others' chat titles. Payment details of 1.2% of Plus
subscribers active in a nine-hour window may have been visible.

*Defence:* check that what comes back from a cache belongs to whoever asked.

### Restoring many tenants can be slow

In April 2022, Atlassian reported, a script deleted 883 sites belonging to 775
customers. It could restore single sites, but had no way to restore a large
batch together, and some outages lasted up to 14 days.

*Defence:* rehearse restoring one tenant, then many. In a pool, never rewind
the shared database. For one tenant's rows:

1. Restore the backup into a [side copy](backup-and-recovery.md), a separate
   database.
2. Export the tenant from it with `pg_dump`, as the application role, naming
   each protected table with `-t` (tables without row security are not
   filtered).

```bash
PGOPTIONS='-c app.tenant=1' pg_dump -U app \
  --enable-row-security --inserts \
  --data-only -t parcels side > tenant1.sql
```

3. Delete the `setval` lines. They put shared sequences back to the old value.
4. Load the file into the live database, here called `live`.

```bash
PGOPTIONS='-c app.tenant=1' psql -U app \
  -v ON_ERROR_STOP=1 -1 -d live \
  -f tenant1.sql
```

`PGOPTIONS` sets the tenant for that one command's connection, which no request
reuses. Keep `--inserts`: as a role subject to the policy, loading with `COPY`
fails. We tested loading rows that had been deleted. Decide separately what to
do with rows that still exist or changed since the backup, and restore the
tenant's files too.

### A noisy neighbour hides in the average

A **noisy neighbour** is a tenant whose use slows the others. Overall graphs
can look fine while one customer is failing.

*Spot it:* requests, errors, latency and work queued, counted per tenant.
*Defence:* per-tenant limits, also on background jobs and expensive reports,
then [isolation](hot-keys.md). Watch retries, which can amplify a heavy
tenant's load.

## Going deeper

**Uniqueness leaks.** PostgreSQL's unique and foreign key checks ignore row
security. A unique parcel number across all tenants lets one courier learn
that a number exists by trying to insert it. Make it unique on
`(tenant_id, number)`, and include the tenant id in foreign keys, so a row
cannot point at another tenant's row.

**Dumps can lie quietly.** As a role subject to the policy, `pg_dump` stopped
with an error in our test. With `--enable-row-security` and no tenant set, it
reported success and dumped no rows from the protected table. Check that backups contain what you
expect. With a tenant set, the same flag exported one tenant's rows from the
protected table; tables without row security are not filtered.

**Moving a tenant.** It has the shape of a [shard move](shard-a-database.md).
Copy its rows while it keeps working, apply the changes made since (a shard
move reads them from the database's log), pause its
writes and jobs, copy the last changes, compare, switch the routing, resume, and keep
the old rows until you are sure. List its files, cache entries, search index
and queued jobs too. Move one small tenant first, while you can still change
the procedure.

**Isolation removes slack.** Athreya Chandramouli of Google argues, in the
abstract of a 2026 talk drawing on Google's indexing systems, that isolating
clients also removes shared capacity. A silo can protect a tenant
from neighbours and still leave it with less room of its own to absorb a spike.

**Between pool and silo.** Shuffle sharding, met under
[redundancy](redundancy.md), gives each tenant a few servers chosen from the
fleet, so few others share exactly the same set. That limits how many tenants
one bad tenant can take down, if clients retry around the failed server.

**Your provider is multi-tenant too.** In 2021 Wiz, a security company,
reported that flaws in a notebook feature of Microsoft's Azure Cosmos DB let
its researchers obtain other customers' primary keys (the keys to an account,
not a table's primary key), with full read and write access.

## Check yourself

<details>
<summary>1. What is the default, and what moves a tenant out of it?</summary>

Pool it, with the database enforcing the tenant id and a limit per tenant.
When its rules demand separation, separate what they name: database or whole
stamp. When it still hurts others despite limits, move it to its own
resources. With only a few large customers, consider a silo for each.

</details>

<details>
<summary>2. You add a nightly job that emails each courier its late parcels. What must it do?</summary>

Carry one tenant id per job, set it inside that job's transaction, run as the
ordinary application role, and be limited so one large courier cannot occupy
every worker.

</details>

<details>
<summary>3. Row security is on, yet a report shows every tenant's parcels. Why might that be?</summary>

It probably reads as a role the policy does not apply to: a superuser, a
`BYPASSRLS` role or the owner without `FORCE`. Or it goes through a view,
materialised view or definer function owned by such a role, or reads a table
where row security was never switched on. A second permissive policy would
also do it.

</details>

## Read or watch next

- **Microsoft, "Tenancy models for a multitenant solution"** (about 15
  minutes). The choice, surveyed.
  [Read](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models)
- **PostgreSQL, "Row Security Policies"** (about 20 minutes). Read before
  relying on it.
  [Read](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- **Meenakshi Jindal, "Survival Strategies for the Noisy Neighbor Apocalypse"**
  (40-minute talk; we read part of the transcript).
  [Watch](https://www.infoq.com/presentations/noisy-neighbor/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no video.

| Source | Access | Used for |
|---|---|---|
| AWS, SaaS Lens, [Silo, Pool, and Bridge Models](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html) | full text read | The three names; shared operations in a silo; choosing per service |
| Microsoft, [Tenancy models for a multitenant solution](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models) | partial read: tenants and deployments, isolation spectrum, single-tenant benefits and risks | Isolation as a scale; stamps; cost and update time of dedicated copies; few or many customers |
| Microsoft, [Noisy Neighbor antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor) | partial read: problem, fixes, detection | Tracking use per tenant; quotas; limits on expensive operations |
| PostgreSQL, [Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | partial read: default deny, bypass, integrity checks, backups | Default deny; who bypasses; key checks; backups that omit rows |
| PostgreSQL 16, [CREATE VIEW](https://www.postgresql.org/docs/16/sql-createview.html) | partial read, by our fact checker: `security_invoker` | Whose policies a view applies |
| Amazon Builders' Library, [Fairness in multi-tenant systems](https://builder.aws.com/content/3Eupj3d2bo4fEvlzYbICMZNhQ3B/fairness-in-multi-tenant-systems) | partial read: introduction, fairness, quotas | Shared resources; refusing with spare capacity |
| Amazon Builders' Library, [Workload isolation using shuffle-sharding](https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding) | partial read: sharding, shuffle sharding, Route 53 | Shuffle sharding limiting who is hurt |
| Citus, [Multi-tenant Applications](https://docs.citusdata.com/en/stable/use_cases/multi_tenant.html) | partial read: introduction | Sharing gives lower cost and simpler operation; Citus is a Microsoft company that sells this design |
| Meenakshi Jindal (Netflix), [Survival Strategies for the Noisy Neighbor Apocalypse](https://www.infoq.com/presentations/noisy-neighbor/), QCon New York 2023 | partial read: opening part of each transcript paragraph | Metrics tagged by tenant; retries |
| Athreya Chandramouli (Google), [The Isolation Paradox](https://www.usenix.org/conference/srecon26emea/presentation/chandramouli), SREcon26 EMEA | abstract only | Averages hiding one client; what isolation removes |
| Atlassian, [April 2022 review](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage) | partial read: summary, cause, restoration, learnings | The 2022 incident |
| OpenAI, [March 20 ChatGPT outage](https://openai.com/index/march-20-chatgpt-outage/), 2023 | partial read: what was exposed, the bug, fixes | The 2023 incident; checking cached data |
| Wiz, [ChaosDB](https://www.wiz.io/blog/chaosdb-how-we-hacked-thousands-of-azure-customers-databases), 2021 | partial read: impact and attack outline; by the finders, not Microsoft | The Cosmos DB flaw |

AWS, Amazon and Microsoft sell cloud services and write here about their own
platforms.

**Tested by us** on PostgreSQL 16.15: the policy and request code; the
empty-string and session-setting behaviour; the owner's empty backfill;
superuser, owner, view, materialised view, definer function and unprotected
table reads; the second policy; `TRUNCATE`; setting another tenant's id; the
`pg_dump` results; loading a dump back; and a dump's `setval` lines rewinding
the sequence until deleted. The PostgreSQL manual may describe
some of these in pages we did not read.

**Our own reasoning, not taken from a source:**

- The three questions in the second picture, and their order.
- The comparison table, what "rules" covers, and the kinds of separation.
- The rules for jobs, files, search, logs and admin tools, the tenant id in
  cache keys, and taking it from the signed-in identity.
- The routing risk in a silo, copies drifting apart, and automating a tenant's
  life early.
- Restoring through a side copy without rewinding, testing as production
  connects, automatic checks, and connecting as a non-owner role.
- Starting indexes with the tenant id, and never setting it for the session.
- That a silo may have less room to absorb a spike.
- The advice to run backfills as a bypass role or tenant by tenant and check the
  row count, and not to grant the application `TRUNCATE`.
- All the arithmetic in "Rough numbers".
- Including the tenant id in unique and foreign keys.
- The list of things to carry when moving a tenant.
