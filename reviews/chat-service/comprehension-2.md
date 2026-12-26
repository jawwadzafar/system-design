**Verdict: PASS**

No blocking confusion from the top through step 8 and "Where designs go wrong". The restated answer and all three self-check answers match.

## Short answer, restated

Store each message once, in a numbered log per conversation in PostgreSQL, where a row lock hands out numbers with no gaps and a client-made ID turns a retry into the same message. Chat servers push through Redis to every server for speed only, and a device that misses anything compares numbers and fetches what it lacks.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Before you start | "It leans on these earlier steps" | Only the first link says what it taught. The others are titles, so I can't tell whether "standby", "primary", "promote" or "asynchronous copying" were taught. | minor |
| Step 2, table | "One query for all" | On the phone the table runs past the right edge of the card, and the last column crosses the border (shot 03). Still readable. | minor |
| Step 3 | "a queue or a log system" | "Log system" is not explained, and "log" has just meant a conversation's messages. I guessed it is a separate product. | minor |
| Step 4, function | `FOR NO KEY UPDATE`, `array_agg` | The lock is explained, but not why "NO KEY". `array_agg` is left to guess. | minor |
| Step 4, Our test | "One in ten sends to a group of 100" | I first read it as "one out of every ten sends [something]" and re-read it. | minor |
| Step 5, Cost | "the list query ran about 13,500 times a second..." | No conclusion. I had to decide for myself whether that is enough, against numbers that appear later (670, 3,300). The caveats (measured alone, 10 million not 50 million rows, extra reads left out) leave me unsure whether one database carries sends, lists and read updates together. | slowing |
| Step 6 | "The join entry is also sent to the person added, and the removal entry to the person removed" | The recipient query shown would leave both out (`joined_seq < n`, `left_seq IS NULL`). The membership change is described in words only, so I assumed it builds its own list. | slowing |
| Step 7 | "The notification service assumed 10,000 a second ... the provider's quota" | This leans on a page not listed in "Before you start". I don't know who the provider is. I took it to be the phone push company. | slowing |
| Step 7 | "presence" | Used for online status without saying they are the same. | minor |
| Step 8, database | "Never fall back to asynchronous copying here. ... **One wait can still be cut short.**" | Two different dangers share one paragraph, and the second starts mid-line. On the phone I read it as more about asynchronous copying and had to go back. "Wait" means the standby wait, which I had to reconnect. | slowing |
| Step 8, database | "returned success with a warning" | I understand the rule, but not how my code would see a warning from a commit, or which warning it is. I could not implement it from this. | slowing |
| Step 8, database | "change the history version below" | Used before it is explained, two paragraphs later. | minor |

## Terms used before explanation, or never explained

- primary, standby, promote (perhaps from the replication step, which is not stated)
- asynchronous copying (linked, not explained here)
- log system
- `array_agg`
- presence
- provider, quota (of the notification provider)
- history version (explained after first use)
- Going deeper only: hash, shard, hot partitions

## Check yourself

1. **Mine:** same ID; the function takes the lock, finds the row, returns the old number; the server publishes again; devices drop the repeat. **Matches.**
2. **Mine:** still one row, but 50,000 member rows read per send, a huge ID list and 50,000 frames; route by server instead of sending the list; notifications would blow the quota. **Matches.** I did not think of read positions.
3. **Mine:** the new primary was missing commits, numbers were reused and devices dropped them; change the history version. **Matches.**

## Pictures

- **Whole design:** device sends to one of 8 servers, which stores, publishes to Redis, which delivers to all servers, which push to members. Readable at phone width. The two long lines down the left take a moment to follow, but the step numbers solve it.
- **Push rule:** next number is shown, old number dropped, otherwise fetch. Readable. It spans two screens (shots 08 and 09), so the "yes" branches leave one screen and land on the next. "Fetch after h" has no outgoing arrow; the caption covers it.

No blank or unreadable picture.

## Where I would stop

After step 5, on a phone, intending to come back. What I had by then was complete for sizing, parts, sending once and catching up, and seemed consistent. I would not yet know that "sent" needs the standby handling in step 8, which changes what step 4's "commits, publishes, then answers" means. Step 4 does not point forward to it.

## Layers

I could follow everything through "How it fails" (step 8 and the incidents). Step 8's database part was the hardest. "Going deeper" was followable; "hash" and "shard" are the only places I leaned on guesswork.

## Three changes that would help most

1. Split step 8's database part: give the cut-short commit its own lead, and say how the warning reaches application code.
2. End step 5's "Cost" with a plain statement of what the measured rates mean for this design.
3. Stop the step 2 table spilling out of its card on a phone.
