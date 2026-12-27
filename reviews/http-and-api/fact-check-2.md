PASS

# Fact check 2: http-and-api (2026-12-27)

Claims by verdict: 14 supported, 1 supported with a wording fix, 2 own inference (total 17).

## Round 1 fixes

| Fix | State |
|---|---|
| "usually called an endpoint" | Made |
| HTTPS wording and RFC 9110 row | Made; RFC 9110 4.2.2: confidentiality and integrity |
| JSON row | Made; MDN: "standard text-based format" |
| "which are safe to repeat" on methods row | Made; MDN methods page has the safe and idempotent table |
| Picture circles against list numbers | Made: the parts are bullets now; circles 1 to 4 match the four steps |
| Research log `research/http-and-api/` | Not made. Did not block in round 1 |

## Wording fix (do this one)

| Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| "New lines appear. Click the one whose method is `POST`" | Try it, step 2 | supported with a wording fix | [Chrome DevTools network reference](https://developer.chrome.com/docs/devtools/network/reference): default columns are Name, Status, Type, Initiator, Size, Time, Waterfall. Method is optional, so a Chrome reader cannot see which line is `POST` before clicking. In Safari the menu item is "Inspect Element" and developer features must be on first (from memory, not checked) | "New lines appear. Click each to find one whose Request Method is `POST`; it also shows the path and status code." Keep within 90 words |

## Changed sentences

- "One order, step by step" 1 to 4: supported, MDN Overview of HTTP.
- "`HTTP/1.1` is the version of HTTP in use": supported.
- "`DELETE` removes something": supported, MDN methods.

## Ledger and links

Six rows support what they list. All links return 200. The Chrome page is not in the ledger; add it if the fix relies on it.
