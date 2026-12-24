# Vision

## What Loadbearing is

A handbook of system design judgment. Each page answers one design decision
(should you add a cache, when do you split a database, how should a call fail)
in about ten minutes, on a phone, with the reasoning that the best books and
talks give and none of the padding.

The name is the idea. In a building, a few walls carry the load and the rest
can be moved. In a system, a few decisions carry the load: the data model, the
consistency you promise, how parts talk, what happens when one fails. Loadbearing
is about those decisions, and about telling them apart from the ones that are
cheap to change later.

**Tagline:** The decisions that hold a system up.

## The problem it solves

The knowledge exists. It sits in a few thousand pages of books, a few hundred
hours of conference talks, and papers written for other researchers. A capable
engineer with a job and a family cannot get through it, and interview-prep
material that claims to compress it mostly teaches box-drawing, not judgment.

Loadbearing does the reading and watching, checks it, and hands over what a
senior engineer would tell you in ten minutes at a whiteboard: the answer, when
the answer changes, what it costs, the numbers that matter, how it goes wrong,
and the one or two sources worth your own time.

## What makes it different

1. **One decision per page.** Not a topic, not a technology. A question an
   engineer has to answer, with a verdict.
2. **The answer comes first.** The first screen gives the short answer. Everything
   below it is there for the reader who wants to know why.
3. **Layered depth.** The top of a page needs only basics. The bottom is for
   seniors. Stopping early still leaves you with something true.
4. **Failure is part of every page.** How a choice breaks in production matters
   as much as how it works, so each page has a "How it fails" section, with real
   public incidents where they exist.
5. **Honest sourcing.** Every page lists its sources and what was really read or
   watched. Numbers carry a source or are marked as arithmetic. Nothing is
   invented.
6. **Checked twice.** A fact checker verifies claims against sources. A separate
   reviewer, who sees only the page, checks that a reader with basic knowledge
   can follow it. A page ships when both pass.
7. **Built for a phone.** Reading happens on the go. Pages, diagrams and tables
   are designed for a narrow screen first.

## What it is not

- Not a summary of any book. Ideas are synthesised across sources, in our own
  words, and credited.
- Not interview coaching. Design drills exist, but to practise judgment.
- Not a beginner course. [Zero to Prod](https://jawwadzafar.github.io/zero-to-prod/)
  teaches the basics by building a real system; Loadbearing links to it and
  starts where it leaves off.
- Not a catalogue of technologies. Products appear as examples of a choice.

## Relationship to Zero to Prod

| | Zero to Prod | Loadbearing |
|---|---|---|
| Reader | Starting from basic tech literacy | Working engineer, short on time |
| Unit | A chapter that teaches a topic, with a lab | A page that settles a decision |
| Method | Build one real system step by step | Compare options and their failure modes |
| Time | Hours per chapter, at a laptop | Ten minutes per page, on a phone |

A Loadbearing page links to the Zero to Prod chapter that teaches the mechanics,
and does not re-teach them.

## How we will know it works

- A reader can state the short answer and the condition that changes it after
  one read.
- A reader with only basic knowledge passes the page's self-check questions.
- A senior engineer finds at least one thing on the page worth keeping.
- Every factual claim on a published page can be traced to a source in its ledger.

## Principles for growth

The handbook grows one reviewed page at a time. A small number of pages that
are right is worth more than broad coverage that is not. The topic map in
[topic-map.md](topic-map.md) sets the order.
