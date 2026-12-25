# Research notes: "What belongs at the edge? Using a CDN" (written sources)

Researcher pass over written sources for step 31 of the path (slug `use-a-cdn`), a decision page:
when to put a content delivery network (CDN) in front of a service, for which responses, and what
the team takes on by doing so. Talks and first-party incident reports are in the companion file
`talks-and-incidents.md`; its IDs (T-rows, I-rows) are used here for cross-reference. Date of
access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`, RFCs as their plain-text files) was read directly, not through a summarising tool.
Seven web searches were used only to find candidates; nothing is cited from a search digest. Where
only part of a document was read the level is `partial read` and the row says which part. Diagrams
and charts did not survive text extraction, so nothing that lives only in a picture is cited. This
matters for W12 (its latency charts), W28 (its purge-latency plots), W30 (every chart; only figures
its prose states are used) and W32 (its graphs; only prose and the abstract are used).

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `www.rfc-editor.org`,
  `developer.mozilla.org`, `docs.aws.amazon.com` (its disallow lines cover old dated API folders),
  `aws.amazon.com`, `cloud.google.com` and `docs.cloud.google.com`, `www.fastly.com` (disallows a
  few unrelated folders), `web.dev`, `almanac.httparchive.org`, `www.usenix.org`,
  `portswigger.net`, `omergil.blogspot.com`, `docs.publishing.service.gov.uk`, `www.sigops.org`
  (a crawl delay only), `research.facebook.com`.
- `developers.cloudflare.com` and `blog.cloudflare.com` carry content signals set to yes for
  search, AI input and AI training. Not a refusal.
- `files.usenix.org` (where the USENIX paper address redirects) and the personal-pages host of the
  University of Massachusetts computer science department have no robots file (not-found). Not a
  refusal.
- **Refused or failed, and not read:** see "Refused or failed" under the log. In short:
  `csswizardry.com` (content signal says no to AI training and it names AI clients), `www.akamai.com`
  (403 to the robots request), the content host that Meta's research site redirects its PDF
  downloads to (disallows AI clients by name for the whole site).

**Relation to earlier steps.** `research/how-caches-work/` (step 16) already covers what a cache
is, freshness, validation, `stale-while-revalidate`, request collapsing in general, and the outline
of where caches sit. `research/add-a-cache/` covers whether to cache at all, and
`research/load-balancing/` covers spreading requests over servers. Those findings are not
repeated. Three sources used there are opened again here for different sections: RFC 9111 (here:
the rules for shared caches, authenticated requests, `Vary` and the security section), the MDN
caching guide (here: managed caches and versioned names) and Cloudflare's default cache behaviour
page (re-read in full). Each row says what was read this session.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Check quote** are short extracts (each under 25 words) so the fact checker can
find the passage. They are for checking, not for the page.

Vocabulary. Sources say CDN, edge, point of presence (PoP), edge location, surrogate, shared
cache, managed cache. These notes use "edge server" for a CDN machine near users, "origin" for the
team's own servers the CDN fetches from, "purge" for removing content from the CDN before it
expires (AWS and Google say "invalidation"), and "cache key" for whatever the CDN uses to decide
that two requests may share one stored response. Spelling is British; header names and product
names keep their own spelling.

**What this page must not repeat or decide.** How caches work (16), cache strategy and
invalidation in general (27, 28), load balancing (17), blob storage (25), multi-region design
(56), and rate limiting or attack protection. They appear only where a source draws the boundary:
for example W35 lists attack protection as something GOV.UK's CDN also does, and I1 in the talks
file shows a caching rule deployed as an attack defence causing a leak.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W35 in this file (thirty-five), plus the incident reports I1 to I10 and talks T1 and T2 in the
talks file.

---

## 1. Source access log

All rows are tier 1 (standards, official documentation, first-party engineering writing, primary
papers) unless marked.

| ID | Title | Author | Year | URL | Access | What was actually read |
|---|---|---|---|---|---|---|
| W1 | RFC 9111: HTTP Caching | R. Fielding, M. Nottingham, J. Reschke (eds.) | 2022 | https://www.rfc-editor.org/rfc/rfc9111.txt | `partial read` | Sections 3 (when a cache may store), 3.5 (authenticated requests), 4.1 (`Vary`), the `private`, `public` and `s-maxage` entries of 5.2.2, 7 (security, all of it). Other sections were read for step 16 and not re-read. |
| W2 | RFC 9213: Targeted HTTP Cache Control | S. Ludin, M. Nottingham, Y. Wu | 2022 | https://www.rfc-editor.org/rfc/rfc9213.txt | `partial read` | Section 1 (introduction), the opening of section 2, section 3 and its examples. Parsing rules in 2.1 and 2.2 skimmed only. |
| W3 | RFC 8246: HTTP Immutable Responses | P. McManus | 2017 | https://www.rfc-editor.org/rfc/rfc8246.txt | `partial read` | Sections 1 and 2. |
| W4 | HTTP caching (MDN guide) | MDN contributors | page says last modified 14 Aug 2026 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching | `partial read` | "Managed caches", "Cache busting", "Main resources". Other sections were read for step 16. |
| W5 | Cloudflare docs: Default cache behavior | Cloudflare | page says last updated 22 Dec 2026 | https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ | `full text read` | Whole page. |
| W6 | Cloudflare docs: Origin Cache Control (Cache-Control directives) | Cloudflare | current docs | https://developers.cloudflare.com/cache/concepts/cache-control/ | `partial read` | The entries for `private`, `s-maxage`, the revalidation group, `stale-if-error` error codes, and the "Other" group (`vary`, `immutable`). The directive interaction tables were not read. |
| W7 | Cloudflare docs: Cache keys | Cloudflare | page says last updated 30 Oct 2026 | https://developers.cloudflare.com/cache/how-to/cache-keys/ | `partial read` | Default cache key, creating custom keys, the cache key template reasons. The settings reference below that was not read. |
| W8 | Cloudflare docs: CDN-Cache-Control | Cloudflare | page says last updated 16 Apr 2026 | https://developers.cloudflare.com/cache/concepts/cdn-cache-control/ | `partial read` | Overview and header precedence. |
| W9 | Cloudflare docs: Purge cache | Cloudflare | page says last updated 29 Sep 2026 | https://developers.cloudflare.com/cache/how-to/purge-cache/ | `full text read` | Whole overview page, including the limits tables. Sub-pages for each purge method not opened. |
| W10 | Cloudflare docs: Cache Deception Armor | Cloudflare | page says last updated 6 May 2026 | https://developers.cloudflare.com/cache/cache-security/cache-deception-armor/ | `full text read` | Whole page. |
| W11 | Cloudflare docs: Avoid web cache poisoning | Cloudflare | page says last updated 6 May 2026 | https://developers.cloudflare.com/cache/cache-security/avoid-web-poisoning/ | `partial read` | Definition and the first three recommendations. |
| W12 | Instant Purge: invalidating cached content in under 150ms | Alex Krivit, Tim Kornhammar, Connor Harwood (Cloudflare) | 2024-09-24 | https://blog.cloudflare.com/instant-purge/ | `partial read` | Introduction, "Why cache and purge?", the benchmark table of regional medians, "What's next". The architecture sections in between were skimmed, not read closely. Charts not seen. |
| W13 | CloudFront Developer Guide: Invalidate files to remove content | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html | `full text read` | Whole page (it is short). |
| W14 | CloudFront Developer Guide: Use file versioning to update or remove content | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/UpdatingExistingObjects.html | `full text read` | Whole page. |
| W15 | CloudFront Developer Guide: Pay for file invalidation | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PayingForInvalidation.html | `full text read` | Whole page. |
| W16 | CloudFront Developer Guide: Understand the cache key | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html | `partial read` | From the top through the `Accept-Language` example under "Customize the cache key". |
| W17 | CloudFront Developer Guide: Manage how long content stays in the cache (expiration) | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html | `partial read` | Introduction and "Use headers to control cache duration". The TTL interaction tables were not read. |
| W18 | CloudFront Developer Guide: Request and response behavior for custom origins | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/RequestAndResponseBehaviorCustomOrigin.html | `partial read` | "Simultaneous requests for the same object (request collapsing)", "Caching", "Content negotiation", and the `Vary` entry under headers CloudFront removes or replaces. |
| W19 | CloudFront Developer Guide: Invalidate files; What you need to know when invalidating paths | AWS | current docs | https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation_Requests.html and `.../invalidation-specifying-objects.html` | `partial read` | The "Cancel invalidations" paragraph of the first; case sensitivity, cookies, headers and query strings entries of the second. |
| W20 | Amazon CloudFront pricing | AWS | fetched 2026-12-25 | https://aws.amazon.com/cloudfront/pricing/ | `partial read` | The flat-rate plan table and the paragraph comparing flat-rate with pay-as-you-go. The per-gigabyte pay-as-you-go table did not appear in the fetched text, so no CloudFront per-gigabyte price is cited. |
| W21 | Cloud CDN: Caching overview | Google Cloud | current docs | https://cloud.google.com/cdn/docs/caching (served from `docs.cloud.google.com`) | `partial read` | "Cache modes", "Static content", "Non-cacheable content based on origin headers", "Prevent caching", the cache-key header note, "Vary headers", expiration, "Eviction", conditional validation. |
| W22 | Cloud CDN: Cache invalidation overview | Google Cloud | current docs | https://cloud.google.com/cdn/docs/cache-invalidation-overview (served from `docs.cloud.google.com`) | `partial read` | "What is cache invalidation?", the matcher list, the rate limit paragraph, the start of the matcher table, the cache tags section opening. |
| W23 | Cloud CDN pricing | Google Cloud | fetched 2026-12-25 | https://cloud.google.com/cdn/pricing | `partial read` | Overview table, cache data transfer out table, cache fill table and paragraph, pricing example. |
| W24 | Fastly docs: Cache freshness and TTLs | Fastly | current docs | https://www.fastly.com/documentation/guides/concepts/cache/cache-freshness/ | `partial read` | "Parsing cache controls" table and example, "Surrogate control", the standard boilerplate list, the note on eviction, "Preventing content from being cached". |
| W25 | Fastly docs: Getting started with purging | Fastly | current docs | https://www.fastly.com/documentation/guides/full-site-delivery/purging/getting-started-with-purging/ | `full text read` | Whole page. |
| W26 | Best practices for using the Vary header | Rogier Mulhuijzen (Fastly) | 2014-08-18 | https://www.fastly.com/blog/best-practices-using-vary-header | `partial read` | From the top through the normalisation example. Later sections not read. |
| W27 | Building a Fast and Reliable Purging System | Fastly (byline not captured in the extracted text) | 2014-02-26 | https://www.fastly.com/blog/building-fast-and-reliable-purging-system | `partial read` | All prose up to the conclusion. Three plots not seen. |
| W28 | Content delivery networks (CDNs) | Katie Hempenius (web.dev, Google) | page says last updated 2023-12-05 | https://web.dev/articles/content-delivery-networks | `partial read` | From the top through "Cookies" under fine tuning. The later sections on compression, TLS 1.3, HTTP/2 and HTTP/3, image optimisation were not read. |
| W29 | Web Almanac 2024, chapter 17: CDN | Joe Viggiano, Jaiganesh Girinathan, Alex Moening, Caroline Scholles (HTTP Archive) | 2024 | https://almanac.httparchive.org/en/2024/cdn | `partial read` | "Caveats and disclaimers", "CDN adoption" opening, "TLS performance impact". Other sections were scanned for figures only. Charts not seen; only numbers in the prose and in the written chart descriptions are used. |
| W30 | Cached and Confused: Web Cache Deception in the Wild | S. A. Mirheidari, S. Arshad, K. Onarlioglu, B. Crispo, E. Kirda, W. Robertson | USENIX Security 2020 | https://www.usenix.org/system/files/sec20-mirheidari.pdf (served from `files.usenix.org`) | `partial read` | Abstract, introduction, the CDN paragraph of section 4.2, section 4.4 (study summary), opening of section 5 results. Sections 2, 3, 6 and 7 not read closely. |
| W31 | An Analysis of Facebook Photo Caching | Qi Huang, Ken Birman, Robbert van Renesse, Wyatt Lloyd, Sanjeev Kumar, Harry C. Li | SOSP 2013 | https://www.sigops.org/s/conferences/sosp/2013/papers/p167-huang.pdf (the conference organiser's copy); abstract also at https://research.facebook.com/publications/an-analysis-of-facebook-photo-caching/ | `partial read` | Abstract; the paragraphs of section 4 that walk through Table 1 (requests, bytes and hit ratio per layer); the sampling-bias paragraph. Graphs not seen. See X4 for a copy that was fetched in error and deleted. |
| W32 | Globally Distributed Content Delivery | John Dilley, Bruce Maggs, Jay Parikh, Harald Prokop, Ramesh Sitaraman, Bill Weihl (Akamai) | IEEE Internet Computing, Sept/Oct 2002 | Author's copy on Ramesh Sitaraman's page at the University of Massachusetts: `https://people.cs.umass.edu/~ramesh/Site/PUBLICATIONS_files/DMPPSW02.pdf` | `partial read` | Opening (the flash crowd motive), the "Cache consistency" and "Lifetime control" paragraphs. Two-column extraction was interleaved; the rest was not read reliably. The publisher's address was not tried; this is the author's own copy. |
| W33 | Practical Web Cache Poisoning | James Kettle (PortSwigger) | 2018-08-09 | https://portswigger.net/research/practical-web-cache-poisoning | `partial read` | "Cache keys" and the paragraph that defines unkeyed inputs. Case studies not read. |
| W34 | Web Cache Deception Attack | Omer Gil | 2017-02-27 | https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html | `partial read` | Opening and the explanation of the mechanism. Tier 2 (the researcher's own post; the attack is confirmed by W10 and W30). |
| W35 | GOV.UK developer docs: Our content delivery network (CDN) | Government Digital Service | page says last updated 27 Oct 2026 | https://docs.publishing.service.gov.uk/manual/cdn.html | `partial read` | From the top through "Fastly's IP ranges and our access controls on origin servers". Blocking and Bouncer sections not read. |

### Refused or failed

| ID | Source | What happened |
|---|---|---|
| X1 | Harry Roberts, "Cache-Control for Civilians" (`csswizardry.com`) | Not fetched. The site's robots file sets a content signal of no to AI training and disallows named AI clients from its articles. `could not access`. Supports no claim. |
| X2 | Akamai's own site (`www.akamai.com`): the 2010 "Akamai Network" paper page and the company's July 2021 outage statement | The robots request answered 403. Nothing fetched from the host. `could not access`. |
| X3 | Akamai technical docs, purge overview (`techdocs.akamai.com`) | Robots file allows the path. The address tried returned not-found. Not pursued. No Akamai purge time is cited. |
| X4 | A copy of W31 on the content host that Meta's research site redirects its "Download paper" link to | The download followed a redirect to a different host. That host's robots file, read afterwards, disallows AI clients by name for the whole site. The downloaded file and its extracted text were deleted and nothing from that copy is used. W31 rests on the conference organiser's copy, fetched separately. |
| X5 | A co-author's copy of W31 on a Princeton page | Address guessed; not-found. Not pursued. |
| X6 | CloudFront per-gigabyte pay-as-you-go price table | Not present in the fetched text of W20 (likely filled in by script). No workaround tried. |
| X7 | Paid books | None consulted. No claim rests on a book. |

---

## 2. Findings

### 2.1 What a CDN is and what it does

- **Origin of the idea.** Akamai's engineers describe the problem they set out to solve as the
  flash crowd: a popular site's request load overwhelms its web servers, network equipment or
  bandwidth. Their answer was to serve from many "surrogate" servers at the network edge, which
  cuts demand on the site's own infrastructure and serves users from nearby (W32).
  `[verified: read in source]`
- **Three separate things a CDN does for a request** (W28): (1) edge servers are nearer to users
  than the origin, so each round trip is shorter; (2) the CDN carries the request to the origin
  over connections it already holds open, and sometimes over its own routes; (3) for a response it
  has stored, no request goes to the origin at all. `[verified: read in source]`
- **Ending the connection near the user helps even for responses that cannot be cached.** Setting
  up a new connection takes several round trips; doing that with a nearby edge server, and reusing
  a warm connection from edge to origin, makes delivery faster than connecting to the origin
  directly (W28). Akamai made the same point in 2002: splitting the connection in two lets the edge
  absorb the origin's response quickly and feed it to the client at the client's pace, which frees
  the origin sooner, and the origin holds connections to a few edge servers and not to every
  client (W32). Zulip's engineers say the same of CloudFront for requests it should not cache
  (talks file, I2). `[verified: read in source]`
  **Check quote (W28):** "using a CDN to deliver resources (even uncacheable ones) will typically
  be faster".
- **In HTTP's terms a CDN is a shared cache** that the service owner runs under contract. MDN calls
  this a managed cache: unlike a proxy somewhere in the path, the owner can configure it and delete
  from it at will, and it may be told to ignore the standard rules (W4). `[verified: read in source]`
  **Check quote (W4):** "carefully read the documentation of whatever managed-cache mechanism
  you're using".
- **How it fills.** Most CDNs pull: the first request for a resource at an edge goes to the origin,
  and the response is stored for later requests (W28). The first user in each location pays the
  full trip. `[verified: read in source]`
- **Stored does not mean kept.** An edge has finite space. CloudFront may evict a rarely requested
  file before it expires (W17). Google says there is no guarantee an entry stays until expiry, and
  evicts anything not accessed for 30 days (W21). Fastly says objects may not be stored for the
  full lifetime requested, especially large ones (W24). `[verified: read in source]`
- **One hostname or two.** web.dev's advice is to put the whole site behind the CDN by pointing the
  site's DNS name at the provider; the narrower option is a separate hostname for static files
  only, with the page's links rewritten to it (W28). `[verified: read in source]`
- **Layout trade-off inside a CDN.** Many small locations give lower latency but split traffic
  across more caches, which lowers the hit ratio; fewer, larger locations do the reverse. Some CDNs
  add a middle tier that edges ask before the origin (W28). `[verified: read in source]`

### 2.2 Which responses can be stored at the edge, and which cannot

- **The standard's rule for a shared cache** (W1, section 3). It must not store a response if
  `no-store` is present; if `private` is present; or if the request carried an `Authorization`
  header and the response has no directive that explicitly allows shared caching. Beyond that the
  response needs something that makes it cacheable: `public`, `max-age`, `s-maxage`, `Expires`, or
  a status code that is cacheable by default. `[verified: read in source]`
- **Authenticated requests** (W1, section 3.5). A shared cache must not reuse a response to a
  request that had an `Authorization` header unless the response carries `public`, `s-maxage` or
  `must-revalidate`. `[verified: read in source]`
  Note for the writer: this protection is tied to the `Authorization` header. The standard has no
  equivalent rule for a session cookie. `[derived]` from W1 sections 3, 3.5 and 7.3.
- **Cookies do not protect a response by themselves** (W1, section 7.3). The standard says a
  `Set-Cookie` header does not stop caching, and that a cacheable response with `Set-Cookie` can be
  reused for other requests; servers that care should send `Cache-Control`.
  `[verified: read in source]`
  **Check quote (W1):** "the Set-Cookie response header field [COOKIE] does not inhibit caching".
- **`private` means "single user", for storage only** (W1, the `private` entry of section 5.2.2). A shared cache must
  not store it; a browser may. The RFC adds that the word controls where a response may be stored
  and cannot ensure the privacy of the content. `[verified: read in source]`
- **A practical split** (W28): private responses (meant for one user) should not be cached by a
  CDN and are marked `Cache-Control: private`; public responses may be. Static content (images,
  video, versioned libraries) gets a long lifetime, of the order of months to a year. Dynamic
  public content (a shop's home page, an API response) can still be cached for a few seconds under
  heavy traffic, which removes much origin load for little staleness. `[verified: read in source]`
- **Defaults differ by vendor, and they are not the standard's defaults.**
  - Cloudflare: decides by file extension, not content type. It does not cache HTML or JSON by
    default. It does not cache when `Cache-Control` is `private`, `no-store`, `no-cache` or
    `max-age=0`, when `Set-Cookie` is present, or for any method other than GET. For the
    extensions it does cache, a 200 with no caching headers is kept for 120 minutes (W5).
  - Google Cloud CDN: the default mode caches by content type (styles, scripts, fonts, images,
    video, audio, PDF) and not HTML or JSON, which need explicit headers. It never caches a
    response with `Set-Cookie`, with `private` or `no-store`, or to a request with
    `Authorization` unless the response allows it. A third mode caches every successful response
    and overrides the origin's headers; the docs warn it may be wrong for per-user content (W21).
  - Fastly: any 200, 203, 300, 301, 302, 404 or 410 is cacheable, and one with no freshness
    headers gets a default lifetime of 2 minutes in the parsing table; the standard service
    configuration passes (does not cache) responses with `Cache-Control: private` or with
    `Set-Cookie`, and otherwise applies the service's configured fallback lifetime (W24).
  - CloudFront: without a cache policy the default lifetime is 24 hours (W17), and the default
    cache key is only the distribution's hostname and the path (W16).
  `[verified: read in source]`
  **Check quote (W21):** "being careful not to accidentally cache one user's data and serve it to
  all users".
  **Check quote (W24):** "is cacheable and will have a TTL of 2 minutes".
- **Consequence for the page.** With two of these four vendors (Fastly's parsing default,
  CloudFront's 24-hour default), a GET response that says nothing about caching can be stored and
  served to others. With the other two, HTML and JSON are left alone unless asked. A team cannot
  assume "no headers" means "not cached". `[derived]` from W5, W17, W21, W24; the Railway report
  (talks file, I3) is a real case of exactly this.
- **Methods.** Cloudflare caches GET only by default (W5). The standard requires the cache to
  understand the method (W1). `[verified: read in source]`
- **APIs.** Nothing in the standard separates APIs from pages: a JSON response is cacheable or not
  by the same rules. Google names "authenticated API responses" among the typically per-user
  content its default mode leaves alone (W21); web.dev names an API response as dynamic content
  that can still be cached briefly if it is public (W28). `[verified: read in source]`

### 2.3 How the origin tells the CDN what to do

- **`s-maxage`** sets the lifetime for shared caches only and overrides `max-age` and `Expires`
  there; browsers ignore it. It also forbids a shared cache from serving the response stale without
  revalidating, and it permits reuse for requests that carried `Authorization` (W1, the `s-maxage` entry of
  section 5.2.2; W6). `[verified: read in source]`
  So `Cache-Control: s-maxage=3600, max-age=0` means "edge keeps it for an hour, browsers do not";
  Fastly's docs give that exact pattern (W24). `[verified: read in source]`
- **`public`** is not needed to make an ordinary response cacheable. Its real effect is to allow
  storing a response to a request with `Authorization` (W1, the `public` entry of section 5.2.2). MDN warns for that
  reason against adding `public` to personalised responses by habit (W4).
  `[verified: read in source]`
- **`private`, `no-store`.** `private` keeps a response out of shared caches; `no-store` keeps it
  out of all caches (W1; W21's "prevent caching" list; W24). `[verified: read in source]`
- **Headers aimed at the CDN alone.** Because one `Cache-Control` header speaks to browsers,
  proxies and CDNs at once, RFC 9213 defines `CDN-Cache-Control`: the same directives, read only by
  CDN caches. Its example gives a CDN 600 seconds, other shared caches 120 and browsers 60 from one
  response (W2). Cloudflare honours it and also a Cloudflare-only variant (W8). Fastly has an older
  header of the same kind, `Surrogate-Control`, which it prefers over `Cache-Control` and strips
  before the response reaches the user (W24). `[verified: read in source]`
  The RFC's stated motive: a publisher that can purge its CDN may be willing to give the CDN a far
  longer lifetime than it gives caches it cannot purge (W2). `[verified: read in source]`
- **The CDN's own configuration can override all of it.** Cloudflare's cache rules override origin
  headers (W5, W8). CloudFront's minimum, default and maximum lifetimes bound what the headers ask
  for (W17). Google's force-cache mode ignores `Cache-Control` (W21). MDN says a managed cache that
  ignores `no-store` on purpose is not thereby broken (W4). So the headers are a request, and the
  truth is headers plus the CDN's configuration. `[verified: read in source]`
- **The cache key.** By default CloudFront keys on hostname and path only: two requests that
  differ in query string, cookies, `User-Agent` and language get the same stored response (W16).
  Cloudflare's default key is the full URL including query string, plus the `Origin` header and a
  short list of forwarding headers (W7). Fastly's default is path with query string, plus `Host`
  (W26). `[verified: read in source]`
  **Check quote (W16):** "none of these values are part of the cache key by default, so this second
  request results in a cache hit".
- **The rule for the key** (W16): if a request value changes what the origin returns, it must be in
  the key; if it does not, putting it in the key only stores duplicates and lowers the hit ratio.
  web.dev states both failure directions: too coarse a key serves wrong responses, too fine a key
  wastes the cache (W28). `[verified: read in source]`
- **`Vary`.** The origin lists request headers the response depends on; the standard says a cache
  must not reuse the stored response unless those headers match (W1, section 4.1). Fastly's worked
  case is compression: without `Vary: Accept-Encoding`, a compressed copy can be served to a client
  that cannot read it (W26). `[verified: read in source]`
- **`Vary` is not honoured uniformly, and that is the trap.** Cloudflare ignores `Vary` in caching
  decisions by default except for `Accept-Encoding` (W6). Google refuses to cache a response whose
  `Vary` names anything outside a short list (W21). CloudFront passes some `Vary` values on to the
  viewer but builds its key from its own cache policy (W16, W18; and Zulip's account, talks file
  I2). web.dev says plainly that `Vary` is not widely supported by CDNs (W28).
  `[verified: read in source]`
  **Check quote (W6):** "By default, Cloudflare does not consider vary values in caching
  decisions."
- **Variation by a raw header destroys the hit ratio.** Fastly sampled 100,000 requests at one
  cache and found 44 distinct `Accept-Encoding` values where the origin could produce two
  responses; the fix is to normalise the header at the edge before it is used as a key (W26).
  CloudFront makes the same point with `Accept-Language` (W16), web.dev with query string order and
  tracking parameters (W28). `[verified: read in source]`
- **Varying by cookie or `Authorization` is varying per user.** Google's docs list those headers
  as ones whose values are unique per user and would wreck hit rates as key parts (W21). A per-user
  key is safe but caches almost nothing shared; see T2 in the talks file for a team that does it on
  purpose. `[verified: read in source]`

### 2.4 Versioned file names against purging

- **The technique.** Put a version or content hash in the name of each static file, refer to the
  new name from the page when the file changes, and give the file a very long lifetime. The cache
  tells entries apart by address, so a changed file is simply a new entry (W4). Akamai described
  the same thing in 2002 and noted such objects typically get unlimited lifetimes (W32).
  `[verified: read in source]`
- **AWS recommends it over purging for files that change often**, and gives reasons (W13): a purge
  cannot reach copies already in browsers or corporate proxies, so those users keep the old file
  until it expires; versioned names make rolling forward and back simple; they let two versions be
  served at once; and they avoid purge charges. `[verified: read in source]`
  **Check quote (W13):** "the user might continue to see the old version until it expires from
  those caches".
- **`immutable`** tells a browser that a response will not change during its lifetime, so even a
  user-initiated reload need not revalidate it; it was designed for exactly this versioned-address
  pattern (W3). web.dev notes it does not change what the CDN does, and that at its writing
  Chromium browsers did not support it (W28). `[verified: read in source]`
- **What cannot be versioned.** The page itself: its address is what users type and link to. MDN's
  advice for HTML is `no-cache` (store, but check with the origin every time), and `no-cache,
  private` once the page is personalised (W4). `[verified: read in source]`
  So the usual division is: hashed static files cached for a long time everywhere; HTML either not
  cached at the edge, or cached briefly, or cached long and purged on change. `[derived]` from W4,
  W13, W28.
- **MDN on how long "long" is.** A year (`max-age=31536000`) is the common value; MDN adds that
  caches drop old entries anyway, so the choice between a week and a year matters little in
  practice (W4). `[verified: read in source]`

### 2.5 Purging: how fast and how reliable, as vendors document it

- **Why purge at all.** For content whose address cannot change. web.dev names the strategy:
  cache with a long lifetime and purge on every update ("hold-till-told"), which only works if the
  purge is near-instant (W28). Fastly's docs describe the same pairing of a very long lifetime with
  purge-on-update (W25). `[verified: read in source]`
- **Cloudflare.** A 2024 engineering post reports a global median (P50) under 150 ms for purges by
  tag, hostname and prefix, measured in August 2024, against 1,570 ms in May 2022; regional medians
  ranged from 115 ms (western North America) to 303 ms (Africa); single-file purge had a P50 of
  234 ms (W12). These are medians and the vendor's own measurements. `[verified: read in source]`
  The docs add a caution: a successful purge call returns 200, which only means the request was
  received; it does not confirm anything was cached or removed, and the way to verify is to request
  the asset and look at the cache status header (W9). Purge calls are rate limited by plan; the
  free plan allows 5 requests a minute for the broader purge types (W9).
  `[verified: read in source]`
  **Check quote (W9):** "it does not confirm that Cloudflare cached the targeted content or evicted
  any content".
- **Google Cloud CDN.** Each invalidation "takes effect in about 10 seconds"; up to 500 requests a
  minute per project. The docs warn to check the origin is already serving the new content first,
  otherwise the CDN refills with the old (W22). `[verified: read in source]`
- **CloudFront.** The request is forwarded to all edge locations "within a few seconds" and cannot
  be cancelled (W19). The pages read give no time to completion. A purge removes every cached
  variant of a path regardless of cookies or headers; with query strings in the key each variant
  must be named or a wildcard used; paths are case sensitive (W19). `[verified: read in source]`
- **Fastly.** The purging docs read give no time figure (W25). Fastly's 2014 post on its purge
  system says purge latency is usually bounded by network delay because packet loss between its
  sites rarely exceeds 0.1%, and reports that when a firewall error cut two servers off from the
  rest, the 95th percentile rose by two orders of magnitude yet purges still completed within about
  10 seconds; the design is a broadcast plus a gossip repair pass, so delivery is eventual (W27).
  The often-repeated "150 milliseconds" for Fastly was seen this session only in a customer's talk
  (talks file, T2), not in a Fastly page. `[verified: read in source]`
- **Hard and soft purge.** Fastly distinguishes removing an object from marking it stale; a
  soft-purged object can still be served while the new one is fetched, and when the origin is down
  (W25). Cloudflare offers the same choice under the name "invalidate" (W9).
  `[verified: read in source]`
- **Purging groups of responses.** All four vendors read let the origin tag responses and purge by
  tag: Fastly surrogate keys (W25), Cloudflare cache tags (W9), Google `Cache-Tag` (W22),
  CloudFront cache tags (W13, W15). web.dev's example is tagging every page that includes the site
  footer (W28). `[verified: read in source]`
- **A purge sends traffic to the origin.** Google's invalidation page frames narrow matchers as a
  way to limit backend load during the refill (W22). Purging everything empties the cache and the
  origin sees full traffic until it refills. `[verified: read in source]` for W22; the second
  sentence is `[derived]`.
- **What a purge cannot do.** It does not touch browsers or other caches downstream (W13). MDN,
  from step 16: once a response is stored elsewhere with a long lifetime, the server can do nothing
  about it (W4). This is the argument for short browser lifetimes on anything not versioned and
  long CDN-only lifetimes (`s-maxage`, `CDN-Cache-Control`) on things the team can purge.
  `[derived]` from W2, W4, W13.

### 2.6 What a CDN does for origin load and for latency

Measured figures are in section 3 with their conditions. The points:

- **Origin load.** GOV.UK reports roughly 93% of requests served from its CDN's cache (talks file,
  I6). Facebook's photo study measured a 58.0% hit ratio at its edge caches and says that removing
  them would more than double requests and bandwidth at the next layer (W31). Google's pricing page
  says cache fill is often under 10% of transferred bytes for popular content (W23). web.dev
  suggests a 90% hit ratio as a goal for most sites (W28). `[verified: read in source]`
- **The browser cache does more than the edge for repeat visitors.** In Facebook's photo trace,
  65.5% of requests were answered by the browser's own cache, 20.0% by edge caches, 4.6% by an
  origin cache and 9.9% reached storage (W31). `[verified: read in source]`
- **Connection setup.** The Web Almanac measured the secure-connection handshake for HTML requests:
  a median of 70 ms through a CDN against 183 ms direct to origin on desktop, and 196 ms against
  316 ms on mobile (W29). Its own caveats: tests ran from a single datacentre over a synthetically
  shaped connection, and the chapter chose not to measure time to first byte or hit-versus-miss
  performance because it could not attribute them reliably (W29). `[verified: read in source]`
- **Distance.** Zulip, whose servers were on the US east coast, says a cached response from a
  nearby edge can be about a second faster for users in much of Asia (talks file, I2). It is an
  unqualified statement by the operator, not a published measurement.
  `[verified: read in source]`
- **Flash crowds.** The founding use (W32). web.dev: because the CDN absorbs load, it suits traffic
  spikes (W28). `[verified: read in source]`
- **How widely used.** In the 2024 crawl, 33% of HTML requests on mobile were served by a CDN,
  against 48% of same-site subdomain requests and 75% of third-party requests. Among the top 1,000
  sites CDN use was 70% (W29). Putting static files on a CDN is common; putting the page itself
  behind one is the minority case. `[verified: read in source]` for the figures; the last sentence
  is `[derived]`.

### 2.7 Costs and risks

- **One user's response served to another.** The standard names this: deployment flaws, often from
  misunderstanding how caches work, can cause sensitive information thought to be private to be
  cached and exposed (W1, section 7.3). Five first-party reports of it are in the talks file (I1 to
  I4, and I8 for a different mechanism). `[verified: read in source]`
- **Web cache deception** is the attack form. If the origin answers `/account/x.css` with the
  account page, and the CDN caches by file extension, an attacker who gets a logged-in user to open
  that address can then fetch the stored page (W34, W10). A 2020 study found 16 of 295 sites drawn
  from the Alexa top 5,000 exploitable, 25 of 340 when variations of the trick were included; 14 of
  the first 16 leaked personal data and 6 leaked tokens meant to protect forms against forged
  requests; every vulnerable page was
  served through a CDN, though the authors note 82.7% of the sites tested used one, so that is not
  evidence CDNs are the cause (W30). The study's conclusion is that caches are not "plug & play"
  and must be configured with the application's routing in mind (W30). Cloudflare's defence checks
  that the extension matches the returned content type, and warns that an origin `Cache-Control`
  header or an edge rule may override it (W10). `[verified: read in source]`
- **Cache poisoning** is the reverse: a request input that changes the response but is not in the
  cache key lets an attacker store a harmful response for everyone (W33, W11; W1 section 7.1).
  Cloudflare's advice: cache only what is truly static, and never let a header outside the key
  shape the response (W11). `[verified: read in source]`
- **Stale or wrong content.** Any edge copy can be old until it expires or is purged, and a purge
  does not reach browsers (W13). GOV.UK notes a second route: Fastly keeps responses with
  validators and revalidates them, so a wrong response sent with an `ETag` can live a long time
  unless purged (W35). `[verified: read in source]`
- **Harder debugging.** The response a user saw may never have reached the origin's logs. W30 found
  that the presence of cache headers was an unreliable sign of whether a response was actually
  cached. Zulip says its leak depended on load and timing, which made it hard to catch before
  release and hard to debug after (talks file, I2). RubyGems' leak appeared only for compressed
  requests, so a plain test request looked correct (talks file, I4). GOV.UK's docs show the
  practical tool: a debug request header that makes the CDN report which nodes answered and whether
  each was a hit (W35). `[verified: read in source]`
- **A new dependency in front of everything.** GOV.UK's own words on its CDN: when it breaks, the
  whole site goes down (talks file, I6). Provider-wide outages are in the talks file (I5, I9, I10).
  `[verified: read in source]`
- **Lock-in.** GOV.UK considered using several providers and found it complicated by reliance on
  vendor-specific features (talks file, I7). Each vendor's configuration language, defaults and
  header names differ (2.2, 2.3). `[verified: read in source]` for GOV.UK; the second sentence is
  `[derived]`.
- **The origin must still be closed to the public.** GOV.UK firewalls its origin so only the CDN
  and its own office can connect, and restricts who may purge (W35). Without that, the origin can
  be reached around the CDN. `[verified: read in source]` for GOV.UK's practice; the last sentence
  is `[derived]`.
- **Money.** Google Cloud CDN charges per gibibyte served from cache (0.08 US dollars for the first
  10 tebibytes a month to North America or Europe, falling with volume; more in other regions),
  per gibibyte of cache fill, and per 10,000 lookups (W23). CloudFront charges per purge path after
  the first 1,000 a month, with a wildcard counting as one path (W15), and now also sells flat
  monthly plans starting at zero with no overage charges (W20). Cloudflare's purge page shows a
  free plan exists (W9). Prices are as fetched on 2026-12-25 and change. `[verified: read in source]`

### 2.8 When a small or single-region service does not need one

No source read argues this directly with evidence. What the sources do support:

- The latency gain comes from distance and connection setup (W28). Where users are near the
  origin, that gain is small. `[derived]` from W28; GOV.UK's stated reason is that its origin is in
  one region while users are worldwide (W35).
- The origin-load gain depends on the share of responses that are public and repeated (2.2). A
  service whose responses are mostly per-user has little the edge may store. `[derived]` from W1,
  W21, W28.
- Zulip added a CDN specifically for international users (talks file, I2); the reports in the
  talks file show the configuration risk arrives on the day the CDN is switched on.
  `[verified: read in source]`
- The partial step exists: a static-files hostname only (W28), which takes on the caching of
  versioned files and none of the risk of caching pages. `[verified: read in source]` for the
  option; the risk comparison is `[derived]`.
- Most sites do not serve their HTML through a CDN (33% of HTML requests in W29).
  `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

| Number | What it measures and its conditions | Source, date |
|---|---|---|
| Roughly 93% | Share of requests to GOV.UK served from the CDN's cache. A mostly public, read-heavy government site. No measurement window given. | Talks file I6, June 2021 |
| 65.5% / 20.0% / 4.6% / 9.9% | Share of 77.2 million sampled photo requests answered by browser cache, edge caches, origin cache, storage backend. Facebook photos, one-month trace. | W31, 2013 |
| 58.0% and 31.8% | Hit ratio at Facebook's edge caches and at its origin cache, same trace. Removing the edge would "more than double" origin requests. | W31, 2013 |
| Under 10% | Cache fill as a share of bytes transferred, "for typical workloads where you are serving popular content". A vendor's statement on a pricing page, no data shown. | W23, fetched 2026-12-25 |
| 90% | Suggested cache hit ratio goal "for most sites". Guidance, not a measurement. | W28, 2023 |
| 70 ms vs 183 ms (median), 108 ms vs 289 ms (90th percentile) | Secure-connection negotiation time for HTML requests, CDN vs origin, desktop. Crawl from a single datacentre over a shaped connection; reflects the sites crawled, not traffic. | W29, 2024 |
| 196 ms vs 316 ms (median), 256 ms vs 451 ms (90th percentile) | Same, mobile profile. | W29, 2024 |
| 33% / 48% / 75% | Share of HTML, subdomain and third-party requests served by a CDN, mobile crawl. | W29, 2024 |
| 70%, 69%, 60% | CDN use among the top 1,000, top 10,000 and top 100,000 sites. | W29, 2024 |
| Under 150 ms (global P50); 115 to 303 ms by region; was 1,570 ms | Cloudflare purge by tag, hostname or prefix, median, August 2024 vs May 2022. Vendor's own measurement. | W12, 2024-09-24 |
| 234 ms | Cloudflare single-file purge, P50. | W12, 2024-09-24 |
| About 10 seconds | Time for a Google Cloud CDN invalidation to take effect. Documented, not a percentile. | W22, current docs |
| 500 per minute | Google Cloud CDN invalidation requests per project. | W22 |
| "Within a few seconds" | CloudFront forwards an invalidation to all edge locations. Not a completion time. | W19 |
| About 10 seconds at the 95th percentile | Fastly purge latency for servers cut off by a firewall error, 2014. Normal-case figure not stated in prose. | W27, 2014 |
| Rarely above 0.1% | Packet loss between Fastly sites, 2014. | W27 |
| 5 per minute (free), 5, 10, 50 per second | Cloudflare rate limits for purge by hostname, tag, prefix or everything, by plan. | W9 |
| 100,000 per hour | Fastly limit on URL and surrogate key purges, average per customer. | W25 |
| 1,000 free, then charged | CloudFront invalidation paths per month per account; a wildcard is one path. | W15 |
| 120 minutes; 20 minutes; 3 minutes | Cloudflare default edge lifetime with no caching headers for status 200/206/301; 302/303; 404/410. | W5 |
| 2 minutes | Fastly default lifetime in its header-parsing table for a cacheable response with no freshness headers. | W24 |
| 24 hours | CloudFront default lifetime without a cache policy. | W17 |
| 30 days | Google Cloud CDN: longest expiry honoured by default; also evicts entries not accessed for 30 days. | W21 |
| 512 MB; 5 GB | Cloudflare largest cacheable file, lower plans; enterprise default. | W5 |
| 0.08 US dollars per GiB | Google Cloud CDN cache data transfer out, North America or Europe, first 10 TiB a month. Falls to 0.055, 0.03, 0.02 at higher tiers. Asia Pacific and South America start at 0.09, Oceania 0.11, China 0.20. | W23, fetched 2026-12-25 |
| 0.01 to 0.04 US dollars per GiB | Google Cloud CDN cache fill. | W23 |
| 0.0075 US dollars per 10,000 | Google Cloud CDN cache lookups. | W23 |
| About 44 US dollars | Google's own example month: 500 GiB out in North America, 25 GiB fill, 5 million lookups. | W23 |
| 0, 15, 200, 1,000 US dollars a month | CloudFront flat-rate plans per distribution, no overage charges. | W20, fetched 2026-12-25 |
| 44 distinct values in 100,000 requests | `Accept-Encoding` headers seen at one Fastly cache. | W26, 2014 |
| 16 of 295; 25 of 340 | Sites from the Alexa top 5,000 found open to web cache deception; with path-confusion variations. | W30, 2020 |
| 82.7% | Share of the sites in that study served over a CDN. | W30 |
| More than 12,000 servers in over 1,000 networks | Akamai in 2002. Historical. | W32 |

### 3.2 Derived arithmetic (label as derived on the page)

- GOV.UK at 93% from cache: the origin answers about 7 in 100 requests, roughly one fourteenth of
  the traffic (100 / 7 = 14.3). `[derived]` from I6.
- Facebook's edge at 58.0%: 42 in 100 requests pass through; without the edge the next layer would
  see 100 / 42 = 2.4 times as many. The paper says "more than double". `[derived]` from W31.
- Handshake saving at the median, desktop: 183 - 70 = 113 ms; mobile: 316 - 196 = 120 ms.
  `[derived]` from W29, with W29's caveats.
- Egress cost at Google's first-tier North America rate: 1 TiB (1,024 GiB) a month served from
  cache is 1,024 x 0.08 = about 82 US dollars, before fill and lookup charges. `[derived]` from
  W23.
- Cloudflare purge improvement: 1,570 ms to 149 ms is a 90.5% reduction; the source states the
  same figure. `[derived]`, matches W12.

---

## 4. Disagreements and open questions

- **`Vary`.** The standard requires a cache to honour it (W1). Cloudflare ignores it by default
  except for `Accept-Encoding` (W6); Google declines to cache when it names most headers (W21);
  CloudFront builds its key from policy (W16); Fastly honours it (W26). The page should not tell
  readers that `Vary: Cookie` protects per-user responses at a CDN.
- **`Set-Cookie`.** The standard says it does not prevent caching (W1). Cloudflare, Google and
  Fastly's standard configuration all decline to cache such responses (W5, W21, W24). CloudFront's
  behaviour on this point was not read.
- **`no-cache`.** In the standard it means store and revalidate (step 16 notes). Cloudflare's
  default page lists it among the values it does not cache (W5), and W6 says that with origin cache
  control on it caches and always revalidates: two pages of the same vendor describe it
  differently, depending on a setting. CloudFront "normally respects" it with an exception for
  request collapsing (W18). RubyGems reports Fastly storing a response with a bare `no-cache` for
  up to an hour (talks file, I4); nothing in the Fastly pages read (W24) explains that, and the
  service's own configuration was not published. Open.
- **Authenticated requests.** The standard forbids reuse without explicit permission (W1). Google
  documents that it follows this (W21). The RubyGems leak involved HTTP Basic authentication and a
  response with none of the permitting directives, yet it was served to others (I4). Whether that
  was Fastly's default behaviour or that service's configuration is not established by anything
  read. Open; the page should say only what I4 says.
- **CloudFront and request collapsing.** Zulip (2021) describes CloudFront serving a shared
  response to simultaneous requests despite `no-cache`, `no-store` and `private` (I2). The current
  docs (W18) describe request collapsing, say it applies only to requests sharing a cache key, and
  list ways to prevent it for specific objects (minimum lifetime 0 plus `private`, `no-store`,
  `no-cache`, `max-age=0` or `s-maxage=0`). The docs may have changed since 2021; I did not read an
  archived copy. The page should date Zulip's account.
- **Purge speed is not comparable across vendors.** Cloudflare publishes a median (W12), Google a
  round "about 10 seconds" (W22), AWS a forwarding time only (W19), Fastly no figure in the pages
  read (W25). No source read gives a worst case or a guarantee. Akamai not sourced (X2, X3).
- **Almanac inconsistency.** W29's prose says 33% of HTML is served via CDN "and 77%" from origin;
  its chart description says 67%. The 67% is the consistent figure. Use 33% only.
- **Almanac limits.** W29's handshake times come from one test location; they are not a measure of
  what a given site's users would gain.
- **Fastly default lifetime.** W24's parsing table gives 2 minutes; the same page says the standard
  configuration applies "the fallback TTL configured for your Fastly service", whose default value
  was not read. Cite the 2 minutes only as the parsing default.
- **W27's author** was not captured. The fact checker should read the byline.
- **`immutable` browser support** (W28, last updated 2023): may have changed. Not re-checked.

### Could not source

- **A measured case for not using a CDN**, or a threshold (traffic, user spread) below which one
  is not worth it. Section 2.8 is derived reasoning plus one adoption figure.
- **Measured end-to-end latency with and without a CDN** (time to first byte or page load) under
  stated conditions. W29 deliberately did not measure it. Only handshake times (W29) and Zulip's
  unqualified "about a full second" (I2) were found.
- **Hit ratios by kind of site.** Two operators' figures only (GOV.UK 93%, Facebook photos 58.0%
  at the edge).
- **CloudFront per-gigabyte prices** (X6) and **Akamai** anything (X2, X3).
- **Purge reliability as a stated guarantee.** None of the vendor pages read promises one.
- **What share of CDN-related incidents are configuration errors versus provider outages.** No
  source read counts them.

---

## 5. Further reading picks

1. **MDN, "HTTP caching"** (W4). Long guide; the sections on shared caches, managed caches and
   cache busting are the ones for this page. The clearest free account of which header speaks to
   which cache.
2. **Katie Hempenius, "Content delivery networks (CDNs)"**, web.dev (W28). One long article. What
   a CDN does, what is cacheable, hit ratio tuning, in vendor-neutral terms.
3. **RFC 9111, sections 3, 3.5 and 7.3** (W1). A few pages. The actual rules for what a shared
   cache may store, and the standard's own warning about cookies and sensitive data.
4. **Mirheidari et al., "Cached and Confused"** (W30). Conference paper. Shows with
   measurements that a CDN's caching rules and an application's routing can disagree, and what
   leaks when they do.
5. **AWS, "Invalidate files to remove content"** (W13). One short page. The best compact statement
   of why versioned names beat purging.
6. **Tim Abbott, "March 18 Zulip Cloud security incident"** (talks file, I2). The page states a
   12-minute read. A careful team turns on a CDN with near-default settings and leaks data within
   two minutes; every header involved is explained.
