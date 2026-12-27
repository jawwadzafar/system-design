---
title: "The single server setup"
slug: single-server
type: start
stage: one-computer
summary: "One computer runs the web server, your code and the database. Follow one request through it, step by step."
minutes: 3
status: published
fact_check: pass          # round 3, 2026-12-27, reviews/single-server/fact-check-3.md
comprehension: pass       # round 3, 2026-12-27, reviews/single-server/comprehension-3.md
last_reviewed: 2026-12-27
---

# The single server setup

In the simplest setup, everything your app needs runs on one computer. That computer is called a **server**, because it serves requests: it receives them and answers them. Some of the programs on it are called servers too.

![A client asks DNS for an address, then sends a request to one server that runs a web server, your code and a database, and gets a response back.](../assets/start/picture-1.svg)

## One request, step by step

The example is a small bakery's order app at `www.yourbakery.example` (names ending in `.example` are reserved for examples). A customer opens it.

1. The **client** (the browser or phone app the customer uses) asks **DNS** where `www.yourbakery.example` is. DNS, the Domain Name System, is the internet's lookup service for names.
2. DNS answers with an **IP address**, the number of a computer on a network (computers connected so they can send each other messages). For example, `203.0.113.10`.
3. The client sends an **HTTP request** to that address. HTTP is the set of rules that web apps use to ask and answer.
4. The **web server**, the program on the server that receives each request, passes it to your code.
5. Your code reads from or writes to the **database**, the program that keeps your app's data.
6. The server sends back an **HTTP response**: the answer, such as a page or some data.

## The client

Two common kinds of client talk to the same server.

- **Web app.** It runs in the browser. The server sends it HTML (what is on the page), CSS (how it looks) and JavaScript (code that runs in the browser).
- **Mobile app.** It is installed on the phone. It usually asks the server for data, not for whole pages.

That data often travels as **JSON**, a plain text format for data:

```
{ "item": "chocolate cake", "price": 20 }
```

## The server

The web server, your code and the database share one machine. That is cheap and easy to understand, and it can be enough for a small app.

## The limit

Nothing works until the client finds the server. A number such as `203.0.113.10` is hard to remember, and it can change. So people use a name, and something has to keep the name pointing at the right number. Page 2 shows how.

## Try it on your app

Ask your AI: "Draw my app's setup: the clients, the server and the database. Which of them run on my laptop, and which run somewhere else?"

## Go deeper

[Book 1, step 8: How do you draw a system?](../foundations/draw-a-system.md) teaches how engineers draw setups like this.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works) | partial read | Client, server, DNS, IP address, request and response, HTML, CSS and JavaScript |
| [MDN: What is a web server?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_web_server) | partial read | The web server receiving HTTP requests |
| [MDN: Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON) | partial read | JSON as a text format for data |
| [MDN: What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name) | partial read | Names staying the same while addresses change |
| [RFC 2606: Reserved names](https://www.rfc-editor.org/rfc/rfc2606) | partial read | `.example` is reserved |
