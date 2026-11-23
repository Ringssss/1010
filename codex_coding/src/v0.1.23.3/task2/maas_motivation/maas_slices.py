"""MaaS trace (cluster-trace-v2026-maas, ATC'26) -> FluidPool workload slices.

  maas_slices.py build   <data_dir> <cache.parquet>                 instance table (one pass, cached)
  maas_slices.py survey  <cache.parquet> <series.csv> <out.json>    every cluster x 6-hour block
  maas_slices.py events  <cache.parquet> <series.csv> <survey.json> <out.json> [--per-slice 24]
                         [--clusters N] [--periods peak,trough,surge]

Model of a slice (cluster c, 6-hour block b of the one-week table):
  * an *activation* is the birth of an instance inside the block. It is "cold" when the model had
    no instance in the cluster just before (merged lifetimes per (cluster, model)), else a
    "scale-out". Each activation becomes a FluidPool request (model, node).
  * models are mapped by size class onto the physical catalog (--catalog big of maas3_run.py):
        <=2B -> qwen3-0.6b      (2,10]B -> 9g-8b, 9g-8b-v1, 9g-8b-v2
        (10,40]B -> qwen36-35b, -v1, -v2, -v3, clover-35b, -v1, -v2       >40B -> glm53 (both halves)
    within a class, the slice's most active trace models take the physical models in order;
    the rest of the cluster is "other tenants".
  * node: the k-th concurrently alive instance of a trace model goes to the k-th home of its
    physical model (so scale-outs land on other nodes; more than the homes -> the last home).
  * tenant pressure: the cluster's GPU memory in use (alloc - stranded, 5-min windows) over the
    block, normalised by the cluster's own weekly min/max -> `series` (drives burst rate and
    DRAM size in maas3_run.py); `surge_at` = request index of the block's steepest rise.
  * periods per cluster: peak (most mapped activations), trough (fewest, but >= --min-events),
    surge (largest 1-hour rise of tenant memory). Requests are capped per slice by an even
    subsample in time.
"""
import collections
import glob
import json
import os
import sys

BLOCK = 6 * 3600
W = 300
CLASSES = [("tiny", 2), ("small", 10), ("mid", 40), ("large", 1e9)]
PHYS = {"tiny": ["qwen3-0.6b"], "small": ["9g-8b", "9g-8b-v1", "9g-8b-v2"],
        "mid": ["qwen36-35b", "qwen36-35b-v1", "qwen36-35b-v2", "qwen36-35b-v3",
                "clover-35b", "clover-35b-v1", "clover-35b-v2"],
        "large": ["glm53"]}
# homes as in maas3_run.py (base + VARIANTS); glm53 is the two-node model
HOMES = {"9g-8b": ["node27", "node29", "node28", "node30"],
         "qwen36-35b": ["node27", "node29", "node28", "node30"],
         "qwen3-0.6b": ["node27", "node29"],
         "clover-35b": ["node29", "node27", "node30"],
         "qwen36-35b-v1": ["node27", "node29", "node28"], "9g-8b-v1": ["node27", "node28", "node29"],
         "clover-35b-v1": ["node29", "node30"], "qwen36-35b-v2": ["node29", "node27", "node30"],
         "9g-8b-v2": ["node30", "node29", "node27"], "clover-35b-v2": ["node27", "node28"],
         "qwen36-35b-v3": ["node27", "node30", "node29"]}


def cls_of(pb):
    pb = 0.0 if pb is None or pb != pb else pb
    for name, hi in CLASSES:
        if pb <= hi:
            return name
    return "large"


def build(data, cache):
    import pandas as pd
    import pyarrow.parquet as pq
    first, last, clus = {}, {}, {}
    for f in sorted(glob.glob(os.path.join(data, "instance_week_5min", "*.parquet"))):
        for b in pq.ParquetFile(f).iter_batches(batch_size=1 << 20, columns=["instance_id", "time_s", "cluster_id"]):
            df = b.to_pandas()
            g = df.groupby("instance_id").agg(t0=("time_s", "min"), t1=("time_s", "max"), c=("cluster_id", "first"))
            for iid, t0, t1, c in zip(g.index, g.t0, g.t1, g.c):
                if iid in first:
                    if t0 < first[iid]:
                        first[iid] = int(t0)
                    if t1 > last[iid]:
                        last[iid] = int(t1)
                else:
                    first[iid], last[iid], clus[iid] = int(t0), int(t1), c
        print(json.dumps({"file": os.path.basename(f), "instances": len(first)}), flush=True)
    info = {}
    for f in sorted(glob.glob(os.path.join(data, "instance_daily", "*.parquet"))):
        for b in pq.ParquetFile(f).iter_batches(batch_size=1 << 20, columns=["day", "instance_id", "model_id",
                                                                             "params_b", "gpu_mem_alloc"]):
            df = b.to_pandas()
            df = df[(df.day >= 140) & (df.day <= 146)]
            for iid, m, pb, al in zip(df.instance_id, df.model_id, df.params_b, df.gpu_mem_alloc):
                if iid in first and iid not in info:
                    info[iid] = (m, pb, al)
    ids = [i for i in first if i in info]
    t = pd.DataFrame({"cluster": [clus[i] for i in ids], "model": [info[i][0] for i in ids],
                      "params_b": [info[i][1] for i in ids], "alloc": [info[i][2] for i in ids],
                      "t0": [first[i] for i in ids], "t1": [last[i] + W for i in ids]})
    t.to_parquet(cache)
    print(json.dumps({"cached": len(t), "path": cache}))


