import hashlib
import sys

import torch

sd = torch.load(sys.argv[1], map_location="cpu", mmap=True)["moment_state_dict"]
h = hashlib.sha256()
out = {}
for k in sorted(sd):
    t = sd[k].clone().contiguous()
    h.update(k.encode())
    h.update(t.numpy().tobytes())
    out[k] = t
print("tensors", len(out), "digest", h.hexdigest())
if len(sys.argv) > 2:
    torch.save(out, sys.argv[2])
