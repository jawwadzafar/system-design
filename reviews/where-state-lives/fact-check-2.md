# Fact check, round 2: where-state-lives

**Verdict: PASS**

Checked 2026-12-26. Scope: the round 1 findings, and text added or changed
since, including the answers to staff review 1. Sources were opened again. No
claim in scope is unsupported. One claim cannot be verified for the current text
(the SQL run). It can be removed or settled by a rerun, so it does not fail the
page, but settle it before publishing.

Counts, of 30 claims: supported 17; supported with a wording fix 5; not
supported 0; could not verify 1; own inference 7.

## Fixes that matter most

1. **Claim 30.** "We ran ... the SQL on PostgreSQL 16." The only record found is
   staff review 1, and the `UPDATE` was changed after it (two conditions added).
   Rerun the current SQL and log it in `research/where-state-lives/`, or say
   which version was run, or drop the SQL half.
2. **Claim 8.** "At least 64 bits" is OWASP's general minimum. In the passage on
   storing a hash of the token, which is what this page does, OWASP asks for at
   least 128 bits. Say 128.
3. **Claim 26.** Django's sign-out behaviour comes from `cached_db.py` in
   Django's repository, not from the documentation page in the ledger. Add the
   source row (branch `stable/6.1.x`, read by the fact checker).
4. **Claim 22.** InfoQ lists more costs than two. Say "among the costs".
5. **Claims 15 and 17.** Small overstatements, below.

## Claims

S supported; W supported with a wording fix; CNV could not verify; OI own
inference.

| # | Claim (short) | Where | V | Source and passage; fix |
|---|---|---|---|---|
| 1 | Link texts and summaries for steps 17, 29, 27 | Before you read | S | Match the page titles |
| 2 | Application server with two 700 MHz processors; third row added three machines | Numbers | S | Ling section 6: "dual processor Pentium III 700 MHz"; "Three other machines are configured as bricks". Table values 160, 0.793 s; 120, 1.72 s; 120, 0.863 s |
| 3 | A cookie stays in one browser and goes when cookies are cleared | Q3 | OI | Holds |
| 4 | Signed cookie, encrypted if the user must not read it | Q3 | OI | Consistent with Django (signed, readable) and Rails (encrypted) |
| 5 | No known threshold; look at session queries' share; database counts as step 29's shared store | Q4 | OI | Step 29 says "shared store". Holds |
| 6 | Rails by default keeps sessions in an encrypted cookie | After code | S | Rails 3.3: CookieStore is the default; "Rails encrypts cookies by default" |
| 7 | RFC 7009: immediate revocation may need extra communication; short lifetimes as another design | After code | S | Section 3, implementation note. The round 1 overstatement is gone |
| 8 | ID with at least 64 bits of randomness | Server-side | W | OWASP, Session ID Entropy: at least 64. OWASP, Server-Side Session Token Storage: tokens stored as verifiers need at least 128. Use 128 |
| 9 | Store a hash so a table reader cannot use it; plain fast hash such as SHA-256 | After SQL | S | OWASP, same section: one-way verifier; "A fast hash is sufficient"; "password hashing algorithms are unnecessary" |
| 10 | A salted password hash cannot be looked up | After SQL | S | Follows: a per-record salt prevents lookup by equality |
| 11 | OWASP cheat sheet covers cookie settings | After SQL | S | Secure, HttpOnly and SameSite sections present |
| 12 | Revised `UPDATE`: does not revive an expired session, at most once a minute | SQL | S | Read, not run: conditions match the `SELECT`, plus the one-minute guard |
| 13 | Stop-the-server test, allowing a connection that reconnects; we allow sticky for speed, Twelve-Factor does not | Tying | OI | Twelve-Factor: sticky sessions "should never be used or relied upon". Holds |
| 14 | Client state cannot be edited or withdrawn without server state; a key change can end every session | Costs | S | Rails, replay and rotation passages |
| 15 | An AWS load balancer by default waits up to 300 s; that lets requests in flight finish | Defaults | W | AWS, Application Load Balancer: waiting "can help in-flight requests ... complete". Say "Application Load Balancer" and "gives requests in flight time to finish" |
| 16 | Append-only file each second loses about a second; snapshots only, minutes | Defaults | S | Redis, Persistence |
| 17 | Shared store: all, minutes, or about a second | Dies table | W | Redis also has `appendfsync always`, which syncs before replying and can lose less. Say "about a second or less" |
| 18 | Database: committed writes if the disk survives; otherwise replica or backup | Dies table and note | S | Answers round 1 claim 42 and staff E1 |
| 19 | Square: the report does not say Redis held sessions | Store | S | The post never uses "session". The other Square facts match. Answers round 1 claim 49 |
| 20 | Django: cache-only sessions lost on eviction, or on restart unless the cache persists them; Mezmo as before | Store | S | Django, "Using cached sessions"; Mezmo postmortem |
| 21 | A full store that cannot evict may refuse new sign-ins | Store defence | S | Redis, Key eviction: `noeviction` returns an error on commands that cache new data |
| 22 | McCaffrey, per InfoQ: latency among the reasons; costs are unbounded memory and reloading | Deeper | W | InfoQ also names long garbage-collector pauses. "the costs as" reads as the whole list: "among the costs" |
| 23 | Where memory is only a copy, question 2 applies | Deeper | OI | Now limited to copies; listed in the ledger. Holds |
| 24 | 2004 store wrote to three, waited for two, one could die; sessions need less than a database | Deeper | S | Ling section 3.2 (W = 3, WQ = 2), section 7 (data available while one remains) and section 2 |
| 25 | State only in memory falls outside the questions; "a database of a kind"; two tabs | Deeper | OI | Listed. Holds |
| 26 | Django sign-out removes both copies; rows deleted otherwise stay live in the cache | Deeper | W | `cached_db.py`: `delete` removes row and cache key; `load` reads the cache first. Supported, but the source is missing from the ledger |
| 27 | Local storage persists, need not be encrypted; OWASP says never put session IDs or tokens there | Deeper | S | OWASP, localStorage: warning, Duration, Offline Access |
| 28 | Caching guidance updated 2026; Twelve-Factor updated 2017 | Sources | S | Both pages show these dates |
| 29 | Four-question drawing, desc and alt, with the encrypt route | `four-questions.svg` | OI | Read from source; agrees with the text. Captioned as own |
| 30 | Python run on 3.14, SQL on PostgreSQL 16 | Own reasoning | CNV | See fix 1. `research/where-state-lives/` has no record. Staff review 1 records both runs, before the `UPDATE` changed |

## Ledger findings

- Missing row for Django's `cached_db.py` (claim 26).
- The "ours" list and the OWASP row now cover the points round 1 raised.
- Access levels for the other rows are unchanged from round 1.
- McCaffrey is still a `secondary summary`, labelled in the body and ledger.

## Link findings

The external links fetched this round all returned 200. Internal links added
since round 1 (`blob-storage.md`, `queue-or-log.md`) resolve.

## Not checked

- No code was run (the checker only downloads and extracts text).
- The SVGs were read from source, not rendered.
- Claims that passed round 1 and have not changed (including Asana, Slack,
  GitHub and RFC 6265) were not rechecked.
