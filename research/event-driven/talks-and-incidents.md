# Event-driven (step 61): talks and incidents

Researched 2026-12-26. Nothing was watched. Text fetched with curl after a
robots check (default client name).

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | Bernd Rücker (Camunda; employer from memory), *Opportunities and Pitfalls of Event-driven Utopia*, a QCon talk, InfoQ, 50:36, https://www.infoq.com/presentations/event-driven-benefits-pitfalls/ | partial read | Raw page transcript; the event sourcing, commands, choreography and summary passages |
| I1 | Alexandra Noonan (author from memory), *Goodbye Microservices*, Twilio Segment, https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices (segment.com address redirects there) | partial read | Raw text; architecture, head-of-line blocking, trade-offs. Robots signal allows AI input |
| X1 | Fowler, keynote *The Many Meanings of Event-Driven Architecture*, GOTO 2017, https://www.youtube.com/watch?v=STKCRSUsyP0 | could not access | Page returned no text; title from memory. E1 in the written notes says a keynote exists |
| X2 | Wix engineering, event-driven pitfalls | could not access | HTTP 404 at the address tried |

## What each source teaches

T1 [verified: transcript passages]
- Separate events inside one service (event sourcing) from events between
  services. Advises event sourcing only where really needed; it is hard and
  experience is thin.
- Replaying history takes time, so state is persisted too; compacting an event
  log is hard.
- An event states a fact; a command asks for something. Choosing between them
  decides which side depends on the other, case by case.
- "Commands in disguise" are commands dressed as events.
- A chain of services reacting to each other is hard to see and to change; an
  orchestrator sending commands gives one place to change the order.
- A customer example: an authentication service listening to every other
  service's events made a distributed monolith, fixed with a stable API.

## Real incidents

Neither is an outage report; no first-party outage report specific to the
choice was found.

- Segment (I1) [verified]: events for over one hundred destinations first went
  through one queue, so retries to one slow destination delayed all. A service
  and queue per destination isolated them, but the repositories, shared library
  versions and operations became unmanageable as destinations grew, and the
  team returned to one service, accepting weaker fault isolation. Lesson
  [derived]: each new consumer or queue is something to run; and this was a
  decision about service split more than about events as such.
- Lambda loops are a documented failure mode, not an incident (written E8).

## Numbers

- Segment: over one hundred destination types; over 50 added in the period
  described (I1, read in raw text; the post's date was not seen).

## Watch or read next (none watched)

- Beginner and senior: T1, 50 minutes, the best single account of the traps.
- Senior: I1, about 15 minutes, operating many queues and services.
- Beginner: X1, not opened; recommend only via Fowler's article, or omit.

## Open items for the fact checker

- Rücker works for a workflow engine vendor (from memory): confirm and
  disclose if the page leans on the orchestration argument.
- Confirm I1's author and date before naming them.
