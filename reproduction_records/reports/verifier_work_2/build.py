import json
import os
import re

import numpy as np

from common import REPORTS, RUNS, WORK, batch_mean, date_of, lead_table1, load, z_date, z_example

logs = json.load(open(os.path.join(WORK, "logs.json")))
splits = json.load(open(os.path.join(RUNS, "shuffled_splits.json")))
lead_txt = open(os.path.join(REPORTS, "lead_numbers_retrained.md"), encoding="utf-8").read()
add_txt = open(os.path.join(REPORTS, "lead_numbers_retrained_addendum.md"), encoding="utf-8").read()
stats = {"cells": 0, "mismatch": []}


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
        parts = c.split(" / ")
        vs = v if isinstance(v, (list, tuple)) else [v]
        for p, x in zip(parts, vs):
            q = num(p)
            if q is None or x is None:
                continue
            val, dec = q
            m = f"{x:.{dec}f}"
            if p.strip().startswith("+") and not m.startswith("-"):
                m = "+" + m
            same = float(m) == val
            stats["cells"] += 1
            if not same:
                ok = False
                stats["mismatch"].append((label, p, m))
            worst = max(worst, abs(x - val) / 10 ** -dec)
            shown.append(m)
    return f"| {label} | {', '.join(c for c in lead_cells if c)} | {', '.join(shown)} | {worst:.2f} | {'yes' if ok else 'NO'} |"


out = {}

