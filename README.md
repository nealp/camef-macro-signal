# CAMEF macro-announcement signal: reproduction and encoder × TSFM experiments

This repo holds the code, records and results for two pieces of work:

1. A reproduction of CAMEF (arXiv 2502.04592v2), Table 3 on S&P 500, covering full, no-text and wrong-text arms on the Unity cluster.
2. Follow-ups that test whether macro-announcement text improves 5-minute index forecasts. These swap in modern text encoders and time-series foundation models (TSFMs), test on later dates, and simulate a trading rule.

**Start here:** [`MACRO_SIGNAL_HYPOTHESES.md`](MACRO_SIGNAL_HYPOTHESES.md) lists hypotheses H1–H6, the tests behind them and the results tables.

## Layout

| Path | What it is |
|---|---|
| `eventtslm_repro/` | Runners. `macro_encoder_matrix.py` runs the encoder × TSFM grid, `macro_encoder_chronological.py` runs the later-dates split, `macro_price_benchmark.py` runs the price-only TSFMs, and the remaining files are CAMEF reproduction wrappers (see its README). |
| `reproduction_records/` | SPEC, decisions, job and run ledgers, and verification reports. |
| `_local/macro_benchmark/` | Follow-up results as JSON metrics, audits, and recompute/verify scripts. |
| `_local/macro_benchmark/author_matrix/` | Per-pair `metrics.json` and `verified_summary.json` for the encoder × TSFM grid, plus `chronological_non_fomc/`. |
| `_local/evidence/` | Logs and JSON outputs from the CAMEF reproduction runs. |

## Encoder × TSFM status (2026-12-02)

| | TimesFM 3 | Chronos-2 | TiRex-2 |
|---|---|---|---|
| FinBERT | done | done | not run |
| BGE-Small (in place of BGE-M3) | done | done | not run |
| Qwen3-Embedding-0.6B | not run | not run | not run |

**Headline:** the announcement text does not reliably lower forecast error compared with the matched no-text model. On the 2022+ chronological, non-FOMC split at 140 bars, every pair lands within ±0.3% of no-text.

## Not included

- **The authors' `dataset.zip`** (3.7 GB). Upstream ships no license. The download link and SHA-256 are in `reproduction_records/ASSETS.md`.
- **`*.npz` prediction and embedding arrays.** They contain targets and inputs derived from the authors' price data. The `recompute_*` and `verify_*` scripts need them, so regenerate them with the runners after downloading the dataset.
- **Patches against upstream CAMEF code**, because that code has no license.
