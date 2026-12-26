FAIL

# Fact check 1: where-data-is-saved

The page's main advice holds. It fails on the SQLite ledger row. Sources fetched and read on 2026-12-26.

Sources: ZD = Zero to Prod, Why databases exist. SQ = sqlite.org, Appropriate uses. LS = MDN localStorage.

Verdicts: 11 supported, 3 wording fix, 1 not supported, 2 own inference, 0 could not verify (17).

| # | Claim (where) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | Memory is fast and emptied when the program stops; disk is slower and keeps | supported | ZD: "variables vanish the moment it stops" | |
| 2 | A list in memory is wiped on restart | supported | ZD, snip started in memory | |
| 3 | AI tools sometimes start this way | own inference | Hedged with "sometimes" | |
| 4 | Two writers can overwrite; a power cut leaves half a file | supported | ZD, problems 1 and 2 | |
| 5 | To find Saturday's orders in a file the program reads every order | supported | ZD, querying | |
| 6 | A database takes requests; used properly it handles many writers, keeps what it says is saved, finds without reading all | supported | ZD table: durability, concurrency, querying | |
| 7 | "Most databases keep data in tables" | supported with a wording fix | ZD says most business data lives in relational (table) databases, and lists other kinds | "The most common kind keeps data in tables" |
| 8 | Questions are asked in SQL | supported | ZD | |
| 9 | SQLite keeps everything in a single file "inside your app" | supported with a wording fix | SQ: the database is a single file on disk. The code runs inside the app; the file does not. This matters on page 6 | "keeps everything in a single file, which your app reads and writes itself" |
| 10 | Its makers say it works well for "most small and medium websites" | supported with a wording fix | SQ: "most low to medium traffic websites". It is about visitor numbers, not business size | "most websites with low or medium traffic" |
| 11 | PostgreSQL runs as a separate program, sometimes on another computer | supported | ZD: snip connects to Postgres over the network | |
| 12 | Browser storage survives closing the page but stays on the customer's device | supported | LS: kept across browser sessions, per origin | |
| 13 | A database alone does not protect against a lost computer or deleting; keep a backup | own inference | Sound. Page 20 is "Backups" in books.json | |
| 14 | Try it steps 1 to 3 | supported | A restart exposes memory; a private window exposes browser storage | |
| 15 | Picture 5, alt and caption | supported | ZD on writing to disk | |
| 16 | Skip check 5 and Go deeper: step 12, "How does a database store and find data?" | supported | topic-map.json step 12; page and title match | |
| 17 | Ledger: SQ used for "suited to most low-traffic websites; one writer at a time" | **not supported** | The page never says one writer at a time. SQ says "low to medium traffic", not "low-traffic" | "A database in one file; suited to most websites with low or medium traffic" |

## Ledger

- SQ row: see 17. SQ does say "SQLite only supports one writer at a time per database file", but nothing on the page rests on it.
- ZD and LS rows are fair. This check read ZD and LS in full and the used parts of SQ.

## Links

All sources return 200. `../blocks/how-databases-work.md` exists.
