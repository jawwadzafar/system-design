PASS

# Staff review 4: news-feed (confirming review)

All findings of review 3 are fixed: E1 (replay from the donor's applied position,
text and `rebuild.svg`), E2 and G1 (18 copies; 30%, 45% with a zone lost, 49% with
one more machine; 360 machines at 100x), G2 to G10, and the five nits.

Recomputed with no errors: 36 against 384 machines, 2 TB, 96 machines at 200
entries, 4,096 cores or 12 ms, 26 shards and 23%, 2,560 and 480 bytes, 0.9 and
0.4 GB/s, the 100x figures (360, 18%, 39 and about 4 GB/s, 52 million), ranking
figures, about 10,000 block-list loads a second. Index replay and the rebuild
from the primary with a noted log end hold up.

## Errors

None.

## Smaller gaps

1. **Own-post read (step 4, "At ten times").** 347,222 primary queries a second is
   about 3 times the roughly 104,000 cache misses at 10x, yet "At ten times" names
   only the post cache as likely to hurt first. The page says it is unsized. Fix:
   mention this primary load there, or cache it for users who have not just posted.
2. **Time bound (step 6).** Local copies are "counted the same way", that is from
   load. Read literally, a local copy of an old value cannot outlive the 60 second
   deadline by 5, so "60 + 5" does not follow. The stated 65 is only conservative.
   Fix: say the 5 seconds run from when the server takes its copy, capped at that,
   or drop to 60.
3. **Restart from disk (step 8).** A disk snapshot older than the log's retention
   cannot be replayed. Fix: say retention must exceed snapshot age, else use a donor.
4. **Stray line (step 4).** "Stop asking a copy that lags too far." follows the
   own-post paragraph; it means an index copy and belongs under path item 3.
