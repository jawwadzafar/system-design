# Fact check, round 1: where-state-lives

**Verdict: FAIL**

Checked 2026-12-26 against the pages and PDF themselves. One claim is not
supported (the processor in the 2004 measurement) and one cannot be verified
(the record of the code runs). Everything else is supported, needs a wording
fix, or is the page's own reasoning.

Counts, of 62 claims: supported 44; supported with a wording fix 10; not
supported 1; could not verify 1; own inference 6.

## Fixes that matter most

1. Claim 34: the 2004 application server was a **dual-processor** Pentium III
   700 MHz machine, not "one application server with a 700 MHz processor".
   The research notes carry the same error.
2. Claim 49: Square sits under "The session store is emptied or overloaded",
   but the post does not say that Redis held sessions. Say so beside the case,
   not only at the foot of the page, or retitle.
3. Claim 42: the table asks what happens if a machine **dies**, but the store
   and database cells describe a **restart**. Disk persistence helps only if
   the machine or its disk comes back.
4. Claim 56: the sign-out advice reads as though Django's cached database
   backend leaves the cached copy. It does not. The risk is deletion that
   bypasses it, such as the page's own `DELETE`.
5. Claim 61: record the Python 3.14 and PostgreSQL 16 runs, or drop the
   statement.
6. Claims 17 and 54: RFC 7009 and the McCaffrey summary are each narrowed or
   stretched.

## Claims

Verdicts: S supported; W supported with a wording fix; NS not supported;
CNV could not verify; OI own inference.

