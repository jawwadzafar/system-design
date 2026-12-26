**Verdict: PASS**

# Staff review 2: api-style (step 41)

Reviewed 2026-12-26: the revised page and the decision picture's text.

## Errors from review 1

- **E1, GraphQL permissions: fixed.** "A query reaches someone else's data" says
  to check permission in the business logic for every reachable object and
  field. It matches the authorization section of graphql.org, which I have now
  read from the raw page text.
- **E2, deadline on a stream: fixed.** "Every call that is meant to finish", a
  separate keepalive and reconnect paragraph, and self-check 2 now agree.
- **E3, one busy server presented as gRPC's: fixed.** The failure section says
  any client that reuses connections can do this, HTTP and JSON included.

## Gaps from review 1

Streams breaking, deadline passing over HTTP, and the partner definition are
all closed. The batching condition now matches in the short answer, text,
picture and description. HTTP and JSON still has no failure entry of its own;
the E3 sentence covers the case that matters.

## Changed text

No new error. Notes, none blocking:

- "A service you can make use your interface file" is hard to parse on first
  reading. "A service you can require to use your interface file" reads
  straight. It appears in the short answer, the groups list, the picture and its
  description.
- Keepalive has a trap: a gRPC server can close a client that pings more often
  than it permits. Half a sentence ("at an interval the server allows") would
  cover it. Source: https://grpc.io/docs/guides/keepalive/ (not opened by me in
  this round).
- "Sending them as GET, with cache headers": replies that differ by caller must
  not be marked cacheable by shared caches.
