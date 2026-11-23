"""Merge the chunks of a MaaS-trace replay campaign (run_maas_replay.sh) into one set of tables.
  python3 -I merge_replay.py <campaign_dir>     -> <campaign_dir>/merged.md, merged.json
A chunk counts when all three systems finished it. Misses only (hits cost the same calibrated IPC
attach in every system); "total" = making room on the cards + restore."""
import collections
import json
import math
import os
import sys

C = sys.argv[1]
SYS = ["fluidpool_v2", "janus", "sglang"]
REF = "fluidpool_v2"
SLOW = ("file", "lssd", "rstage")


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))] if xs else None


def stat(xs):
    if not xs:
        return None
    return {"n": len(xs), "mean": round(sum(xs) / len(xs), 3), "p50": round(pct(xs, .5), 3),
            "p95": round(pct(xs, .95), 3), "p99": round(pct(xs, .99), 3), "max": round(max(xs), 3)}


def fam(label):
    m = label.split("@")[0]
    return {"qwen3": "0.6B", "9g": "8B", "qwen36": "35B", "clover": "35B", "glm53": "GLM 705 GiB"}[m.split("-")[0]]


parts, R, ST = [], {s: [] for s in SYS}, {s: [] for s in SYS}
seg_meta = {}
for name in sorted(os.listdir(C)):
    d = os.path.join(C, name)
    if not (name.startswith("part") and all(os.path.exists(os.path.join(d, s, "summary.json")) for s in SYS)):
        continue
    tr = json.load(open(os.path.join(d, "trace_events.json")))
    sch = json.load(open(os.path.join(d, "burst_schedule.json")))["events"]
    emer = {e["id"] for e in sch if e.get("emergency")}
    seg_of, k = {}, 0
    for sg in tr["segments"]:
        seg_meta[sg["id"]] = {"period": sg["period"], "cluster": sg["cluster"][-8:], "part": name}
        for _ in sg["requests"]:
            seg_of[k] = sg["id"]
            k += 1
    parts.append(name)
    for s in SYS:
        for line in open(os.path.join(d, s, "run.log")):
            if not line.startswith("{"):
                continue
            r = json.loads(line)
            if r.get("event") == "state" and r.get("phase") != "warmup":
                ST[s].append(r)
            if r.get("event") != "request" or r.get("phase") == "warmup":
                continue
            r["seg"], r["part"] = seg_of.get(r["i"]), name
            r["emergency"] = bool(set(r.get("bursts") or []) & emer)
            R[s].append(r)

miss = lambda r: r["kind"] != "ipc_hit"
out = {"parts": parts, "systems": {}, "groups": {}, "per_slice": {}, "per_cluster": {}, "families": {}}
md = [f"# MaaS-trace replay: {len(parts)} chunk(s) merged ({', '.join(parts)})\n"]
n_seg = len({r['seg'] for r in R[REF]})
md.append(f"{n_seg} trace slices (cluster x 6-hour period), {len(R[REF])} requests, "
          f"{sum(1 for r in R[REF] if miss(r))} misses per system (identical sequence in every system: "
          f"{len({tuple((r['part'], r['i'], miss(r)) for r in R[s]) for s in SYS}) == 1}).\n")

GROUPS = collections.OrderedDict([
    ("all misses", lambda r: miss(r)),
    ("peak periods", lambda r: miss(r) and "peak" in seg_meta[r["seg"]]["period"]),
    ("trough periods", lambda r: miss(r) and "trough" in seg_meta[r["seg"]]["period"]),
    ("surge periods", lambda r: miss(r) and "surge" in seg_meta[r["seg"]]["period"]),
    ("during an emergency", lambda r: miss(r) and r["emergency"]),
    ("a burst on the node", lambda r: miss(r) and bool(r.get("burst_kinds_on_node"))),
    ("burst fired in flight", lambda r: miss(r) and bool(r.get("during_bursts"))),
])
for key, title in (("total_s", "making room + restore"), ("latency_s", "restore only")):
    md.append(f"\n## Activation latency of misses, {title} (s): mean / p50 / p95 / p99\n")
    md.append("| group | n | " + " | ".join(SYS) + " | janus / v2 (mean, p95) | sglang / v2 (mean, p95) |")
    md.append("|---|---|" + "---|" * (len(SYS) + 2))
    for g, f in GROUPS.items():
        S = {s: stat([r[key] for r in R[s] if f(r)]) for s in SYS}
        if not S[REF]:
            continue
        out["groups"].setdefault(key, {})[g] = S
        cell = lambda x: f"{x['mean']:.2f} / {x['p50']:.2f} / {x['p95']:.2f} / {x['p99']:.2f}" if x else "-"
        rat = lambda b: (f"{S[b]['mean'] / S[REF]['mean']:.1f}x, {S[b]['p95'] / S[REF]['p95']:.1f}x"
                         if S[b] and S[REF]['mean'] > 0 and S[REF]['p95'] > 0 else "-")
        md.append(f"| {g} | {S[REF]['n']} | " + " | ".join(cell(S[s]) for s in SYS) + f" | {rat('janus')} | {rat('sglang')} |")

