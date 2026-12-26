**Verdict: FAIL**

Staff review 1 of `content/decisions/monolith-or-services.md`, 2026-12-26.

The order of the three questions is sound, the sums are right (28 / 9 = 3.1,
2.66 / 0.38 = 7.0, 0.999^5 = 0.995, 3 x 12 = 36), and the transaction rule
agrees with the cross-service transactions page. Five errors stand. All have
small fixes. There is no code on the page. No SVG renderer was available, so
the pictures were checked from their source only.

## Errors

### E1. Two process groups do not by themselves separate memory or processors

Question 2 says "run the same build as two groups of processes ... separate
memory and processors", and self-check 1 repeats the advice.

Failing scenario: report generation slows the web pages. The reader starts a
second group of processes on the same hosts, which satisfies the text as
written. Separate processes have separate address spaces but share the host's
RAM and cores, so the report job still pushes the web processes into swap or
gets them OOM-killed.

Smallest fix: "run the same build as two groups of processes on separate
machines or containers, each with its own memory and processor limits". In
self-check 1, add "on its own machines or with its own limits".

### E2. Question 1 leaves out the problem that question 2 and the table solve

Question 1's "These count" list has schedules, hardware, crashes, security role
and language. It has nothing about tangled code. Question 2 then offers
"Tangled code: enforce module boundaries" and "Slow or risky releases", and the
table and the Shopify account treat tangling as the main reason to act.

Failing scenario: a team where each change breaks unrelated tests finds no
listed sentence, reads "No such sentence? Stay as one", follows the picture's
"no" arrow to "Keep one deployment", and never reaches the advice to enforce
boundaries.

Smallest fix: add one bullet to question 1, "Changes in one part keep breaking
others, or releases are slow or risky."

### E3. The Istio defence would merge services that exist for a good reason

"Separate release, separate scaling, separate owners: if none, merge."
Question 1 also counts crash isolation, a different security role and a
different language. All three are missing here.

Failing scenario: a small service holds card data or signing keys, is owned and
released by the same team as the rest, and is not scaled separately. By this
line it is merged, and the whole application now has access to the secrets. The
same goes for a crash-prone media parser kept apart on purpose.

Smallest fix: "Defence: ask question 1 of each service. If it solves none of
those problems, merge." This also matches "If you already have services".

### E4. The "What you give up" cell for the modular monolith reads backwards

The row says: give up "One release, one language, and a shared fate in a
crash". A reader takes this to mean that a modular monolith loses the single
release, which is the opposite of the fact. These are what you are still tied
to.

Smallest fix: "Separate releases and languages; a crash still takes every part
down". The monolith row can stay, but it gives up the same things, so "All of
the next row, and nothing stops the parts tangling" would be complete.

### E5. The short answer drops the conditions that prevent the worst mistake

The third condition in the short answer is "the part can be released alone by a
team able to run it". Question 3 also requires that the part owns its data (no
shared transaction) and that callers cope when it is down. The picture has all
four.

Failing scenario: a reader who stops at the short answer splits billing from
ordering. Billing can be released alone and has a team, so all three conditions
pass, although the order and the charge needed one transaction.

Smallest fix: "... and the part can stand alone: it owns its data, its callers
cope without it, it can be released by itself, and a team can run it."

## Gaps

- **Availability sum has no comparison.** 99.5% is shown for five services with
  nothing for the one-deployment case, so the two are not on the same basis.
  Add half a sentence: against 99.9% if the same request needed only one
  program of the same reliability. It also assumes no retry or fallback.
- **A second process group still shares the database.** If the reports are
  heavy queries, the web pages stay slow after the split into groups. One
  clause pointing to the read replicas or shared database page is enough. The
  same applies to "more copies of the whole application" for load: it does not
  help when the database is the limit.
- **The table's branches do not cover a small team whose code is tangled**, or
  several teams who do not get in each other's way. The short answer says to
  build clear parts from the start, while the table offers plain "Monolith" as
  a choice. "Choose it when: one small team" could say that modules are still
  advised and enforcement can wait.

## Notes

- "Its callers cope when it is slow or down" could be read to forbid splitting
  anything callers cannot do without, such as sign-in. "Cope" includes failing
  cleanly and quickly; a few words would settle it.
- With two process groups, scheduled jobs that start with the build will run in
  both unless turned off in one.
- The Google measurement compares against a single process, not a modular
  monolith with a database elsewhere. The existing warning not to carry the
  ratios over covers this.
