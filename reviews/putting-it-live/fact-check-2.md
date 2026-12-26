PASS

# Fact check 2: putting-it-live

Sources in the ledger fetched and read again on 2026-12-26. Scope: round 1 fixes and new or changed text, its picture labels and its skip check.

Verdicts: supported: 7, supported with a wording fix: 1, not supported: 0, could not verify: 0, own inference: 2 (10).

## Round 1 fixes

- Free plans (3), SQLite file on the host (9), separate databases (10), restart and redeploy test (12), Book 1 title (15): resolved.
- "Secret keys" (11): not applied. Optional.
- Picture disk label (13, optional): unchanged; the text carries the warning.

## Claims

| # | Claim | Verdict | Source or reason | Fix |
|---|---|---|---|---|
| 1 | Some plans are free for small sites, usually with limits | supported | MDN publishing: free "for basic static file hosting" |  |
| 2 | Some hosts throw away written files on restart, including a SQLite file | supported | Heroku Dynos: discarded on stop or restart, "including automatic restarts" |  |
| 3 | Each copy should have its own database; some apps share one | own inference | Advice, with a check |  |
| 4 | Ask whether passwords or keys are in code sent to the phone | supported with a wording fix | Some keys are meant to be public | "secret keys" |
| 5 | New test steps: order with laptop off, menu may be missing, find the order, restart and redeploy | own inference | Reasonable; consistent with a separate live database |  |
| 6 | Code is uploaded or fetched; host installs, runs, holds secrets; name points there | supported | MDN publishing (upload, DNS records, given subdomain); Zero to Prod shipping (settings differ per environment) |  |
| 7 | Later pages cover both and are not written | supported | books.json: pages 18 and 19, part closed |  |
| 8 | Step 57 title and subject | supported | topic-map.json; safe-deploys.md |  |
| 9 | Picture 6 labels, alt and caption | supported | Rendered; match the text |  |
| 10 | Skip check 6 | supported | Zero to Prod shipping |  |

## Ledger and links

All three source links return 200. Step 57 link target exists and the link text matches. Ledger is honest.
