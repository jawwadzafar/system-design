# Research notes: "Where does state live?" (written sources)

Step 46 (slug `where-state-lives`), a decision page. Talks and incidents are in
`talks-and-incidents.md`. Date of access for every URL: 2026-12-26.

**Question.** Where should sessions and other between-request state live: in process memory, on the
client, in a shared store or in the database; and when is sticky routing acceptable?

**Held already, not repeated:** how balancers choose and what stickiness does to them
(`research/load-balancing/`); stateless tiers and scaling out (`research/scale-up-or-out/`).

**How read.** One plain `curl` request per page under its default client name; HTML through `w3m`,
the paper through `pdftotext`. Redirects followed by hand. Robots files of the hosts were checked
first. Nothing is cited from a search digest. "Partial read" names the part read; mostly passages
located by searching the page text.

## 1. Source access log

| ID | Source | Year | URL | Access | What was read |
|---|---|---|---|---|---|
| W1 | Ling, Kiciman, Fox, "Session State: Beyond Soft State", NSDI '04 (tier 1) | 2004 | https://www.usenix.org/legacy/publications/library/proceedings/nsdi04/tech/full_papers/ling/ling.pdf | partial read | Abstract, sections 1 to 3.2, parts of 3.5, section 6, start of 7. Figures not seen |
| W2 | Wiggins, The Twelve-Factor App, "Processes" | undated | https://12factor.net/processes | full text read | Whole page |
| W3 | AWS Well-Architected, REL05-BP06 "Make systems stateless where possible" | undated | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_stateless.html | full text read | Whole page. It carries a banner calling the whitepaper historical |
| W4 | Microsoft, "Design to scale out" | updated 2024-09-23 | https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out | full text read | Whole article |
| W5 | AWS, Application Load Balancer target group attributes | undated | https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html | partial read | Sticky sessions, deregistration delay |
| W6 | nginx, "Using nginx as HTTP load balancer" | undated | https://nginx.org/en/docs/http/load_balancing.html | partial read | Methods, session persistence |
| W7 | Kubernetes, "Virtual IPs and Service Proxies" | undated | https://kubernetes.io/docs/reference/networking/virtual-ips/ | partial read | Session affinity |
| W8 | Django 6.1, "How to use sessions" | 6.1 | https://docs.djangoproject.com/en/6.1/topics/http/sessions/ | partial read | Session engines: database, cache, cached database, file, cookie |
| W9 | Ruby on Rails Guides, "Securing Rails Applications" | undated | https://guides.rubyonrails.org/security.html | partial read | Sections 3.3 to 3.7 |
| W10 | OWASP, Session Management Cheat Sheet | undated | https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html | partial read | Session ID length, client-side storage, expiry |
| W11 | RFC 6265, HTTP cookies | 2011 | https://www.rfc-editor.org/rfc/rfc6265.html | partial read | Section 6.1 |
| W12 | RFC 7009, OAuth 2.0 Token Revocation | 2013 | https://www.rfc-editor.org/rfc/rfc7009.html | partial read | The implementation note on self-contained tokens and revocation |
| W13 | Redis, "Persistence" | current | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ | partial read | Loss windows of snapshots and the append-only file |
| W14 | Microsoft, "Caching guidance" | undated | https://learn.microsoft.com/en-us/azure/architecture/best-practices/caching | partial read | Private and shared caching, session state in Redis |

Fetched and not used: RFC 7519 and RFC 8725 (nothing quoted), AWS ElastiCache use cases, AWS load
balancer troubleshooting, Twelve-Factor "Concurrency" and "Disposability". Not tried this session:
Envoy session persistence, Google Cloud docs. Martin Fowler and Kleppmann's book: `model memory`,
support nothing.

## 2. Findings

### What it is and why
- A process is interchangeable only if nothing a later request needs is held in it. Twelve-Factor:
  processes share nothing; memory and disk serve only as a brief cache; anything lasting goes to a
  backing store, because another process may serve the next request and a restart wipes local state.
  W2 `[verified: read in source]`
- AWS gives the same aim: servers replaceable at will without an availability effect, and any
  resource able to serve any request. W3 `[verified: read in source]`
- State is moved, not removed: the stateless tier's work now depends on a stateful store, which needs
  its own availability and scaling. W1 sections 1 to 2 argue this; Azure says stateful parts are the
  likeliest bottleneck (W4). `[derived]`
- Session state has its own shape (W1 section 2): one user's, accessed serially, bounded lifetime,
  written whole, usually on every interaction; a key lookup suffices; no locking; yet it cannot be
  rebuilt from elsewhere without the user repeating steps. W1's access pattern is its own
  assumption: two browser tabs or parallel requests break "serial". First part
  `[verified: read in source]`, the tab caveat `[derived]`

### The options
1. **Process memory, with sticky routing.** Fast and simple; the user is tied to one server.
   - Mechanisms: balancer cookie or application cookie (W5); hashing the client address (nginx
     `ip_hash`, W6; Kubernetes `sessionAffinity: ClientIP`, default timeout 10800 s, W7).
     `[verified]`
   - AWS offers it for servers that keep state for continuity; the client must accept cookies. W5
     `[verified]`
   - With `ip_hash`, the same client goes to the same server except when it is unavailable. W6
     `[verified]` So the state on that server is then gone `[derived]`.
   - W1 section 2.1: pinning means balancing across users, not requests, and hot spots are harder to
     relieve. W4: a heavy user's traffic is not spread. `[verified]`
   - AWS: if the chosen target is unhealthy or deregistered, a new one is chosen. W5 `[verified]`
     The routing recovers; the memory does not `[derived]`.
   - WebSocket connections are sticky by nature. W5 `[verified]`
