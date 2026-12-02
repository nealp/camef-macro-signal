import glob
import json
import os
import re

import numpy as np

from common import LOGS, RUNS, WORK, batch_mean, load, type_of, z_date, z_date_means, z_example
from fu2_lib import HEAD, cells, cmp, logfile, parse_log, stats, txt

out = {}
RLB = {70: 0.00035483721502607484, 140: 0.0005942549402151904}

print("== Section 1")
sec1 = txt.split("## 1.")[1].split("## 2.")[0]
rows = ["| run | n | batch mean, mine | abs diff to lead | example mean, mine | abs diff to lead | repeat-last-bar batch mean, mine | abs diff to lead | abs diff to upstream_mse | best epoch mine / lead | abs diff lowest validation MSE | abs diff log test MSE |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
worst = [0, 0, 0, 0]
for line in sec1.splitlines():
    c = cells(line)
    if len(c) != 8 or not re.match(r"^[ty]\d", c[0]):
        continue
    r = c[0]
    d = load(r)
    bm, em, rl = batch_mean(d["se"]), float(d["se"].mean()), batch_mean(d["se_rlb"])
    dd = [abs(bm - float(c[2])), abs(em - float(c[3])), abs(rl - float(c[4])), abs(bm - d["meta"]["upstream_mse"])]
    worst = [max(a, b) for a, b in zip(worst, dd)]
    stats["cells"] += 3
    if int(c[1]) != len(d["se"]) or max(dd[:3]) > 1e-15:
        stats["mismatch"].append((r, "agg"))
    ep = vd = td = ""
    if c[5]:
        g = parse_log(logfile(r))
        ep = f"{g['best']['ep']} / {c[5]}"
        vd = f"{abs(g['best']['vali'] - float(c[6])):.1e}"
        td = f"{abs(g['best']['test'] - float(c[7])):.1e}"
        stats["cells"] += 3
        if g["best"]["ep"] != int(c[5]) or g["best"]["vali"] != float(c[6]) or g["best"]["test"] != float(c[7]):
            stats["mismatch"].append((r, "log"))
    rows.append(f"| {r} | {len(d['se'])} | {bm:.17g} | {dd[0]:.1e} | {em:.17g} | {dd[1]:.1e} | {rl:.17g} | {dd[2]:.1e} | {dd[3]:.1e} | {ep} | {vd} | {td} |")
out["T1"] = "\n".join(rows)
print(" rows", len(rows) - 2, "largest diffs", worst)

print("\n== Training runs: identity, logs, launch lines, determinism")
logs = {}
for L in (70, 140):
    E = load(f"e{L}_full_zip")
    for arm in ("full", "notext"):
        for s in (0, 1, 2):
            r = f"t{L}_{arm}_zip_s{s}_stage1_e30"
            d = load(r)
            g = parse_log(logfile(r))
            ten = parse_log(logfile(f"t{L}_{arm}_zip_s{s}_stage1"))
            logs[r] = g
            la, hdr = g["launch"]["argv"], g["hdr"]
            same10 = len(ten["eps"]) == 10 and all(a["vali"] == b["vali"] and a["test"] == b["test"] for a, b in zip(g["eps"][:10], ten["eps"]))
            print(f" {r}: ids/targets==e{L} {np.array_equal(d['ids'], E['ids']) and np.array_equal(d['target_scaled'], E['target_scaled']) and np.array_equal(d['seq_scaled'], E['seq_scaled'])} epochs {len(g['eps'])} done {g['done']} best {g['best']['ep']} last saved {g['saved'][-1]} export-log {abs(d['meta']['upstream_mse'] - g['best']['test'])} | len {hdr['len']} seed {hdr['seed']}/{g['launch']['seed']} order {hdr['order']}/{g['launch']['listdir']} init {hdr['init']} MOMENT_INIT {g['moment']} code {hdr['code'][:7]} --epochs {la[la.index('--epochs') + 1]} seq/pred {la[la.index('--seq-len') + 1]}/{la[la.index('--pred-len') + 1]} shuffle {'--shuffle' in la} out {la[la.index('--output-path') + 1].endswith('/runs/' + r + '/model')} | ckpt path ok {d['meta']['args']['checkpoint'].endswith('/runs/' + r + '/model/best_model.pth')} | epochs 1-10 equal {same10}")

print("\n== Section 2 pair tables")
sec2 = txt.split("## 2.")[1].split("## 3.")[0]
rows = [HEAD]
pairs = {}
for block in sec2.split("### ")[1:]:
    title = block.splitlines()[0]
    L = int(title.split()[0])
    tail = "_e30" if "30 epochs" in title else ""
    fs, ns, vf, vn = [], [], [], []
    for line in block.splitlines():
        c = cells(line)
        if len(c) != 17 or not re.fullmatch(r"\d|mean", c[0]):
            continue
        if c[0] == "mean":
            rows.append(cmp(f"{title}, mean", c, [None, np.mean(fs), np.mean(ns), None, 100 * (np.mean(fs) / np.mean(ns) - 1), None, None, None, (np.mean(vf), np.mean(vn))] + [None] * 8))
            continue
        s = int(c[0])
        fr, nr = f"t{L}_full_zip_s{s}_stage1{tail}", f"t{L}_notext_zip_s{s}_stage1{tail}"
        F, N, R = load(fr), load(nr), load(f"e{L}_full_zip")
        for X in (N, R):
            assert np.array_equal(F["ids"], X["ids"]) and np.array_equal(F["target_scaled"], X["target_scaled"])
        gf, gn = parse_log(logfile(fr)), parse_log(logfile(nr))
        f, n, rv = batch_mean(F["se"]), batch_mean(N["se"]), batch_mean(R["se"])
        fs.append(f)
        ns.append(n)
        vf.append(gf["best"]["vali"])
        vn.append(gn["best"]["vali"])
        d1, d2, d3 = F["se"] - N["se"], R["se"] - N["se"], R["se"] - F["se"]
        dt = F["dates"]
        mine = [s, f, n, None, 100 * (f / n - 1), (z_example(d1), z_date(d1, dt)), 100 * (d1 < 0).mean(), (gf["best"]["ep"], gn["best"]["ep"]), (gf["best"]["vali"], gn["best"]["vali"]), batch_mean(F["se_rlb"]), rv, 100 * (rv / n - 1), (z_example(d2), z_date(d2, dt)), 100 * (d2 < 0).mean(), 100 * (rv / f - 1), (z_example(d3), z_date(d3, dt)), 100 * (d3 < 0).mean()]
        rows.append(cmp(f"{title}, seed {s}", c, mine))
        pairs[(L, tail, s)] = dict(f=f, n=n, rel=100 * (f / n - 1), zd=z_date(d1, dt), zdm=z_date_means(d1, dt), em_rel=100 * (F["se"].mean() / N["se"].mean() - 1), r_f=100 * (rv / f - 1), r_n=100 * (rv / n - 1), zrf=z_date(d3, dt), zrn=z_date(d2, dt), zrf_m=z_date_means(d3, dt), zrn_m=z_date_means(d2, dt), rf=f / RLB[L], rn=n / RLB[L])
out["T2"] = "\n".join(rows)

print("\n== A8 addition 9 readings")
for L in (70, 140):
    p = [pairs[(L, "_e30", s)] for s in (0, 1, 2)]
    fit_f = all(x["rf"] < 5 for x in p)
    fit_n = all(x["rn"] < 5 for x in p)
    full_below = sum(x["f"] < x["n"] for x in p)
    z_beyond = sum(x["zd"] < -2 for x in p if x["f"] < x["n"])
    if full_below == 3 and z_beyond >= 2:
        reading = "agrees"
    elif full_below == 0:
        reading = "contradicts"
    else:
        reading = "not determined"
    print(f" {L}: full/rlb {[round(x['rf'], 3) for x in p]} notext/rlb {[round(x['rn'], 3) for x in p]} fitted full {fit_f} notext {fit_n} | rel {[round(x['rel'], 2) for x in p]} zdate {[round(x['zd'], 2) for x in p]} date-means {[round(x['zdm'], 2) for x in p]} example-mean rel {[round(x['em_rel'], 2) for x in p]} | full below in {full_below}, beyond -2 in {z_beyond} -> {reading}")
    if L == 70:
        print(f"   text removed over full {[round(x['n'] / x['f'], 3) for x in p]} gap present (>=2) in {sum(x['n'] / x['f'] >= 2 for x in p)} of 3, paper {0.0034 / 0.0006478:.3f}, notext/paper {[round(x['n'] / 0.0034, 3) for x in p]}, full/paper {[round(x['f'] / 0.0006478, 3) for x in p]}")
    else:
        print(f"   full/paper {[round(x['f'] / 0.0010756, 3) for x in p]} notext/paper {[round(x['n'] / 0.0012, 3) for x in p]} paper rel {100 * (0.0010756 / 0.0012 - 1):.2f}%")
    print(f"   released vs full {[round(x['r_f'], 1) for x in p]} z {[round(x['zrf'], 2) for x in p]} (date-means {[round(x['zrf_m'], 2) for x in p]}) vs notext {[round(x['r_n'], 1) for x in p]} z {[round(x['zrn'], 2) for x in p]} (date-means {[round(x['zrn_m'], 2) for x in p]})")

print("\n== Section 3 wrong text")
sec3 = txt.split("## 3.")[1].split("## 4.")[0]
rows = [HEAD]
yz = []
for line in sec3.splitlines():
    c = cells(line)
    if len(c) != 11 or not c[0].startswith("retrained"):
        continue
    L, sch, s = int(c[1]), c[2], int(c[3])
    r = f"y{L}_{sch}_zip_s{s}_e30"
    P, F = load(r), load(f"t{L}_full_zip_s{s}_stage1_e30")
    ti = P["text_ids"]
    ok = np.array_equal(P["ids"], F["ids"]) and np.array_equal(P["target_scaled"], F["target_scaled"]) and np.array_equal(P["seq_scaled"], F["seq_scaled"])
    same_type = np.mean([type_of(a) == type_of(b) for a, b in zip(ti, P["ids"])])
    a = P["meta"]["args"]
    print(f" {r}: ids/targets/inputs {ok} no fixed point {bool((ti != P['ids']).all())} permutation {sorted(ti.tolist()) == sorted(P['ids'].tolist())} same-type share {same_type:.3f} ckpt sha equal {P['meta']['checkpoint_sha256'] == F['meta']['checkpoint_sha256']} ckpt path {a['checkpoint'].split('/runs/')[-1]} perm {a['text_perm']} seed {a['perm_seed']}")
    d = P["se"] - F["se"]
    bp, bf = batch_mean(P["se"]), batch_mean(F["se"])
    sh = ((P["pred_scaled"].astype(float) - F["pred_scaled"].astype(float)) ** 2).reshape(len(d), -1).mean(axis=1)
    nt = batch_mean(load(f"t{L}_notext_zip_s{s}_stage1_e30")["se"])
    yz.append((z_date(d, F["dates"]), z_example(d), 100 * (bp / bf - 1), 100 * (d > 0).mean(), r, bp, nt))
    mine = [None, L, None, s, bf, bp, 100 * (bp / bf - 1), (z_example(d), z_date(d, F["dates"])), 100 * (d > 0).mean(), batch_mean(sh) / bf, nt]
    rows.append(cmp(r, c, mine))
out["T3"] = "\n".join(rows)
print(" z by date range", min(x[0] for x in yz), max(x[0] for x in yz), "change range", min(x[2] for x in yz), max(x[2] for x in yz), "worse range", min(x[3] for x in yz), max(x[3] for x in yz), "max |zdate-zex|", max(abs(x[0] - x[1]) for x in yz))
for x in yz:
    if x[4].startswith("y140") and x[4].endswith("s2_e30"):
        print(f"  {x[4]}: perm {x[5]:.8f} below notext by {100 * (1 - x[5] / x[6]):.1f}%")

print("\n== All wrong-text evaluations on retrained models: largest |z by date| and |z by example|")
allz = []
for r in sorted(os.listdir(RUNS)):
    m = re.match(r"^([xy])(\d+)_(all|type)_zip_(shuf_)?s(\d)(_e30)?$", r)
    if not m:
        continue
    L, s = m.group(2), m.group(5)
    f = f"t{L}_full_zip_s{s}_stage1_shuf" if m.group(1) == "x" else f"t{L}_full_zip_s{s}_stage1_e30"
    P, F = load(r), load(f)
    d = P["se"] - F["se"]
    allz.append((max(abs(z_date(d, F["dates"])), abs(z_example(d))), r, batch_mean(F["se"]) / batch_mean(F["se_rlb"])))
print(f" {len(allz)} evaluations, largest |z| {max(allz)}, beyond 2: {[x for x in allz if x[0] > 2]}, factual model over rlb max {max(x[2] for x in allz):.3f}")

print("\n== Section 4 trajectory table")
sec4 = txt.split("## 4.")[1].split("## 5.")[0]
rows = [HEAD]
eps_cols = None
for line in sec4.splitlines():
    c = cells(line)
    if c and c[0] == "run":
        eps_cols = [int(x.split()[1]) for x in c[2:]]
        continue
    if len(c) < 3 or not c[0].startswith("`t"):
        continue
    r, kind = c[0].split("`")[1], c[0].split("`")[2].strip()
    g = parse_log(logfile(r))
    v = {e["ep"]: e["test" if kind == "test" else "vali"] for e in g["eps"]}
    rows.append(cmp(f"{r} {kind}", c[1:], [g["best"]["ep"]] + [v[e] for e in eps_cols]))
out["T4"] = "\n".join(rows)

print("\n== G6 bullets")
for L in (70, 140):
    for arm in ("full", "notext"):
        for s in (0, 1, 2):
            r = f"t{L}_{arm}_zip_s{s}_stage1_e30"
            T = {e["ep"]: e["test"] for e in logs[r]["eps"]}
            late = [T[e] for e in range(26, 31)]
            jumps = [(e, T[e - 1], T[e]) for e in range(2, 31) if T[e] > 1.5 * T[e - 1] and T[e] > 0.002]
            cross = [e for e in range(2, 31) if T[e - 1] > 0.0034 >= T[e]]
            print(f" {r}: best {logs[r]['best']['ep']} test@20 {T[20]:.6f} vs 5x {5 * RLB[L]:.6f} above {T[20] > 5 * RLB[L]} span26-30 {min(late):.6f}..{max(late):.6f} ({100 * (max(late) / min(late) - 1):.1f}%) min over run {min(T.values()):.6f} crosses 0.0034 at {cross} rises {[(e, round(a, 4), round(b, 4)) for e, a, b in jumps]}")
            print("   ", [round(T[e], 6) for e in sorted(T)])

print("\n== G8 order of events")
for L in (70, 140):
    for sch in ("all", "type"):
        for s in (0, 1, 2):
            y = f"y{L}_{sch}_zip_s{s}_e30"
            yl = open(logfile(y), encoding="utf-8", errors="replace").read()
            tl = open(logfile(f"t{L}_full_zip_s{s}_stage1_e30"), encoding="utf-8", errors="replace").read()
            start = re.search(r"start=(\S+)", yl.splitlines()[0]).group(1)
            end = re.search(r"END (\S+)", tl).group(1)
            from datetime import datetime
            dt = (datetime.fromisoformat(start.replace("Z", "+00:00")) - datetime.fromisoformat(end.replace("Z", "+00:00"))).total_seconds()
            print(f" {y}: start {start} training END {end} gap {dt:.0f} s, export time {load(y)['meta']['time']}")

print("\ncells", stats["cells"], "mismatches", stats["mismatch"])
json.dump(out, open(os.path.join(WORK, "fu2_tables.json"), "w"))
