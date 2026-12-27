FAIL

## Blocking

1. Try it, step 2: "New lines appear. Click the one whose method is `POST` to see its path and status code."
   In Chrome and Edge the Network list does not show a method column unless you turn it on (the usual columns are Name, Status, Type and so on). I cannot tell which line is the `POST`. The fallback, "No such line? Ask your AI how your app sends orders", would make me think my app has no such request. The instruction needs to say what to click and where the method appears (for example, click the new line and look for "Request Method" under Headers).

## Not blocking

2. Try it, step 1: "Right-click the page, choose **Inspect**, and pick the **Network** tab."
   It does not say which browser. Safari does not offer Inspect until a setting is turned on, and in a narrow panel the Network tab can be hidden behind an arrow.
3. "**HTTPS** is HTTP sent over an encrypted connection: people in between cannot read the messages, or change them without it being noticed."
   The end is twisted ("or change them without it being noticed"), and I have to guess who "people in between" are.

## Picture

Readable. Numbers 1 to 4 match the steps.

## What the page is about

The client sends a request (a method, a path, some extra facts and sometimes data) and the server sends back a response with a number saying how it went. The list of requests the server accepts is its API. If no reply comes, sending again might make two orders.

## Limit it ends on

HTTP only describes the messages. A program on the server still has to receive them, check them and act.
