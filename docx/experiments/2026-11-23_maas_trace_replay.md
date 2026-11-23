# MaaS-trace replay: fluidpool_v2 vs Janus-style vs SGLang-style (2026-11-21 → 11-23)

Development tag `v0.1.23.3 / task2`.
- Results: `codex_coding/results/v0.1.23.3/task2/maas_replay/replay_r01/`.
- Merged tables: `merged.md` / `merged.json`.
- Per-chunk runs: `part0`–`part3`. The failed first attempt of chunk 1 is kept in
  `part1_fail_nan_hang/`.

## Setup

- **Workload: the Alibaba MaaS trace** (cluster-trace-v2026-maas, ATC'26). Each instance birth inside the trace
  week is one activation request.
  - Code: `maas_motivation/maas_slices.py` (build → survey → events).
  - **Slices:** 43 clusters × the 6-hour periods `peak` (most mapped activations), `trough` (fewest,
    ≥ 12) and `surge` (fastest 1-hour rise of tenant HBM). A block chosen twice is one segment, so
    there are 123 segments.
  - **Requests:** 16 per segment, an even subsample in time, 1,956 in total, run in 4 chunks.
- **Model mapping by size class onto the 13-model physical catalog** (`--catalog big`, ~1.2 TiB):

  | Trace class | Physical models |
  |---|---|
  | ≤ 2B | qwen3-0.6b |
  | ≤ 10B | 9g-8b, 9g-8b-v1, 9g-8b-v2 |
  | ≤ 40B | 7 × 35B (Qwen3.6, Clover, and their variants) |
  | > 40B | GLM-5.3 (705 GiB) |

  The k-th concurrently alive instance of a model lands on its k-th home node.
- **Tenant pressure (`maas3_run.py make_trace_schedule`):**
  - Burst rate and DRAM size follow the cluster's real tenant-HBM curve over that block.
  - **Emergency, once per segment, at the steepest rise:** on one node a tenant grabs DRAM on all 8
    NUMA nodes and two HCA ports are saturated (plus NVMe reads), while another node loses two
    serving cards. Everything except the card takeover fires mid-restore.
- **Hardware and systems:** all four nodes (node27–30). fluidpool_v2, Janus-style and SGLang-style,
  each chunk with fresh daemons and a frozen source snapshot. The same request and burst sequence
  in every system (checked).
- **Commands:**

  ```
  python maas_slices.py build <data> .local_artifacts/maas_instances.parquet
  python maas_slices.py survey ...
  python maas_slices.py events ... --per-slice 16 --chunks 4
  bash pool/run_maas_replay.sh <replay_r01> <maas_replay/events16>     # chunks → part0..3, merged after each
  python3 -I pool/merge_replay.py <replay_r01>
  ```

## Results

All 4 chunks completed, 0 tracebacks. 1,881 requests reached the measured part; 414 were misses in
each system. 108 slices in 40 clusters had misses.

**Misses, making room + restore** (s; mean / p50 / p95 / p99):

| | fluidpool_v2 | Janus-style | SGLang-style |
|---|---|---|---|
| all misses | **2.62 / 0.86 / 9.73 / 34.2** | 15.95 / 9.91 / 86.4 / 105.8 | 14.90 / 10.26 / 66.3 / 73.1 |
| restore only | **1.14 / 0.75 / 4.20 / 9.11** | 12.17 / 7.96 / 66.0 / 68.9 | 14.90 / 10.26 / 66.3 / 73.1 |
| during an emergency (99) | **2.38** mean | 11.79 | 12.60 |

How the misses were served:

| | fluidpool_v2 | Janus-style | SGLang-style |
|---|---|---|---|
| cold activations | **0** | 244 | 414 |
| bytes from disk / file | **2.6%** | 86.0% | 100% |
| (model, home) pairs warm, mean / min | **98% / 56%** | 62% / 29% | 21% / 9% |

Ratio of baseline to fluidpool_v2 (geometric mean of per-cluster or per-slice mean miss time):

| baseline | per cluster: v2 faster | per cluster: ratio | per slice: v2 faster | per slice: ratio |
|---|---|---|---|---|
| Janus-style | 40/40 | 5.8× | 102/108 | 5.0× |
| SGLang-style | 40/40 | 7.0× | 107/108 | 7.5× |

By model family, mean total time (s):

| family | fluidpool_v2 | Janus-style | SGLang-style |
|---|---|---|---|
| 0.6B | 0.32 | 2.58 | 0.33 |
| 8B | 1.33 | 2.95 | 3.28 |
| 35B | 2.61 | 11.43 | 13.15 |
| GLM-5.3 | 7.61 | 83.36 | 64.73 |

## Where fluidpool_v2 does not win

1. **6 of 108 slices.** Each has 1–4 misses. 5 lose to Janus-style, by tens to hundreds of ms
   except one (12.9 vs 11.7 s); 1 loses to SGLang-style (12.9 vs 10.3 s).
2. **0.6B ties SGLang-style** (0.32 vs 0.33 s): the planning overhead equals the transfer.
3. **The tail is making room, not restoring.**
   - 56% of fluidpool_v2's miss time is demotion of the model leaving the cards (`evict_s`).
   - 15 misses spent more than 10 s there; the worst took 88.7 s against a 1.2 s restore.
   - For comparison, Janus-style spends 24% of its time there; SGLang-style 0% (it drops models).
   - **Next fix:** take demotion off the request path (asynchronous, with the HBM-first landing).

## Caveats

- **Restore-only experiment:** weights ready in HBM, not first token. The 7 variants carry
  meaningless weights.
- **The trace has no request-level records and no node placement:** activations are instance
  births, and node placement is our rule.
- **One run per chunk.**
