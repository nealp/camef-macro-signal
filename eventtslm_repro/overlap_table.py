import json
import sys
from pathlib import Path

import numpy as np

runs = Path(sys.argv[1])
splits = json.load(open(runs / "shuffled_splits.json"))
PARTS = ("all test examples", "date also in train", "date not in train")


def day(i):
    return i.split("/")[3][:8]


def load(name):
    z = np.load(runs / name / "eval_test" / "pred.npz")
    tgt = z["target_scaled"].astype(np.float64)
    return z["ids"], ((z["pred_scaled"] - tgt) ** 2).mean(axis=(1, 2)), ((z["seq_scaled"][:, :, -1:] - tgt) ** 2).mean(axis=(1, 2))


def z_by_date(d, days):
    u = d - d.mean()
    c = np.array([u[days == g].sum() for g in np.unique(days)])
    return d.sum() / (len(c) / (len(c) - 1) * (c ** 2).sum()) ** 0.5


print("| horizon | seed | part | n | full, mean over examples | text removed | full vs text removed | paired z by date | examples where full is better | repeat-last-bar |")
print("|---|---|---|---|---|---|---|---|---|---|")
for L in (35, 70, 140):
    acc = {p: [] for p in PARTS}
    for s in (0, 1, 2):
        names = [f"t{L}_{arm}_zip_s{s}_stage1_shuf" for arm in ("full", "notext")]
        if not all((runs / n / "eval_test" / "pred.npz").exists() for n in names):
            continue
        (ids, ef, last), (ids2, en, _) = load(names[0]), load(names[1])
        sp = splits[f"{L}_{s}"]
        assert list(ids) == sp["test"] and (ids == ids2).all()
        days = np.array([day(i) for i in ids])
        seen = np.isin(days, [day(i) for i in sp["train"]])
        for part, m in zip(PARTS, (np.ones(len(ids), bool), seen, ~seen)):
            d = ef[m] - en[m]
            acc[part].append((ef[m].mean(), en[m].mean(), last[m].mean()))
            print(f"| {L} | {s} | {part} | {m.sum()} | {ef[m].mean():.8f} | {en[m].mean():.8f} | {100 * (ef[m].mean() / en[m].mean() - 1):+.1f}% | {z_by_date(d, days[m]):+.2f} | {100 * (d < 0).mean():.1f}% | {last[m].mean():.8f} |")
    for part, v in acc.items():
        if v:
            f, n, p = np.mean(v, axis=0)
            print(f"| {L} | mean of {len(v)} seeds | {part} | | {f:.8f} | {n:.8f} | {100 * (f / n - 1):+.1f}% | | | {p:.8f} |")
