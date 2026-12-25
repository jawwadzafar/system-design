**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/use-a-cdn.md` (step 31).
Read: the page, its three SVGs, and phone screenshots 01 to 15 (light), plus
dark versions of 02, 03, 05 and 06. Nothing else.

No blocking confusion from the top through "How it fails". Nine slowing
findings, listed below. My restated short answer was right and my three
self-check answers matched.

## Short answer restated (without looking)

A CDN is a rented cache near your users, so put there only what is identical
for everyone: versioned files for a year, public pages at fixed addresses for
a short lifetime you state, and per-user responses never, marked
`private, no-store`; if you say nothing, the CDN's default decides. If your
users are near your servers and the servers have room at peak, skip the CDN
for now, but still name files by version so that browsers keep them.

## Do the short answer, table, decision picture and self-check agree?

Yes on the core instruction, including the edge cases I could test:

- **No CDN yet.** Short answer: users near AND servers have room. Prose: "if
  both answers are no". Picture question 1: "far, OR short of room?" with
  "no" leading to "No CDN yet". Self-check 1 and 2: same wording as the short
  answer. These are the same condition. One "yes" out of two means a CDN in
  all four places.
- **"Name files by version anyway, for browsers."** Present in the short
  answer, the prose, the picture's stop box and self-check 2.
- **Three kinds.** Same three labels, same three actions and same headers in
  the short answer, the table, the picture and self-check 1. The picture asks
  "differs per user?" first, so a response that is both per-user and
  versioned lands on "never store", which is the safe reading.
- **Lifetimes.** "A year" everywhere. "Short lifetime that you state"
  everywhere; the table's 30 seconds sits inside the picture's "seconds to
  minutes".

Three places where they do not give quite the same instruction:

1. **Marking is presented as sufficient in the short answer, the table, the
   picture and self-check 1, and as insufficient in "How it fails".** The
   short answer says "Mark it `private, no-store`" and "Say nothing and the
   CDN's default decides", which I read as: say something and you decide.
   Zulip said it and still leaked. Only "Say it in every response" (one
   sentence, "the CDN's own settings can overrule your headers") and the
   Zulip defence ("then test through the CDN") carry the second half. The
   picture's red box and self-check 1 stop at the mark. Self-check 3 does add
   "test through the CDN with two accounts".
2. **"Start with a hostname for static files" is in none of the four.** If I
   follow it, the public-response row of the table and the picture's
   bottom-right box do not apply to me yet, because those responses never
   pass through the CDN. The picture reads as if a CDN means all three kinds
   pass through it.
3. **Self-check 2 says "give them a year"; the short answer's no-CDN sentence
   and the picture's stop box only say "name files by version".** A reader
   who stops at the short answer renames the file and may not set the
   lifetime. Small, but it is a difference in the instruction.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | In plain words | "A request lands on a nearby edge server." | How. The page never says how a user's request comes to reach the CDN and not my servers. Much later Zulip's "revert was a DNS change" and GOV.UK "switch by changing DNS records" imply that DNS points at the CDN, and I had to work backwards from there. | slowing |
| 2 | Then: sort every response | `max-age=31536000, immutable` | `max-age` is never explained (who obeys it: browsers, the edge, both?), while `s-maxage` gets a sentence. I guessed 31536000 is a year in seconds; the page does not say. | slowing |
| 3 | Then: sort every response | "`immutable` tells a browser the response will not change in that time." | And so the browser does what differently? The effect is not stated. | minor |
| 4 | Then: sort every response | "`s-maxage` sets a lifetime for shared caches only, and browsers ignore it." | Then what does the browser do with the home page: keep it, or ask every time? Do I need another directive beside it? I could not write the full header for this row with confidence. | slowing |
| 5 | Then: sort every response | "`private` forbids a shared cache to store a response and `no-store` forbids every cache." | If `no-store` forbids every cache, why also `private`? Reads as redundant, and nothing says why both. It also means the browser keeps nothing; is that intended for every per-user response? | slowing |
| 6 | Then: sort every response | "sort every response into three kinds" | Where does a response go that is not per user but not identical for everyone either (differs by language, by compression, by query string)? Or an unversioned image? The picture's default sends them to "public response at a fixed address", but the prose defines that kind as "the same for everyone who asks". | minor |
| 7 | Say it in every response | "Fastly's header-parsing rules give a cacheable response with no lifetime headers 2 minutes." | Had to read it three times. "Cacheable response" is not defined: cacheable by whose judgement? | minor |
| 8 | Say it in every response | "Read both." | Both what? I think: your headers and the CDN's settings. Could also be both vendors' docs. | minor |
| 9 | Start with a hostname for static files | "Start with the second." | When do I move to the first? If I start here, public pages and per-user responses never touch the CDN, so two of the three rows are idle and the "arrives sooner even if not stored" gain from "In plain words" is given up. None of that is said. See agreement note 2. | slowing |
| 10 | What it costs | "An origin to close. GOV.UK firewalls its origin so that only the CDN and its own office can connect." | Why must it be closed? What happens if it is left open? The reason is not given, so I cannot tell whether this is required or one team's habit. | slowing |
| 11 | What it costs | "0.08 US dollars for each gibibyte ... first 10 tebibytes a month" | Units not explained, and no worked figure, so I cannot say whether my bill would be ten dollars or ten thousand. The 2,000 requests a second example is never priced. | minor |
| 12 | Rough numbers | "the secure handshake" | Not named in "Before you read", which says only "a new connection costs round trips". I assumed it is that. | minor |
| 13 | How it fails, Zulip | "The CDN chose which requests could share a response from its own settings, and those Zulip picked left cookies out." | Left cookies out of what? The idea that a CDN decides two requests are "the same" by comparing some parts of them is only taught in "Going deeper" (cache key). Here it is asserted. I got the gist (the CDN's settings, not the headers, decided) but not the mechanism, and this is the page's main incident. | slowing |
| 14 | How it fails, Zulip | "gave one response to requests for the same object arriving together, despite those marks" | So a correctly marked response can still be handed to two users. This contradicts what I took from the short answer, and the page does not stop to say so. See agreement note 1. | slowing |
| 15 | How it fails, defence | "only the compressed response its real client asks for was stored" | Why would the compressed one be stored and the plain one not? Asserted, not explained. I accept the lesson (test with real headers) without understanding the cause. | minor |
| 16 | How it fails, CDN fails | "decide beforehand what you do when the CDN is down" | Decide between what? The only option shown is a second CDN. Can I point DNS straight at the origin? The page says elsewhere the origin is firewalled, would see 4.3 times its load, and that DNS changes took hours to take effect for Zulip. I could not act on this defence. | slowing |
| 17 | How it fails, purge | "purge narrowly" | Narrowly by what? Tag, hostname and prefix appear only in "Going deeper". | minor |
| 18 | Going deeper | "the Alexa list" | Not explained. | minor |

## Terms used before explained, or never explained

- `max-age`: never explained (its sibling `s-maxage` is).
- "cacheable response", "cache policy" (Say it in every response): never explained.
- "secure handshake": not in the prerequisites as worded.
- gibibyte, tebibyte: never explained.
- "static files" (heading and section): used as if known; presumably the
  versioned files plus images, but the page's own term up to then is "a file
  named by its version".
- The idea of a cache key: needed for the Zulip paragraph, defined only in
  "Going deeper".
- "GET responses" (Railway): fine for me as a programmer; noted only.
- Explained in place and fine: CDN, edge server, origin, purge, `private`,
  `no-store`, `s-maxage`, single point of failure, `Vary`, tag, web cache
  deception.

## Self-check answers (written before opening the answers)

1. Mine: versioned files for a year; public responses at a fixed address for
   a short stated lifetime; per-user responses never, marked
   `private, no-store`; and no CDN at all if users are near and servers have
   room. **Matched.**
2. Mine: no CDN, since users are in the same city and the servers are a third
   busy. Rename `app.js` to carry a version or hash and give it the year-long
   header so browsers keep it. **Matched.** (I added the header only because
   I had read the table; the short answer alone would not have told me.)
3. Mine: `/me` is per-user but carried no `Cache-Control`, so the CDN's
   default stored it and served it to someone else. Add `private, no-store`,
   purge the stored copy, test through the CDN with two accounts.
   **Matched.**

## Pictures

- **near-and-far.svg** (slice 02, light and dark): two rows, user to origin
  directly, and user to edge server with a dashed arrow on to the origin.
  Readable at phone width in both themes; the notes underneath are legible.
  It shows requests only, no answers coming back, which is fine.
- **Three-kinds table** (slice 03, light and dark): fits the width, no
  sideways scroll. The code wraps mid-token: `max-` / `age=31536000,` /
  `immutable`, and `private, no-` / `store` (the same break happens in the
  short answer box). Readable, but someone copying by eye could get it wrong.
  Minor.
- **three-questions.svg** (slice 05, light and dark): three numbered
  questions, a grey stop box, a red "never store" box and two blue outcome
  boxes. All text legible, yes/no labels sit clearly beside their arrows,
  colours hold in dark mode. Question 3's box holds a question and a
  statement together; it still reads correctly.
- **origin-load-by-kind.svg** (slice 06, light and dark): two stacked bars,
  2,000 against 460, with a three-line key. Legible in both themes. The
  small segments of the second bar carry no individual numbers but
  "60 + 100 + 300" under it does the job.

Nothing is blank or unreadable in any slice.

## Where I would stop

After "The decision in one picture". What I had by then was complete enough
to act on and, as far as I can tell, true, provided I had not skimmed the one
sentence saying the CDN's own settings can overrule headers. A reader who
stops after the short answer has a rule that the Zulip section later shows to
be necessary but not enough.

## Layers

I could follow everything down to and including "How it fails", with the
slowing points above; the Zulip paragraph (rows 13 and 14) was the hardest.
"Going deeper" did not lose me: the cache key paragraph in fact repaired my
understanding of Zulip, which suggests one sentence of it is wanted earlier.
"Long lifetimes, with a purge on every change" and "The extension trick"
were both clear.

## The three changes that would help most

1. The short answer, picture and self-check 1 let me believe that marking a
   per-user response settles it; "How it fails" shows a marked response
   leaking, by a mechanism (which requests the CDN treats as the same) that
   is only taught in "Going deeper". The gap between "mark it" and "mark it,
   and check the CDN's own settings, and test" is the thing most likely to
   hurt a reader who stops early.
2. "Start with a hostname for static files" is not reconciled with the three
   kinds: the picture and table read as though all responses pass through
   the CDN, and nothing says when to move to the whole site or what is given
   up meanwhile.
3. The page never says how requests reach the CDN (DNS), though both
   incidents and the defence for a CDN outage depend on it; and that defence,
   "decide beforehand what you do", names no options I could choose between.
   The reason for closing the origin is missing for the same cause.
