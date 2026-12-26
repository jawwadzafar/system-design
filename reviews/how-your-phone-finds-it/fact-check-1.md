FAIL

# Fact check 1: how-your-phone-finds-it

The page's facts hold. It fails on the ledger: one row lists a claim the page does not make. Sources fetched and read on 2026-12-26.

Sources: ZN = Zero to Prod, Networks from zero. MD = MDN, What is a domain name. MW = MDN, What is a web server.

Verdicts: 14 supported, 1 wording fix, 1 not supported, 0 own inference, 0 could not verify (16).

| # | Claim (where) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | A `localhost` link sent to someone else looks inside their own device (opening) | supported | ZN: localhost "always mean this very machine" | |
| 2 | A network is a group of devices that can message each other; the internet is many joined | supported | Standard definition; ZN | |
| 3 | Places on a network have an IP address; IP is Internet Protocol | supported | ZN; MD | |
| 4 | A port says which program the message is for | supported | ZN, building and apartment | |
| 5 | `.example` names are set aside for examples | supported | RFC 2606 (opened by this check; not in the ledger) | |
| 6 | DNS turns names into numbers; three steps | supported | MD "How does a DNS request work?"; ZN | |
| 7 | You pay for a name for a year or more; stop paying and you lose it | supported | MD "Who owns a domain name?" | |
| 8 | The IP address may work on home Wi-Fi if app and laptop allow it | supported | ZN: a server listening on 127.0.0.1 only accepts the same machine | |
| 9 | From outside it usually fails: private address, one shared public address | supported | ZN, private addresses and NAT | |
| 10 | Devices remember address answers for a while; waiting often fixes it | supported | MD "DNS refreshing" | |
| 11 | Step 1: if the bar says `localhost`, only your laptop can use the link | supported | ZN | |
| 12 | Step 3: on mobile data "the same link... will most likely fail. Now you know why" | supported with a wording fix | True only if the app still runs on the laptop. An app already hosted online will work | "If your app still runs only on your laptop, it will fail." |
| 13 | Picture 2, alt and caption | supported | Matches steps 1 to 3; the arrow from the address book is its answer | |
| 14 | Skip check 2: `localhost` means the device the link is opened on | supported | ZN | |
| 15 | Go deeper: step 9, "What happens to one request?", including the address lookup | supported | topic-map.json step 9 and title match; the page covers finding an address | |
| 16 | Ledger: MW is used for "Why a home connection may not keep the same address" | **not supported** | MW does say not all providers give home lines a fixed address, but the page never says a home address may change | Delete the MW row, or add one line: "Your home's public address can also change from time to time." |

## Ledger

- MW row: see 16.
- ZN and MD rows are fair. This check read all three pages' text in full (fact checker, 2026-12-26).

## Links

All sources return 200. `../blocks/one-request.md` exists.
