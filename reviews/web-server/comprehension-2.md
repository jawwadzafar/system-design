PASS

## Flagged (none blocking)

1. "Some apps have no server code of your own."
   Twisted: an app has no code "of your own". The heading "Hosted services" also uses "hosted", which has not been explained.
2. "Ask your AI where that setup checks who may see what. A check made only in the client is not enough."
   The first sentence is hard to read in one go. A step is also missing: if I have no server code, where can the check go instead of the client? This may well be how my own app is built, so I would want one line saying the other company's service has to be told the rules (if that is what is meant).

## Picture

Readable. Numbers 1 to 4 match the steps.

## What the page is about

The web server is a program that stays running and receives requests. My code matches each one to a route, checks it, saves to the database and answers. The server must not trust prices or anything else sent by the client. It can send ready-made files or build an answer each time.

## Limit it ends on

Whatever is held only in memory is lost when the program restarts, so orders need somewhere lasting.
