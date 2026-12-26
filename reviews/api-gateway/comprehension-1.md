**Verdict: PASS** (round 1, step 43). The short answer comes through, all three self-check answers match, and nothing from the top through "How it fails" is blocking. Many places are slowing.

## Short answer restated

Stay with the load balancer or reverse proxy until outside callers have to be identified or limited and either several services would each have to build that (and a shared library will not do) or you are publishing the API with keys and quotas. A gateway does not take over permission or business decisions, and if it fails, everything behind it is cut off.

## Confusions, in page order

| Section | Words | Problem | Severity |
|---|---|---|---|
| When to choose what | "Count the rules your load balancer cannot apply" | Nothing is counted. The test is two yes/no questions, and the number that matters is how many services need the rule. | minor |
| Count the rules, and picture 2 | "A shared library counts as one copy. If one team ... one language and the rule needs no shared count" | I had to read it three times. Question 2 asks whether two or more services "need their own copy", then a library used by several services counts as one. The picture's question 2 ("services each need one") leaves out the three conditions, so from the picture alone two services lead straight to a gateway. | slowing |
| Compare | "A count of one caller's requests needs a shared store in a library. Several gateway instances need that too, or a limit divided between them." | Very compressed. I first read "a shared store in a library" as a store inside the library. It also sits after the service mesh paragraph, away from the library row and the "shared count" sentence it explains. | slowing |
| If you add one | "your platform's built-in entry point" | No example of a platform or of such an entry point, so I could not tell whether mine has one. "Security and control needs" gives no test. | slowing |
| If you add one | "may still need a load balancer to spread requests" | The rest of the page frames "load balancer or gateway", and the flowchart reads as a swap. I could not tell which sits in front of which when I have both. | slowing |
| Do not trust | "A header saying who the caller is." | The page never says that the gateway passes the caller's identity to services in a header. It appears here as if known. "Unverified" (verified how?), and "Let only the gateway ... reach the service" (by what means?) are asserted, so I could not act on them from this page. | slowing |
| Do not trust | "Protecting a database by its limit alone." | "Its" has no clear antecedent (the gateway's rate limit), no database has been mentioned, and nothing says what else should protect it. The heading "Do not trust the gateway with these" also reads oddly with this item and the header item. | slowing |
| Rough numbers | "AWS HTTP API" | I read it as any HTTP API on AWS. It seems to be a named gateway product, but the page never says so. | slowing |
| Rough numbers | "The AWS promise covers only its own errors" | Own errors as opposed to what? Errors my service returns through it? | minor |
| Rough numbers, Speed | "it is not the delay the gateway adds by itself" | Then what does 4.26 ms measure? I cannot use either figure to estimate my added delay, and the request rates have nothing to compare with. | slowing |
| How it fails | "This account rests on our researcher's reading; our fact check could not open Canva's report." | It comes before I know which account is meant, and it reads as an internal note. "Researcher" and "fact check" mean nothing to me at that point. | slowing |
| How it fails, Canva | "content delivery network ... the waiting clients all called the API together" | CDN is not taught or listed. Why a late JavaScript file makes clients call the API (the page code could not run until it arrived) is left for me to work out. "Gateway task" is not explained. The paragraph is a long block on a phone. | slowing |
| How it fails, A shared check | "the component that checks quota and policy" | It does not say whether this is a gateway. I assumed it plays the same part. | minor |

## Terms used before or without explanation

- Quota, API key: in the short answer, never explained. Guessable.
- Endpoint: unexplained, familiar.
- Hop: used in the comparison table, explained later under costs.
- Shared store, allow list, REST API, region, service credit, WebSockets, streaming: unexplained.
- AWS "HTTP API" (as a product name), content delivery network, task: unexplained.
- In Going deeper: enterprise service bus (partly described), GraphQL, "edge", "terminate TLS".

## Check yourself

1. My answer: no, the balancer already does HTTPS and spreading. Matches.
2. My answer: key check and quota at a managed or platform gateway, invoice permission in the invoice service. Matches.
3. My answer: the gateway routing; roll back the change, then roll out routes gradually. Matches.

The questions are easy: each answer is stated almost word for word earlier. None tests the library case or the header rule.

## Pictures

- **One front door:** clients go through one gateway to three services, and the gateway decides who, how often and which service. Readable at phone width in light and dark. Clear.
- **Do you need a gateway (flowchart):** two questions, three outcomes, plus a rule that always applies. Readable in light and dark. "Keep it in / one / place" breaks badly and does not say which place (the prose alt text says "a service or a shared library"; the drawing does not). "Keep the balancer" is clear enough. The "Whichever you chose" box sits under "Add a gateway" and at first looks like the next step after it only.
- Tables are readable. I did not open screenshots 12 and 13, or the dark versions other than 02 to 04.

## Where I would stop

After "What it costs". By then I had the decision rule, what must stay in services and the price of adding one, and as far as I can tell it was complete enough to act on. I would have missed the failure cases, especially choosing fail open or closed.

## Layers

I could follow everything down to and including "How it fails", with re-reading at the library rule, the header item and the Canva story. "Going deeper" mostly holds; it loses me a little at "enterprise service bus", "GraphQL" and "an edge collects extra domains and services".

## Three changes that would help most

1. Make the shared library test plain, and put its conditions (one team, one language, no shared count) where the picture and question 2 can be applied correctly. Move the shared-count paragraph next to it.
2. Explain the identity header: the gateway tells services who the caller is this way, which is why they must not be reachable around it and why client copies are deleted. Say roughly how to restrict access.
3. Untangle the figures and the story: say "HTTP API" is an AWS gateway product, say what Kong's milliseconds measure, and move the Canva verification note after the account, with CDN explained in a few words.
