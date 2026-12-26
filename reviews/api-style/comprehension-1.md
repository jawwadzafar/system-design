PASS

Comprehension review, round 1, step 41, `content/decisions/api-style.md`. No blocking confusion from the top through "How it fails". There are a number of slowing ones.

## Short answer, restated from memory

Use HTTP and JSON by default, choosing per kind of caller. Move to gRPC for services you control when you need streams, a deadline carried down a chain, or a measured encoding saving; move to GraphQL for screens or outsiders only when they need varied mixes of related data, you cannot build endpoints for each, and you will batch lookups and cap query cost.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Short answer | "your interface file" | Not yet introduced; I did not know what file until "In plain words". | minor |
| Short answer | "batch its lookups" | Batching is explained much later, under "Rough numbers". | minor |
| In plain words, gRPC | "A tool generates the code both sides use, and it travels over HTTP/2" | "It" reads as the generated code. I had to work out that the calls travel. HTTP/2 is not explained until "How it fails". | slowing |
| First: who is calling? | "and ship again when you change it" | Ship what, and who ships? I re-read it: the caller must redeploy. | slowing |
| A service | "deadline" | Bolded but not defined. I was not told how it differs from the timeout taught earlier (a point in time that is passed on?). | slowing |
| A service | "measured encoding or message size to be a real cost" | No hint of how to measure it or what "real" would look like. I could not act on this. | slowing |
| What it costs, gRPC | "You operate what surrounds it. Dropbox described ... how much it built around gRPC" | Surrounds it with what? Nothing is named, so I learned no actual cost. | slowing |
| What it costs, GraphQL | "Persisted queries ... keep such requests short" | Why short matters for GET (the query goes in the URL?) is not said. | minor |
| Rough numbers | "GitHub counts these as requests when scoring; reading them as your server's lookups is our step" | Read three times. It sounds like a footnote to the author, and "requests" here means something other than it does in the next paragraph. | slowing |
| Rough numbers | "So counting requests does not limit load" / "scores each query in points" | I inferred that one client request can cost thousands of lookups. How points relate to the 5,101 is not said. | slowing |
| Rough numbers | "about one lookup per level" | The result for this example is not stated (three lookups?). | minor |
| Client settings break a rollout | The whole story | "Kept calling removed servers", an "aggressive reconnect setting", "a balancing policy that reconnects on its own", a "cloud network table", then DNS failing: a chain of assertions. I could not see why the policy reconnects, what the table is, or why a full table breaks DNS. The defence, "treat client connection settings as part of server rollouts", gives me nothing concrete to do, and there is no way to spot it. | slowing |
| Waiting almost for ever | "the two ends can disagree on whether it succeeded" | Why is not said. I guessed: the server finishes after the client gave up. | minor |
| Waiting almost for ever | "A long-lived stream instead needs keepalive" | "Instead" of a deadline, which I only got on re-reading. | slowing |
| Waiting almost for ever | "age limits once their grace period runs out" | Age limits on what? "Connection age limit" and "grace period" are never introduced here. The sentence is very dense. | slowing |
| Reused field number | "field numbers" | The page never says you give each field a number in the interface file. I worked it out from the example. | slowing |
| GraphQL: a success that failed | "by operation" | "Operation" is not defined. Per named query? | minor |
| GraphQL: one query takes the service down | Heading, then only "Defence:" | No failure is described and there is no way to spot it. I had to connect it back to "Rough numbers" myself. | slowing |
| Same | "limit depth, breadth, repeated fields and batched operations" | A list of unexplained things. "Batched operations" sounds like the "batching" the page just recommended, but here it is something to limit. | slowing |

## Terms used before, or without, explanation

- Interface file: used in the short answer, explained shortly after.
- Batch: used early, explained in "Rough numbers".
- HTTP/2: partly explained late (long-lived, many requests).
- Deadline: never really defined.
- Encoding: never explained.
- Contract ("Each extra style is another contract to keep"): never explained.
- Field number, connection age limit, grace period, operation, depth, breadth, batched operations: never explained.
- Balancing policy, cloud network table: never explained.

## Check yourself

1. Mine: HTTP and JSON, since a browser is in the second group and one screen-shaped endpoint is enough. Matched.
2. Mine: gRPC for the stream; set up keepalive with reconnection, and per-request balancing. Mostly matched. The answer asks for balancing "that accounts for long-lived streams and requests", but the body never says how to balance streams, and a per-request balancer does not obviously help one long stream. The fact behind it ("cannot be moved once started") is only in "Going deeper". "Heartbeat" appears nowhere in the body. Also, "With gRPC, plan two things" names request spreading and a deadline, so a reader may give "deadline" as one of the two, and the answer says the opposite for streams. (slowing)
3. Mine: requests follow the existing connections; balance per request or close connections by age. Matched.

## Pictures

- `three-ways-to-ask`: three stacked boxes showing the same question as a URL, a function call and a field query, and who decides the reply's fields. Readable at phone width in light and dark. "The interface file fixes them" needs the line above to know "them" means fields; it was the one line I re-read. The boxes show requests only, no sample reply, which is acceptable.
- `which-style`: a two-step decision tree. Readable at phone width in light and dark, and the long "no" line is easy to follow. "and you will batch, limit cost" is clipped wording that only makes sense after the bullet list.
- Screenshots: I viewed light 01 to 13 and dark 02, 03 and 04 (which hold both pictures). No picture was blank.

## Where I would stop

After the decision picture and the paragraph under it. By then I could choose a style, and what I had was complete for choosing, apart from not knowing what batching and query limits involve. It was not enough for running the choice: the balancing and deadline traps are flagged ("plan two things"), so a stop there would not mislead me for gRPC.

## Layers

I could follow everything through "How it fails", with effort on the rollout story and the stream paragraph. "Going deeper" did not lose me. "A Google Cloud article suggests that the common OpenAPI style is best seen as remote function calls with their own mapping onto HTTP" took a second read, and "resource style" in its heading is a term the page never used before.

## Three changes that would help most

1. Give "one query takes the service down" a sentence saying what happens and how to see it, and explain or drop depth, breadth and batched operations.
2. Untangle the long-lived stream paragraph and check answer 2 against the body: say what age limits and grace period are, and what balancing a stream needs.
3. Rewrite the client-settings rollout story and the "GitHub counts these as requests" sentence so each step follows from the one before.
