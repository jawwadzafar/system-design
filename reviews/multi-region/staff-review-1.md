**Verdict: FAIL**

Staff review 1 of `content/decisions/multi-region.md`, 2026-12-26. Four errors:
two in lease fencing, two in the recommended default.

The sums check out: 52.6 minutes, 86%, 200 and 60,000, 150 ms, 6 hours and
6,000. `scripts/check-content.py` reports no errors. I rechecked AWS
fundamental 1 for the 15 and 30 to 45 minute figures. I did not render the
pictures; I read their SVG. There is no code or SQL to run.

## Errors

### E1. The lease, followed literally, ends in split brain

Text: "a lease it must renew from a majority of three separate locations,
stopping writes when it cannot. Wait past expiry."

Two failing scenarios:

- **A can still renew.** Region A is failing its users, or is cut off from B
  only, but still reaches the lease locations. This is when a person decides to
  fail over. They wait one lease period and promote. A has renewed all along and
  never stopped. Nothing in the text says to stop A getting the lease again, so
  waiting "past expiry" proves nothing.
- **The locations are in A.** "Three separate locations" can be read as three
  zones, or two sites in A and one in B. Cut A off from B and A keeps its
  majority, takes writes for ever, and B is promoted beside it. This is the very
  case the subsection opens with.

The default has only regions A and B, so the reader has nowhere obvious to put
the third location.

Smallest fix, replacing those sentences:

> One way is a lease it must renew from a majority of three places in three
> different regions, stopping writes when it cannot. It has to be in place
> before the trouble. To fail over, first make the majority refuse A's renewals,
> then wait one full lease time, then promote.

Then name the lease in "The default, spelled out" (step 5 or a new step), or say
that without it the decider cannot be sure A has stopped and must accept that
risk in advance. At present the default has no standing fence, and "If you
cannot be sure A has stopped, promoting is a gamble" leaves the person on call
with no branch in a real regional loss.

### E2. The number check does nothing in this design

Text: "A stalled machine can overrun a lease, so the locks page has the storage
check a number too."

A number is refused by the one storage that both holders write to, once it has
seen the newer number (the locks page says so). Here A writes to A's database and
B writes to B's. A cut-off A never sees B's number and refuses nothing. A reader
will believe the stall case is covered, and it is not.

Smallest fix:

> A stalled machine can overrun a lease. The number check on the
> [locks page](distributed-locks.md) does not help here, because A and B write
> to different databases. Leave a wide margin between A stopping and the lease
> ending, and treat the lease as strong protection, not proof.

### E3. Distance and place rules are sent to a warm standby

The front matter `summary` says to stay in one region until losing it, "a rule
about data, or distant users" justifies the cost, "then run a warm standby".
The picture does the same: "distance need a second region? yes", "Only distant
readers? no", "no write lost? no", "hours OK? no", warm standby.

- **Distant users who write** (an app whose users in Asia save all day, primary
  in Europe). A warm standby serves no users and takes no writes. They are
  exactly as slow as before.
- **A rule about where data must be kept** (EU customers' data stays in the EU,
  other customers' in the US). A warm standby copies all data from A to B. It
  does not place anyone's data, and may itself break the rule.

The page knows the answer (home region per record, Rippling's home region per
company) but the decision never reaches it.

Smallest fix, narrowing the claim: make the first question in the picture "Must
you survive losing a region?" with "no: stay with several zones", and drop the
CDN box or move it beside the picture. Under the three reasons add: "A standby
answers only the first. For place rules, or distant users who write, give each
customer a home region (see Going deeper); this picture does not cover that."
Change the summary and the picture's `desc` and alt text to match.

If a rule demanding recovery from a lost region is meant to stay in the picture,
the reworded first question still covers it.

### E4. Short downtime budgets land on "warm standby, a person decides"

The picture and table send everything under "hours" to warm standby. "Less"
includes five minutes, or a 99.99% promise. The page's own AWS figure says
noticing, deciding and acting can take 15 minutes, before B has been promoted or
grown. A reader with a five-minute limit who follows the default misses it on the
first regional loss. Hot standby and active/active are in the table but no
branch of the picture reaches them.

Smallest fix: under "The default, spelled out" and in the picture's last box,
bound it: "Warm standby: for limits of tens of minutes or more. A person-run
failover will not meet a limit of a few minutes; that needs a full standby or
active/active with automation, which this default does not cover."

## Gaps

- **Growing against "capacity already in B".** "The failover needs the thing that
  failed" says to use only the data plane, with capacity already in B. The
  default and the failover order say "Grow region B", which needs B's control
  plane, quota and spare instances at a time when others may be moving there too.
  Say that the default accepts this risk and that hot standby removes it.
- **The lease adds a way to stop.** A healthy A that loses two of the three
  places, or its links to them, stops writing. It also makes A depend on other
  regions, which step 4 advises against. One sentence on the price.
- **Fencing only the database.** A region A that "still serves its own users"
  also runs schedulers, queue consumers and outbox senders that call payment and
  e-mail services. Fencing database writes, or promoting B, can leave both
  regions sending. Say "fence the jobs and senders too". The Form3 outbox
  paragraph is the natural place to point to.
- **Break-even uses the wrong design's price.** "Two cost 200,000" is AWS's
  typical doubling, and AWS ties doubling to hot standby (fundamental 1, same
  paragraph). The default is a small copy. Say the sum is for a full second
  region and that a warm standby needs fewer saved hours. It also leaves out the
  cost of lost writes and counts only hours saved after the failover time.
- **The 86% sum draws no conclusion.** 30 to 45 minutes is AWS's time to recover
  from any one issue, and AWS uses it to argue for a second region at 99.99%. The
  page stops at the percentage, under a default where a person-run failover
  takes a similar time. End with what follows: at 99.99%, one such event uses
  most of the year, so a slow, person-run recovery is not enough.
- **Moving back.** "Copy from B to A" will not work onto an A database that has
  diverged. Save the stranded writes, then rebuild A's copy from B. A also needs
  fencing discipline in the reverse direction: B stops writing before A starts.

## Notes

- "Wait for another region ... typically means three regions" agrees across the
  short answer, text, picture and check questions.
- Check question 2 is right. Add that "2 minutes behind" is the last lag reading
  taken before A went quiet, so the count is an estimate.
- The lag picture and its alt text agree with the text.
- "Alternatives argued fairly": pilot light and backups get no data loss figure
  in the table, though backups can lose hours. A few words in the backup row
  would put it on the same basis as the warm standby paragraph.
