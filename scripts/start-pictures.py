#!/usr/bin/env python3
"""Draw Book 0's one growing picture, one file per page of Part A.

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
 @media (prefers-color-scheme: dark){
  text{fill:#ECE9E3} .s{fill:#A3A8AD}
  .box{fill:#1C2024;stroke:#A3A8AD} .frame{stroke:#ECE9E3}
  .new{stroke:#5AA5E6} .line{stroke:#A3A8AD} .nline{stroke:#5AA5E6}
  .head{fill:#A3A8AD} .nhead{fill:#5AA5E6}
 }
</style>"""


def rect(x, y, w, h, cls="box", new=False):
    return f'<rect class="{cls}{" new" if new else ""}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'


def text(x, y, s, cls="t", anchor="middle"):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{escape(s)}</text>'


def box(x, y, w, title, sub, new=False, h=54):
    c = x + w / 2
    return rect(x, y, w, h, new=new) + text(c, y + 23, title) + text(c, y + 42, sub, "s")


def arrow(x1, y1, x2, y2, new=False):
    """A straight arrow, vertical or horizontal."""
    if x1 == x2:
        d = 1 if y2 > y1 else -1
        tip = f"{x2},{y2} {x2 - 5},{y2 - 9 * d} {x2 + 5},{y2 - 9 * d}"
        end = (x2, y2 - 8 * d)
    else:
        d = 1 if x2 > x1 else -1
        tip = f"{x2},{y2} {x2 - 9 * d},{y2 - 5} {x2 - 9 * d},{y2 + 5}"
        end = (x2 - 8 * d, y2)
    n = "n" if new else ""
    return (f'<line class="{n}line" x1="{x1}" y1="{y1}" x2="{end[0]}" y2="{end[1]}"/>'
            f'<polygon class="{n}head" points="{tip}"/>')


def both(x1, y1, x2, y2, new=False):
    """A line with a head at each end: something goes and something comes back."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    mx, my = int(mx), int(my)
    return arrow(mx, my, x1, y1, new) + arrow(mx, my, x2, y2, new)


def picture(n, title, desc):
    p, y = [], 8
    if n >= 2:  # the phone, holding the screen; the address book beside it
        p.append(rect(12, y, 196, 98, "frame", new=n == 2))
        p.append(text(110, y + 22, "Customer's phone"))
        p.append(box(22, y + 34, 176, "Screen", "what they tap"))
        p.append(box(240, y + 34, 112, "Address book", "name → number", new=n == 2))
        p.append(both(199, y + 61, 240, y + 61, new=n == 2))
        y += 98
        if n == 2:
            p.append(arrow(120, y, 120, y + 56, new=True))
            p.append(text(134, y + 33, "finds your laptop", "s", "start"))
        else:
            p.append(arrow(92, y, 92, y + 56, new=n == 3))
            p.append(text(82, y + 33, "ask", "s", "end"))
            p.append(arrow(148, y + 56, 148, y, new=n == 3))
            p.append(text(158, y + 33, "reply", "s", "start"))
        y += 56

    name = {1: "Your laptop", 2: "Your laptop, on your Wi-Fi",
            3: "Your laptop, on your Wi-Fi",
            4: "Server: your laptop, on your Wi-Fi",
            5: "Server: your laptop, on your Wi-Fi",
            6: "Server: a rented computer"}[n]
    top = y
    inner = []
    y += 34
    if n == 1:
        inner.append(box(32, y, 296, "Screen", "what you see and tap", new=True))
        inner.append(both(180, y + 54, 180, y + 76))
        y += 76
    rules = ("Server program", "waits, then follows your rules") if n >= 4 else (
        "Rules", "what happens to an order")
    inner.append(box(32, y, 296, *rules, new=n in (1, 4)))
    inner.append(both(180, y + 54, 180, y + 76, new=n == 5))
    y += 76
    if n >= 5:
        inner.append(box(32, y, 296, "Database", "keeps orders safe and findable", new=n == 5))
        inner.append(both(180, y + 54, 180, y + 76, new=n == 5))
        y += 76
        inner.append(box(32, y, 296, "Disk", "stays when the power goes off", new=n == 5))
    else:
        inner.append(box(32, y, 296, "Saved data", "menu, orders, customers", new=n == 1))
    y += 54 + 12
    p.append(rect(20, top, 320, y - top, "frame", new=n == 6))
    p.append(text(180, top + 23, name + (", always on" if n == 6 else "")))
    p += inner
    if n == 6:
        p.append(arrow(180, y + 46, 180, y, new=True))
        p.append(text(192, y + 28, "you send new code", "s", "start"))
        y += 46
        p.append(box(70, y, 220, "Your laptop", "where you change the app", new=True))
        y += 54
    height = y + 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" '
            f'width="360" height="{height}" role="img">\n<title>{escape(title)}</title>\n'
            f'<desc>{escape(desc)}</desc>\n{STYLE}\n' + "\n".join(p) + "\n</svg>\n")


PICTURES = [
    ("An app is three parts", "Screen, rules and saved data, all on your laptop."),
    ("The phone finds the computer", "The phone looks up the address and goes to your laptop."),
    ("Ask and reply", "The phone asks, the computer replies."),
    ("The server", "A program on your laptop waits for asks and follows the rules."),
    ("Where orders are kept", "The server program uses a database, which writes to disk."),
    ("Live", "The app runs on a rented computer; you send new code from your laptop."),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (title, desc) in enumerate(PICTURES, 1):
        (OUT / f"picture-{i}.svg").write_text(picture(i, title, desc))
    print(f"wrote {len(PICTURES)} pictures to {OUT}")
