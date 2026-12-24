# Comprehension review 1: choose-slos

**Verdict: PASS.** Blocking confusions: 0. Slowing: 7. Minor: 7.

Read: the page file and phone screenshots 01 to 13 (light). Screenshot 13 shows
the foot of the page, so I took it as the last one. Nothing else was read.

## Short answer restated

Set a target for two or three things users feel (did the request succeed, was
it fast enough) as a share of good requests over about four weeks, at the
lowest level that still keeps users content, and never 100%. Agree beforehand
what happens when the allowance for failure is used up, lower the target if
your dependencies or repair speed cannot support it, and put a looser number
in any contract.

I believe this matches the page.

## Blocking confusions

None. Every section from the top through "How it fails" can be followed, and
the main advice can be acted on. The items below cost re-reading or guessing,
but none stopped me or left me with a wrong idea I could not correct from the
page itself.

## Non-blocking confusions (the eight most useful, in page order)

| # | Section | Exact words | What I did not understand | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | Before you read / What to measure / Rough numbers | "Availability is the share of time a system is working" then "availability, counted here as the share of requests that succeed" then a table with both "Allowed in 30 days: 43.2 minutes" and "Bad requests in a million" | Two definitions are in play and the page never says how they relate. I had to guess that the minutes column means "minutes of total outage" and that the requests column is the one my request-based target actually uses. The explanation (a large service is rarely wholly down) only appears in "Going deeper". | slowing | Add one sentence where availability is redefined: the last page counted time, this page counts requests, and why. Above the table, say the minutes column is the same allowance expressed as a complete outage. |
| 2 | Then: how to state it | The example target: "99.9% of checkout requests ... return without a server error in under 400 ms" | The short answer says to write one target for success and one for speed. The example folds both into a single target and the page does not say so. I was unsure whether I am meant to write one target or two. | slowing | Say in one sentence that the example combines both for brevity, or split it into two targets (one for errors, one for 400 ms). |
| 3 | Then: how to state it | "Where it is measured. Server logs miss requests that never arrived." | This tells me where not to measure, and stops. The example uses the load balancer; "What it costs" mentions client code. I could not tell which to choose or why. "Load balancer" is also not taught or listed in "Before you read". | slowing | Add a sentence giving the choice: as close to the user as you can afford; the load balancer is the usual compromise; the client sees most and costs most. Gloss "load balancer" in a few words. |
| 4 | Then: how to state it | "'99% within 400 ms' is the same as saying the 99th percentile is 400 ms." | "Percentile" is defined only by this equivalence, and the example switches from 99.9% to 99% without comment. I got it on the second read. | slowing | Define it directly: the 99th percentile is the time that 99 requests in 100 beat. Keep the same share as the example, or say the numbers differ on purpose. |
| 5 | How high to set it, ceiling 3 | "How fast you repair. The same article notes that three full outages a year of 20 minutes each already exceed what 99.99% allows." | Ceilings 1 and 2 give a rule. This one gives only a fact. The rule ("is the error budget longer than a repair takes you?") exists only inside the flowchart. The fact is also per year, while every other figure on the page is per four weeks or 30 days, and the yearly allowance for 99.99% is never stated, so I could not check that 60 minutes exceeds it. | slowing | State the rule in the text: one typical outage, from detection to repair, must fit inside the budget for the window. Give the yearly allowance (about 53 minutes) beside the 60 minutes, or redo the example in 30-day terms using the table. |
| 6 | Agree now what happens when the budget is spent | "While error budget is left, release as usual. When it is spent, stop and repair." and "One incident that uses more than 20% of the budget" | The page never shows how to tell how much budget is spent. I worked out that it is bad events so far divided by bad events allowed in the window, but that is my guess. | slowing | Add a two-line worked example: 1,000,000 requests in the window at 99.9% allows 1,000 bad; 600 bad so far is 60% spent; an incident causing more than 200 bad requests crosses the 20% line. |
| 7 | How high to set it | "a service that may never fail may never be changed" | Asserted, not explained. I assume the missing step is that changes are the main cause of failures, but the page does not say it. | slowing | Add the missing link in a clause: most failures come from changes, so zero permitted failure means zero permitted change. |
| 8 | Short answer vs "A service that beats its target" | "start slightly below what the system does today" and later "treat the target as a ceiling too" | These pull against each other. If I set the target below what the system does, I beat it from day one, which the Chubby story presents as a failure. The page does not reconcile them, and "take it down on purpose" is not something I would do on this page's say-so. | minor | One sentence under the Chubby defence: starting loose is fine, but if you stay well above the target for long, either tighten it or tell dependants not to rely on the surplus. |

