PASS

# Comprehension review, round 1: degrade-gracefully

No blocking confusion from the top through "How it fails". Several slowing points remain; the card payment row is the worst.

## Short answer restated

Before anything breaks, go through your dependencies one by one: if going on without one could permit something you cannot accept, refuse (unless you still hold valid proof), and if the main action can do without it, use a recent enough copy or drop that part, queuing anything still owed. If the action cannot finish now, queue it and say it is pending when that is safe, and otherwise return a clear error at once.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Short answer | "Queue work you still owe" (question 2), "Queue it" (question 3) | Queuing appears twice. It took the body to see that one is a side task while the main action succeeds, and the other is the main action itself. | slowing |
| Made-up shop table | "Card payment, 3: not safe to finish later, so fail fast" | I was told to stop at the first question that settles it. Question 1 gives "spends money they do not have", and going on without payment hands out unpaid goods, so I put card payment under question 1 (deny). I do not see why it gets past 1. | slowing |
| Made-up shop table | "not safe to finish later" | No reason given. Why can a card charge not be queued when an order can be pending? Question 3 has no test or example for "safe", so I could not apply it to my own system. | slowing |
| Made-up shop table | "Age limit" column: "no copy", "send within 1 day" | The text says to write down the age and what happens past it. The table has no "past it" behaviour, and "send within 1 day" is a deadline for queued work, not the age of a copy. | slowing |
| Below the table | "can keep using it for up to an hour ... ends with everyone denied, and nobody can sign in anew" | "It" could be the pass or the access. Sign-in had not been mentioned: does the permission service also do login? "Anew" reads as starting after the hour, though I think it starts at once. | slowing |
| A copy needs an age limit | "for configuration it is often to keep using it and alert" | Then it is not really a limit, only an alert threshold. | minor |
| Prefer holding data | "A fallback is a different path used when the main one fails ... argues against most of them" | By that definition, serving a held copy or leaving a part out is also a different path. The next sentences separate them, but I had to re-read. | slowing |
| Prefer holding data | "a spare database you read from" | Appears from nowhere in a list of things to test. | minor |
| Static stability | "during a database disruption in one region ... virtual servers that were already running stayed healthy" | How does this show anything about holding what you need? The link between the database and starting servers is not given. "Region" is not explained. | slowing |
| What it costs | "66% of its tested load" | "Tested load" is not explained. | minor |
| What it costs | "Isolation work ... bulkhead" | This reads as something I must do for leaving a part out to work at all, but it is filed as a cost and appears nowhere in the method. | minor |
| Rough numbers | "and that it lasts as long as the outage" | What is "it"? I guessed the degraded path, for example a held copy not expiring. | slowing |
| The fallback has never run | "where you can, use both paths all the time" | How would I use a "leave it out" path all the time? No example. | minor |
| You degrade and nobody notices | "a switch that turns the degraded mode off" | What do users get when it is off: errors? Why would I want that? | slowing |
| Coming back hurts | "cache tier", "limited new sessions so that people already loaded could be served" | I did not follow what "loaded" means or why the limit helped. | slowing |
| Coming back hurts | "at a limited rate, safe to run twice" | The sentence is compressed; I read it twice to see that the work must be safe to run twice. | minor |
| Going deeper | "identity logins", "token could be used more than once" | I could not tell what the cost of the Turnstile switch really was. | minor |
| Going deeper | "policy check in its interface path" | "Interface path" means nothing to me. The paragraph spends most of its length on what the report does not say. | minor |
| Going deeper | "The same habit applies to local state ... without thinking through the result" | No idea what I am meant to do. | minor |

## Terms used without explanation

Signed pass / signed proof (guessable), region, tested load, cache tier, sessions, token, quota ("soft quota"), proxy, local state, interface path.

## Check yourself

1. Mine: could skipping it allow something unacceptable; can the main action finish without it or with a fresh enough copy; is it safe to finish later. **Matched.**
2. Mine: no, this is a permission check, so it fails closed; only a still-valid signed pass lets a download through. **Matched.**
3. Mine: the fallback put every server's load on a database that could not take it; drop the feature instead, and test the failure beforehand. **Matched.** The answer also says "limit how many requests may reach the database", which "How it fails" did not offer as a defence.

## Pictures

- **Request flowchart (Mermaid).** A main job, then an optional part shown if it answers in time and left out otherwise. Readable at phone width in light and dark. Simple, and clear.
- **decision.svg.** The three questions in order, each with a "yes" exit, and "fail fast" at the bottom. Readable at phone width in light and dark, with no clipping. It matches the text. The dashed red boxes seem to mean "the user is refused"; this is not stated, but it did not matter.
- **Table** (not a picture): fits the phone width and is readable.

## Where I would stop

After the made-up shop table and the two paragraphs under it. By then I would have the method, age limits and unknown outcomes, which is enough to act on. I would be missing the warning about fallbacks overloading their target and the advice on testing and coming back, and I would be unsure where payment belongs.

## Layers

I followed everything through "How it fails". "Going deeper" slowed me at the Google paragraph ("interface path", and what was or was not said about authorization) and at "local state", but did not lose me entirely.

## Three changes that would help most

1. Make the card payment row agree with the order of the questions, or say why question 1 does not settle it, and give a test for "safe to finish later".
2. Make the table do what the text asks: show what happens past each limit, and separate copy age from queue deadline.
3. Rewrite the pass paragraph so it says plainly what happens at the start of the outage and what happens after an hour, including who handles sign-in.
