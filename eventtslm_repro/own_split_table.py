import sys
from pathlib import Path

import numpy as np

runs = Path(sys.argv[1])
GDP = "3"


def load(name):
    z = np.load(runs / name / "eval_test" / "pred.npz")
    tgt = z["target_scaled"].astype(np.float64)
    e = ((z["pred_scaled"] - tgt) ** 2).mean(axis=(1, 2))
    p = ((z["seq_scaled"][:, :, -1:] - tgt) ** 2).mean(axis=(1, 2))
    return z["ids"], z["event_type"].astype(str), e, p


def stats(e, p):
    return f"{len(e)} | {e.mean():.8f} | {p.mean():.8f} | {e.mean() / p.mean():.3f} | {np.median(e / p):.3f}"


print("### README-protocol checkpoints on their own train and test splits, 35 bars")
print("| epochs | arm | seed | split | events | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |")
print("|---|---|---|---|---|---|---|---|---|---|")
for epochs, tail in ((10, ""), (30, "_e30")):
    for arm in ("full", "notext"):
        for s in (0, 1, 2):
            test = f"t35_{arm}_zip_s{s}_stage1{tail}"
            test = test if (runs / test / "eval_test" / "pred.npz").exists() else test + "_r2"
            if not (runs / f"r35_{arm}_train_zip_s{s}{tail}" / "eval_test" / "pred.npz").exists():
                continue
            for split, name in (("train", f"r35_{arm}_train_zip_s{s}{tail}"), ("test", test)):
                _, types, e, p = load(name)
                for ev, m in (("all", np.ones(len(e), bool)), ("GDP", types == GDP)):
                    print(f"| {epochs} | {arm} | {s} | {split} | {ev} | {stats(e[m], p[m])} |")

print("\n### Shuffled-split full checkpoints on their own splits")
print("| horizon | seed | own split | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |")
print("|---|---|---|---|---|---|---|---|")
own = {}
for L in (35, 70, 140):
    for s in (0, 1, 2):
        parts = [load(n) for n in (f"s{L}_full_train_zip_shuf_s{s}", f"t{L}_full_zip_s{s}_stage1_shuf", f"s{L}_full_vali_zip_shuf_s{s}")]
        for split, (_, _, e, p) in zip(("train", "test", "validation"), parts):
            print(f"| {L} | {s} | {split} | {stats(e, p)} |")
        own[L, s] = [np.concatenate([x[k] for x in parts]) for k in range(4)]

print("\n### The same examples regrouped by the README split, beside the released checkpoint")
print("| horizon | model | events | README train n | README test n | median ratio, README train | median ratio, README test | test over train | ratio of means, README train | ratio of means, README test |")
print("|---|---|---|---|---|---|---|---|---|---|")
for L in (35, 70, 140):
    rel = [load(n) for n in (f"m{L}_train_zip", f"e{L}_full_zip", f"m{L}_vali_zip")]
    tr, te = set(rel[0][0].tolist()), set(rel[1][0].tolist())
    models = [("released", [np.concatenate([x[k] for x in rel]) for k in range(4)])] + [(f"shuffled, seed {s}", own[L, s]) for s in (0, 1, 2)]
    for label, (ids, types, e, p) in models:
        assert len(set(ids.tolist())) == len(ids) == len(rel[0][0]) + len(rel[1][0]) + len(rel[2][0])
        a, b = np.array([i in tr for i in ids]), np.array([i in te for i in ids])
        for ev, m in (("all", np.ones(len(e), bool)), ("GDP", types == GDP)):
            ma, mb = np.median((e / p)[a & m]), np.median((e / p)[b & m])
            print(f"| {L} | {label} | {ev} | {(a & m).sum()} | {(b & m).sum()} | {ma:.3f} | {mb:.3f} | {mb / ma:.3f} | {e[a & m].mean() / p[a & m].mean():.3f} | {e[b & m].mean() / p[b & m].mean():.3f} |")
