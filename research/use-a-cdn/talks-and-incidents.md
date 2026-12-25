# Research notes: "What belongs at the edge? Using a CDN" (talks and incidents)

Researcher pass over conference talks and first-party incident reports for step 31 of the path
(slug `use-a-cdn`), a decision page: when to put a content delivery network (CDN) in front of a
service, for which responses, and what the team takes on by doing so. Written sources are in the
companion file `written-sources.md`; its IDs (W-rows) are used here for cross-reference. Date of
access for every URL: 2026-12-25.

**The honest limit.** I cannot watch or listen to anything. No talk below was watched. The
strongest level a talk reaches here is a read of the official transcript, and where I read only
part of a transcript the level is `partial read` and the row says which part.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name, and its text (through `w3m`) was read directly, not through
a summarising tool. Web searches were used only to find candidates; nothing is cited from a search
digest. Screenshots, graphs and embedded video did not survive text extraction and nothing that
lives only in a picture is cited.

**Robots files** were read first for every host.

- No rule against AI clients and no rule against the paths used: `www.infoq.com`,
  `www.usenix.org`, `www.fastly.com`, `store.steampowered.com` (its disallow lines cover account
  and share paths; the news post is not among them), `blog.zulip.com` (a sitemap line only),
  `blog.rubygems.org`, `insidegovuk.blog.gov.uk`.
- `blog.cloudflare.com` and `blog.railway.com` carry content signals set to yes for search, AI
  input and AI training. Not a refusal.
- **Refused, and not read:** `www.loom.com` disallows a named AI client for the whole site, so its
  March 2023 incident update was not fetched (X2). `www.klarna.com` has no rule against the path
  but answered 403 to the page request; not retried (X1). `www.akamai.com` answered 403 to the
  robots request (X3). Fastly's status site answered 403 to the robots request (X4).

Tags:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory. Supports nothing on the page.
- `[derived]`: my own inference from verified inputs.

Lines beginning **Check quote** are short extracts (under 25 words) for the fact checker. They are
for checking, not for the page.

