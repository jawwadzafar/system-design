# Comprehension review: one-request, round 1

**Verdict: PASS.** Blocking confusions: 0. Slowing: 8. Minor: 9.

Read: `content/blocks/one-request.md` and phone screenshots 01 to 16 (light).
No 17 exists. Nothing else was read.

## Short answer restated

A request is a relay: the client finds an address, opens a connection, and
the request passes through a proxy to the application and its database, with
each machine waiting for the next. Its time is counted in round trips, whose
minimum is set by distance and not by code, and every hop has its own way of
failing.

This matches the page.

## Blocking confusions

None. I could follow every section from the top through "How it fails" and
could act on it. Three places are asserted more than explained (the thread
sizing rule, the TLS 1.3 "guess", the Slack incident). I got through each by
guessing, so they are rated slowing, not blocking. They are the nearest to
the line.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | In plain words / first picture | "Each step from one machine to the next is a **hop**" and, in the picture, boxes "Find the address" and "Open a connection" | The definition says a hop is machine to machine. The picture and later text ("So this hop usually costs nothing") also call the lookup and the connection set-up hops. "What it costs" then says every hop adds a round trip, straight after a hop that costs none. I had to decide for myself that "hop" means "stage". | slowing |
| 2 | First picture | "new: 2 round trips" | The text and second picture say three. Both are right (2 of set-up, 1 for the request), but on the first read the two figures looked like a contradiction. | minor |
| 3 | First picture | Blue line from the database box straight up to "A request leaves the client" | The line goes round the boxes, while its legend says the answer returns "through the same hops". The legend rescues it. | minor |
| 4 | Finding the address | "records it proxies" | "Record" is never defined. It returns in the Slack and AWS incidents ("removing a record", "an empty record"). I guessed: one name-to-address entry. "It proxies" I did not understand at all. | slowing |
| 5 | A new connection | "an old, duplicated attempt to connect must not be mistaken for a new one" | The reason is named, but not how three messages achieve it. I accepted it without understanding it. | minor |
| 6 | A new connection | "The client guesses which method of agreeing keys the server will accept, and sends its half of the key exchange in its first message." | "Keys" and "key exchange" are not explained. Why a guess saves a round trip is not said: there is no "before" to compare with (I assume the older version asked first, then sent). What happens when the guess is wrong is not said. I took "one round trip" on trust. | slowing |
| 7 | A reused connection | "the sender begins with a small amount of data and doubles it each round trip" | Why it is cautious, and what it costs me, are both missing. I had to infer that a large answer on a new connection needs extra round trips. Without that the paragraph is a fact with no consequence. | slowing |
| 8 | The application computes | "cores × (1 + waiting time ÷ working time)" | The rule is given and computed but never justified. I worked it out myself: a request that works 20 ms in every 100 uses a fifth of a core, so five threads keep one core busy. One clause would have saved a re-read. | slowing |
| 9 | The application computes | "Some servers serve many waiting requests from one thread, with an event loop. We read no primary source on that model, so we leave it out." | If my server is of that kind, I do not know whether the section above applies to me. The paragraph raises the question and declines it. | minor |
| 10 | Each call onward | "a queue at the caller", "the application encodes its response", "the replies unwind" | Three unexplained phrases in two paragraphs. Why a caller has a queue is not said. "Encodes" I read as serialising to JSON or similar; the page does not say. | minor |
| 11 | What it costs | "with one more owner" | Owner of what? A team? Stated in four words and not used again. | minor |
| 12 | Rough numbers | "69 to 73 ms" | A range, under a heading "median". The page does not say what the range is across. I guessed several pairs of regions. | minor |
| 13 | Rough numbers | "or 1 when resuming an earlier session" | "Resuming a session" is not explained anywhere. | minor |
| 14 | How it fails: the name | "While turning on signed DNS answers it hit failures and rolled back, removing a record the team believed was never cached... Resolvers that still held it expected signed answers" | "Signed DNS answers" is not explained. The page does not say what the removed record was, so I could not see why removing it broke anything, or why resolvers that "still held it" (after it was removed) expected signatures. I had to guess that the record is the one that announces "this name is signed". The lesson (a cached answer outlives your rollback) came through. The mechanism did not. | slowing |
| 15 | How it fails: the name | "Engineers restored it by 2:25 AM." | No start time, so the figure tells me nothing. Only "15 minutes" carries the point. | minor |
| 16 | How it fails: the connection never opens | whole subsection | It says how long the client retries, not why a connection would never open (I assume: nothing answers, because the machine is down or the messages are dropped). The other failure subsections each give a cause. | slowing |
| 17 | How it fails: the handshake | "carried its own list of trusted roots, about six years old" | Why an old list fails when an old root expires is left for me to work out: I assume the list held the expired root and not its replacement. | slowing |

Also minor, not in the table: in "A reused connection closes under you" the
page does not say what the client sees (an error, I assume). In the proxy
subsection, "503 means the server is overloaded" does not say which server.

## Terms used before they were explained, or never explained

- **record** (DNS): never defined; used four times.
- **"it proxies"** (of Cloudflare): never explained.
- **keys, key exchange**: never explained.
- **gateway**: introduced as the standard's word for reverse proxy, then never used again. It costs a term and buys nothing.
- **signed DNS answers**: never explained.
- **resuming an earlier session** (TLS 1.2): never explained.
- **event loop**: named, deliberately not explained.
- **content delivery network**: named twice as a later step, not explained. Acceptable as a pointer.
- **encodes its response**: not explained.
- **queue at the caller**: not explained.
- **thread pool**: used in "thread pool starvation" without definition. Guessable from "connection pool".
- Going deeper only: **methods**, **overhead**, **transport**, **Mbps**.
- HTTPS, HTTP/1.1, status codes, threads, cores, processes: assumed, and fair for this reader.

