import glob
import json
import os
import re

import numpy as np

from common import LOGS, REPORTS, RUNS, WORK, batch_mean, load, type_of, z_date, z_date_means, z_example

txt = open(os.path.join(REPORTS, "lead_numbers_followup.md"), encoding="utf-8").read()
splits = json.load(open(os.path.join(RUNS, "shuffled_splits.json")))
stats = {"cells": 0, "mismatch": []}
out = {}


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def num(s):
    m = re.fullmatch(r"([-+]?\d+(\.\d+)?)%?( over .*)?", s.strip())
    if not m:
        return None
    return float(m.group(1)), len(m.group(2)) - 1 if m.group(2) else 0


def cmp(label, lead_cells, mine):
    shown, worst, ok = [], 0.0, True
    for c, v in zip(lead_cells, mine):
        vs = v if isinstance(v, (list, tuple)) else [v]
        for p, x in zip(c.split(" / "), vs):
            q = num(p)
            if q is None or x is None:
                continue
            val, dec = q
            m = f"{x:.{dec}f}"
            if p.strip().startswith("+") and not m.startswith("-"):
                m = "+" + m
            stats["cells"] += 1
            if float(m) != val:
                ok = False
                stats["mismatch"].append((label, p, m))
            worst = max(worst, abs(x - val) / 10 ** -dec)
            shown.append(m)
    return f"| {label} | {', '.join(c for c in lead_cells if c)} | {', '.join(shown)} | {worst:.2f} | {'yes' if ok else 'NO'} |"


HEAD = "| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |\n|---|---|---|---|---|"


