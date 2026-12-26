# Code run 1: file-sharing, revision after review 1 (2026-12-26)

Script: `revision_checks.py` in this folder. Throwaway containers: Versity S3
Gateway v1.12.0 and PostgreSQL 16, plus a Python 3.12 client. All removed
afterwards. Nothing ran against AWS S3.

| Check | Result |
|---|---|
| Part address with signed length and MD5: 20 MiB; one byte short; no checksum header | 403 SignatureDoesNotMatch, each |
| Same address, one bit flipped | 400 BadDigest |
| Same address, exact 8 MiB | 200; listing shows 8,388,608 bytes |
| Abort after completion | NoSuchUpload; object still there |
| Then delete object, then repeat both | both harmless; object gone |
| Join with the listed ETag after the part was replaced | InvalidPart |
| Claim `deleted`: 31 days old, 1 day old | 1 row, 0 rows |
| `uploading` to `completing`, then retried | 1 row, 0 rows |
| Claim `rejected`: 8 days old, new | 1 row, 0 rows |
| Delete row and release quota (600): purge of row 1, repeat, row 4, a `scanning` row | used 500, 500, 400, 400 |

The race test (`state_races.py`) was not rerun: its SQL is unchanged. The page's
"about 230 to 280" covers the writer's and the fact checker's runs.
