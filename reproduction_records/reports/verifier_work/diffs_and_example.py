import csv
import json
import os

import numpy as np

ROOT = r"D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local"
HERE = os.path.dirname(os.path.abspath(__file__))
res = json.load(open(os.path.join(HERE, "check_runs.json")))
split = json.load(open(os.path.join(HERE, "split_rebuild.json")))

lead = {
    "e35_full_zip": (0.0004729724390061357, 0.00047900873240403424, 0.014953367893976853, 0.00031692),
    "e35_full_sorted": (0.0003721935251006402, 0.00037715592092781323, 0.01421019182314984, 0.00021718),
    "e70_full_zip": (0.000632598224595974, 0.00064244720435498, 0.016962354784855298, 0.00035484),
    "e70_full_sorted": (0.0004895803062577352, 0.000495515697717623, 0.01608596577691279, 0.00027105),
    "e140_full_zip": (0.0008678698269153418, 0.0008793375794829861, 0.019949857544668093, 0.00059425),
    "e140_full_sorted": (0.0008409772584284418, 0.0008528814416619715, 0.02021019, 0.00049803)
}

for run, o in res.items():
    l = lead[run]
    rj = o["recomputed_json"]
    print(run)
    print("  mse_batch mine %r lead %r diff %.3g log diff %.3g meta diff %.3g" % (o["mse_batch"], l[0], abs(o["mse_batch"] - l[0]), abs(o["mse_batch"] - o["log_mse"]), abs(o["mse_batch"] - o["meta_mse"])))
    print("  mse_example mine %r lead %r diff %.3g" % (o["mse_example"], l[1], abs(o["mse_example"] - l[1])))
    print("  mae_batch mine %r lead %r diff %.3g log diff %.3g meta diff %.3g" % (o["mae_batch"], l[2], abs(o["mae_batch"] - l[2]), abs(o["mae_batch"] - o["log_mae"]), abs(o["mae_batch"] - o["meta_mae"])))
    print("  mae_example mine %r recomputed.json %r diff %.3g" % (o["mae_example"], rj["mae_example_mean"], abs(o["mae_example"] - rj["mae_example_mean"])))
    print("  persist mse_batch mine %r lead %r diff %.3g lead-rounding %s" % (o["persist_mse_batch"], l[3], abs(o["persist_mse_batch"] - l[3]), round(o["persist_mse_batch"], 8) == l[3]))
    print("  pct below paper mse %.4f mae %.4f" % (o["paper_pct_below_mse"], o["paper_pct_below_mae"]))
    print("  model/persist mse ratio %.4f" % (o["mse_batch"] / o["persist_mse_batch"]))

for run in ["e35_full_zip", "e35_full_sorted"]:
    z = np.load(os.path.join(ROOT, "evidence", "runs", run, "eval_test", "pred.npz"))
    t = z["target_scaled"].reshape(305, -1)
    ids = z["ids"].tolist()
    orig = split[run.split("_")[-1] + "_35"]["test_origins"]
    groups = {}
    for i, row in enumerate(t):
        groups.setdefault(row.tobytes(), []).append(i)
    print(run, "duplicate target groups")
    for g in groups.values():
        if len(g) > 1:
            print("   ", [(ids[i].split("/")[2] + "/" + ids[i].split("/")[3], orig[i]) for i in g])

stamps = []
vals = []
with open(os.path.join(ROOT, "data", "series", "SP500.csv"), newline="") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        stamps.append(row[0])
        vals.append(row[2:])

run = "e70_full_zip"
k = 247
z = np.load(os.path.join(ROOT, "evidence", "runs", run, "eval_test", "pred.npz"))
L = 70
oi = split["zip_70"]["test_origins"][k]
print("example", run, "index", k, z["ids"][k], "type", z["event_type"][k], "origin row (0-based data row)", oi)
print("  first input row", oi - L + 1, stamps[oi - L + 1], vals[oi - L + 1])
print("  origin row", oi, stamps[oi], vals[oi])
print("  first target row", oi + 1, stamps[oi + 1], vals[oi + 1])
print("  last target row", oi + L, stamps[oi + L], vals[oi + L])
print("  seq_raw last col", z["seq_raw"][k][:, -1], "seq_raw first col", z["seq_raw"][k][:, 0])
print("  target_raw first col", z["target_raw"][k][:, 0], "target_raw last col", z["target_raw"][k][:, -1])
mu = z["scaler_mean"]
sc = z["scaler_scale"]
print("  target_scaled first col", z["target_scaled"][k][:, 0], "by hand", (np.array(vals[oi + 1], dtype=float) - mu) / sc)
print("  pred_scaled first col", z["pred_scaled"][k][:, 0])
print("  example mse", float(((z["pred_scaled"][k].astype(float) - z["target_scaled"][k]) ** 2).mean()))
