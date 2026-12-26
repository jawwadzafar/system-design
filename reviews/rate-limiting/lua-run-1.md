# Lua rerun, 2026-12-26

Script extracted from the page after the revision (only its comment lines
changed). Run in a local throwaway container, redis:7-alpine (7.4.11), no network.

- 30 calls, rate 5, burst 20: 20 returned 0, 10 returned 1.
- Cost 25 above burst 20: -1.
- PTTL on the key: 3997 ms.
- 200 concurrent calls, rate 0.001, burst 50: exactly 50 returned 0.