def parse_log(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    lines = re.split(r"[\r\n]+", t)
    hdr = dict(kv.split("=", 1) for kv in lines[0][4:].split())
    launch = next(json.loads(l[7:]) for l in lines if l.startswith("LAUNCH "))
    eps, cur, saved = [], None, []
    for l in lines:
        m = re.match(r"^Epoch: (\d+)/(\d+), loss: ", l)
        if m:
            cur = {"ep": int(m.group(1))}
            eps.append(cur)
            continue
        if cur is not None and "vali" not in cur:
            m = re.match(r"^Vali Combined Loss: \S+, Vali MSE Loss: ([^,]+),", l)
            if m:
                cur["vali"] = float(m.group(1))
                continue
        if cur is not None and "vali" in cur and "test" not in cur:
            m = re.match(r"^Test Combined loss: \S+, Test MSE Loss: ([^,]+),", l)
            if m:
                cur["test"] = float(m.group(1))
        m = re.match(r"^Saving Best Model @ iter(\d+)", l)
        if m:
            saved.append(int(m.group(1)))
    eps = [e for e in eps if "vali" in e and "test" in e]
    best = None
    for e in eps:
        if best is None or e["vali"] < best["vali"]:
            best = e
    return dict(hdr=hdr, launch=launch, eps=eps, best=best, saved=saved, done=any(l.startswith("DONE ") for l in lines), moment=any(l.startswith("MOMENT_INIT") for l in lines))


def logfile(name):
    return glob.glob(os.path.join(LOGS, f"slurm-{name}-*.out"))[0]


print("== Section 1")
sec1 = txt.split("## 1.")[1].split("## 2.")[0]
rows = ["| run | n | batch mean, mine | abs diff to lead | example mean, mine | abs diff to lead | repeat-last-bar batch mean, mine | abs diff to lead | abs diff to upstream_mse | best epoch mine / lead | abs diff lowest validation MSE | abs diff log test MSE |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
worst = [0, 0, 0, 0]
for line in sec1.splitlines():
    c = cells(line)
    if len(c) != 8 or not re.match(r"^[rsty]\d", c[0]):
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
print("largest diffs", worst)

print("\n== Identity and meta checks")
m35 = load("m35_train_zip")
e35 = load("e35_full_zip")
for arm in ("full", "notext"):
    for s in (0, 1, 2):
        for tail in ("", "_e30"):
            r = load(f"r35_{arm}_train_zip_s{s}{tail}")
            test = f"t35_{arm}_zip_s{s}_stage1" + ("_r2" if (arm, s, tail) == ("full", 1, "") else "") + tail
            T = load(test)
            a = r["meta"]["args"]
            print(f" r35_{arm}_train_zip_s{s}{tail}: ids==m35_train {np.array_equal(r['ids'], m35['ids'])} targets {np.array_equal(r['target_scaled'], m35['target_scaled'])} scaler==test export {np.array_equal(r['scaler_mean'], T['scaler_mean']) and np.array_equal(r['scaler_scale'], T['scaler_scale'])} ckpt sha==test export {r['meta']['checkpoint_sha256'] == T['meta']['checkpoint_sha256']} split {a['split']} shuffle {a.get('shuffle')} ckpt path {a['checkpoint'].split('/runs/')[-1]} test ids==e35 {np.array_equal(T['ids'], e35['ids'])}")
for L in (35, 70, 140):
    for s in (0, 1, 2):
        tr, va = load(f"s{L}_full_train_zip_shuf_s{s}"), load(f"s{L}_full_vali_zip_shuf_s{s}")
        te = load(f"t{L}_full_zip_s{s}_stage1_shuf")
        js = splits[f"{L}_{s}"]
        allids = list(tr["ids"]) + list(te["ids"]) + list(va["ids"])
        readme = list(load(f"m{L}_train_zip")["ids"]) + list(load(f"e{L}_full_zip")["ids"]) + list(load(f"m{L}_vali_zip")["ids"])
        same_sc = all(np.array_equal(x["scaler_mean"], te["scaler_mean"]) and np.array_equal(x["scaler_scale"], te["scaler_scale"]) for x in (tr, va))
        same_ck = all(x["meta"]["checkpoint_sha256"] == te["meta"]["checkpoint_sha256"] for x in (tr, va))
        meta_ok = all(x["meta"]["args"]["shuffle"] is True and x["meta"]["args"]["seed"] == s for x in (tr, va))
        print(f" s{L} seed {s}: train==json {list(tr['ids']) == js['train']} vali==json {list(va['ids']) == js['vali']} disjoint+cover {len(set(allids)) == len(allids) == len(readme) and set(allids) == set(readme)} scaler==test {same_sc} ckpt==test {same_ck} meta {meta_ok}")
for sch in ("all", "type"):
    for s in (0, 1, 2):
        y, f = load(f"y35_{sch}_zip_s{s}_e30"), load(f"t35_full_zip_s{s}_stage1_e30")
        ti = y["text_ids"]
        print(f" y35_{sch}_s{s}: ids/targets/inputs {np.array_equal(y['ids'], f['ids']) and np.array_equal(y['target_scaled'], f['target_scaled']) and np.array_equal(y['seq_scaled'], f['seq_scaled'])} no fixed point {bool((ti != y['ids']).all())} permutation {sorted(ti.tolist()) == sorted(y['ids'].tolist())} same-type share {np.mean([type_of(a) == type_of(b) for a, b in zip(ti, y['ids'])]):.3f} ckpt {y['meta']['checkpoint_sha256'] == f['meta']['checkpoint_sha256']} perm {y['meta']['args']['text_perm']} seed {y['meta']['args']['perm_seed']}")

print("\n== Section 2")


def ratio_rows(F, mask):
    a, b = F["se"][mask], F["se_rlb"][mask]
    return a, b


sec2 = txt.split("## 2.")[1].split("## 3.")[0]
t1, t2, t3 = sec2.split("### ")[1:4]
rows = [HEAD]
for line in t1.splitlines():
    c = cells(line)
    if len(c) != 10 or not c[0].isdigit():
        continue
    ep, arm, s, sp, ev = int(c[0]), c[1], int(c[2]), c[3], c[4]
    tail = "_e30" if ep == 30 else ""
    if sp == "train":
        F = load(f"r35_{arm}_train_zip_s{s}{tail}")
    else:
        F = load(f"t35_{arm}_zip_s{s}_stage1" + ("_r2" if (arm, s, tail) == ("full", 1, "") else "") + tail)
    m = np.ones(len(F["se"]), bool) if ev == "all" else F["event_type"] == "3"
    a, b = F["se"][m], F["se_rlb"][m]
    rows.append(cmp(f"{ep} ep {arm} s{s} {sp} {ev}", c, [ep, None, s, None, None, int(m.sum()), a.mean(), b.mean(), a.mean() / b.mean(), np.median(a / b)]))
out["T2a"] = "\n".join(rows)

rows = [HEAD]
for line in t2.splitlines():
    c = cells(line)
    if len(c) != 8 or not c[0].isdigit():
        continue
    L, s, sp = int(c[0]), int(c[1]), c[2]
    F = load({"train": f"s{L}_full_train_zip_shuf_s{s}", "test": f"t{L}_full_zip_s{s}_stage1_shuf", "validation": f"s{L}_full_vali_zip_shuf_s{s}"}[sp])
    a, b = F["se"], F["se_rlb"]
    rows.append(cmp(f"{L} bars s{s} {sp}", c, [L, s, None, len(a), a.mean(), b.mean(), a.mean() / b.mean(), np.median(a / b)]))
out["T2b"] = "\n".join(rows)


def pooled(L, s):
    parts = [load(f"s{L}_full_train_zip_shuf_s{s}"), load(f"t{L}_full_zip_s{s}_stage1_shuf"), load(f"s{L}_full_vali_zip_shuf_s{s}")]
    return {i: (a, b, t) for p in parts for i, a, b, t in zip(p["ids"], p["se"], p["se_rlb"], p["event_type"])}


rows = [HEAD]
f3 = {}
for line in t3.splitlines():
    c = cells(line)
    if len(c) != 10 or not c[0].isdigit():
        continue
    L, model, ev = int(c[0]), c[1], c[2]
    trid, teid = load(f"m{L}_train_zip")["ids"], load(f"e{L}_full_zip")["ids"]
    if model == "released":
        P = {}
        for r in (f"m{L}_train_zip", f"e{L}_full_zip"):
            d = load(r)
            P.update({i: (a, b, t) for i, a, b, t in zip(d["ids"], d["se"], d["se_rlb"], d["event_type"])})
    else:
        P = pooled(L, int(model[-1]))
    res = []
    for ids in (trid, teid):
        v = np.array([P[i][:2] for i in ids if ev == "all" or P[i][2] == "3"])
        res.append(v)
    mtr, mte = np.median(res[0][:, 0] / res[0][:, 1]), np.median(res[1][:, 0] / res[1][:, 1])
    f3[(L, model, ev)] = mte / mtr
    rows.append(cmp(f"{L} bars {model} {ev}", c, [L, None, None, len(res[0]), len(res[1]), mtr, mte, mte / mtr, res[0][:, 0].mean() / res[0][:, 1].mean(), res[1][:, 0].mean() / res[1][:, 1].mean()]))
out["T2c"] = "\n".join(rows)

print("A7 rule on F3:")
for L in (35, 70, 140):
    for ev in ("all", "GDP"):
        rel = f3[(L, "released", ev)]
        ours = [f3[(L, f"shuffled, seed {s}", ev)] for s in (0, 1, 2)]
        half = sum(o - 1 >= (rel - 1) / 2 for o in ours)
        notexp = sum(o < 1.10 for o in ours) if rel > 1.20 else 0
        print(f" {L} {ev}: released {rel:.3f} ours {[round(o, 3) for o in ours]} at least half in {half} of 3, below 1.10 in {notexp}")

print("\n== Section 3")
sec3 = txt.split("## 3.")[1].split("## 4.")[0]
rows = [HEAD]
for block in sec3.split("### ")[1:]:
    title = block.splitlines()[0]
    L = int(title.split()[0])
    shuf = "shuffled" in title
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
        sfx = "_shuf" if shuf else tail
        fr = f"t{L}_full_zip_s{s}_stage1" + ("_r2" if (L, s, sfx) == (35, 1, "") else "") + sfx
        nr = f"t{L}_notext_zip_s{s}_stage1{sfx}"
        rr = f"e{L}_full_zip" + (f"_shuf_s{s}" if shuf else "")
        F, N, R = load(fr), load(nr), load(rr)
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
        cl = None
        if L == 35 and not shuf and not tail:
            cl = batch_mean(load(f"t35_notextcl_zip_s{s}_stage1")["se"])
        mine = [s, f, n, cl, 100 * (f / n - 1), (z_example(d1), z_date(d1, dt)), 100 * (d1 < 0).mean(), (gf["best"]["ep"], gn["best"]["ep"]), (gf["best"]["vali"], gn["best"]["vali"]), batch_mean(F["se_rlb"]), rv, 100 * (rv / n - 1), (z_example(d2), z_date(d2, dt)), 100 * (d2 < 0).mean(), 100 * (rv / f - 1), (z_example(d3), z_date(d3, dt)), 100 * (d3 < 0).mean()]
        rows.append(cmp(f"{title}, seed {s}", c, mine))
        if tail:
            print(f" e30 s{s}: export==log {abs(F['meta']['upstream_mse'] - gf['best']['test'])}, {abs(N['meta']['upstream_mse'] - gn['best']['test'])} full/rlb {f / batch_mean(F['se_rlb']):.3f} notext/rlb {n / batch_mean(F['se_rlb']):.3f} full/paper {f / 0.0004886:.3f} notext/paper {n / 0.00074:.3f} date-means z {z_date_means(d1, dt):+.2f} released vs notext date-means {z_date_means(d2, dt):+.2f} vs full {z_date_means(d3, dt):+.2f}")
out["T3"] = "\n".join(rows)

print("\n== Section 4")
sec4 = txt.split("## 4.")[1].split("## 5.")[0]
rows = [HEAD]
for line in sec4.splitlines():
    c = cells(line)
    if len(c) != 11 or not c[0].startswith("retrained"):
        continue
    L, sch, s = int(c[1]), c[2], int(c[3])
    P, F = load(f"y35_{sch}_zip_s{s}_e30"), load(f"t35_full_zip_s{s}_stage1_e30")
    d = P["se"] - F["se"]
    bp, bf = batch_mean(P["se"]), batch_mean(F["se"])
    sh = ((P["pred_scaled"].astype(float) - F["pred_scaled"].astype(float)) ** 2).reshape(len(d), -1).mean(axis=1)
    mine = [None, L, None, s, bf, bp, 100 * (bp / bf - 1), (z_example(d), z_date(d, F["dates"])), 100 * (d > 0).mean(), batch_mean(sh) / bf, batch_mean(load(f"t35_notext_zip_s{s}_stage1_e30")["se"])]
    rows.append(cmp(f"y35_{sch}_zip_s{s}_e30", c, mine))
out["T4"] = "\n".join(rows)

print("\n== F9 last bullet: z by date minus z by example over all permutation runs")
gaps = []
for r in sorted(os.listdir(RUNS)):
    if not re.match(r"^[pxy]\d", r):
        continue
    P = load(r)
    if r.startswith("p"):
        f = f"e{r[1:].split('_')[0]}_full_zip"
    elif r.startswith("x"):
        L, s = r[1:].split("_")[0], r[-1]
        f = f"t{L}_full_zip_s{s}_stage1_shuf"
    else:
        f = f"t35_full_zip_s{r.split('_s')[1][0]}_stage1_e30"
    F = load(f)
    d = P["se"] - F["se"]
    gaps.append((abs(z_date(d, F["dates"]) - z_example(d)), r))
print(f" {len(gaps)} runs, largest |zdate - zex| {max(gaps)}")

print("\n== F5 trajectory")
for arm in ("full", "notext"):
    for s in (0, 1, 2):
        r = f"t35_{arm}_zip_s{s}_stage1_e30"
        g = parse_log(logfile(r))
        ten = parse_log(logfile(f"t35_{arm}_zip_s{s}_stage1" + ("_r2" if (arm, s) == ("full", 1) else "")))
        same10 = all(a["vali"] == b["vali"] and a["test"] == b["test"] for a, b in zip(g["eps"][:10], ten["eps"]))
        T = {e["ep"]: e["test"] for e in g["eps"]}
        above5 = [e for e in T if T[e] > 5 * 0.0003169213106842553]
        first = min(e for e in T if T[e] < 0.001)
        late = [T[e] for e in range(26, 31)]
        hdr, la = g["hdr"], g["launch"]["argv"]
        print(f" {r}: epochs {len(g['eps'])} done {g['done']} best {g['best']['ep']} last saved {g['saved'][-1]} same as 10-ep in 1-10 {same10} test@20 {T[20]:.6f} >5x {T[20] > 0.0015846} last epoch above 5x {max(above5)} first <0.001 at {first} span 26-30 {min(late):.6f}..{max(late):.6f} ({100 * (max(late) / min(late) - 1):.1f}%) | seed {hdr['seed']} order {hdr['order']} init {hdr['init']} code {hdr['code'][:7]} epochs {la[la.index('--epochs') + 1]} shuffle {'--shuffle' in la} MOMENT_INIT {g['moment']}")
        print("   test by epoch", [round(T[e], 6) for e in sorted(T)])

print("\n== Drift log against section 5")
lead5 = txt.split("## 5.")[1].split("```")[1].strip().splitlines()
log = [l.strip() for l in open(os.path.join(LOGS, "slurm-drift_final-2218938.out"), encoding="utf-8").read().strip().splitlines()]
print(" identical lines:", lead5 == log, len(lead5), len(log))

print("\n== F7")
for L, p in ((35, 0.0004886), (70, 0.0006478), (140, 0.0010756)):
    print(f" {L}: zip {100 * (batch_mean(load(f'e{L}_full_zip')['se']) / p - 1):+.2f}% sorted {100 * (batch_mean(load(f'e{L}_full_sorted')['se']) / p - 1):+.2f}%")

print("\ncells", stats["cells"], "mismatches", stats["mismatch"])
json.dump(out, open(os.path.join(WORK, "fu_tables.json"), "w"))
