"""Run the locally cached CAMEF encoder matrix without repeating model inference."""

import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from macro_encoder_benchmark import (
    ARCHIVE_HASH, BACKBONES, ENCODERS, archive_texts, encode, evaluate_case,
    forecaster, read_splits, snapshot,
)

ENCODER_REVISIONS = {
    "finbert": "0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031",
    "bge-small": "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a",
}
BACKBONE_REVISIONS = {
    "chronos-2": "29ec3766d36d6f73f0696f85560a422f50e8498c",
    "timesfm-3": "43046b85ec22d584a13f8098c2ed39c889e129c2",
}


def forecast_cache(output, cohorts, cache):
    import torch

    for backbone, revision in BACKBONE_REVISIONS.items():
        predict = None
        for h, splits in cohorts.items():
            file = output / f"{backbone}_{h}_price_forecasts.npz"
            if not file.exists():
                if predict is None:
                    predict = forecaster(backbone, snapshot(BACKBONES[backbone], revision, cache), 16)
                print(f"Forecasting {h} bars with {backbone}", flush=True)
                with torch.inference_mode():
                    forecasts = [predict(x.astype(np.float32), h) for _, x, _ in splits]
                temporary = file.with_suffix(".writing.npz")
                np.savez_compressed(temporary, revision=revision,
                                    **{f"ids{i}": s[0] for i, s in enumerate(splits)},
                                    **{f"forecast{i}": forecast for i, forecast in enumerate(forecasts)})
                temporary.replace(file)
            with np.load(file) as z:
                if (z["revision"].item() != revision
                        or any(not np.array_equal(z[f"ids{i}"], s[0]) for i, s in enumerate(splits))):
                    raise ValueError(f"Price forecast cache does not match this run: {file}")
                forecasts = [z[f"forecast{i}"] for i in range(len(splits))]
            yield backbone, revision, h, forecasts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("runs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".cache/huggingface/hub")
    parser.add_argument("--price-only", action="store_true", help="Prepare price forecasts without encoding documents")
    args = parser.parse_args()
    if args.output.resolve().is_relative_to(args.runs.resolve().parent):
        parser.error("output must be outside the saved evidence")

    import torch

    torch.set_num_threads(4)
    cohorts = {h: list(read_splits(args.runs, h).values()) for h in (35, 70, 140)}
    args.output.mkdir(parents=True, exist_ok=True)
    if args.price_only:
        for _ in forecast_cache(args.output, cohorts, args.cache):
            pass
        return
    all_ids = np.unique(np.concatenate([s[0] for splits in cohorts.values() for s in splits]))
    texts = archive_texts(args.archive, all_ids)
    embeddings = {}
    for name, revision in ENCODER_REVISIONS.items():
        checkpoint = snapshot(ENCODERS[name], revision, args.cache)
        file = args.output / f"{name}_embeddings.npz"
        if not file.exists():
            ordered = np.array(sorted(all_ids, key=lambda event: len(texts[event])))
            print(f"Encoding {len(ordered)} author summaries with {name}", flush=True)
            vectors, truncated = encode([texts[event] for event in ordered], name, checkpoint)
            np.savez_compressed(file, ids=ordered, embeddings=vectors, truncated=truncated,
                                archive_sha256=ARCHIVE_HASH, revision=revision)
        with np.load(file) as z:
            if (set(z["ids"]) != set(all_ids) or len(z["ids"]) != len(all_ids)
                    or z["archive_sha256"].item() != ARCHIVE_HASH or z["revision"].item() != revision
                    or z["embeddings"].shape[0] != len(all_ids) or not np.isfinite(z["embeddings"]).all()):
                raise ValueError(f"Embedding cache does not match this run: {file}")
            embeddings[name] = dict(zip(z["ids"], z["embeddings"], strict=True)), int(z["truncated"].item())

    for backbone, backbone_revision, h, forecasts in forecast_cache(args.output, cohorts, args.cache):
        splits = cohorts[h]
        for encoder, encoder_revision in ENCODER_REVISIONS.items():
            output = args.output / f"{encoder}_{backbone}_{h}"
            if (output / "metrics.json").exists() and (output / "predictions.npz").exists():
                continue
            args_case = SimpleNamespace(
                runs=args.runs, output=output, horizon=h, encoder=encoder,
                encoder_revision=encoder_revision, backbone=backbone,
                backbone_revision=backbone_revision, cached_document_count=len(all_ids),
            )
            vectors, truncated = embeddings[encoder]
            values = np.stack([vectors[event] for s in splits for event in s[0]])
            report = evaluate_case(args_case, splits, values, truncated, forecasts)
            print(json.dumps({"case": output.name, "correct_text": report["test_mse"]["correct_text"],
                              "no_text": report["test_mse"]["no_text"]}), flush=True)


if __name__ == "__main__":
    main()
