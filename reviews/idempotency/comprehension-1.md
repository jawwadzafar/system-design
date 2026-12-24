# Comprehension review: idempotency, round 1

**Verdict: PASS.** 0 blocking, 9 slowing, 9 minor (top through "How it fails"). "Going deeper" lost me in three places, reported below.

Read: the page source and phone screenshots 01 to 15 (all that exist). Nothing else.

## Short answer restated

When a request gets no reply you cannot know whether the work happened, so you cannot stop a second attempt; you make the second attempt do no harm. Word the request as the final state ("set to 12") where you can; where the request creates or adds something, the caller sends the same unique ID each time and the server stores that ID together with the work, replying to a repeat with the original result. (If the callers cannot be altered, the server compares request contents, which is less reliable.)

I believe this is right against the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "the caller" | The page says I know "client"; it then says "caller" throughout and never says they are the same thing. I assumed so. | minor |
| 2 | The short answer | "The server saves the ID and the work in one step" | "Saves the work" is odd: I thought work is done, not saved. And "one step" means nothing until the transaction bullet two screens later. I carried a vague idea until "How an idempotency key works". | slowing |
| 3 | The short answer | "Where callers cannot be changed" | Changed how? I guessed "you do not control the code of the apps that call you". Never said plainly, here or in the table ("You cannot change the callers"). | slowing |
| 4 | In plain words | "may still record every attempt in its logs" | "Logs" is not explained. Guessable. | minor |
| 5 | First: is the request safe already? | "idempotent by their shape" | "Shape" of a request is not a thing I know. The next paragraph rescues it. | minor |
| 6 | First: is the request safe already? | "a caller may really want two identical machines" | What machines? Nothing has said Amazon rents out computers. The sentence is the whole reason for the rule and I had to guess its meaning. | slowing |
| 7 | Then: which kind (table) | "It is one change in one database" against "The request creates or adds, or takes several steps" | These overlap. Creating an order is "creates" (row 3) and also "one change in one database" (row 2), and the unique constraint example is itself an insert of an order. I could not tell which row a simple "create order" belongs to until the picture, where question 2 comes before question 3. | slowing |
| 8 | Then: which kind | "raise the price by 3, but only if it is 20 now. Sent twice, it applies once." | Why once is not said (after the first, the price is 23, so the condition fails). I worked it out. | minor |
| 9 | Then: which kind | "a rule that no two rows may share a value, such as an order number, so the database rejects the second insert" | Who chooses the order number? If the server makes a new one for each request, the retry gets a different number and nothing is rejected. It only works if the caller sends the number, which then sounds exactly like an idempotency key. The page does not say. "Rows" and "insert" are also unexplained. | slowing |
| 10 | Then: which kind, then the five rules | "the database rejects the second copy" against "A repeat gets the first answer, not an 'already exists' error" | With "let the database refuse", the retrying caller seems to get a rejection, which the key rules call wrong because the caller never saw the first reply. Is a refusal fine in one approach and a fault in the other? I could not tell what the caller receives in the database-refuse case. | slowing |
| 11 | Then: which kind | "A caller that stamps the time into each attempt is never recognised" | Got it on second read (contents differ, so fingerprint differs). | minor |
| 12 | What it costs | "A way to release a key whose first attempt died while running" | "Release" is not explained, and nothing earlier says a key is held. I pieced it together from rule 5 (repeats are told to wait, so a dead first attempt would make them wait for ever). The page does not make that link. | slowing |
| 13 | What it costs | "a job that deletes old keys" | "Job" undefined. Guessable. | minor |
| 14 | Rough numbers | "What a window costs", "a 24-hour window", "a 5-minute window" | "Window" appears without definition. I took it to mean "how long keys are kept" from the heading above, but the word changes mid-section without notice. | slowing |
| 15 | Rough numbers | "(its first-in-first-out queues)", "100 changing requests a second" | "Queues" not explained; "changing requests" read at first as "requests that keep changing", not "requests that change something". | minor |
| 16 | How it fails: a new key on every attempt | "save it first if the caller might restart" | Save it where? Presumably on the phone or the caller's own storage. Not said. | minor |
| 17 | How it fails: the duplicate check throws away real work | "compared the ID a run carried into a step with the ID it carried on resuming. One path through its job queue silently replaced the ID" | I read this three times. "Workflow product", "run", "step", "resuming", "job queue", "hop", "workflow engine" are all unexplained, and I do not see why a changed ID makes something a duplicate; I would expect a matching ID to mean duplicate. I took away only the outline: a duplicate check wrongly discarded real work and nobody was counting. That may be enough, but the mechanism was lost on me. | slowing |

