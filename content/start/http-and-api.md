---
title: "HTTP and APIs"
slug: http-and-api
type: start
stage: one-computer
summary: "The client sends an HTTP request and gets a response with a status code. The list of requests your server accepts is its API."
minutes: 3
status: published
fact_check: pass          # round 3, 2026-12-27, reviews/http-and-api/fact-check-3.md
comprehension: pass       # round 3, 2026-12-27, reviews/http-and-api/comprehension-3.md
last_reviewed: 2026-12-27
---

# HTTP and APIs

**HTTP** (Hypertext Transfer Protocol) is the set of rules for how a client asks and a server answers. One ask is a **request**. One answer is a **response**.

![A client sends a POST request to create an order; the server does the work and sends back a 201 Created response.](../assets/start/picture-3.svg)

## One order, step by step

1. The client sends an HTTP request.
2. It arrives at the server, which does the work.
3. The server sends an HTTP response.
4. The client reads it and updates the screen.

## The request

A customer orders one cake. Simplified, the client sends this:

```
POST /orders HTTP/1.1
Host: www.yourbakery.example
Content-Type: application/json

{ "item": "chocolate cake", "qty": 1 }
```

- **Method** (`POST`): the kind of action. `GET` reads something. `POST` sends data for the server to act on, such as a new order. `DELETE` removes something.
- **Path** (`/orders`): which thing on the server.
- **Headers** (`Host`, `Content-Type`): extra facts, one per line. These give the site's name and the format of the data.
- **Body**: the data being sent, here in **JSON**, a plain text format for data.

`HTTP/1.1` is the version of HTTP in use.

## The response

```
HTTP/1.1 201 Created
Content-Type: application/json

{ "id": 42, "status": "received" }
```

The number is the **status code**: how it went.

| Code | Name | Meaning |
|---|---|---|
| 200 | OK | It worked |
| 201 | Created | It worked, and something new now exists |
| 400 | Bad Request | The server cannot accept what was sent |
| 404 | Not Found | Nothing is at that path |
| 500 | Internal Server Error | Something broke on the server |

A code starting with 4 means the problem is in the request. A code starting with 5 means the server failed.

## The API

An **API** (Application Programming Interface) is the list of requests a program accepts and what it answers. Each method and path pair is usually called an **endpoint**. The bakery's API might be:

| Endpoint | What it does |
|---|---|
| `GET /menu` | Returns the cakes and prices |
| `POST /orders` | Creates an order |
| `GET /orders/42` | Returns order 42 |

A web app and a mobile app can use the same API.

## HTTPS

**HTTPS** is HTTP sent over an encrypted connection: others on the network cannot read the messages. If someone changes one on the way, it is noticed.

## When no response comes

Sometimes nothing comes back. The order may have been saved and the reply lost, or it may never have arrived. The client cannot tell. Sending it again could create two orders, unless the server is built to spot the repeat.

## The limit

HTTP only describes the messages. A program on the server has to receive them, check them and act. Page 4 opens up that program.

## Try it on your app

1. Open your app in Chrome or Edge on your laptop. Right-click the page, choose **Inspect**, and pick the **Network** tab.
2. Place a test order. New lines appear. Click each and read **Request method** under **Headers** until you find `POST`. The status code is beside it. None? Ask your AI how your app sends orders.

## Go deeper

[Book 1, step 11: What can go wrong between two machines?](../blocks/unreliable-networks.md) is about lost replies and safe repeats.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) | partial read | Request and response, the parts of each message |
| [MDN: HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) | partial read | GET, POST, DELETE, and which are safe to repeat |
| [MDN: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) | partial read | The status codes in the table |
| [MDN: API](https://developer.mozilla.org/en-US/docs/Glossary/API) | partial read | What an API is |
| [RFC 9110: HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110) | partial read | What HTTPS protects |
| [MDN: Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON) | partial read | JSON as a text format |
