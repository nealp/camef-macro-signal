import collections
import csv
import json
import os
import sys

data, policy = sys.argv[1], sys.argv[2]
series = sys.argv[3] if len(sys.argv) > 3 else "SP500"
order = json.load(open(os.path.join(data, "zip_order.json")))


def listdir(rel):
    kids = os.listdir(os.path.join(data, rel))
    if policy == "sorted":
        return sorted(kids)
    rank = {k: i for i, k in enumerate(order[rel])}
    return sorted(kids, key=lambda k: rank[k])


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


rows = list(csv.reader(open(os.path.join(data, "series", series + ".csv"))))[1:]
dates = [int(r[1]) for r in rows]
bad = [k for k in range(len(dates) - 1) if dates[k] >= dates[k + 1]]
print("series", series, "rows", len(dates), "first", dates[0], "last", dates[-1], "non-increasing steps", len(bad), bad[:6])

events = []
for t in listdir("event"):
    for d in listdir("event/" + t):
        for f in os.listdir(os.path.join(data, "event", t, d)):
            if f.endswith("txt_full_summary.txt"):
                stamp = int(f.split(".")[0] + "083000")
                if dates[0] < stamp < dates[-1]:
                    events.append((stamp, t, d))
print("events in range", len(events), dict(sorted(collections.Counter(e[1] for e in events).items())))

for L in (35, 70, 140):
    kept = []
    for stamp, t, d in events:
        k = b_search(stamp, dates)
        if k < L - 1 or k + L - 1 > len(dates):
            continue
        kept.append((stamp, t, d, k))
    n = len(kept)
    b1, b2 = int(0.6 * n), int(0.8 * n)
    parts = {"train": kept[:b1], "test": kept[b1:b2], "vali": kept[b2:]}
    print(f"\nL={L} n={n} train={b1} test={b2 - b1} vali={n - b2}")
    for name, p in parts.items():
        c = dict(sorted(collections.Counter(e[1] for e in p).items()))
        ds = sorted(e[0] // 1000000 for e in p)
        print(f"  {name}: by type {c} dates {ds[0]}..{ds[-1]}")
    train_k = collections.Counter(e[3] for e in parts["train"])
    for name in ("test", "vali"):
        p = parts[name]
        dup = [e for e in p if e[3] in train_k]
        print(f"  {name}: {len(dup)} of {len(p)} share their numeric window with a train example, by type {dict(sorted(collections.Counter(e[1] for e in dup).items()))}")
    tk = collections.Counter(e[3] for e in parts["test"])
    print("  test: windows appearing more than once inside test:", sum(1 for v in tk.values() if v > 1))
    last = parts["test"][0]
    print("  first test example:", last[:3], "origin row", last[3], rows[last[3]][0], "first target", rows[last[3] + 1][0], "last target", rows[last[3] + L][0], "first input", rows[last[3] - L + 1][0])
    out = os.path.join(data, f"split_{series}_{policy}_L{L}.json")
    json.dump({name: [[e[1], e[2], e[3]] for e in p] for name, p in parts.items()}, open(out, "w"))
