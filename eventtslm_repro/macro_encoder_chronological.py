"""Replay the cached encoder matrix on later dates, excluding FOMC minutes."""

import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from macro_encoder_benchmark import ARCHIVE_HASH, EVENT_ID, evaluate_case
from macro_encoder_matrix import ENCODER_REVISIONS, forecast_cache


def raw_split(runs):
    events = {}
    for name in ("m140_train_zip", "m140_vali_zip", "e140_full_zip"):
        with np.load(runs / name / "eval_test" / "pred.npz") as z:
            for event, context, target in zip(z["ids"], z["seq_raw"], z["target_raw"], strict=True):
                match = EVENT_ID.fullmatch(event)
                if match is None:
                    raise ValueError(f"Malformed event ID: {event}")
                if match[1] == "4":
                    continue
                date = match[2]
                if date in events:
                    _, old_context, old_target = events[date]
                    if not np.array_equal(old_context, context) or not np.array_equal(old_target, target):
                        raise ValueError(f"Conflicting windows for {date}")
                if date not in events or event < events[date][0]:
                    events[date] = (event, context, target)

    def rows(start, end):
        return [events[d] for d in sorted(events) if start <= d < end]

    train = rows("00000000", "20181218")
    validation = rows("20190115", "20211218")
    test = rows("20220115", "99999999")

    def bars(dataset):
        return {tuple(bar) for _, context, target in dataset for array in (context, target) for bar in array.T}

    train_bars, test_bars = bars(train), bars(test)
    if not train_bars.isdisjoint(test_bars):
        raise ValueError("Train and test share at least one raw OHLC row")
    conflict = bars(validation) & (train_bars | test_bars)
    before = len(validation)
    validation = [row for row in validation if not (bars([row]) & conflict)] if conflict else validation
    scale_rows = np.concatenate([array for _, context, target in train for array in (context, target)], axis=1)
    center, scale = scale_rows.mean(axis=1)[None, :, None], scale_rows.std(axis=1)[None, :, None]
    splits = []
    for dataset in (train, validation, test):
        ids, context, target = map(np.stack, zip(*dataset, strict=True))
        splits.append((ids, (context - center) / scale, (target - center) / scale))
    return splits, before - len(validation)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path)
    parser.add_argument("matrix", type=Path, help="Completed README matrix directory containing encoder embeddings")
    parser.add_argument("--cache", type=Path, default=Path.home() / ".cache/huggingface/hub")
    args = parser.parse_args()
    if args.matrix.resolve().is_relative_to(args.runs.resolve().parent):
        parser.error("matrix outputs must be outside saved evidence")

    import torch

    torch.set_num_threads(4)
    splits, removed = raw_split(args.runs)
    output = args.matrix / "chronological_non_fomc"
    output.mkdir(exist_ok=True)
    all_ids = np.concatenate([s[0] for s in splits])
    encoders = {}
    for encoder, revision in ENCODER_REVISIONS.items():
        with np.load(args.matrix / f"{encoder}_embeddings.npz") as z:
            if z["archive_sha256"].item() != ARCHIVE_HASH or z["revision"].item() != revision:
                raise ValueError("Embedding cache provenance does not match")
            lookup = dict(zip(z["ids"], z["embeddings"], strict=True))
            encoders[encoder] = np.stack([lookup[event] for event in all_ids]), int(z["truncated"].item())
    for backbone, revision, h, forecasts in forecast_cache(output, {140: splits}, args.cache):
        for encoder, (vectors, truncated) in encoders.items():
            dest = output / f"{encoder}_{backbone}_{h}"
            if (dest / "metrics.json").exists() and (dest / "predictions.npz").exists():
                continue
            case = SimpleNamespace(
                output=dest, runs=args.runs, horizon=h, encoder=encoder,
                encoder_revision=ENCODER_REVISIONS[encoder], backbone=backbone, backbone_revision=revision,
                cached_document_count=1527,
            )
            meta = {
                "split": "Chronological date-grouped holdout, FOMC excluded",
                "split_limitations": "Original retrospective summaries; other documents' availability at forecast time is unverified.",
                "validation_windows_removed_for_ohlc_match": removed,
                "date_ranges": [[s[0][0].split("/")[3][:8], s[0][-1].split("/")[3][:8]] for s in splits],
            }
            report = evaluate_case(case, splits, vectors, truncated, forecasts, metadata=meta)
            print(json.dumps({"case": dest.name, "correct_text": report["test_mse"]["correct_text"],
                              "no_text": report["test_mse"]["no_text"]}), flush=True)


if __name__ == "__main__":
    main()
