import glob
import json
import os
import re

from common import LOGS, RUNS, WORK, lead_table1, load

FULL = {"49d1f55a4c9dceb2c8e81db943545b289bfe9957", "bd54bbf58ad8f2f19bb5a058bab7f202de6228f3", "4bada28d9acfd64466a7474b96b583d53a00fb81"}
NOTEXT = {"2367fe9244c64c479441fc6e7ab0a4235e3a09ff", "ceea3dc4dc4c501b35730e22348ab815fc694868", "5f74f68017a61ab660b384b606f7cad0925819dd"}
NOTEXTCL = {"ffca271a6ac4c667531b605315b6d85f7752a914"}


def parse(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    lines = re.split(r"[\r\n]+", txt)
    run = re.match(r"RUN (.*)", lines[0])
    hdr = dict(kv.split("=", 1) for kv in run.group(1).split())
    launch = None
    epochs = []
    saved = []
    cur = None
    moment = [l for l in lines if l.startswith("MOMENT_INIT")]
    for l in lines:
        if l.startswith("LAUNCH "):
            launch = json.loads(l[7:])
        m = re.match(r"^Epoch: (\d+)/(\d+), loss: (\S+)", l)
        if m:
            cur = {"ep": int(m.group(1)), "of": int(m.group(2))}
            epochs.append(cur)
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
    done = any(l.startswith("DONE ") for l in lines)
    return hdr, launch, epochs, saved, moment, done, txt


def best(epochs):
    b = None
    for e in epochs:
        if b is None or e["vali"] < b["vali"]:
            b = e
    return b


lead = lead_table1()
res = {}
for path in sorted(glob.glob(os.path.join(LOGS, "slurm-t*.out"))):
    name = re.match(r"slurm-(.*)-(\d+)\.out", os.path.basename(path)).group(1)
    hdr, launch, epochs, saved, moment, done, txt = parse(path)
    argv = launch["argv"]
    arg = lambda k: argv[argv.index(k) + 1] if k in argv else None
    L = int(name[1:].split("_")[0])
    arm = name.split("_")[1]
    order = name.split("_")[2]
    seed = int(re.search(r"_s(\d)", name).group(1))
    init = "hf" if "_hf" in name else "stage1"
    shuf = name.endswith("_shuf")
    ep_target = 30 if name.endswith("_e30") else 10
    code = hdr["code"]
    checks = {
        "len": int(hdr["len"]) == L and int(arg("--seq-len")) == L and int(arg("--pred-len")) == L,
        "order": hdr["order"] == order and launch["listdir"] == order,
        "seed": int(hdr["seed"]) == seed and launch["seed"] == seed,
        "init": hdr["init"] == init and ((init == "stage1") == bool(moment)) and ((init == "stage1") == bool(launch["moment_init"])),
        "epochs": int(arg("--epochs")) == ep_target,
        "shuffle": ("--shuffle" in argv) == shuf,
        "code_arm": code in {"full": FULL, "notext": NOTEXT, "notextcl": NOTEXTCL}[arm],
        "outpath": arg("--output-path").endswith(f"/runs/{name}/model"),
        "batch": int(arg("--batch-size")) == 10
    }
    complete = [e for e in epochs if "vali" in e and "test" in e]
    b = best(complete) if complete else None
    row = dict(code=code[:7], checks=checks, n_epochs=len(complete), done=done, best=b["ep"] if b else None, vmin=b["vali"] if b else None, tlog=b["test"] if b else None, last_saved=saved[-1] if saved else None, epochs=complete)
    if name in lead:
        d = load(name)
        row["up"] = d["meta"]["upstream_mse"]
        row["diff"] = abs(row["up"] - row["tlog"])
        row["lead_diff"] = (row["best"] == lead[name]["best"], abs(row["vmin"] - lead[name]["vmin"]), abs(row["tlog"] - lead[name]["tlog"]))
    res[name] = row
    bad = [k for k, v in checks.items() if not v]
    print(f"{name:34s} code={code[:7]} ep={len(complete)}/{ep_target} done={done} best={row['best']} lastsave={row['last_saved']} vmin={row['vmin']} tlog={row['tlog']} export={row.get('up')} diff={row.get('diff')} lead={row.get('lead_diff')} bad={bad}")

json.dump(res, open(os.path.join(WORK, "logs.json"), "w"), indent=1)

print("\nDeterminism, 30-epoch against 10-epoch")
for arm in ("full", "notext"):
    for s in (0, 1, 2):
        e30 = res[f"t35_{arm}_zip_s{s}_stage1_e30"]["epochs"]
        tens = [k for k in res if k.startswith(f"t35_{arm}_zip_s{s}_stage1") and not k.endswith(("_e30", "_shuf"))]
        for k in tens:
            e10 = res[k]["epochs"]
            n = min(len(e30), len(e10))
            same = all(e30[i]["vali"] == e10[i]["vali"] and e30[i]["test"] == e10[i]["test"] for i in range(n))
            maxd = max(max(abs(e30[i]["vali"] - e10[i]["vali"]), abs(e30[i]["test"] - e10[i]["test"])) for i in range(n)) if n else None
            print(f"{arm} s{s}: e30 printed {len(e30)} epochs, {k} has {len(e10)}, compared {n}, exactly equal={same}, max abs diff={maxd}")

print("\nTest MSE over epochs 7 to 10")
for k in ("t35_full_zip_s2_stage1_shuf", "t35_notext_zip_s1_stage1_shuf", "t70_full_zip_s2_stage1_shuf", "t35_full_zip_s1_stage1_shuf", "t35_notext_zip_s0_stage1_shuf", "t140_full_zip_s2_stage1_shuf", "t140_notext_zip_s2_stage1_shuf"):
    t = [e["test"] for e in res[k]["epochs"] if 7 <= e["ep"] <= 10]
    print(k, f"min {min(t):.6f} max {max(t):.6f}", [round(x, 6) for x in t])
print("\nall epochs of shuffled runs")
for k in sorted(res):
    if k.endswith("_shuf"):
        print(k, [(e["ep"], round(e["vali"], 6), round(e["test"], 6)) for e in res[k]["epochs"]])
