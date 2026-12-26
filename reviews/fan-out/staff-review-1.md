**Verdict: FAIL**

# Staff review 1: fan-out (step 62)

Read: the page, both pictures, `research/fan-out/`, the news feed case, parts of
add a cache, and Lemmas 1 and 2 and Theorems 1 and 2 of *Feeding Frenzy*. Ran
the Python block: a repeated delivery leaves one entry, and a deleted post
delivered again stays hidden. Arithmetic in "Rough numbers" and "Check
yourself" recomputed and correct.

## Errors

### E1. The equal-posting identity is false as stated

"Count both sides": "If every account posts equally often, average followers per
post equals average authors followed ... Then inserts divided by lookups is
posts divided by reads."

This also needs the set of authors and the set of readers to be the same size.
Total follows = authors x followers per author = readers x follows per reader.

Failing scenario: the page's own question 2. All 500 projects post equally
often, yet followers per post is 400 and authors followed is 20. Inserts over
lookups is 10,000,000 / 28,571 = 350, while posts over reads is 25,000 / 1,429 =
17.5. A reader using the shortcut for any publisher and subscriber feed
(projects, shops, news sources) is out by the ratio of readers to authors, here
20 times.

Smallest fix: "If the readers are also the authors, as among friends, and all
post equally often, ...". Keep "Someone who reads twenty times for each post"
under the same condition.

### E2. The paper's rule is wrong for a newest-first feed

"Which one" says the paper compares "how often the reader looks with how often
the author posts", and chooses "once per reader for a strictly newest-first
feed". It never says that the rate compared then changes. "Going deeper" says
flatly: "it is about how often one reader looks against how often one author
posts."

In Lemma 2 (global coherency) the reader's rate is compared with the **total**
rate of everyone they follow. The one-author comparison is Lemma 1 only. The
news feed case states this correctly, so the two pages disagree.

Failing scenario: the page's own reader, who opens 20 times a day and follows
200 accounts posting once a day, with push and pull costs taken as equal in the
paper's terms. One author at a time: 20 against 1, push. The newest-first rule,
which is what this page's feed and code use: 20 against 200, pull. Opposite
answers.

Smallest fix: in "Which one", "compares how often the reader looks with how
often posts arrive: from one author when authors need not be interleaved by
time, and from everyone the reader follows, deciding once per reader, for a
strictly newest-first feed". In "Going deeper", "how often a reader looks
against how often posts arrive". The picture already says this.

## Gaps

- **Cache delay is not a bound by itself.** "The cache's delay is how long a
  removed item can still show." With delete on change and no expiry, a lost
  invalidation or a late refill shows a blocked post for good. Add "give each
  entry an expiry" (add a cache already says so; the news feed case has the
  race).
- **Crash between saving the post and creating the delivery job.** The page
  covers a job that stops halfway, not one that is never created. Followers
  never get the post and nothing retries. One sentence and a link to the outbox
  in `cross-service-transactions.md`.
- **Filtering after choosing the page gives short or empty pages.** A reader
  who takes the newest 20 ids and then checks them can show nothing to someone
  who has just blocked a busy author, and the client may treat that as the end.
  Say to load more than a page (news feed case, step 5).
- **No branch for a rare reader whose pull is too slow.** In the picture, "no:
  keep pulling" applies even though this path was reached because pull misses
  the limit (a reader following 10,000 accounts who looks monthly). Say: limit
  what the read gathers, or cap follows. The page offers both later.
- **Block direction.** The text says "the reader blocked"; the code has
  `(reader, author)` without saying who blocked whom. The news feed case checks
  both directions. A comment such as "either one blocked the other" is enough.

## Notes

- Pages of followers saved by offset can skip people when someone unfollows
  during the job. Page by follower id.
- A set has no order, so the trimming listed under costs needs a sorted set in a
  real store. The sketch also never trims.
- In "Rough numbers", one post of 1,000,000 inserts on a first-in, first-out
  queue holds every later post for about 100 seconds. The 130 seconds assumes
  ordinary posts keep flowing beside it. "How it fails" covers the defence.
- Question 3: with a read-time check in place the post could not show again, so
  the symptom itself says the check is missing or reads stale data. The answer
  would be sharper if it led with that.
- "A simpler mix, sized in the news feed case": the case sizes it and then
  picks pull. Saying so avoids the impression that it recommends the mix.

## Agreement

Summary, short answer, "Which one", the picture and the self-check agree on the
advice. E1 and E2 are the only places where the reasoning under it is wrong.
