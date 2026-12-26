PASS

# Fact check 3: putting-it-live

Checked 2026-12-26. Scope: only the sentences changed since round 2.

Verdicts: supported: 4, supported with a wording fix: 2, not supported: 0, could not verify: 0, own inference: 2 (8).

## Claims

| # | Claim | Verdict | Source or reason | Fix (optional, does not block) |
|---|---|---|---|---|
| 1 | Code may be fetched from a website that stores code | supported | Plain rewording of a claim checked in round 2 | - |
| 2 | Keys are long secret strings that let your app use another company's system | supported with a wording fix | Most are secret, but some services issue keys that are meant to sit in the screen code | "long strings ... Most must be kept secret." |
| 3 | The picture shows the simplest case, everything on one rented computer | supported | picture-6 shows server program, database and disk on one rented computer; the phone and address book are clearly outside it | - |
| 4 | The screen part is sent to every phone, so anything secret inside it can be read | supported | Zero to Prod, What a server is, re-read: database passwords and keys to other services 'can never be sent to a browser' | - |
| 5 | Find out whether a stranger can find your passwords or secret keys; step 1 asks your AI to check | supported with a wording fix | Step 1 only asks about the screen code. Secrets can also leak elsewhere, for example from code stored on a public website | Add to step 1: "or in any code stored on a website" |
| 6 | Step 1: ask whether customers can see or change each other's orders and whether secrets are in the screen code; fix before going on | own inference | Sound, and now comes before deploying | - |
| 7 | Deploy steps: you get a new web address; open it on mobile data with the laptop off | own inference | Consistent with the page's account of a host | - |
| 8 | Reading time 5 minutes | supported | 910 words including front matter and sources, under the 1,000 limit | - |

## Ledger and links

No links changed. The sentence about secrets in screen code is supported by Zero to Prod 'What a server is', which is not in this page's ledger. Adding that row would make the ledger complete (optional).

## Pictures

picture-6.svg rendered at twice size in Chromium: no overlapping or clipped text. The widened address book arrows stay clear of the labels; the left arrowhead touches the phone frame, which covers no text. Checked with this machine's fonts only.
