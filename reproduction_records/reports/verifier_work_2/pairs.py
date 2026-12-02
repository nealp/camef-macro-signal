import json
import os

import numpy as np

from common import WORK, batch_mean, load, z_date, z_date_means, z_example


def compare(a, b):
    A, B = load(a), load(b)
    assert np.array_equal(A["ids"], B["ids"]), (a, b, "ids")
    assert np.array_equal(A["target_scaled"], B["target_scaled"]), (a, b, "targets")
    assert np.array_equal(A["seq_scaled"], B["seq_scaled"]), (a, b, "inputs")
    d = A["se"] - B["se"]
    ma, mb = batch_mean(A["se"]), batch_mean(B["se"])
    return dict(a=ma, b=mb, rel=100 * (ma / mb - 1), z=z_example(d), zd=z_date(d, A["dates"]), zdm=z_date_means(d, A["dates"]), better=100 * float((d < 0).mean()), ndates=len(np.unique(A["dates"])))


groups = [
    ("35 zip stage1", 35, "zip", "stage1", "", [0, 1, 2]),
    ("35 zip stage1 shuffled", 35, "zip", "stage1", "_shuf", [0, 1, 2]),
    ("35 zip hf", 35, "zip", "hf", "", [0]),
    ("35 sorted stage1", 35, "sorted", "stage1", "", [0, 1, 2]),
    ("70 zip stage1", 70, "zip", "stage1", "", [0, 1, 2]),
    ("70 zip stage1 shuffled", 70, "zip", "stage1", "_shuf", [0, 1, 2]),
    ("70 zip hf", 70, "zip", "hf", "", [0]),
    ("140 zip stage1", 140, "zip", "stage1", "", [0, 1, 2]),
    ("140 zip stage1 shuffled", 140, "zip", "stage1", "_shuf", [0, 1, 2]),
    ("140 zip hf", 140, "zip", "hf", "", [0])
]
out = {}
for title, L, order, init, tail, seeds in groups:
    print("\n" + title)
    fs, ns = [], []
    for s in seeds:
        full = f"t{L}_full_{order}_s{s}_{init}{tail}"
        if L == 35 and s == 1 and order == "zip" and init == "stage1" and not tail:
            full += "_r2"
        nt = f"t{L}_notext_{order}_s{s}_{init}{tail}"
        r = compare(full, nt)
        ref = f"e{L}_full_{order}" + (f"_shuf_s{s}" if tail else "")
        compare(full, ref)
        r["rlb"] = batch_mean(load(full)["se_rlb"])
        r["released"] = batch_mean(load(ref)["se"])
        cl = None
        if L == 35 and order == "zip" and init == "stage1" and not tail:
            cl = batch_mean(load(f"t35_notextcl_zip_s{s}_stage1")["se"])
            compare(full, f"t35_notextcl_zip_s{s}_stage1")
        out[f"{title} s{s}"] = r
        fs.append(r["a"])
        ns.append(r["b"])
        print(f" s{s}: full {r['a']:.8f} notext {r['b']:.8f} cl {cl} rel {r['rel']:+.2f}% z {r['z']:+.2f} zdate {r['zd']:+.2f} (date-means t {r['zdm']:+.2f}, {r['ndates']} dates) full better {r['better']:.1f}% rlb {r['rlb']:.8f} released {r['released']:.8f}")
    print(f" mean: full {np.mean(fs):.8f} notext {np.mean(ns):.8f} rel {100 * (np.mean(fs) / np.mean(ns) - 1):+.2f}%")

print("\nK15 released against text removed")
k15 = {}
for L in (35, 70, 140):
    for s in (0, 1, 2):
        for proto, a, b in (("README", f"e{L}_full_zip", f"t{L}_notext_zip_s{s}_stage1"), ("shuffled", f"e{L}_full_zip_shuf_s{s}", f"t{L}_notext_zip_s{s}_stage1_shuf")):
            r = compare(a, b)
            k15[f"{proto} {L} {s}"] = r
            print(f" {proto:8s} {L:3d} s{s}: released {r['a']:.8f} notext {r['b']:.8f} rel {r['rel']:+.1f}% zdate {r['zd']:+.2f} z {r['z']:+.2f} released better {r['better']:.1f}%")

json.dump({"pairs": out, "k15": k15}, open(os.path.join(WORK, "pairs.json"), "w"), indent=1, default=float)
