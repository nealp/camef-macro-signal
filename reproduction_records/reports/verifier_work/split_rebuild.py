import csv
import json
import os
import sys

import numpy as np

ROOT = r"D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\data"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "split_rebuild.json")

dates = []
vals = []
stamps = []
with open(os.path.join(ROOT, "series", "SP500.csv"), newline="") as f:
    r = csv.reader(f)
    head = next(r)
    assert head == ["date", "date_int", "Open", "High", "Low", "Close"], head
    for row in r:
        stamps.append(row[0])
        dates.append(int(row[1]))
        vals.append([float(x) for x in row[2:]])
vals = np.array(vals, dtype=np.float64)
print("series rows", len(dates), "first", dates[0], "last", dates[-1])
nonmono = [i for i in range(len(dates) - 1) if dates[i + 1] <= dates[i]]
print("non-increasing steps", len(nonmono), nonmono[:10])

zip_order = json.load(open(os.path.join(ROOT, "zip_order.json")))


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


def listing(rel, order):
    real = os.listdir(os.path.join(ROOT, *rel.split("/")))
    if order == "sorted":
        return sorted(real)
    z = zip_order[rel]
    if set(z) != set(real):
        print("zip_order mismatch at", rel, "only zip:", sorted(set(z) - set(real))[:5], "only fs:", sorted(set(real) - set(z))[:5])
    return list(z)


cache = {}


def build(order, seq_len, pred_len):
    event_dirs = []
    for main in listing("event", order):
        if os.path.isdir(os.path.join(ROOT, "event", main)):
            for sub in listing("event/" + main, order):
                if os.path.isdir(os.path.join(ROOT, "event", main, sub)):
                    event_dirs.append(("event/" + main + "/" + sub, main))
    events = []
    multi = 0
    for rel, etype in event_dirs:
        key = (rel, order)
        if key not in cache:
            cache[key] = listing(rel, order)
        hits = [f for f in cache[key] if f.endswith("txt_full_summary.txt")]
        if len(hits) != 1:
            multi += 1
        for fn in hits:
            stamp = int(fn.split(".")[0] + "083000")
            if stamp > dates[0] and stamp < dates[-1]:
                events.append(("data/" + rel + "/" + fn, etype, stamp))
    data = []
    dropped = []
    for path, etype, stamp in events:
        i = b_search(stamp, dates)
        if i < seq_len - 1 or i + pred_len - 1 > len(dates):
            dropped.append((path, i))
            continue
        tgt_rows = min(i + pred_len + 1, len(dates)) - (i + 1)
        data.append({"id": path, "type": etype, "origin": i, "tgt_rows": tgt_rows})
    n = len(data)
    b1 = int(0.6 * n)
    b2 = int(0.8 * n)
    train, test, vali = data[:b1], data[b1:b2], data[b2:]
    rows = []
    for d in train:
        o = d["origin"]
        rows.append(vals[o - seq_len + 1:o + 1])
        rows.append(vals[o + 1:o + pred_len + 1])
    x = np.concatenate(rows, axis=0)
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    train_origins = set(d["origin"] for d in train)
    shared = [d for d in test if d["origin"] in train_origins]
    vali_shared = [d for d in vali if d["origin"] in train_origins]
    types = {}
    for d in test:
        types[d["type"]] = types.get(d["type"], 0) + 1
    shared_types = {}
    for d in shared:
        shared_types[d["type"]] = shared_types.get(d["type"], 0) + 1
    short = [d for d in data if d["tgt_rows"] != pred_len]
    return {
        "n_dirs": len(event_dirs), "dirs_without_exactly_one_summary": multi, "n_events_in_range": len(events),
        "n_data": n, "dropped": dropped, "n_train": len(train), "n_test": len(test), "n_vali": len(vali),
        "test_ids": [d["id"] for d in test], "test_origins": [d["origin"] for d in test],
        "test_types": types, "n_test_shared_with_train": len(shared), "shared_by_type": shared_types,
        "n_vali_shared_with_train": len(vali_shared), "short_targets": short,
        "scaler_mean": mean.tolist(), "scaler_scale": scale.tolist(), "scaler_rows": int(x.shape[0])
    }


res = {}
for order in ["zip", "sorted"]:
    for L in [35, 70, 140]:
        b = build(order, L, L)
        res[f"{order}_{L}"] = b
        print(order, L, "dirs", b["n_dirs"], "multi", b["dirs_without_exactly_one_summary"], "in range", b["n_events_in_range"], "data", b["n_data"], "train/test/vali", b["n_train"], b["n_test"], b["n_vali"], "types", b["test_types"], "shared", b["n_test_shared_with_train"], b["shared_by_type"], "vali shared", b["n_vali_shared_with_train"], "dropped", b["dropped"], "short", b["short_targets"])
        print("   scaler mean", b["scaler_mean"], "scale", b["scaler_scale"])
        sys.stdout.flush()

json.dump(res, open(OUT, "w"), indent=1)
