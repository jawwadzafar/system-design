**Verdict: PASS**

# Comprehension review, round 1: event-driven (step 61)

My restatement matches the short answer, my self-check answers match in substance, and nothing from the top through "How it fails" stopped me. Several passages are dense enough to lose a phone reader.

## Short answer restated

Do not build everything on events: if a multi-step flow can be refused or need undoing, let one coordinator send commands, and if you need the answer now or your job depends on one service acting, call it or queue a command. Otherwise publish a fact from an outbox, keep it small until asking back hurts, and make events the stored record only where history matters.

## Confusions

| Section | Exact words | What I did not understand | Severity |
|---|---|---|---|
| Short answer | "Any yes rules out an event." | It seemed to forbid events anywhere in such a flow. Only self-check 2 shows the coordinator may publish one afterwards. | slowing |
| Short answer | "has the sender's job failed if one service does not act?" | "Sender's job" is unclear until the "nobody were listening" test much further down. | slowing |
| Then: request or fact | "Invoicing must happen too, so somebody must own that promise. Here invoicing does" | The hardest point for me. Invoicing must happen, which sounds like a yes to question 2, and "invoicing, charge parcel 81" was the example command. Yet it gets an event. I re-read to see that the tracker's job is only recording, and I am still unsure how to decide whose job something is. | slowing |
| First: flow of changes | The parcel example against question 1 | E-mail, invoice and report are several changes. The page does not walk them through question 1 to say none can refuse or be undone. | minor |
| First: flow of changes | "With only a broker ... A central mediator" | I guessed that "mediator" is the coordinator. Three sources' wording sits in one long paragraph. | slowing |
| How much goes in the event | "A request back to the sender" against "Few consumers need details" | Followed. The "Two traps" then say a consumer acting on every change needs the facts inside the event. The table does not list this as a reason to choose state transfer. | slowing |
| How much goes in the event | "store the version that came with the data, and if it is lower than the event's, retry later" | "Store ... and if lower, retry" reads as storing stale data first. | slowing |
| Also | "a business transaction needs strong consistency across services" | "Strong consistency" is not explained. | minor |
| What it costs | "lists this eventual consistency" | Bolded as if taught, but I only inferred that it means others catch up later. | minor |
| What it costs | Twilio Segment paragraph | The story is mostly about splitting services, as the last sentence admits. I was unsure what to take from it about events. "Fault isolation" is unexplained. | slowing |
| A consumer's copy drifts | "apply only a higher number, in the same write; if events carry changes, only the next one" | Very compressed. "Same write" as what? "Events carry changes" as opposed to what? | slowing |
| A change to the event | "while any event that has only it can still arrive or be replayed" | Two readings to parse. | slowing |
| Nobody can follow | "correlation ID ... Carry one trace ID" | It does not say whether these are the same thing. | minor |
| A replay acts twice | From "Our advice" to the end of the section | Eight instructions in one block. "Handled messages/IDs", "rewind", "the view", "place" and "takes over the old one's name" arrive with no mechanism. I could act on "keep senders apart, do not rewind them". I guessed the rest. | slowing |
| Check yourself 3 | "or it listens to events the report publishes. Those carry new IDs" | Nothing above says a report consumer publishes events, or why new IDs get past the record. | slowing |
| Going deeper | "Rücker found compacting the log hard" | "Compacting" is unexplained. | minor |

## Terms used before or without explanation

- mediator
- subscribes
- coupling, "loosely tied", decoupled (discussed only in Going deeper)
- replica (I have used one; the page does not teach it)
- concurrency, asynchronous
- strong consistency
- eventual consistency (bolded, not defined)
- variable latency
- fault isolation
- correlation ID
- log, replay, rewind ("Before you read" states only broker)
- record of handled messages, handled IDs (not in "Before you read")
- view (explained as "projection" above, but the two words are not tied together again in the replay section)
- compacting (Going deeper)

## Self-check answers

1. Mine: when no multi-step flow can refuse or need undoing, I need no answer now, and my job is done even if nobody listens. **Matched.**
2. Mine: no, use a coordinator that sends commands and records each step. **Matched.** The extra "booking confirmed" event was new to me.
3. Mine: the replay reached the consumer that sends e-mail, which should be separate from the view and not rewound. **Matched in the main point.** I did not get the case of e-mails triggered by events the report itself publishes.

## Pictures

- **Three meanings:** one parcel under each of the three styles. Readable at phone width in light and dark. In panel 2 the blue box is evidently the event, but it is not labelled as one and the tracker disappears, so I checked twice. In panel 3, "worked out from the events" floats below both boxes.
- **Decision flow:** two questions, then three outcomes. Clear and readable in light and dark, and the most useful thing on the page. It splits across screens on the phone, but remains followable.
- The table is readable, if narrow.

## Where I would have stopped

After "What it costs". By then I had the decision, the event sizes and the costs, which is complete enough to act on and, as far as I can tell, consistent. I would have missed the replay and schema-change dangers, which are the ones that would hurt me.

## Layers

I followed everything through "How it fails", slowly in the replay section. "Going deeper" was followable; only log compaction lost me.

## The three changes that would help most

1. At the invoicing example, say plainly whose job is what and why "invoicing must happen" is not a yes to question 2.
2. Break up the replay section: separate the few rules, and say what a handled-ID record and a consumer's "place" are.
3. Say in the short answer or decision section that a coordinated flow can still publish an event once it finishes, so "Any yes rules out an event" is not read as "no events here".