| # | Claim (short) | Where | V | Source and passage; fix |
|---|---|---|---|---|
| 1 | Keep in the process nothing you cannot lose | Summary, short answer | S | Twelve-Factor, Processes |
| 2 | Database first; shared store when load is measured and loss acceptable; client only what may come back old; pin only for speed or connections | Short answer | OI | Listed as own. Reasonable |
| 3 | Step 17 covers sticky choice, health check, draining; 29 stateless server; 27 copy with expiry | Before you read | W | Step numbers match `topic-map.json`. Link texts for steps 17 and 29 are not the page titles ("How is traffic spread across machines?", "Bigger machine or more machines?"). Other pages also use short forms |
| 4 | A variable in memory fails at restart, or when the next request reaches another server; both pictures, alt text | In plain words, `the-other-server.svg` | S | Twelve-Factor, Processes. Drawing matches the text |
| 5 | Cookie: a value the server gives the browser, sent back | In plain words | S | RFC 6265 |
| 6 | Moving state out does not remove it | In plain words | S | Ling section 1 (simplicity does not extend to stateful tiers); Azure: stateful parts likeliest bottleneck |
| 7 | A WebSocket or stream belongs to its process | Q1 | S | AWS: WebSocket connections are inherently sticky |
| 8 | Refetchable, may be old: process memory with expiry | Q2 | OI | Consistent with Twelve-Factor's brief cache and Microsoft's local cache |
| 9 | About 4 kB practical cookie limit | Q3 | S | Rails 3.3; Django cookie backend warning |
| 10 | Client may hold it if small, readable or encrypted, harmless if old; not a balance or role | Q3 | OI | Rails 3.5 supports the balance case |
| 11 | Else server; large files to object storage, work to a queue | Q4 | OI | Reasonable. Internal links exist |
| 12 | Four-question drawing, its desc and alt | `four-questions.svg` | S | Agrees with the text and is captioned as own. The box says "readable" and omits the encrypted route: harmless |
| 13 | A signed cookie carries data and a code that changes if altered; no lookup | Login | S | Django, cookie sessions; Rails 3.3 |
| 14 | The Python signs, verifies, expires | Code | S | Read, not run (checker's limits). Logic is correct |
| 15 | Anyone can read it | Code, after | S | Django: signed, not encrypted. Rails encrypts by default, which the page does not mention; worth a clause |
| 16 | Log out removes one copy; the other works until expiry | After code | S | Django "No freshness guarantee"; Rails 3.5 |
| 17 | Immediate revocation needs a check on each request; the revocation standard says so and names the usual alternative | After code | W | RFC 7009 section 3 says some non-standardised backend interaction *may* be used for immediate revocation, and calls short-lived tokens *another design alternative*. It says neither "each request" nor "usual". Reword |
| 18 | At least 64 bits of randomness | Server-side | S | OWASP, Session ID Entropy |
| 19 | SQL: idle 30 min, fixed end, update at most once a minute, delete all for a user | SQL | S | Read for syntax and logic; consistent with OWASP expiry rules |
| 20 | Hashing the stored ID stops a table reader using it | After SQL | S | OWASP "Server-Side Session Token Storage". The page's own list says no page read states this; see ledger |
| 21 | Issue a new ID at sign-in | After SQL | S | Rails 3.7 |
| 22 | Sticky routing returns a user to one server | Tying | S | AWS, Sticky sessions |
| 23 | Accept it for copies; a connection is stuck anyway; stop-the-server test | Tying | OI | Listed as own |
| 24 | Twelve-Factor, rules for web apps, rejects sticky sessions outright | Tying | S | Processes, last paragraph |
| 25 | Server-side session read each time, written now and then | Costs | S | Follows from the SQL |
| 26 | Expired rows stay until deleted; store down blocks signed-in requests; second system | Costs | S | Follows from the design. Django documents clearing expired sessions |
| 27 | Pinning spreads users, not requests; heavy user stays | Costs | S | Ling 2.1; Azure scale-out |
| 28 | Client state cannot be edited or withdrawn before expiry short of a key change, which ends every session | Costs | W | Rails supports the key change, but documents rotation that avoids ending sessions, and suggests invalidating old cookies by a server timestamp. Say "without keeping state on the server" |
| 29 | A cookie travels with each request to the site | Costs | S | RFC 6265; Django "Performance" |
| 30 | Browser should accept at least 4,096 bytes per cookie, 2011 | Numbers | S | RFC 6265 section 6.1 (name, value and attributes together) |
| 31 | Rails and Django treat about 4 kB as the limit | Numbers | S | As claim 9 |
| 32 | 1,000 x 20 kB = 20 MB/s each way; 1 kB gives 1 MB | Traffic | S | Arithmetic redone |
| 33 | 2004 paper ran an email-by-telephone application | Measurement | S | Ling section 6: a simplified version of Tellme's |
| 34 | One application server with a 700 MHz processor | Measurement | NS | Ling section 6: "a dual processor Pentium III 700 MHz machine". Fix: "one application server with two 700 MHz processors". Row 3 also added three memory-store machines; say so |
| 35 | Memory 160, 0.79 s; disk 120, 1.72 s; replicated store 120, 0.86 s | Table | S | Ling section 6: 0.793, 1.72, 0.863 s averages; 160 and 120 simultaneous users. Figure 14 not seen. "Response" is an average |
| 36 | Moving sessions out cost capacity | After table | S | Ling: 25 percent throughput penalty |
| 37 | AWS waits 300 s for in-flight requests on removal; moves no memory | Defaults | W | AWS "Deregistration delay": the default for an Application Load Balancer; it completes sooner if nothing is in flight, and "can help" requests finish. Say "by default waits up to 300 seconds", "lets requests finish" |
| 38 | Redis append-only file each second loses about a second | Defaults | S | Redis, Persistence, AOF advantages |
| 39 | Periodic snapshots can lose minutes | Defaults | S | Same, RDB disadvantages |
| 40 | No trustworthy lookup-time figure | Numbers | S | Statement of omission |
| 41 | Process memory lost on death; client unaffected | Dies table | S | AWS reroutes to a healthy target |
| 42 | Store: all, minutes or about a second by persistence; database: committed writes survive a restart | Dies table | W | Redis persistence and database commits survive a restart on the same disk. A machine that is gone takes its disk, so persistence alone saves nothing without a copy elsewhere. Say "if the machine restarts with its disk" and, for loss of the machine, "what a replica or backup has". With fsync on every write the loss can be smaller than a second |
| 43 | Failover can lose recent writes; in-flight requests get no reply | Dies | S | Internal links exist |
| 44 | Releases drop memory sessions; stickiness does not help | Release | S | Twelve-Factor: a restart wipes local state |
| 45 | Asana, work management company, 2025: adding machines did not move connected users; moving all at once caused reconnection rush | Release | S | Asana, 30 June 2025: could not scale existing deployments to rebalance; rebalancing triggered thundering herds |
| 46 | Mezmo, June 2023: signed out within 1 to 2 minutes, about two hours, cache being cleared | Store | S | Mezmo postmortem: 124 minutes, Redis |
| 47 | Django: cache-only sessions lost on eviction or restart | Store | W | Django "Using cached sessions" adds that a persistent cache can be configured. Add "unless the cache persists them" (restart case) |
| 48 | Square, 2017: up to 500 retries, no pause, overloaded Redis behind authentication; merchants lost most services nearly two hours | Store | S | Square: 10:02 to 11:55; 500 and no backoff. "Software" is Square's own authentication service |
| 49 | (Placement) Square is an example of a session store overloaded | Store heading | W | The post does not say the Redis held sessions. The page's ledger admits it; the body does not. Add the sentence beside the case or retitle the section |
| 50 | GitHub 2021: reused object, background thread, another user's cookie, thread removed, reuse stopped, sessions before a cut-off ended | Reaches another | S | Both GitHub posts, March 2021 |
| 51 | Idle and fixed expiry on the server, delete at sign-out; deleting the cookie does not kill a copied ID | Copied | S | OWASP, Session Expiration: server-side invalidation is mandatory |
| 52 | Slack 2023: channel servers stateful, hashing, replaced in under 20 s with slower delivery | Deeper | S | Slack: consistent hashing; new server ready in under 20 s |
| 53 | (Rule) Slack and McCaffrey's cases are question 2, a copy pinned for speed | Deeper | OI | Does not hold as written. Neither source calls all of it a copy (McCaffrey's examples include Scuba, an in-memory database; Slack also has connection-holding servers, which are question 1). Limit it: "where the memory is only a copy" |
| 54 | 2015 talk, per InfoQ: reason is lower latency; costs unbounded memory, reloading after crash or release | Deeper | W | InfoQ names data locality and latency, **higher availability and stronger consistency**; pitfalls also include long garbage-collector pauses. Say "among the reasons" |
| 55 | 2004 store wrote to three machines, waited for two, one could die; sessions need less than a database: one user, one key | Deeper | S | Ling 3.2 (W = 3, WQ = 2) and section 2. "That is building a database of a kind" and the two-tabs caveat are own reasoning, unlisted |
| 56 | Django can write database and cache, read cache first; decide what sign-out does or the copy keeps the session alive | Deeper | W | First part supported. In Django's `cached_db.py`, delete and logout remove the cached copy too (checker read the `stable/6.1.x` branch of Django's repository). Say Django handles sign-out, but rows deleted by other means, such as SQL, stay live in the cache |
| 57 | localStorage outlasts the browser, need not be encrypted at rest | Deeper | S | OWASP, localStorage, Duration and Offline Access. OWASP also says never to put session IDs or tokens there, which is stronger and worth stating |
| 58 | Step 45 is where to draw service lines | Deeper | S | `topic-map.json`. That page is not yet published |
| 59 | Self-check answers 1 to 3 | Check yourself | S | 2 rests on Django and Rails replay text; 1 and 3 follow the page |
| 60 | Picks: Twelve-Factor read in full; Django in part; GitHub in full, about 11 minutes | Read next | S | GitHub's page itself shows 11 minutes; other times labelled as estimates |
| 61 | Python run on 3.14, SQL on PostgreSQL 16 | Own reasoning | CNV | No record in `research/where-state-lives/`; checker did not run code. Log the runs or remove |
| 62 | Sources table: dates and versions | Ledger | W | Microsoft Caching guidance shows "Last updated on 2026-06-12", not undated. Twelve-Factor shows last updated 2017. Other years match |

