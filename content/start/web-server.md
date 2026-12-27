---
title: "The web server"
slug: web-server
type: start
stage: one-computer
summary: "The web server receives each request and hands it to your code, which checks it, does the work and answers."
minutes: 3
status: published
fact_check: pass          # round 3, 2026-12-27, reviews/web-server/fact-check-3.md
comprehension: pass       # round 3, 2026-12-27, reviews/web-server/comprehension-3.md
last_reviewed: 2026-12-27
---

# The web server

A **web server** is a program that stays running, listens on a port (a number that picks one program on a computer) and answers **HTTP requests**, the messages clients send to ask for things. The computer it runs on is often called a web server too.

![A request reaches the web server, which passes it to your code; the code picks a route and saves to the database.](../assets/start/picture-4.svg)

## Web server and your code

Your **application code** is the part written for your app: the bakery's menu, prices and orders. In many small apps one program is both web server and application code. A **framework**, ready-made code you build on, often provides the web server part.

## One order inside the server

1. The request `POST /orders` (create an order) arrives on port 443, the usual port for HTTPS, the encrypted form of HTTP.
2. The web server passes it to your code. A **route** matches the method and path to the piece of code that handles them.
3. That code **validates** the input (checks that the item exists and the quantity makes sense), looks up the price, and saves the order in the **database**, the program that keeps the data.
4. The server returns the response `201 Created`: it worked, and a new order exists.

## Trust the server, not the client

Anyone can change what their own client sends. If a request carries `"price": 1`, the server must ignore it and use its own price. The server must also check who is asking before it shows someone an order.

## Static and dynamic content

A web server sends two kinds of content.

- **Static**: a file sent as it is, such as a logo or a file that sets colours and layout.
- **Dynamic**: built for each request, such as your list of orders.

## When it stops

A running program is called a **process**. If the process stops, or the computer sleeps, nothing answers. All clients depend on it.

## Hosted services

In some apps you write no server code. Another company runs a server that takes requests from your client and reads and writes your database. The checks then live in that company's settings, as rules about who may read or change which rows. A check made only in the client is not enough.

## The limit

Anything the code only holds in **memory** (the computer's short-term working space) is lost when the process restarts. Orders need somewhere lasting. Page 5 is the database.

## Try it on your app

Ask your AI: "List my app's routes. For each one, what does the server check before acting, including who is asking?"

## Go deeper

[Book 1, step 10: What can one machine do?](../blocks/one-machine.md) looks at how much one server can handle.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: What is a web server?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_web_server) | partial read | Both meanings of web server, static and dynamic |
| [MDN: Server-side programming, introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction) | partial read | What server code does with a request, routes |
| [MDN: Server-side frameworks](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Web_frameworks) | partial read | Frameworks, routing, checking input |
| [Zero to Prod: What a server is](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/what-a-server-is) | partial read | A long-running program; rules checked on the server |
| [MDN: What is a URL?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL) | partial read | Port 443 for HTTPS |
| [MDN: 201 Created](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201) | partial read | The 201 response |
| [Supabase: Data REST API](https://supabase.com/docs/guides/api) | partial read | One hosted service that gives clients an API to a database |
| [Supabase: Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security) | partial read | Rules that decide which rows a client may read or change |
