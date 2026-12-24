# Comprehension review: timeouts-and-retries, round 1

**Verdict: PASS** (0 blocking confusions from the top through "How it fails").

**Limit of this review: the phone screenshots were not there.** I tried
`site/.shots/decisions-timeouts-and-retries/01-light.png` to `04-light.png`;
none exists. I was told to read nothing else, so I did not look for them
under another path and did not open the SVG files. This review is of the
Markdown text only. The three pictures and the phone layout (code block,
sources table) are **not reviewed**. See "Pictures".

## Short answer restated

Put a time limit on every call to another machine, so that one slow service
cannot tie up everything waiting on it. Retry only when the failure could be
temporary and the request is safe to repeat: at most three attempts, in one
layer, with a growing random wait, and stop retrying once retries exceed a
set share of your traffic, because retries make an overload worse.

This matches the page.

## Blocking confusions

None.

## Non-blocking confusions (the eight most useful, in page order)

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "in one place in your system" | Meaningless until "layer" is defined under "How to retry". I guessed "one function in my code", which is wrong. | slowing |
| 2 | A time limit on every call | "letting the user's patience win over a more generous technical limit" | The timeout is for one attempt, but the user waits for all attempts plus the waits (the 3.3 s sum appears only later, under "What it costs"). The page never says whether the user's patience bounds one attempt or the whole thing, so I could not choose a value from this. | slowing |
| 3 | Three questions before a retry | "Could a second try succeed?" and, in the code, `retryable(r)` | I have the principle but no way to apply it. Which failures count as brief: a timeout, a refused connection, a server error? Which count as "the request is itself wrong"? No concrete example of either kind of response. | slowing |
| 4 | Three questions before a retry | "unless the server is built to recognise a repeat" | The page says that explanation lives on an unpublished page. So for any write, the advice here reduces to "do not retry", and the page does not say that plainly. | slowing |
| 5 | How to retry | "Retry in one place." | Which place? The layers section says not all of them but never says which one to pick. The answer (and that the sources disagree) is only in "Going deeper". | slowing |
| 6 | How to retry | "Count your retries as a share of all your requests, and stop retrying above a set share." and `budget.allows()` | The mechanism is asserted, not explained. Counted over what period? In one process, or across all my servers? `budget.allows()` is a black box. The only way to build it (token bucket) is in "Going deeper". This is the headline advice of the short answer and I could not implement it from the main sections. | slowing |
| 7 | How to retry | "Listen to the server. If it says it is overloaded, do not retry." | How does a server say so? No example of the signal. | slowing |
| 8 | A brief fault becomes a long outage | "A 10 second network fault causes a surge, every query times out and is retried, and the database sees 2 × 280 = 560. It never recovers" | Two steps are skipped. Why does a network fault cause a surge? And why does it not recover: the page must say that 560 is above 300, so the database stays slow, so every query keeps timing out and keeps being retried. I worked it out from the paragraph above, on a second read. | slowing |

Smaller rough edges, not counted above: "wait limit" is used in the bullets
before the code shows what it is; no value is suggested for `cap`; a random
wait from zero means a later wait can be shorter than an earlier one, which
sits oddly with "waiting longer each time"; "calls over the internet need
extra time added" does not say how much or how to find out; "failing at once
when a server is known to be down" does not say how it is known; "fired
after each release" leaves me to infer that a release means new connections.

## Terms used before explained, or never explained

- "in one place" / **layer**: used in the short answer, defined under "How to retry".
- **retry budget**: used in question 3 before its definition (flagged there with "explained next", which is fine).
- **wait limit**: used in bullets, only clear from the code.
- **idempotency**: named in "Before you read" without the word being tied to "safe to send twice" in so many words. Minor.
- **Metastable**: appears in the paper title, never explained. Minor, as it is only a title.
- **pool of workers**: not explained; an engineer can guess.
- "Going deeper": **token**, **opt-in**, "a second mode of behaviour" are not explained. Acceptable there.

Explained well on first use: timeout, retry, backoff, jitter, load,
overloaded, latency, gRPC, region, full jitter, circuit breaker, deadline
propagation.

## Self-check answers (written before opening the answers)

1. Within a time limit. Retry only failures that could be temporary, and only
   requests safe to repeat; at most three attempts, in one layer, with a
   growing random wait, inside a retry budget. **Matches.**
2. Have only one of the two retry, because two layers of three make up to 9
   calls to the bank. And make sure a repeated payment cannot charge twice,
   since a timeout does not mean the payment did not happen. **Matches.**
3. The retry loop: timeouts cause retries, retries keep the load above what
   the database can handle, so it stays overloaded after the fault ended.
   Stop or cap the retries, or cut load, until it recovers. **Matches.**

## Pictures

Not seen. No screenshot exists at the path given, starting at 01. Under the
skill, a picture I cannot see in the screenshots is a finding, so this is one
for all three pictures: one-call-three-tries, three-questions and
calls-by-layers. From the alt text alone, each seems to show what the
surrounding text says, and the bar chart repeats arithmetic the text already
gives. I cannot say whether any is readable at phone width, whether the
pseudocode block scrolls sideways, or whether the sources table fits.

## Where I would stop

After the pseudocode under "How to retry". What I had by then was complete
as a rule of thumb and, as far as I can tell, true, with the gaps in rows 3,
5, 6 and 7: I would know what to do but not how to build the budget, which
layer should retry, or which errors to retry. A second natural stop is the
end of "How it fails"; the incidents are the most convincing part of the
page and I read all of them.

## Layers

I followed everything down to and including "How it fails". "Rough numbers"
is clear; the 5% and 100 second example is the best passage on the page.

"Going deeper" mostly held. I lost the thread in "Backoff is not a retry
policy" at "with a large population of independent callers, only delays work
in a long overload. New callers have not heard the bad news": it took two
reads to see that backoff slows each caller but new callers keep arriving at
full speed. "A second mode of behaviour that is hard to test" is asserted
without saying what the two modes are.

## The three changes that would help most

1. Make the retry budget buildable in the main section: say over what the
   share is counted and where, and move the one-sentence token bucket
   mechanism up from "Going deeper" so `budget.allows()` is not a black box.
2. Make "retryable" and "listen to the server" concrete: give examples of
   failures to retry, failures never to retry, and what an "I am overloaded"
   answer looks like. State plainly that writes are not retried until the
   server can recognise a repeat.
3. Say which layer should retry in the main section, define "layer" where
   "in one place" first appears, and say whether the user's patience bounds
   one attempt or all attempts together.

Separately, for the process: produce the phone screenshots and have the
pictures judged; this round could not.