## Terms used before explanation, or never explained

Through "How it fails":

- caller (never tied to "client")
- logs
- rows, insert
- machines (Amazon's)
- release (a key)
- job, scheduled job, batch
- window
- queue, first-in-first-out
- post-mortem, incident write-up, status page
- workflow product, workflow engine, run, step, job queue, hop
- alert
- support ticket

Explained well where first used: retry, idempotent, idempotency key, transaction, HTTP, GET/PUT/DELETE/POST, DynamoDB, conditional write, unique constraint, fingerprint, hash, Stripe, UUID, SQS, Powertools.

In "Going deeper" (does not affect the verdict): header, status code 409/422, Internet-Draft, recovery point, launch (a machine), "two copies of a service pick up the same item", message broker, vendor, "exactly once", "delivery at least once", inbox and outbox patterns.

## Check yourself: my answers before opening

1. *How do you make a retry safe?* Make a repeat harmless: phrase the request as the final state, or have the caller send one unique ID on every attempt, which the server stores together with the work in one all-or-nothing step and uses to return the first result. **Matches.**

2. *Order server, app retries for ten minutes.* Add an idempotency key that the app makes once per order and sends on every attempt. Check that the server saves key and order in one transaction and that keys are kept longer than ten minutes. I also added: the app should keep the key if it restarts. **Matches** (my extra point is from the page and not in the answer).

3. *Double charges after a release, every request had a key.* First, whether both attempts carried the same key, since a new key per attempt gives no protection. Then whether keys were deleted before the retry came, then whether key and work are saved together. **Matches**, but my ordering was partly a guess from the words "after a release"; the page never ranks the failures by likelihood, so "first" has no stated basis.

## Pictures

- **Three ways to get no reply** (screenshot 02). Three rows of Caller and Server: request lost; server fails midway; reply lost; and a box saying the caller sees "no reply" each time. Fully readable at phone width. The clearest thing on the page.
- **How an idempotency key works** (screenshot 04, flowchart). A request with a key arrives; if the key is not saved, do the work and save the key in one step, return the result; if saved, return the saved result. Readable, text large enough. It leaves out two of the five rules below it (different contents refused; first attempt still running), which is fine but means the picture is not the whole mechanism.
- **The decision in one picture** (screenshot 05). Three numbered questions leading to four outcomes. Readable at phone width; nothing cut off. The dashed border on "Fingerprint" reads as "weaker option", which I understood. This picture cleared up confusion 7 better than the table did.
- No picture was blank or unreadable. Tables fit the screen; the three-column Sources table is very long and narrow on a phone but readable.

One rendering note: under "Going deeper" the screen shows "for when you want more" and then immediately "For readers with more experience.", which says the same thing twice.

## Where I would stop

After "The decision in one picture" (end of "When to choose what"). By then I had the problem, the definition, the four approaches, how a key works and how to choose. As far as I can tell that is complete and true in itself. What I would have missed by stopping: that keys expire (the guarantee has an end date) and that a new key per attempt gives no protection. Both matter and both are needed for self-check questions 2 and 3. The short answer does not mention expiry at all.

A second natural stopping point is the end of "Rough numbers"; I skimmed "How it fails" on a phone until the PostHog item, where I slowed down and nearly gave up.

## The layers

I could follow everything down to and including "How it fails" with no point where I misunderstood or had to stop. The weakest stretch is the PostHog item (confusion 17), where I kept only the moral.

"Going deeper" lost me at:

- "There is a draft standard": "header", "status code 409" mean nothing to me.
- "Work that touches another system": I followed the first sentence, then lost "named recovery point" and why changing code changes them.
- "Exactly once has a boundary": lost entirely. "Message broker", "delivery at least once", "inbox and outbox patterns" are all unknown.

"What a repeat should return" and "Two first attempts at the same moment" I could mostly follow.

## The three changes that would help most

1. **Sort out "let the database refuse".** Say who supplies the order number in the unique-constraint example, say what the retrying caller gets back (a rejection?) and why that is acceptable here when the key rules forbid an "already exists" error, and make the table's "one change in one database" row clearly distinct from "creates or adds" (confusions 7, 9, 10).
2. **Make the PostHog failure followable by a beginner, or cut it to its moral.** As written the mechanism needs six unexplained terms and I still do not see why a changed ID marked runs as duplicates (confusion 17).
3. **Define the small words the argument rests on at first use:** "caller" (same as client), "callers cannot be changed" (you do not control their code), "save the work in one step", "window" (how long keys are kept), "release a key" (tie it to rule 5), and "two identical machines" (Amazon rents out computers) (confusions 1, 2, 3, 6, 12, 14).
