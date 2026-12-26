**Verdict: PASS**

Page: `content/cases/rate-limiter.md`. Round 5, after the readability pass. No errors stand.

I checked only the listed additions. No code was run and no container started.

| Addition | Result |
|---|---|
| Cost set to 1 for this brief | Right. It fits every burst, and the remembered-refusal rule still holds |
| Key format `42:reports` | Right. It gives one bucket per account and rule |
| Account rule with `routes: ["/*"]` | Consistent with "every route" and with the two-bucket report request. 2 ÷ 3,600 is about 0.00056 |
| How rule changes reach processes and clients | Consistent with "without redeploying", the last good file and the client's saved copy |
| Reason for "a tenth" | Right. 100 servers at a hundredth give the limit rate, and an account on one server would get 1 a second |
| Sentinel majority | Right. Three or more, and two cannot keep a majority after losing one |

## Notes (optional)

1. "At least three Sentinels" helps only if they run on separate machines. Adding "on separate machines" would close that.
2. A file that is only partly copied can still parse, with the last rules missing. Copying to a temporary name and then renaming avoids it.
