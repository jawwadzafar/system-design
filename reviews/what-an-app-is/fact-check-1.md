FAIL

# Fact check 1: what-an-app-is

One claim is not supported (the second-device test). Sources were fetched and read on 2026-12-26.

Sources: ZS = Zero to Prod, What a server is. MS = MDN server-side introduction. LS = MDN localStorage.

Verdicts: 8 supported, 3 wording fix, 1 not supported, 3 own inference, 0 could not verify (15).

| # | Claim (where) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | Lemon cake was shown but never saved (opening, "Where your lemon cake went") | supported with a wording fix | Own story. Other causes exist (saved, then not loaded back) | "Most likely, your app put the cake..." |
| 2 | An app is screen, rules and saved data ("Every app is three parts") | supported | ZS: front end "draws the screen"; back end "stores data, enforces rules" | |
| 3 | One order goes through screen, rules, saved data | own inference | Consistent with MS dynamic sites | |
| 4 | Missing any one, you do not have a working shop | own inference | Reasonable | |
| 5 | Screen is often built first and saving left out in quick apps | own inference | Hedged with "may" | |
| 6 | Front end means the screen | supported | ZS, "Frontend and backend" | |
| 7 | Back end means the rules out of sight and the saved data | supported | ZS; MS | |
| 8 | Money rules belong in the back end too; a customer can change their own screen | supported | ZS: "Anything running there can be changed by the user" | |
| 9 | Close, reopen and look tells you whether something was saved ("Why this helps you") | supported with a wording fix | Surviving proves only it was kept somewhere, maybe only in that browser (LS) | "If it is gone, it was not saved. If it is still there, check where (below)." |
| 10 | Picture 1, its alt and caption: laptop holds screen, rules, saved orders | supported | Matches the page (story setup) | |
| 11 | Step 3: an item that survives reopening but is missing on a second device "was saved only inside that one browser" ("Try it on your app") | **not supported** | LS does not support this. A test order can be in the database but hidden because the second device is not signed in as the owner (page 6 says customers must not see each other's orders). A different copy of the app, or a phone app saving on the device, also gives this result | "Sign in on the second device the same way, as the owner. If it is still missing, it may be saved only on the first device. Ask your AI to check." |
| 12 | A browser is the program you use to open web pages | supported | Plain definition | |
| 13 | Skip check 1: the rules decide the price, on a computer you control | supported | ZS | |
| 14 | Go deeper: step 8, "How do you draw a system?", shows how engineers draw such pictures | supported | topic-map.json step 8; page title and summary match | |
| 15 | Ledger row LS: "Data saved inside one browser stays in that browser" | supported with a wording fix | LS says storage belongs to the site's origin and is kept across browser sessions. It does not say in words that other browsers cannot see it | "Data saved by the browser is kept there after closing" |

## Ledger

- ZS and MS rows are fair. "partial read" understates nothing important; this check read the text of all three pages in full (fact checker, 2026-12-26).
- LS row: see 15.
- No research notes exist, so the writer's access levels cannot be compared with a log.

## Links

All three sources return 200. `../foundations/draw-a-system.md` exists.
