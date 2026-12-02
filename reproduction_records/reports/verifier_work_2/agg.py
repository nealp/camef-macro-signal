import json
import os
import sys

import numpy as np

from common import RUNS, WORK, batch_mean, lead_table1, load

lead = lead_table1()
print("lead rows", len(lead))
out = {}
worst = {"bm": 0, "em": 0, "rlb": 0, "up": 0}
for r, L in sorted(lead.items()):
    d = load(r)
    bm = batch_mean(d["se"])
    em = float(d["se"].mean())
    rlb = batch_mean(d["se_rlb"])
    rlb_em = float(d["se_rlb"].mean())
    up = d["meta"]["upstream_mse"]
    n = len(d["se"])
    diffs = dict(bm=abs(bm - L["bm"]), em=abs(em - L["em"]), rlb=abs(rlb - L["rlb"]), up=abs(bm - up))
    for k in worst:
        worst[k] = max(worst[k], diffs[k])
    flag = "" if n == L["n"] and max(diffs.values()) < 1e-15 else "  <-- CHECK"
    out[r] = dict(n=n, bm=bm, em=em, rlb=rlb, rlb_em=rlb_em, up=up, beats_rlb=bm < rlb)
    print(f"{r:34s} n={n} bm={bm:.17g} em={em:.17g} rlb={rlb:.17g} up={up:.17g} d={max(diffs.values()):.1e}{flag}")
print("largest abs diffs", worst)
print("runs whose model batch mean is below repeat-last-bar:", [r for r, v in out.items() if v["beats_rlb"]])
print("min ratio model/rlb:", min((v["bm"] / v["rlb"], r) for r, v in out.items()))

missing = [r for r in os.listdir(RUNS) if os.path.isdir(os.path.join(RUNS, r)) and os.path.exists(os.path.join(RUNS, r, "eval_test", "pred.npz")) and r not in lead]
print("exports not in lead table:", missing)

print("\nREADME split ids")
for r in sorted(lead):
    if not r.startswith("t") or "_shuf" in r:
        continue
    L = r[1:].split("_")[0]
    order = "sorted" if "_sorted_" in r else "zip"
    ref = load(f"e{L}_full_{order}")
    d = load(r)
    same = np.array_equal(d["ids"], ref["ids"]) and np.array_equal(d["target_scaled"], ref["target_scaled"])
    m = d["meta"]["args"]
    ok_meta = m["listdir"] == order and not m.get("shuffle") and m["checkpoint"].endswith(f"/runs/{r}/model/best_model.pth")
    print(f"{r:34s} vs e{L}_full_{order}: ids+targets identical={same} meta ok={ok_meta} scaler equal={np.array_equal(d['scaler_mean'], ref['scaler_mean'])}")

json.dump(out, open(os.path.join(WORK, "agg.json"), "w"), indent=1)
