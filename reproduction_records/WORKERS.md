# CAMEF reproduction: workers

Research Lead 2 owns this file. A subagent is an ordinary subagent of the lead's session and is never a persistent session.

## Lead

Session
- Claude Code session named "[RESEARCH LEAD 2 CAMEF] EventTSLM_2026.11.23", id `bfa5b1c9-8a36-4039-9b84-e7cb26dc1318`, model Fable 5.2, launched in `D:\Quant\Fall 2026\EventTSLM` (main checkout, read-only for this lead).

Working directories
- Codebase `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef`, branch `repro/camef` on upstream `bd31b0c`
- Records `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef`

## Scientists (persistent `claude --bg` sessions)

None. See DECISIONS D05. The background-session preflight in the operating manual was not run because no Scientist was needed. `claude --version` is 2.1.331.

## Assistants and reviewers (ordinary subagents)

| id | type and model | assignment | allowed writes | deliverable | state |
|---|---|---|---|---|---|
| a133ea49abe15a936 | web-fetch | Extract arXiv 2502.04592v2 tables, ablation text and setup verbatim | none | report in the lead's session, copied into SPEC.md sources | done 2026-11-23 19:37, inspected by the lead |
| verifier-1 | general-purpose subagent, Opus, high effort | independent verification of the six released-checkpoint rows: recompute aggregates from `pred.npz`, rebuild the split, check the scaler, inspect one example. Brief `prompts\verifier_brief.md`, numbers `reports\lead_numbers_released_ckpt.md` | only `reports\` | `reports\verification_released_ckpt.md` with a one-line verdict | launched 2026-11-23 21:23, done 21:28. VERDICT: CONFIRMED WITH NOTES. The lead read the report in full. One cell of the lead table was mistyped (140 bars sorted MAE) and is corrected. 305 of 305 test ids rebuilt independently in all six runs |
| verifier-2 | general-purpose subagent, Opus, high effort | independent verification of the retrained arms and diagnostics: 51 training runs under two protocols, pairs on identical examples, export against training log, the two code trees and the ablation patch, the shuffled splits and scaler, date overlap, text permutation, membership, upstream history, determinism, and the lead's claims K1 to K14. Brief `prompts\verifier_brief_2.md`, numbers `reports\lead_numbers_retrained.md` | only `reports\` | `reports\verification_retrained.md` with a one-line verdict | launched 2026-11-24 05:58, done 06:11. VERDICT: CONFIRMED WITH NOTES. The lead read the report in full. All 1770 compared numbers agree, 51 of 51 exports equal their training logs, all nine shuffled splits rebuilt from the seed. Notes adopted in decision D27: one bound in K1 (10.7, not 11), the membership reading K10 weakened to a hypothesis, the 35 and 70 bar shuffled splits of a seed are identical, the paper-style comparison K15 is not a text effect. Claim K15 was added by message at 06:05 with `reports\lead_numbers_retrained_addendum.md`. Follow-up sent to the same verifier at 2026-11-24 12:33 (brief `prompts\verifier_brief_2_followup.md`, numbers `reports\lead_numbers_followup.md`, claims F1 to F11: own-split exports, the six 30-epoch runs at 35 bars and the checks on their checkpoints). Deliverable `reports\verification_followup.md`. Done 2026-11-24 12:39. VERDICT: CONFIRMED WITH NOTES. 1264 compared numbers with no mismatch, claims F1 to F6, F8, F9 and F11 hold. Notes adopted in decision D31: the statement that the evidence leans to the unseeded shuffle is narrowed, the inference F7 is withdrawn, the weight-drift reading F10 is narrowed, and train-against-test statements hold on the ratio of means only. The lead read the checklist part of the report in full. Second follow-up sent to the same verifier at 2026-11-24 23:04 (brief `prompts\verifier_brief_2_followup2.md`, numbers `reports\lead_numbers_followup2.md`, claims G1 to G8: the twelve 30-epoch runs at 70 and 140 bars and their wrong-text check, and the wording of the report about them). Deliverable `reports\verification_followup2.md`. Done 2026-11-24 23:09. VERDICT: CONFIRMED WITH NOTES. 836 compared numbers with no mismatch, claims G1 to G8 hold. Notes adopted in decision D33: the 140-bar wording is corrected (the full model is ahead in 5 of 6 fitted runs, not "absent" under the shuffled split), the released 140-bar checkpoint's wrong-text rise carries its recall caveat, the list of matched cells becomes a table over both settings, and the observation on the paper's 70-bar text-removed cell is withdrawn. The lead read the checklist part of the report in full |
