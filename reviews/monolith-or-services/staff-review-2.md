**Verdict: PASS**

Staff review 2 of `content/decisions/monolith-or-services.md`, confirming the
fixes to review 1. No error stands. Pictures were checked from their source
only, since no SVG renderer was available.

## Errors from review 1

- **E1, two process groups: fixed.** Question 2 now requires separate machines
  or containers with their own limits, and says the database is still shared.
  Self-check 1 matches.
- **E2, tangled code missing from question 1: fixed.** The new bullet leads to
  the fixes for tangled code and slow releases in question 2.
- **E3, Istio defence: fixed.** It now asks question 1 of each service, which
  keeps crash isolation, security role and language.
- **E4, "What you give up": fixed.** The modular monolith cell reads the right
  way round, and the monolith row is complete.
- **E5, short answer: fixed.** It names data ownership, callers coping,
  independent release and a team. The summary agrees.

## Changed text and pictures

The short answer, summary, table, three questions and self-check agree. Both
pictures still match: "callers cope if it is down" covers the added "failing
quickly and cleanly", and the picture's question 1 takes in the new bullet. The
availability sum now has its one-program comparison, and the sums are
unchanged.

No new error.

## Notes (not blocking)

- Typo under "Going deeper": "was that the almost all the successful" should
  read "was that almost all the successful". Fix before publishing.
- "Neither helps if the database is the limit" means a bigger application
  machine. "A bigger application machine" at the start of that bullet would stop
  a reader thinking a bigger database machine cannot help.
- Carried over: with two process groups, scheduled jobs that start with the
  build will run in both unless turned off in one.