**Not repeated from earlier steps.** `research/add-a-cache/talks-and-incidents.md` already holds
Kyle Lexmond's SREcon23 talk about a CDN that stayed down after its trigger was removed (slides
read there). It was not re-opened; it is listed below as T5 so the writer knows it exists.
`research/load-balancing/` holds Cloudflare's edge load balancer; `research/blob-storage/` holds
two Cloudflare storage incidents. None of those is repeated.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read` in this
file: I1 to I10, T1, T2.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event | Year | URL | Length | Access | How read |
|---|---|---|---|---|---|---|---|---|
| T1 | Living on the Edge: Running Code and Serving Data with Edge Services | Erica Pisani (Netlify, per the page) | QCon New York 2023, published by InfoQ | page dated 2023-11-21 | https://www.infoq.com/presentations/edge-performance/ | 32:07 (stated on the page) | `partial read` | Raw text of the official transcript: from the start through the third worked example (about the first half), then the "What are the limits of the edge?" section. The middle section on databases at the edge was scanned, not read. Tier 2. Video not watched. |
| T2 | GraphQL Caching on the Edge | Max Stoiber (co-founder of GraphCDN, per the page) | QCon Plus, published by InfoQ | page dated 2022-10-06 | https://www.infoq.com/presentations/graphql-cache-edge/ | 38:24 (stated on the page) | `partial read` | Raw text of the official transcript: the sections on authorisation at the edge, global cache purging and the choice of Fastly, and the key takeaway. The first half (GraphQL client caches) was scanned only. Tier 2; the speaker sells an edge cache, so it is a vendor's view. Video not watched. |
| T3 | Case Study: Lessons Learned from Our First Worldwide Outage | Yoav Cohen (Imperva Incapsula) | USENIX SREcon17 Europe/Middle East/Africa, Dublin | 2017-08-31 | https://www.usenix.org/conference/srecon17europe/program/presentation/cohen | 55-minute slot (10:50 to 11:45, per the page) | `abstract only` | Raw text of the talk page. Slides exist but were not opened. |
| T4 | Caching the Uncacheable | Hooman Beheshti (Fastly) | Velocity New York 2014 | 2014 | Fastly's post about the talk: https://www.fastly.com/blog/caching-uncacheable-hooman-beheshtis-talk-velocity-nyc-2014 | not stated | `abstract only` | Raw text of the company's short description of the talk and its three bullet points. Slides (hosted elsewhere) not opened. |
| T5 | We're Still Down: A Metastable Failure Tale | Kyle Lexmond | USENIX SREcon23 Americas | 2023 | https://www.usenix.org/conference/srecon23americas/presentation/lexmond | see earlier notes | not opened this session | Read as slides for step 16's sibling page; see `research/add-a-cache/talks-and-incidents.md`, T7. Nothing new is claimed from it here. |

### First-party incident reports

All tier 1: each is written by the organisation that had the incident.

| ID | Title | Author, organisation | Date | URL | Access | How read |
|---|---|---|---|---|---|---|
| I1 | Update on Christmas Issues | Valve | 2015-12-30 | https://store.steampowered.com/news/19852/ (redirects to the same host's `/oldnews/19852`) | `full text read` | Whole post, raw text. |
| I2 | March 18 Zulip Cloud security incident | Tim Abbott (Zulip) | 2021-03-20 | https://blog.zulip.com/2021/03/20/zulip-cloud-security-incident/ | `full text read` | Whole post, raw text. The page states a 12-minute read. One screenshot not seen. |
| I3 | Incident Report: March 30th, 2026: Authenticated user data cached | Jacob Cooper (Railway) | 2026-03-30 | https://blog.railway.com/p/incident-report-march-30-2026-accidental-cdn-caching | `full text read` | Whole post, raw text. The post says it was edited after first publication. |
| I4 | Security advisory: Possible leak of legacy API keys via improper cache configuration | Colby Swandale (RubyGems.org, Ruby Central) | 2026-07-22 | https://blog.rubygems.org/2026/07/22/security-advisory-legacy-api-key-leak.html | `partial read` | Summary, "Who is affected", "Technical detail", "Impact and its limits" (first part), "Why we didn't detect this before", "The fix", start of "Remediation". The tail on CI breakage and timeline was not read. |
| I5 | Summary of June 8 outage | Nick Rockwell (Fastly) | 2021-06-08 | https://www.fastly.com/blog/summary-of-june-8-outage | `partial read` | Summary, timeline, "Where do we go from here", start of the conclusion. All but the closing lines. |
| I6 | Incident report: GOV.UK outage on 8 June 2021 | GOV.UK support team (Government Digital Service) | 2021-06-11 | https://insidegovuk.blog.gov.uk/2021/06/11/incident-report-gov-uk-outage-on-8-june-2021/ | `full text read` | Whole post, raw text. One screenshot of the error page not seen (its caption was). |
| I7 | Incident report: GOV.UK outages | Tim Blair, Graham Pengelly (Government Digital Service) | 2018-01-08 | https://insidegovuk.blog.gov.uk/2018/01/08/incident-report-gov-uk-outages/ | `full text read` | Whole post, raw text. |
| I8 | Incident report on memory leak caused by Cloudflare parser bug | John Graham-Cumming (Cloudflare) | 2017-02-23 | https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/ | `partial read` | Opening summary; the paragraphs on what leaked and on search-engine caches. The parser internals and timeline were skimmed. The page states a 16-minute read. |
| I9 | Details of the Cloudflare outage on July 2, 2019 | John Graham-Cumming (Cloudflare) | 2019-07-12 | https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ | `partial read` | "The events of July 2" and the start of "What happened", plus the lines giving the 14:07, 14:09 and 14:52 times. The appendix on regular expressions was not read. The page states a 23-minute read. |
| I10 | Cloudflare outage on November 18, 2025 | Matthew Prince (Cloudflare) | 2025-11-18 | https://blog.cloudflare.com/18-november-2025-outage/ | `partial read` | Opening summary and the first part of "The outage". The page states a 12-minute read. |

### Discarded or failed candidates

| ID | Candidate | What happened |
|---|---|---|
| X1 | Klarna, "May 27 incident report" (2021; users of its app saw other users' data) | The page answered 403. Not retried, no other copy sought. `could not access`. Whether a cache was the mechanism is therefore not established here, and nothing about it may be claimed. |
| X2 | Loom, "March 7 incident update" (2023) | Not fetched: the site's robots file disallows a named AI client for the whole site. `could not access`. A search result described it as session cookies cached by a CDN; that description is not evidence and supports nothing. |
| X3 | Akamai's statement on its 22 July 2021 outage | Not fetched: the host answered 403 to the robots request. `could not access`. |
| X4 | Fastly's status page entry for 8 June 2021 | Not fetched: the status host answered 403 to the robots request. I5 covers the same event. |
| X5 | Yeshwenth Jayaraman, "Resiliency Practices in Netflix Global Content Delivery Network (CDN)", SREcon20 Americas West | The USENIX talk page answered 403. Not retried. `could not access`. Not recommended. |
| X6 | Third-party write-ups of the RubyGems and Railway incidents | Seen in search results only. Not opened: the first-party reports (I3, I4) were available. |
| X7 | Educational video channels | None searched for and none recommended: no video on this topic was confirmed from an official page this session. |

---

## 2. What each accessed talk teaches

### T1. Pisani, QCon New York 2023 (official transcript, partial)

- Her definition of the edge: datacentres that sit outside a cloud provider's regions and
  availability zones, far more numerous than regions, and the first place a user's request lands.
  If the edge can answer in full, the origin is never asked; if not, the edge forwards, and may
  store the answer for the next user nearby. `[verified: read in source]`
- The first user pays: the cost of caching a shared response at the edge is one slow first request
  to the origin and back. `[verified: read in source]`
- Her repeated rule: prefer caching general responses over personalised ones. The more a response
  depends on who asks, the more often the edge must go to the origin. `[verified: read in source]`
- Her rule of thumb for distance, given as something she was told as a junior engineer and not as a
  measurement: a responsive request is under 300 ms, and each trip across an ocean adds about
  150 ms. `[verified: read in source]` It is hearsay inside the talk; the page should not present
  it as data.
- Limits she names: edge locations have smaller caches than an origin (regional edge caches ease
  this); code at the edge has less processor time; it integrates with fewer cloud services; and
  running things at the edge is expensive compared with the origin, so choose what moves there.
  `[verified: read in source]`
  **Check quote:** "Edge locations also have smaller caches than the origin."
- An edge function that calls a distant backend several times can be slower than running near the
  backend. `[verified: read in source]` This belongs to edge compute, which is beyond this page; it
  marks the boundary.

### T2. Stoiber, QCon Plus (official transcript, partial)

- A cache in a browser never has to think about who is asking, because only one person uses it. A
  cache at the edge serves many users, so storing a response under the query alone would hand one
  user's data to everyone. `[verified: read in source]`
- His fix for an authenticated API: put the authorisation token, whether it arrives in a header or
  a cookie, into the cache key, so each user gets their own entry. `[verified: read in source]`
  Note for the writer: that makes the edge cache per-user. It is safe, and it helps only a user who
  repeats their own requests. `[derived]`; compare W21 on per-user key parts ruining hit rates.
- Purging has to be global: a change purged in one location and not the others leaves stale data
  elsewhere. `[verified: read in source]`
- He states that Fastly can purge tagged responses worldwide "within 150 milliseconds". This is a
  customer repeating a vendor figure in a talk, with no measurement shown. `[verified: read in
  source]` that he says it; the number itself is not verified against a Fastly source (see
  `written-sources.md`, 2.5).
- His argument: the faster the purge, the more can be cached, because a long lifetime no longer
  means long staleness. `[verified: read in source]` Same idea as web.dev's "hold-till-told" (W28).
- The results reported in the talk's first half (a customer's load reduction) were seen only while
  scanning and in a search digest; they are not cited.

### T3. Cohen, SREcon17 (abstract only)

- The abstract says a worldwide outage at a CDN and security provider on 10 March of the previous
  year came from a three-year-old dormant bug in its rule-processing code, affected thousands of
  sites, and led to a new system for rolling customer configuration out quickly but safely.
  `[verified: read in source]` (abstract). Supports no detailed claim. Its pattern matches I5 and
  I9: a provider-wide failure triggered by configuration reaching every server at once.
  `[derived]`

### T4. Beheshti, Velocity 2014 (abstract only)

- Fastly's description: CDNs were long used only for static objects because of problems with
  invalidation, staleness and visibility; the talk argues that instant purging and real-time logs
  let dynamic content be cached too. `[verified: read in source]` (the company's description of
  its own speaker's talk). Supports no claim beyond "this argument is made".

---

## 3. Real incidents

Two kinds. First, a CDN or its configuration stored a response meant for one user and served it to
another (I1 to I4), plus one case of an edge provider's own software leaking between customers
(I8). Second, the CDN was down and so were the sites behind it (I5 to I7, I9, I10).

### I1. Steam store, 25 December 2015: a caching rule deployed during an attack

- **What happened.** For about an hour and a half (11:50 to 13:20 Pacific time) some users saw
  store pages generated for other users. Valve says requests from about 34,000 users that contained
  sensitive information may have been shown to others. `[verified: read in source]`
- **What was exposed.** Depending on the page: billing address, the last four digits of a phone
  number, purchase history, the last two digits of a card number, e-mail address. Not full card
  numbers or passwords, and nothing that allowed acting as the other user.
  `[verified: read in source]`
- **Mechanism.** The store was under a denial-of-service attack, with traffic 2,000% above the
  sale-period average. Caching rules were deployed with a caching partner to shield the origin. A
  second rule set, deployed during a second wave, wrongly cached traffic for logged-in users.
  Results ranged from the front page in the wrong language to another user's account page.
  `[verified: read in source]`
  **Check quote:** "a second caching configuration was deployed that incorrectly cached web traffic
  for authenticated users".
- **Fix.** The store was taken offline, a new configuration deployed, and it stayed down until
  every configuration had been reviewed and the partner confirmed all edge copies were purged.
  `[verified: read in source]`
- **For the page.** The change was made in a hurry, under attack, in the CDN's configuration and
  not the application. The remedy required the site to be down until a purge was confirmed
  everywhere. `[derived]`

### I2. Zulip Cloud, 18 March 2021: switching on a CDN with near-default settings

- **What happened.** Zulip moved all traffic behind Amazon CloudFront at 17:51 Pacific time to
  improve performance for international users. The first wrong response was logged at 17:53. The
  change was reverted at 18:20. `[verified: read in source]`
- **Impact, from their logs.** 149 times a user opening the web app received another user's data
  (26 users' data was served to others); those saw a broken read-only interface showing stream
  names, user names and other metadata, not message content. 236 times a message-history response
  went to the wrong client, and 3,175 times a small real-time update did; Zulip believes neither
  was visible to users. Zulip logged out affected sessions at 21:14. `[verified: read in source]`
- **Mechanism, two parts.** Zulip's responses carried `Cache-Control: max-age=0, no-cache,
  no-store, must-revalidate, private`, an `Expires` equal to the current date, and
  `Vary: Cookie, Accept-Language`.
  (1) CloudFront does not use `Vary` to decide what to share; it uses its own configured cache key,
  which by default ignores cookies. The policy Zulip chose forwarded cookies to the origin but did
  not put them in the key.
  (2) CloudFront normally respects `no-cache`, with an exception when many requests for the same
  object arrive together. Zulip holds some requests open on purpose while waiting for new messages;
  CloudFront treated a batch of these as simultaneous requests for one object and gave them all the
  same response. `[verified: read in source]`
  **Check quote:** "It is absolutely our error in not configuring CloudFront correctly".
- **Why rollback was slow.** The revert was a DNS change. Despite a 60-second lifetime on the DNS
  record, some clients kept connecting to the CDN for hours. Purging the CDN at 18:41 did not end
  it, because those clients were still reaching the misconfigured CDN; the fix that held was
  reconfiguring the CDN itself at 18:46 so it honoured the headers. Redirects, which carried no
  `Cache-Control` at all, stayed cached until a final purge at 22:49. `[verified: read in source]`
- **Their own judgement.** The fault depended on load and timing, which limited the damage and also
  made it hard to catch before release and hard to debug afterwards. `[verified: read in source]`
- **Also in this post, useful for the benefit side.** Zulip's servers were on the US east coast;
  it says a cached response from a nearby edge can be about a full second faster in much of Asia,
  and that the CDN's network helps even for requests it should not cache.
  `[verified: read in source]` An operator's statement, no measurement shown.
- **Caution on dating.** This is CloudFront's behaviour as Zulip described it in March 2021. The
  current CloudFront documentation describes request collapsing and ways to prevent it (W18). The
  page should date the account and not state it as today's behaviour. `[derived]`

### I3. Railway, 30 March 2026: caching switched on for domains that had it off

- **What happened.** Between 10:42 and 11:34 UTC (52 minutes) a configuration update to Railway's
  CDN provider enabled caching on domains whose owners had CDN caching turned off. Railway is a
  hosting platform, so the affected applications were its customers'. About 0.05% of the domains
  with CDN disabled were affected. Cached responses may have been served to users other than the
  one who made the request. `[verified: read in source]`
- **Mechanism.** The update was meant to enable surrogate keys so assets could be cached per
  domain. It also enabled caching where it was meant to be off. Origin `Cache-Control` headers were
  respected where present, and `Set-Cookie` headers were not stored, but most GET responses with no
  caching headers were cached by default. `[verified: read in source]`
  **Check quote:** "most GET responses without explicit cache headers were cached by default during
  this window".
- **Timeline.** First sign at 11:14 from internal information and user reports, 32 minutes after
  the change; fully reverted and everything purged at 11:34. `[verified: read in source]`
- **Fix going forward.** Tests of correct and incorrect caching behaviour before production, and
  CDN changes rolled out in stages over hours. `[verified: read in source]`
- **For the page.** The applications that were safe were those whose responses said explicitly how
  they may be cached. A response that says nothing is at the mercy of whatever default sits in
  front of it. `[derived]` from the report and from W24.

### I4. RubyGems.org, disclosed 22 July 2026: an API key cached at the edge for up to an hour

- **What happened.** An older sign-in endpoint created a new API key and returned it in the
  response body. The CDN stored a successful response and served the same key to later callers at
  the same edge location for up to an hour, without checking their credentials. One user could
  receive another's key with no attacker involved; an anonymous caller could also poll the endpoint
  for whatever was cached. `[verified: read in source]`
- **Mechanism, as a chain.** The endpoint authenticates with HTTP Basic. The standard client asks
  for a compressed response. With compression on, the application's middleware could not compute a
  validator for the body and fell back to a bare `Cache-Control: no-cache`, with no `private` and
  no `Set-Cookie`. With only that, and no `Vary: Authorization`, the CDN (Fastly) cached the
  response under a shared key. `[verified: read in source]`
  **Check quote:** "the bug is conditional on Accept-Encoding: gzip".
- **Why it was missed.** A plain command-line request, which does not ask for compression, got
  `Cache-Control: private, must-revalidate` and looked correct. Only the real client's path was
  cacheable. The application-side trigger dates from October 2016; the report assumes the endpoint
  was exploitable for most of roughly nine years. `[verified: read in source]`
- **Scope.** At disclosure 18% of sign-ins through the command-line tool still came from affected
  client versions; before December 2020 it was every client. Logs covered only a recent window and
  showed no misuse; because that could not rule misuse out, every key of the affected kind was
  revoked. `[verified: read in source]`
- **Fix (deployed 9 July 2026).** The response now sends `Cache-Control: private, no-store`,
  `Surrogate-Control: max-age=0`, and adds `Authorization` to `Vary`, on this and the other
  authenticated API endpoints. The cached objects were purged before keys were re-issued, so new
  keys could not be cached the same way. `[verified: read in source]`
- **For the page.** Three lessons the report itself draws or shows: test with the headers real
  clients send; mark authenticated responses `private, no-store` explicitly and do not rely on a
  framework's default; purge before rotating a leaked secret. `[derived]` from the report.
- **Open point.** The standard forbids a shared cache from reusing a response to a request with
  `Authorization` unless the response permits it (W1, section 3.5). The report does not say whether
  the CDN's default or the service's own configuration set that rule aside. Not established.

### I5. Fastly, 8 June 2021: a provider-wide outage

- **What happened.** A software deployment begun on 12 May contained a bug that a particular,
  valid customer configuration could trigger. On 8 June a customer pushed such a configuration and
  85% of Fastly's network returned errors. `[verified: read in source]`
- **Timeline (UTC).** 09:47 onset; 09:48 detected; 10:27 the configuration identified; 10:36
  services began to recover; 11:00 most recovered; 12:35 mitigated; 17:25 fix began deploying.
  Fastly's summary: detected within one minute, and 95% of the network normal within 49 minutes.
  `[verified: read in source]`
  **Check quote:** "which caused 85% of our network to return errors".
- **For the page.** The trigger was one customer's valid change, and the effect reached everyone
  else's sites. A team behind a CDN shares fate with every other customer's configuration.
  `[derived]`

### I6. GOV.UK, 8 June 2021: the customer's side of I5

- **What happened.** For less than an hour, visitors to GOV.UK saw a 503 error page generated by
  the CDN, which the team could not control or word. Detected 4 minutes after it began.
  `[verified: read in source]`
- **Why the whole site went.** GOV.UK's own explanation: the CDN sits at the edge of the network,
  so when it breaks the whole site is down; they call it a potential single point of failure.
  `[verified: read in source]`
  **Check quote:** "Because CDNs have to sit at the \"edge\" of the network, when they break the
  whole website goes down."
- **The prepared plan.** A secondary CDN is kept always on, normally with no traffic. Switching to
  it means degraded service (search and location-based features do not work well), so the plan is
  to wait 15 minutes to see whether the primary recovers, then fail over by changing DNS records
  with code prepared in advance. `[verified: read in source]`
- **How it went.** After 15 minutes with no change they started the failover. DNS changes take
  time; within 30 minutes traffic was beginning to move, by which point the primary was recovering,
  and after a few minutes of watching they switched back. `[verified: read in source]`
- **Numbers and benefit in the same post.** Roughly 93% of requests to GOV.UK are served from the
  CDN's cache; the CDN is also set to serve static fallback copies of pages if GOV.UK's own
  infrastructure fails. `[verified: read in source]`
- **For the page.** Even a team that had a second CDN ready did not get users onto it before the
  first recovered, because the switch is DNS. A fallback shortens a long outage; it does not remove
  a short one. `[derived]`

### I7. GOV.UK, 28 June 2017 (reported January 2018): an earlier CDN outage

- **What happened.** For about 25 minutes (14:55 to 15:20) the site was slow or intermittently
  unavailable for some users, who saw a 503 error. The cause was a global outage at the CDN
  provider, resolved by the provider. `[verified: read in source]`
- **What they decided.** To evaluate switching to another CDN at short notice. They had considered
  running several providers but found it complicated by their reliance on vendor-specific features,
  such as A/B testing. `[verified: read in source]`
- **The other half of the same post** is the reverse case: on 3 August 2017 the hosting provider
  failed for 37 minutes and the CDN served static mirror copies, so most content stayed available.
  The CDN was the dependency that failed in June and the thing that kept the site up in August.
  `[verified: read in source]`

### I8. Cloudflare, February 2017: memory leaked between customers' responses

- **What happened.** A bug in an HTML parser running on Cloudflare's edge servers read past the end
  of a buffer and returned memory in HTTP responses. That memory could hold other customers' data:
  cookies, authentication tokens, request bodies. Some of those responses were then stored by
  search engines' caches. `[verified: read in source]`
- **Scale, per Cloudflare.** At its worst (13 to 18 February) about 1 in every 3,300,000 requests
  through Cloudflare could have leaked memory. Search engines helped find and remove 770 distinct
  addresses, across 161 domains, whose cached copies held leaked memory. Customers' TLS private
  keys were not leaked. `[verified: read in source]`
- **Response.** A first mitigation 47 minutes after the report, by switching off one feature
  globally; complete in under 7 hours. `[verified: read in source]`
- **For the page.** This is not a caching mistake by a customer. It shows the wider thing a team
  takes on: the CDN ends the TLS connection, so it sees every request and response in the clear,
  and a bug in its software can expose one customer's traffic to another's visitors. `[derived]`

### I9. Cloudflare, 2 July 2019: one rule, every server

- **What happened.** A new firewall rule deployed worldwide contained a regular expression that
  consumed all processor time on the cores handling web traffic. Cloudflare's proxying, CDN and
  firewall functions went down; visitors to sites behind it saw 502 errors. Cloudflare gives the
  duration as 27 minutes. `[verified: read in source]`
- **Timeline (UTC).** Rule deployed 13:42; first alert three minutes later; firewall feature
  switched off globally at 14:07; traffic normal by 14:09. `[verified: read in source]`
- **For the page.** Same shape as I5: a change pushed everywhere at once. `[derived]`

### I10. Cloudflare, 18 November 2025: a configuration file that doubled in size

- **What happened.** From 11:20 UTC Cloudflare's network failed to deliver core traffic; visitors
  saw an error page from Cloudflare. A change to database permissions caused a generated
  configuration file for one of its products to double in size; the file was distributed to all
  machines, exceeded a size limit in the traffic-routing software, and that software failed.
  `[verified: read in source]`
- **Duration.** Core traffic was largely flowing by 14:30; all systems normal at 17:06. The first
  diagnosis, a large attack, was wrong. `[verified: read in source]`
- **For the page.** Roughly three hours for a large part of the web's sites, with nothing the
  customers could change. `[derived]` from the times given.

---

## 4. Numbers

| Number | Context | Source | Date | Verified how |
|---|---|---|---|---|
| About 34,000 users; 11:50 to 13:20 Pacific | Steam store pages possibly shown to other users | I1 | 2015-12-25 | raw text |
| 2,000% | Traffic to the Steam store during the attack, against the average during the sale | I1 | 2015 | raw text |
| 2 minutes | From Zulip enabling the CDN (17:51) to the first affected user (17:53) | I2 | 2021-03-18 | raw text; the difference is `[derived]` |
| 29 minutes; about 5 hours | Zulip: enable to revert (17:51 to 18:20); enable to final purge (22:49) | I2 | 2021 | times in raw text; differences `[derived]` |
| 149; 26; 236; 3,175 | Zulip: wrong-user page loads; users whose data was served; wrong message-history responses; wrong event responses | I2 | 2021 | raw text |
| 60 seconds | Lifetime on Zulip's DNS record, which did not stop clients reaching the CDN for hours | I2 | 2021 | raw text |
| About a full second | Zulip's statement of how much faster an edge response can be in much of Asia, origin on the US east coast | I2 | 2021 | raw text; no measurement shown |
| 52 minutes; about 0.05% of domains with CDN off | Railway's accidental caching window and scope | I3 | 2026-03-30 | raw text |
| 32 minutes | Railway: change (10:42) to first sign (11:14) | I3 | 2026 | times in raw text; difference `[derived]` |
| Up to an hour | How long RubyGems' CDN served one cached API key | I4 | disclosed 2026-07-22 | raw text |
| Roughly nine years; 18% | RubyGems: how long the fault may have existed; share of sign-ins still using the affected path | I4 | 2026 | raw text |
| 85%; 1 minute; 49 minutes | Fastly: share of network returning errors; time to detect; time until 95% of the network was normal | I5 | 2021-06-08 | raw text |
| 4 minutes; 15 minutes; within 30 minutes; under an hour | GOV.UK: time to detect; planned wait before failover; time to deploy the DNS change; total outage | I6 | 2021-06-08 | raw text |
| Roughly 93% | Share of GOV.UK requests served from the CDN's cache | I6 | 2021 | raw text |
| About 25 minutes; 37 minutes | GOV.UK 2017: CDN outage; hosting outage during which the CDN served mirrors | I7 | 2017 | times in raw text; durations `[derived]` |
| 1 in 3,300,000 requests; 770 addresses; 161 domains; 47 minutes; under 7 hours | Cloudflare 2017 memory leak: peak rate; cached leaks found in search engines; first mitigation; full fix | I8 | 2017-02 | raw text |
| 27 minutes | Cloudflare's stated outage duration | I9 | 2019-07-02 | raw text |
| 11:20 to about 14:30, fully normal 17:06 (UTC) | Cloudflare outage | I10 | 2025-11-18 | raw text |
| 32:07; 38:24 | Lengths of T1 and T2 as stated on their InfoQ pages | T1, T2 | - | raw text |
| "Within 150 milliseconds" | Fastly global purge, as asserted by a customer in a talk | T2 | page dated 2022 | raw text of transcript; **not verified against a Fastly source. Re-check before use.** |
| Under 300 ms; about 150 ms per ocean crossing | A rule of thumb the speaker was told | T1 | 2023 | raw text of transcript; hearsay, not for the page as data |

---

## 5. Watch or read next

None of the talks was watched. Each recommendation rests on the text named.

**Beginner friendly**

1. **GOV.UK, "Incident report: GOV.UK outage on 8 June 2021"** (I6). A short post, read in full.
   Explains in plain words what a CDN is, why GOV.UK uses one, what happens when it fails and what
   a fallback plan looks like in practice.
2. **Erica Pisani, "Living on the Edge"**, QCon New York 2023 (T1). 32:07 per the page; official
   transcript on the page, read in part. A from-zero explanation of what the edge is and where it
   sits in a request, with the speaker's own list of its limits. More about code at the edge than
   about caching headers.
3. **Valve, "Update on Christmas Issues"** (I1). Very short, read in full. The simplest real
   example of a CDN rule serving one user's page to another.

**Senior**

4. **Tim Abbott, "March 18 Zulip Cloud security incident"** (I2). The page states a 12-minute read;
   read in full. The most instructive single source found: correct headers at the origin, a
   near-default CDN configuration, and a leak that depended on load.
5. **RubyGems.org, "Security advisory: Possible leak of legacy API keys via improper cache
   configuration"** (I4). Read in most part. A five-step chain from a compression setting to a
   secret cached at the edge, undetected for years.
6. **Max Stoiber, "GraphQL Caching on the Edge"**, QCon Plus (T2). 38:24 per the page; official
   transcript on the page, read in part. How an authenticated API can be cached at the edge and
   what that requires of the cache key and of purging. The speaker sells such a product.

---

## 6. Open items for the fact checker

1. **I2 and current CloudFront behaviour.** Zulip's account is from 2021. Compare with W18 (current
   docs on request collapsing). The page must date the account.
2. **I4's open point.** Whether Fastly reuses responses to requests carrying `Authorization` by
   default is not established by anything read. The page should say only what the advisory says.
3. **T2's "150 milliseconds".** A customer's assertion. Fastly's own pages read this session (W25,
   W27) give no such figure.
4. **T1's 300 ms and 150 ms.** Hearsay within the talk. Not data.
5. **I3 was edited after publication** (the post says so, and its title differs from its address).
   Re-read before quoting.
6. **I8's relevance.** It is a provider software bug, not a caching misconfiguration. If the page
   uses it, it should be for "the CDN sees your traffic in the clear", not for "caches leak".
7. **Durations marked `[derived]`** in the numbers table are my subtraction of times stated in the
   sources.
8. **T1, T2 levels.** Both are `partial read`, not `transcript read`: I did not read either
   transcript end to end. A reviewer who reads the whole transcript may raise the level.
9. **T3, T4** are `abstract only` and support no claim.

## Could not source

- **Klarna (2021) and Loom (2023)**: both refused (X1, X2). No claim about either.
- **Akamai's 2021 outage**: host refused (X3).
- **A first-party report of a CDN bill shock or cost overrun.** None found.
- **A first-party report of a purge that failed or arrived late and caused harm.** None found. I1
  and I2 show purges that had to be confirmed or repeated, which is the nearest evidence.
- **A talk with a full official transcript that is squarely about deciding what to cache at a
  CDN.** Not found. T1 and T2 are adjacent.
- **A first-party account of a team that chose not to use a CDN, or removed one.** None found.
