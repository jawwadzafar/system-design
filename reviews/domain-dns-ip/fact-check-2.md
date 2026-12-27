PASS

# Fact check 2: domain-dns-ip (2026-12-27)

Claims by verdict: 18 supported, 1 supported with a wording fix (total 19).

## Round 1 fixes

| Fix | State |
|---|---|
| RFC 2606 in ledger | Made; RFC supports it |
| Registrar wording | Made; MDN: you "pay for the right to use a domain name for one or more years" |
| "later requests often skip the lookup" | Made |
| "localhost" moved from MDN row to Zero to Prod row | Made; Zero to Prod has it |
| Cloudflare row removed, RFC 1034 cited | Made. RFC 1034 opened: resolvers, authoritative name servers, caching and TTL |
| Research log `research/domain-dns-ip/` | Not made. Did not block in round 1 |

## Wording fix

| Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| "Your registrar or host usually runs that one" | DNS, step 2 | supported with a wording fix | No ledger source says this. [Namecheap: find your DNS provider](https://www.namecheap.com/support/knowledgebase/article.aspx/10837/93/how-to-find-your-domains-dns-provider/) (opened by this checker through a summarising fetch): the nameservers set for a domain decide the DNS provider; registrar, host and DNS can be different companies; Namecheap domains default to its own nameservers. Nothing read supports "usually" across the industry | "Your registrar, your host or a separate DNS company runs that one, and you edit your records on its website." |

## Changed sentences

- "Your internet provider usually runs one" (resolver): supported, Zero to Prod 1.4.
- Subdomain: supported, MDN domain name page ("you can create subdomains ... developer.mozilla.org").
- "An address starting https ... uses port 443 unless another number is written": supported, RFC 9110 4.2.2.
- "Try it" now asks the AI; no factual claim. Picture 2 matches steps 1 to 5.

## Ledger and links

Four rows support what they list (RFC 9110 and the Namecheap page are not listed; adding Namecheap is optional if the fix drops "usually"). All links return 200.
