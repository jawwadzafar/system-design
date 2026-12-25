# Fact check 2: use-a-cdn

**Verdict: PASS**

No claim in the changed text is `not supported`, none is `could not verify`,
no link was added, and the ledger overstates no access. Four claims are true
but need a wording fix, and two ledger rows under-record what the page now
rests on. The fix that matters most: the page says browsers "do not" keep a
response sent with `max-age=0`. The HTTP caching standard says only that such
a response is stale at once; a browser may store it and must check it again
before reuse.

Checked on 2026-12-25 by a checker who had not seen the page before. Scope:
what `changes-after-round-1.diff` changed, the ledger, and the list of our
own reasoning. Unchanged text was not checked again.

## Scope and method

- **The diff is of this page and only its files.** It covers three files:
  the page, `near-and-far.svg` and `three-questions.svg`. All 272 added
  lines are present, word for word, in the current page and pictures. The
  chart `origin-load-by-kind.svg` is not in the diff.
- **Sources opened again today**, once each, under the tool's default client
  name, and read as text: RFC 9111; MDN's HTTP caching guide; the web.dev
  article; Fastly's cache freshness page; the two AWS pages used below;
  Google's caching and invalidation overviews; the GOV.UK manual and its
  2021 and 2018 reports; Zulip's report; Railway's report; the RubyGems
  advisory; the Web Almanac chapter; Cloudflare's 2017 report; Fastly's
  outage summary; Omer Gil's post.
- **Robots files** were read first for every host. None names an AI client
  or disallows a path fetched. Two carry content signals set to yes. The
  two Google addresses redirect to Google's documentation host and were
  judged by that host. The sources the notes record as refused or failed
  were not opened.
- **Also opened, not in the ledger:** MDN's reference page for the
  `Cache-Control` header, as a second reading of the directives. No ledger
  row is needed.

## Counts

| Verdict | Claims |
|---|---|
| supported | 30 |
| supported with a wording fix | 4 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 16 |
| Total | 50 |

## Fixes

Each replacement is no longer than the text it replaces. Line breaks in the
page are ignored in the wording below.

**R1. What `max-age=0` does in a browser (claim 12). Most important.**
RFC 9111 says `max-age` marks a response as stale once its age passes the
given number of seconds, and that a cache must not serve a stale response
unless it is disconnected or explicitly allowed to. It says nothing that
forbids storing. MDN's guide puts it as "the response is immediately stale".
Only `no-store` forbids storing. Fastly's page, which the page names for the
pairing, heads it "Cache at the edge, not in browsers", so the page follows
its source; but the source is loose here and the standard is the authority.

- Replace: `the edge keeps the response and browsers do not, a pairing Fastly's documentation shows.`
- With: `the edge keeps it and browsers recheck it, a pairing Fastly's documentation shows.`

**R2. Both pairings are in Fastly's documentation (claim 16).** The same
Fastly page that shows `s-maxage` with `max-age=0` also shows
`Cache-Control: private, no-store`, under "Preventing caching at the edge
and in browsers". The list of our own reasoning says only the second pairing
is there. The choice to send both, and the reason given, can stay ours.

- Replace: `The second pairing itself is in Fastly's documentation.`
- With: `Both pairings themselves are in Fastly's documentation.`

**R3. The decision picture's alt text says more than the picture (claim
25).** The last sentence of the alt text is not in the drawing, its
description or its caption. The statement is true and follows from the
hostname section, but alt text must describe what is drawn.

- Replace: ` Behind a hostname for static files only, just the versioned-file answer applies yet.`
- With: nothing (delete the sentence).

**R4. "Both accounts" (claim 44).** In the section on a CDN outage the two
accounts just given are Fastly's and GOV.UK's. Fastly's summary says nothing
about DNS. The two that show slow DNS changes are Zulip's (a 60-second
record, clients still arriving hours later) and GOV.UK's 2021 report
("changes to DNS records can take a long time").

- Replace: `both accounts show DNS changes arriving slowly`
- With: `Zulip and GOV.UK saw DNS changes land slowly`

**R5. Ledger row for RFC 9111.** The new sentence that `max-age` is a
lifetime in seconds for browsers and shared caches rests on section 4.2.1
and the `max-age` entry of 5.2.2. Neither is among the parts the ledger
lists, and the research log records them as read for an earlier step, not
for this page. I read both today, and the `no-store` entry. Replace the
Access and Used-for cells together:

