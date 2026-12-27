PASS

# Fact check: deployment, round 1 (2026-12-27)

Sources opened as raw page text and searched for the passages below. "Unlisted" means I verified the claim at a source the ledger does not name.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Deploying puts code on a server and starts it; a host rents you the server | Intro | supported | ZtP "How software ships"; MDN Publishing, web hosting | |
| 2 | Push to a Git repository, "an online or local store of your code and every past change" | Step 1 | supported with a wording fix | MDN Publishing, repository on GitHub. You push to a remote (online) repository, and it holds committed changes, not every change | "... a store of your code and its committed history, here kept online." |
| 3 | The host fetches and builds, installing dependencies | Step 2 | supported | MDN Publishing, host can "fetch the source, build it if necessary, and publish it" | |
| 4 | Environment variables are settings from outside the code, such as the database password | Step 3 | supported | 12factor Config, credentials and env vars | |
| 5 | The host starts the web server and keeps it running | Step 4 | supported | Heroku Dynos, one managed host. "Hosts differ" is stated | |
| 6 | Point the domain with a DNS record; the host says which | Step 5 | supported | MDN Publishing, "point the domain name to the correct server" | |
| 7 | A certificate is a file proving the server speaks for your name; HTTPS needs it | Step 6 | supported (unlisted) | MDN Glossary "Digital certificate": "a data file that binds a publicly known cryptographic key to an organization"; MDN Glossary HTTPS | Add the certificate page to the ledger |
| 8 | Keep secrets in environment variables, not the repository | Keep secrets out | supported | 12factor Config | |
| 9 | Never in client code, which the user can read | same | supported (unlisted on this page) | ZtP "What a server is": passwords and keys "can never be sent to a browser" | Add that chapter to this ledger |
| 10 | Some hosts discard written files on restart or redeploy | Files can vanish | supported | Heroku Dynos, "Ephemeral Filesystem": discarded when the dyno stops or restarts | |
| 11 | A SQLite database is a file | same | supported | SQLite "About" | |
| 12 | Production is the copy customers use; separate databases for each copy | Two copies | supported | ZtP, environments table. The advice follows from it | |
| 13 | Single point of failure; web server and database compete; capacity has a ceiling; data in one place | Limits | own inference | Holds for the one-machine setup in the picture. It does not hold for the competing-resources point if the host runs the database separately, as claim 10 allows | "If both run on the same machine, the web server and database compete ..." |
| 14 | Part B moves the database, adds servers, copies the data; not written yet | Limits | supported | `content/books.json`, parts B to E closed | |
| 15 | Book 1 step 57, safe deploys | Go deeper | supported | `content/decisions/safe-deploys.md`, topic map | |
| 16 | Summary: "give it its settings and database" | Front matter | supported with a wording fix | No numbered step sets up the database, though the summary promises it and the picture shows it | Add the database to step 3 or 4 |
| 17 | Picture: laptop, repository, host fetches and builds, settings, web server, database, DNS; circles 1 to 5 | picture-6 and alt text | supported | Matches steps 1 to 5; step 6 has no circle | |

## Ledger

- The four listed rows are reachable and support what they are listed for. "partial read" is consistent with what I did.
- MDN Publishing also supports claim 3 (fetch and build); its "Used for" could say so.
- No `research/deployment/` notes exist, so access levels cannot be compared with a research log.
- Claims 7 and 9 rest on no source listed on this page.

## Links

All four ledger links return 200. The image and `../decisions/safe-deploys.md` exist.

## Not checked

The picture was checked from its text and drawing script, not rendered.

## Outside the fact check

`scripts/check-content.py` reports "slug must match the file and be listed in content/books.json" for this page. It must be clean before publishing.
