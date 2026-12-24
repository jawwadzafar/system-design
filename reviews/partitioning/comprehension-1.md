# Comprehension review: partitioning, round 1

**Verdict: PASS.** Blocking confusions: 0. Slowing: 11. Minor: 9.

Read: `content/blocks/partitioning.md` and phone screenshots 01 to 17 (18 does
not exist; 17 is an empty strip of page background). Nothing else.

The page passes on the rule, but the ring is the weakest part by a clear
margin. It is the only one of the three "move less" rules with no worked
numbers and no picture, and I had to re-read it twice and guess one phrase.
It is the nearest thing to a blocking confusion on the page.

## Short answer restated

When one machine cannot hold the data or take the writes, each row is put on
one of several machines, chosen from one field of the row (the partition key),
either by which range the key falls in or by a hash of it. A request that
names the key goes to one machine and a request that does not has to ask all
of them, and the key is very hard to change afterwards.

This matches the page.

## The worked example, redone

**3 machines to 4, hashes 0 to 11.** I recomputed both rows by hand.

| hash | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mod 3 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 | 2 |
| mod 4 | 0 | 1 | 2 | 3 | 0 | 1 | 2 | 3 | 0 | 1 | 2 | 3 |

Same machine only for 0, 1, 2. Nine move, 75%. Of the nine, hashes 3, 7 and
11 land on the new machine 3 (25%); the other six (4, 5, 6, 8, 9, 10) go from
one old machine to another (50%). All the page's figures agree, and the
picture's "9 of 12" and "Most go old to old" agree with the table.

**A different count, 4 to 5 (self-check 2).** Hashes 0 to 19. Mod 4 and mod 5
agree only for 0 to 3. 4 stay, 16 move: 80%. Had to move: 20%. Matches.

**Two machines added at once, 3 to 5 (not on the page).** I could do it by
table: the rows repeat every 15, only 0, 1, 2 agree, so 80% move against the
40% the two new machines need. The page's formula covers N to N + 1 only, but
the table method carries over, so I count this as within reach.

**What I could not do from the page:** say *why* only the first N hashes keep
their place for any N. I can verify it by table for any case I try, and the
page states it as a rule after one example. See confusion 8.

## The three ways of avoiding the movement

| Rule | Who decides where a key lives | When a machine is added | What moves | Could I say it? |
|---|---|---|---|---|
| Ring | The key's hash is a point on a circle; the first machine position clockwise from it owns the key | The new machine gets a random position (many, with virtual nodes) | The keys on the arc that ends at the new position, from one machine. With many positions, a little from each | Yes, after two re-reads and a guess at "the previous position". I had to work out for myself which machine gives the keys up |
| Fixed slots | `hash mod (a constant)` gives a slot that never changes; a separate map says which machine owns each slot | Whole slots are reassigned to it in the map | Only the keys in those slots, all to the new machine: 3 of 12 in the example | Yes, at first read. The clearest of the three |
| Ranges that split | The list of boundaries (the map) | A background balancer migrates whole ranges to it | Whole ranges | Partly. I can say who decides and that whole ranges move. I cannot say how much moves, or whether a split itself moves data |

## Confusions, in page order

