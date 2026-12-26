PASS

Comprehension review, round 1, step 59 (`content/decisions/cost.md`). No blocking confusion from the top through "How it fails". There are several places where I had to re-read or guess.

## Short answer, restated

Before cutting anything, find out who owns each cost and what one unit of work (say an order) costs; then remove what is unused, then fix the big items that repay the engineering time, and commit to a discount only at the end. For each cut, check what the money was protecting, and if it was failure cover, recovery or record keeping, the person responsible for that risk decides.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| In plain words | "There are three things to work on: how much work is asked for, how much equipment you hold..." | The page never comes back to these three. I could not tell which cut belongs to which, or what I should do with the list. | slowing |
| Choose the cut (table) | "Spread across zones"; "discounted commitments" (just above, in First: see it) | "Zone" is defined about two screens later, under Rough numbers. "Commitment" is used before it is explained. | slowing |
| Choose the cut (table) | "What it can break: Cheap, quick reads" | Read as a thing that breaks, this is odd. I had to work out that it means reads stop being cheap and quick. | minor |
| Choose the cut | "Spare machines. AWS sells unused capacity..." | "Spare" just meant my idle failover machine ("A spare or a backup may sit idle"), and means that again under "Less slack". Here it means the provider's leftover capacity, and the table calls it "Spot machines". For a moment I thought this was about cutting my spares. | slowing |
| Choose the cut | "traffic taking a paid route when a free or cheaper one exists. The sums are below." | I could not act on this. No example of a paid or free route appears until Going deeper, and the sums below only price zone-to-zone traffic. "Sites" is also not tied to "zones" yet. | slowing |
| What it costs / Rough numbers | "region" | Never explained. I guessed a geographic area. | minor |
| Rough numbers, Crossing zones | "in each direction ... charged on both sides, is 100,000 × 0.02" | "Each direction" and "both sides" are two different phrases. I had to guess that one gigabyte is billed once to the sender and once to the receiver. | slowing |
| Rough numbers, Commitments | "pay on demand for more than (1 − discount) of the term" | The rule is stated with no reason. I had to work out that the commitment is paid for 100% of the hours at (1 − discount) of the price. "On demand" is not defined; "paying as you go" in the same sentence let me guess. | slowing |
| Rough numbers, Commitments | "its flexible plan and ... its narrower one" | Flexible or narrow about what? This matters later for "Committed to the wrong thing". | slowing |
| The decision in one picture | Branch from box 3 to "Risk owner" | Only the "nothing" path is labelled. The side path has no "something" or "yes" label, and no path shows what happens if the owner says no, apart from the small grey note. | minor |
| How it fails, cheaper class | "object" | Not explained. I took it to mean a stored file. | minor |
| How it fails, wrong thing | "buy in smaller pieces" | Smaller amounts, shorter terms or staggered dates? I could not act on it. | minor |
| Check yourself 2 (answer) | "Commit only to the smaller level that runs nearly all the time" | The question says the machines are needed half the hours and switched off the rest, so the level running nearly all the time could be zero. "Smaller level" assumes some machines that the question does not mention. | slowing |
| What you can do now | "say what it includes and hides" | "Includes" is taught. What a unit cost hides is scattered between "The saving comes back" and Going deeper, and is never named as such. | minor |

## Undefined or late terms

- zone (used in the table, defined later)
- commitment (used before it is explained)
- region (never)
- on demand (never)
- object, object storage (object never; "object storage" only glossed as S3 in Going deeper)
- standby (not defined; may come from the redundancy step, but "Before you read" does not say so)
- storage rules (never, minor)

## Check yourself

1. Mine: split the bill by owner, work out a unit cost, and ask what each item protects. Matched.
2. Mine: no. They would use 50% of the hours and need more than 60% to break even. Keep switching them off. Matched, apart from the "smaller level" wording noted above.
3. Mine: each object is billed at a minimum size (128 KB in the example), and there are minimum durations and read fees. Matched.

## Pictures

- **Flowchart (In plain words).** Bill, split by owner, divide by work, cut and measure. Readable in light and dark. It adds little beyond the text.
- **Decision diagram.** Five steps with a side route to the risk owner. Readable at phone width in light and dark. The only weakness is the unlabelled side branch.
- **Storage growth chart.** Keeping everything climbs in a straight line; 90-day retention goes flat at 9,000 GB. Clear and readable in light and dark, and it makes the point at once.

I viewed light shots 01 to 10 and dark shots 02, 04 and 06, not the rest.

## Where I would stop

After "The decision in one picture". By then I had the order of work, the table of cuts and the risk question, which is complete enough to use. I would have missed the break-even rule, the repayment sum and the small-file trap, so I would not yet be able to test a commitment.

## Layers

I could follow everything through "How it fails". Going deeper was mostly followable. "Trading one resource for another" (pieces plus spare pieces) asserts the method without saying how rebuilding works, and "Bytes across zones" packs NAT gateway, gateway endpoint and S3 into a few lines that I had to read twice.

## Three changes that would help most

1. Give the commitment break-even rule one line of reason, define "on demand", and say what "flexible" and "narrower" refer to.
2. Explain "zone" and "commitment" before the table uses them, and rename the "Spare machines" heading so it does not collide with failover spares.
3. Make the Network advice actionable in the main path with one example of a paid route and its cheaper alternative, or point to Going deeper.
