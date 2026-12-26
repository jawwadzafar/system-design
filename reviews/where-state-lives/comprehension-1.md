**Verdict: PASS** (no blocking confusion from the top through "How it fails"; several places made me re-read)

# Comprehension review, round 1: Where does state live?

## The short answer, restated

Do not keep anything in a server process that you cannot afford to lose; a login should be a server-side record, found by a random ID in a cookie, kept in the database until its traffic is a real load and losing it is acceptable. The browser may hold only things that do no harm if they come back old, and pinning a user to one server is only for speed or for an open connection.

## Confusions, in page order

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Short answer | "Not only in the server process." | As an answer to "where does state live?" it does not say where. "Not only" suggests the process is one of the right places, and the next sentence then warns me off it. | minor |
| Question 1 | "Is it an open connection?" | The questions are about pieces of data, and a connection did not read to me as data. | minor |
| Question 4 | "you can afford to lose it" | For a session, "losing it" means everyone signs in again. I only got that stated plainly much later, under "A machine dies". | minor |
| Question 4 | "used so often that your database feels it ... We know of no threshold" | I can measure the share of load that is session queries, but I have no idea what share should make me act. | slowing |
| Question 4 | "the database, which also counts as step 29's 'shared store'" | "Shared store" and "shared in-memory store" now mean different sets. The table under "A machine dies" then uses "A shared store" for only the in-memory one. | slowing |
| Why a login stays | "To take a token back at once ... access tokens" | The text was about cookies and sessions, then switches to "token" and "access token" with no word on whether these are the same thing. | slowing |
| Why a login stays | "immediate revocation may need extra communication inside the service" | I could not picture what communicates with what. | slowing |
| SQL | "seen_at", "ends_at", "30 minutes" | Two expiries (idle time and a fixed maximum) are used here but only named near the end, under "A copied session keeps working". I had to work them out from the query. | slowing |
| What it costs | "if you pin users" | "Pin" was not introduced. I assumed it means sticky routing. | minor |
| Rough numbers, traffic | "20 MB a second in each direction" | There is no conclusion. Is that a lot? Does it mean move to the in-memory store, or keep sessions small? It also assumes a write on every request, while the SQL above writes at most once a minute. | slowing |
| Rough numbers, measurement | "Moving sessions out cost capacity" | The replicated store got three extra machines and still served fewer users, which surprised me and is not explained. The disk row is in the same table, and I could not tell whether its disk counts as "moved out". "Replicated" is not explained. | slowing |
| Rough numbers, settings | "append-only file, synced once a second", "periodic snapshots" | Neither mechanism is explained, and I would not know how to check which my Redis uses. | slowing |
| A machine dies, table | "Committed writes, if its disk survives" | The column is "If that machine dies", and the other rows say what is **lost** ("All of it", "Nothing"). This row then reads as "you lose committed writes". It means the opposite. I re-read it and used the note below to work it out. This is the worst snag on the page. | slowing (close to blocking) |
| A release signs everyone out | "It also resists rebalancing ... move connections a few at a time" | This moves from lost sessions to open connections without saying so. I do not know how I would move connections a few at a time. | slowing |
| Session store emptied | "lost on eviction", "do not let it evict them" | Eviction is never explained, and "Before you read" only promises "a copy with an expiry". No setting is named, so I could not act on the advice. | slowing |
| A copied session keeps working | (heading, then only "Defence") | Every other failure describes what happens. Here I am not told how a session gets copied or what the harm looks like. | minor |
| Going deeper | "hashing the channel", "slow rollover", "unbounded memory" | I guessed: the channel name picks the server; servers are replaced gradually. "Rollover" is a guess. | minor |
| Going deeper | "two browser tabs break 'one at a time', so think before you overwrite a whole session" | "Think" is not advice I can act on. | minor |

## Terms used before or without explanation

- token, access token, revocation
- replica, replicated (used in Rough numbers and "A machine dies", with a link only at the latter)
- persistence, append-only file, snapshot
- eviction, evict
- pin (used as a synonym of sticky routing)
- rebalancing (explained only by the Asana example)
- WebSocket, stream, salted hash (no trouble for me as a programmer)
- Going deeper: hashing the channel, rollover

## Check yourself

1. Mine: on the server, in the database, with a random ID in the cookie, because I need to be able to end it at once. **Matches.**
2. Mine: the signature stops editing but the customer can send back an older cart with older prices; it could also pass 4 kB. Keep item IDs only and price on the server. **Matches.**
3. Mine: sessions are in process memory, and the release restarts the processes; stickiness does not help. Move them out, to the database. **Matches.**

## Pictures

- **The other server:** sign-in goes to server A, the next click goes to B, which has no session, so "sign in again". Clear and readable at phone width in both themes. The dashed red arrow carries the point well.
- **Four questions:** a flowchart from four yes/no questions to five places. Readable in both themes, and the most useful thing on the page. The boxes compress the wording: box 2 drops "can be fetched again", box 3 drops "the user may read it", and it says "hidden" where the text says "encrypted".
- The Python listing fits the phone width. The SQL listing does too.

## Where I would stop

After "Why a login usually stays on the server" and "When tying a user to a server is acceptable". By then I had the decision, the reason and something to copy, and it seemed complete for choosing. I would have missed the advice to give sessions their own store that does not evict, which changes how I would set up the "move it to an in-memory store" step. Nothing in the short answer or Question 4 warns me of it.

## Layers

I could follow everything through "How it fails", with re-reading at the table, the Redis settings and eviction. "Going deeper" was mostly followable; the first paragraph is dense on a phone and is where my attention dropped.

## Three changes that would help most

1. Make the "A machine dies" table say the same kind of thing in every row, so that the database row cannot be read as "committed writes are lost".
2. Explain eviction, and the two Redis persistence modes, in a few words where first used, and say what to check or set.
3. Give "Rough numbers" its conclusions: what the 20 MB a second should make me do, and why the measured in-memory store served fewer users despite more machines.
