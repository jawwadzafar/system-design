**Verdict: PASS** (round 1, step 44). No blocking confusion from the top through "How it fails".

## Short answer, restated

Keep one deployable application with clear parts inside, until you can name a concrete problem that the single deployment causes. Split out one part only if no fix within one deployment works and the part can stand on its own (own data, callers survive its failure, releases alone, can be operated); merge or repair services that must ship together.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Short answer / Question 3 | "a team can run it" | The short answer asks for a team. Question 3 asks for server creation, failure visibility and fast deploys, and the flowchart says "you can run it". I had to guess these are the same test. | slowing |
| In plain words | "a tool or a review enforces it" | No example of what such a tool is or checks, here or in Question 2 ("enforce module boundaries"). I could not act on it without searching. | slowing |
| Three shapes (table) | "All of the next row, and nothing stops the parts tangling" | I had to read the next row first, then come back. | slowing |
| Question 1 | "Write the problem as a sentence with a part in it" | No example of a finished sentence. The bullets are general. | minor |
| Question 1 | "one release train" | Not explained. I guessed a shared, scheduled release. | minor |
| Question 1 | "a different security role" | Role of what? A machine's permissions, a user role, a compliance boundary? | slowing |
| Question 2 | list of fixes | Question 1 lists separate team schedules, different hardware, crash isolation, security role and language. Several have no matching fix, and the page does not say "for these, go straight to question 3". I inferred it. It is also unclear whether the two process groups count as the fix for "different hardware" or "crashes must not take others down". | slowing |
| Rough numbers | "Parts in separate processes" | I assumed this stands for services. The page does not say so. | minor |
| How it fails, Segment | "its in-memory cache became less effective" | Asserted with no reason. | slowing |
| How it fails, Prime Video | "managed components", "coordination step", "hard limit" | I did not know what a coordination step is or what kind of limit was hit. The lesson about boundary traffic still came through. | minor |
| How it fails, Istio | "its own control plane" | Never explained. I read it as "the part that manages the rest". | slowing |

## Terms used but not explained

- release train
- security role
- load balancer (used in "In plain words", not in "Before you read")
- control plane
- coordination step, managed components
- domain (Going deeper; guessable)

## Check yourself

1. My answer: no, run reports as a separate process group of the same build with its own limits. Matched.
2. My answer: no, the shared transaction fails question 3, so keep them together unless the rule can change. Matched.
3. My answer: a distributed monolith; make versions compatible or merge. Matched.

## Pictures

- **Three shapes:** one box; one box with walls; three boxes calling each other. Clear and readable at phone width, in light and dark. It shows the point well.
- **Three questions:** a flowchart with an early exit at each question and one path to splitting. Readable in light and dark. It is tall and breaks across two screens, so the final "yes" box is separated from question 3. Minor. The compressed text in box 3 ("versions mix") only makes sense after reading the bullets.

Screens checked: light 01 to 09, and dark 02, 04 and 05.

## Where I would stop

After the flowchart and "If you already have services". By then I had a usable rule that was complete as far as I can tell. "What it costs" and "How it fails" added weight without changing it.

## Layers

I could follow everything through "How it fails". "Going deeper" was also followable. The one wobble is "Our rule takes a middle line ... Walls with owned data are insurance", which I had to re-read, since "insurance" (against Tilkov being right) is only implied.

## Three changes that would help most

1. In Question 2, say what to do for the problems that have no cheaper fix.
2. Give one concrete example of enforcing a module boundary, and one example problem sentence for Question 1.
3. Explain or replace "control plane", "security role" and "release train", and make "a team can run it" match Question 3's fourth bullet.
