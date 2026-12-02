# Five Least Obvious Positive-Looking Results in the CAMEF Reproduction

Prepared on 2026-12-01.

Source: Research Lead 2 final report in `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\research_lead_report.md` (paper: CAMEF, arXiv 2502.04592v2, KDD 2025, Table 3, S&P 500 columns).

## Research Question and Forecasting Target

Does adding macroeconomic announcement text lower MSE when forecasting the next 35, 70, or 140 five-minute S&P 500 OHLC bars (z-scored index levels) from the last bar at or before 08:30 on each announcement date, compared with the same CAMEF model with text removed?

## Why These Five

This list prunes out the obviously broken positive-looking runs (such as pitting released checkpoints against unfitted 10-epoch README retrains, or quoting raw Table 2 agreement on released weights) and keeps only the **five subtlest** results from our reproduction that could genuinely pass a casual review or fool a researcher who missed one specific control.

## Summary of Larp

| Setup and Comparison | Plausible-Looking Result | Why It Looks Convincing | What Actually Breaks It |
|---|---|---|---|
| **1. 30-epoch README retrain at 140 bars** (matched full vs. text-removed) | When trained from scratch for 30 epochs, the model with announcement text beat the text-free version in all 3 random trials, cutting forecast error by 5.0 percent on average (and up to 11.8 percent in the best trial). | Both arms are fitted on a clean held-out split, land within 5% to 21% of the paper's MSE, and every seed has the paper's sign (5 of 6 fitted runs across both protocols) | Fails the pre-set rule (only 1 seed beyond 2 SE), and seed 2 stays **11% to 13% ahead with the wrong text**, so the edge is not from announcement content |
| **2. Wrong-text check on released 140-bar checkpoint** (README split) | When we fed the authors' released 140-bar model the wrong announcement text instead of the real one, its forecast error got 4.7 to 8.4 percent worse in every single one of our 6 shuffling tests. | Appears to pass the exact wrong-text sanity check that defeats every other model, with 2 permutations beyond 2 SE | Training membership of the released weights is unknown (consistent with recalling trained window-text pairs), and **0 of 6** held-out retrained 140-bar models replicate it |
| **3. 10-epoch shuffled retrain at 35 bars** (matched full vs. text-removed) | Restoring the authors' original data shuffle cut average forecast error by 25.3 percent across 3 trials when text was included, with two trials showing large 44.0 and 53.9 percent error drops. | Uses the authors' own first-commit shuffle at 10 epochs, hits the paper's exact MSE level (`0.00045` to `0.00050` vs. `0.00049`), and shows strong `z`-scores | Seed 0 flips to **+55.9%** (`z = +3.75`), single-run test MSE swings 2x across late epochs, and wrong text moves MSE by only `-5.0%` to `+5.8%` |
| **4. Single-seed 30-epoch README retrain at 70 bars** (seed 1, matched) | In a single fully trained 70-bar run, the model with announcement text beat the text-free version by 33.9 percent with strong statistical significance across the test examples (p around 0.001). | A properly fitted, held-out, matched-architecture run with a date-clustered `z = -3.26` (`p ~ 0.001`) looks airtight if you only run 1 seed | Per-example `z` ignores training-seed variance: seeds 0 and 2 flip to **+34.1%** (`z = +5.30`) and **+21.3%** (`z = +2.19`), leaving the 3-seed mean at **+0.2%** |
| **5. Released full checkpoint vs. 30-epoch retrained text-removed** (35 bars) | Compared against our 30-epoch text-free models, the authors' released model with text cut forecast error by 28 to 42 percent across all 3 trials, closely mirroring the paper's 34 percent headline claim. | Common shortcut (use official weights, retrain only the missing ablation), and both sides hit the paper's exact cells (`0.00047` vs. `0.00049`, `0.00075` vs. `0.00074`) | Retraining the *full* model the same way shows the released checkpoint beats retrained full by **31% to 49%** too, so the gap is weights vs. retrain rather than text |

## Breakdown of Each Result

