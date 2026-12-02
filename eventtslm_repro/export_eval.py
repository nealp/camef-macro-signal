import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

import launch


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int)
    ap.add_argument("--listdir", choices=("native", "sorted", "zip"), required=True)
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seq-len", type=int, required=True)
    ap.add_argument("--pred-len", type=int, required=True)
    ap.add_argument("--series-id", default="SP500")
    ap.add_argument("--bert-model", default="FacebookAI/roberta-base")
    ap.add_argument("--gpt-model", default="openai-community/gpt2")
    ap.add_argument("--moment-model", default="AutonLab/MOMENT-1-large")
    ap.add_argument("--batch-size", type=int, default=10)
    ap.add_argument("--split", choices=("train", "test", "vali"), default="test")
    ap.add_argument("--split-by-time", action="store_true")
    ap.add_argument("--shuffle", action="store_true")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--text-perm", choices=("all", "type"))
    ap.add_argument("--perm-seed", type=int, default=0)
    a = ap.parse_args()
    ckpt = str(Path(a.checkpoint).resolve())
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    launch.setup(a.seed, a.listdir)

    from data.dataloader import event_set
    from model.CAMEF import CAMEF, test as evaluate

    ds = event_set(a.seq_len, a.pred_len, event_id=0, series_id=a.series_id, shuffle=a.shuffle, batch_size=a.batch_size, scale=True, event_dir="data/event", series_dir="data/series", split_by_time=a.split_by_time)
    model = CAMEF(bert=a.bert_model, moment=a.moment_model, gpt=a.gpt_model, seq_len=a.seq_len, pred_len=a.pred_len, d=ds.d, window=500, stride=400, batch_size=a.batch_size)
    model.load_model_combined(ckpt)
    subset = {"train": ds.train_set, "test": ds.test_set, "vali": ds.vali_set}[a.split]
    loader = {"train": ds.train_loader, "test": ds.test_loader, "vali": ds.vali_loader}[a.split]
    if a.limit:
        subset, loader = ds.get_data(subset.list[:a.limit], a.batch_size)
    items = subset.list
    src = np.arange(len(items))
    if a.text_perm:
        rng = np.random.default_rng(a.perm_seed)
        types = np.array([it[5] for it in items])
        groups = [np.arange(len(items))] if a.text_perm == "all" else [np.flatnonzero(types == t) for t in np.unique(types)]
        for g in groups:
            p = rng.permutation(g)
            while (p == g).any():
                p = rng.permutation(g)
            src[g] = p
        subset, loader = ds.get_data([[items[j][0]] + list(it[1:]) for it, j in zip(items, src)], a.batch_size)

    preds = []
    raw = model.predict_batch_contrastive

    def rec(*args, **kw):
        r = raw(*args, **kw)
        preds.append(r[0].detach().cpu().numpy())
        return r

    model.predict_batch_contrastive = rec
    t0 = time.time()
    comb, mse, mae, con = evaluate(model, loader)
    secs = time.time() - t0

    pred = np.concatenate(preds, axis=0)
    ids = np.array([it[0] for it in items])
    etype = np.array([it[5] for it in items])
    seq_raw = np.stack([it[3].numpy().T for it in items])
    tgt_raw = np.stack([it[4].numpy().T for it in items])
    seq_scaled = np.stack([it[6].numpy().T for it in items])
    tgt_scaled = np.stack([it[7].numpy().T for it in items])
    np.savez(out / "pred.npz", ids=ids, text_ids=ids[src], event_type=etype, pred_scaled=pred, target_scaled=tgt_scaled, seq_scaled=seq_scaled, target_raw=tgt_raw, seq_raw=seq_raw, scaler_mean=ds.scaler.mean_, scaler_scale=ds.scaler.scale_)
    peak = torch.cuda.max_memory_allocated() / 2**20 if torch.cuda.is_available() else 0
    meta = {"upstream_mse": mse, "upstream_mae": mae, "upstream_combined": comb, "upstream_contrastive": con, "n": len(items), "n_batches": len(loader), "pred_dtype": str(pred.dtype), "target_dtype": str(tgt_scaled.dtype), "n_train": len(ds.train_set), "n_test": len(ds.test_set), "n_vali": len(ds.vali_set), "eval_seconds": round(secs, 1), "peak_gpu_mib": round(peak, 1), "checkpoint": ckpt, "checkpoint_sha256": sha256(ckpt), "pred_npz_sha256": sha256(out / "pred.npz"), "args": vars(a), **launch.env_info()}
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    print("EXPORT " + json.dumps({k: meta[k] for k in ("upstream_mse", "upstream_mae", "n", "n_batches", "eval_seconds", "peak_gpu_mib")}), flush=True)