- Replace: ``partial read: sections 3, 3.5, 4.1 and 7, and the `private`, `public` and `s-maxage` entries of 5.2.2 | `private` and `no-store`; `s-maxage` for shared caches only, where it replaces `max-age`; what `Vary` lists``
- With: ``partial read: 3, 3.5, 4.1, 7; 5.2.2 `private`, `public`, `s-maxage`; fact checker: 4.2.1, `max-age`, `no-store` | `max-age` for all caches; `private`, `no-store`; `s-maxage` replacing it in shared caches; `Vary` ``

**R6. Ledger row for Fastly's page.** The pairing sits under "Preventing
content from being cached". The research log records that section as read;
the ledger's list of parts leaves it out. Replace the Access and Used-for
cells together:

- Replace: ``partial read: "Parsing cache controls", "Surrogate control", the standard configuration list | The 2-minute parsing default for a 200 response; `s-maxage` paired with `max-age=0` ``
- With: `partial read: "Parsing cache controls", "Surrogate control", the standard configuration, "Preventing content from being cached" | 2 minutes for a 200 response; both header pairs`

**R7. Optional: ledger row for the 2018 GOV.UK report.** Round 1 replaced a
run of the source's words in the body (F7). The same run survives in this
row's Used-for cell.

- Replace: `Several providers complicated by vendor-specific features`
- With: `Vendor-only features making several providers harder`

## Round 1's fixes, one by one

| Fix | Applied as worded? | Note |
|---|---|---|
| F1, the 149 and the revert | yes | Zulip's report gives 149 for the whole incident, for users opening the web app |
| F2, the default without cookies | yes | The sentence added after it is claim 36 |
| F3, web.dev prefers the whole site (body) | yes | Kept intact through the rewrite of that section |
| F3, the list of our own reasoning | yes | |
| F4, the handshake comparison | yes | |
| F5, GOV.UK uses Fastly; the error page | yes | |
| F5, "as the first CDN recovered" | yes | |
| F5, ledger row for the developer manual | yes | |
| F6, a possible leak | yes | The ledger row says "possible" too |
| F7, the 2018 qualifier | yes | See R7 for the ledger cell |
| F8, MDN's examples use a year | yes | |
| F9, the commonest way | yes | |
| F9, connections often already open | yes | |
| F9, content that changes, near-instant purging | yes | |
| F10, the example address | yes | `/orders/a.ico` appears nowhere in Gil's post, whose examples use a home page, a settings path and `.css` and `.png` names |
| F11, the picture | redrawn | See "Pictures" |
| Close wording 2, Zulip's DNS sentence | yes | |
| Close wording 3, Railway's headers | yes | |
| Close wording 4, GOV.UK's origin | yes | |
| Ledger: Fastly as the CDN | yes | |
| Ledger: web.dev's preference in the list | yes | |

## Claims

