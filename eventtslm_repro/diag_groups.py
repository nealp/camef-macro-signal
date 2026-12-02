import json
import sys
from pathlib import Path

import numpy as np

evidence, data = Path(sys.argv[1]), Path(sys.argv[2])
prefix = sys.argv[3] if len(sys.argv) > 3 else "e{L}_full_{order}"


def key(i):
    parts = str(i).split("/")
    return parts[2], parts[3]


def stats(z, mask):
    pred, tgt, seq = z["pred_scaled"][mask].astype(np.float64), z["target_scaled"][mask], z["seq_scaled"][mask]
    last = np.repeat(seq[:, :, -1:], tgt.shape[2], axis=2)
    model, pers = ((pred - tgt) ** 2).mean(), ((last - tgt) ** 2).mean()
    return int(mask.sum()), float(model), float(pers), float(model / pers)


for L in (35, 70, 140):
    split = {o: json.load(open(data / f"split_SP500_{o}_L{L}.json")) for o in ("zip", "sorted")}
    role = {o: {(e[0], e[1]): name for name, part in split[o].items() for e in part} for o in split}
    origin = {o: {(e[0], e[1]): e[2] for part in split[o].values() for e in part} for o in split}
    for order, other in (("zip", "sorted"), ("sorted", "zip")):
        run = evidence / prefix.format(L=L, order=order) / "eval_test" / "pred.npz"
        if not run.exists():
            continue
        z = np.load(run)
        keys = [key(i) for i in z["ids"]]
        train_rows = {origin[order][k] for k, r in role[order].items() if r == "train"}
        shared = np.array([origin[order][k] in train_rows for k in keys])
        there = np.array([role[other][k] for k in keys])
        print(f"L={L} order={order}: n, model MSE, repeat-last-bar MSE, ratio (plain example means, scaled units)")
        print("   all                         ", stats(z, np.ones(len(keys), bool)))
        print("   window shared with train    ", stats(z, shared))
        print("   window not shared           ", stats(z, ~shared))
        for r in ("test", "train", "vali"):
            if (there == r).any():
                print(f"   {r:5s} under the {other} order   ", stats(z, there == r))
