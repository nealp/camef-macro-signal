import sys

import torch

a = torch.load(sys.argv[1], map_location="cpu", mmap=True)
b = torch.load(sys.argv[2], map_location="cpu", mmap=True)
for key in a:
    if key == "metadata":
        continue
    sa, sb = a[key], b[key]
    same = diff = shape = 0
    worst = 0.0
    for k, v in sa.items():
        if k not in sb or sb[k].shape != v.shape:
            shape += 1
        elif torch.equal(v, sb[k]):
            same += 1
        else:
            diff += 1
            worst = max(worst, (v.double() - sb[k].double()).abs().max().item())
    print(f"{key:30s} same={same:4d} diff={diff:4d} shape_or_missing={shape:3d} max_abs={worst:.3e}")
