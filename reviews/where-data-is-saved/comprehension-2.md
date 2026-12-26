PASS

## Flagged (none of these would stop me)

- "New in the picture: "saved orders" has become a database that writes to the disk." The box on the earlier picture was called "Saved data", not "saved orders". I had to work out that they are the same box.
- "Others, such as **PostgreSQL**, run as a separate program, sometimes on a separate computer." The page first says a database is a program. "Others run as a separate program" suggests SQLite is not one, and I do not see the difference.
- "...works well for most websites with low or medium traffic." "Traffic" is not explained. I guessed it means how many visitors. I also do not know whether my bakery app counts as a website.
- "Can you see that order in your normal window, signed in as the owner?" The step does not say what it means if I cannot. From the section above I guessed the order stayed in the private window's browser.

## The one idea

Orders kept only in memory vanish on restart. A real database writes them to disk and copes with several people ordering at once.

## Opening problem

Answered. The orders were probably only in the server program's memory, which is emptied when it stops.
