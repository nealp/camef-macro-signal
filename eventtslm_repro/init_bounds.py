import math
import sys

import torch

ck = torch.load(sys.argv[1], map_location="cpu", mmap=True)
for key in ("bert_linear_state_dict", "embed_project_state_dict", "fuse_project_state_dict", "output_project_state_dict", "residual_project_state_dict"):
    for name, w in ck[key].items():
        if not name.endswith("weight"):
            continue
        bound = 1 / math.sqrt(w.shape[1])
        a = w.abs()
        over = (a > bound).float().mean().item()
        print(f"{key[:-11]:18s} {name:9s} shape={tuple(w.shape)!s:13s} init_bound={bound:.5f} max_abs={a.max().item():.5f} excess={a.max().item() - bound:+.5f} share_beyond_bound={over:.5f} std={w.std().item():.5f} uniform_std={bound / math.sqrt(3):.5f}")
