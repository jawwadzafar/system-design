PASS

# Fact check 3: http-and-api (2026-12-27)

Scope: sentences changed since round 2, sources fetched again.

Claims by verdict: 3 supported, 1 supported with a wording fix (optional).

| Claim | Verdict | Source and passage | Fix |
|---|---|---|---|
| Try it: Network tab, click a line, Headers shows the method and status code | supported with a wording fix (optional) | Chrome network reference: Headers tab, General section. DevTools source, `RequestHeadersView.ts` (main branch), labels the rows "Request method" and "Status code" | "**Request method**" if current capitalisation is wanted |
| New lines appear when an order is placed; ask the AI if there is no `POST` | supported | Chrome network reference: the table lists requests as they happen | none |
| HTTPS: others on the network cannot read the messages | supported | RFC 9110 4.2.2, confidentiality | none |
| A change on the way is noticed | supported | RFC 9110 4.2.2, integrity | none |

The Chrome page is not in the ledger. It backs an instruction, not a claim of fact, so adding it is optional. Try it is 56 words.
