**Verdict: PASS**

Staff review 2 of `content/decisions/multi-region.md`, 2026-12-26, confirming the
fixes to `staff-review-1.md`. No error stands. Three small gaps come from the
changed text. `scripts/check-content.py` reports no errors. I read the decision
picture as SVG source and did not render it.

## The four errors

- **E1, lease fencing: fixed.** The three places are now in three different
  regions. The lease is set up beforehand. Failover has the majority refuse A,
  waits one full lease time, then promotes. Step 5 of the default names it and
  says what risk you carry without it. The price sentence is right: A stops when
  it cannot reach two of the three.
- **E2, the number check: fixed.** The page now says it does not help across two
  databases, asks for a margin and calls the lease protection, not proof.
- **E3, distance and place rules: fixed.** The summary, the picture, its `desc`,
  the alt text and the paragraph under the three reasons agree. The CDN box is
  gone.
- **E4, short limits: fixed.** The picture has a "few minutes" exit, and the
  default, table and short answer state the bound.

## Gaps (none blocks publishing)

- **The 99.99% sum.** 60 > 52.6 is right. But AWS's 30 to 45 minutes is time to
  recover from an issue, which a failover is meant to replace, and AWS uses the
  figures to argue for a second region. They do not measure a warm standby
  failover. The conclusion is cautious and reasonable for other reasons. Suggested
  wording after the 86%: "Noticing and deciding take at least 15 minutes even if
  you fail over, which leaves under 38 for the failover itself and nothing for a
  second event, so do not count on a person-run warm standby to keep a 99.99%
  promise." "Can take at least 15" also reads oddly; "takes at least 15" is
  closer to the source.
- **Between "a few minutes" and "tens of minutes".** A 10 or 15 minute limit has
  no clear branch. The picture sends it to warm standby, whose box says tens of
  minutes. A decidable question would be "Is your limit shorter than your
  rehearsed failover?", or simply "Is it under tens of minutes?"
- **"Stop A's jobs and senders too."** When A cannot be reached, you cannot stop
  them by hand. Add that they should obey the same lease.

## Notes

- "Tens of minutes or more" takes in hours, where the picture picks backups or a
  pilot light. A warm standby still meets the limit, so nobody is hurt.
  "Tens of minutes, not hours" would match the picture.
- "See Going deeper" for distant writers lands on a paragraph about place rules.
  The last-writer-wins paragraph under the design table is the other half.
