---
title: "The database"
slug: database
type: start
stage: one-computer
summary: "A database is the program that keeps your data on disk and finds it again. Your code asks it with queries."
minutes: 3
status: published
fact_check: pass          # round 4, 2026-12-27, reviews/database/fact-check-4.md
comprehension: pass       # round 3, 2026-12-27, reviews/database/comprehension-3.md
last_reviewed: 2026-12-27
---

# The database

A **database** is a program that keeps data safe on disk and finds it again. Your code never opens the database's files itself. It sends the database a **query**, a request to read or change data.

![Your code sends a query, the database finds one row in the orders table and returns it; the table is kept on disk.](../assets/start/picture-5.svg)

## Memory and disk

**Memory** is fast working space that is emptied when a program stops. **Disk** keeps data without power. A list of orders in memory disappears on restart.

A plain file on disk survives, but two orders saved at the same moment can overwrite each other, and a crash can leave the file half written. A database is built to handle both.

## Tables

A **relational database** keeps data in **tables**. Each **row** is one thing; each **column** is one fact about it. The bakery has an `orders` table:

| id | item | qty |
|---|---|---|
| 41 | lemon cake | 2 |
| 42 | chocolate cake | 1 |

The `id` column is the **primary key**: a value that is different in every row, so one order can be named exactly.

## SQL

**SQL** is the language for querying relational databases.

```
INSERT INTO orders (item, qty)
VALUES ('chocolate cake', 1);

SELECT * FROM orders WHERE id = 42;
```

The first adds a row, and the database, set up to number orders, gives it an `id`. The second reads one row; `*` means all columns.

## One read, step by step

Steps 1 to 3 match the picture.

1. A request `GET /orders/42` reaches your code, which sends the `SELECT` query.
2. The database uses an **index**, a lookup structure like a book's index, to find row 42 without reading every row.
3. It returns the row.
4. Your code turns it into JSON (a plain text format for data) and sends the response.

## Which database

**PostgreSQL** and **MySQL** run as their own programs. **SQLite** keeps the whole database in one file and runs inside your app's program. All three are relational.

**Non-relational** (often called NoSQL) databases arrange data differently, for example as JSON-like records, or as simple pairs of name and value. Start with a relational one unless you have a clear reason not to.

## The limit

The server and database are built, but if they run on your laptop, customers cannot rely on them. A laptop sleeps, and it usually has no public address. Page 6 moves them to a server that stays on.

## Try it on your app

Ask your AI: "Which database does my app use, and where does it store its file or data? Show me the orders table."

## Go deeper

[Book 1, step 12: How does a database store and find data?](../blocks/how-databases-work.md) explains indexes and how data survives a crash.

## Sources

| Source | Access | Used for |
|---|---|---|
| [PostgreSQL tutorial: Concepts](https://www.postgresql.org/docs/current/tutorial-concepts.html) | partial read | Relational databases, tables, rows, columns |
| [PostgreSQL tutorial: Populating a table](https://www.postgresql.org/docs/current/tutorial-populate.html) | partial read | INSERT |
| [PostgreSQL tutorial: Querying a table](https://www.postgresql.org/docs/current/tutorial-select.html) | partial read | SELECT, and `*` for all columns |
| [SQLite: Appropriate uses for SQLite](https://www.sqlite.org/whentouse.html) | partial read | One file, inside the application |
| [Zero to Prod: Why databases exist](https://jawwadzafar.github.io/zero-to-prod/learn/data/why-databases) | partial read | Memory and files, simultaneous writes, half-written files, indexes |
| [SQLite: About](https://www.sqlite.org/about.html) | partial read | SQLite runs inside the application's program |
