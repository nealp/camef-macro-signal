import csv
import hashlib
import json
import os
import re

import numpy as np

ROOT = r"D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local"
RUNS = os.path.join(ROOT, "evidence", "runs")
LOGS = os.path.join(ROOT, "evidence", "logs")
HERE = os.path.dirname(os.path.abspath(__file__))
split = json.load(open(os.path.join(HERE, "split_rebuild.json")))

ckpt_sha = {35: "bd458867a02ad95e3a69634db5b1ec1ca176360e6e92b1e4f47f368ebb0b0165", 70: "2743f4e6767983c6f2d85317f329c2921a14c73fcffdd8301594b6dca6013d45", 140: "05248bff4f09f1ef0fbe649c6633d9d502c00dd0cdbab3dbee7f342fdbc8d95c"}
paper_mse = {35: 0.00048860, 70: 0.00064780, 140: 0.0010756}
paper_mae = {35: 0.0154050, 70: 0.0178691, 140: 0.0210284}

vals = []
with open(os.path.join(ROOT, "data", "series", "SP500.csv"), newline="") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        vals.append([float(x) for x in row[2:]])
vals = np.array(vals, dtype=np.float64)


def batch_mean(err, bs=10):
    per_ex = err.reshape(len(err), -1)
    means = [per_ex[i:i + bs].mean() for i in range(0, len(per_ex), bs)]
    return float(np.mean(means)), len(means)


