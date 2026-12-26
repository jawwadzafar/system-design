**Verdict: FAIL**

# Staff review 1: Where do you draw a service boundary?

Read: the page, both SVGs (as source), both research files, and the neighbouring
decision pages. The sums check out: 0.999^5 = 99.50%, 0.999^10 = 99.00%,
50 x 2 ms = 100 ms, 3 / 20 = 15%. There is no code to run.

## Errors

### E1. A test 4 failure can destroy a line that passed

Result table, row "Only test 4 fails": "Find a finer line. None passes: one
part, and name the teams that share it."

Scenario: the tracking/billing line passes tests 1 to 3. Tracking needs two
teams, and no finer line inside it passes. "One part" reads as: merge the two
candidates. The reader now has tracking plus billing in one part, needing even
more teams, which fails test 4 harder. A part being too big is never a reason to
merge it with its neighbour. The test 4 paragraph says to look *inside* the big
part, so the table also disagrees with the text.

Smallest fix: "Keep this line. Look for a finer one inside the big side. None
passes: leave that side whole, and name the teams that share it."

### E2. Test 2 counted by commits passes lines that fail

"Look at recent features or commits."

Scenario: two existing services in separate repositories. Every feature needs
both, but each commit lives in one repository, so no commit ever "also had to
change the other side". The count is 0% and the worst possible line passes. The
same happens with one repository when people commit each part separately. This
is the case the page most wants caught ("Services that move in step").

Smallest fix: count features or tickets, not commits. "Look at recent features
or tickets. Commits alone miss a feature that was committed in two pieces." The
CodeScene page already in Sources groups changes by ticket or time period as
well as by commit (research B16).

## Gaps

- **G1. Test 1 on module lines.** "The same tests work for modules and
  services", but modules in one program with one database can share a
  transaction. Applied literally, "every booking creates its charge row in the
  same commit" merges the booking and billing modules, and a few such rules
  collapse the modular monolith. Test 3 has a module exception; test 1 has none.
  Either add one (a module line may share a transaction if each side writes only
  its own data; note it, as in test 3) or say that test 1 is deliberately as
  strict for modules, and why.
- **G2. Reasons to separate that the tests never ask about.** Card-data handling
  and checkout may change together and fail test 2, yet must be kept apart for
  security. The same goes for very different load or crash isolation. Step 44
  lists these. One sentence: a line needed for one of those reasons is judged by
  "One service or many?", and these tests do not overrule it.
  Link `monolith-or-services.md`. Microsoft's
  boundaries page (research B6) also says to split or merge for such needs.
- **G3. Small counts in test 2.** A quiet side with 2 changes, both shared, is
  "100%" and forces a merge. Say that a handful of changes settles nothing; use
  expected changes as for no history.
- **G4. Picture and alt text on test 3.** The alt text says a yes to any of the
  first three "means move the line or merge", which drops batching, the cure the
  text says to try and then pass. In the picture, "Batch, move or merge" and
  "Move it or merge" are dead ends with no retest. Fix the alt text to "batch,
  move or merge", and consider "Move and retest, or merge" in the side boxes.
- **G5. Self-check 2.** "May use a copy, if the library accepts that it can be
  slightly old" gives no other branch. By the page's own rule, if it does not
  accept (a suspended member must never borrow), that is test 1 again. Say what
  then: loans asks members at loan time, or status moves to loans.

## Notes

- "Whether to make it a network line is another, and a later step, one service
  or many." That page is step 44, before this one; the wording is step 44's
  forward reference turned round. Write it as a link to
  `monolith-or-services.md`.
- The availability table has no conclusion. Add what it is evidence for (a
  request that needs many services across your lines fails more often), and that
  modules in one process do not multiply this way.
- "A team of 6 to 10 people per service-owning team" repeats itself, and test 4
  never uses the figure.
- The booking/pricing example offers "keep them together, or move"; the table's
  order is move and retest first, then keep together.
- The tracking/billing example should say billing is the side that changed less
  often, since test 2 depends on it.

## Consistency

Short answer, summary and self-check agree with the four tests. The exceptions
are the test 4 row (E1) and the figure's alt text (G4). Alternatives (layer cut,
noun cut, business cut) are argued on the same basis, and the half threshold is
honestly labelled as the page's own.
