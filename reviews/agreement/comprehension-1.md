**Verdict: PASS**

Comprehension review, round 1, of `content/blocks/agreement.md` (step 20).
Read: the page, its three pictures, and phone screenshots 01 to 16 (light), plus dark 02, 04, 05, 07.
No blocking confusion from the top through "How it fails". Seven slowing findings, two of them close to blocking.

## Short answer restated

A group of machines agrees by majority: one leader is elected per numbered term, and a change is final once a majority has stored it. Any two majorities share a machine, so two leaders cannot win one term and a new leader cannot be missing a decided change; the group never decides wrongly, but it stops deciding when no majority can talk or no leader holds.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | In plain words (first picture) | "committed up to here", "Entry 3 is on 3 of 5 machines: committed." | The picture uses "committed" and "entry" two sections before the page defines them. The text so far says "chosen" and "final". I guessed they mean the same. | slowing |
| 2 | In plain words | "choosing a leader is an equivalent problem, and that locking is a version of it" | Asserted, no reason given. I cannot say why a lock is the same problem. | minor |
| 3 | Any two majorities share a member | "if each machine accepts at most one value, a majority can accept at most one value" | Reads as if a majority is a thing that accepts. I had to re-read to get "only one value can be accepted by a majority". | minor |
| 4 | Any two majorities share a member | "Two stores that other systems coordinate through, etcd and Consul" | Both names are used heavily later. This is the only gloss, and "coordinate through" tells me little about what they are for. | minor |
| 5 | An entry is committed | "Once the leader that created the entry has it stored on a majority" | The qualifier "that created the entry" is plainly deliberate but is not explained until "Going deeper". I stopped to wonder what happens when a different leader has it on a majority. | minor |
| 6 | An entry is committed | "Each message carries the position and term of the entry before the new ones, and a follower that lacks that exact entry refuses. The leader steps back until the two logs match." | Dense. "Steps back" what: one entry at a time, resending? And how can a follower hold entries the leader lacks? I worked out it is leftovers from an old leader, but the page says so only in the following sentence. Two reads. | slowing |
| 7 | A new leader holds every committed entry | "The comparison is of the last entries." then "It would have refused a candidate whose log lacked the entry." | The mechanism is asserted. The voter compares only the last entry's term and the log length. Nothing says why a log that lacks one committed entry must lose that comparison. A candidate could, as far as I can tell, have a later-term last entry and still lack it. The page admits "not its proof", but the missing step is the one I wanted. | slowing |
| 8 | It never decides wrongly | "It also needs the time to send a message to every member and hear back to be far shorter than the election timeout." | No reason given. I guessed: otherwise followers time out on a live leader. | minor |
| 9 | It never decides wrongly | "The theorem in the networks step says this gap cannot be closed", "no deterministic protocol" | "This gap" has no clear referent; I took it as the gap between the two promises. The theorem is not in "Before you read", and "deterministic" is not explained, though the next sentence about randomness lets me guess. | slowing |
| 10 | Rough numbers and How it fails | "a crashed leader costs about a second without writes" against "Another member took over in about 10 seconds, as designed" | One second by the page's sum, ten seconds "as designed" in the incident. Nothing reconciles them. | minor |
| 11 | With a majority up, it can still decide nothing | "the cut-off member kept starting elections and voting for itself, while the third member kept voting for the leader. Elections block writes" | The page does not say why a member that can never win stops the other two, who are a majority and can talk. I can half-derive it from the term rule (its higher term spreads through the third member and the leader is then refused), but the page does not make that link, and "voting for the leader" puzzled me since a sitting leader is not a candidate. | slowing |
| 12 | With a majority up | "Databases that depended on it then promoted a replica. The effects lasted six hours and 33 minutes." | Why promoting a replica was harmful, and why six minutes became six hours, is not said. | minor |
| 13 | A slow member hurts more than a dead one | the heading, against "A slow minority does not delay this." in "How it works" | These contradict each other on the face of it, and the section does not resolve it. The two causes given are a Consul feature and a storage library, neither of which is a slow member. Only the last sentence mentions slow hardware, with no mechanism. I do not know whether one slow follower slows writes, or only a slow leader, or neither. Closest thing to blocking on the page. | slowing |
| 14 | A slow member hurts more | "both beneath the protocol" | Unclear phrase. I took it as "in the implementation, not in Raft". | minor |
| 15 | Check yourself 3 | "all three processes run, and two can reach each other" | By what the page taught, a fully cut-off third member cannot disturb the other two. The scenario only works if the third can reach one of them, as in the Cloudflare story. The question does not say so. | slowing |
| 16 | Sources, own reasoning | "Calling the follower's term check the fencing of the replication step, in the picture." | The picture says nothing about fencing, and the page body never uses the word. | minor |

