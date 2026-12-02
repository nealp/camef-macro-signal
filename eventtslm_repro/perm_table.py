import sys
from pathlib import Path

import numpy as np

runs = Path(sys.argv[1])
SETS = (
    ("released", "e{L}_full_zip", "p{L}_{scheme}_zip_s{s}", None),
    ("retrained, shuffled split", "t{L}_full_zip_s{s}_stage1_shuf", "x{L}_{scheme}_zip_shuf_s{s}", "t{L}_notext_zip_s{s}_stage1_shuf"),
    ("retrained, README split, 30 epochs", "t{L}_full_zip_s{s}_stage1_e30", "y{L}_{scheme}_zip_s{s}_e30", "t{L}_notext_zip_s{s}_stage1_e30")
)


def bmean(x, bs=10):
    return float(np.mean([x[i:i + bs].mean() for i in range(0, len(x), bs)]))


def load(name):
    z = np.load(runs / name / "eval_test" / "pred.npz")
    return z, ((z["pred_scaled"] - z["target_scaled"].astype(np.float64)) ** 2).mean(axis=(1, 2))


print("| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z by example / by date | examples worse | forecast shift / factual MSE | text-removed arm, same examples |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for model, base_name, perm_name, other_name in SETS:
    for L in (35, 70, 140):
        for scheme in ("all", "type"):
            for s in (0, 1, 2):
                name = perm_name.format(L=L, scheme=scheme, s=s)
                if not (runs / name / "eval_test" / "pred.npz").exists():
                    continue
                base, e0 = load(base_name.format(L=L, s=s))
                z, e1 = load(name)
                assert (z["ids"] == base["ids"]).all() and np.array_equal(z["target_scaled"], base["target_scaled"]) and (z["text_ids"] != z["ids"]).all()
                shift = ((z["pred_scaled"].astype(np.float64) - base["pred_scaled"]) ** 2).mean(axis=(1, 2))
                d = e1 - e0
                days = np.array([i.split("/")[3][:8] for i in z["ids"]])
                c = np.array([(d - d.mean())[days == g].sum() for g in np.unique(days)])
                zc = d.sum() / (len(c) / (len(c) - 1) * (c ** 2).sum()) ** 0.5
                other = ""
                if other_name:
                    o, e2 = load(other_name.format(L=L, s=s))
                    assert (o["ids"] == base["ids"]).all()
                    other = f"{bmean(e2):.8f}"
                print(f"| {model} | {L} | {scheme} | {s} | {bmean(e0):.8f} | {bmean(e1):.8f} | {100 * (bmean(e1) / bmean(e0) - 1):+.2f}% | {d.mean() / (d.std(ddof=1) / len(d) ** 0.5):+.2f} / {zc:+.2f} | {100 * (e1 > e0).mean():.1f}% | {bmean(shift) / bmean(e0):.3f} | {other} |")
