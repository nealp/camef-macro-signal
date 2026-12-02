import json
import os
import re

import numpy as np

ROOT = r"D:\Quant\Fall 2026\EventTSLM_otherbranches"
RUNS = os.path.join(ROOT, "reproduce_camef", "_local", "evidence", "runs")
LOGS = os.path.join(ROOT, "reproduce_camef", "_local", "evidence", "logs")
DATA = os.path.join(ROOT, "reproduce_camef", "_local", "data")
REPORTS = os.path.join(ROOT, "reproduction_coordination", "camef", "reports")
WORK = os.path.join(REPORTS, "verifier_work_2")

_cache = {}


def load(run):
    if run not in _cache:
        z = np.load(os.path.join(RUNS, run, "eval_test", "pred.npz"))
        d = {k: z[k] for k in z.files}
        p = d["pred_scaled"].astype(np.float64)
        t = d["target_scaled"]
        d["se"] = ((p - t) ** 2).reshape(len(t), -1).mean(axis=1)
        last = d["seq_scaled"][:, :, -1:]
        d["se_rlb"] = ((last - t) ** 2).reshape(len(t), -1).mean(axis=1)
        d["dates"] = np.array([date_of(i) for i in d["ids"]])
        d["meta"] = json.load(open(os.path.join(RUNS, run, "eval_test", "meta.json")))
        _cache[run] = d
    return _cache[run]


def date_of(path):
    return re.search(r"/(\d{8})\.txt/", str(path)).group(1)


def type_of(path):
    return re.search(r"data/event/(\d)/", str(path)).group(1)


def batch_mean(per_ex, bs=10):
    s = 0.0
    nb = 0
    for i in range(0, len(per_ex), bs):
        s += float(np.mean(per_ex[i:i + bs]))
        nb += 1
    return s / nb


def z_example(d):
    return d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))


def z_date(d, dates):
    n = len(d)
    m = d.mean()
    keys = np.unique(dates)
    g = len(keys)
    s = np.array([(d[dates == k] - m).sum() for k in keys])
    se = np.sqrt(g / (g - 1) * (s ** 2).sum()) / n
    return m / se


def z_date_means(d, dates):
    keys = np.unique(dates)
    v = np.array([d[dates == k].mean() for k in keys])
    return v.mean() / (v.std(ddof=1) / np.sqrt(len(v)))


def lead_table1():
    txt = open(os.path.join(REPORTS, "lead_numbers_retrained.md"), encoding="utf-8").read()
    sec = txt.split("## 1.")[1].split("## 2.")[0]
    rows = {}
    for line in sec.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 8 and re.match(r"^[etmpx]\d", c[0]):
            f = lambda x: float(x) if x else None
            rows[c[0]] = dict(n=int(c[1]), bm=f(c[2]), em=f(c[3]), rlb=f(c[4]), best=int(c[5]) if c[5] else None, vmin=f(c[6]), tlog=f(c[7]))
    return rows
