PASS

# Fact check 2: what-an-app-is

Sources in the ledger fetched and read again on 2026-12-26. Scope: round 1 fixes and new or changed text, its picture labels and its skip check.

Verdicts: supported: 5, supported with a wording fix: 0, not supported: 0, could not verify: 0, own inference: 2 (7).

## Round 1 fixes

- Second-device test (claim 11): resolved. Signs in as owner, says "may".
- Close-and-reopen test (9): resolved.
- "Most likely" on the lemon cake (1): not applied. It is the page's own story, so optional.
- localStorage ledger wording (15): not applied; harmless.

## Claims

| # | Claim | Verdict | Source or reason | Fix |
|---|---|---|---|---|
| 1 | Lemon cake was shown but never written to saved data | own inference | Story | Optional: "Most likely, your app..." |
| 2 | Gone after reopening: not saved. Still there: saved somewhere, maybe not in the right place | own inference | Hedged; page 5 covers memory and browser storage | Optional: "kept somewhere" |
| 3 | Second device, signed in as owner: missing item may be saved only on the first device | supported | MDN localStorage: storage belongs to one origin in one browser; hedged |  |
| 4 | Laptop-only app: skip the step, page 2 explains | supported | Zero to Prod, networks: private addresses, localhost |  |
| 5 | Money rules belong in the back end; a customer can change their own phone | supported | Zero to Prod, What a server is: "Anything running there can be changed by the user" |  |
| 6 | Picture 1 labels, alt and caption | supported | Rendered; match the text |  |
| 7 | Skip check 1: price checked in rules on a computer you control | supported | Same source |  |

## Ledger and links

All three source links return 200. Step 8 link target exists with the stated title. Ledger is honest.
