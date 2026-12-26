---
title: "How do the phone and your app talk?"
slug: ask-and-reply
type: start
stage: one-computer
summary: "Everything between the screen and the back end is one message out and one message back. Reading the reply tells you what went wrong."
minutes: 4
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/ask-and-reply/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/ask-and-reply/comprehension-3.md
last_reviewed: 2026-12-26
---

# How do the phone and your app talk?

A customer taps "Order". The little circle spins, then nothing. Did you get the order? Should they tap again?

To answer, you need to see what the phone and your app say to each other.

## It is always ask, then answer

The phone sends a message that asks for something. The computer sends a message back. That is one round.

- The ask is called a **request**.
- The answer is called a **response**, or reply.

![The phone sends an ask down to the computer and the computer sends a reply back up.](../assets/start/picture-3.svg)

*New in the picture: the ask going down and the reply coming back.*

The phone starts each round. In the ordinary way of doing this, your computer waits to be asked and does not speak first.

Opening your shop takes several rounds. One ask fetches the page. Another fetches the menu. Each photo is often one more.

## What is inside the messages

A request says what the phone wants done. In plain words:

- "**Get** me the menu."
- "**Save** this new order: one chocolate cake, Saturday, this phone number."

A reply carries a short number that says how it went, and often some data, such as the menu itself. The number is called a **status code**. These are the ones you will meet most:

| Code | It means | In your shop |
|---|---|---|
| 200 | It worked | Here is the menu |
| 404 | That thing is not here | A link to a cake you removed |
| 500 | Something broke on the computer | The rules crashed on an order |

A useful shortcut: codes that start with 4 usually mean something was wrong with the ask. Codes that start with 5 mean something went wrong on the computer's side.

These messages follow an agreed set of rules called **HTTP** (Hypertext Transfer Protocol). When an address starts with `https`, the messages are scrambled on the way, so people in between cannot read or change them.

## Each round starts from zero

By itself, HTTP does not remember the last round. Your app has to be told, in each request, who is asking. That is why apps hand your browser a small pass after you sign in, which it shows with every later request.

## The reply that never comes

Sometimes there is no status code at all. The circle spins. This is the awkward case, because several things could be true:

- The request never arrived. No order was saved.
- It arrived, but something broke before the order was saved.
- The computer is still working on it.
- The order was saved, but the reply got lost on the way back.

From the phone, these look the same. So wait a minute, then look in your order list before anyone taps again. If the customer taps "Order" again, you may get two cakes.

So a good app does two things. It tells the customer clearly what happened, or that it does not know yet. And it is built so that the same order sent twice is saved only once. Ask your AI for exactly that.

## Try it on your app

1. Open your app in a browser on your laptop. A **browser** is the program you use to open web pages. Open its developer tools (often the F12 key, or right-click and "Inspect"), then the **Network** tab.
2. Place a test order. New lines appear: each one is usually a request. Click the newest one and look for "status". It should be a number such as 200.
3. If no new line appears, your app may be saving orders without sending them anywhere. Ask your AI about that.
4. Ask your AI: "What does my app show when a request fails or gets no reply? And if the same order is sent twice, is it saved twice?"

## Go deeper

[Book 1, step 11: What can go wrong between two machines?](../blocks/unreliable-networks.md) is all about the reply that never comes.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | partial read | Request and response, the browser starting each round, several requests per page |
| [MDN: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) | partial read | What 200, 404, 500 and the 4 and 5 groups mean |
| [Zero to Prod: HTTP from zero](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/http-from-zero) | partial read | HTTPS, HTTP remembering nothing between requests, sign-in passes |
