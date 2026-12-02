import argparse
import json
import os
import platform
import random
import runpy
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parent.parent
CAMEF_DIR = REPO / "CAMEF"


def fix_listdir(policy):
    if policy == "native":
        return
    raw = os.listdir
    if policy == "sorted":
        os.listdir = lambda p=".": sorted(raw(p))
        return
    root = os.path.dirname(os.path.realpath(CAMEF_DIR / "data" / "event"))
    order = json.load(open(os.path.join(root, "zip_order.json")))
    ranks = {}

    def by_zip(p="."):
        kids = raw(p)
        rel = os.path.relpath(os.path.realpath(p), root).replace(os.sep, "/")
        if rel not in order:
            return kids
        if rel not in ranks:
            ranks[rel] = {k: i for i, k in enumerate(order[rel])}
        return sorted(kids, key=ranks[rel].__getitem__)

    os.listdir = by_zip


def seed_all(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def env_info():
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
    return {"python": sys.version.split()[0], "torch": torch.__version__, "cuda": torch.version.cuda, "gpu": gpu, "host": platform.node(), "time": time.strftime("%Y-%m-%d %H:%M:%S %z")}


def setup(seed, listdir):
    os.chdir(CAMEF_DIR)
    sys.path.insert(0, str(CAMEF_DIR))
    fix_listdir(listdir)
    if seed is not None:
        seed_all(seed)


def init_moment(path):
    import model.CAMEF as upstream
    raw = upstream.CAMEF.__init__

    def patched(self, *args, **kw):
        raw(self, *args, **kw)
        self.moment_model.load_state_dict(torch.load(path, map_location=self.device))
        print("MOMENT_INIT " + path, flush=True)

    upstream.CAMEF.__init__ = patched


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int)
    ap.add_argument("--listdir", choices=("native", "sorted", "zip"), required=True)
    ap.add_argument("--moment-init")
    ap.add_argument("script", choices=("train.py", "test.py"))
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    init = str(Path(a.moment_init).resolve()) if a.moment_init else None
    setup(a.seed, a.listdir)
    if init:
        init_moment(init)
    print("LAUNCH " + json.dumps({"seed": a.seed, "listdir": a.listdir, "moment_init": init, "script": a.script, "argv": a.rest, **env_info()}), flush=True)
    sys.argv = [a.script] + a.rest
    t0 = time.time()
    runpy.run_path(a.script, run_name="__main__")
    peak = torch.cuda.max_memory_allocated() / 2**20 if torch.cuda.is_available() else 0
    print("DONE " + json.dumps({"seconds": round(time.time() - t0, 1), "peak_gpu_mib": round(peak, 1)}), flush=True)
