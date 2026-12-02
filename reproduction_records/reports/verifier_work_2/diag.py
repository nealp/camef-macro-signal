import json
import os

import numpy as np

from common import RUNS, WORK, batch_mean, date_of, load, type_of, z_date, z_date_means, z_example

splits = json.load(open(os.path.join(RUNS, "shuffled_splits.json")))

print("Date overlap (means over examples)")
agg = {}
for L in (35, 70, 140):
    for s in (0, 1, 2):
        F = load(f"t{L}_full_zip_s{s}_stage1_shuf")
        N = load(f"t{L}_notext_zip_s{s}_stage1_shuf")
        train_dates = {date_of(p) for p in splits[f"{L}_{s}"]["train"]}
        ov = np.array([d in train_dates for d in F["dates"]])
        for part, m in (("all", np.ones(len(ov), bool)), ("overlap", ov), ("rest", ~ov)):
            f, n, r = F["se"][m], N["se"][m], F["se_rlb"][m]
            d = f - n
            row = dict(n=int(m.sum()), f=f.mean(), nt=n.mean(), rel=100 * (f.mean() / n.mean() - 1), zd=z_date(d, F["dates"][m]), zdm=z_date_means(d, F["dates"][m]), better=100 * (d < 0).mean(), rlb=r.mean())
            agg.setdefault((L, part), []).append(row)
            print(f" {L:3d} s{s} {part:7s} n={row['n']:3d} full {row['f']:.8f} notext {row['nt']:.8f} rel {row['rel']:+.1f}% zdate {row['zd']:+.2f} (date-means {row['zdm']:+.2f}) full better {row['better']:.1f}% rlb {row['rlb']:.8f}")
    for part in ("all", "overlap", "rest"):
        rows = agg[(L, part)]
        f = np.mean([x["f"] for x in rows])
        n = np.mean([x["nt"] for x in rows])
        print(f" {L:3d} mean {part:7s} full {f:.8f} notext {n:.8f} rel {100 * (f / n - 1):+.1f}% rlb {np.mean([x['rlb'] for x in rows]):.8f}")

print("\nText permutation")
perm = []
for kind in ("p", "x"):
    for L in (35, 70, 140):
        for sch in ("all", "type"):
            for s in (0, 1, 2):
                r = f"p{L}_{sch}_zip_s{s}" if kind == "p" else f"x{L}_{sch}_zip_shuf_s{s}"
                fact = f"e{L}_full_zip" if kind == "p" else f"t{L}_full_zip_s{s}_stage1_shuf"
                P, F = load(r), load(fact)
                ok_ids = np.array_equal(P["ids"], F["ids"]) and np.array_equal(P["target_scaled"], F["target_scaled"]) and np.array_equal(P["seq_scaled"], F["seq_scaled"])
                ti = P["text_ids"]
                nofix = bool((ti != P["ids"]).all())
                isperm = sorted(ti.tolist()) == sorted(P["ids"].tolist())
                tt = np.array([type_of(x) for x in ti])
                own = np.array([type_of(x) for x in P["ids"]])
                same_type = float((tt == own).mean())
                et_ok = bool((own == P["event_type"]).all())
                ck = P["meta"]["checkpoint_sha256"] == F["meta"]["checkpoint_sha256"]
                a = P["meta"]["args"]
                meta_ok = a["text_perm"] == sch and a["perm_seed"] == s and (kind == "p" or (a["shuffle"] is True and a["seed"] == s))
                d = P["se"] - F["se"]
                bp, bf = batch_mean(P["se"]), batch_mean(F["se"])
                shift = np.mean((P["pred_scaled"].astype(float) - F["pred_scaled"].astype(float)) ** 2) / np.mean((F["pred_scaled"].astype(float) - F["target_scaled"]) ** 2)
                row = dict(run=r, L=L, sch=sch, s=s, kind=kind, fact=bf, perm=bp, ch=100 * (bp / bf - 1), z=z_example(d), zd=z_date(d, F["dates"]), worse=100 * (d > 0).mean(), shift=shift)
                perm.append(row)
                print(f" {r:22s} ids/targets {ok_ids} no fixed point {nofix} permutation {isperm} same-type share {same_type:.3f} type ok {et_ok} ckpt same {ck} meta {meta_ok} | fact {bf:.8f} perm {bp:.8f} change {row['ch']:+.2f}% z {row['z']:+.2f} zdate {row['zd']:+.2f} worse {row['worse']:.1f}% shift {shift:.3f}")

x = [p for p in perm if p["kind"] == "x"]
print("x runs: change range", min(p["ch"] for p in x), max(p["ch"] for p in x), "z range", min(p["z"] for p in x), max(p["z"] for p in x), "worse range", min(p["worse"] for p in x), max(p["worse"] for p in x), "negatives", sum(p["ch"] < 0 for p in x), "positives", sum(p["ch"] > 0 for p in x))
for L in (35, 70, 140):
    sh = [p["shift"] for p in x if p["L"] == L]
    print(f" shift ratio {L}: {min(sh):.3f} to {max(sh):.3f}")
pp = [p for p in perm if p["kind"] == "p"]
for L in (35, 70, 140):
    c = [p["ch"] for p in pp if p["L"] == L]
    print(f" released change {L}: {min(c):+.2f} to {max(c):+.2f}")

print("\nGap between arms against wrong-text change (batch means)")
for L in (35, 70, 140):
    for s in (0, 1, 2):
        f = batch_mean(load(f"t{L}_full_zip_s{s}_stage1_shuf")["se"])
        n = batch_mean(load(f"t{L}_notext_zip_s{s}_stage1_shuf")["se"])
        gap = abs(f - n)
        ch = {p["sch"]: abs(p["perm"] - p["fact"]) for p in x if p["L"] == L and p["s"] == s}
        print(f" {L:3d} s{s} rel {100 * (f / n - 1):+.1f}% gap {gap:.3e} change all {ch['all']:.3e} type {ch['type']:.3e} ratio to larger change {gap / max(ch.values()):.2f} ratio to each {gap / ch['all']:.1f} {gap / ch['type']:.1f}")

json.dump(perm, open(os.path.join(WORK, "perm.json"), "w"), indent=1, default=float)
