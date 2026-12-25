---
title: "What belongs at the edge? Using a CDN"
slug: use-a-cdn
type: decision
stage: decisions
learned:
  - "Sort a service's responses into three kinds and say what each one tells the edge."
  - "Say when a service needs no CDN yet, and what to do for browsers anyway."
  - "Work out what still reaches the origin, and diagnose one user's response reaching another."
summary: "Store near your users only what is the same for everyone: versioned files for a year, public responses for a short stated lifetime, per-user responses never; and no CDN yet if your users are near and your servers have room."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/use-a-cdn/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/use-a-cdn/comprehension-1.md
last_reviewed: 2026-12-25
---

# What belongs at the edge? Using a CDN

## The short answer

**Store near your users only what is the same for everyone.**

A content delivery network (CDN) is a rented cache near your users.

- A file named by its version: a year.
- A public response at a fixed address: a short lifetime you state.
- A response that differs per user: never. Mark it `private, no-store`,
  check the CDN's settings do not share it, and test with two users.

Say nothing and the CDN's default decides.

No CDN yet if users are near and servers have room at peak. Still name
files by version and give them a year, for browsers.

## Before you read

- [How does a cache work?](../blocks/how-caches-work.md) Hit ratio, expiry
  times, and a browser's private cache beside a shared one.
- [What happens to one request?](../blocks/one-request.md) A new connection
  costs round trips, distance sets a floor under each, and DNS answers are
  cached.
- [Should you add a cache?](add-a-cache.md) An emptied cache returns its
  whole load to what sits behind it.

## In plain words

A bakery with one kitchen sells across the country, so a customer far away
waits for a van. It rents a shelf in every town for its standard loaves. A
cake iced with a customer's name is still made at the kitchen, and never
sits on a shelf.

A **content delivery network (CDN)** is those shelves for HTTP responses: a
company's machines in many places, which you pay to stand between your users
and your servers. One of its machines near a user is an **edge server**.
Your own servers are the **origin**.

You put a site behind a CDN by pointing its DNS name at the provider, says
an article on web.dev, Google's site for web developers. Lookups then lead
to the CDN's machines, not yours; our description.

![One request followed from top to bottom. It makes a short trip from the user to an edge server. If the edge server holds a copy, a hit, it answers there and the origin never hears of the request. Only if it holds no copy, a miss, does the request make the long trip to the origin, and the edge may keep the answer for the next user nearby.](../assets/use-a-cdn/near-and-far.svg)

*One request, top to bottom.*

A request lands on a nearby edge server. If that server holds a copy of the
response, it answers, and the origin never hears of the request. If not, it
asks the origin and may keep the answer for the next user nearby. The
web.dev article calls this the commonest way.

It is a shared cache, with a difference that MDN, Mozilla's web
documentation, points out: its owner configures it and can delete from it at
will. Deleting copies before they expire is a **purge**.

The web.dev article adds a gain that needs no stored copy: the user connects
to the nearby edge server, which often reaches the origin over connections
already open. So even a response that cannot be stored typically arrives
sooner.

## When to choose what

### First: is a CDN worth having yet?

A CDN buys two things: shorter trips for users far away, and requests your
origin never serves. So ask two questions. Are your users far from your
servers? Are the servers short of room at peak?

If both answers are no: no CDN yet. Still name files by version and give
them a year, for browsers. This test is ours. No source we
read gives a threshold.

### Then: sort every response into three kinds

| The response | What you do |
|---|---|
| A file named by its version | Store it for a year |
| A public response at a fixed address | Store it for a short lifetime that you state |
| A response that differs per user | Never store it. Mark it, check the CDN's settings do not share it, test with two users |

Each says so in its `Cache-Control` header, in this order:

```text
max-age=31536000
s-maxage=30, max-age=0
private, no-store
```

**A file named by its version** carries a version number or a hash of its
content in its name, such as `app.3f9a1c.js`. When the file changes, its
name changes and the page refers to the new name, so no stored copy goes out
of date. `max-age` is a lifetime in seconds for browsers and shared caches
alike. MDN's examples use a year. That is 365 days × 24 hours × 3,600
seconds = 31,536,000 seconds.

**A public response at a fixed address** is the same for everyone who asks:
a home page, a price list. The web.dev article says that storing such a
response for a few seconds, under heavy traffic, removes much origin load
for little staleness. `s-maxage` sets a lifetime for shared caches only, and
browsers ignore it. So add `max-age=0` for them: the edge keeps it and browsers recheck it, a pairing Fastly's documentation shows. The 30 seconds
is our example.

