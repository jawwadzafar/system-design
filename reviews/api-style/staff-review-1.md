**Verdict: FAIL**

# Staff review 1: api-style (step 41)

Reviewed 2026-12-26: the page, both pictures and `research/api-style/`.

Checks run: I rewrote and reran the connection test (Node 24.16, plain HTTP/2,
round-robin forwarder) and got 300/0/0 with one connection and 100/100/100 with
three, as printed. 1 + 100 + 5,000 = 5,101 is right. I did not rerun the
field-number test; the behaviour described follows from the two fields sharing a
wire type. Neither experiment script is in the research folder.

## Errors

### E1. GraphQL can be "safe to run" by this page and still leak other people's data

Scenario: an outside caller meets all three conditions. The team batches lookups,
paginates and limits depth and cost, as told. Permission is checked where the
query enters (may this caller read parcel 81?). The caller then asks for
`parcel(id: 81) { customer { parcels { scans { ... } } } }`, or reaches a
sensitive field by another path, and reads records that are not theirs. There is
no endpoint to hang the check on. The page's only mention of this is one
company's reason for leaving ("permissions on each relationship were hard to
control") under Going deeper. The second learning goal promises what you must
build before GraphQL is safe to run.

Smallest fix: one item under GraphQL costs or "How it fails": check permission
on every object and field that can be reached, in the business logic, not only at
the query's entry. Source if wanted: https://graphql.org/learn/authorization/
(enforce authorization in the business logic layer), plus the sennder post
already cited.

### E2. "Set a deadline on every call" cuts the stream you chose gRPC for

Scenario: self-check 2. The dispatch service opens a position stream and, as told
in "A service" and in "How it fails", sets a deadline on it, say 5 seconds. A
deadline covers the whole call, so the stream ends with DEADLINE_EXCEEDED after
5 seconds, however healthy it is. The self-check's "a deadline or another way"
contradicts "every call".

Smallest fix: "set a deadline on every call that is meant to finish. A stream
meant to stay open needs another way to notice it is dead (keepalive), and a
caller that reconnects." Change self-check 2 to match ("keepalive or a
heartbeat", not "a deadline").

### E3. The one-server problem is presented as gRPC's, and it is not

Scenario: a reader chooses HTTP and JSON partly to avoid "gRPC also makes you do
two things: spread requests, not only connections". Their service clients reuse
connections (HTTP/2, or keep-alive HTTP/1.1) behind a connection-level balancer.
New servers sit idle, and the page told them this belongs to the other option.
The page's own experiment used plain HTTP/2 and no gRPC, and the load balancing
page already states this as an HTTP/2 matter. So the two options are not costed
on the same basis.

Smallest fix: one sentence in the failure section: "This is not special to gRPC:
any client that reuses connections, including HTTP and JSON over HTTP/2 or with
keep-alive, can do it. gRPC makes it the normal case."

## Gaps

- **Streams break.** Deploys, crashes and the connection-age limit in the
  previous section (which self-check 3 recommends) all end open streams. The
  caller must reconnect and cope with what it missed. "A stream cannot be moved"
  does not say this.
- **Deadline as a reason for gRPC.** HTTP services can pass the remaining time
  too (the timeouts page teaches propagation without requiring gRPC), and gRPC's
  propagation is on by default in Java and Go, not in C++ (same page). A C++ team
  choosing gRPC for this gets nothing until they turn it on. Say "gRPC has it
  built in, by default in some languages".
- **Partner who asks for gRPC.** Group 1 includes them, but question 2a then
  answers "HTTP and JSON" if none of the three reasons holds. Either drop "a
  partner who asks for gRPC" from the definition or say a request from them is
  itself a reason.
- **HTTP and JSON has no failure entry.** "How it fails" covers gRPC, protobuf
  and GraphQL only, which makes the default look free of failures. E3's sentence
  covers most of this.

## Notes

- Question 1 ("generates code from your file") is partly circular: a caller does
  so because you chose gRPC. "Can you make this caller use your interface file,
  and ship when you change it?" is what the group definition means.
- "Your mobile apps" are in "everyone else" although they can generate code and
  ship with it. "Evolving a contract" gives the reason (old installs); one clause
  at the definition would help.
- The third GraphQL condition includes batching in the text; the short answer,
  picture and picture description name only the cost limit.
- Field numbers: "the bytes carry field numbers, not names" is about the binary
  form. In protobuf's JSON form, names matter and a rename breaks callers.
- Many GraphQL servers answer 200 even when there is no data at all (the older
  `application/json` media type). The defence given still covers it.
- Put the two experiment scripts, or their outline and output, in the research
  folder.

The summary, short answer, table of sources, picture and self-checks 1 and 3 agree
with each other apart from the points above.
