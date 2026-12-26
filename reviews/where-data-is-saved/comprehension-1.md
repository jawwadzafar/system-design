PASS

## Flagged (none stops me reading)

1. "Used properly, it lets many people write without overwriting each other." "Used properly" worries me and is not explained. I do not know how to tell whether mine is.
2. "on the device that typed it" A device does not type. I think it means the phone the customer typed on.
3. "Order from a second device or a private browser window." "Private browser window" is not explained or how to open one. A second device may not reach my app if it is at `localhost` (page 2).
4. "Stop the app completely and start it again." I have to guess this means the server program from page 4, not closing the browser.
5. "SQLite, keeps everything in a single file inside your app" The page just said "A file is a start, not the answer", so "a single file" made me stop. I have to work out that the database program is what handles the file safely. "Inside your app" is also unclear: the picture shows the database and disk as separate boxes.
6. "Show me the order I just placed, inside the database." Fine to copy, but I would not know if my AI showed me the right thing when my app has no database. The page does not say what to ask for then.
7. Picture: the arrows still only go down, although the text says the program asks the database for Saturday's orders and gets them back.

## The one idea

Orders kept only in memory, or only in a customer's browser, are not really saved. They belong in a real database that writes to disk and that you can look at.

The opening problem (orders gone after restart) was answered: they were probably only in memory.
