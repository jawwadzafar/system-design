PASS

## Blocking

None.

## Non-blocking

- "The checks then live in that company's settings, as rules about who may read or change which rows." "Rows" has not been explained yet (tables come on the next page).
- "A **web server** is a program that stays running, listens on a port (a number that picks one program on a computer) and answers **HTTP requests**..." "Listens" is not explained; I guessed "waits for messages".

## In my own words

The web server is a program that waits for requests and hands them to my app's code, which checks them, does the work and answers. The server must not trust what the client sends, such as a price. Some companies run this part for you, and then the rules sit in their settings.

Limit it ends on: what is only held in memory is lost on restart, so orders need somewhere lasting.
