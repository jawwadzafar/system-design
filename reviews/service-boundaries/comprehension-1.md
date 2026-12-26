**Verdict: PASS.** No blocking confusion from the top through "How it fails". Several places slowed me, mostly around what to do when a test fails.

# Comprehension review, round 1: Where do you draw a service boundary?

## Short answer, restated

Cut around a thing the business does, keeping its rules and data together, not by screen, logic and database layers or by table nouns. Check each line: no rule needs a transaction across it, the sides mostly change separately, common requests do not ping-pong and one team can own each side; if it cannot pass the first three, do not cut there.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Short answer | "If no line passes the first three... A side too big for one team is a reason to cut inside it" | "No line" and "cut inside it" made sense only after the table. | slowing |
| In plain words | "gives the underlying test... hide a design decision that is likely to change" | Called "the underlying test", but I could not connect it to any of the four tests, and no parcel example shows a hidden decision. | slowing |
| Test 1 | "So does a fact that both sides would change" | "So does" points back awkwardly, and "fact" (a field? a row?) has no example. | slowing |
| Test 1 | "we would allow a shared transaction... Note it in case you split later" | An exception to the test I had just learned. The picture and the table do not show it, and it does not say where to note it. | minor |
| Test 2 | "Take the side that changed less often" | These are candidates, perhaps tangled in one codebase. How do I decide which side a past ticket touched? | slowing |
| After the tests | "a failed test 2 does not overrule it" | Only test 2 is named. I do not know what happens if a security or load line fails test 1 or 3. "Crash isolation" is also not explained. | slowing |
| Table | "Move the disputed rule or data to the other side and retest" | For test 1 I can see the disputed rule. For a failed test 2 (changes together) I do not know what the "disputed" piece is or how to find it, and no example shows it. | slowing |
| Table and second picture | Table: "Only test 4 fails: Keep this line". Picture: test 4 "no" goes to "Find a finer line", with no way on to "Draw the line" | From the picture I thought a test 4 failure means this line is not drawn. The table says the opposite. | slowing |
| Reading the other side's data | "the reader keeps a copy" | "Reader" means the side that reads, but I first took it to mean me. | minor |
| Try it | "If that needs one transaction over both... If it still fails" | It does not say how to tell whether it needs one, or what the retest shows after pricing only quotes. The first example reaches a verdict and this one does not. | slowing |
| What it costs | "turns some single commits into work across two owners" | Test 2 just used "commits" for version control. Here it seems to mean database commits. I re-read it. | slowing |
| Too small to work alone | "You pay for distribution, the parts stay coupled" | Neither "distribution" nor "coupled" is taught. I guessed from general programming. | minor |
| Many parts, one tangle | "Four types of service were agreed, by technical role" | The roles are not named, so "services mixed the roles" is abstract. It is also unclear why mixing them caused the loops. | minor |
| Going deeper | Helland's "entity" | It follows "entity services", presented as bad, and here "entity" means something else. | slowing (does not count against the page) |

## Terms used before explained, or never explained

- coupled
- distribution
- microservice (in "How it fails" and the reading list)
- domain ("domain lines", "from the domain"): only "domain-driven design" is glossed
- batch (appears only in the second picture; the text says "one call that asks for everything at once")
- crash isolation
- contract (half explained under "A contract to keep")

## Check yourself

I read the page source, so the answers were in view. Treat this as a weaker check than a blind one.

1. A rule needing one transaction across them, mostly changing together, or common requests bouncing, when moving the piece does not fix it. Also when in doubt. **Matches.**
2. The limit and count move to loans, which owns the rule; members keeps personal details; loans asks members or keeps a copy. **Matches on the main line.** I would not have thought on my own of moving the suspension status.
3. The cut follows nouns, so the parts change and release together. Regroup by business job or merge. **Matches.**

## Pictures

- **Two cuts:** the same small feature changes three layer boxes but only Tracking under the job cut. It is clear and readable at phone width, in light and dark. "Notifi-cations" is split but readable.
- **Four tests:** a top-to-bottom flow with a side exit per test, ending in "Draw the line". It is readable in light and dark. The side boxes are very terse ("Move and retest, or merge"), and the test 4 exit is a dead end that seems to disagree with the table (see above).

No picture was blank. I viewed light shots 01 to 11 and 13, and dark shots 02 and 04; I did not open the other dark shots or light 12.

## Where I would stop

After "Try it on the parcel tracker". By then I had the whole method, and it was consistent apart from the test 4 mismatch between picture and table. I would be missing the "spot it" signs for a boundary that is already wrong.

## Layers

I could follow everything down to and including "How it fails". "Going deeper" mostly holds; the entity and aggregate passages are dense and are where I would start skimming.

## Three changes that would help most

1. Show what "move the disputed piece and retest" looks like for a failed test 2, and finish the booking and pricing example with its verdict.
2. Make the second picture and the table agree on what happens to the current line when only test 4 fails.
3. Say how to assign past changes to two candidate sides that are not yet separated in the code.
