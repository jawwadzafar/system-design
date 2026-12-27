PASS

# Fact check 3: web-server (2026-12-27)

Scope: sentences changed since round 2, sources fetched again.

Claims by verdict: 1 supported, 1 supported with a wording fix. One ledger row is needed.

| Claim | Verdict | Source and passage | Fix |
|---|---|---|---|
| In some apps you write no server code; another company's server takes client requests and reads and writes your database | supported | Supabase Data REST API: used "directly from the browser", "without writing a single line of code" | none |
| The checks live there as rules about who may read or change which rows | supported with a wording fix (optional) | Supabase Row Level Security doc: "Policies decide which rows that operation applies to"; "Policies are Postgres's rule engine". The rules are database policies, not a general company setting | "rules you set up there about who may read or change which rows" |

## Ledger

Required: the Supabase API row says only "gives clients an API to a database", and that page names Row Level Security without saying what it does. Add:

`| [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) | partial read | Rules that decide which rows a client may read or change |`