**A response that differs per user** depends on who is asking: an account
page, a basket. In RFC 9111, the HTTP caching standard, `private` forbids a
shared cache to store a response and `no-store` forbids every cache, the
browser's too. `no-store` alone covers both; we send the pair so that a rule
looking for either word finds it. Our choice.

### Say it in every response: defaults differ

In documentation we read in December 2026:

- Cloudflare and Google Cloud CDN do not store HTML or JSON by default.
- Fastly's header-parsing rules give a 200 response with no lifetime
  headers 2 minutes.
- CloudFront, Amazon's CDN, has a default lifetime of 24 hours when no
  cache policy is set.

So a response that says nothing may be stored and served to others; our
conclusion.

### A mark alone is not enough

A cache files each entry under a key. A CDN's **cache key** is the parts of
a request it compares to decide that two requests may share a stored
response. CloudFront's documentation says its default key is the hostname
and path alone, so two signed-in users asking for `/me` present the same
key; our example. Settings can also overrule headers: Google's
documentation describes a mode that ignores them.

Hence the table's three steps for a per-user response.

### Start with a hostname for static files

The web.dev article prefers the whole site behind the CDN, and allows a
separate hostname for static files only. We say start with the second.
Static files are the first kind. Nothing else passes through the CDN, so no
per-user response can be stored there; our reasoning.

The cost: pages are not stored near users, and nothing else gains the
shorter connection. Move the whole site when far-away users need pages
sooner or the origin needs relief, once every response is sorted and
tested; our timing.

### The decision in one picture

