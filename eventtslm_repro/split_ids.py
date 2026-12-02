import json
import sys

import launch

out = sys.argv[1]
launch.setup(None, "zip")

from data.dataloader import event_set

res = {}
for L in (35, 70, 140):
    for seed in (0, 1, 2):
        launch.seed_all(seed)
        ds = event_set(L, L, event_id=0, series_id="SP500", shuffle=True, batch_size=10, scale=True, event_dir="data/event", series_dir="data/series", split_by_time=False)
        res[f"{L}_{seed}"] = {k: [it[0] for it in s.list] for k, s in (("train", ds.train_set), ("test", ds.test_set), ("vali", ds.vali_set))}
        print(L, seed, {k: len(v) for k, v in res[f"{L}_{seed}"].items()}, flush=True)
json.dump(res, open(out, "w"))