None is blocking.

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | Short version, and throughout | "cheap and dear" | "Dear" for "costly" stopped me for a moment each time; it reads as a quaint word in a technical sentence. It is in the learned list and a self-check question too | minor |
| 2 | In plain words | "A rule turns a key into a partition, and a map says which machine holds that partition." | The two-step idea (rule, then map) is stated here, but the first picture shows one partition per machine, so I did not see why the two steps are separate until fixed slots, six screens later | minor |
| 3 | Split by a hash | "A key in two parts is a middle path... items with the same partition key are stored together, sorted by a second field" | It does not say that only the first part is hashed, and gives no example of the two parts. I guessed: customer picks the partition, order date sorts within it | slowing |
| 4 | The map | "Any node." under a heading that says "by every node" | The item never says each node holds the map; I inferred it from the fact that the node can name the owner. "Node" is used here for the first time without saying it means machine | minor |
| 5 | The map | "MongoDB's router caches the map from a set of configuration servers." | "Configuration servers" is not explained. I took it as "where the real map is kept" | minor |
| 6 | Hash modulo N | "The plainest rule numbers the machines from 0 and takes the remainder" | The page has just taught rule-then-map. It does not say that here the two are fused: the remainder is the machine itself, there is no map to edit. That is exactly why adding a machine changes the rule for every key, and the page leaves me to see it | slowing |
| 7 | Hash modulo N | "so the share is the same for any large, evenly spread set of keys" | Followed, but only because I know what a period is. Fine | minor |
| 8 | Hash modulo N | "the rows repeat every N × (N + 1) hashes and only the first N keep their place" | Asserted from one example. It is true in every table I drew, but the page gives no reason, and this is the step the second learned outcome rests on. One sentence would do it: two remainders agree only when the hash is that remainder plus a multiple of both N and N + 1, and the first such multiple is N × (N + 1) | slowing |
| 9 | A ring | "Treat the hash values as a circle" | Not said what makes it a circle: that the largest hash value is followed by the smallest. I supplied it | slowing |
| 10 | A ring | "A new machine takes over only the keys between the previous position and its own" | "The previous position" of what? The new machine has no previous position. I settled on "the position of the machine before it on the circle". The sentence also does not say who loses those keys (the next machine clockwise, which used to own that arc). No numbers and no picture, where the other two rules have both | slowing (nearest to blocking) |
| 11 | A ring | "Dynamo's answer is to give each machine many positions." | Why many positions make shares more equal is not said (many small arcs average out; the new machine takes a little from many owners instead of a lot from one). I guessed it | slowing |
| 12 | A ring, heading | "Three rules move only what the new machine needs" | A ring with one position per machine does not give the new machine "what it needs": it gets one random arc from one neighbour. The heading overstates for a paragraph, then the next paragraph repairs it | minor |
| 13 | Fixed slots | "Keep the modulo, and divide by a constant" | Clear. But who chooses which slots to hand over is not said (an operator? the system?) | minor |
| 14 | Ranges that split | "The split is a change to the map. Evening out the machines is separate work" | The heading promises a rule that moves only what the new machine needs. The paragraph opens with a table growing, not with a machine being added, and reaches the new machine only in its last sentence. It never says that a split moves no rows, or how much a new machine receives | slowing |
| 15 | What it costs | "a row of it is most likely not on the shard of the row it points to" | So what? The consequence (one logical write now touches two shards, which is the next bullet's problem) is left for me to draw | slowing |
| 16 | What it costs | "A transaction on one machine rests on that machine's log." | "Transaction" is linked but that page is not in "Before you read", and "log" is used as if taught. I know transactions as a user; I did not know what "rests on that machine's log" means | slowing |
| 17 | What it costs | "name a protocol, two-phase commit, that we did not research" | Honest, but it leaves me with no idea whether a change across partitions is possible, slow or unsafe | minor |
| 18 | Rough numbers | "Why 480. Notion's account says the number lets machines be added while shares stay equal." | Why 480 does that is not said. I worked out that it divides evenly by many machine counts (32, 40, 48, 60, 80, 96). The page gives two divisions and no reason | slowing |
| 19 | Rough numbers | "A tebibyte (TiB) is 1,024 × 1,024 = 1,048,576 MiB. At 512 MiB a range, that is..." | A tebibyte of what? Presumably a table of that size. "That" has to be read as "a table of one TiB" | minor |
| 20 | How it fails, and "What you can do now" | "a key that only grows" (range section) against "One key's data grows without limit" and "an ever-growing key" (learned list) | Two different faults with nearly the same name. One is key values that keep increasing, so inserts pile on the last range. The other is one key whose rows pile up, so one partition swells. At "ever-growing key" in the closing box I did not know which was meant | slowing |
| 21 | How it fails | "Discord added a window of about ten days to the key." | I took it to mean the key became channel plus a ten-day bucket. It is not said | minor |

## Terms used before they were explained, or never explained

- **node**: used in "The map" for machine; never defined.
- **configuration servers**: named, not explained.
- **transaction**, **log**: used in "What it costs"; linked page not listed in "Before you read".
- **two-phase commit**: named, deliberately not explained.
- **throughput**: used in the DynamoDB quote; I know it from work, the page does not say.
- **standard error** (Going deeper): never explained, and the figures have no unit.
- **key-value store**: used for Dynamo; not explained. I know it loosely.
- **metadata service** (How it fails): readable from context as "the keeper of the map", but the page does not make that link in words, though the heading does.

Taught properly at first use: partition, shard, partition key, hash function,
`hash mod N`, consistent hashing, virtual nodes, slot, throttled, write unit,
`MOVED`.

## Check yourself: my answers before opening

1. Range: cheap to read keys that are close together, because they sit on
   one or few machines; dear when the key only grows, because every insert
   lands on the last range. Hash: cheap even spread of keys; dear range
   reads, because neighbours scatter and the read asks every machine.
   **Matches.**
2. Only hashes 0 to 3 in every 20 keep their machine: 20% stay, 80% move.
   The new machine needs a fifth, 20%. **Matches.**
3. One channel takes most of the traffic. All requests for one key go to one
   partition, so hashing cannot spread them and neither a split nor more
   machines can divide a single key. **Matches.**

No question tests the ring, the map, or what a request without the key costs.
The second learned outcome says "and under fixed slots", and no question asks
for a fixed-slot share.

## Pictures

All three render in the screenshots, none blank, all text legible at phone
width without zooming.

1. **One machine or all** (screenshot 02). Shows a request naming customer 42
   routed to machine B only, and "all orders marked late" sent to A, B and C.
   Read at once. Agrees with the text and its caption.
2. **Range against hash** (03 to 04). Nine keys on three machines two ways;
   the read of 4 to 6 is outlined in blue and sits in B alone by range, one
   key on each machine by hash. Read at once. Agrees with the text. The
   legend sits below the second panel, so on a phone I saw the blue outline
   a screen before I was told what it meant; I guessed correctly.
3. **What moves** (06). Top: machine per hash with 3 and with 4 machines,
   nine boxes dashed red. Bottom: owner per slot, three boxes outlined blue.
   Legible, and every number agrees with my own table and with the text.
   Three rough edges:
   - the labels "machine with 3 (hash mod 3)" and "machine with 4" read
     oddly; I needed a second look to see "with 3 machines";
   - "moved" is dashed red in the top panel and solid blue in the bottom,
     and blue meant "keys a read asks for" in the previous picture;
   - the top panel does not mark which of the nine go to the new machine.
     They are the boxes that say 3, which I worked out.

There is no picture of the ring. It is the one mechanism on the page that is
a shape, and it is described in words alone.

## Where I would have stopped

At the end of "Hash modulo N moves nearly every key", about screen 05: the
example is satisfying and feels like a conclusion. What I had by then was
true and complete as far as it goes (range against hash, who holds the map,
why the plain rule is costly), but I would have missed every fix, and the hot
key, which is the most practical thing on the page. An interrupted reader who
came back would more likely give up inside the ring paragraph, the densest
on the page.

## Layers

I followed everything from the top through "How it fails" without a blocking
gap. "How it fails" is the easiest section on the page.

"Going deeper" lost me in two places:

- "the standard error of a machine's share was 0.0997": I do not know what
  the number is a fraction of, or whether 0.0997 is good or bad.
- "more positions give each machine more neighbours, so more combinations of
  failed machines leave some data unavailable": this depends on how copies
  are placed on a ring, which the page does not teach.

The other two items there were clear.

## Blocking confusions

None.

## The eight most useful non-blocking changes

In order of value.

1. **Ring: give it the same treatment as the other two rules** (confusions
   9, 10, 11). Add a small picture or a four-line worked case: three machines
   at positions on a circle of 0 to 11, a key's hash, the walk clockwise,
   then a fourth machine inserted and the one arc that changes owner. Replace
   "between the previous position and its own" with words that name the
   owner: "the keys between the machine before it on the circle and itself,
   all taken from the next machine clockwise". Say the circle is the hash
   range with its largest value followed by its smallest.
2. **Give the reason for "only the first N keep their place"** (confusion 8).
   One sentence after the rule: the two remainders can be equal only when the
   hash is that remainder plus a multiple of both N and N + 1, and the first
   such multiple is N × (N + 1).
3. **Ranges that split: say what a new machine does to the data**
   (confusion 14). Open with the machine, not the table: a split only redraws
   a boundary in the map and moves no rows; a new machine starts empty and
   the balancer moves whole ranges to it until shares are even, so about its
   share moves and nothing travels between old machines.
4. **Say that under `hash mod N` the rule and the map are one thing**
   (confusions 2, 6). One sentence at the start of that section ("here the
   remainder is the machine; there is no map to edit, so changing N changes
   the rule for every key"), and one in fixed slots that it puts the map
   back.
5. **Separate the two "growing key" faults by name** (confusion 20). Keep
   "a key that only grows" for increasing key values, and call the other
   "a partition that grows without limit" in the heading and in the third
   learned outcome.
6. **Two-part key: say which part is hashed and give an example**
   (confusion 3). For instance: the customer is hashed to pick the partition;
   the order date sorts rows inside it, so "this customer's orders from last
   week" is one partition.
7. **"Why 480": give the reason** (confusion 18). One clause: 480 divides
   evenly by many machine counts, 32, 40, 48, 60, 80 and 96 among them.
8. **"What it costs": finish the two unfinished thoughts** (confusions 15,
   16, 17). After the lookup-table sentence, say that one logical write now
   touches two shards. Either add the transactions page to "Before you read"
   or replace "rests on that machine's log" with a plain clause, and say in
   one sentence what a reader should assume about a change across partitions
   (possible in some products, slower, and beyond this page).

Smaller, if there is time: a self-check question on fixed slots or the ring;
one meaning for the blue outline across pictures; "with 3 machines" in the
third picture's labels; define "node" at first use.

## The three changes that would help most

1. Give the ring a worked case or a picture, and reword "the previous
   position" so it names who gives the keys up.
2. Give the one-sentence reason why only the first N hashes keep their
   machine.
3. Rewrite "Ranges that split" from the new machine's point of view: a split
   moves nothing, the balancer moves whole ranges, roughly the new machine's
   share.
