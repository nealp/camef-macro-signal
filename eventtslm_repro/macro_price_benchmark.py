"""Score cached price-only foundation models on the CAMEF README test split."""

import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np

from recompute import score


def forecaster(model, checkpoint, batch_size):
    if model == "chronos-2":
        from chronos import Chronos2Pipeline

        pipeline = Chronos2Pipeline.from_pretrained(
            str(checkpoint), device_map="cpu", local_files_only=True
        )

        def predict(context, horizon):
            quantiles, _ = pipeline.predict_quantiles(
                [{"target": window} for window in context],
                prediction_length=horizon,
                quantile_levels=[0.5],
                batch_size=batch_size * context.shape[1],
                cross_learning=False,
            )
            return np.stack([forecast[..., 0].cpu().numpy() for forecast in quantiles])

    else:
        from timesfm3.torch.timesfm3_forecaster import TimesFM3Forecaster

        pipeline = TimesFM3Forecaster.from_pretrained(
            str(checkpoint), device="cpu", local_files_only=True,
            per_core_batch_size=batch_size,
        )

        def predict(context, horizon):
            outputs = pipeline.predict_batch(list(context), horizon)
            return np.stack([output.forecast for output in outputs])

    return predict


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("model", choices=("chronos-2", "timesfm-3"))
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--horizons", type=int, nargs="+", choices=(35, 70, 140), default=[35, 70, 140])
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()
    if not args.checkpoint.is_dir():
        parser.error("checkpoint must be a local snapshot directory")
    if args.batch_size < 1:
        parser.error("batch size must be positive")
    if args.out.resolve().is_relative_to(args.runs.resolve().parent):
        parser.error("output must be outside the saved evidence directory")

    import torch

    torch.set_num_threads(4)
    args.out.mkdir(parents=True, exist_ok=False)
    start = perf_counter()
    predict = forecaster(args.model, args.checkpoint, args.batch_size)
    print(f"{args.model} loaded in {perf_counter() - start:.2f}s", flush=True)
    for horizon in args.horizons:
        path = args.runs / f"e{horizon}_full_zip" / "eval_test" / "pred.npz"
        with np.load(path) as data:
            ids = data["ids"]
            context = data["seq_scaled"]
            target = data["target_scaled"]
            original = data["pred_scaled"]

        start = perf_counter()
        with torch.inference_mode():
            prediction = predict(context.astype(np.float32), horizon)
        seconds = perf_counter() - start
        if prediction.shape != target.shape or not np.isfinite(prediction).all():
            raise ValueError(f"{args.model} produced invalid forecasts at {horizon} bars")

        persistence = np.broadcast_to(context[:, :, -1:], target.shape)
        report = {
            "model": args.model,
            "checkpoint_revision": args.checkpoint.resolve().name,
            "horizon": horizon,
            "inference_seconds": seconds,
            "scores": {
                "price_only": score(prediction, target, 10),
                "repeat_last_bar": score(persistence, target, 10),
                "released_camef": score(original, target, 10),
            },
        }
        np.savez_compressed(args.out / f"{horizon}.npz", ids=ids, pred_scaled=prediction)
        (args.out / f"{horizon}.json").write_text(json.dumps(report, indent=2) + "\n")
        print(horizon, f"{seconds:.2f}s", {name: values["mse_batch_mean"] for name, values in report["scores"].items()}, flush=True)


if __name__ == "__main__":
    main()
