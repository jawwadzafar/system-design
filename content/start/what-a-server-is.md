---
title: "What is a server?"
slug: what-a-server-is
type: start
stage: one-computer
summary: "A server is a program that waits to be asked and then answers. The computer it runs on is also called a server."
minutes: 4
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/what-a-server-is/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/what-a-server-is/comprehension-3.md
last_reviewed: 2026-12-26
---

# What is a server?

You show a friend the shop on your phone, using your home Wi-Fi. It works. You close your laptop to make dinner. Now the phone shows an error.

The phone did not break. You closed your server.

## A program that waits

A **program** is a set of instructions a computer is running. Most programs you use do something and are closed again.

A **server** is a program that starts and then keeps waiting. When a request arrives, it does the work, sends the reply, and goes back to waiting.

Your shop's server program does this:

1. Wait.
2. A request arrives: "Save this order."
3. Check your rules.
4. Save the order.
5. Reply: "It worked."
6. Wait again.

![On your laptop, now labelled as the server, a server program waits for asks, follows your rules and reads and writes the saved orders.](../assets/start/picture-4.svg)

*New in the picture: the rules now live inside a program that waits, and the laptop is the server.*

So your "back end" from page 1 is mostly this program.

## One word, two meanings

People also call the **computer** that runs such a program a server. So "the server is down" can mean two things:

- the program stopped, or
- the whole computer is off or unreachable.

A server does not need to be a special machine. Right now your laptop is one. You may have typed a line of text your AI gave you (a **command**) into a text window, and then seen a `localhost` address. That command started a server program. The text window is often the only sign of it.

## Why closing the laptop stops the shop

A sleeping laptop runs nothing. The program cannot wait for requests, so nobody answers. Closing that text window usually stops the program too.

A shop needs a server that is awake at 3 in the morning. That is why, on page 6, you move your app to a computer that stays on.

## One server, many customers

Your server does not belong to one phone. Every customer's phone sends its requests to the same program. That is why they all see the same menu, and why you see all their orders in one place.

It also means one mistake in the program affects everyone at once.

## Where your rules belong

The screen runs on the customer's phone, where you have no control. The server runs on a computer you control.

So check anything important on the server. If only the screen checks the price, someone who knows how can send your server a request with their own price. The server should look up the price itself.

## Apps with no server of your own

Some apps built with AI tools have no server program that you wrote. The screen talks straight to a system run by another company, which stores your data. There is still a server; someone else runs it.

That can work well. But then ask where your rules are checked, because they cannot safely live only on the screen.

## Try it on your app

1. Ask your AI: "Does my app have its own server program? If so, how do I stop it and start it again? Will I lose test orders if I stop it?"
2. If your AI says you will lose nothing you need, stop it. Reload the app. Read the error, so you know it next time. Then start it again.
3. Ask your AI: "Which rules are checked on a server, and which only on the screen?"

## Go deeper

[Book 1, step 10: What can one machine do?](../blocks/one-machine.md) looks at how much work one server can take before it slows down.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Zero to Prod: What a server is](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/what-a-server-is) | partial read | A server as a long-running program that answers requests; rules checked on the server |
| [MDN: What is a web server?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_web_server) | partial read | The two meanings, computer and program; an always-on computer |
| [MDN: Server-side programming, introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction) | partial read | What server code does with a request |