Only changed or new text. "Own" means the project's own reasoning.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Per user: never store; mark it `private, no-store`, check the CDN's settings do not share it, test with two users | Short answer, table, picture, caption, defence, self-check 1 and 3 | own inference | Listed as ours, with Zulip's report and the CloudFront and Google documentation named for the reasons. Holds | |
| 2 | No CDN yet: still name files by version and give them a year, for browsers | Short answer, First, picture, self-check 2 | own inference | Listed as ours. The same wording in all four places | |
| 3 | A site goes behind a CDN by pointing its DNS name at the provider | In plain words | supported | web.dev "Setup and configuration": update the site's CNAME record to point at the CDN provider | |
| 4 | Lookups then lead to the CDN's machines, not yours | In plain words | own inference | Labelled "our description" and listed. Holds. The article states the same result for traffic | |
| 5 | The first picture: one request, user, short trip, edge server asking whether it holds a copy, a hit to one side, a miss on to the origin | Picture, alt text, caption | own inference | Listed as ours ("both drawings"). See "Pictures" | |
| 6 | web.dev calls filling on a miss the commonest way | In plain words | supported | web.dev "Adding resources to the cache": "The most commonly used method" | |
| 7 | The edge often reaches the origin over connections already open | In plain words | supported | web.dev "Resource delivery" | |
| 8 | The three header values in the code block | Then | supported | RFC 9111 section 5.2.2, the `max-age`, `no-store`, `private` and `s-maxage` entries: each is a valid response directive in token form, and none conflicts with its neighbour | |
| 9 | `max-age` is a lifetime in seconds for browsers and shared caches alike | Then | supported | RFC 9111 section 5.2.2, the `max-age` entry (seconds), and section 4.2.1: a shared cache uses `s-maxage` if present, otherwise `max-age`; any other cache uses `max-age` | R5 (ledger) |
| 10 | MDN's examples use a year | Then | supported | MDN "Cache busting" and "Main resources": `max-age=31536000` in each example | |
| 11 | 365 days × 24 hours × 3,600 seconds = 31,536,000 seconds | Then | own inference | Redone: 365 × 24 = 8,760; 8,760 × 3,600 = 31,536,000. Listed under arithmetic | |
| 12 | With `s-maxage=30, max-age=0` the edge keeps the response and browsers do not | Then | supported with a wording fix | The edge half holds: RFC 9111 says `s-maxage` overrides `max-age` for a shared cache. The browser half overstates: `max-age=0` makes the response stale, not unstorable (the `max-age` entry of section 5.2.2, and section 4.2.4) | R1 |
| 13 | Fastly's documentation shows that pairing | Then | supported | Fastly "Cache at the edge, not in browsers": `s-maxage=3600, max-age=0` | R6 (ledger) |
| 14 | `private` forbids a shared cache to store; `no-store` forbids every cache, the browser's too; `no-store` alone covers both | Then | supported | RFC 9111 section 5.2.2, the `private` and `no-store` entries: `no-store` "applies to both private and shared caches" | |
| 15 | We send both so that a rule looking for either word finds it | Then | own inference | Labelled "Our choice" and listed. Holds: Fastly's standard configuration, for one, acts on `private`. MDN advises against piling on redundant directives; the page says plainly that `no-store` alone is enough, so nothing is misstated | |
| 16 | Only the second pairing is in Fastly's documentation | List of our own reasoning | supported with a wording fix | Fastly's page shows `private, no-store` as well | R2 |
| 17 | Fastly's header-parsing rules give a 200 response with no lifetime headers 2 minutes | Say it | supported | Fastly "Parsing cache controls": its own example is a 200 response with no freshness indicators | |
| 18 | A cache key is the parts of a request compared; CloudFront's default is hostname and path alone | A mark alone | supported | AWS cache key page, "Default cache key": the distribution's domain name and the URL path | |
| 19 | Two signed-in users asking for `/me` present the same key | A mark alone | own inference | Labelled "our example" and listed. Follows from claim 18. Zulip's report says requests that differ only in their cookie are treated as identical; it names no such path, and the example carries none of its particulars | |
| 20 | Settings can overrule headers: Google documents a mode that ignores them | A mark alone | supported | Google caching overview, the force-cache mode | |
| 21 | web.dev prefers the whole site and allows a hostname for static files; we say start with the second | Start with a hostname | supported | web.dev "Setup and configuration". Round 1's wording, unaltered | |
| 22 | Static files are the first kind; nothing else passes through, so no per-user response can be stored there | Start with a hostname | own inference | Labelled "our reasoning" and listed. Holds while that hostname serves only those files | |
| 23 | The cost: pages not stored near users, nothing else gains the shorter connection; move the whole site when users far away need pages sooner or the origin needs relief, once every response is sorted and tested | Start with a hostname | own inference | Labelled "our timing"; the list covers both the cost and the timing. Consistent with the page's first test and with the gain web.dev describes for responses that cannot be stored | |
| 24 | The decision picture and its description | Picture | own inference | Matches the short answer and table word for word on all three kinds and on the "no CDN yet" box | |
| 25 | Alt text: behind a hostname for static files only, just the versioned-file answer applies | Alt text | supported with a wording fix | True, but not in the picture | R3 |
| 26 | Caption: ours; per user, all three steps | Caption | own inference | Matches | |
| 27 | Cloudflare, 2017: a parser bug on edge servers returned memory that could hold other customers' cookies and tokens | What it costs | supported | Cloudflare 2017 report, opening. Reworded only | |
| 28 | GOV.UK, 2018: features only its vendor offered made several providers slightly harder | What it costs | supported | GOV.UK 2018 report: "complicated slightly" | R7 (optional, ledger) |
| 29 | GOV.UK's origin accepts connections from its CDN and its own office alone | What it costs | supported | GOV.UK manual, the access controls on origin servers | |
| 30 | Left open, an origin could be reached around the CDN | What it costs | own inference | Labelled "our reason" and listed. The manual gives no reason of its own. Holds | |
| 31 | We have no figures by kind of site | Rough numbers | supported | Agrees with the research notes; the only remaining figure is one operator's | |
| 32 | The Almanac, a report from a crawl of websites; different sites, one datacentre, a slowed connection | Rough numbers | supported | Almanac "Caveats and disclaimers": traffic shaped synthetically, a single datacentre | |
| 33 | Reverted at 18:20; in all, a user opening the app got another user's data 149 times | How it fails | supported | Zulip "Incident summary" and "User impact details" | |
| 34 | The report logs the first wrong response at 17:53 | How it fails | supported | Zulip "Incident summary" and timeline | |
| 35 | Zulip kept the default: no cookies | How it fails | supported | Zulip "Vary": "(essentially default) configuration" | |
| 36 | So two users could share a cache key | How it fails | supported | Same section: requests alike but for the cookie are treated as identical for caching | |
| 37 | The record's lifetime was 60 seconds, yet some clients kept reaching the CDN for hours | How it fails | supported | Zulip timeline, the 18:20 entry | |
| 38 | Railway: for 52 minutes the edge obeyed the headers it was given and stored most GET responses that had none | How it fails | supported | Railway "What Happened?"; 10:42 to 11:34 is 52 minutes | |
| 39 | RubyGems.org: a possible leak a plain request did not show; only the compressed response was stored | How it fails | supported | RubyGems advisory, title and "Technical detail" | |
| 40 | GOV.UK uses Fastly | How it fails | supported | GOV.UK manual, opening: "GOV.UK uses Fastly as a CDN" | |
| 41 | For under an hour that day, visitors saw an error page not its own | How it fails | supported | GOV.UK 2021 report: "For less than an hour"; the page "was outside our control" | |
| 42 | Traffic was beginning to move as the first CDN recovered | How it fails | supported | GOV.UK 2021 report, "Resolving the incident" | |
| 43 | Three choices for a CDN outage: wait, a second CDN, DNS at the origin | How it fails | own inference | Labelled "the list is ours" and listed. GOV.UK's account shows the first two | |
| 44 | DNS at the origin is the hardest: closed to all but the CDN, the full load, and both accounts show DNS changes arriving slowly | How it fails | supported with a wording fix | The first reason is the page's own advice to close the origin. The second is its 4.3 times; by GOV.UK's 93% it would be about 100 ÷ 7 = 14 times. The third is true of Zulip's and GOV.UK's reports, not of the two accounts in this section. Slow DNS also slows the switch to a second CDN, so it is a reason the choice is hard, not one that sets it apart | R4 |
| 45 | Purge everything: the full load, 4.3 times in our example, until the edge refills; narrow purges limit it | How it fails | own inference | Listed. 2,000 ÷ 460 = 4.35. Google's invalidation overview presents narrow matchers as a way to "minimize backend load" | |
| 46 | web.dev names long lifetimes with purging for content that changes, where purging is near-instant | Going deeper | supported | web.dev "Removing resources from the cache" | |
| 47 | CloudFront's documentation recommends versioned names for files that change often: a purge cannot reach copies in browsers | Going deeper | supported | AWS invalidation page, first reason: a user may keep a locally cached version until it expires | |
| 48 | The example address `/orders/a.ico` | Going deeper | own inference | Listed as ours. Not in Gil's post | |
| 49 | Self-check answers 1 to 3 | Check yourself | own inference | Listed. Each agrees with the body | |
| 50 | Read next: the GOV.UK post and the AWS page are short | Read next | supported | Lengths as fetched: about 1,400 and 430 words of text | |

