import json
import sys
from pathlib import Path

import numpy as np


def batch_mean(err, bs):
    per_batch = [err[i:i + bs].mean() for i in range(0, len(err), bs)]
    return float(np.mean(per_batch)), len(per_batch)


def score(pred, tgt, bs):
    d = pred.astype(np.float64) - tgt.astype(np.float64)
    mse_b, nb = batch_mean(d ** 2, bs)
    mae_b, _ = batch_mean(np.abs(d), bs)
    return {"mse_batch_mean": mse_b, "mae_batch_mean": mae_b, "mse_example_mean": float((d ** 2).mean()), "mae_example_mean": float(np.abs(d).mean()), "n": int(len(d)), "n_batches": nb}


if __name__ == "__main__":
    run = Path(sys.argv[1])
    z = np.load(run / "pred.npz")
    meta = json.loads((run / "meta.json").read_text())
    bs = meta["args"]["batch_size"]
    pred, tgt, seq = z["pred_scaled"], z["target_scaled"], z["seq_scaled"]
    res = {"model": score(pred, tgt, bs)}
    last = np.repeat(seq[:, :, -1:], tgt.shape[2], axis=2)
    res["persistence_last_bar"] = score(last, tgt, bs)
    res["upstream_mse"] = meta["upstream_mse"]
    res["upstream_mae"] = meta["upstream_mae"]
    res["abs_diff_mse_vs_upstream"] = abs(res["model"]["mse_batch_mean"] - meta["upstream_mse"])
    res["abs_diff_mae_vs_upstream"] = abs(res["model"]["mae_batch_mean"] - meta["upstream_mae"])
    res["shapes"] = {"pred": list(pred.shape), "target": list(tgt.shape), "seq": list(seq.shape)}
    by_type = {}
    for t in sorted(set(z["event_type"].tolist())):
        m = z["event_type"] == t
        d = pred[m].astype(np.float64) - tgt[m].astype(np.float64)
        by_type[t] = {"n": int(m.sum()), "mse_example_mean": float((d ** 2).mean())}
    res["by_event_type"] = by_type
    (run / "recomputed.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
