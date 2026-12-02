import bisect
import csv
import os

ROOT = r"D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\data"

dates = []
stamps = []
with open(os.path.join(ROOT, "series", "SP500.csv"), newline="") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        stamps.append(row[0])
        dates.append(int(row[1]))

for i in range(len(dates) - 1):
    if dates[i + 1] <= dates[i]:
        print("step down at row", i, stamps[i], "->", stamps[i + 1])


def b_search(date, dates):
    i, j = 0, len(dates) - 1
    while i <= j:
        mid = (i + j) // 2
        if mid >= len(dates) - 1:
            break
        if date >= dates[mid] and date < dates[mid + 1]:
            return mid
        else:
            if date < dates[mid]:
                j = mid - 1
            if date >= dates[mid + 1]:
                i = mid + 1
    return -1


ev = set()
for t in os.listdir(os.path.join(ROOT, "event")):
    for d in os.listdir(os.path.join(ROOT, "event", t)):
        stamp = int(d.split(".")[0] + "083000")
        if dates[0] < stamp < dates[-1]:
            ev.add(stamp)
diff = 0
for s in sorted(ev):
    a = b_search(s, dates)
    b = bisect.bisect_right(dates, s) - 1
    if a != b or not (dates[a] <= s):
        diff += 1
        print("mismatch", s, a, stamps[a], b, stamps[b])
print("distinct event stamps", len(ev), "b_search differs from bisect at", diff)
