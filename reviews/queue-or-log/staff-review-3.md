**Verdict: FAIL**

Staff review 3 of `content/decisions/queue-or-log.md`, changed lines only.

## E7: fixed everywhere but self-check 1

The summary, short answer, section, picture text and SVG now require waits that
persist despite more workers. Self-check 1 still says "Long waits, tenfold
claim time at peak and clean-up not stuck: a queue broker", which is the old
rule. A reader who recalls it would move when more workers were the answer.

Fix: "Long waits despite more workers, tenfold claim time at peak and clean-up
not stuck: a queue broker."

With that phrase in place this review is a PASS; nothing else stands.

`transaction_timeout` scoped to application roles: good.
