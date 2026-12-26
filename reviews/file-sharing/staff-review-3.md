**Verdict: PASS**

Staff review 3 of `content/cases/file-sharing.md`, 2026-12-26. I read the changed text in steps 5 to 7, the abandoned-uploads paragraph and the state picture's source (not rendered). No code was run.

**E5 is fixed.** The purge takes `rejected` rows only for files that never passed a scan. Files a rescan flags are blocked and kept until a person decides, a false alarm has a way back (`scanning`, or `deleted`), a rescan that cannot decide changes nothing, and a scanner outage does not use up retries. Text, picture and alt text agree.

**Notes from review 2** are applied: turn the ClamAV alert on, the 2 GB wording, failover undoing a delete, the cascade on the quota delete, and "on average".

No new error.

Optional note: a deleted file held past its 30 days and then cleared as a false alarm goes back to `deleted` and can be purged at once. If that matters, restart its clock on the way back.
