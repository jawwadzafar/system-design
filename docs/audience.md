# Audience

## The primary reader

The owner of this project, and engineers like them: an experienced engineer
who has built and run many projects and systems, and now wants to learn system
design properly, from the foundation to the very end. This repository is meant
to be their single source of guidance, so it teaches the foundations itself
and does not send the reader elsewhere for them.

We assume the reader:

- programs for a living and reads code and pseudocode easily;
- knows clients, servers, requests, HTTP, a relational database, deploys;
- has used caches, queues and replicas without having studied how they work
  or when to choose them.

We do not assume: replication, consistency models, consensus, any specific
product, any acronym, or any term of art, until the path has taught it.

## One path, read in order

The pages form one ordered path ([topic-map.md](topic-map.md)). A page may
rely on every earlier page and on nothing later. This replaces the earlier
idea that every page must stand alone for a beginner.

The reader wants depth, not reassurance: the mechanism, why it behaves that
way, what it costs, how it fails, and what experienced people still argue
about. They do not want filler, or to be told a thing is complicated.

## How one page serves a reader with five minutes or thirty

| Layer | Where | Time |
|---|---|---|
| The first section | First screen | 30 seconds. Enough to act on |
| The page | To "How it fails" or "Where it goes wrong" | About 8 minutes |
| Going deeper | Lower sections | About 3 minutes |
| Read or watch next | End | The reader's choice: the original sources |

A reader who stops at the end of any layer has learned something true and
complete at that level.

## Reading conditions we design for

- A phone held in one hand, 360 to 430 CSS pixels wide, often in poor light.
- Interrupted reading: every section must make sense after a break.
- No terminal, no second window. Pages need no lab to make their point.
- Sometimes offline or on a weak connection.

## Who it is not for

- Someone who has never written a program. Start with Zero to Prod.
- Someone who wants a product comparison (which queue to buy this year).
- Someone who wants interview answers to memorise.

## The comprehension reviewer stands in for this reader

The comprehension reviewer in [workflow.md](workflow.md) plays this reader and
is given only the page. If it cannot restate the first section and answer the
self-check, or meets a step it could not follow, the page fails.