out = {}
for run in ["e35_full_zip", "e35_full_sorted", "e70_full_zip", "e70_full_sorted", "e140_full_zip", "e140_full_sorted"]:
    L = int(re.match(r"e(\d+)_", run).group(1))
    order = run.split("_")[-1]
    d = os.path.join(RUNS, run, "eval_test")
    meta = json.load(open(os.path.join(d, "meta.json")))
    rec = json.load(open(os.path.join(d, "recomputed.json")))
    raw = open(os.path.join(d, "pred.npz"), "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    z = np.load(os.path.join(d, "pred.npz"), allow_pickle=False)
    ids = z["ids"]
    et = z["event_type"]
    p = z["pred_scaled"].astype(np.float64)
    t = z["target_scaled"]
    s = z["seq_scaled"]
    tr = z["target_raw"]
    sr = z["seq_raw"]
    mu = z["scaler_mean"]
    sc = z["scaler_scale"]
    sp = split[f"{order}_{L}"]
    o = {"L": L, "order": order}

    logf = [f for f in os.listdir(LOGS) if f.startswith(f"slurm-{run}-")]
    txt = open(os.path.join(LOGS, logf[0]), encoding="utf-8", errors="replace").read()
    m = re.findall(r"Evaluation results: Combined=([^,]+), MSE=([^,]+), MAE=([^,]+),", txt)
    o["log_file"] = logf[0]
    o["log_eval_lines"] = len(m)
    o["log_mse"] = float(m[0][1])
    o["log_mae"] = float(m[0][2])
    o["log_mse_str"] = m[0][1]
    o["log_mae_str"] = m[0][2]
    o["meta_mse"] = meta["upstream_mse"]
    o["meta_mae"] = meta["upstream_mae"]
    o["meta_args_ok"] = meta["args"]["listdir"] == order and meta["args"]["seq_len"] == L and meta["args"]["pred_len"] == L and f"Len{L}/" in meta["args"]["checkpoint"] and meta["args"]["batch_size"] == 10 and meta["args"]["split"] == "test" and not meta["args"]["split_by_time"] and meta["args"]["limit"] is None
    o["ckpt_sha_ok"] = meta["checkpoint_sha256"] == ckpt_sha[L]
    o["npz_sha_ok"] = meta["pred_npz_sha256"] == sha
    o["meta_counts"] = [meta["n"], meta["n_batches"], meta["n_train"], meta["n_test"], meta["n_vali"]]
    o["recomputed_json"] = rec["model"]
    o["recomputed_persist"] = rec["persistence_last_bar"]

    o["shapes"] = {k: list(z[k].shape) for k in z.files}
    o["finite"] = all(bool(np.isfinite(a).all()) for a in [p, t, s, tr, sr, mu, sc])
    o["dup_ids"] = len(ids) - len(set(ids.tolist()))
    flat_t = t.reshape(len(t), -1)
    uniq = {}
    for i, row in enumerate(flat_t):
        uniq.setdefault(row.tobytes(), []).append(i)
    groups = [g for g in uniq.values() if len(g) > 1]
    o["dup_target_groups"] = len(groups)
    o["dup_target_examples"] = sum(len(g) for g in groups)
    o["type_counts"] = {k: int((et == k).sum()) for k in sorted(set(et.tolist()))}
    o["type_matches_path"] = all(i.split("/")[2] == e for i, e in zip(ids.tolist(), et.tolist()))

    se = (p - t) ** 2
    ae = np.abs(p - t)
    o["mse_batch"], o["n_batches"] = batch_mean(se)
    o["mae_batch"], _ = batch_mean(ae)
    o["mse_example"] = float(se.mean())
    o["mae_example"] = float(ae.mean())
    pers = np.repeat(s[:, :, -1:], L, axis=2)
    o["persist_mse_batch"], _ = batch_mean((pers - t) ** 2)
    o["persist_mae_batch"], _ = batch_mean(np.abs(pers - t))
    o["persist_mse_example"] = float(((pers - t) ** 2).mean())
    o["persist_mae_example"] = float(np.abs(pers - t).mean())
    o["paper_pct_below_mse"] = 100 * (paper_mse[L] - o["mse_batch"]) / paper_mse[L]
    o["paper_pct_below_mae"] = 100 * (paper_mae[L] - o["mae_batch"]) / paper_mae[L]
    o["mse_5dec_round"] = round(o["mse_batch"], 5)
    o["mse_5dec_trunc"] = np.floor(o["mse_batch"] * 1e5) / 1e5

    o["max_abs_target_scaled_vs_formula"] = float(np.abs(t - (tr - mu[None, :, None]) / sc[None, :, None]).max())
    o["max_abs_seq_scaled_vs_formula"] = float(np.abs(s - (sr - mu[None, :, None]) / sc[None, :, None]).max())
    o["max_abs_target_scaled_vs_wrong_inverse"] = float(np.abs(t - (tr * sc[None, :, None] + mu[None, :, None])).max())

    o["scaler_mean_diff"] = (mu - np.array(sp["scaler_mean"])).tolist()
    o["scaler_scale_diff"] = (sc - np.array(sp["scaler_scale"])).tolist()
    o["scaler_mean"] = mu.tolist()
    o["scaler_scale"] = sc.tolist()

    mine = sp["test_ids"]
    got = ids.tolist()
    o["ids_same_position"] = sum(a == b for a, b in zip(mine, got))
    o["ids_same_set"] = len(set(mine) & set(got))
    o["ids_len"] = [len(mine), len(got)]
    origins = sp["test_origins"]
    seq_ok = 0
    tgt_ok = 0
    seq_max = 0.0
    tgt_max = 0.0
    for k, oi in enumerate(origins):
        a = vals[oi - L + 1:oi + 1].T
        b = vals[oi + 1:oi + L + 1].T
        if k < len(sr):
            seq_max = max(seq_max, float(np.abs(sr[k] - a).max()))
            tgt_max = max(tgt_max, float(np.abs(tr[k] - b).max()))
            seq_ok += bool((sr[k] == a).all())
            tgt_ok += bool((tr[k] == b).all())
    o["raw_seq_exact_rows"] = seq_ok
    o["raw_tgt_exact_rows"] = tgt_ok
    o["raw_seq_maxdiff"] = seq_max
    o["raw_tgt_maxdiff"] = tgt_max
    out[run] = o

json.dump(out, open(os.path.join(HERE, "check_runs.json"), "w"), indent=1)
for run, o in out.items():
    print("==", run)
    for k, v in o.items():
        if k in ("recomputed_json", "recomputed_persist"):
            continue
        print("  ", k, v)
    print("   recomputed.json model", o["recomputed_json"])
    print("   recomputed.json persist", o["recomputed_persist"])