md.append("\n## How misses were served\n")
md.append("| | " + " | ".join(SYS) + " |")
md.append("|---|" + "---|" * len(SYS))
rows = collections.OrderedDict()
for s in SYS:
    ms = [r for r in R[s] if miss(r)]
    cold = sum(1 for r in ms if "cold" in r["kind"])
    tot = slow = 0.0
    anyslow = 0
    for r in ms:
        pg = r.get("paths_GiB") or {}
        t = sum(pg.values()) or r.get("GiB") or 0
        c = sum(v for k, v in pg.items() if k in SLOW)
        if not pg and "cold" in r["kind"]:
            c = t
        tot, slow, anyslow = tot + t, slow + c, anyslow + (c > 0.01)
    pairs = [x["pairs"] for x in ST[s]]
    byts = [x["bytes"] for x in ST[s]]
    out["systems"][s] = {"misses": len(ms), "cold": cold, "disk_byte_share": round(slow / max(tot, 1e-9), 4),
                         "activations_reading_disk": anyslow, "kinds": dict(collections.Counter(r["kind"] for r in ms)),
                         "warm_pairs_mean": round(sum(pairs) / len(pairs), 4) if pairs else None,
                         "warm_pairs_min": min(pairs) if pairs else None,
                         "warm_bytes_mean": round(sum(byts) / len(byts), 4) if byts else None}
for label, k, fmt in (("cold activations", "cold", "{}"), ("activations reading any disk byte", "activations_reading_disk", "{}"),
                      ("bytes read from disk / file", "disk_byte_share", "{:.1%}"),
                      ("(model, home) pairs warm at waves, mean", "warm_pairs_mean", "{:.1%}"),
                      ("(model, home) pairs warm at waves, min", "warm_pairs_min", "{:.1%}"),
                      ("bytes warm at waves, mean", "warm_bytes_mean", "{:.1%}")):
    md.append(f"| {label} | " + " | ".join(fmt.format(out['systems'][s][k]) if out['systems'][s][k] is not None else "-"
                                         for s in SYS) + " |")
md.append("| kinds | " + " | ".join(", ".join(f"{a} {b}" for a, b in sorted(out['systems'][s]['kinds'].items())) for s in SYS) + " |")

# per slice and per cluster: ratio of mean miss time (total_s)
def means(key_of):
    agg = {s: collections.defaultdict(list) for s in SYS}
    for s in SYS:
        for r in R[s]:
            if miss(r):
                agg[s][key_of(r)].append(r["total_s"])
    keys = sorted(set(agg[REF]) & set(agg["janus"]) & set(agg["sglang"]))
    return {k: {s: round(sum(agg[s][k]) / len(agg[s][k]), 3) for s in SYS} | {"misses": len(agg[REF][k])} for k in keys}


for what, key_of, store in (("slice", lambda r: r["seg"], "per_slice"),
                            ("cluster", lambda r: seg_meta[r["seg"]]["cluster"], "per_cluster")):
    M = means(key_of)
    out[store] = M
    md.append(f"\n## Per {what}: ratio of mean miss time to fluidpool_v2 ({len(M)} {what}s with misses)\n")
    md.append("| baseline | v2 faster in | geometric mean ratio | median ratio | min ratio | max ratio |")
    md.append("|---|---|---|---|---|---|")
    for b in ("janus", "sglang"):
        rs = [v[b] / v[REF] for v in M.values() if v[REF] > 0]
        if not rs:
            continue
        gm = math.exp(sum(math.log(x) for x in rs) / len(rs))
        out[store + "_" + b] = {"won": sum(1 for x in rs if x > 1), "of": len(rs), "geo_mean": round(gm, 2),
                                "median": round(pct(rs, .5), 2), "min": round(min(rs), 2), "max": round(max(rs), 2)}
        o = out[store + "_" + b]
        md.append(f"| {b} | {o['won']}/{o['of']} | {o['geo_mean']}x | {o['median']}x | {o['min']}x | {o['max']}x |")

md.append("\n## By model family: mean miss time, total (s)\n")
md.append("| family | misses | " + " | ".join(SYS) + " |")
md.append("|---|---|" + "---|" * len(SYS))
for fm in ("0.6B", "8B", "35B", "GLM 705 GiB"):
    S = {s: [r["total_s"] for r in R[s] if miss(r) and fam(r["what"]) == fm] for s in SYS}
    if S[REF]:
        out["families"][fm] = {s: stat(S[s]) for s in SYS}
        md.append(f"| {fm} | {len(S[REF])} | " + " | ".join(f"{sum(S[s]) / len(S[s]):.2f}" if S[s] else "-" for s in SYS) + " |")

md.append("\n## Per slice detail\n")
md.append("| slice | period | misses | " + " | ".join(SYS) + " |")
md.append("|---|---|---|" + "---|" * len(SYS))
for k, v in out["per_slice"].items():
    md.append(f"| {k} | {seg_meta[k]['period']} | {v['misses']} | " + " | ".join(f"{v[s]:.2f}" for s in SYS) + " |")
json.dump(out, open(os.path.join(C, "merged.json"), "w"), indent=1)
open(os.path.join(C, "merged.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md[:40]))