### Other minor rough edges (not in the eight)

- "A request the user got wrong is not your failure." It took a moment to see
  this means bad input from the client as opposed to a server error. An
  example (a mistyped card number, a 400-class response) would settle it.
- "an ordinary alert does the job better" (What it costs). "Ordinary alert" is
  not explained; I read it as "alert on each failure".
- "The trade runs both ways." Unclear which two ways. I took it as: a looser
  target also saves money.
- "do not copy the page's target onto the services behind it. They need
  stricter ones." No hint of how much stricter. The arithmetic above it could
  be run backwards for one line of guidance.
- "ask the people who study your users". If nobody does, the only method left
  is slowing the system for colleagues, which covers speed and not failures.
- Ceiling 1 is called a ceiling but is really the starting level; the
  flowchart treats it that way ("Start from the level that barely keeps users
  content"). The text and the picture frame it slightly differently.

## Terms used before explained, or never explained

- **load balancer**: used in the example target, never explained, not in
  "Before you read".
- **99th percentile**: defined only by equivalence (see item 4).
- **long tail / slow tail**: used in "How it fails" and the self-check answer;
  understandable from the 19-in-20 example, never defined.
- **probe**: half-explained ("a probe that tests whether the service is up").
  Adequate.
- **server error**: assumed known. Fine for this reader.
- **ordinary alert**: not explained.
- **locking service** (Chubby): not explained; does not matter to the point.
- In "Going deeper": **mean** (used as a synonym for average without saying
  so), **zones** (explained in brackets, good).

SLI, SLO, SLA, error budget, nine, window, latency and critical dependency are
all explained at first use. That part works well.

## Check yourself

Answered before reading the answers.

1. *My answer:* the event, what makes it good, the share, the window, and
   where it is measured. As low as still keeps users content, never 100%, and
   no higher than dependencies and repair time allow. **Matched.**
2. *My answer:* No. A dependency every request needs caps me at or below its
   own level, and I would want it one nine better than me (99.999%), not one
   worse. Also its 99.9% is a contract figure, which says when I get a credit
   and not how it behaves. Either make payment something I can survive being
   down, or lower the target. **Matched.**
3. *My answer:* the average hides a minority of very slow requests. Count the
   share under a threshold instead. **Matched on the main point.** I did not
   think to add "check you measure where users are"; that part of the answer
   leans on the thin "Where it is measured" bullet (item 3).

## Pictures

All three rendered in the screenshots; none blank or clipped.

- **Three numbers on one scale.** Shows 100%, the measured value, the
  objective and the contract figure on one vertical line, with the error
  budget above the objective and a safety margin below it. Readable at phone
  width. This is the most useful picture on the page; it made the three terms
  click. "Not drawn to scale" is stated.
- **Which ceiling (flowchart).** Three yes/no questions leading to "publish
  the target". Readable; text is small but legible. It carries the repair
  rule that the prose lacks (item 5), so a reader who skips pictures misses
  it.
- **Average no request took.** Two bars, 50 ms and 1,000 ms, with a dashed
  line at the average. Readable. The dashed line is not itself labelled; the
  "Average: 97.5 ms" caption sits below it and I connected the two after a
  second look. Minor.

The 3-column table in "Rough numbers" fits the phone width without scrolling.

## Where I would stop

After "Rough numbers". By then I had the definitions, the five parts, the
three ceilings, the policy and the arithmetic. That is complete and, as far as
I can tell, consistent. A reader who stopped after "In a contract, promise
less" would have the advice but not the minutes table, which is what makes
ceilings 2 and 3 concrete; the table might serve better nearer "How high to
set it".

## Layers

I followed everything down to and including "How it fails". The four failures
are clear and each has a defence I understood; the Honeycomb and Chubby
stories are the most memorable.

"Going deeper" lost me in two places:

- "an hour's figure cannot be rebuilt from those of shorter periods" and "a
  test tool that waits for each reply before sending the next request stops
  measuring while the system is stalled". I understand the sentences but not
  why they are true; both are asserted.
- "Freezing for someone else's outage. The workbook reports two schools of
  thought." The two schools are never named.

Neither affects the verdict.

## The three changes that would help most

1. State the repair ceiling as a rule in the text (an outage, from detection
   to repair, must fit in the budget), and give its numbers in the same period
   as the rest of the page (item 5).
2. Reconcile "share of time" with "share of requests" in one sentence, label
   the minutes column as a full outage, and add a two-line worked example of
   how much budget is spent (items 1 and 6).
3. Finish the "Where it is measured" bullet with an actual choice, and say
   whether the example is one target or two (items 3 and 2).
