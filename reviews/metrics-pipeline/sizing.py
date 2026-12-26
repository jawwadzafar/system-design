# Every derived number in the storage and load steps.
series, every, days_raw, days_long = 10**6, 15, 15, 400
rate = series / every
day = rate * 86400
print("samples/s", round(rate), "samples/day", day)
for b in (1, 2):
    print(b, "B: GB/day", day * b / 1e9,
          "15 d GB", day * b * days_raw / 1e9,
          "400 d TB", day * b * days_long / 1e12)
rows = 50 * 1000
pts = rows * 288 * days_long
print("history rows", rows, "samples", pts,
      "GB at 1, 2, 8 B", [pts * b / 1e9 for b in (1, 2, 8)])
print("points per 400 d line: raw, 20 instances",
      20 * 86400 // every * days_long, "5 min row", 288 * days_long)
