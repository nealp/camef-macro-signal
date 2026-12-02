import json
import os
import sys

import numpy as np
import pandas as pd

import launch

policy, L = sys.argv[1], int(sys.argv[2])
launch.setup(0, policy)

from data.dataloader import event_set

ds = event_set(L, L, event_id=0, series_id="SP500", shuffle=False, batch_size=10, scale=True, event_dir="data/event", series_dir="data/series", split_by_time=False)
root = os.path.dirname(os.path.realpath("data/event"))
ref = json.load(open(os.path.join(root, f"split_SP500_{policy}_L{L}.json")))
raw = pd.read_csv("data/series/SP500.csv").drop(columns=["date", "date_int"]).to_numpy()

ok = True
for name, sub in (("train", ds.train_set), ("test", ds.test_set), ("vali", ds.vali_set)):
    got = [it[0].split("/")[2:4] for it in sub.list]
    want = [e[:2] for e in ref[name]]
    same = got == want
    win = all(np.array_equal(it[3].numpy(), raw[e[2] - L + 1:e[2] + 1]) and np.array_equal(it[4].numpy(), raw[e[2] + 1:e[2] + L + 1]) for it, e in zip(sub.list, ref[name]))
    nsent = {len(it[1]) for it in sub.list}
    nneg = {len(it[2]) for it in sub.list}
    print(f"{name}: n={len(sub.list)} membership_and_order_match={same} windows_match={win} sent_counts={nsent} negative_counts={nneg}")
    ok = ok and same and win
print("scaler mean", ds.scaler.mean_.tolist())
print("scaler scale", ds.scaler.scale_.tolist())
print("first test item", ds.test_set.list[0][0], "event_type", ds.test_set.list[0][5])
print("ALL_MATCH", ok)