def load(cache, series_csv):
    import pandas as pd
    t = pd.read_parquet(cache)
    t_min = int(t.t0.min())
    s = pd.read_csv(series_csv)
    s["used"] = s["alloc"] - s["stranded"]
    ser = {}
    for c, g in s.groupby("cluster_id"):
        g = g.sort_values("time_s")
        lo, hi = g.used.min(), g.used.max()
        ser[c] = (g.time_s.to_numpy(), ((g.used - lo) / max(hi - lo, 1e-9)).to_numpy())
    return t, t_min, ser


def activations(t, t_min):
    """[(cluster, model, cls, t0, kind, alive_rank)] for births inside the week, in time order."""
    out = []
    for (c, m), g in t.groupby(["cluster", "model"], sort=False):
        iv = sorted(zip(g.t0.tolist(), g.t1.tolist(), g.params_b.tolist()))
        alive, end = [], None                         # end times of alive instances (sorted)
        for t0, t1, pb in iv:
            alive = [e for e in alive if e > t0]
            kind = "cold" if not alive else "scale_out"
            rank = len(alive)
            alive.append(t1)
            if t0 > t_min:
                out.append((c, m, cls_of(pb), t0, kind, rank))
    out.sort(key=lambda x: x[3])
    return out


def window(ser, c, lo, hi):
    if c not in ser:
        return []
    ts, ys = ser[c]
    return [round(float(y), 4) for x, y in zip(ts, ys) if lo <= x < hi and y == y]     # drop NaN