![Three questions in order. Are your users far from your servers, or are the servers short of room at peak? If no: no CDN yet, and name files by version and give them a year, for browsers. Does the response differ per user? If yes: never store it; mark it private, no-store, check the CDN's settings do not share it, and test with two users. Is it a file named by its version? If yes: store it for a year. If no, it is a public response at a fixed address: store it for a short lifetime that you state, seconds to minutes.](../assets/use-a-cdn/three-questions.svg)

*Ours. Per user, all three: mark it, check the CDN's settings do not share
it, test with two users.*

## What it costs

- **A dependency in front of everything.** GOV.UK, the UK government's
  website, called its CDN a potential single point of failure in 2021: when
  the CDN breaks, so does the whole site.
- **Your traffic in a vendor's hands.** Cloudflare reported in 2017 that a
  parser bug on its edge servers returned memory in responses, memory that
  could hold other customers' cookies and tokens.
- **A second place where caching is decided**, with its own defaults and
  header names. GOV.UK wrote in 2018 that features only its vendor offered
  made using several providers slightly harder.
- **An origin to close.** GOV.UK's origin accepts connections from its CDN
  and its own office alone. Left open, it could be reached around the CDN; our
  reason.
- **Money.** Google Cloud CDN's price list, read on 25 December 2026,
  charges 0.08 US dollars for each gibibyte served from cache to North
  America or Europe, for the first 10 tebibytes a month.

## Rough numbers

**What the origin is spared.** GOV.UK's 2021 report says roughly 93% of its
requests are served from the CDN's cache, so about 100 − 93 = 7 in 100
reach its origin. We have no figures by kind of site.

**Our own example.** Suppose a peak of 2,000 requests a second: 1,200 for
versioned files, 500 for public pages and 300 per-user. Suppose the edge
answers 95% of the first and 80% of the second.

```text
files     1,200 × 0.05 =  60
pages       500 × 0.20 = 100
per-user    300 × 1    = 300
origin sees              460
```

460 ÷ 2,000 = 23%. The per-user 300 is a floor that no setting moves. If the
edge is emptied, the origin is back at 2,000: 2,000 ÷ 460 = 4.3 times its
usual load.

![Two stacked bars from our own illustrative numbers. With no CDN the origin serves 2,000 requests a second: 1,200 for versioned files, 500 for public pages and 300 per-user. With the CDN it serves 460: 60 for files, 100 for pages and the same 300 per-user. The per-user responses are a floor the CDN does not lower.](../assets/use-a-cdn/origin-load-by-kind.svg)

*Illustrative. Our numbers, not measured.*

**Connection setup.** The 2024 Web Almanac, a report from a crawl of
websites, measured the secure handshake for HTML requests on
desktop: a median of 70 ms through a CDN against 183 ms direct, which is
183 − 70 = 113 ms less. It compares different sites, from one datacentre
over a slowed connection: not what your users would gain. We have no
trustworthy end-to-end figure.

## How it fails

### One user's response reaches another

Zulip, a team chat product, moved all its traffic behind CloudFront at 17:51
on 18 March 2021, to serve users abroad faster. Its report logs the first
wrong response at 17:53. The change was reverted at 18:20. In
all, a user opening the app got another user's data 149 times.

Zulip's responses were already marked `private` and `no-store`. Its report
gives two causes and calls the configuration its own error. The CDN chose which requests could share a response from its own
settings, and Zulip kept the default: no cookies. So two users could share a
cache key. And CloudFront, as Zulip described it
then, gave one response to requests for the same object arriving together,
despite those marks.

The revert was a DNS change. The record's lifetime was 60 seconds, yet some
clients kept reaching the CDN for hours.

Railway, a hosting platform, reported in March 2026 that a configuration
update at its CDN provider switched caching on for domains whose owners had
it off. For 52 minutes the edge obeyed `Cache-Control`
headers it was given, and stored most GET responses that had none.

*Defence:* the three steps: mark, check the CDN's settings, and test
through the CDN as two users, with the headers real clients send. RubyGems.org, the registry of Ruby packages, reported in 2026
a possible leak a plain request did not show: only the compressed response
its real client asks for was stored.

### The CDN fails, and everything behind it

Fastly, a CDN vendor, reported that on 8 June 2021 one customer's valid
configuration change triggered a bug, and 85% of its network returned
errors. By its summary, 95% of the network was normal within 49 minutes.

GOV.UK uses Fastly. For under an hour that day, visitors saw an error page
not its own. The team keeps a second CDN ready. Its plan was to wait 15
minutes, then switch by changing DNS records, and it did. Traffic was
beginning to move as the first CDN recovered.

*Defence:* choose beforehand among three; the list is ours. Wait. Keep a
second CDN ready, which shortens a long outage, not a short one; our reading
of GOV.UK's account. Or point DNS at the origin, the hardest: it is closed
to all but the CDN, it would take the full load, and Zulip and GOV.UK saw DNS changes land slowly.

### A purge empties the edge

Purge everything and every request is a miss: the origin takes the full
load, 4.3 times in our example, until the edge refills.

*Defence:* purge narrowly, which Google's documentation presents as a way
to limit that load.

## Going deeper

For readers with more experience.

**Long lifetimes, with a purge on every change.** The web.dev article names
this alternative for content that changes, where the CDN's purging is
near-instant. Cloudflare's own figure, in a 2024 post, is a global median
under 150 ms for purges by tag, hostname and prefix, measured that August. A
tag is a label the origin puts on responses.
Google's documentation says about 10 seconds. No page we read promises a
worst case.

**Purging does not replace versioned names.** Amazon's CloudFront
documentation recommends the names for files that change often: a purge
cannot reach copies already in browsers.

**What belongs in the cache key.** CloudFront's documentation gives the
rule: a request value that changes what the origin returns belongs in the
key, and any other only stores duplicates. The standard's tool is `Vary`, a
response header listing the request headers the response depends on.
Cloudflare's documentation says it ignores `Vary` by default, except for
`Accept-Encoding`. So do not rely on `Vary: Cookie` to keep users apart; our
conclusion.

**The extension trick.** Suppose your application answers `/orders/a.ico`
with the orders page, and the CDN stores by file extension. Anyone who
gets a signed-in user to open that address can then fetch the stored copy.
Omer Gil described this **web cache deception** in 2017. A 2020 study found
16 of 295 sites, drawn from the Alexa list of the 5,000 most visited, open
to it.

**Left to later steps.** Absorbing attacks at the edge, and running in more
than one region.

## Check yourself

<details>
<summary>1. What may be stored near your users, and for how long?</summary>

A file named by its version: a year. A public response at a fixed address:
a short lifetime that you state. A response that differs per user: never;
mark it `private, no-store`, check the CDN's settings do not share it, and
test with two users.

</details>

<details>
<summary>2. A clinic's booking tool serves one city from servers there, a third busy at peak. Its script is named <code>app.js</code>. What do you change?</summary>

No CDN yet: users are near and the servers have room at peak. Still name
the files by version and give them a year, for browsers.

</details>

<details>
<summary>3. A week after your whole site went behind a CDN, a user opens <code>/me</code> and sees a stranger's name. The response has no <code>Cache-Control</code> header. What went wrong?</summary>

The response differs per user but said nothing, so the CDN's default stored
it and served it to others. Mark it `private, no-store`, check the CDN's
settings do not share it, purge it, and test through the CDN with two users.

</details>

## Read or watch next

- **Tim Abbott, "March 18 Zulip Cloud security incident"** (12 minutes, by
  its own label). Correct headers, a near-default CDN, and a leak two
  minutes later.
  [Read](https://blog.zulip.com/2021/03/20/zulip-cloud-security-incident/)
- **GOV.UK, "Incident report: GOV.UK outage on 8 June 2021"** (short). A CDN outage seen from behind, and a fallback plan used.
  [Read](https://insidegovuk.blog.gov.uk/2021/06/11/incident-report-gov-uk-outage-on-8-june-2021/)
- **AWS, "Invalidate files to remove content"** (short). Why
  versioned names beat purging.
  [Read](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html)

## Sources

What each source was used for, and how much of it we read. Charts, graphs
and screenshots in these sources were not seen; only their text is used. No
talk was watched, and none is relied on.

| Source | Access | Used for |
|---|---|---|
| Fielding, Nottingham and Reschke, [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.txt), 2022 | partial read: 3, 3.5, 4.1, 7; 5.2.2 `private`, `public`, `s-maxage`; fact checker: 4.2.1, `max-age`, `no-store` | `max-age` for all caches; `private`, `no-store`; `s-maxage` replacing it in shared caches; `Vary` |
| MDN contributors, [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), last modified August 2026 | partial read: "Managed caches", "Cache busting", "Main resources" | A cache its owner configures and can delete from; versioned names; a year, as `max-age=31536000`, in its examples |
| Katie Hempenius, [Content delivery networks (CDNs)](https://web.dev/articles/content-delivery-networks), web.dev, last updated December 2023 | partial read: from the top through "Cookies" under fine tuning | Pointing a site's DNS name at the provider; how a CDN fills; the gain for responses that cannot be stored; public responses stored for a few seconds; the two placements and its preference for the whole site; long lifetimes with a purge on change |
| Cloudflare, [Default cache behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/), documentation updated December 2026 | full text read | No HTML or JSON stored by default |
| Cloudflare, [Origin Cache Control](https://developers.cloudflare.com/cache/concepts/cache-control/), current documentation | partial read: the entries for `private`, `s-maxage`, revalidation, and the group with `vary` and `immutable` | Browsers ignoring `s-maxage`; `Vary` ignored by default except for `Accept-Encoding` |
| Krivit, Kornhammar and Harwood, Cloudflare, [Instant Purge: invalidating cached content in under 150ms](https://blog.cloudflare.com/instant-purge/), 2024 | partial read: introduction, "Why cache and purge?", the benchmark table, "What's next"; charts not seen | The vendor's own global median purge time, August 2024; purging by tag |
| AWS, CloudFront Developer Guide, [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html), current documentation | full text read | Versioned names recommended over purging; a purge does not reach browsers |
| AWS, CloudFront Developer Guide, [Understand the cache key](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html), current documentation | partial read: from the top through the `Accept-Language` example | The default cache key; the rule for what belongs in it |
| AWS, CloudFront Developer Guide, [Manage how long content stays in the cache](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html), current documentation | partial read: introduction and "Use headers to control cache duration" | The 24-hour default without a cache policy |
| Google Cloud, [Cloud CDN: Caching overview](https://cloud.google.com/cdn/docs/caching), current documentation | partial read: cache modes, static content, non-cacheable content, preventing caching, `Vary`, expiration, eviction | No HTML or JSON stored in the default mode; the mode that ignores origin headers |
| Google Cloud, [Cloud CDN: Cache invalidation overview](https://cloud.google.com/cdn/docs/cache-invalidation-overview), current documentation | partial read: the definition, the matcher list, the rate limit paragraph, the start of the matcher table | About 10 seconds; narrow purges to limit origin load |
| Google Cloud, [Cloud CDN pricing](https://cloud.google.com/cdn/pricing), fetched 2026-12-25 | partial read: the overview, data transfer and cache fill tables | The price per gibibyte |
| Fastly, [Cache freshness and TTLs](https://www.fastly.com/documentation/guides/concepts/cache/cache-freshness/), current documentation | partial read: "Parsing cache controls", "Surrogate control", the standard configuration, "Preventing content from being cached" | 2 minutes for a 200 response; both header pairs |
| Viggiano, Girinathan, Moening and Scholles, [Web Almanac 2024, chapter 17: CDN](https://almanac.httparchive.org/en/2024/cdn), HTTP Archive, 2024 | partial read: caveats, the opening of "CDN adoption", "TLS performance impact"; charts not seen | The 70 ms and 183 ms handshake medians and their test conditions |
| Mirheidari and others, [Cached and Confused: Web Cache Deception in the Wild](https://www.usenix.org/system/files/sec20-mirheidari.pdf), USENIX Security 2020 | partial read: abstract, introduction, the CDN paragraph of section 4.2, section 4.4, the opening of section 5 | 16 of 295 sites |
| Omer Gil, [Web Cache Deception Attack](https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html), 2017 | partial read: the opening and the mechanism | Web cache deception; our example address is our own |
| Government Digital Service, [Our content delivery network (CDN)](https://docs.publishing.service.gov.uk/manual/cdn.html), GOV.UK developer documentation, updated October 2026 | partial read: the top through origin access controls | Fastly as the CDN; the firewalled origin |
| Tim Abbott, [March 18 Zulip Cloud security incident](https://blog.zulip.com/2021/03/20/zulip-cloud-security-incident/), Zulip, 2021 | full text read; one screenshot not seen | The Zulip incident: times, the 149, both causes, the slow revert |
| Jacob Cooper, [Incident Report: March 30th, 2026](https://blog.railway.com/p/incident-report-march-30-2026-accidental-cdn-caching), Railway, 2026 | full text read | The Railway incident |
| Colby Swandale, [Security advisory: Possible leak of legacy API keys via improper cache configuration](https://blog.rubygems.org/2026/07/22/security-advisory-legacy-api-key-leak.html), RubyGems.org, 2026 | partial read: summary, who is affected, technical detail, why it was not detected, the fix | A possible leak only on the compressed path, missed by a plain request |
| Nick Rockwell, [Summary of June 8 outage](https://www.fastly.com/blog/summary-of-june-8-outage), Fastly, 2021 | partial read: all but the closing lines | The Fastly outage |
| GOV.UK support team, [Incident report: GOV.UK outage on 8 June 2021](https://insidegovuk.blog.gov.uk/2021/06/11/incident-report-gov-uk-outage-on-8-june-2021/), 2021 | full text read; one screenshot not seen | The CDN as a potential single point of failure; roughly 93%; the error page, the second CDN and the 15-minute plan |
| Tim Blair and Graham Pengelly, [Incident report: GOV.UK outages](https://insidegovuk.blog.gov.uk/2018/01/08/incident-report-gov-uk-outages/), Government Digital Service, 2018 | full text read | Vendor-only features making several providers harder |
| John Graham-Cumming, [Incident report on memory leak caused by Cloudflare parser bug](https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/), Cloudflare, 2017 | partial read: the opening summary, what leaked and the search-engine caches | Memory holding other customers' data returned in responses |

**Our own reasoning, not taken from a source:**

- The verdict and its three kinds as one rule. The sources supply the parts:
  the standard's `private` and `no-store`, MDN and AWS on versioned names,
  web.dev on short lifetimes for public responses.
- The three steps for a per-user response as one instruction: mark it, check
  the CDN's settings do not share it, test with two users. Zulip's report
  and the CloudFront and Google documentation supply the reasons.
- The test for "no CDN yet", and naming files by version with a year's
  lifetime anyway, for browsers. No source we read argues when to go without
  a CDN. The two gains it rests on are from the web.dev article.
- That a response which says nothing may be stored and served to others,
  from four vendors' documented defaults. Railway's report is one case.
- Starting with a hostname for static files because no per-user response
  passes through it. web.dev prefers the whole site. What that start gives
  up, and when to move the whole site, are ours too.
- Sending `private` beside `no-store`, and the advice to add `max-age=0`
  beside `s-maxage`. Both pairings themselves are in Fastly's documentation.
- That DNS lookups then lead to the CDN's machines, and the `/me` example
  of two users presenting one cache key.
- That an origin left open could be reached around the CDN.
- The three choices for a CDN outage, and the reasons pointing DNS at the
  origin is the hardest. Each reason is a fact the page gives elsewhere.
- The bakery, the three questions, the example file name, the `s-maxage` of
  30 seconds, the example address in "The extension trick", and all three
  self-check scenarios.
- All arithmetic: 7 in 100 for GOV.UK; a year in seconds; the 2,000
  requests a second, their split, the two hit ratios, 460, 23% and 4.3
  times; 113 ms; two minutes from Zulip's two times.
- The chart, whose values are that example, and both drawings.
- That a purge of everything sends the origin its full load.
- That a second CDN shortens a long outage and not a short one.
- That `Vary: Cookie` should not be relied on to keep users apart.

Vendor documentation and prices change; the dates above are when we read
them. We have no per-gigabyte price for CloudFront and nothing from Akamai.
The research notes for this page are kept in the project repository.
