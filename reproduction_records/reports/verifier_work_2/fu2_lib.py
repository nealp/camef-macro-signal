import glob
import json
import os
import re

import numpy as np

from common import LOGS, REPORTS, RUNS, WORK, batch_mean, load, type_of, z_date, z_date_means, z_example

txt = open(os.path.join(REPORTS, "lead_numbers_followup2.md"), encoding="utf-8").read()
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


