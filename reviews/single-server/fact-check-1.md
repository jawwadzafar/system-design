PASS

# Fact check 1: single-server (2026-12-27)

Claims by verdict: 11 supported, 1 supported with a wording fix, 3 own inference (total 15).

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | One computer can run everything the app needs; a server waits for requests and answers them | Intro | supported | MDN How the web works: "Servers are computers that store webpages, sites, or apps". MDN What is a web server?: web, application server and database | - |
| 2 | Client is the browser or phone app | Step 1 | supported | MDN How the web works, Clients and servers | - |
| 3 | DNS is the lookup service for names; the client asks it | Step 1, alt, picture | supported | MDN How the web works, DNS "like an address book"; browser asks DNS server | - |
| 4 | DNS answers with an IP address; 203.0.113.10 | Step 2 | supported | MDN How the web works, DNS explained; RFC 5737 reserves 203.0.113.0/24 for documentation | - |
| 5 | Client sends an HTTP request; HTTP is the ask and answer rules | Step 3 | supported | MDN How the web works: "a language for clients and servers to speak to each other" | - |
| 6 | Web server receives requests and passes them to your code | Step 4 | supported with a wording fix | MDN What is a web server?: dynamic server = HTTP server plus application server | Grammar: "receives requests, passes it" -> "receives each request and passes it to your code". |
| 7 | Code reads and writes the database, which keeps data | Step 5 | supported | MDN What is a web server?: application server fills pages with content from a database | - |
| 8 | Server sends back a response | Step 6 | supported | MDN How the web works, HTTP basics | - |
| 9 | Both web and mobile clients talk to the same server | The client | own inference | Project example | - |
| 10 | Web app runs in the browser; server sends HTML, CSS, JavaScript and their roles | The client | supported | MDN How the web works, Files; roles checked in MDN Glossary HTML, CSS, JavaScript | - |
| 11 | Mobile app is installed and "usually asks the server only for data" | The client | own inference | No ledger source. MDN pages cited say nothing on mobile apps | "only" overstates (apps also fetch images and files): "It usually asks the server for data, not whole pages." |
| 12 | JSON is a plain text format for data, often used to carry it | The client, example | supported | MDN Working with JSON: "standard text-based format ... commonly used for transmitting data" | - |
| 13 | One machine is cheap, simple, can be enough for a small app | The server | own inference | Reasoning holds; "can be" is hedged | - |
| 14 | Numbers are hard to remember and a server's number can change | The limit | supported | MDN What is a domain name?: "hard to remember and might change over time" | Add that page to this ledger. |
| 15 | Page 2 covers names; Book 1 step 8 is "How do you draw a system?" | The limit, Go deeper | supported | content/topic-map.json position 8; target file exists | - |

## Ledger

- Three MDN rows opened; each supports what it is listed for. The read by this checker covers the article text of all three.
- There is no `research/single-server/` log, so the access levels cannot be matched against one. Add it. This does not block: nothing rests on memory alone.
- No 6-word run shared with the ByteByteGo chapter text (free part, fetched). No quotations. Pictures drawn by the project script; the chapter figures were not viewed (only their alt text).

## Links

Three MDN links return 200. Relative link and image resolve. Picture circles 1 to 6 match the six steps.

## Not checked

The ByteByteGo figures themselves.