lead1 = lead_table1()
rows = ["| run | n | batch mean, mine | abs diff to lead | example mean, mine | abs diff to lead | repeat-last-bar batch mean, mine | abs diff to lead | abs diff to upstream_mse | best epoch mine / lead | abs diff lowest validation MSE | abs diff log test MSE |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in sorted(lead1):
    d, L = load(r), lead1[r]
    bm, em, rl = batch_mean(d["se"]), float(d["se"].mean()), batch_mean(d["se_rlb"])
    ep = vd = td = ""
    if r in logs:
        g = logs[r]
        ep = f"{g['best']} / {L['best']}"
        vd = f"{abs(g['vmin'] - L['vmin']):.1e}"
        td = f"{abs(g['tlog'] - L['tlog']):.1e}"
        stats["cells"] += 3
        if g["best"] != L["best"] or g["vmin"] != L["vmin"] or g["tlog"] != L["tlog"]:
            stats["mismatch"].append((r, "log", ""))
    for a, b in ((bm, L["bm"]), (em, L["em"]), (rl, L["rlb"])):
        stats["cells"] += 1
        if abs(a - b) > 1e-15:
            stats["mismatch"].append((r, b, a))
    rows.append(f"| {r} | {len(d['se'])} | {bm:.17g} | {abs(bm - L['bm']):.1e} | {em:.17g} | {abs(em - L['em']):.1e} | {rl:.17g} | {abs(rl - L['rlb']):.1e} | {abs(bm - d['meta']['upstream_mse']):.1e} | {ep} | {vd} | {td} |")
out["T1"] = "\n".join(rows)

HEAD = "| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |\n|---|---|---|---|---|"

sec2 = lead_txt.split("## 2.")[1].split("## 3.")[0]
rows = [HEAD]
for block in sec2.split("### ")[1:]:
    title = block.splitlines()[0]
    L = int(title.split()[0])
    order = "sorted" if "sorted" in title else "zip"
    init = "hf" if "init hf" in title else "stage1"
    tail = "_shuf" if "shuffled" in title else ""
    fs, ns, cls, vf, vn = [], [], [], [], []
    for line in block.splitlines():
        c = cells(line)
        if len(c) != 11 or not re.fullmatch(r"\d|mean", c[0]):
            continue
        if c[0] == "mean":
            mine = [None, np.mean(fs), np.mean(ns), np.mean(cls) if cls else None, 100 * (np.mean(fs) / np.mean(ns) - 1), None, None, None, (np.mean(vf), np.mean(vn)), None, None]
            rows.append(cmp(f"{title}, mean", c, mine))
            continue
        s = int(c[0])
        fr = f"t{L}_full_{order}_s{s}_{init}{tail}" + ("_r2" if (L, s, order, init, tail) == (35, 1, "zip", "stage1", "") else "")
        nr = f"t{L}_notext_{order}_s{s}_{init}{tail}"
        F, N = load(fr), load(nr)
        d = F["se"] - N["se"]
        f, n = batch_mean(F["se"]), batch_mean(N["se"])
        cl = batch_mean(load(f"t35_notextcl_zip_s{s}_stage1")["se"]) if (L, order, init, tail) == (35, "zip", "stage1", "") else None
        ref = f"e{L}_full_{order}" + (f"_shuf_s{s}" if tail else "")
        fs.append(f)
        ns.append(n)
        if cl is not None:
            cls.append(cl)
        vf.append(logs[fr]["vmin"])
        vn.append(logs[nr]["vmin"])
        mine = [s, f, n, cl, 100 * (f / n - 1), (z_example(d), z_date(d, F["dates"])), 100 * (d < 0).mean(), (logs[fr]["best"], logs[nr]["best"]), (logs[fr]["vmin"], logs[nr]["vmin"]), batch_mean(F["se_rlb"]), batch_mean(load(ref)["se"])]
        rows.append(cmp(f"{title}, seed {s}", c, mine))
out["T2"] = "\n".join(rows)

sec3 = lead_txt.split("## 3.")[1].split("## 4.")[0]
rows = [HEAD]
acc = {}
for line in sec3.splitlines():
    c = cells(line)
    if len(c) != 10 or not c[0].isdigit():
        continue
    L = int(c[0])
    part = {"all test examples": "all", "date also in train": "overlap", "date not in train": "rest"}[c[2]]
    if c[1].startswith("mean"):
        rs = acc[(L, part)]
        f, n = np.mean([x[0] for x in rs]), np.mean([x[1] for x in rs])
        mine = [L, None, None, None, f, n, 100 * (f / n - 1), None, None, np.mean([x[2] for x in rs])]
    else:
        s = int(c[1])
        F, N = load(f"t{L}_full_zip_s{s}_stage1_shuf"), load(f"t{L}_notext_zip_s{s}_stage1_shuf")
        td = {date_of(p) for p in splits[f"{L}_{s}"]["train"]}
        ov = np.array([x in td for x in F["dates"]])
        m = {"all": np.ones(len(ov), bool), "overlap": ov, "rest": ~ov}[part]
        f, n, r = F["se"][m].mean(), N["se"][m].mean(), F["se_rlb"][m].mean()
        d = F["se"][m] - N["se"][m]
        acc.setdefault((L, part), []).append((f, n, r))
        mine = [L, s, None, int(m.sum()), f, n, 100 * (f / n - 1), z_date(d, F["dates"][m]), 100 * (d < 0).mean(), r]
    rows.append(cmp(f"{c[0]} bars, {c[1]}, {c[2]}", c, mine))
out["T3"] = "\n".join(rows)

sec4 = lead_txt.split("## 4.")[1].split("## 5.")[0]
rows = [HEAD]
for line in sec4.splitlines():
    c = cells(line)
    if len(c) != 11 or c[0] not in ("released", "retrained, shuffled split"):
        continue
    L, sch, s = int(c[1]), c[2], int(c[3])
    if c[0] == "released":
        r, f = f"p{L}_{sch}_zip_s{s}", f"e{L}_full_zip"
        nt = None
    else:
        r, f = f"x{L}_{sch}_zip_shuf_s{s}", f"t{L}_full_zip_s{s}_stage1_shuf"
        nt = batch_mean(load(f"t{L}_notext_zip_s{s}_stage1_shuf")["se"])
    P, F = load(r), load(f)
    d = P["se"] - F["se"]
    bp, bf = batch_mean(P["se"]), batch_mean(F["se"])
    sh = ((P["pred_scaled"].astype(float) - F["pred_scaled"].astype(float)) ** 2).reshape(len(d), -1).mean(axis=1)
    mine = [None, L, None, s, bf, bp, 100 * (bp / bf - 1), z_example(d), 100 * (d > 0).mean(), batch_mean(sh) / bf, nt]
    rows.append(cmp(f"{r}", c, mine))
out["T4"] = "\n".join(rows)

sec5 = lead_txt.split("## 5.")[1].split("## 6.")[0]
rows = [HEAD]
for line in sec5.splitlines():
    c = cells(line)
    if len(c) != 8 or not c[0].isdigit():
        continue
    L = int(c[0])
    r = {"train": f"m{L}_train_zip", "test": f"e{L}_full_zip", "vali": f"m{L}_vali_zip"}[c[1]]
    d = load(r)
    m = np.ones(len(d["se"]), bool) if c[2] == "all" else d["event_type"] == c[2]
    a, b = d["se"][m], d["se_rlb"][m]
    mine = [L, None, None, int(m.sum()), a.mean(), b.mean(), a.mean() / b.mean(), np.median(a / b)]
    rows.append(cmp(f"{c[0]} bars, {c[1]}, type {c[2]}", c, mine))
out["T5"] = "\n".join(rows)

rows = [HEAD]
for line in add_txt.splitlines():
    c = cells(line)
    if len(c) != 8 or c[0] not in ("README", "shuffled"):
        continue
    L, s = int(c[1]), int(c[2])
    a, b = (f"e{L}_full_zip", f"t{L}_notext_zip_s{s}_stage1") if c[0] == "README" else (f"e{L}_full_zip_shuf_s{s}", f"t{L}_notext_zip_s{s}_stage1_shuf")
    A, B = load(a), load(b)
    assert np.array_equal(A["ids"], B["ids"]) and np.array_equal(A["target_scaled"], B["target_scaled"])
    d = A["se"] - B["se"]
    x, y = batch_mean(A["se"]), batch_mean(B["se"])
    mine = [None, L, s, x, y, 100 * (x / y - 1), z_date(d, A["dates"]), 100 * (d < 0).mean()]
    rows.append(cmp(f"{c[0]} {L} bars seed {s}", c, mine))
out["T6"] = "\n".join(rows)

print("cells compared", stats["cells"], "mismatches", stats["mismatch"])
tpl = open(os.path.join(WORK, "prose.md"), encoding="utf-8").read()
for k, v in out.items():
    tpl = tpl.replace("{{" + k + "}}", v)
tpl = tpl.replace("{{NCELLS}}", str(stats["cells"])).replace("{{NMISMATCH}}", str(len(stats["mismatch"])))
open(os.path.join(REPORTS, "verification_retrained.md"), "w", encoding="ascii").write(tpl)
bad = [ch for ch in tpl if ord(ch) > 126 or ch == ";"]
print("non-ascii or semicolons in report:", len(bad), set(bad))
