import json
import os
import random

import numpy as np

from common import DATA, RUNS, WORK, date_of, load

raw = np.loadtxt(os.path.join(DATA, "series", "SP500.csv"), delimiter=",", skiprows=1, usecols=(1, 2, 3, 4, 5))
dates = raw[:, 0].astype(np.int64).tolist()
vals = raw[:, 1:]
order = json.load(open(os.path.join(DATA, "zip_order.json")))
splits = json.load(open(os.path.join(RUNS, "shuffled_splits.json")))


def b_search(date, dates):
    i, j = 0, len(dates) - 1
    while i <= j:
        mid = (i + j) // 2
        if mid >= len(dates) - 1:
            break
        if date >= dates[mid] and date < dates[mid + 1]:
            return mid
        if date < dates[mid]:
            j = mid - 1
        if date >= dates[mid + 1]:
            i = mid + 1
    return -1


def events():
    out = []
    for t in order["event"]:
        for folder in order[f"event/{t}"]:
            for f in order[f"event/{t}/{folder}"]:
                if f.endswith("txt_full_summary.txt"):
                    out.append((t, f.split(".")[0], f"data/event/{t}/{folder}/{f}"))
    return out


def examples(L):
    calls = 0
    data = []
    for t, d, path in events():
        stamp = int(d + "083000")
        if not (stamp > dates[0] and stamp < dates[-1]):
            continue
        calls += 1
        i = b_search(stamp, dates)
        if i < L - 1 or i + L - 1 > len(dates):
            continue
        data.append((path, i))
    return data, calls


def randbelow(rng, n):
    k = n.bit_length()
    r = rng.getrandbits(k)
    while r >= n:
        r = rng.getrandbits(k)
    return r


def my_shuffle(rng, x):
    for i in reversed(range(1, len(x))):
        j = randbelow(rng, i + 1)
        x[i], x[j] = x[j], x[i]


def rebuild(L, seed, lib):
    data, calls = examples(L)
    rng = random.Random(seed)
    sh = rng.shuffle if lib else (lambda x: my_shuffle(rng, x))
    for _ in range(calls):
        sh(list(range(5)))
    data = list(data)
    sh(data)
    n = len(data)
    a, b = int(0.6 * n), int(0.8 * n)
    return {"train": data[:a], "test": data[a:b], "vali": data[b:]}, calls


def scaler(rows, L):
    x = np.concatenate([np.concatenate([vals[i - L + 1:i + 1], vals[i + 1:i + L + 1]]) for i in rows])
    return x.mean(axis=0), x.std(axis=0)


idx = {}
for L in (35, 70, 140):
    data, calls = examples(L)
    idx[L] = dict(data)
    readme = {"train": load(f"m{L}_train_zip")["ids"], "test": load(f"e{L}_full_zip")["ids"], "vali": load(f"m{L}_vali_zip")["ids"]}
    allids = [p for p, _ in data]
    print(f"L={L}: {len(data)} examples, {calls} negative-sampling calls, README export order equals unshuffled list: {list(np.concatenate([readme['train'], readme['test'], readme['vali']])) == allids}")
    for s in (0, 1, 2):
        js = splits[f"{L}_{s}"]
        sets = {k: set(v) for k, v in js.items()}
        disjoint = not (sets["train"] & sets["test"] or sets["train"] & sets["vali"] or sets["test"] & sets["vali"])
        cover = (sets["train"] | sets["test"] | sets["vali"]) == set(allids)
        sizes = {k: len(v) for k, v in js.items()}
        tst = js["test"]
        full = load(f"t{L}_full_zip_s{s}_stage1_shuf")
        nt = load(f"t{L}_notext_zip_s{s}_stage1_shuf")
        rel = load(f"e{L}_full_zip_shuf_s{s}")
        same = all(list(x["ids"]) == tst for x in (full, nt, rel))
        for nm in ("t{L}_full_zip_s{s}_stage1_shuf", "t{L}_notext_zip_s{s}_stage1_shuf", "e{L}_full_zip_shuf_s{s}"):
            m = load(nm.format(L=L, s=s))["meta"]["args"]
            assert m["shuffle"] is True and m["seed"] == s and m["listdir"] == "zip", nm
        mu, sd = scaler([idx[L][p] for p in js["train"]], L)
        dmu = max(np.abs(mu - x["scaler_mean"]).max() for x in (full, nt, rel))
        dsd = max(np.abs(sd - x["scaler_scale"]).max() for x in (full, nt, rel))
        mine_lib, _ = rebuild(L, s, True)
        mine_own, _ = rebuild(L, s, False)
        eq_lib = all([p for p, _ in mine_lib[k]] == js[k] for k in js)
        eq_own = all([p for p, _ in mine_own[k]] == js[k] for k in js)
        print(f"  seed {s}: sizes {sizes} disjoint {disjoint} cover {cover} export ids == json test (3 runs) {same} scaler max abs diff mean {dmu:.2e} scale {dsd:.2e} rebuild equals json: random.shuffle {eq_lib}, own Fisher-Yates {eq_own}")
    tests = [set(splits[f"{L}_{s}"]["test"]) for s in (0, 1, 2)]
    print(f"  test-set overlaps between seeds: 0-1 {len(tests[0] & tests[1])}, 0-2 {len(tests[0] & tests[2])}, 1-2 {len(tests[1] & tests[2])}")
    mu, sd = scaler([idx[L][p] for p in readme["train"]], L)
    print(f"  README scaler from m{L}_train_zip ids: max abs diff mean {np.abs(mu - load(f'e{L}_full_zip')['scaler_mean']).max():.2e} scale {np.abs(sd - load(f'e{L}_full_zip')['scaler_scale']).max():.2e}")

for L in (35, 70):
    print(f"35 and 70 share splits for seed s: {[splits[f'35_{s}'] == splits[f'70_{s}'] for s in (0, 1, 2)]}")
    break

print("\nraw windows against SP500.csv")
worst = 0.0
for r in sorted(os.listdir(RUNS)):
    if not os.path.exists(os.path.join(RUNS, r, "eval_test", "pred.npz")):
        continue
    d = load(r)
    L = d["target_raw"].shape[2]
    for k, p in enumerate(d["ids"]):
        i = idx[L][str(p)]
        worst = max(worst, np.abs(vals[i + 1:i + L + 1].T - d["target_raw"][k]).max(), np.abs(vals[i - L + 1:i + 1].T - d["seq_raw"][k]).max())
    ts = (d["target_raw"] - d["scaler_mean"][None, :, None]) / d["scaler_scale"][None, :, None]
    worst_s = np.abs(ts - d["target_scaled"]).max()
    if worst_s > 1e-9:
        print(r, "scaled target mismatch", worst_s)
print("largest abs diff of raw input or target against the csv over all exports:", worst)
