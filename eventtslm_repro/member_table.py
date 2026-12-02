import sys
from pathlib import Path

import numpy as np

runs = Path(sys.argv[1])
PAPER = {35: 0.00048860, 70: 0.00064780, 140: 0.0010756}
print("| horizon | split | event type | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |")
print("|---|---|---|---|---|---|---|---|")
pool = {}
for L in (35, 70, 140):
    for split, name in (("train", f"m{L}_train_zip"), ("test", f"e{L}_full_zip"), ("vali", f"m{L}_vali_zip")):
        z = np.load(runs / name / "eval_test" / "pred.npz")
        tgt = z["target_scaled"].astype(np.float64)
        e = ((z["pred_scaled"] - tgt) ** 2).mean(axis=(1, 2))
        p = ((z["seq_scaled"][:, :, -1:] - tgt) ** 2).mean(axis=(1, 2))
        pool.setdefault(L, []).append((e, p))
        for t in ["all"] + sorted(set(z["event_type"].tolist())):
            m = np.ones(len(e), bool) if t == "all" else z["event_type"] == t
            print(f"| {L} | {split} | {t} | {m.sum()} | {e[m].mean():.8f} | {p[m].mean():.8f} | {e[m].mean() / p[m].mean():.3f} | {np.median(e[m] / p[m]):.3f} |")

print("\n| horizon | examples | released model, all examples | mean over random 20 percent draws | sd | 2.5th to 97.5th percentile | paper value | share of draws at or above paper | share of draws where model beats repeat-last-bar |")
print("|---|---|---|---|---|---|---|---|---|")
rng = np.random.default_rng(0)
for L, parts in pool.items():
    e = np.concatenate([a for a, _ in parts])
    p = np.concatenate([b for _, b in parts])
    n = len(e)
    lo, hi = int(0.6 * n), int(0.8 * n)
    draws = np.array([rng.permutation(n)[lo:hi] for _ in range(20000)])
    m, q = e[draws].mean(axis=1), p[draws].mean(axis=1)
    a, b = np.percentile(m, [2.5, 97.5])
    print(f"| {L} | {n} | {e.mean():.8f} | {m.mean():.8f} | {m.std():.8f} | {a:.8f} to {b:.8f} | {PAPER[L]} | {(m >= PAPER[L]).mean():.3f} | {(m < q).mean():.4f} |")
