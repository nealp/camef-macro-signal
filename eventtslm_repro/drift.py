import sys

import torch
from safetensors.torch import load_file

pinned, stage1 = sys.argv[1], sys.argv[2]
gpt = load_file(f"{pinned}/gpt2/model.safetensors")
ref = torch.load(stage1, map_location="cpu")
for path in sys.argv[3:]:
    ck = torch.load(path, map_location="cpu", mmap=True)
    sd = ck["gpt_state_dict"]
    keys = [k for k in sd if k.startswith(("h.", "ln_f.")) and k in gpt]
    d = torch.cat([(sd[k].double() - gpt[k].double()).flatten() for k in keys])
    r = torch.cat([gpt[k].double().flatten() for k in keys])
    blocks = [max((sd[k].double() - gpt[k].double()).abs().max().item() for k in keys if k.startswith(f"h.{i}.")) for i in range(12)]
    moment = all(torch.equal(v, ref[k]) for k, v in ck["moment_state_dict"].items())
    print(f"{path} gpt_block_max_abs={min(blocks):.3e}..{max(blocks):.3e} gpt_rms={d.pow(2).mean().sqrt().item():.3e} gpt_rel_l2={(d.norm() / r.norm()).item():.3e} moment_is_stage1={moment}", flush=True)
