# CAMEF reproduction: assets

Large assets lead 2 holds, with source, revision, size and sha256, so the other leads can check identity before downloading or sharing. Local paths are under `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\`. Unity paths are under `/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro/`.

## Authors' release (CAMEF only, not shared with other leads)

| asset | source | bytes | sha256 | local | Unity |
|---|---|---|---|---|---|
| `dataset.zip` | Drive file `1ejmUgVOOiHST3RjHPqsn2P3i_woGPYX_`, modified 2025-08-08 | 3981659497 | 1ed2278b9ebc1fe1954af15d305168e0ac7f7b21db3bff0803d89c93cee6c545 | `assets/dataset_zip/` (verified by local sha256) | `camef/assets/dataset_zip/` (staging) |
| `CAMEF_SP500_Len35/best_model.pth` | Drive folder `1nTRvr99YC_SezKXqvZ9px6sEWFW5uEvw`, file `1nVC6CfDIfAzzIG7YYxre22hf9i7dT00h` | 2419788373 | bd458867a02ad95e3a69634db5b1ec1ca176360e6e92b1e4f47f368ebb0b0165 | `assets/checkpoints/` (verified by local sha256) | `camef/assets/checkpoints/` (staging) |
| `CAMEF_SP500_Len70/best_model.pth` | same folder, file `1xfqQtOlQoyQ8qF4xGe5_K3YPcNrx0LyY` | 2421120661 | 2743f4e6767983c6f2d85317f329c2921a14c73fcffdd8301594b6dca6013d45 | downloading | staging |
| `CAMEF_SP500_Len140/best_model.pth` | same folder, file `1PALxCaHDrg-Bb1nWE1mpcCx5kD_M4hMi` | 2424726037 | 05248bff4f09f1ef0fbe649c6633d9d502c00dd0cdbab3dbee7f342fdbc8d95c | queued | staging |
| tokenizer files of each checkpoint folder | same folder | 456318, 957, 1313, 999355 | merges 1ce16647..., special_tokens_map 8293ae96..., tokenizer_config fd067943..., vocab 32b29acf... (identical in all three SP500 folders) | with each checkpoint | staging |

The sha256 values of the checkpoints and tokenizer files are the ones Google Drive reports. The full list with file ids is `eventtslm_repro/drive_assets.tsv` in the codebase.

Extracted data (from `dataset.zip`, by `eventtslm_repro/extract_release.py`)
- `data/series/*.csv` (6 files) and `data/event/<1..6>/<date>.txt/*` (27,976 files).
- `data/manifest.sha256` lists every extracted file. Its own sha256 is `d8add006ef39596f32bef46df18a612a4f26c57217c3a90da94d8a2b86d2b418`.
- `data/zip_order.json` is the order of entries in the zip, sha256 `df4892b92736282a04690d82809cda48871194c8861f18ad6ab809ae0ddaaf7d`.
- `raw_dataset` (4.9 GB) is left inside the zip.

Series files, for the lineage check against GS-FUSE's release

| file | rows incl. header | sha256 |
|---|---|---|
| `SP500.csv` | 331257 | 6a873b1d72d27f9188c6bf12acb756775916be8ed9ff42d9e9dd98028f68de2a |
| `INDU.csv` | 187242 | 912105162a0e9cbf632007ea98a519867f5057b0f4b3d62be0ff49dcc16a33b4 |
| `NASDAQ.csv` | 332616 | 8fe107b26e80946806cd563a66329c37218b40f40cbc11a1a96ab34f55ab6e51 |
| `RTY.csv` | 91456 | cc0c854dbe15dbe13e0d951d69594db711dad4e1c2c861d86af0d564eeab4b5e |
| `USGG1M.csv` | 689305 | 04380113c222213f286905168797b565ce0c3507379cd798b5c2c01cfd14ffcb |
| `USGG5YR.csv` | 711141 | 8a5f041f0ca49b26544b42807aa46101ec54c0c7c96a7a25c09a81a6b73c6cac |

`SP500.csv` covers 2008-01-02 09:30 to 2024-04-17 16:15 in five-minute bars.

## Backbones (plain folders of pinned files, shareable)

Fetched by `eventtslm_repro/fetch_backbones.sh` with `https://huggingface.co/<repo>/resolve/<revision>/<file>`. Not in Hugging Face cache layout. Pass the folder as the model path.

| folder | repo and revision | file | bytes | sha256 |
|---|---|---|---|---|
| `roberta-base/` | `FacebookAI/roberta-base` at e2da8e2f811d1448a5b465c236feacd80ffbac7b | `model.safetensors` | 498818054 | 5bde1d28afb363d0103324efeb5afc8b2b397fe5e04beabb9b1ef355255ade81 |
| `gpt2/` | `openai-community/gpt2` at 607a30d783dfa663caf39e06633721c8d4cfcd7e | `model.safetensors` | 548105171 | 248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707 |
| `MOMENT-1-large/` | `AutonLab/MOMENT-1-large` at 4e13083190ff6072880878f307b0bae62967aecc | `model.safetensors` | 1385501256 | a56928052ac6f5d09b97c3834bea6ce3aef9f02b513b5fac98954e7377801572 |

- Each folder also has `config.json`. `roberta-base/` also has `vocab.json`, `merges.txt` and `tokenizer_config.json`.
- Local: `hf_pinned/`. Unity: `shared/hf_pinned/` (one writer, lock `shared/locks/hf_pinned`, held by lead 2 while staging).
- For lead 1 (GS-FUSE): the MOMENT file here is `model.safetensors` of revision 4e13083. Today's head ca58581 has the same blob for `config.json`, `model.safetensors` and `pytorch_model.bin`. Check your own revision and hash before reusing it.