### 1. 30-Epoch README Retrain at 140 Bars (All 3 Seeds Negative)
- **What we observed:** Running the README split for 30 epochs puts both arms within 5 to 21 percent of Table 3 (full `0.00113` to `0.00130` vs. paper `0.00108`, text-removed `0.00128` to `0.00131` vs. paper `0.00120`). Full beats text-removed in all 3 seeds (`-0.8%`, `-2.5%`, and `-11.8%`, mean `-5.0%`, compared with the paper's `-10.4%`). Combined with the shuffled 140-bar runs, full comes out ahead in 5 of 6 fitted runs.
- **Why it is convincing:** Both arms are properly trained under identical settings on the same held-out test set, and every seed matches the paper's direction.
- **What breaks it:** Only seed 2 crosses 2 standard errors (`z = -2.10`), falling short of the pre-set comparison rule (which required at least 2 of 3 seeds beyond 2 SE). More decisively, when seed 2 is fed another event's announcement text, its error moves by about 1 percent and it remains **11 to 13 percent ahead** of the text-removed arm. Whatever small edge exists comes from training dynamics (extra parameters or the contrastive loss), not from the announcement's content.

### 2. Wrong-Text Sensitivity on the Released 140-Bar Checkpoint
- **What we observed:** Swapping each test example's announcement with another test example's announcement on the authors' released 140-bar checkpoint (README split) increases MSE in **all 6 permutations**, by **+4.7 to +8.4 percent** (`z = +1.1` to `+2.9`, with 2 of 6 permutations beyond 2 SE).
- **Why it is convincing:** It appears to pass the exact wrong-text control that exposes every other model.
- **What breaks it:** All 6 permutations test one checkpoint on the same 305 examples, and we do not know which examples that checkpoint was trained on. Under the authors' original unseeded shuffle, roughly 60 percent of those 305 examples would have been in the training set, meaning the checkpoint could simply be recalling memorized text-window pairs. None of our 6 held-out retrained 140-bar models replicates the drop (wrong-text shifts stay between `-3.3%` and `+3.7%`, all within noise).

### 3. 10-Epoch Shuffled Retrain at 35 Bars (2 of 3 Seeds Strongly Positive)
- **What we observed:** Restoring the `--shuffle` flag from the authors' first commit (`21ab5f4`) at the stated 10 epochs produces a **-25.3 percent** 3-seed mean gap in favor of full, driven by **-53.9 percent** in seed 1 (`0.000454` vs. `0.000985`, `z = -3.19`) and **-44.0 percent** in seed 2 (`0.000499` vs. `0.000891`, `z = -4.35`).
- **Why it is convincing:** It matches the authors' original code and 10-epoch count, lands squarely on the paper's `0.00049` full MSE, and shows large `z`-scores in two seeds.
- **What breaks it:** Seed 0 flips sharply to **+55.9 percent** (`z = +3.75`). Within a single run, test MSE swings roughly 2x across the last few epochs (`0.00048` to `0.00099` over epochs 7 to 10 in seed 2), and replacing the announcement with wrong text changes error by `-5.0%` to `+5.8%` (within noise). At 70 bars under the exact same shuffled recipe, text-removed beats full in all 3 seeds (mean `+77.1%`).

### 4. Single-Seed 30-Epoch README Retrain at 70 Bars (Seed 1)
- **What we observed:** In seed 1 of the 30-epoch README run at 70 bars, the full model beats the text-removed model by **-33.9 percent** (`0.000782` vs. `0.001182`, ratio `1.51x`, paired date-clustered `z = -3.26`).
- **Why it is convincing:** Running a single random seed and reporting a paired significance test over 305 test examples (`p ~ 0.001`) is standard practice in many ML papers and looks solid on a clean held-out split.
- **What breaks it:** The paired `z`-score only measures variation across test examples for one training trajectory and ignores randomness across seeds. Seeds 0 and 2 reverse to **+34.1 percent** (`z = +5.30`) and **+21.3 percent** (`z = +2.19`), putting the 3-seed mean at **+0.2 percent** (essentially zero), and the paper's claimed 5.2x gap never appears in any seed.

### 5. Released Full Checkpoint vs. 30-Epoch Retrained Text-Removed (35 Bars)
- **What we observed:** Comparing the authors' released 35-bar full checkpoint (`0.000473`) against our 30-epoch retrained text-removed models (`0.000656`, `0.000815`, `0.000765`, mean `0.000746`) gives a **-27.9 to -42.0 percent** gap across all 3 seeds (`z = -2.31` to `-4.47`).
- **Why it is convincing:** Taking the authors' official checkpoint as the full model and only retraining the missing ablation is a very common reproduction shortcut. Here, the two sides even match Table 3's printed cells (`0.00047` vs. `0.00049` and `0.00075` vs. `0.00074`) and reproduce the paper's `-34%` gap.
- **What breaks it:** When we retrain the *full* model under the exact same 30-epoch recipe (`0.000688` to `0.000927`, mean `0.000799`), the released checkpoint beats our retrained *full* model by **31.2 to 49.0 percent** on the same examples (`z = -3.52` to `-5.89`). The 34 percent margin separates the released weights from a fresh retrain of this codebase, regardless of whether the retrained model sees text.

## Baseline Reality Check

Underneath all five cases above, **no model in the study (released or retrained) beat simply repeating the last bar**:
- **35 bars:** repeat-last-bar MSE is `0.000317` (best released model is `0.000473`, 1.49x worse)
- **70 bars:** repeat-last-bar MSE is `0.000355` (best released model is `0.000633`, 1.78x worse)
- **140 bars:** repeat-last-bar MSE is `0.000594` (best released model is `0.000868`, 1.46x worse)
