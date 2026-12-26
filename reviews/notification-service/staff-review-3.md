**Verdict: PASS**

# Staff review 3: a notification service

- E7: fixed. `THIRD_PARTY_AUTH_ERROR` now has its own row: that row waits with
  backoff and someone is paged; the channel keeps running.
- Gap on in-flight calls: fixed.
- Notes (growth of `replace_keys`, retry looked up before the version check, the
  reply to a lower version, the 1.4 to 1.8 range): all fixed.

I read the changed passages and found no new error. The SQL blocks were run for
review 2; nothing was rerun this time.