## Terms used before explained, or never explained

- **committed**, **entry**: used in the first picture before being defined in "How it works".
- **deterministic** (protocol): never explained.
- **state machine**: bolded as part of "replicated state machine"; "state machine" itself is not explained. Understandable from context.
- **etcd**, **Consul**: one thin gloss.
- **cluster**, **member**: appear from "What it costs" on as synonyms for "group" and "machine" without notice.
- **voting members** (Roblox): implies non-voting ones, never mentioned.
- **failover**: used once in "Rough numbers", not defined on this page.
- **quorums**: in "Read or watch next" only.
- **fencing**, **Byzantine**, **omission fault**: in Sources only.
- Going deeper: **proposer** (clear from context), **lease** (explained), **two-phase commit** (explained).

## Check yourself

1. My answer: two winners in one term would each need a majority; the two majorities share a machine, and that machine has only one vote per term. A new leader needs a majority of votes, one voter holds the committed entry, and it refuses a candidate whose log is behind its own. **Matches.**
2. My answer: four survive one; five survive two; three survive one. A fifth buys one more failure, dropping to three costs nothing in failures survived. **Matches.**
3. My answer: no, nothing was decided wrongly; safety holds and liveness is lost, because repeated elections block writes. I would look at the member that cannot reach the leader and the network to it. **Matches**, though I had to borrow the Cloudflare story to make the scenario make sense (finding 15).

## Pictures

- **One log, five copies.** Five rows of log boxes, a vertical line after position 3, entry 4 outlined in amber on two rows. Shows that an entry is committed once three of five hold it. Readable at phone width in light and dark; text is small but legible. Only problem is its vocabulary arriving early (finding 1).
- **Old leader refused.** Two machines, a request in term 3, a refusal carrying term 4, the old leader steps down. Clear and readable in both themes. The green tick beside "refused" made me pause for a second: a tick on a refusal.
- **Two majorities share a member.** Five boxes, a bracket over A to C ("hold the committed entry"), a bracket under C to E ("three votes to win"), C outlined. Clear and readable in both themes. It shows the overlap well; it does not show why C's refusal follows (finding 7).
- The table in "Rough numbers" fits the phone width in both themes. No picture is blank or clipped.

## Where I would have stopped

After the table in "Rough numbers" and the paragraph under it. By then I had the overlap, terms, commit, the safety and liveness split and the sizing rule, which is complete and consistent as far as I can tell. I would skim "How it fails" for the headings and "How it shows" lines.

## Layers

I could follow everything down to and including "How it fails", with the slowing points above. In "Going deeper":

- "Stored on a majority has a condition": lost me. It says an entry on a majority can still be overwritten, with no reason. It also made me doubt the first picture, which says three of five means committed.
- "A majority is enough, and not required": followed, because 3 + 8 is more than 10.
- Paxos, reads, and two-phase commit: followed.

## The three changes that would help most

1. Resolve "A slow member hurts more than a dead one" against "A slow minority does not delay this": say which slow member hurts and by what mechanism, or change the heading to what the Roblox account supports.
2. Supply the missing step in "A new leader holds every committed entry": why a log that lacks a committed entry loses the last-entry comparison, or say plainly that this is the step being skipped.
3. In the Cloudflare section and self-check 3, say why a member that cannot win still stops the other two (its higher term reaching the leader through the third member), and state in question 3 that the third member can still reach one of the others.
