**Verdict: PASS** (no blocking confusion from the top through "How it fails")

# Comprehension review, round 1: How do you add search?

## Short answer, restated

Use the database's own full-text search first, and move to a separate search engine only when ranking, load or a missing feature still falls short after cheap fixes. The engine is a copy, so feed it from a log of changes, check permissions against the database before showing results, and be able to rebuild it.

## Screenshots are behind the page

The phone screenshots do not show the current text. Re-shoot them before relying on them.

| Screenshot says | Page file says |
|---|---|
| "no row has an empty `search`" | "no row has a null `search`" |
| the Defence paragraph has no mention of directly shared notes | "and any notes shared with them directly" |
| "until the page is full." | "until the page is full or the engine has no more." |

I judged the wording from the page file, and layout and pictures from the screenshots.

## Confusions, in page order

| Section | Words | What I did not understand | How bad |
|---|---|---|---|
| First: try the database | `@@`, `plainto_tsquery`, `ts_rank` | The query is not walked through. I guessed "matches", "turn the typed text into a query" and "score". | minor |
| Know what its ranking does | "you need weights" | I learn that the trigger cannot set them, but not what setting them looks like. I could not act on this from the page. | slowing |
| Then: add an engine | "A better index, then a read replica" | Better than which? The page has just built a GIN index. It does not say what else to try. | slowing |
| Then: add an engine | "You need a feature the database lacks" | No example of such a feature anywhere, so I cannot picture this signal. | slowing |
| How changes reach it | "queue or log"; short answer says "ordered log" | Does it matter if the queue does not keep order, given the version check? I guessed it does not. | slowing |
| How changes reach it | "with the row's version" | The `note` table and SQL have no version column. I only learn under "The copy drifts" that I must add one and raise it on every change. | slowing |
| How changes reach it | "once the engine refuses older versions" | Is this a built-in engine setting, or code in my indexer? Never said. Same for "have the index refuse anything older". | slowing |
| How changes reach it | "for a delete, the old version plus one" | I had to re-read it. I worked out that the transaction that deletes the row also writes this number into the outbox row. | slowing |
| Rough numbers | "word list ... must be under 1 MB ... makes the save fail" | What should I do about it? The problem is given with no remedy. | slowing |
| The copy drifts | "We tried it on a stand-in table" | What was standing in for what? I took it to be a database table playing the index. It reads like a lab note. | slowing |
| The copy drifts | "keep a marker ... Check how long your engine remembers it" | Who keeps the marker, the engine by itself or me? What do I do if it forgets too soon? | slowing |
| Someone sees what they should not | "any notes shared with them directly, with values your server adds" | How is this filtered? Is it a list of note IDs sent with the query, or a field in the document? The sentence packs tenant, folders, shares and who supplies them into one. | slowing |
| Someone sees what they should not | The whole "Defence" paragraph | On a phone it is a wall: engine filter, database re-check, refilling the page, why not tenant only, and counts. I lost my place. | slowing |
| Search is down | "cleared routing state" | No idea what this is. It does not affect the lesson. | minor |
| Going deeper | "Send new changes to both", then "Deletes need their own check" | Why is the version check and delete marker not enough here? The "own check" is not described: check what against what? | slowing (does not count) |
| Going deeper | "a new cluster by replaying it", "primary shards" | "Cluster" is not explained, and "shards" gets only "an index's parts". | minor (does not count) |

## Terms used before explained, or never explained

- normalised words (explained only by its effect, "different forms match")
- tenant (perhaps taught by "one shared system", but that is not listed in "Before you read")
- primary database, read replica, lag (bolded or used, with only "a copy that can lag")
- extension
- document (used for a note, never said to be the engine's copy of one item)
- splitting text ("New ways of splitting text" has no earlier mention)
- durable queue
- "the library underneath"
- routing state, scraping, bulk loading, cluster
- `EXISTS`, `CONCURRENTLY` (the second is pointed to another page)

## Check yourself

The answers are in plain view in the page file, so this was not a blind test.

1. In the database. It moves when test searches still rank wrongly, load still hurts other work, or a feature is still missing, after cheaper fixes. **Matches.**
2. No direct second call. Write an outbox row in the same transaction, have a relay and indexer update the engine, and compare versions. **Matches.**
3. The copy read a row before it was deleted and wrote it into the new index after the delete, with no surviving marker to refuse it. **Matches.** The fix (compare IDs, keep markers) also matches.

## Pictures

- **Inverted index.** Three notes turned into a list of note numbers per word; the search intersects two lists. Clear and readable at phone width, light and dark. It is the best teaching item on the page.
- **Decision flowchart.** Three yes/no questions; any "no" leads to adding an engine. Readable in light and dark. The note "A 'no' counts only after the cheap fixes" is small and grey and sits under the "Keep search" box, so it can be read as belonging to that box.
- **Rebuild flowchart (mermaid).** Five steps in a line. Readable, though tall for what it says.
- No blank pictures. Dark mode was checked on a sample (screenshots 02, 05 and 08), not on all.

## Where I would have stopped

After "The decision in one picture". By then I had the rule, the database setup and the feed design, and it seemed complete and true. I would have missed the permission leak and the delete marker. The short answer mentions permissions, but not how much work they are with an engine.

## Layers

I could follow everything down to and including "How it fails". The hardest parts were the delete and version mechanics and the permission defence. "Going deeper" lost me slightly at the separate delete check during a rebuild.

## Three changes that would help most

1. Make the version and delete mechanism concrete in one place: where the version column comes from, what refuses an older version, and who keeps the delete marker.
2. Break the permission "Defence" paragraph into steps, and say how directly shared notes are filtered.
3. Make "Try first" actionable: name what a better index or a missing feature might be, and show or link how to set weights.
