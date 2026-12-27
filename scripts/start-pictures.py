#!/usr/bin/env python3
"""Draw Book 0's pictures: the one-server setup, then a close-up of each part.

    python3 scripts/start-pictures.py

Writes content/assets/start/picture-<n>.svg. Edit this script, not the SVGs.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "content/assets/start"

STYLE = """<style>
 text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;fill:#1B1F23}
 .box{fill:#F1EDE5;stroke:#5B6268;stroke-width:1.5}
 .frame{fill:none;stroke:#1B1F23;stroke-width:2}
 .new{stroke:#1F6FB2;stroke-width:3}
 .line{stroke:#5B6268;stroke-width:2;fill:none}
 .nline{stroke:#1F6FB2;stroke-width:2.5;fill:none}
 .head{fill:#5B6268} .nhead{fill:#1F6FB2}
 .t{font-size:15px;font-weight:700} .s{font-size:13px;fill:#5B6268}
 .c{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px;white-space:pre}
 .dot{fill:#1F6FB2} .num{fill:#FFFFFF;font-size:13px;font-weight:700}
 @media (prefers-color-scheme: dark){
  text{fill:#ECE9E3} .s{fill:#A3A8AD}
  .box{fill:#1C2024;stroke:#A3A8AD} .frame{stroke:#ECE9E3}
  .new{stroke:#5AA5E6} .line{stroke:#A3A8AD} .nline{stroke:#5AA5E6}
  .head{fill:#A3A8AD} .nhead{fill:#5AA5E6}
  .dot{fill:#5AA5E6} .num{fill:#0F1214}
 }
</style>"""


def rect(x, y, w, h, cls="box", new=False):
    return f'<rect class="{cls}{" new" if new else ""}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'


def text(x, y, s, cls="t", anchor="middle"):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{escape(s)}</text>'


def box(x, y, w, title, sub="", new=False, h=54):
    c = x + w / 2
    out = rect(x, y, w, h, new=new)
    if not sub:
        return out + text(c, y + h / 2 + 5, title)
    return out + text(c, y + 23, title) + text(c, y + 42, sub, "s")


def arrow(x1, y1, x2, y2):
    """A straight arrow, vertical or horizontal."""
    if x1 == x2:
        d = 1 if y2 > y1 else -1
        tip = f"{x2},{y2} {x2 - 5},{y2 - 9 * d} {x2 + 5},{y2 - 9 * d}"
        end = (x2, y2 - 8 * d)
    else:
        d = 1 if x2 > x1 else -1
        tip = f"{x2},{y2} {x2 - 9 * d},{y2 - 5} {x2 - 9 * d},{y2 + 5}"
        end = (x2 - 8 * d, y2)
    return (f'<line class="line" x1="{x1}" y1="{y1}" x2="{end[0]}" y2="{end[1]}"/>'
            f'<polygon class="head" points="{tip}"/>')


def step(x, y, n):
    """A numbered circle: the step of the request that happens here."""
    return f'<circle class="dot" cx="{x}" cy="{y}" r="11"/>' + text(x, y + 5, str(n), "num")


def down(x, y, n, label, length=54, side="start"):
    """A numbered arrow going down, with its words beside it."""
    lx = x + 20 if side == "start" else x - 20
    return (arrow(x, y, x, y + length) + step(x, y + length / 2 - 4, n)
            + text(lx, y + length / 2 + 1, label, "s", side))


def up(x, y, n, label, length=54, side="start"):
    lx = x + 20 if side == "start" else x - 20
    return (arrow(x, y + length, x, y) + step(x, y + length / 2 + 4, n)
            + text(lx, y + length / 2 + 9, label, "s", side))


def code(x, y, w, title, lines, new=False):
    """A card showing real text, such as a request or a table."""
    h = 34 + 19 * len(lines) + 6
    out = rect(x, y, w, h, new=new) + text(x + 12, y + 22, title, "t", "start")
    for i, line in enumerate(lines):
        out += text(x + 12, y + 45 + 19 * i, line, "c", "start")
    return out, h


def one_server():
    p = [box(75, 8, 210, "DNS", "turns a name into an address")]
    p += [down(105, 174, 3, "request", 62, "end"), up(255, 174, 6, "response", 62)]
    p += [arrow(105, 118, 105, 62), step(105, 90, 1), text(85, 95, "name?", "s", "end")]
    p += [arrow(255, 62, 255, 118), step(255, 90, 2), text(275, 95, "address", "s", "start")]
    p += [box(30, 120, 300, "Client", "web app or mobile app")]
    p += [rect(20, 236, 320, 232, "frame"), text(180, 260, "Server: one computer")]
    p += [box(40, 274, 280, "Web server and your code", "receives the request, does the work", new=True)]
    p += [step(40, 274, 4)]
    p += [arrow(180, 368, 180, 328), arrow(180, 368, 180, 398), step(180, 363, 5),
          text(200, 368, "read and write", "s", "start")]
    p += [box(40, 398, 280, "Database", "keeps the data")]
    return p, 476


def dns():
    p = [box(30, 8, 300, "Client", "wants www.yourbakery.example")]
    p += [down(100, 62, 1, "name?", 58), up(262, 62, 4, "address", 58)]
    p += [box(30, 120, 300, "DNS resolver", "looks names up for you", new=True)]
    p += [down(100, 174, 2, "who knows it?", 58), up(262, 174, 3, "A record", 58)]
    card, h = code(30, 232, 300, "Your domain's DNS server", [
        "www.yourbakery.example", "  A  203.0.113.10"], new=True)
    p += [card]
    y = 232 + h + 20
    p += [text(180, y, "Then the client goes straight there:", "s")]
    p += [down(180, y + 8, 5, "request", 52)]
    p += [box(30, y + 60, 300, "Your server", "203.0.113.10")]
    return p, y + 122


def http():
    p = [box(30, 8, 300, "Client", "the customer's phone")]
    p += [down(180, 62, 1, "HTTP request", 48)]
    a, ha = code(30, 110, 300, "Request", [
        "POST /orders", "{", '  "item": "chocolate cake",', '  "qty": 1', "}"], new=True)
    p += [a]
    y = 110 + ha
    p += [down(180, y, 2, "arrives", 48)]
    p += [box(30, y + 48, 300, "Server", "does the work")]
    y += 102
    p += [down(180, y, 3, "HTTP response", 48)]
    b, hb = code(30, y + 48, 300, "Response", [
        "201 Created", '{ "id": 42, "status": "received" }'], new=True)
    p += [b]
    y += 48 + hb
    p += [down(180, y, 4, "back to the client", 48)]
    p += [box(30, y + 48, 300, "Client", "shows: order received")]
    return p, y + 110


def web_server():
    p = [down(110, 8, 1, "POST /orders", 56, "end"), up(250, 8, 4, "201", 56)]
    p += [rect(20, 64, 320, 344, "frame"), text(180, 88, "Server: one computer")]
    p += [box(40, 102, 280, "Web server", "listens on port 443", new=True)]
    p += [down(180, 156, 2, "passes it on", 50)]
    card, h = code(40, 206, 280, "Your code: routes", [
        "GET  /menu    show menu", "POST /orders  new order"], new=True)
    p += [card]
    y = 206 + h
    p += [down(180, y, 3, "check, price, save", 58)]
    p += [box(40, y + 58, 280, "Database", "keeps the orders")]
    return p, y + 58 + 54 + 20


def database():
    p = [box(30, 8, 300, "Your code", "handles GET /orders/42")]
    p += [down(100, 62, 1, "query", 56), up(262, 62, 3, "one row", 56)]
    p += [rect(20, 118, 320, 200, "frame", new=True), text(180, 142, "Database")]
    card, h = code(36, 156, 288, "Table: orders", [
        "id  item            qty", "41  lemon cake       2",
        "42  chocolate cake   1"])
    p += [card, step(36, 156 + 45 + 38 - 4, 2)]
    y = 156 + h + 45
    p += [arrow(180, y + 20, 180, y - 32), arrow(180, y + 20, 180, y + 40)]
    p += [box(30, y + 40, 300, "Disk", "keeps data without power")]
    return p, y + 102


def deployment():
    p = [box(30, 8, 300, "Your laptop", "where you change the code")]
    p += [down(180, 62, 1, "push the code", 54)]
    p += [box(30, 116, 300, "Git repository", "stores the code and its history", new=True)]
    p += [down(180, 170, 2, "host fetches and builds", 54)]
    p += [rect(20, 224, 320, 260, "frame", new=True), text(180, 248, "Server at your host, always on")]
    p += [box(40, 262, 280, "Settings and secrets", "environment variables")]
    p += [step(40, 262, 3)]
    p += [box(40, 322, 280, "Web server and your code", "started by the host"), step(40, 322, 4)]
    p += [box(40, 382, 280, "Database", h=42)]
    p += [box(40, 432, 280, "Certificate for HTTPS", h=42), step(40, 432, 6)]
    p += [up(180, 484, 5, "name points here", 54)]
    p += [box(30, 538, 300, "DNS", "www.yourbakery.example")]
    return p, 600


def picture(draw, title, desc):
    p, height = draw()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" '
            f'width="360" height="{height}" role="img">\n<title>{escape(title)}</title>\n'
            f'<desc>{escape(desc)}</desc>\n{STYLE}\n' + "\n".join(p) + "\n</svg>\n")


PICTURES = [
    (one_server, "One server", "A client asks DNS for an address, sends a request to one server "
     "that runs a web server, your code and a database, and gets a response."),
    (dns, "DNS lookup", "The client asks a resolver, which asks the domain's DNS server, "
     "gets the address, and the client then sends its request to that server."),
    (http, "Request and response", "A POST request creating an order, and the 201 response."),
    (web_server, "Inside the server", "The web server passes the request to your code, "
     "which picks a route and writes to the database."),
    (database, "Inside the database", "Your code sends a query; the database finds one row "
     "in the orders table, which is kept on disk."),
    (deployment, "Deploying", "Code goes from your laptop to a Git repository to a server; "
     "DNS points the name at the server."),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (draw, title, desc) in enumerate(PICTURES, 1):
        (OUT / f"picture-{i}.svg").write_text(picture(draw, title, desc))
    print(f"wrote {len(PICTURES)} pictures to {OUT}")