def survey(cache, series_csv, out):
    t, t_min, ser = load(cache, series_csv)
    acts = activations(t, t_min)
    nb = int((int(t.t1.max()) - t_min) // BLOCK) + 1
    S = collections.defaultdict(lambda: {"births": 0, "cold": 0, "by_cls": collections.Counter(),
                                         "models": collections.defaultdict(set)})
    for c, m, k, t0, kind, rank in acts:
        b = (t0 - t_min) // BLOCK
        s = S[(c, b)]
        s["births"] += 1
        s["cold"] += kind == "cold"
        s["by_cls"][k] += 1
        s["models"][k].add(m)
    rows = []
    for (c, b), s in S.items():
        w = window(ser, c, t_min + b * BLOCK, t_min + (b + 1) * BLOCK)
        rise = max((w[i + 12] - w[i] for i in range(len(w) - 12)), default=0.0)
        mapped = sum(min(len(s["models"][k]), len(PHYS[k])) for k in PHYS)
        rows.append({"cluster": c, "block": int(b), "births": s["births"], "cold": s["cold"],
                     "by_cls": dict(s["by_cls"]), "models_by_cls": {k: len(v) for k, v in s["models"].items()},
                     "mapped_models": mapped, "tenant_mean": round(sum(w) / len(w), 3) if w else None,
                     "tenant_rise_1h": round(rise, 3)})
    json.dump({"t_min": t_min, "blocks": nb, "slices": rows}, open(out, "w"))
    cl = collections.Counter(r["cluster"] for r in rows)
    print(json.dumps({"slices": len(rows), "clusters": len(cl), "blocks": nb,
                      "births_total": sum(r["births"] for r in rows)}))


def events(cache, series_csv, survey_json, out, per_slice=24, nclusters=0, periods=("peak", "trough", "surge"),
           min_events=12, chunks=1):
    t, t_min, ser = load(cache, series_csv)
    acts = activations(t, t_min)
    sv = json.load(open(survey_json))
    by_c = collections.defaultdict(list)
    for r in sv["slices"]:
        by_c[r["cluster"]].append(r)
    act_by = collections.defaultdict(list)
    for a in acts:
        act_by[(a[0], (a[3] - t_min) // BLOCK)].append(a)

    def requests_of(c, b):
        """Mapped requests of slice (c, b): [(label, [(model, node)]), t, kind]."""
        A = act_by[(c, b)]
        rank = {k: collections.Counter() for k in PHYS}
        for _, m, k, _, _, _ in A:
            rank[k][m] += 1
        phys = {}
        for k in PHYS:
            for (m, _), p in zip(rank[k].most_common(len(PHYS[k])), PHYS[k]):
                phys[m] = p
        out = []
        for _, m, k, t0, kind, r in A:
            p = phys.get(m)
            if p is None:
                continue
            if p == "glm53":
                out.append(("glm53", [["glm53-n28", "node28"], ["glm53-n30", "node30"]], t0, kind))
            else:
                n = HOMES[p][min(r, len(HOMES[p]) - 1)]
                out.append((f"{p}@{n}", [[p, n]], t0, kind))
        return out, phys

    scored = []
    for c, rows in by_c.items():
        cand = {}
        for r in rows:
            reqs, _ = requests_of(c, r["block"])
            cand[r["block"]] = (len(reqs), r)
        ok = {b: v for b, v in cand.items() if v[0] >= min_events}
        if not ok:
            continue
        scored.append((sum(v[0] for v in ok.values()), c, ok))
    scored.sort(key=lambda x: -x[0])
    if nclusters:
        scored = scored[:nclusters]
    segs = []
    for _, c, ok in scored:
        pick = {}
        if "peak" in periods:
            pick["peak"] = max(ok, key=lambda b: ok[b][0])
        if "trough" in periods:
            pick["trough"] = min(ok, key=lambda b: ok[b][0])
        if "surge" in periods:
            pick["surge"] = max(ok, key=lambda b: ok[b][1]["tenant_rise_1h"])
        merged = collections.OrderedDict()               # one block chosen for two periods -> one segment
        for per, b in pick.items():
            merged.setdefault(b, []).append(per)
        for b, pers in merged.items():
            per = "+".join(pers)
            reqs, phys = requests_of(c, b)
            if len(reqs) > per_slice:                    # even subsample in time, order kept
                step = len(reqs) / per_slice
                reqs = [reqs[int(i * step)] for i in range(per_slice)]
            lo = t_min + b * BLOCK
            w = window(ser, c, lo, lo + BLOCK)
            # request index of the steepest 1-hour rise of tenant memory in this block
            surge_t = None
            if len(w) > 12:
                i = max(range(len(w) - 12), key=lambda i: w[i + 12] - w[i])
                surge_t = lo + (i + 12) * W
            surge_at = 0 if surge_t is None else sum(1 for x in reqs if x[2] < surge_t)
            segs.append({"id": f"{c[-8:]}-{per}-b{b}", "cluster": c, "block": b, "period": per,
                         "requests": [[lbl, apps] for lbl, apps, _, _ in reqs],
                         "kinds": [k for _, _, _, k in reqs], "series": w, "surge_at": min(surge_at, len(reqs) - 1),
                         "tenant_rise_1h": ok[b][1]["tenant_rise_1h"], "mapped": phys,
                         "activations_in_block": ok[b][0]})
    meta = {"per_slice": per_slice, "periods": list(periods), "clusters": len(scored),
            "segments": len(segs), "requests": sum(len(s["requests"]) for s in segs)}
    json.dump({"meta": meta, "segments": segs}, open(out, "w"))
    if chunks > 1:                                       # clusters dealt round-robin: chunks of similar load
        order = list(dict.fromkeys(sg["cluster"] for sg in segs))
        for i in range(chunks):
            mine = set(order[i::chunks])
            part = [sg for sg in segs if sg["cluster"] in mine]
            json.dump({"meta": {**meta, "chunk": i, "of": chunks, "segments": len(part),
                                "requests": sum(len(x["requests"]) for x in part)}, "segments": part},
                      open(out.replace(".json", f"_part{i}.json"), "w"))
    print(json.dumps({"clusters": len(scored), "segments": len(segs), "requests": sum(len(s["requests"]) for s in segs)}))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build":
        build(sys.argv[2], sys.argv[3])
    elif cmd == "survey":
        survey(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "events":
        kw = {}
        args = sys.argv[6:]
        for i in range(0, len(args), 2):
            k, v = args[i].lstrip("-").replace("-", "_"), args[i + 1]
            kw[k] = tuple(v.split(",")) if k == "periods" else int(v)
        if "clusters" in kw:
            kw["nclusters"] = kw.pop("clusters")
        events(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], **kw)
