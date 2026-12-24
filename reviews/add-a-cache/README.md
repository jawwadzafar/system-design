# Review record: add-a-cache

The exemplar page went through three rounds on 2026-12-24. Each round used
fresh agents. Reports are in this directory, unedited.

| Round | Fact check | Comprehension | What happened next |
|---|---|---|---|
| 1 | **Fail.** 58 claims: 42 supported, 8 wording fixes, 1 not supported, 7 own inference | **Pass.** 26 notes, 13 of them slowing | The unsupported claim (how the Slack incident began) was corrected. All wording fixes and most confusions were addressed. Two diagrams were redrawn as SVG |
| 2 | **Pass.** 78 claims: 61 supported, 6 wording fixes, 0 not supported, 11 own inference | **Pass.** 31 notes, 13 of them slowing | All wording fixes applied. The page was trimmed to its word budget |
| 3 (confirming) | **Pass.** Scoped to the 40 items changed since round 2: 34 supported, 2 wording fixes, 4 own inference | **Pass.** 20 notes, 8 of them slowing. Whole page re-read | See below |

## Edits made after round 3

These were made after the last reports and have not been through a further
round. All are small, and the first four were specified by the round 3 fact
checker.

1. "nothing will correct it until that value is written again" became
   "nothing is certain to correct it until that value is written again".
2. Ledger, memcache paper row: "replacing cache servers gradually" became
   "upgrading cache servers slowly"; the matching line in "Our own reasoning"
   was changed the same way.
3. Ledger, SRE book row: "testing" removed, since that claim is credited to
   the Amazon row.
4. "Our own reasoning": "stale-entry race" became "wrong-entry race", to match
   the rest of the page.
5. `three-questions.svg`: the two outcome boxes were resized so that the title
   "It holds the system up" no longer touches its border. No wording changed.
6. Front matter: the two review gates were set to `pass`.

## Open comprehension notes, not acted on

Round 3 passed, and these were left for the owner's review instead of starting
a fourth round. They are the reviewer's three most useful suggestions.

1. "A deleted entry cannot be wrong" is followed, two sections later, by a case
   where delete-on-write still leaves a wrong entry. A signpost between the two
   would help. (One was added after round 2 and then cut for length.)
2. Question 3 asks whether the database could carry the full load before the
   page has shown how to work that out, and "limit how many requests may reach
   the database" does not say what happens to the requests over the limit.
3. "Holds the system up" can be misread as "delays the system". This matters
   beyond this page, because the project's tagline uses the same phrase. See
   `docs/owner-decisions.md`.

## What the rounds cost

For this page: two research agents (about 290,000 tokens), three fact checks
(about 380,000) and three comprehension reviews (about 170,000), so roughly
840,000 tokens of agent work, as reported by the agent runs. The one-off
source library survey took about 130,000 more. Later pages should need less
research, because the library and the standards now exist; a comprehension
review is the cheapest step and a fact check the most expensive.
