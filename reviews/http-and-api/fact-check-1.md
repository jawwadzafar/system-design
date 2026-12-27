PASS

# Fact check 1: http-and-api (2026-12-27)

Claims by verdict: 12 supported, 2 supported with a wording fix, 2 own inference (total 16).

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | HTTP rules how client asks and server answers; request and response | Intro | supported | MDN Overview of HTTP: "messages sent by the client are called requests ... answer ... responses" | - |
| 2 | Request has method, path, headers, body; Host and Content-Type; format of the example | The request, example | supported | MDN Overview of HTTP, Requests; MDN 400 page shows the same shape; labelled "Simplified" | - |
| 3 | GET reads; POST sends to be processed, often to create; DELETE removes | The request | supported | MDN request methods | - |
| 4 | JSON is a plain text data format | The request | supported | MDN Working with JSON (not in this ledger) | Add the row, or rely on page 1. |
| 5 | Response example; status code says how it went | The response | supported | MDN Overview of HTTP, Responses; MDN status codes | - |
| 6 | 200 OK, 201 Created, 400 Bad Request, 404 Not Found, 500 Internal Server Error and meanings | Table, picture | supported | MDN status codes entries for each | - |
| 7 | 4xx point at the request, 5xx at the server | The response | supported | MDN status codes: client error and server error classes | - |
| 8 | API is the list of requests a program accepts and what it answers | The API | supported | MDN Glossary API: "features and rules ... enabling interaction"; fair narrowing to web APIs | - |
| 9 | Each method and path pair is an endpoint | The API | supported with a wording fix | No ledger source; common usage, and some use "endpoint" for the URL alone | "Each method and path pair is usually called an endpoint." |
| 10 | Bakery endpoints; web and mobile apps can share the API | The API | own inference | Illustrative example; reasoning holds | - |
| 11 | HTTPS is HTTP over an encrypted connection; people in between cannot read or change messages | HTTPS | supported with a wording fix | MDN Overview of HTTP (TLS-encrypted TCP); RFC 9110 section 4.2.2: confidentiality and integrity. No ledger row covers reading or changing | "cannot read them, or change them without it being noticed". Add RFC 9110 (https://www.rfc-editor.org/rfc/rfc9110) to the ledger. |
| 12 | No response: order may be saved or never arrived; client cannot tell; resending could duplicate unless server spots it | When no response comes | own inference | Holds: MDN request methods table marks POST not idempotent; agrees with blocks/unreliable-networks.md | Add "safe and idempotent methods" to the methods row. |
| 13 | HTTP only describes messages; a program must receive and act; page 4 covers it | The limit | supported | MDN Overview of HTTP, The Web server; start/web-server.md exists | - |
| 14 | Developer tools often F12; Network tab shows method, path, status | Try it | supported | Standard browser behaviour (not in ledger). Mac browsers use Cmd+Option+I | Optional: add "(on a Mac, Cmd+Option+I)". |
| 15 | Book 1 step 11 is about lost replies and safe repeats | Go deeper | supported | topic-map position 11; blocks/unreliable-networks.md, short version | - |
| 16 | Picture: request, arrival, response, return to client | Picture, alt | supported | Matches the page example | - |

## Ledger

- Four MDN rows opened; each supports what it is listed for. The methods, status and API pages: the parts used were read.
- HTTPS and "endpoint" have no ledger row (claims 9 and 11).
- There is no `research/http-and-api/` log, so the access levels cannot be matched against one. Add it.
- No 6-word run shared with the ByteByteGo chapter text (free part, fetched). No quotations. Pictures drawn by the project script; the chapter figures were not viewed (only their alt text).

## Links

Four MDN links return 200. Relative link and image resolve.

Not a fact error: the circles 1 to 4 in picture 3 are flow steps, while the only numbered list on the page (1 to 4) is method, path, headers, body. The writing standard says circles match the order of the steps. A reader will match them wrongly; number the flow in the text or drop the list numbers.

## Not checked

Developer tools shortcut against browser documentation; the ByteByteGo figures.
