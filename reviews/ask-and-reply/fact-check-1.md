FAIL

# Fact check 1: ask-and-reply

One claim is not supported (the two cases when no reply comes). Sources fetched and read on 2026-12-26.

Sources: MO = MDN, Overview of HTTP. MC = MDN, status codes. ZH = Zero to Prod, HTTP from zero.

Verdicts: 14 supported, 0 wording fix, 1 not supported, 2 own inference, 0 could not verify (17).

| # | Claim (where) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | A message out is a request, the answer a response | supported | MO | |
| 2 | The phone starts each round; ordinarily the computer does not speak first | supported | MO: "The browser is always the entity initiating the request"; ZH | |
| 3 | Opening the shop takes several rounds; photos often one each | supported | MO: further requests for images and other parts | |
| 4 | A request says what to do and to what | supported | MO, requests; ZH | |
| 5 | A reply has a status code and often data | supported | MO, responses | |
| 6 | 200 worked, 404 not here, 500 the computer's code failed | supported | MC; ZH | |
| 7 | 4 codes usually mean a problem with the ask, 5 codes with the computer | supported | ZH: "4xx means the request was wrong; 5xx means the server was wrong" | |
| 8 | HTTP is the agreed rules; `https` scrambles them so they cannot be read or changed on the way | supported | ZH "HTTPS: the same conversation, sealed" | |
| 9 | HTTP does not remember; apps give a pass after sign-in, sent each time | supported | ZH, cookies and tokens; MO | |
| 10 | With no status code, "one of two things happened": never arrived, or saved and the reply was lost ("The reply that never comes") | **not supported** | There are more cases: it arrived and failed before saving, or the computer is slow and will still save it. Book 1 step 11 lists these. A reader may look, see no order, call it never arrived and tap again | "From the phone you cannot tell. The order may not be saved, may still be on its way to being saved, or may be saved with only the reply lost." |
| 11 | Tapping again may make two cakes; say what happened and save the same order once | own inference | Sound; matches Book 1 step 11. No ledger source | |
| 12 | Step 1 and 2: developer tools, Network tab, one line per request with its code | supported | Standard browser behaviour (F12 or Inspect) | |
| 13 | Step 3: with Wi-Fi off, an app on the same laptop may still work | own inference | Holds for a `localhost` app with nothing online; hedged with "may" | |
| 14 | Picture 3, alt and caption | supported | Matches the page | |
| 15 | Skip check 3: code 500 is the computer's side | supported | MC, server errors | |
| 16 | Go deeper: step 11, "What can go wrong between two machines?" | supported | topic-map.json step 11; page covers lost replies | |
| 17 | Ledger rows list what each source is used for | supported | Each listed point is in its source | |

## Ledger

Honest. This check read MO, MC (the parts used) and ZH. The "reply that never comes" section has no source in the ledger; citing Zero to Prod or keeping it as plain reasoning are both acceptable.

## Links

All sources return 200. `../blocks/unreliable-networks.md` exists.