2. **On the client (signed or encrypted cookie, or self-contained token).**
   - No server lookup. Rails' default store is the cookie, encrypted by default. W9 `[verified]`
   - Size: browsers should allow at least 4096 bytes per cookie (W11, a minimum for browsers, not a
     cap); Rails and Django treat about 4 kB as the practical limit (W9, W8). `[verified]`
   - Signed is not secret: Django's cookie backend is signed, not encrypted, so the client can read
     it. W8 `[verified]`
   - No freshness: an old copy can be replayed, and logging out does not invalidate a copied cookie.
     W8, W9 `[verified]` Keep balances and credits out of it. W9 `[verified]`
   - Revoking a self-contained token at once needs some backend check; the usual alternative is short
     lifetimes with refresh. Cost of revocation is state plus communication. W12 `[verified]`
   - Key exposure or change ends every session. W9 `[verified]`
   - Web Storage: localStorage persists across browser sessions and need not be encrypted at rest.
     W10 `[verified]`
3. **Shared in-memory store, keyed by session ID.**
   - Any instance serves any user, no affinity needed. W14 `[verified]`; Twelve-Factor suggests a
     store with expiry such as Memcached or Redis (W2) `[verified]`.
   - It can lose data. Django warns a cache-only backend loses sessions on eviction or restart,
     logging users out, unless persistence is sufficient. W8 `[verified]`
   - Redis: snapshots can lose minutes; append-only file with the default once-a-second sync can lose
     about a second; syncing on every write is very slow. W13 `[verified]`
4. **Database.** Django's default. Durable and already run; faster stores exist. W8 `[verified]`
   - **Cached database (write-through):** writes go to database then cache, reads try cache first. W8
     `[verified]`
   - W1 section 2.1 says databases are more than session state needs and are hard to tune; a 2004
     argument, weigh accordingly. `[verified]`
5. **A replicated session store (W1's SSM):** write to several memory nodes, wait for some (3 written,
   2 awaited), id of the holders in the client's cookie. A research design, useful to show that
   "in memory" and "survives a restart" are compatible. `[verified]`

### Failure modes and defences
- Restart, deploy or scale-in drops in-memory sessions (W2; W1 section 6 for a real app). Defence:
  externalise, or drain: ALB waits 300 s by default for in-flight requests on deregistration (W5).
  Draining finishes requests, it does not move memory `[derived]`.
- Session store down means every request that needs a session fails: a new shared dependency.
  `[derived]`; see Square in the talks file.
- Stolen or stale session: enforce idle and absolute expiry on the server, invalidate on logout;
  deleting the cookie does not kill a copied ID. W10 `[verified]` Issue a new session ID at login.
  W9 `[verified]`
- A session ID needs at least 64 bits of entropy. W10 `[verified]`
- Local-memory cache for sessions in a multi-process server: not multi-process safe. W8 `[verified]`

## 3. Numbers

| Number | Conditions | Source |
|---|---|---|
| Session state typically 3 K to 200 K bytes | 2004, enterprise web apps; the paper cites its own reference 37 | W1 section 2 (second-hand) |
| Capacity 160 users in memory, 120 with disk or SSM; response 0.793 s, 1.72 s (disk), 0.863 s (SSM) | 2004, one Pentium III 700 MHz application server, 3 bricks, an email-by-phone app | W1 section 6 |
| 4096 bytes per cookie, 50 cookies per domain | Minimums browsers should support | W11 |
| 10800 s | Kubernetes default client-IP affinity timeout | W7 |
| 300 s; 7 days | ALB default deregistration delay; fixed expiry of its duration cookie | W5 |
| Idle timeout 2 to 5 min high-value, 15 to 30 min low-risk; absolute 4 to 8 h office use | OWASP's examples, not limits | W10 |

Derived, not measured: a 20 kB session, read and written on each request at 1000 requests per second,
is about 20 MB/s each way to the store; the same bytes cannot go in one cookie.

## 4. Disagreements and open questions
- Twelve-Factor says sticky sessions should never be used (W2); AWS, nginx and Kubernetes document
  them as a feature (W5 to W7). The page must give its own condition, labelled as judgement: e.g.
  live connections, or large per-user state that is costly to reload, with a plan for losing a node.
- "Stateless is always better" is too strong: see the stateful services in the talks file.
- Client state versus store is mostly about revocation and size, not speed. `[derived]`
- Not verified: current latency figures for a session lookup in any store. Give none.

## 5. Further reading picks
- Twelve-Factor "Processes" (2 min): the strict position.
- Django "How to use sessions" (15 min): the options side by side with their warnings.
- Rails security guide, section 3 (15 min): what goes wrong with client-side sessions.
- OWASP Session Management (30 min): expiry and ID rules.
- Ling and others, NSDI '04 (30 min, senior): what session state needs from a store.

## 6. For the fact checker
W1 section 6 numbers against Figure 14; the W3 historical banner; "default" claims for Django, Rails,
Kubernetes and ALB against current versions; W13 loss windows.

## 7. Run log: the page's SQL
2026-12-26, PostgreSQL 16.15 (local container). The page's current SQL, with `$1` run as a prepared
statement. Rows: fresh, stale (seen 5 min ago), idle (31 min), ended for user 7; one row for user 8.
- fresh: `SELECT` returns 7; `UPDATE 0`.
- stale: returns 7; `UPDATE 1`.
- idle and ended: no row; `UPDATE 0`.
- `DELETE ... WHERE user_id = 7`: `DELETE 4`; only user 8's row remains.
