# Fact check 3: one-request

Page: `content/blocks/one-request.md`. Date: 2026-12-24.

**Verdict: PASS.**

| Verdict | Count |
|---|---|
| supported | 4 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 0 |
| Total | 4 |

## Scope and method

Narrow by instruction: the two fixes round 2 asked for, and nothing else.
Read today: the page's "Sources" section, `fact-check-2.md` and
`changes-after-round-2.diff`. Nothing was fetched from the web. Sullivan's
post was not opened again: the passage that supports "and why" was read and
quoted in round 2 (claim 19), and no line changed in this round rests on a
new reading of it.

## Findings

| # | Check | Where | Verdict | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | Round 2 claim 20: the bullet "That TLS 1.2 waited to hear the server's choice of method. Cloudflare says only that the TLS 1.3 client guesses." is deleted, both lines, with nothing in its place | Sources, "Our own reasoning" | supported | The diff removes exactly those two lines. The list on the page now ends at the Vedagiri bullet | none |
| 2 | The "Our own reasoning" list no longer claims that point | Same | supported | The list as it stands has seven bullets: the hop wording; the three round trips and the arithmetic; the DNS delay and hanging connection; a process per connection; reused connection and cached address; the order in Google's book; the Vedagiri reading. None mentions TLS 1.2, the server's choice of method, or Cloudflare | none |
| 3 | Round 2 claim 26: "the rule for zero round trip data" becomes "the advice for zero round trip data" | Sources, Sullivan row | supported | Applied as worded. The row now matches the body's "Cloudflare's advice is" | none |
| 4 | The Sullivan row still credits the reason TLS 1.3 takes one round trip | Same | supported | The row's "Used for" reads: "One round trip for TLS 1.3 and why; two for TLS 1.2, one when resuming; the advice for zero round trip data". "and why" is unchanged, so the body sentence about the client no longer waiting rests on a listed source | none |

The diff changes two places and no others. Neither adds a word to the body.

## Ledger findings

The Sullivan row's access level ("partial read: opening and the performance
sections") is unchanged and covers the passage round 2 quoted. No other row
changed.

## Link findings

No link was added or changed in this round. Not checked again.

## What I could not check, and why

Everything outside the two changed places: out of scope by instruction. It
stands on rounds 1 and 2.

## Remaining fixes

None.
