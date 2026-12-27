PASS

# Fact check: deployment, round 2 (2026-12-27)

Scope: round 1 fixes, changed sentences, `picture-6.svg`, ledger. Sources fetched again as page text.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A repository stores code and its saved history; Git records it | Step 1 | supported (fix made) | MDN Publishing (GitHub repository); Zero to Prod "How software ships" | |
| 2 | The database and its tables are set up, here on the same server | Step 4 | supported (fix made) | Matches the summary and picture; describes this example | |
| 3 | A certificate is a file that proves your server may use your name | Step 6 | supported (now listed) | MDN Digital certificate, "a data file that binds a publicly known cryptographic key to an organization"; plain simplification | |
| 4 | No secrets in client code | Keep secrets out | supported (now listed) | Zero to Prod server chapter, keys "can never be sent to a browser" | |
| 5 | Web server and database compete for processor, memory and disk | Limits | own inference (fix made) | Holds, since step 4 puts both on the same server | |
| 6 | Picture circles 1 to 6 match the steps; database sits on the server | picture-6 | supported | SVG and page; step 6 now has its circle | |
| 7 | "Where will my database live ... and is it backed up?" | Try it | own inference | A question to ask; holds | |

Count: 5 supported, 2 own inference, 0 wording fixes, 0 not supported, 0 could not verify.

## Ledger

The two added rows open and support what they are listed for. "partial read" matches. MDN Publishing could also list "fetch and build" under "Used for" (optional). No research log exists to compare.

## Links

All 6 external links return 200; the image and the Go deeper file exist.

## Not checked

Picture not rendered. Unchanged claims were not re-verified line by line.

## Outside the fact check

`scripts/check-content.py` still errors: "slug must match the file and be listed in content/books.json". Fix before publishing.
