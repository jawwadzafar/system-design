**Verdict: FAIL**

# Staff review 1: safe deploys (step 57)

## Errors

### E1. The going-back question is too narrow
"Can the old version read what the new one writes?" (short answer, decision
picture and its alt text, self-check 2 in spirit) is not the whole test.

*Scenario:* a release drops or renames a column, or removes an endpoint or
field that old code uses. The old version can read everything the new one
writes, so the answer is "yes". The canary breaches, rollback is automatic, and
every old server fails. `schema-changes.md`, self-check 3, is this exact case.

*Smallest fix:* ask what the summary already asks: "Can the old version still
work with what the new one leaves behind: what it writes, removes or changes?"
Use it in the short answer, the section and the picture. For a removal, add one
line: stop using it in one release, remove it in a later one (link
`schema-changes`). "Ship the reader first" alone does not fit a removal, so the
picture's "no" box should say "Split into two releases" (the wording of the
third "learned" item).

### E2. The table's default contradicts the short answer
The short answer makes a judged canary the default for code. The table makes a
**rolling update** the "Default for code" and keeps "Canary, then waves" for
releases that "would hurt many users".

*Scenario:* a reader takes the table's default on Kubernetes. A rolling update
advances when new pods become ready; it compares nothing with the old version
and applies no stop rule. A release that starts cleanly and returns errors on
one endpoint reaches every server, with no automatic rollback.

*Smallest fix:* in the rolling row, "Default way to replace servers; judge the
first batch as a canary before the rest". State that a rolling update or a
blue-green switch alone judges nothing (blue-green also moves every user at
once). The canary row can then read "Judge a small share before each widening |
The default; more waves when harm would be larger".

## Gaps

- **Picture, missing "hold".** The text says too little data means hold, not
  pass. Question 3 has only "yes" and "no", and a canary with few requests and
  no errors reads as "yes". Label the question "Enough data, and within the
  limits?" or add "too little data: hold".
- **Picture, question 2 "no" is a dead end.** "Wait or widen. Keep a tested off
  switch" does not say whether to continue to question 3. Say "then check the
  limits", and for truly quiet services match the text: canary for loud
  failures only.
- **Breach when rollback is unsafe.** The page says automatic rollback is safe
  only if the check passed, but not what a breach does otherwise. One clause:
  stop widening, page a person, fix forward.
- **After the writer release**, rollback may go back to the reader release, not
  further. An automated or hurried rollback of two versions meets unreadable
  records. One sentence.

## Notes

- Arithmetic checked: 0.999^3000 = 0.0497 (about 5%); 3,000 requests at 1/s is
  50 minutes; at 1/minute it is 50 hours; 1,000 s is about 17 minutes; a
  5-minute check (300 requests) sees no failure 74% of the time, so "usually
  see nothing" holds; 5% x 20% = 1%; 0.05 x 10 = 0.5. All correct.
- 3,000 requests buys a 95% chance of seeing at least one failure, not a
  verdict. The page says so; keep that sentence next to the number.
- "Take a larger share" helps only if the service's total traffic is well above
  1 a minute. At 1 a minute in total, even all of it takes 50 hours.
- Code blocks, SQL, settings: none to run. The SVG was reviewed as source, not
  rendered.
