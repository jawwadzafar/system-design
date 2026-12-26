**Verdict: PASS**

No blocking confusion from the top through "Where designs go wrong" (this page's "How it fails"). There are several slowing ones.

## Short answer restated

A small limit service, holding no counts itself, is called once per request and runs one Redis script that takes from all of the account's token buckets or from none. One primary and a replica are enough at 20,000 a second; each rule says whether to allow or deny when nothing can be counted, and rule changes are rolled out as carefully as code deploys.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Step 2 | "rule loading, shard choice and failure handling" | The design has one Redis and no splitting, so what shard is being chosen? | minor |
| Step 2 | "counts in fixed windows of time" | Fixed windows are not explained here or in the listed prerequisite topics. I guessed why that rules out bursts. | minor |
| Step 3 | the script | `KEYS`, `ARGV`, `TIME`, `HMGET`, `HSET`, `PEXPIRE` and `ipairs` get no explanation. The text after it explains only the return value, so I had to work out refill, "take all or none" and expiry from the code. | slowing |
| Step 3 | "local cost = ..." | "Cost" appears with no introduction. Only step 5 says the service sets it, and nothing says when it would be more than 1. It matters again in step 8 ("A cheaper one goes to the store"). | slowing |
| Step 3 | "one token bucket per limit" | I never see what a key looks like (account plus rule name?). Later claims depend on it ("Renaming a rule makes new keys", "Keep the rule's name"). | slowing |
| Step 3 | "Redis runs as one step" | It does not say that nothing else runs meanwhile. Only the Check yourself answer says so. | minor |
| Step 4 | "Report every 100 ms"; "Reporting in batches" | The design is never described. Who counts, what is sent, what comes back, and what does a server do with the reply? I pieced it together from "Until a server hears back". | slowing |
| Step 4 | "10 reports", "Each report covers" | "Report" also means the report routes in this case. I first read it as report requests. | slowing |
| Step 4 | "A client using two connections would get about 2" | I had to infer that each connection sticks to one server. | minor |
| Step 4 | table (screenshot 06) | The table's rules run past the right edge of the card. It is still readable. | minor |
| Step 5 | rule file | Only the reports rule is shown. How is "applies to every route" written for the account rule? Rate has no unit, so how would I write "2 an hour" (Check yourself 2)? | slowing |
| Step 5 | code block (screenshot 07) | "# share who get i" is cut off at phone width. | minor |
| Step 5 | "nested matches" | Unexplained and not used. | minor |
| Step 5 | "Publishing the file", "processes reload it", "Each client fetches" | Published where? How and how often do processes and clients notice a change? The brief asks for this, and I could not build it from the page. | slowing |
| Step 6 | "keeps a tenth of each rule per server" | Why a tenth? The page then says it allows ten times the limit, and gives no reason for choosing it over a hundredth or anything else. | slowing |
| Step 6 | "Connections that hang" | One very long block that is hard to hold on a phone. If the service stops waiting after 30 ms, what exactly stays "blocked" for 15 minutes, and what does that do to later checks? | slowing |
| Step 6 | "leaving callers on their own backstops" | "Backstops" is used as a name although the paragraph above never calls the client's fallback that. | minor |
| Step 6 | "two cannot fail over if a machine running one is lost" | Asserted. The reason (a majority must agree, I guess) is not given. | slowing |
| Step 6 | "Redis Cluster's specification says ... We assume the same" | We are not using Cluster, so I was unsure why it is the evidence here. | minor |
| Step 7 | "30 seconds behind: one refusal" | It does not restate that the bucket was empty in this case too. | minor |
| Step 8 | "With no requests in flight, each of four processes would send about 100 refused calls a second" | The step is skipped: after each refusal the process stays quiet for up to 10 ms, so at most about 100 go out a second. I had to derive it. | slowing |
| Step 8 | "a local bucket in front" | In front of what, and in which process? | minor |
| Whole design | pictures come after all eight steps | I held client, service, store, replica and file in my head for eight sections with no picture. | minor |
| Where designs go wrong | "Among its promises" | I took a moment to read this as Google's promised fixes. | minor |
| Where designs go wrong | "make an error inside it lead to ... `if_uncounted`" | The Cloudflare example is an endless loop, which is not an error that gets caught. The defence does not say what stops that. | minor |
| Check yourself 3 | "and each grants at most about a burst" | "Each" what? Each of the two causes, I think. | slowing |
| Going deeper | "check how its specification keeps one account's keys together" | This gives me a task and not the mechanism. I could not act on it. | slowing |
| Going deeper | "Lease shares" | "Lease" is not explained. | minor |

## Terms used before explained, or never explained

- Fixed windows (never).
- Cost (used in the script, partly explained in step 5).
- Shard (step 2; presumably from the partitioning step).
- Nested matches (never).
- Readiness check (never; I know it from deploys).
- Backstop (never defined as a term).
- Quorum or majority, for Sentinel (never; "quorum" appears only in Sources).
- Hash slots, lease (never; Going deeper).
- Redis script commands (never).

## Self-check answers

The answers were visible in the source file and in the screenshots (all sections open), so this is not a clean blind test. These are what I could support from the body of the page.

1. Nothing else can run between read and take, and a refused request must not spend another bucket. **Matches.**
2. A burst of 2 refilling over an hour, a longer expiry, more memory, check the validation maximum, probably `deny`. **Mostly matches.** I would not have spotted unprompted that it can allow 4 in one hour, though it follows from "burst plus rate × time" in step 8.
3. Probably not: the replica may be behind or its clock ahead, so a bucket gives about one extra burst. If it goes on, look for two primaries or local fallback. **Matches.**

## Pictures

- **Whole design:** server processes call the limit service, which runs a script on the Redis primary; the primary copies to a replica; the rules file feeds the service. Readable at phone width. It leaves out the client's own fallback and rule copy, which are a large part of the failure story.
- **One check:** remembered refusal, then script, then allow or 429, with a dashed path for no answer leading to local counting or 503. Readable. The top box's subtitle ("a remembered refusal") repeats its title and drops the condition that matters, which the alt text has ("covers this cost"). The dashed line runs along the script box's left border and is easy to miss where it starts.

No picture is blank.

## Where I would stop reading

After step 3, or at the latest after step 6, which is where the text gets densest. By step 3 I have the core (one atomic script, a shared service) and it seems complete for the happy path, but I would not yet know what happens on failure. Step 6 covers that. Steps 7 and 8 read as refinements.

## Layers

I could follow everything through "Where designs go wrong", with rereads in the script, the batching alternative and step 6. "Going deeper" mostly holds; it loses me slightly at Redis Cluster hash slots.

## Three changes that would help most

1. Introduce the script before showing it: what a key is, what "cost" is, and three or four plain lines on what the two loops do.
2. Describe the batched-reporting design in two sentences before counting it, and use a word other than "report" for it.
3. Break up step 6 (above all "Connections that hang") and give the reasons for "a tenth" and "three Sentinels".
