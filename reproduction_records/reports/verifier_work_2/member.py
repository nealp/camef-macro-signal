import numpy as np

from common import batch_mean, load, z_date, z_date_means, z_example

PAPER = {35: 0.0004886, 70: 0.0006478, 140: 0.0010756}

print("Released checkpoints by split")
for L in (35, 70, 140):
    for sp, r in (("train", f"m{L}_train_zip"), ("test", f"e{L}_full_zip"), ("vali", f"m{L}_vali_zip")):
        d = load(r)
        for t in ["all"] + sorted(set(d["event_type"].tolist())):
            m = np.ones(len(d["se"]), bool) if t == "all" else d["event_type"] == t
            a, b = d["se"][m], d["se_rlb"][m]
            print(f" {L:3d} {sp:5s} {t:3s} n={m.sum():4d} model {a.mean():.8f} rlb {b.mean():.8f} ratio {a.mean() / b.mean():.3f} median ratio {np.median(a / b):.3f}")

rng = np.random.default_rng(20261124)
print("\nRandom 20 percent draws, 20000 each, size 305")
for L in (35, 70, 140):
    se = np.concatenate([load(r)["se"] for r in (f"m{L}_train_zip", f"e{L}_full_zip", f"m{L}_vali_zip")])
    rl = np.concatenate([load(r)["se_rlb"] for r in (f"m{L}_train_zip", f"e{L}_full_zip", f"m{L}_vali_zip")])
    n = len(se)
    em, bm, beat = np.empty(20000), np.empty(20000), np.empty(20000, bool)
    for k in range(20000):
        idx = rng.choice(n, 305, replace=False)
        em[k] = se[idx].mean()
        bm[k] = se[idx][:300].reshape(30, 10).mean(axis=1).sum() / 31 + se[idx][300:].mean() / 31
        beat[k] = bm[k] < (rl[idx][:300].reshape(30, 10).mean(axis=1).sum() / 31 + rl[idx][300:].mean() / 31)
    p = PAPER[L]
    print(f" {L:3d} n={n} all-example mean {se.mean():.8f} | example-mean draws: mean {em.mean():.8f} sd {em.std(ddof=1):.8f} 2.5-97.5 {np.percentile(em, 2.5):.8f} to {np.percentile(em, 97.5):.8f} share >= paper {np.mean(em >= p):.4f} | batch-mean draws: mean {bm.mean():.8f} sd {bm.std(ddof=1):.8f} share >= paper {np.mean(bm >= p):.4f} share beating rlb {beat.mean():.4f} | MC se of share {np.sqrt(np.mean(em >= p) * (1 - np.mean(em >= p)) / 20000):.4f}")

print("\nTrain against test ratio gap, permutation of split labels (5000)")
for L in (35, 70, 140):
    tr, te = load(f"m{L}_train_zip"), load(f"e{L}_full_zip")
    for t in ("all", "3"):
        mt = np.ones(len(tr["se"]), bool) if t == "all" else tr["event_type"] == t
        me = np.ones(len(te["se"]), bool) if t == "all" else te["event_type"] == t
        a = np.concatenate([tr["se"][mt], te["se"][me]])
        b = np.concatenate([tr["se_rlb"][mt], te["se_rlb"][me]])
        k = mt.sum()
        obs = a[k:].mean() / b[k:].mean() - a[:k].mean() / b[:k].mean()
        g = np.random.default_rng(7)
        null = []
        for _ in range(5000):
            p = g.permutation(len(a))
            null.append(a[p[k:]].mean() / b[p[k:]].mean() - a[p[:k]].mean() / b[p[:k]].mean())
        null = np.array(null)
        print(f" {L:3d} type {t:3s} test ratio minus train ratio {obs:+.3f}, one-sided share of relabelings at or above {np.mean(null >= obs):.3f}")

print("\nK15 with date-means t")
for L in (35, 70, 140):
    for s in (0, 1, 2):
        for a, b in ((f"e{L}_full_zip", f"t{L}_notext_zip_s{s}_stage1"), (f"e{L}_full_zip_shuf_s{s}", f"t{L}_notext_zip_s{s}_stage1_shuf")):
            A, B = load(a), load(b)
            d = A["se"] - B["se"]
            print(f" {a:22s} vs {b:32s} zdate {z_date(d, A['dates']):+.2f} date-means {z_date_means(d, A['dates']):+.2f} released below rlb {batch_mean(A['se']) / batch_mean(A['se_rlb']):.3f}x rlb")

print("\nshift ratio variants for a few x runs")
for r, f in (("x35_all_zip_shuf_s1", "t35_full_zip_s1_stage1_shuf"), ("x35_type_zip_shuf_s1", "t35_full_zip_s1_stage1_shuf"), ("x70_all_zip_shuf_s1", "t70_full_zip_s1_stage1_shuf"), ("p35_all_zip_s0", "e35_full_zip")):
    P, F = load(r), load(f)
    sh = ((P["pred_scaled"].astype(float) - F["pred_scaled"].astype(float)) ** 2).reshape(len(F["se"]), -1).mean(axis=1)
    print(f" {r}: plain {sh.mean() / F['se'].mean():.3f} batch {batch_mean(sh) / batch_mean(F['se']):.3f} shift-batch over mse-plain {batch_mean(sh) / F['se'].mean():.3f} plain over batch {sh.mean() / batch_mean(F['se']):.3f}")
