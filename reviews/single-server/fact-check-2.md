FAIL

# Fact check 2: single-server (2026-12-27)

Claims by verdict: 12 supported, 1 not supported, 3 own inference (total 16).

## Round 1 fixes

| Fix | State |
|---|---|
| Step 4 grammar | Made |
| Mobile app: drop "only" | Made: "asks the server for data, not for whole pages" (own inference) |
| Add MDN domain name page to the ledger | Made, but the new row claims too much (below) |
| Research log `research/single-server/` | Not made. Did not block in round 1 |

## Finding

| Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| MDN "What is a domain name?" is used for `.example` | Sources, last row | not supported | Page fetched again: the string ".example" does not occur in the raw HTML (0 matches). It does support "IP addresses are hard to remember and might change over time" | Delete "`.example`" from that row. Add a row for [RFC 2606: Reserved names](https://www.rfc-editor.org/rfc/rfc2606), `partial read`, "`.example` is reserved" (opened: ".example" is recommended for documentation or examples) |

## Changed sentences

- "That computer is called a server, because it serves requests ... Some of the programs on it are called servers too": supported (MDN What is a web server?, hardware and software).
- "A number ... can change. So people use a name": supported (MDN domain name page).
- Picture 1 text matches the steps.

## Ledger and links

Other rows support what they list. All four links return 200. The fix is one row edit; nothing else blocks.
