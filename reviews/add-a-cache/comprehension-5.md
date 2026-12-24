# Comprehension review, round 5: add-a-cache

**Verdict: PASS.** 2026-12-24. A fresh reviewer, given only the page file and
the 13 phone screenshots of the built site (light theme). This file is the
orchestrator's condensed record of the reviewer's reply, not the full text.

- **Short answer restated correctly.** Not first; add one when reads far
  outnumber changes, slightly old answers are fine and the slowness has been
  attacked directly; cache-aside with an expiry; check whether the database
  could cope alone.
- **Self-check:** all three answers matched.
- **No blocking confusion** from the top through "How it fails".
- **Pictures:** all four readable at phone width. The three-questions picture
  is taller than one screen.
- **Lost in "Going deeper"** at the lease paragraph and at "methods that need
  no knowledge of the request rate". Expected for that layer.

Slowing confusions, left as they are (five, none blocking):

1. Why two cache updates can arrive in the opposite order is not said.
2. "Limit how many requests may reach the database" does not say what happens
   to the requests over the limit.
3. The text under the decision picture points forward to "Rough numbers".
4. Slack's servers going "one after another" sounds like the defence "a few at
   a time"; the difference is in "slowly enough for each to refill".
5. Why asking the database again caused more errors at Facebook is not said.

The edits since fact-check round 3 are the six listed in `README.md`, plus
"holds the system up" reworded to "the system depends on the cache" / "the
system needs it". None changes a fact, four were the fact checker's own
wording, so the round 3 fact check stands. The page is set to `published`.
