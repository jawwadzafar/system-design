PASS

# Comprehension review, round 1: safe-deploys

No blocking confusion from the top through "How it fails". Several places slowed me.

## Short answer restated

Release every kind of change to a small part first, compare it with the old version under a stop rule written in advance, and widen in stages or go back. First check that the old version can cope with what the new one leaves behind, and if it cannot, release in two steps.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Short answer; What it costs | "Shorten the stages only when a mistake would be small and quickly undone" | The body never comes back to this. No section says how to judge "small" or what to shorten. The nearest text says Amazon keeps the same stages for urgent changes, which seems to pull the other way. | slowing |
| In plain words and later | "is a canary" / "a bad canary" / "judge a small share" | Canary is defined as the act of giving and judging. Later it means the new servers or the group. | minor |
| Table | "The default way to replace servers" and "The default; more waves" | Two rows are each "the default". "These combine" helps, but I re-read to see that one is about how servers are replaced and another about how you judge. | slowing |
| Below the table | "blue-green moves every user at once. The judging is what you add." | How? If everyone moves at once there is no small share and no old version serving alongside to compare with. I could not act on this for blue-green. | slowing |
| Stop rule | "An absolute limit too" | Never said what it is. I guessed a fixed threshold, such as an error rate that stops the rollout whatever the control shows. | slowing |
| Stop rule | the whole list | No worked example of a rule. I know the parts, but not what a filled-in one looks like or how to pick the limits and the minimum number. | slowing |
| Stop rule | "fix forward" | Not explained. Guessed: ship a corrected new version. | minor |
| Check that you can go back | "Test going up and coming back down" | Guessed: test upgrade and rollback. It is terse. | minor |
| Picture | "Will a small share show a fault in time?" | The picture asks this before the page has told me how to answer it. That comes later, under Rough numbers. | slowing |
| Picture | "Wait or widen, keep a tested off switch, then check limits" | No arrow leaves this box, so I had to infer that it rejoins the third question. "Ask about the limits again" also has no loop arrow. | slowing |
| What it costs | "A newer release can be held at a stage while an older one finishes its wait there" | Re-read twice. I did not know releases queue in a pipeline. | slowing |
| Rough numbers | "A one-server stage typically takes at most 10% of a zone's or region's requests" | Why one server would take as much as 10% puzzled me. | minor |
| Rough numbers | "If the service as a whole gets more than that" | More than what? I guessed more than 1 request a minute, which means the canary has only part of the traffic. The sentence before talks of 1 request a minute, 3,000 requests and 50 hours. | slowing |
| How it fails, off switch | "a change sent through a configuration system with no gradual rollout used one" | The hardest sentence on the page. "Used one" means used a kill switch, but I read it three times. Was the change itself the flipping of the switch? | slowing |
| How it fails, off switch | "never on this kind of rule" | No rule has been mentioned in this story. I borrowed "firewall rule" from the 2019 story and am not sure. | slowing |
| How it fails, stage passes | "a certain kind of policy data" | Vague, though the point (the path did not run) is clear. | minor |
| How it fails, side door | "your own generated files" | The text before speaks of rules and content updates, not generated files. | minor |
| Going deeper | "one canary judgement per group of servers" | I could not tell what to do. One change under judgement at a time on any group? | slowing (does not fail) |

## Terms used before or without explanation

- "absolute limit": never explained.
- "fix forward" / "forward fix": never explained.
- "pipeline": never explained (guessable).
- "region": used to define "zone", not itself explained (guessable).
- "bake", "ops toggle": only in Sources, harmless.
- "canary" used for the group of servers, a sense not given.

Explained well: rollout, canary (the act), rollback, production, feature flag, control, zone, cell, kill switch, firewall rule.

## Check yourself

1. Mine: a few user-facing measures, a control at the same time, an absolute limit, minimum requests and wait, and what happens on breach or too little data. Matches.
2. Mine: see whether the old code can read the new dates. It cannot, so ship the reader first, confirm it everywhere, wait, then ship the writer. Matches.
3. Mine: the canary never ran the path that the setting triggers. Put it behind a flag that is off and stage the setting. Matches. The "with test data" detail in the answer did not occur to me.

## Pictures

- Flowchart in "In plain words": change a little, compare, widen or roll back. Clear and readable in light and dark.
- Decision picture: three questions downward, with the "no" outcomes to the right. Text is readable at phone width in both themes. It splits across two screens. The missing return arrows are noted above. The third "no" box packs two different outcomes (too little data, breach), which works but needs a second look.
- Table: readable, though the columns are narrow.

## Where I would stop

After "The decision in one picture". By then I had the method, the stop rule and the rollback check, which is complete enough to act on. I would have missed that changes can go out by a side door and that a stage can pass without running the faulty code. "In plain words" hints at the latter with its three conditions.

## Layers

I followed everything through "How it fails", with the kill switch paragraph the weakest. "Going deeper" is readable; only the last advice on smaller releases lost me.

## Three changes that would help most

1. Rewrite the December 2025 kill switch story so that it says plainly what was changed, what the switch turned off and which "rule" is meant.
2. Show one filled-in stop rule with example numbers, and say what an absolute limit is there.
3. Make the decision picture and the text agree and be followable: give the "wait or widen" box its return path, say before the picture how to tell whether a small share will show a fault, and either explain "Shorten the stages only when..." in the body or drop it from the short answer.
