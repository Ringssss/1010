"""Estimated network use of the MaaS fleet, per 5-min window of the trace week (for the
motivation figure). The trace has no network counters, so the estimate is built from what it does
record, with every assumption explicit and chosen to OVERSTATE use:

  1. model loading: every instance birth in the week pulls its full weights over the network
     (params_b x 2 bytes, bf16; births of unknown size take the median), spread over its window.
     Upper bound: scale-outs often load from a local cache.
  2. prefill -> decode KV transfer (PD disaggregation, pd_role == "prefill" in the daily table):
     a prefill GPU at 100% SM produces TOK tokens/s and every token's KV (KVB bytes) leaves the
     node; scaled by the instance's measured sm_util in that window.
        high: TOK = 20,000 tok/s/GPU, KVB = 320 KiB  (70B-class GQA, bf16: 80 x 8 x 128 x 2 x 2 B)
        low:  TOK = 10,000 tok/s/GPU, KVB = 128 KiB  (8B-class GQA, bf16: 32 x 8 x 128 x 2 x 2 B)
  capacity: NIC_GBPS per GPU in use in that window (400 Gb/s; 200 Gb/s reported as sensitivity).
  3. cross-node collectives (tensor / expert parallel) of instances larger than one node
     (gpu_count > 8), "high" scenario only: such an instance drives EVERY one of its GPUs' NICs at
     line rate whenever its SMs are busy, i.e. gpu_count x NIC x sm_util -- a deliberate over-estimate.
  NOT included: user traffic (tokens in/out, negligible in bytes), storage traffic.

  net_estimate.py <data_dir> <instances.parquet> <cluster_windows.parquet> <out.csv>
"""
import json
import os
import sys

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

D, INST, CW, OUT = sys.argv[1:5]
W = 300
SC = {"high": (20_000, 320 * 1024), "low": (10_000, 128 * 1024)}
NIC = {"400G": 50e9, "200G": 25e9}

cw = pd.read_parquet(CW)
fleet = cw.groupby(level="t").sum().sort_index()
t0 = int(fleet.index.min())
nw = len(fleet)
gpus = fleet.gpu.to_numpy()

# 1. loading
inst = pd.read_parquet(INST)
b = inst[inst.t0 > t0]
pb = b.params_b.fillna(b.params_b.median()).to_numpy()
wi = np.clip((b.t0.to_numpy() - t0) // W, 0, nw - 1)
load_Bps = np.bincount(wi, weights=pb * 1e9 * 2, minlength=nw) / W

# 2. prefill instances (daily table, the trace week)
prefill = set()
for f in sorted(os.listdir(os.path.join(D, "instance_daily"))):
    for bt in pq.ParquetFile(os.path.join(D, "instance_daily", f)).iter_batches(
            batch_size=1 << 20, columns=["day", "instance_id", "pd_role"]):
        df = bt.to_pandas()
        df = df[(df.day >= 140) & (df.day <= 146) & (df.pd_role == "prefill")]
        prefill.update(df.instance_id.tolist())
print(json.dumps({"prefill_instances": len(prefill)}), flush=True)

busy = np.zeros(nw)                       # prefill GPU-equivalents at 100% SM, per window
multi = np.zeros(nw)                      # GPU-equivalents at 100% SM of instances > 8 GPUs
for f in sorted(os.listdir(os.path.join(D, "instance_week_5min"))):
    pf = pq.ParquetFile(os.path.join(D, "instance_week_5min", f), read_dictionary=["instance_id"])
    for bt in pf.iter_batches(batch_size=1 << 20, columns=["instance_id", "time_s", "gpu_count", "sm_util"]):
        ids = bt.column(0)
        if not pa.types.is_dictionary(ids.type):
            ids = ids.dictionary_encode()
        isp = np.array([x in prefill for x in ids.dictionary.to_pylist()], dtype=bool)[ids.indices.to_numpy()]
        ts = bt.column(1).to_numpy(zero_copy_only=False)
        g = bt.column(2).to_numpy(zero_copy_only=False)
        u = bt.column(3).to_numpy(zero_copy_only=False)
        ok = isp & np.isfinite(u) & (g > 0)
        k = np.clip((ts[ok] - t0) // W, 0, nw - 1)
        busy += np.bincount(k, weights=g[ok] * np.clip(u[ok], 0, 100) / 100, minlength=nw)
        okm = (g > 8) & np.isfinite(u)
        km = np.clip((ts[okm] - t0) // W, 0, nw - 1)
        multi += np.bincount(km, weights=g[okm] * np.clip(u[okm], 0, 100) / 100, minlength=nw)
    print(json.dumps({"file": f}), flush=True)

out = {"hour": (fleet.index.to_numpy() - t0) / 3600, "gpus_in_use": gpus, "load_GBps": load_Bps / 1e9,
       "prefill_busy_gpu_equiv": busy, "multinode_busy_gpu_equiv": multi}
for s, (tok, kvb) in SC.items():
    kv = busy * tok * kvb
    out[f"kv_{s}_GBps"] = kv / 1e9
    for n, cap in NIC.items():
        coll = multi * cap if s == "high" else 0.0
        out[f"net_pct_{s}_{n}"] = 100 * (load_Bps + kv + coll) / (gpus * cap)
pd.DataFrame(out).to_csv(OUT, index=False)
o = pd.DataFrame(out)
print(json.dumps({c: [round(float(o[c].mean()), 4), round(float(o[c].quantile(.99)), 4), round(float(o[c].max()), 4)]
                  for c in o.columns if c.startswith("net_pct") or c in ("load_GBps", "prefill_busy_gpu_equiv",
                                                                          "multinode_busy_gpu_equiv")}))