## HTTP caching statements, against the standard

- **`max-age`.** A number of seconds after which the response is stale.
  Section 4.2.1 has a shared cache fall back to it when `s-maxage` is
  absent, so it binds browsers and shared caches alike. Supported.
- **A year.** 365 × 24 × 3,600 = 31,536,000. Correct.
- **`s-maxage=30, max-age=0`.** For a shared cache, `s-maxage` overrides
  `max-age`, so a CDN may reuse the response for 30 seconds. A browser
  ignores `s-maxage` and applies `max-age=0`: the response is stale at once.
  The standard does not say the browser must not store it. The page's
  "browsers do not" says more than that. R1.
- **`private` and `no-store`.** As the page says. The reason for sending
  both is labelled as ours where it stands and in the list, and it holds.
- **The code block.** All three values are valid.

## Pictures

**`near-and-far.svg`: the composition is now our own.** I opened the first
figure of the web.dev article again. It is two side-by-side comparisons
stacked as rows, "without CDN" above and "with CDN" below, split by a rule,
with a phone on the left, the origin on the right, timings on the arrows and
a dotted line for an existing connection. The redrawn picture has none of
that. It is one path read downwards: a user, a short arrow, an edge server
that asks whether it holds a copy, a "yes" branch to a box at the side for a
hit, and a "no" arrow down the long way to the origin. There is no
with-and-without comparison, no rule, no dashed line, no timings.

