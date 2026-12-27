FAIL

# Fact check 1: domain-dns-ip (2026-12-27)

Claims by verdict: 16 supported, 2 supported with a wording fix, 1 not supported, 1 could not verify (total 20).

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A client needs the server's address; people type names, the network uses numbers | Intro | supported | Zero to Prod 1.4: "Humans remember names; networks need numbers" | - |
| 2 | IP address is the number of a device on a network; IPv4 form; IPv6 newer and longer | IP address | supported | Zero to Prod 1.4: "identifies a machine on a network"; MDN What is a domain name? shows both forms | - |
| 3 | Public address reachable from anywhere; your server needs one | IP address | supported | Zero to Prod 1.4, private addresses and NAT: cloud servers get public addresses or sit behind a load balancer (acceptable simplification for one server) | - |
| 4 | Private address works only inside one network; laptop usually has one | IP address | supported | Zero to Prod 1.4: "private addresses never appear on the public internet" | - |
| 5 | Domain name is what people type | Domain name | supported | MDN What is a domain name?, Summary | - |
| 6 | `.example` is reserved for examples | Domain name | supported | RFC 2606 section 2. No ledger row says this | Add RFC 2606 to the ledger. |
| 7 | A registrar is "a company that sells names"; you pay to keep it | Domain name | supported with a wording fix | MDN What is a domain name?: "You cannot 'buy a domain name' ... you pay for the right to use" it | "a company that registers names for you; you pay yearly to keep the right to use one". |
| 8 | DNS stores which address belongs to which name; each entry is a record; A record maps to IPv4 | DNS, example | supported | Zero to Prod 1.4 ("A record"); RFC 1035 section 3.4.1 | - |
| 9 | A resolver does lookups for you; provider usually runs one | Step 1 | supported | Zero to Prod 1.4: "usually run by your internet provider, or a public one" | - |
| 10 | Resolver asks other servers until the one holding your records, which answers; resolver passes it back | Steps 2-4, picture | supported | Zero to Prod 1.4: root, .com, authoritative; RFC 1034 section 5 | - |
| 11 | Client sends the request to that address | Step 5 | supported | Zero to Prod 1.4, Now connect | - |
| 12 | Resolvers and clients keep answers, "so most requests skip the middle steps"; this is caching | DNS | supported with a wording fix | Zero to Prod 1.4: resolver "often has the answer already"; MDN What is a domain name?, DNS refreshing and local cache. A client-cached answer skips steps 1 to 4, not only the middle ones | "so later requests often skip the lookup." |
| 13 | After a record change some still reach the old address until expiry | DNS | supported | MDN What is a domain name?, DNS refreshing; Zero to Prod 1.4 TTL | - |
| 14 | localhost always means this device | localhost | supported | Zero to Prod 1.4: "always mean this very machine"; RFC 6761 section 6.3 | - |
| 15 | A port picks one program; localhost:3000; link fails on a customer's phone | localhost | supported | Zero to Prod 1.4, ports and localhost | - |
| 16 | https uses port 443 unless stated | localhost | supported | RFC 9110 section 4.2.2: default 443; Zero to Prod 1.4 | - |
| 17 | `nslookup example.com` shows addresses in the lines under the name | Try it | supported | Run by this checker: Address lines follow each Name line | - |
| 18 | Page 3 covers HTTP and APIs; Book 1 step 9 follows lookup and connection | The limit, Go deeper | supported | topic-map position 9; blocks/one-request.md covers resolver, TTL, connection | - |
| 19 | Ledger: MDN domain name page supports "localhost" | Sources | not supported | The page was fetched: the word "localhost" does not occur in it (raw HTML or text) | Delete "localhost" from that row and add it to the Zero to Prod row. |
| 20 | Ledger: Cloudflare "What is DNS?" read in part; supports resolver, records server, A records | Sources | could not verify | This checker got HTTP 403 with a bot challenge. Not worked around (docs/sources.md). No research log records a successful read | Remove the row. Move "resolver, the server holding a domain's records, A records" to the Zero to Prod row and/or cite RFC 1034 and RFC 1035 (https://www.rfc-editor.org/rfc/rfc1034, rfc1035). Keep it only with a logged read and a label that the fact check could not reach it. |

## Ledger

- Required: the two rows in claims 19 and 20.
- Zero to Prod: whole chapter text read by this checker, so the level may be raised to `full text read` (fact checker, 2026-12-27).
- MDN domain name: article read; supports names, registrars, lookup, caching.
- There is no `research/domain-dns-ip/` log, so the access levels cannot be matched against one. Add it.
- No 6-word run shared with the ByteByteGo chapter text (free part, fetched). No quotations. Pictures drawn by the project script; the chapter figures were not viewed (only their alt text).

## Links

MDN and Zero to Prod links return 200. Cloudflare returns 403 to this checker (not confirmed). Relative link and image resolve. Picture circles 1 to 5 match the steps.

## Not checked

The Cloudflare page; the ByteByteGo figures.
