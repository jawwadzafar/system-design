PASS

# Fact check: web-server, round 2 (2026-12-27)

Scope: round 1 fixes, changed sentences, `picture-4.svg`, ledger. Sources fetched again as page text.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A framework "often provides the web server part" | Web server and your code | supported (fix made) | MDN frameworks: not every framework provides every feature; Django and Flask examples work "out of the box", Flask with a development server | |
| 2 | Circles match the steps: 1 POST, 2 passes on, 3 check, price, save, 4 201 | picture-4, four steps | supported (fix made) | SVG and page text | |
| 3 | Port 443 for HTTPS; `201 Created` | Steps 1 and 4 | supported (now listed) | MDN URL page, "80 for HTTP and 443 for HTTPS"; MDN 201 | |
| 4 | Anyone can change what their client sends; the server checks price and caller | Trust the server | supported | Zero to Prod server chapter, "Anything running there can be changed by the user" | |
| 5 | With some hosted services your client sends requests to another company's server, which reads and writes your database | Hosted services | supported | Supabase Data REST API, "directly from the browser", auto-generated from the database, works with Row Level Security | |
| 6 | A check made only in the client is not enough | Hosted services | supported | Same Zero to Prod passage | |

Count: 6 supported, 0 wording fixes, 0 not supported, 0 could not verify.

## Ledger

The three added rows open and support what they are listed for. "partial read" matches what I did. No research log exists to compare.

## Links

All 7 external links return 200; the image and the Go deeper file exist.

## Not checked

Picture not rendered. Unchanged claims were not re-verified line by line.

## Outside the fact check

`scripts/check-content.py` still errors: "slug must match the file and be listed in content/books.json". Fix before publishing.
