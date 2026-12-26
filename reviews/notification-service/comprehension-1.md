**Verdict: PASS**

No blocking confusion from the top through "Where designs go wrong". There are several places where I had to re-read or guess.

## Short answer restated

Keep one row per message in one PostgreSQL database, let workers claim due rows in batches, and give urgent, normal and bulk traffic their own workers and fixed shares of each provider's rate. At claim time drop what is expired, replaced or opted out, retry clear temporary errors with backoff, and after a lost reply resend only codes and security alerts.

## Confusions

| Where | Words | What I did not understand | Severity |
|---|---|---|---|
| Step 1 and step 4 | "Codes and security alerts reach the provider within 5 seconds, whatever else is running" / "even a security breach, is registered as a bulk kind" | The promise and the lane rule seem to contradict each other. A breach notice sounds like a security alert. I guessed the promise covers only one-user alerts. I also could not tell whether a bulk breach notice is category `security`, and so is resent after no reply. | slowing |
| Step 3 | "Teams call with their own saved message, an outbox" | The sentence reads as if the team sends a message it had saved. I only roughly got that the team records it first and retries until accepted. The linked page is not in "Before you start". | slowing |
| Step 3 | "within the one-row figures but close with 8 connections (below)" | I could not parse this until I read the next paragraph. It also never says why 64 connections do so much better than 8, or how many connections intake should use, so I could not act on it. | slowing |
| Step 3 | "about 540 forced writes a second for one writer" | "Forced write" is not explained. I guessed a commit waiting for the disk. | minor |
| Step 3 | "Leave `requests` unpartitioned" | Request rows hold the content, and only sends are dropped by day. I do not know how `requests` is ever cleaned. | minor |
| Step 4 | "10,000,000 at 1,000 a second would hold codes behind it" | I had to work out that this means "if it were put in the urgent lane", whose share is 1,000. | slowing |
| Step 4 | "the kind of message it registered" | Registering a kind is never described. "Kind", "category" and "lane" are used without saying how they relate. | slowing |
| Step 5 | SQL, `lane = 1` | Which of the three lanes is 1? The statement also returns expired and suppressed rows, and the text does not say the worker must skip them. | minor |
| Step 5 | "Claim only what you can start now" then "A worker that writes results in batches and dies leaves up to a batch there ... even any never called" | If I claim only what I can start at once, how are some rows never called? Step 3 said to claim and mark in batches, and the SQL takes 100. I could not tell what batch size to use, or what I trade between throughput and lost messages. I read it three times. | slowing |
| Step 5 | The clean-up `UPDATE` | Who runs it, and how often? The "a minute or more" delay for codes depends on it. | slowing |
| Step 6 | "THIRD_PARTY_AUTH_ERROR", "provider token", "sender mismatch" | What the third party, the provider token and the "sender" are is not said. I could copy the table but not reason about these rows. | minor |
| Step 6 | "pause that lane and probe" | Does each worker pause on its own count of 10, or do the lane's workers share it? | minor |
| Step 6 | "keeps trying its own queues and functions for days, but push, SMS and email for about 6 hours" | "Its own queues and functions" means nothing to me, and it distracts from the advice. | slowing |
| Step 7 | "suppression list ... Check it where you look up the address, just before the call" | The row is already `sending` by then. Which state does a blocked address end in? The `suppressed` state in the SQL covers only opt-outs, so the same word seems to mean two things. | slowing |
| Step 9 | "claims have become ten times slower and cleanup is not stuck" | I do not know what cleanup is, or what "stuck" means here. It points to another page for the reason, and "Before you start" does not say that page taught these signs. | slowing |
| How it fails | "Standby; teams keep their outbox" | "Standby" is not explained. I guessed a second database ready to take over. | slowing |
| How it fails | "Cap attempts, set it aside" | The only cap shown is for codes and alerts after no reply. Set aside into which state, by what? | minor |
| Check yourself 3 | "marked \`unknown\`" | The phone screenshot (20) shows literal backticks around `unknown` in the question heading. | minor |
| Tables, phone | Steps 3, 4, 6 and the failure table | The row lines and the last column run past the right edge of the card (screenshots 05, 07, 11, 17). Still readable. | minor |

## Terms used before explained, or never explained

- Never explained: standby, forced write, registered kind, category, sender (ID), provider token, third party auth, SPF, DKIM, DMARC (named as email authentication only), cleanup (step 9), hot database (Going deeper).
- Used before explained: `superseded`, `replace_keys` and `version` (in the step 5 SQL, explained in step 8, with a pointer), "partitions" (in the test paragraph, with "see below"), "intake" (only implied by "a small program that accepts requests"), "device token" (in the design picture and table before its definition).
- Half explained: outbox.

## Check yourself

| Question | My answer | Matched |
|---|---|---|
| 1 | Separate urgent workers, and a reserved share of the provider rate. | Yes |
| 2 | Treat it as bulk. SMS bulk has 0, so take some from normal, work out the time (about a day at 10 a second), and ask for a higher limit if that is too slow. | Yes |
| 3 | Not broken. In-flight rows went stale, codes were resent and the others marked `unknown`. Drain workers before stopping them. | Yes |

## Pictures

- `design.svg`: requests and the campaign feeder write into one database, three sets of workers read from it and call providers, and dead tokens and bounces come back. Readable at phone width, including the grey caption. "own rate" appears twice for three arrows, which made me wonder for a moment which arrow lacked it.
- `send-states.svg`: waiting to sending, or to expired, superseded or suppressed, then four outcomes. Readable and helpful. The "no" label sits close to the downward arrow and could be taken for a label on it.
- No picture is blank in the screenshots.

## Where I would stop

After "Where designs go wrong". By then I had a complete design, and as far as I can tell it was consistent apart from the security alert question above. On a phone with interruptions, a likelier early stop is after step 5. By then I would have the queue, the lanes and the crash behaviour, but not the provider errors or opt-outs.

## Layers

I could follow everything down to and including "How it fails". "Going deeper" did not lose me.

## Three changes that would help most

1. Make the security alert promise and the bulk breach notice agree, and say how kind, category and lane relate.
2. Clarify "Claim only what you can start now": the batch size, how it fits batched claiming and marking, and who runs the clean-up and how often.
3. Untangle the throughput sentences (intake against 8 and 64 connections) and explain or drop "outbox", "standby" and "cleanup".
