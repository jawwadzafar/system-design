PASS

# Fact check 2: how-your-phone-finds-it

Sources in the ledger fetched and read again on 2026-12-26. Scope: round 1 fixes and new or changed text, its picture labels and its skip check.

Verdicts: supported: 9, supported with a wording fix: 0, not supported: 0, could not verify: 0, own inference: 0 (9).

## Round 1 fixes

- Mobile-data step (12): resolved ("While the app runs only on your laptop, it will most likely fail").
- Unused MDN web server ledger row (16): removed.

## Claims

| # | Claim | Verdict | Source or reason | Fix |
|---|---|---|---|---|
| 1 | `localhost` link sent to a sister looks inside her own phone | supported | Zero to Prod, networks: "always mean this very machine" |  |
| 2 | IP address; Internet Protocol; port picks the program | supported | Same, "the building and the apartment" |  |
| 3 | Some apps and laptops block same-Wi-Fi access until a setting changes | supported | Same: server listening on 127.0.0.1; firewalls |  |
| 4 | Private address, one shared public address, outside messages do not reach the laptop | supported | Same, "NAT" |  |
| 5 | Address bar says `localhost`: only the laptop can use the link | supported | Same |  |
| 6 | Same-Wi-Fi link to try on the phone; fails on mobile data while laptop-only | supported | Same; hedged |  |
| 7 | Names are paid for and can be lost; answers are remembered for a while | supported | MDN, domain name: "pay for the right to use"; "DNS refreshing" |  |
| 8 | Picture 2 labels, alt and caption | supported | Rendered; match the text |  |
| 9 | Skip check 2 | supported | Zero to Prod, networks |  |

## Ledger and links

Both source links return 200. Step 9 link target exists with the stated title. Ledger is honest.
