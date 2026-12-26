**Verdict: PASS**

Staff review 2 of `content/decisions/api-gateway.md`, 2026-12-26: confirmation
of review 1. Read the revised page and `do-you-need-one.svg` (source, not
rendered). Sources added or re-described since review 1 were not re-checked;
that is the fact check's job.

## Errors

- **E1, forged identity header: fixed.** The bullet now has the gateway delete
  any client-sent copy, on every route, before setting its own, and keeps the
  restriction on who can reach the service.
- **E2, no library outcome: fixed.** The short answer, the text under question
  2, the "no" box and the alt text all allow a shared library, with the
  conditions (one team, one language, no shared count) stated in the body.
- **E3, summary against short answer: fixed.** The summary now gives both
  reasons.

No new error found in the changed text. The gaps from review 1 (limits across
instances, writes finishing after a cut-off, held connections, balancer beside
the gateway, price unit, "costs least") and the picture note are all dealt
with.

## Notes

- Question 2 in the picture says "services need a copy"; the text says "their
  own copy". Adding "own" would stop a reader of the picture alone from
  answering yes when a library serves both services.
