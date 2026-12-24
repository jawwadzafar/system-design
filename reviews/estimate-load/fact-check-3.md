# Fact check: estimate-load, round 3

**Verdict: PASS**

A narrow confirming round. The three replacements from round 2 are on the
page as written there, and each is supported by the source itself. No
blocking finding and no wording fix.

Checked on 2026-12-24. Page: `content/decisions/estimate-load.md` as it
stands.

## Scope

Only the three items round 2 asked to be changed: one sentence in "The
reference numbers are old", one sentence in "Going deeper", and the Internet
Archive row of the source ledger. Nothing else on the page was re-checked.

## Counts

| Verdict | Count |
|---|---|
| supported | 3 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 0 |
| Total | 3 |

## How sources were opened

Downloaded again on 2026-12-24 and read as raw text: `w3m -dump` for the two
archive captures, `pdftotext -layout` and `pdfinfo` for the two slide decks.
I also read the Internet Archive's capture index (CDX) for
`norvig.com/21-days.html` for June 2010, and for the two end dates the ledger
row names. No summarising tool was used.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "The best-known table of operation times appears in two sets of talk slides by Jeff Dean of Google, both dated 2009." | "The reference numbers are old" | supported | Both decks have a slide headed "Numbers Everyone Should Know". October deck: title slide "Jeff Dean, Google Fellow", file created 13 October 2009, under Cornell's `ladis2009` directory. March deck: title slide "Jeff Dean, http://labs.google.com/people/jeff", file created 18 March 2009. The March deck carries no date in its text, so its 2009 is the file date; "dated" covers that, and the ledger rows say "file dated". "Best-known" is the page's characterisation, unchanged since round 2 accepted it. | None |
| 2 | "The table there now first appears in a copy from 19 June 2010, after Dean's 2009 slides." | "Going deeper" | supported | Capture `20100611205824`: heading "Approximate timing for various operations on a typical 1GHz PC in 2001", five rows (1 ns, 2 ns, 10 ns, 200 ns, 8 ms). Capture `20100619021128`: heading "Approximate timing for various operations on a typical PC", eleven rows (1 ns, 0.5 ns, 5 ns, 7 ns, 25 ns, 100 ns, 20,000 ns, 250,000 ns, 8,000,000 ns, 20,000,000 ns, 150 ms), which is the present table. The capture index lists four captures in June 2010: 4 and 11 June share one content digest, 19 and 23 June share another. No capture lies between 11 and 19 June, so 19 June is the first copy with the present table. June 2010 is after March and October 2009. The page drops round 2's clause about the 11 June copy; the sentence before it ("from 2003 to June 2010 show a different table") still covers that, and the ledger links it. | None |
| 3 | Archive row: fourteen captures from 2003-10-08 to 2011-05-23, examples 11 June 2010 and 19 June 2010; access "partial read: the timing table only, by the fact checkers in rounds 1 and 2"; used for "When the present table reached Norvig's page" | Ledger | supported | Both links returned HTTP 200 and show the old and the present table respectively, as in claim 2. The index confirms captures exist on 2003-10-08 and 2011-05-23. The access cell is honest: it claims only the timing table, and it says the fact checkers read the captures, not the writer. | None |

## Ledger findings

- The archive row matches the body and names who read the captures. Its
  access level, "partial read", is right and should stay.
- This round read two of the fourteen captures (11 and 19 June 2010) and the
  capture index. The count of fourteen and the contents of the other twelve
  rest on round 2's reading; I confirmed only that the first and last dates
  exist in the index. The row may add round 3 to its credit for the two June
  captures, but it does not need to.
- Nothing in these three items rests on `model memory` or `secondary
  summary`. No talk is implied to have been watched: the sentence says
  "talk slides", and the ledger says "slides read".

## Link findings

The four links in scope returned HTTP 200 on 2026-12-24 and point to what the
page says: the two archive captures and the two Dean slide decks.

## What I could not check, and why

- Whether Norvig's page changed on a day between 11 and 19 June 2010. The
  Internet Archive holds no capture between those dates. The page claims only
  the first archived copy, which is what the evidence shows.
- The other twelve captures behind the row's count of fourteen, and every
  claim outside the three items: out of scope for this round.
