import collections
import json
import re
import sys

import torch
from safetensors.torch import load_file

ckpt_path, pinned = sys.argv[1], sys.argv[2]
ck = torch.load(ckpt_path, map_location="cpu", mmap=True)
print("checkpoint keys:", {k: (len(v) if hasattr(v, "__len__") else v) for k, v in ck.items()})
print("metadata:", ck.get("metadata"))


def group(key):
    m = re.match(r"(h\.\d+|encoder\.layer\.\d+|encoder\.block\.\d+)", key)
    return m.group(1) if m else key.split(".")[0]


def compare(name, sd, ref, strip=""):
    ref = {k[len(strip):] if k.startswith(strip) else k: v for k, v in ref.items()}
    stats = collections.OrderedDict()
    for k, v in sd.items():
        g = stats.setdefault(group(k), {"same": 0, "diff": 0, "missing": 0, "max_abs": 0.0, "rel": 0.0})
        if k not in ref or ref[k].shape != v.shape:
            g["missing"] += 1
            continue
        r = ref[k].to(v.dtype)
        if torch.equal(v, r):
            g["same"] += 1
        else:
            g["diff"] += 1
            d = (v.double() - r.double())
            g["max_abs"] = max(g["max_abs"], d.abs().max().item())
            g["rel"] = max(g["rel"], (d.norm() / r.double().norm().clamp_min(1e-12)).item())
    extra = sorted(set(ref) - set(sd))
    print(f"\n== {name}: {len(sd)} tensors in checkpoint, {len(ref)} in pinned file, {len(extra)} only in pinned file {extra[:6]}")
    for g, s in stats.items():
        print(f"  {g:28s} same={s['same']:3d} diff={s['diff']:3d} missing={s['missing']:3d} max_abs={s['max_abs']:.3e} max_rel_l2={s['rel']:.3e}")
    return stats


out = {}
out["roberta"] = compare("RoBERTa", ck["bert_state_dict"], load_file(f"{pinned}/roberta-base/model.safetensors"), strip="roberta.")
out["gpt2"] = compare("GPT-2", ck["gpt_state_dict"], load_file(f"{pinned}/gpt2/model.safetensors"))
out["moment"] = compare("MOMENT", ck["moment_state_dict"], load_file(f"{pinned}/MOMENT-1-large/model.safetensors"))
ln = ck["gpt_ln_f_state_dict"]
print("\ngpt_ln_f_state_dict equals gpt_state_dict ln_f:", all(torch.equal(ln[k], ck["gpt_state_dict"]["ln_f." + k]) for k in ln))
for k in ("bert_linear_state_dict", "embed_project_state_dict", "fuse_project_state_dict", "output_project_state_dict", "residual_project_state_dict"):
    print(k, {n: tuple(t.shape) for n, t in ck[k].items()})
if len(sys.argv) > 3:
    json.dump(out, open(sys.argv[3], "w"), indent=1)
