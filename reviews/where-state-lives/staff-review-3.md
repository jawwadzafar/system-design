**Verdict: PASS**

# Staff review 3: Where does state live?

No error stands.

- **E2: fixed.** Going deeper now limits "sign-out removes both copies" to a
  cache all servers share, and says what happens with the per-process default.
  This matches the run in review 2 (Django 6.1.4).
- **E1: still fixed.**
- **Fact-check round 2 wording** (128 bits, Application Load Balancer, "gives
  requests in flight time to finish", "about a second or less", "among the
  costs", the `cached_db.py` source row): no new correctness problem.
- **SQL run claim** (fact check 2, claim 30): settled. The whole block as now
  printed, `DELETE` included, runs on PostgreSQL 16 with `ON_ERROR_STOP` (`$1`
  replaced by a literal).
