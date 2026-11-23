"""Can the MaaS trace (cluster-trace-v2026-maas, ATC'26) drive FluidPool's experiments? Stream the one-week
5-minute table and the matching daily rows (days 140-146), and measure what a replay would need:
  - per instance: first/last 5-min window, cluster, gpu_count  -> births and deaths inside the week
  - per instance (daily): model_id, params_b, gpu_mem_alloc, workload
  - per (cluster, model): merged lifetime intervals -> *cold activations* (model had no instance in
    the cluster, then one appears) and *scale-outs* (a further instance appears while one runs)
  - per cluster: activations per hour, distinct models, size mix (params_b, alloc GiB)
  trace_fit_check.py <data_dir> <out.json>
Memory: one parquet file at a time, 4-6 projected columns."""
import collections
import glob
import json
import os
import sys

import pyarrow.parquet as pq

D, OUT = sys.argv[1], sys.argv[2]
W = 300                                                   # window length, s

# ---- 1. weekly table: lifetimes
first, last, clus, gpus, nwin = {}, {}, {}, {}, collections.Counter()
t_min, t_max = 1 << 62, 0
for f in sorted(glob.glob(os.path.join(D, "instance_week_5min", "*.parquet"))):
    pf = pq.ParquetFile(f)
    for b in pf.iter_batches(batch_size=1 << 20, columns=["instance_id", "time_s", "cluster_id", "gpu_count"]):
        df = b.to_pandas()
        g = df.groupby("instance_id").agg(t0=("time_s", "min"), t1=("time_s", "max"), c=("cluster_id", "first"),
                                          n=("time_s", "size"), gc=("gpu_count", "max"))
        t_min, t_max = min(t_min, int(df.time_s.min())), max(t_max, int(df.time_s.max()))
        for iid, r in zip(g.index, g.itertuples(index=False)):
            if iid in first:
                first[iid] = min(first[iid], int(r.t0))
                last[iid] = max(last[iid], int(r.t1))
                gpus[iid] = max(gpus[iid], float(r.gc))
            else:
                first[iid], last[iid], clus[iid], gpus[iid] = int(r.t0), int(r.t1), r.c, float(r.gc)
            nwin[iid] += int(r.n)
    print(json.dumps({"file": os.path.basename(f), "instances": len(first)}), flush=True)

# ---- 2. daily rows of the same week: model and size of each instance
info = {}
for f in sorted(glob.glob(os.path.join(D, "instance_daily", "*.parquet"))):
    pf = pq.ParquetFile(f)
    for b in pf.iter_batches(batch_size=1 << 20, columns=["day", "instance_id", "model_id", "params_b",
                                                          "gpu_mem_alloc", "workload", "gpu_count"]):
        df = b.to_pandas()
        df = df[(df.day >= 140) & (df.day <= 146)]
        df = df[df.instance_id.isin(first.keys())] if len(df) else df
        for r in df.itertuples(index=False):
            if r.instance_id not in info:
                info[r.instance_id] = (r.model_id, r.params_b, r.gpu_mem_alloc, r.workload)
print(json.dumps({"instances_with_model": len(info), "of": len(first)}), flush=True)

# ---- 3. per (cluster, model): merged intervals -> cold activations, scale-outs
span_h = (t_max - t_min + W) / 3600
by = collections.defaultdict(list)
for iid, t0 in first.items():
    if iid in info:
        by[(clus[iid], info[iid][0])].append((t0, last[iid] + W, iid))
per_cluster = collections.defaultdict(lambda: {"cold": 0, "scale_out": 0, "models": set(), "births": 0,
                                               "cold_params": [], "cold_alloc": [], "cold_gaps_h": [],
                                               "cold_models": collections.Counter()})
for (c, m), iv in by.items():
    iv.sort()
    pc = per_cluster[c]
    pc["models"].add(m)
    end, prev_end = None, None
    for t0, t1, iid in iv:
        born_inside = t0 > t_min
        if born_inside:
            pc["births"] += 1
        if end is None or t0 > end:                       # nothing of this model was running
            if born_inside:
                pc["cold"] += 1
                _, pb, alloc, _ = info[iid]
                pc["cold_params"].append(pb)
                pc["cold_alloc"].append(alloc)
                pc["cold_models"][m] += 1
                if end is not None:
                    pc["cold_gaps_h"].append((t0 - end) / 3600)
            end = t1
        else:
            if born_inside:
                pc["scale_out"] += 1
            end = max(end, t1)


def q(xs, p):
    xs = sorted(x for x in xs if x == x and x is not None)
    return round(xs[min(len(xs) - 1, int(p * len(xs)))], 2) if xs else None


rows = []
for c, pc in per_cluster.items():
    rows.append({"cluster": c[-12:], "models": len(pc["models"]), "births": pc["births"], "cold": pc["cold"],
                 "scale_out": pc["scale_out"], "cold_per_h": round(pc["cold"] / span_h, 2),
                 "models_cold_started": len(pc["cold_models"]),
                 "repeat_cold_share": round(sum(v for v in pc["cold_models"].values() if v > 1) / max(1, pc["cold"]), 3),
                 "cold_params_b_p50": q(pc["cold_params"], .5), "cold_params_b_p90": q(pc["cold_params"], .9),
                 "cold_alloc_gib_p50": q(pc["cold_alloc"], .5), "cold_alloc_gib_p90": q(pc["cold_alloc"], .9),
                 "gap_h_p50": q(pc["cold_gaps_h"], .5)})
rows.sort(key=lambda r: -r["cold"])
allc = [x for pc in per_cluster.values() for x in pc["cold_params"]]
size_mix = collections.Counter()
for x in allc:
    size_mix["<=2B" if x <= 2 else "<=10B" if x <= 10 else "<=40B" if x <= 40 else "<=100B" if x <= 100 else ">100B"] += 1
out = {"week_span_h": round(span_h, 1), "instances": len(first), "with_model": len(info),
       "clusters": len(per_cluster), "cold_total": sum(r["cold"] for r in rows),
       "scale_out_total": sum(r["scale_out"] for r in rows),
       "cold_size_mix": dict(size_mix), "top_clusters": rows[:15]}
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "top_clusters"}))
for r in rows[:15]:
    print(json.dumps(r))
