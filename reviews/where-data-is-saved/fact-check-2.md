PASS

# Fact check 2: where-data-is-saved

Sources in the ledger fetched and read again on 2026-12-26. Scope: round 1 fixes and new or changed text, its picture labels and its skip check.

Verdicts: supported: 7, supported with a wording fix: 0, not supported: 0, could not verify: 0, own inference: 0 (7).

## Round 1 fixes

- "Most common kind" keeps tables (7): resolved.
- SQLite file wording (9) and "low or medium traffic" (10): resolved.
- SQLite ledger row (17): resolved.

## Claims

| # | Claim | Verdict | Source or reason | Fix |
|---|---|---|---|---|
| 1 | The most common kind of database keeps data in tables | supported | Zero to Prod, databases: "Most business data lives in relational databases" |  |
| 2 | SQLite: one file, read and written through it, handles the listed troubles | supported | sqlite.org: "single disk file"; "Writers queue up" |  |
| 3 | Its makers say it works well for most websites with low or medium traffic | supported | sqlite.org: "most low to medium traffic websites" |  |
| 4 | Used correctly: no overwriting, saved orders survive restart, fast finding | supported | Zero to Prod, databases: durability, concurrency, querying |  |
| 5 | Private window starts with nothing saved; checking the order from the normal window | supported | MDN localStorage: private session data is separate and cleared on close |  |
| 6 | Picture 5 labels, alt and caption | supported | Rendered; match the text |  |
| 7 | Skip check 5: memory, or a file on a host that throws files away | supported | Zero to Prod; Heroku Dynos |  |

## Ledger and links

All three source links return 200. Step 12 link target exists with the stated title. Ledger is honest.
