# Audience

## The primary reader

A capable engineer with little time. They ship software for a living, or are
about to. They can read code, have used a database and an HTTP API, and have
heard most of the vocabulary (cache, queue, replica, shard) without having had
to choose between the options under pressure.

They have twenty minutes on a train, a phone in one hand, and no patience for
filler. They want the conclusion, the reasoning that lets them defend it, and a
pointer to the one source worth a full evening.

## The floor: the reader with only the basics

Every page must also work for someone who knows only the basics. Concretely,
we assume the reader knows:

- what a client, a server and a request are;
- that a database stores data and can be queried;
- that programs run on machines that have limited memory, CPU and disk;
- how to read a short piece of pseudocode.

We do not assume they know: replication, consistency models, any specific
product, any acronym, or anything about operating systems at scale.

Anything above the floor is either explained in a sentence where it first
appears, or linked to the Zero to Prod chapter that teaches it. A page lists at
most three such links under "Before you read".

## The ceiling: the senior reader

A staff engineer should not feel talked down to and should leave with
something: a failure mode they had not named, a number, a sharper way to state
a trade-off, or a source they had missed. The lower half of each page
("Going deeper") is written for them.

## How one page serves all three

| Layer | Where | Time | Who it is for |
|---|---|---|---|
| The short answer | First screen | 30 seconds | Everyone. Enough to act on. |
| The page | Plain-words explanation through "How it fails" | About 8 minutes | Reader with basics and up |
| Going deeper | Lower sections | About 3 minutes | Mid-level and senior |
| Read or watch next | End | Their choice | Whoever wants the original |

The rule: a reader who stops at the end of any layer has learned something
true and complete at that level. No layer depends on a lower one.

## Reading conditions we design for

- A phone held in one hand, 360 to 430 CSS pixels wide, often in poor light.
- Interrupted reading: every section must make sense after a break.
- No terminal, no second window. Pages need no lab to make their point.
- Sometimes offline or on a weak connection.

## Who it is not for

- Someone who has never written a program. Start with Zero to Prod.
- Someone who wants a product comparison (which queue to buy this year).
- Someone who wants interview answers to memorise.

## The comprehension reviewer stands in for the floor reader

The beginner-comprehension reviewer in [workflow.md](workflow.md) is given this
floor and nothing else: only the page, no research notes. If that reviewer
cannot restate the short answer and answer the self-check, the page fails.
