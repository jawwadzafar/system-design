PASS

# Fact check: web-server, round 1 (2026-12-27)

Sources opened as raw page text and searched for the passages below. "Unlisted" means I verified the claim at a source the ledger does not name.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Web server: long-running, listens on a port, answers HTTP requests | Intro | supported | Zero to Prod (ZtP) server chapter, "claimed a port ... speaks a protocol" | |
| 2 | A port is a number that picks one program on a computer | Intro | supported | ZtP, "a numbered door on the machine" | |
| 3 | HTTP requests are what clients send to ask for things | Intro | supported | MDN server-side introduction | |
| 4 | The computer is often called a web server too | Intro | supported | MDN web server, hardware and software senses | |
| 5 | Application code is the app's own part; in many small apps one program is both | Web server and your code | supported | ZtP, API server is "your code"; MDN frameworks (inference for "many small apps") | |
| 6 | A framework is ready-made code and provides the web server part | same | supported with a wording fix | MDN introduction: frameworks like Django "provide one out of the box". Not every framework does, and many run behind a separate server program in production | "A framework ... often provides the web server part." |
| 7 | `POST /orders` creates an order | Step 1 | supported | Illustrative; MDN, POST sends data to update a resource | |
| 8 | Port 443 is the usual port for HTTPS; HTTPS is encrypted HTTP | Step 1 | supported (unlisted) | MDN "What is a URL?": "80 for HTTP and 443 for HTTPS"; MDN Glossary HTTPS | Add the URL page to the ledger |
| 9 | A route matches method and path to code | Step 3 | supported | MDN frameworks, "map URL patterns to specific handler functions"; request has URL and method | |
| 10 | Code validates input; looks up the price; saves to the database | Steps 4 and 5 | supported | MDN frameworks, validation; the price is the example's design | |
| 11 | Response `201 Created` | Step 6 | supported (unlisted) | MDN 201 status page | |
| 12 | A client can change what it sends; the server must check price and access | Check it on the server | supported | ZtP, "Anything running there can be changed by the user" | |
| 13 | Static is sent as is; dynamic is built for each request | Static and dynamic | supported | MDN web server, "Static vs. dynamic content" | |
| 14 | A running program is a process; if it stops or the computer sleeps, nothing answers | When it stops | supported | ZtP, "Stop the process and the port is empty" | |
| 15 | Some apps have no web server of their own; a company runs an API to a database | A hosted backend | supported (unlisted) | Supabase docs, Data REST API: "auto-generates an API directly from your database schema", usable "directly from the browser" | Add to the ledger |
| 16 | There, find where the service checks your rules | same | own inference | Holds: Supabase names Row Level Security for this | |
| 17 | Data held only in memory is lost on process restart | The limit | supported | ZtP databases, "variables vanish the moment it stops" | |
| 18 | Book 1 step 10 title and content | Go deeper | supported | `content/blocks/one-machine.md`, topic map | |
| 19 | Picture: client request, web server on 443, passes to code, routes `GET /menu`, `POST /orders`, database | picture-4 and alt text | supported with a wording fix | The picture's circle 3 is "check, price, save", but step 3 in the text is the route match; checking is step 4 and saving step 5. Steps 4 to 6 have no circle. Book 0 rule: circles match the order of the steps | Renumber the circle or merge the text steps so both use the same numbers (edit `scripts/start-pictures.py`) |

## Ledger

- The four listed rows are reachable and support what they are listed for. "partial read" is consistent with what I did; I searched the relevant passages.
- No `research/web-server/` notes exist, so access levels cannot be compared with a research log.
- Claims 8, 11 and 15 rest on no listed source (see table).

## Links

All four ledger links return 200. The image and `../blocks/one-machine.md` exist.

## Not checked

The picture was checked from its text and drawing script, not rendered.

## Outside the fact check

`scripts/check-content.py` reports "slug must match the file and be listed in content/books.json" for this page. It must be clean before publishing.
