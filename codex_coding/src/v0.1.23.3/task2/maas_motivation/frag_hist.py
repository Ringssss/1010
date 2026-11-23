"""Motivation data for the fragmentation panel: how the idle HBM inside allocations is split.
For every (instance, 5-min window) of the one-week MaaS table:
    idle_GiB = alloc_per_gpu * gpu_count * (1 - gpu_mem_util / 100)
(alloc_per_gpu: median daily gpu_mem_alloc / gpu_count over days 140-146, as in weekly.json).
Histogram on log-spaced bins, weighted by windows (how often a hole of that size exists) and by
idle bytes (how much of the idle capacity sits in holes of that size).
  frag_hist.py <data_dir> <week_alloc.parquet> <out.json>"""
import json
import os
import sys

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

D, ALLOC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
alloc = pd.read_parquet(ALLOC).set_index("instance_id").alloc_per_gpu
edges = np.concatenate([[0.0], np.logspace(-2, 4, 241)])      # 0.01 GiB .. 10 TiB
cnt, byt = np.zeros(len(edges) - 1), np.zeros(len(edges) - 1)
rows = kept = 0
files = sorted(os.path.join(D, "instance_week_5min", f) for f in os.listdir(os.path.join(D, "instance_week_5min")))
for f in files:
    pf = pq.ParquetFile(f, read_dictionary=["instance_id"])
    for b in pf.iter_batches(batch_size=1 << 20, columns=["instance_id", "gpu_count", "gpu_mem_util"]):
        ids = b.column(0)
        if not pa.types.is_dictionary(ids.type):
            ids = ids.dictionary_encode()
        apg = alloc.reindex(ids.dictionary.to_pylist()).to_numpy()[ids.indices.to_numpy()]
        g = b.column(1).to_numpy(zero_copy_only=False)
        u = b.column(2).to_numpy(zero_copy_only=False)
        ok = np.isfinite(apg) & (apg > 0) & (g > 0) & np.isfinite(u)
        idle = apg[ok] * g[ok] * (1 - np.clip(u[ok], 0, 100) / 100)
        k = np.clip(np.searchsorted(edges, idle, side="right") - 1, 0, len(cnt) - 1)
        cnt += np.bincount(k, minlength=len(cnt))
        byt += np.bincount(k, weights=idle, minlength=len(cnt))
        rows += len(g)
        kept += int(ok.sum())
    print(json.dumps({"file": os.path.basename(f), "rows": rows}), flush=True)
json.dump({"edges_GiB": edges.tolist(), "windows": cnt.tolist(), "idle_GiB": byt.tolist(), "rows": rows, "kept": kept,
           "note": "idle = alloc_per_gpu * gpu_count * (1 - gpu_mem_util/100), per instance and 5-min window, week days 140-146"},
          open(OUT, "w"))
print(json.dumps({"rows": rows, "kept": kept, "idle_PiB_window_sum": float(byt.sum()) / 2**20}))
