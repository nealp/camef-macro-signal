"""Compare frozen text encoders on CAMEF's verified archive and README split."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from macro_price_benchmark import forecaster
from recompute import score

ARCHIVE_HASH = "1ed2278b9ebc1fe1954af15d305168e0ac7f7b21db3bff0803d89c93cee6c545"
ARCHIVE_PREFIX = "dataset/events/processed_events_and_counterfactuals/"
EVENT_ID = re.compile(r"data/event/([1-6])/(\d{8})\.txt/\2\.txt_full_summary\.txt")
ENCODERS = {
    "finbert": "ProsusAI/finbert",
    "bge-small": "BAAI/bge-small-en-v1.5",
    "bge-m3": "BAAI/bge-m3",
    "qwen3": "Qwen/Qwen3-Embedding-0.6B",
}
BACKBONES = {"chronos-2": "amazon/chronos-2", "timesfm-3": "google/timesfm-3.0-pytorch"}
ALPHAS = (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)


def archive_texts(path, ids):
    """Require the pinned author archive and an exact one-to-one summary join."""
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != ARCHIVE_HASH:
        raise ValueError(f"Archive SHA-256 is {digest}, expected {ARCHIVE_HASH}")
    with ZipFile(path) as archive:
        wanted = {event: ARCHIVE_PREFIX + event.removeprefix("data/event/") for event in ids}
        if any(EVENT_ID.fullmatch(event) is None for event in wanted):
            raise ValueError("Saved event ID does not identify an author summary")
        members = archive.namelist()
        if len(set(members)) != len(members):
            raise ValueError("Archive contains duplicate member names")
        texts = {event: archive.read(member).decode("utf-8-sig").strip()
                 for event, member in wanted.items()}
        if any(not document for document in texts.values()):
            raise ValueError("At least one author summary is empty")
        return texts


def read_splits(runs, horizon):
    splits = {}
    for split, name in (
        ("train", f"m{horizon}_train_zip"),
        ("validation", f"m{horizon}_vali_zip"),
        ("test", f"e{horizon}_full_zip"),
    ):
        with np.load(runs / name / "eval_test" / "pred.npz") as z:
            ids = z["ids"]
            if len(set(ids)) != len(ids) or any(set(ids).intersection(s[0]) for s in splits.values()):
                raise ValueError(f"Duplicate event IDs in {split} or across splits")
            for event, group in zip(ids, z["event_type"], strict=True):
                match = EVENT_ID.fullmatch(event)
                if match is None or match[1] != group:
                    raise ValueError(f"Unexpected event type or summary path: {event}")
            splits[split] = (ids, z["seq_scaled"], z["target_scaled"])
            scaler = np.stack((z["scaler_mean"], z["scaler_scale"]))
            if split == "train":
                train_scaler = scaler
            elif not np.array_equal(scaler, train_scaler):
                raise ValueError(f"{split} used a different scaler")
    return splits


def encode(documents, model_name, snapshot):
    import torch
    from transformers import AutoModel, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(snapshot, local_files_only=True, padding_side="right")
    model = AutoModel.from_pretrained(snapshot, local_files_only=True).eval()
    vectors, truncated = [], 0
    for start in range(0, len(documents), 16):
        batch = documents[start:start + 16]
        lengths = tokenizer(batch, return_length=True, verbose=False)["length"]
        truncated += sum(length > 512 for length in lengths)
        inputs = tokenizer(batch, padding=True, truncation=True, max_length=512, return_tensors="pt")
        with torch.inference_mode():
            hidden = model(**inputs).last_hidden_state
            mask = inputs["attention_mask"]
            if model_name == "finbert":
                pooled = (hidden * mask.unsqueeze(-1)).sum(1) / mask.sum(1, keepdim=True)
            elif model_name == "qwen3":
                pooled = hidden[torch.arange(len(batch)), mask.sum(1) - 1]
            else:
                pooled = hidden[:, 0]
            vectors.append(torch.nn.functional.normalize(pooled, dim=1).cpu().numpy())
    return np.concatenate(vectors).astype(np.float64), truncated


def price_features(context, forecast):
    previous = context[:, :, -1]
    return np.concatenate((
        previous - context[:, :, 0],
        previous - context[:, :, -5],
        np.diff(context, axis=-1).std(axis=-1),
        forecast[:, :, 0] - previous,
        forecast[:, :, -1] - previous,
        forecast.mean(axis=-1) - previous,
    ), axis=1)


def fit_head(train, validation, price_forecasts, targets, batch_size=10):
    center, scale = train.mean(axis=0), train.std(axis=0)
    scale[scale == 0] = 1
    x, v = (train - center) / scale, (validation - center) / scale
    residual = (targets[0] - price_forecasts[0]).reshape(len(x), -1)
    intercept = residual.mean(axis=0)
    gram, rhs = x.T @ x, x.T @ (residual - intercept)
    best = None
    for alpha in ALPHAS:
        coefficient = np.linalg.solve(gram + alpha * np.eye(gram.shape[0]), rhs)
        forecast = price_forecasts[1] + (v @ coefficient + intercept).reshape(targets[1].shape)
        mse = score(forecast, targets[1], batch_size)["mse_batch_mean"]
        if best is None or mse < best[0]:
            best = mse, alpha, coefficient

    def apply(features, forecast):
        return forecast + (((features - center) / scale) @ best[2] + intercept).reshape(forecast.shape)

    return apply, best[:2]


def wrong_text(ids, seed):
    """Shuffle within type and two-year blocks where no date stays fixed."""
    rng = np.random.default_rng(seed)
    labels = [EVENT_ID.fullmatch(event).groups() for event in ids]
    types, dates = map(np.array, zip(*labels, strict=True))
    years = np.array([int(d[:4]) for d in dates])
    donor = np.arange(len(ids))
    for kind in np.unique(types):
        group = np.flatnonzero(types == kind)
        blocks = [group[(years[group] // 2) == period] for period in np.unique(years[group] // 2)]
        while len(blocks) > 1:
            singleton = next((i for i, block in enumerate(blocks) if len(set(dates[block])) < 2), None)
            if singleton is None:
                break
            neighbors = [i for i in (singleton - 1, singleton + 1) if 0 <= i < len(blocks)]
            nearest = min(neighbors, key=lambda i: abs(years[blocks[i]].mean() - years[blocks[singleton]].mean()))
            left, right = sorted((singleton, nearest))
            blocks[left] = np.concatenate((blocks[left], blocks.pop(right)))
        for block in blocks:
            for _ in range(1000):
                order = rng.permutation(block)
                if np.all(dates[block] != dates[order]):
                    donor[block] = order
                    break
            else:
                raise ValueError(f"Could not swap every type {kind} test date")
    return donor


def snapshot(repo, revision, cache):
    if re.fullmatch(r"[0-9a-f]{40}", revision) is None:
        raise ValueError(f"Use an explicit 40-character checkpoint revision for {repo}")
    path = cache / ("models--" + repo.replace("/", "--")) / "snapshots" / revision
    if not path.is_dir():
        raise FileNotFoundError(path)
    return path


def camef_reference(runs, horizon, ids, target):
    names = {"released_camef": [f"e{horizon}_full_zip"]}
    for arm in ("full", "notext"):
        names[f"camef_{arm}_30_epoch_seed_mean"] = [
            f"t{horizon}_{arm}_zip_s{seed}_stage1_e30" for seed in range(3)
        ]
    output = {}
    for label, run_names in names.items():
        scores = []
        for name in run_names:
            with np.load(runs / name / "eval_test" / "pred.npz") as saved:
                if not np.array_equal(ids, saved["ids"]) or not np.array_equal(target, saved["target_scaled"]):
                    raise ValueError(f"CAMEF reference does not align: {name}")
                scores.append(score(saved["pred_scaled"], target, 10)["mse_batch_mean"])
        output[label] = float(np.mean(scores))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("runs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--encoder", required=True, choices=ENCODERS)
    parser.add_argument("--encoder-revision", required=True)
    parser.add_argument("--backbone", required=True, choices=BACKBONES)
    parser.add_argument("--backbone-revision", required=True)
    parser.add_argument("--horizon", type=int, choices=(35, 70, 140), default=140)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".cache/huggingface/hub")
    args = parser.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(args.runs.resolve().parent):
        parser.error("output must be a new directory outside the saved evidence")
    if not args.archive.is_file():
        parser.error(f"author dataset.zip not found: {args.archive}")
    text_path = snapshot(ENCODERS[args.encoder], args.encoder_revision, args.cache)
    backbone_path = snapshot(BACKBONES[args.backbone], args.backbone_revision, args.cache)

    import torch

    torch.set_num_threads(4)
    splits = list(read_splits(args.runs, args.horizon).values())
    all_ids = np.concatenate([s[0] for s in splits])
    texts = archive_texts(args.archive, all_ids)
    embeddings, truncated = encode([texts[event] for event in all_ids], args.encoder, text_path)
    predict = forecaster(args.backbone, backbone_path, 16)
    with torch.inference_mode():
        forecasts = [predict(x.astype(np.float32), args.horizon) for _, x, _ in splits]
    report = evaluate_case(args, splits, embeddings, truncated, forecasts)
    print(json.dumps(report, indent=2))


def evaluate_case(args, splits, embeddings, truncated, forecasts, metadata=None):
    if not np.isfinite(embeddings).all():
        raise ValueError("Encoder produced nonfinite embeddings")
    boundaries = np.cumsum([len(s[0]) for s in splits])[:-1]
    train_embeddings, validation_embeddings, test_embeddings = np.split(embeddings, boundaries)
    center = train_embeddings.mean(axis=0)
    _, _, axes = np.linalg.svd(train_embeddings - center, full_matrices=False)
    projected = [(e - center) @ axes[:32].T for e in
                 (train_embeddings, validation_embeddings, test_embeddings)]

    targets = [y for _, _, y in splits]
    for forecast, target in zip(forecasts, targets, strict=True):
        if forecast.shape != target.shape or not np.isfinite(forecast).all():
            raise ValueError("Backbone forecast does not align with the saved target")
    numeric = [price_features(x, forecast) for (_, x, _), forecast in zip(splits, forecasts, strict=True)]
    multimodal = [np.column_stack((price, text)) for price, text in zip(numeric, projected, strict=True)]
    validation_batch = 10 if metadata is None else len(targets[1])
    no_text, no_text_fit = fit_head(*numeric[:2], forecasts, targets, batch_size=validation_batch)
    full, full_fit = fit_head(*multimodal[:2], forecasts, targets, batch_size=validation_batch)
    ids, context, target = splits[2]
    predictions = {
        "persistence": np.broadcast_to(context[:, :, -1:], target.shape),
        "raw_backbone": forecasts[2],
        "no_text": no_text(numeric[2], forecasts[2]),
        "correct_text": full(multimodal[2], forecasts[2]),
    }
    donors = {}
    periods = np.array([int(EVENT_ID.fullmatch(event)[2][:4]) // 2 for event in ids])
    cross_period_counts = []
    for seed in range(10):
        donor = wrong_text(ids, seed)
        key = f"wrong_text_{seed}"
        donors[key + "_ids"] = ids[donor]
        predictions[key] = full(np.column_stack((numeric[2], projected[2][donor])), forecasts[2])
        cross_period_counts.append(int(np.count_nonzero(periods != periods[donor])))
    report = {
        "archive_sha256": ARCHIVE_HASH, "horizon": args.horizon,
        "encoder": ENCODERS[args.encoder], "encoder_revision": args.encoder_revision,
        "backbone": BACKBONES[args.backbone], "backbone_revision": args.backbone_revision,
        "split": "CAMEF README positional split",
        "split_limitations": "Event types are unevenly distributed, dates overlap across splits, and document availability at forecast time is unverified.",
        "wrong_text_cross_two_year_period_counts": cross_period_counts,
        "pooling": {"finbert": "masked mean", "qwen3": "last non-padding token"}.get(args.encoder, "CLS token"),
        "token_limit": 512,
        "truncated_documents": truncated,
        "documents_checked_for_truncation": getattr(args, "cached_document_count", len(embeddings)),
        "text_dimension_after_projection": projected[0].shape[1],
        "counts": [len(s[0]) for s in splits],
        "validation_mse_and_alpha": {"no_text": no_text_fit, "correct_text": full_fit},
        "test_mse": {key: score(prediction, target, 10 if metadata is None else len(target))["mse_batch_mean"]
                     for key, prediction in predictions.items()},
    }
    if metadata is None:
        report["camef_reference_test_mse"] = camef_reference(args.runs, args.horizon, ids, target)
    else:
        report.update(metadata)
    args.output.mkdir(parents=True, exist_ok=False)
    np.savez_compressed(args.output / "predictions.npz", ids=ids, **predictions, **donors)
    (args.output / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    main()
