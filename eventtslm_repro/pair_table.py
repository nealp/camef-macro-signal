import json
import re
import sys
from pathlib import Path

import numpy as np

runs = Path(sys.argv[1])
rows = {r["name"]: r for r in json.load(open(runs / "summary.json"))}
PAPER = {35: (0.00074, 0.00048860), 70: (0.00340, 0.00064780), 140: (0.00120, 0.0010756)}
NAME = re.compile(r"t(\d+)_(notextcl|notext|full)_(zip|sorted)_s(\d)_(stage1|hf)(_r\d|_e30|_shuf)?$")
ARMS = ("full", "notext", "notextcl")
TAGS = {"_e30": "30 epochs", "_shuf": "shuffled split, 10 epochs"}


def rec(name, key="model"):
    return rows.get(name, {}).get("recomputed", {}).get(key, {}).get("mse_batch_mean")


def vali(name):
    return min(e["vali_mse"] for e in rows[name]["epochs"])


def log_gap(name):
    r = rows[name]
    return abs(r["epochs"][r["best_epoch"] - 1]["test_mse"] - r["meta"]["upstream_mse"])


def fmt(x):
    return "pending" if x is None else f"{x:.8f}"


def paired(full, removed):
    a, b = (np.load(runs / n / "eval_test" / "pred.npz") for n in (full, removed))
    assert (a["ids"] == b["ids"]).all() and np.array_equal(a["target_scaled"], b["target_scaled"])
    d = ((a["pred_scaled"] - a["target_scaled"]) ** 2).mean(axis=(1, 2)) - ((b["pred_scaled"] - b["target_scaled"]) ** 2).mean(axis=(1, 2))
    days = np.array([i.split("/")[3][:8] for i in a["ids"]])
    u = d - d.mean()
    c = np.array([u[days == g].sum() for g in np.unique(days)])
    z = d.mean() / (d.std(ddof=1) / len(d) ** 0.5)
    zc = d.sum() / (len(c) / (len(c) - 1) * (c ** 2).sum()) ** 0.5
    return f"{z:+.2f} / {zc:+.2f} | {100 * (d < 0).mean():.1f}%"


groups = {}
for name in rows:
    m = NAME.match(name)
    if m and rec(name) is not None:
        L, arm, order, seed, init, tail = m.groups()
        groups.setdefault((int(L), order, init, TAGS.get(tail, "10 epochs"), arm), {})[int(seed)] = name

for L in (35, 70, 140):
    paper_no, paper_full = PAPER[L]
    for order in ("zip", "sorted"):
        for init in ("stage1", "hf"):
            for tag in ("10 epochs", "30 epochs", "shuffled split, 10 epochs"):
                arms = {a: groups.get((L, order, init, tag, a), {}) for a in ARMS}
                if not any(arms.values()):
                    continue
                print(f"\n### {L} bars, {order} order, MOMENT init {init}, {tag}")
                print(f"paper: text removed {paper_no}, full {paper_full}")
                print("| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |")
                print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
                seeds = sorted(set().union(*[set(v) for v in arms.values()]))
                for s in seeds:
                    f, n, c = (rec(arms[a][s]) if s in arms[a] else None for a in ARMS)
                    change = f"{100 * (f / n - 1):+.1f}% | {paired(arms['full'][s], arms['notext'][s])}" if f and n else " | | "
                    c = fmt(c) if arms["notextcl"] else "not run"
                    be = " / ".join(str(rows[arms[a][s]].get("best_epoch")) if s in arms[a] else "-" for a in ("full", "notext"))
                    bv = " / ".join(f"{vali(arms[a][s]):.6f}" if s in arms[a] else "-" for a in ("full", "notext"))
                    own = next(arms[a][s] for a in ARMS if s in arms[a])
                    rel = f"e{L}_full_{order}_shuf_s{s}" if "shuffled" in tag else f"e{L}_full_{order}"
                    ckpt = rec(rel)
                    paper_style = f"{100 * (ckpt / n - 1):+.1f}% | {paired(rel, arms['notext'][s])}" if ckpt and n else " | | "
                    rel_full = f"{100 * (ckpt / f - 1):+.1f}% | {paired(rel, arms['full'][s])}" if ckpt and f else " | | "
                    print(f"| {s} | {fmt(f)} | {fmt(n)} | {c} | {change} | {be} | {bv} | {fmt(rec(own, 'persistence_last_bar'))} | {fmt(ckpt)} | {paper_style} | {rel_full} |")
                means = {a: float(np.mean([rec(v) for v in arms[a].values()])) if arms[a] else None for a in arms}
                both = sorted(set(arms["full"]) & set(arms["notext"]))
                change = f"{100 * (np.mean([rec(arms['full'][s]) for s in both]) / np.mean([rec(arms['notext'][s]) for s in both]) - 1):+.1f}% over seeds {both}" if both else ""
                mv = " / ".join(f"{np.mean([vali(v) for v in arms[a].values()]):.6f}" if arms[a] else "-" for a in ("full", "notext"))
                print(f"| mean | {fmt(means['full'])} | {fmt(means['notext'])} | {fmt(means['notextcl']) if arms['notextcl'] else 'not run'} | {change} | | | | {mv} | | | | | | | | |")
                gap = max(log_gap(v) for a in ARMS for v in arms[a].values())
                print(f"largest difference between an export and its training log at the best epoch: {gap:.2e}")
