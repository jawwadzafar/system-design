PASS

# Fact check 2: ask-and-reply

Sources in the ledger fetched and read again on 2026-12-26. Scope: round 1 fixes and new or changed text, its picture labels and its skip check.

Verdicts: supported: 6, supported with a wording fix: 0, not supported: 0, could not verify: 0, own inference: 3 (9).

## Round 1 fixes

- No-reply cases (10): resolved. Four cases, including failed before saving and still working.

## Claims

| # | Claim | Verdict | Source or reason | Fix |
|---|---|---|---|---|
| 1 | No reply: never arrived, broke before saving, still working, or saved with reply lost | own inference | Complete enough for a beginner; matches Book 1 step 11 |  |
| 2 | Tapping again may give two cakes; save the same order once | own inference | Sound |  |
| 3 | Developer tools (F12 or Inspect), Network tab, a line per request with its status | supported | Standard browser behaviour; not in the ledger |  |
| 4 | No new line: the app may be saving without sending | own inference | Hedged with "may"; points to asking the AI |  |
| 5 | The phone starts each round; several rounds to open the shop | supported | MDN Overview: "The browser is always the entity initiating the request" |  |
| 6 | 200, 404, 500, and the 4 and 5 groups | supported | MDN status codes; Zero to Prod HTTP: "4xx means the request was wrong" |  |
| 7 | HTTP forgets; a pass is sent after sign-in; `https` stops reading and changing | supported | Zero to Prod HTTP, statelessness and HTTPS |  |
| 8 | Picture 3 labels, alt and caption | supported | Rendered; match the text |  |
| 9 | Skip check 3 | supported | MDN status codes |  |

## Ledger and links

All three source links return 200. Step 11 link target exists with the stated title. Ledger is honest.

## Not checked

The browser steps were not run against a live app.
