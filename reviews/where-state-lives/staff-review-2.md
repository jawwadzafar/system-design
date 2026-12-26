**Verdict: FAIL**

# Staff review 2: Where does state live?

E1 is fixed. One new error in changed text (E2).

## E1: fixed

The database cell now says "if its disk survives", and the sentence under the
table says what remains when the disk is lost.

## Gaps and notes from review 1

| Item | Status |
|---|---|
| Stop-a-server test against question 1 | Fixed |
| Encrypted cookie, text and picture | Fixed (picture checked from SVG source) |
| Rails default cookie store | Fixed |
| Step 29's "shared store" | Fixed |
| Cookie settings | Addressed: declared outside the page, with a pointer |
| Cost of no eviction, own store, expiry | Fixed |
| Redis default | Acceptable: the page does not name the default but says "Check which yours uses" |
| Threshold for the shared store | Fixed: says there is none, and what to look at |
| UPDATE reviving an idle session | Fixed. Re-run on PostgreSQL 16: idle-expired and ended rows give UPDATE 0 and no row |
| Bulk delete under a cache; cart on one browser; SHA-256; Slack fit | Fixed |

## E2: "Django's sign-out removes both copies" is true only with a shared cache

Going deeper. Django's default cache is local memory, one per process. With the
cached database engine and that default, sign-out deletes the database row and
the cached copy of the process that handled it. Every other process still serves
its own copy, so a copied session ID keeps working after sign-out.

Reproduced on Django 6.1.4: a forked worker had loaded the session; the parent
called `flush()`; the worker's next load still returned `{'u': 7}`.

Smallest fix: "With a cache that all servers share, Django's sign-out removes
both copies. With its default, a cache in each process, the others keep theirs."
The research notes already record that Django's local-memory cache is not
multi-process safe (W8).

## Other changed text

The hardware line, the Square caveat, the failure defence, the revocation
wording and the new test sentence raise no correctness problem.
