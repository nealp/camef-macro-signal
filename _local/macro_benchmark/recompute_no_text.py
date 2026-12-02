import json
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
import torch

sys.path.insert(0, str(Path.cwd() / "eventtslm_repro"))
from macro_price_benchmark import forecaster
from recompute import score

torch.set_num_threads(4)
runs = Path("_local/evidence/runs")
out = Path("_local/macro_benchmark")
cache = Path.home() / ".cache/huggingface/hub"
checkpoints = {
    "chronos-2": cache / "models--amazon--chronos-2/snapshots/29ec3766d36d6f73f0696f85560a422f50e8498c",
    "timesfm-3": cache / "models--google--timesfm-3.0-pytorch/snapshots/43046b85ec22d584a13f8098c2ed39c889e129c2",
}
alphas = (0.01, 0.1, 1., 10., 100., 1000.)

def data(horizon, split):
    run = f"e{horizon}_full_zip" if split == "test" else f"m{horizon}_{split}_zip"
    with np.load(runs / run / "eval_test/pred.npz") as z:
        return z["ids"], z["seq_scaled"], z["target_scaled"], z["scaler_mean"], z["scaler_scale"]

def features(context, forecast):
    changes = np.diff(context, axis=-1)
    previous = context[:, :, -1]
    return np.concatenate([
        previous - context[:, :, 0],
        previous - context[:, :, -5],
        changes.std(axis=-1),
        forecast[:, :, 0] - previous,
        forecast[:, :, -1] - previous,
        forecast.mean(axis=-1) - previous,
    ], axis=1)

for name, checkpoint in checkpoints.items():
    predict = forecaster(name, checkpoint, 16)
    for h in (35, 70, 140):
        start = perf_counter()
        ids, x, y, mu, sd = data(h, "train")
        vids, vx, vy, vmu, vsd = data(h, "vali")
        tids, tx, ty, tmu, tsd = data(h, "test")
        assert len(set(ids) & set(tids)) == len(set(vids) & set(tids)) == len(set(ids) & set(vids)) == 0
        assert np.array_equal(mu, vmu) and np.array_equal(mu, tmu)
        assert np.array_equal(sd, vsd) and np.array_equal(sd, tsd)
        with torch.inference_mode():
            train = predict(x.astype(np.float32), h)
            validation = predict(vx.astype(np.float32), h)
        with np.load(out / name / f"{h}.npz") as test_export:
            assert np.array_equal(tids, test_export["ids"])
            test = test_export["pred_scaled"]
        assert train.shape == y.shape and validation.shape == vy.shape
        assert np.isfinite(train).all() and np.isfinite(validation).all()
        X = features(x, train)
        V = features(vx, validation)
        T = features(tx, test)
        center = X.mean(axis=0)
        scale = X.std(axis=0)
        scale[scale == 0] = 1
        X, V, T = ((value - center) / scale for value in (X, V, T))
        residual = (y - train).reshape(len(x), -1)
        intercept = residual.mean(axis=0)
        gram = X.T @ X
        rhs = X.T @ (residual - intercept)
        candidates = []
        for alpha in alphas:
            coefficient = np.linalg.solve(gram + alpha * np.eye(gram.shape[0]), rhs)
            val_pred = validation + (V @ coefficient + intercept).reshape(vy.shape)
            candidates.append((score(val_pred, vy, 10)["mse_batch_mean"], alpha, coefficient))
        val_mse, alpha, coefficient = min(candidates, key=lambda candidate: candidate[0])
        corrected = test + (T @ coefficient + intercept).reshape(ty.shape)
        metrics = {
            "model": name,
            "horizon": h,
            "alpha_selected_on_validation": alpha,
            "validation_mse": val_mse,
            "raw_validation_mse": score(validation, vy, 10)["mse_batch_mean"],
            "test": score(corrected, ty, 10),
            "raw_test": score(test, ty, 10),
            "seconds": perf_counter() - start,
        }
        output = out / name / f"{h}_no_text_calibrated.json"
        output.write_text(json.dumps(metrics, indent=2) + "\n")
        np.savez_compressed(out / name / f"{h}_no_text_calibrated.npz", ids=tids, pred_scaled=corrected)
        print(name, h, json.dumps(metrics), flush=True)