## Check yourself

Answered before opening.

1. *Three properties.* Mine: time is counted in round trips; distance sets a
   floor that code cannot remove; every hop can fail, each in its own way.
   **Matches.**
2. *Southeast Asia to western Europe, new TLS 1.3 connection per call.* Mine:
   three round trips, 3 × 170 = 510 ms, before the server works. Reuse the
   connection and later calls cost 170 ms; or shorten the distance, for
   example with a proxy near the client. Faster code does nothing.
   **Matches.** (The page's answer does not mention the nearby proxy, which
   the page itself taught. Not a mismatch.)
3. *Certificate errors after a deployment.* Mine: certificates are checked
   only at connection set-up. A certificate or trusted root had already
   expired; open connections hid it; restarting forced new handshakes. Stop
   deploying, then fix the certificate or the trust list. **Matches.**

All three could be answered from the page alone.

## Pictures

- **Hop by hop** (screenshot 02). Readable at phone width; all text legible.
  Shows the five stages top to bottom with the time cost of each. Two rough
  edges, both in the table: "2 round trips" against the page's "three", and
  the blue return line that bypasses the boxes while its legend says it
  passes through them. Not blank, not broken.
- **Round trips timeline** (screenshot 04). Readable at phone width; the
  best thing on the page. I understood at once why the TCP confirmation and
  the first TLS message share one arrow ("confirm, send keys"), which the
  prose alone left unclear. One rough edge: the labels on replies ("agree",
  "keys, certificate", "the answer") sit at the client's side of an arrow
  that starts at the server; the arrowheads settle it.
- **Table of medians** (screenshot 07). Fits the width, readable.
- **Sources table** (screenshots 12 to 16). Renders as stacked cards,
  readable. It is four screens long, but it is after the navigation, so it
  did not get in my way.

## Where I would have stopped

At the end of "Rough numbers", after "What it implies". By then I had the
chain, the count of three round trips, the price at a real distance and the
reuse remedy: complete and, as far as I can tell, true. I would have come
back for "How it fails" when something broke. On a phone with interruptions,
"How it works" is the long stretch (about three and a half screens); its
subheadings state their conclusion, which made it easy to resume.

## Layers

Followed everything down to and including "How it fails", with the slowing
points above. "Going deeper":

- "Zero round trips": followed.
- "Latency, not bandwidth": followed.
- "The application dominates": lost at "For the tenth of methods with the
  highest overhead, the median was 38%". "Methods" and "overhead" are not
  set up, and "processing of the call" is vague. The closing two sentences
  recovered the point.
- "Pool size is argued": the HikariCP position ("a small pool with threads
  waiting") is asserted with no reason, and the page says its evidence was
  not seen. I learned that people disagree, not why.

The end-of-page navigation says "Next on the path: step 21" from step 9 and
lists eleven unwritten steps. I understood it, but it reads oddly.

## Non-blocking items, the eight most useful

Each pairs an addition with a cut so the page does not grow.

1. **Justify the thread rule** (row 8). Add one clause: a request that works
   20 ms in every 100 uses a fifth of a core, so five threads fill one core.
   Cut: "That is a speaker's example, not a measurement." and trim "a staff
   engineer at eBay ... in a conference talk" to the name.
2. **Say what the Slack record was** (row 14). Replace "removing a record
   the team believed was never cached" with words that say the record is the
   one that tells resolvers to expect signed answers. Cut: "Slack published
   an account of a day in 2021." down to "Slack, 2021:".
3. **Give the TLS 1.3 saving a "before"** (row 6). Say the older version
   first asked which method to use and then sent keys, and 1.3 sends its
   half at once on a guess. Cut: "the version standardised in 2018" and the
   sentence on why TCP has three messages (row 5), which is asserted and not
   used again.
4. **Give "the connection never opens" a cause** (row 16). Open with: if the
   server is down or the messages are dropped, nothing answers. Cut: "We did
   not check today's resolvers." in the subsection above, or the "2:25 AM"
   sentence (row 15).
5. **Make "hop" mean one thing** (row 1). Either call the lookup and the
   set-up "steps" in the text and the picture, or widen the definition to
   "each stage a request must pass". No length change.
6. **Give slow start its consequence** (row 7). Add: so a large answer on a
   new connection needs extra round trips. Cut: "Reuse helps a second way."
7. **Define "record" once and drop "it proxies"** (row 4). "Cloudflare, a
   large DNS provider, documents a default of 300 seconds." Use the saved
   words for "a record: one entry mapping a name to an address".
8. **Say why the six-year-old list failed** (row 17). Add: it held the
   expired root and not its replacement. Cut: "The HTTP standard calls the
   reverse proxy a gateway" (an unused term), keeping "to the client it is
   the server, and it forwards requests inward".

Smaller, if there is room: change the first picture's "new: 2 round trips"
to "new: 2 round trips of set-up"; drop or resolve the event-loop paragraph
(row 9).

## The three changes that would help most

1. Justify the thread sizing rule in one clause (item 1).
2. Say what the removed record was in the Slack incident (item 2).
3. Give the TLS 1.3 "guess" its before-and-after, paid for by cutting the
   unexplained reason for TCP's three messages (item 3).