## Ledger findings

- Access levels match the research log. No video is implied to have been
  watched.
- One claim rests on a `secondary summary` alone (McCaffrey, claim 54). It is
  labelled in the body and the ledger. The research log also records her
  slides as read in part; the page does not use them.
- "Storing a hash of the session ID is common practice, not taken from a page
  we read" undersells the source: OWASP, already listed, has a passage on it
  (checker read it, under Server-Side Session Token Storage). Cite it and add
  to OWASP's "Used for".
- The "ours" list omits: state outside the four questions and "a database of a
  kind"; the two-tabs caveat; the Slack and McCaffrey mapping to question 2;
  the failure defences (limit retries, share nothing, move connections a few
  at a time, end sessions in bulk); the database rule under "A machine dies".
- Design to scale out, "full text read", updated 2024-09-23: matches.
- No copied passages or figures noticed. Incidents are all first-party
  (GitHub, Square, Mezmo, Asana).
- Robots files of the cited hosts were checked: none refuses this client for
  the paths used. `asana.com` and `developer.squareup.com` name AI clients but
  disallow only other folders. No unauthorised copy is used.

## Link findings

All external links returned 200, including the RFC HTML pages. Internal page
and image links resolve. Link texts: see claim 3.

## Not checked

- The code was not executed (checker may only download and extract text).
- Figures in the sources, including Ling's Figure 14, were not seen.