Other figures in the sources, compared:

- web.dev's second figure (two globes with routes): no likeness.
- The GOV.UK manual's figure (a staircase of fallbacks from origin to stale
  copy to mirrors): a branching chart, but of a different thing, laid out
  across the page with five steps. No likeness beyond boxes and arrows.
- MDN's two diagrams (kinds of cache in a chain; request collapse): judged
  by their text descriptions only, since I could not render them. Neither
  describes a single yes-or-no fork.
- The other pages fetched carry no diagram of a request's path.

Its alt text matches the drawing step for step, and matches the drawing's
own description. The caption, "One request, top to bottom", is accurate.

**`three-questions.svg`.** The "no CDN yet" box and the "never store it" box
now carry the full instructions. Its description matches. Its alt text adds
one sentence the drawing does not show (R3). The caption matches.

## Do all parts give the same instruction?

Yes. The per-user rule appears with all three steps in the short answer, the
table, the decision picture, its description, its alt text, its caption, the
defence under "How it fails", and self-check answers 1 and 3 (answer 3 adds
"purge it", which fits its scenario). **No part stops at "mark it".** The
table row says "Mark it" without the directive, which the code block below
supplies. Lifetimes agree everywhere: a year; a short lifetime that you
state. The "no CDN yet" rule now says "and give them a year" in all four
places.

## What was cut

Checked for each cut that no reference dangles, no claim rests on a removed
ledger row, and no ledger row lists a use that is gone.

| Cut | Result |
|---|---|
| The `immutable` directive and its ledger row | Not on the page. One access cell still names it among the parts of a Cloudflare page that were read, which is accurate |
| `Set-Cookie` and its use in the RFC row | Gone from both |
| One company's hit-ratio figures and their row | Gone; the sentence that counted "two operators" was replaced |
| The share from the annual survey | Gone; the row now lists the handshake medians only |
| The warning about purge calls and its row | Gone from both |
| The cost of harder debugging | Gone from the body and from the list |
| Two kinds of charge | Gone; the row now says "The price per gibibyte" |
| One reading pick and the note that it was read in part | Gone; the ledger row for that article remains, as it should |

## Close wording

No run of words in the changed text follows a source closely without
quotation marks. Checked in particular: the DNS sentence (web.dev has "point
at the CDN provider"; the page shares three common words), the cache key
sentences, the outage paragraph, and the sentence on DNS changes. One
leftover in a ledger cell is R7.

## Ledger findings

- No access level is overstated. Nothing rests on `abstract only`,
  `secondary summary`, `model memory` or a refused source. No talk is
  implied to have been watched.
- Two rows under-record: R5 and R6.
- Read more fully than the log records for this page: RFC 9111 section
  4.2.1 and the `max-age` and `no-store` entries of section 5.2.2, by this
  checker. The level stays `partial read`.
- The list of our own reasoning labels every new piece of reasoning: the
  three steps, the year for browsers, the lookups, the `/me` example, the
  open origin, what the hostname gives up and when to move, the three
  outage choices, both pairings, the year in seconds, both drawings. One
  line needs R2.
- The statement that pictures in the sources were not seen remains true of
  the research and the writing. Fact checkers have now viewed three: two in
  the web.dev article and one in the GOV.UK manual.

## Link findings

The diff adds no link. Three source links and their rows were removed along
with the text that used them. The 18 source addresses opened today all
resolve and hold what the page says. The picture paths resolve.

## What I could not check, and why

- MDN's two diagrams as drawings: no tool at hand to render them. Their
  text descriptions were read.
- Google's price list was not opened again. Its sentence lost a clause and
  gained nothing.
- The sources the notes record as refused or failed. They support nothing
  on the page.
