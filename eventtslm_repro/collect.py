import glob
import json
import os
import re
import sys

root = sys.argv[1]
EPOCH = re.compile(r"Vali Combined Loss: \S+, Vali MSE Loss: (\S+), Vali MAE Loss: (\S+), Vali Contrastive Loss: \S+\s+Test Combined loss: \S+, Test MSE Loss: (\S+), Test MAE Loss: (\S+), Test Contrastive Loss")
BEST = re.compile(r"Saving Best Model @ iter(\d+)")
README = re.compile(r"Evaluation results: Combined=\S+, MSE=(\S+), MAE=(\S+), Contrastive")
DONE = re.compile(r'DONE (\{.*\})')
RUN = re.compile(r"RUN mode=(\S+) len=(\S+) order=(\S+) seed=(\S*) init=(\S*) code=(\S+) host=(\S+) start=(\S+)")

rows = []
for run in sorted(glob.glob(os.path.join(root, "runs", "*"))):
    if not os.path.isdir(run):
        continue
    name = os.path.basename(run)
    logs = sorted(glob.glob(os.path.join(root, "logs", f"slurm-{name}-*.out")))
    text = open(logs[-1], errors="replace").read() if logs else ""
    row = {"name": name, "log": os.path.basename(logs[-1]) if logs else None}
    m = RUN.search(text)
    if m:
        row.update(dict(zip(("mode", "len", "order", "seed", "init", "code", "host", "start"), m.groups())))
    epochs = [[float(x.rstrip(",")) for x in g] for g in EPOCH.findall(text)]
    if epochs:
        row["epochs"] = [{"vali_mse": e[0], "vali_mae": e[1], "test_mse": e[2], "test_mae": e[3]} for e in epochs]
        row["best_epoch"] = [int(x) for x in BEST.findall(text)][-1] if BEST.search(text) else None
    m = README.search(text)
    if m:
        row["readme_mse"], row["readme_mae"] = float(m.group(1).rstrip(",")), float(m.group(2).rstrip(","))
    row["done"] = [json.loads(x) for x in DONE.findall(text)]
    row["ended"] = "END " in text
    for f in ("meta.json", "recomputed.json"):
        p = os.path.join(run, "eval_test", f)
        if os.path.exists(p):
            row[f[:-5]] = json.load(open(p))
    rows.append(row)

json.dump(rows, open(os.path.join(root, "runs", "summary.json"), "w"), indent=1)
for r in rows:
    rc = r.get("recomputed", {})
    model = rc.get("model", {})
    print(r["name"], "epochs_done", len(r.get("epochs", [])), "best_epoch", r.get("best_epoch"), "readme_mse", r.get("readme_mse"), "export_mse", r.get("meta", {}).get("upstream_mse"), "example_mean_mse", model.get("mse_example_mean"), "ended", r["ended"])
