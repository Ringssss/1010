schedule: {"seed": 1, "requests": 492, "calm": 0, "burst_load": 2.0, "amp": 40, "kinds": ["dram", "ib", "ssd_rd", "ssd_wr", "hbm_idle", "hbm_serve", "h2d"], "tenant_container": "maas:events16_part0.json", "sha256": "c6c9b4b0982c63cc914bd3ba16c35b9b76e4c03b75e9973399d0ed968c591abc", "events": 225, "by_kind": {"dram": 50, "hbm_serve": 43, "ib": 50, "ssd_rd": 40, "ssd_wr": 12, "hbm_idle": 19, "h2d": 11}, "during": 121, "mean_concurrency": 1.75, "max_concurrency": 7, "requests_without_burst": 173}

same request sequence and hit/miss pattern in every system: True

### Activation latency: restore only

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 489 | 0.17 / 0.01 / 0.80 / 2.04 | 2.09 / 0.01 / 11.09 / 59.44 | 2.59 / 0.01 / 11.09 / 59.44 | 12.4x, 14.0x | 15.3x, 14.0x |
| misses only | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.6x | 15.8x, 38.6x |
| burst part, all | 489 | 0.17 / 0.01 / 0.80 / 2.04 | 2.09 / 0.01 / 11.09 / 59.44 | 2.59 / 0.01 / 11.09 / 59.44 | 12.4x, 14.0x | 15.3x, 14.0x |
| burst part, misses | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.6x | 15.8x, 38.6x |
| misses, a burst on the node | 33 | 0.65 / 0.77 / 1.45 / 2.96 | 9.18 / 0.85 / 56.87 / 59.44 | 10.78 / 10.70 / 56.87 / 59.44 | 14.1x, 39.3x | 16.5x, 39.3x |
| misses, no burst on the node | 82 | 0.71 / 0.77 / 1.54 / 2.96 | 8.73 / 2.55 / 59.44 / 59.44 | 11.06 / 10.70 / 59.44 / 59.44 | 12.3x, 38.6x | 15.6x, 38.6x |
| misses, burst fired in flight | 44 | 0.59 / 0.77 / 0.80 / 1.45 | 5.99 / 0.85 / 11.09 / 59.44 | 8.12 / 10.70 / 11.09 / 59.44 | 10.2x, 14.0x | 13.8x, 14.0x |
| misses, dram on the node | 5 | 0.54 / 0.38 / 1.45 / 1.45 | 14.17 / 0.38 / 59.44 / 59.44 | 14.64 / 2.55 / 59.44 / 59.44 | 26.1x, 41.1x | 27.0x, 41.1x |
| misses, ib on the node | 8 | 0.67 / 0.77 / 1.41 / 1.41 | 10.12 / 0.85 / 56.87 / 56.87 | 13.18 / 10.70 / 56.87 / 56.87 | 15.2x, 40.4x | 19.8x, 40.4x |
| misses, ssd_rd on the node | 7 | 0.72 / 0.80 / 1.45 / 1.45 | 14.87 / 11.09 / 59.44 / 59.44 | 15.18 / 11.09 / 59.44 / 59.44 | 20.6x, 41.1x | 21.1x, 41.1x |
| misses, ssd_wr on the node | 7 | 1.02 / 0.77 / 2.96 / 2.96 | 14.77 / 10.70 / 56.87 / 56.87 | 15.08 / 10.70 / 56.87 / 56.87 | 14.5x, 19.2x | 14.8x, 19.2x |
| misses, hbm_idle on the node | 6 | 0.46 / 0.38 / 0.80 / 0.80 | 3.90 / 0.38 / 11.09 / 11.09 | 5.02 / 2.55 / 11.09 / 11.09 | 8.4x, 14.0x | 10.8x, 14.0x |
| misses, hbm_serve on the node | 13 | 0.49 / 0.38 / 0.80 / 0.80 | 3.63 / 0.38 / 11.09 / 11.09 | 5.45 / 2.55 / 11.09 / 11.09 | 7.4x, 14.0x | 11.2x, 14.0x |
| misses, h2d on the node | 1 | 0.06 / 0.06 / 0.06 / 0.06 | 0.06 / 0.06 / 0.06 / 0.06 | 0.26 / 0.26 / 0.26 / 0.26 | 1.0x, 1.0x | 4.2x, 4.2x |
| trace: peak periods, misses | 42 | 0.64 / 0.77 / 1.45 / 2.96 | 8.29 / 2.55 / 56.87 / 59.44 | 9.95 / 10.70 / 56.87 / 59.44 | 13.0x, 39.3x | 15.6x, 39.3x |
| trace: surge periods, misses | 42 | 0.72 / 0.77 / 1.54 / 2.87 | 11.42 / 2.55 / 59.44 / 59.44 | 13.01 / 10.70 / 59.44 / 59.44 | 15.8x, 38.6x | 18.0x, 38.6x |
| trace: trough periods, misses | 42 | 0.74 / 0.77 / 1.41 / 2.96 | 8.78 / 2.55 / 56.87 / 59.44 | 11.64 / 10.70 / 56.87 / 59.44 | 11.9x, 40.4x | 15.7x, 40.4x |
| trace: misses during an emergency | 31 | 0.53 / 0.38 / 0.80 / 0.80 | 3.98 / 0.80 / 11.09 / 11.09 | 6.32 / 2.55 / 11.09 / 11.09 | 7.5x, 14.0x | 11.8x, 14.0x |
| trace: misses outside emergencies | 84 | 0.75 / 0.77 / 2.04 / 2.96 | 10.66 / 2.55 / 59.44 / 59.44 | 12.70 / 10.70 / 59.44 / 59.44 | 14.2x, 29.1x | 16.9x, 29.1x |

### Activation latency: making room on the cards + restore

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 489 | 0.17 / 0.01 / 0.80 / 2.04 | 2.09 / 0.01 / 11.09 / 59.44 | 2.59 / 0.01 / 11.09 / 59.44 | 12.3x, 14.0x | 15.2x, 14.0x |
| misses only | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.5x | 15.8x, 38.5x |
| burst part, all | 489 | 0.17 / 0.01 / 0.80 / 2.04 | 2.09 / 0.01 / 11.09 / 59.44 | 2.59 / 0.01 / 11.09 / 59.44 | 12.3x, 14.0x | 15.2x, 14.0x |
| burst part, misses | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.5x | 15.8x, 38.5x |
| misses, a burst on the node | 33 | 0.65 / 0.77 / 1.45 / 2.96 | 9.18 / 0.85 / 56.87 / 59.44 | 10.78 / 10.70 / 56.87 / 59.44 | 14.1x, 39.3x | 16.5x, 39.3x |
| misses, no burst on the node | 82 | 0.71 / 0.77 / 1.54 / 2.96 | 8.73 / 2.55 / 59.44 / 59.44 | 11.06 / 10.70 / 59.44 / 59.44 | 12.3x, 38.5x | 15.6x, 38.5x |
| misses, burst fired in flight | 44 | 0.59 / 0.77 / 0.80 / 1.45 | 5.99 / 0.85 / 11.09 / 59.44 | 8.12 / 10.70 / 11.09 / 59.44 | 10.2x, 14.0x | 13.8x, 14.0x |
| misses, dram on the node | 5 | 0.54 / 0.38 / 1.45 / 1.45 | 14.17 / 0.38 / 59.44 / 59.44 | 14.64 / 2.55 / 59.44 / 59.44 | 26.1x, 41.1x | 27.0x, 41.1x |
| misses, ib on the node | 8 | 0.67 / 0.77 / 1.41 / 1.41 | 10.12 / 0.85 / 56.87 / 56.87 | 13.18 / 10.70 / 56.87 / 56.87 | 15.2x, 40.4x | 19.8x, 40.4x |
| misses, ssd_rd on the node | 7 | 0.72 / 0.80 / 1.45 / 1.45 | 14.87 / 11.09 / 59.44 / 59.44 | 15.18 / 11.09 / 59.44 / 59.44 | 20.6x, 41.1x | 21.1x, 41.1x |
| misses, ssd_wr on the node | 7 | 1.02 / 0.77 / 2.96 / 2.96 | 14.77 / 10.70 / 56.87 / 56.87 | 15.08 / 10.70 / 56.87 / 56.87 | 14.5x, 19.2x | 14.8x, 19.2x |
| misses, hbm_idle on the node | 6 | 0.46 / 0.38 / 0.80 / 0.80 | 3.90 / 0.38 / 11.09 / 11.09 | 5.02 / 2.55 / 11.09 / 11.09 | 8.4x, 14.0x | 10.8x, 14.0x |
| misses, hbm_serve on the node | 13 | 0.49 / 0.38 / 0.80 / 0.80 | 3.63 / 0.38 / 11.09 / 11.09 | 5.45 / 2.55 / 11.09 / 11.09 | 7.4x, 14.0x | 11.2x, 14.0x |
| misses, h2d on the node | 1 | 0.06 / 0.06 / 0.06 / 0.06 | 0.06 / 0.06 / 0.06 / 0.06 | 0.26 / 0.26 / 0.26 / 0.26 | 1.0x, 1.0x | 4.2x, 4.2x |
| trace: peak periods, misses | 42 | 0.64 / 0.77 / 1.45 / 2.96 | 8.29 / 2.55 / 56.87 / 59.44 | 9.95 / 10.70 / 56.87 / 59.44 | 13.0x, 39.3x | 15.6x, 39.3x |
| trace: surge periods, misses | 42 | 0.72 / 0.77 / 1.54 / 2.87 | 11.42 / 2.55 / 59.44 / 59.44 | 13.01 / 10.70 / 59.44 / 59.44 | 15.8x, 38.5x | 18.0x, 38.5x |
| trace: trough periods, misses | 42 | 0.74 / 0.77 / 1.41 / 2.96 | 8.78 / 2.55 / 56.87 / 59.44 | 11.64 / 10.70 / 56.87 / 59.44 | 11.9x, 40.4x | 15.7x, 40.4x |
| trace: misses during an emergency | 31 | 0.54 / 0.38 / 0.80 / 0.80 | 3.98 / 0.80 / 11.09 / 11.09 | 6.32 / 2.55 / 11.09 / 11.09 | 7.4x, 14.0x | 11.8x, 14.0x |
| trace: misses outside emergencies | 84 | 0.75 / 0.77 / 2.04 / 2.96 | 10.66 / 2.55 / 59.44 / 59.44 | 12.70 / 10.70 / 59.44 / 59.44 | 14.2x, 29.1x | 16.9x, 29.1x |

### Cold bytes per activation (file + NVMe + peer staging) / all bytes, misses only

| system | mean | p50 | p95 | max | activations with any cold byte | cold GiB total |
|---|---|---|---|---|---|---|
| fluidpool_v2 | 0.006 | 0.000 | 0.000 | 0.752 | 1/115 | 11.5 |
| janus | 0.530 | 1.000 | 1.000 | 1.000 | 61/115 | 8069.5 |
| sglang | 1.000 | 1.000 | 1.000 | 1.000 | 115/115 | 9688.9 |

### Per trace slice (cluster x period): misses, total_s mean; cold activations

| slice | requests | misses | fluidpool_v2 mean / cold | janus mean / cold | sglang mean / cold | janus / fluidpool_v2 | sglang / fluidpool_v2 |
|---|---|---|---|---|---|---|---|
| 47675276-peak-b18 | 16 | 9 | 0.855 / 0 | 12.748 / 8 | 12.989 / 9 | 14.9x | 15.2x |
| 47675276-trough-b21 | 16 | 5 | 1.139 / 0 | 18.975 / 5 | 18.974 / 5 | 16.7x | 16.7x |
| 47675276-surge-b7 | 16 | 5 | 1.179 / 0 | 18.975 / 5 | 18.974 / 5 | 16.1x | 16.1x |
| 25d10428-peak-b17 | 16 | 3 | 0.517 / 0 | 4.673 / 2 | 5.397 / 3 | 9.0x | 10.4x |
| 25d10428-trough-b27 | 16 | 4 | 0.781 / 0 | 8.332 / 3 | 10.894 / 4 | 10.7x | 13.9x |
| 25d10428-surge-b5 | 16 | 1 | 0.795 / 0 | 0.847 / 0 | 11.093 / 1 | 1.1x | 14.0x |
| 300ba195-peak+surge-b13 | 16 | 4 | 0.494 / 0 | 2.988 / 1 | 6.05 / 4 | 6.0x | 12.2x |
| 300ba195-trough-b22 | 16 | 3 | 0.777 / 0 | 4.12 / 1 | 10.828 / 3 | 5.3x | 13.9x |
| 12e1b779-peak+surge-b14 | 16 | 7 | 0.935 / 0 | 23.687 / 7 | 23.686 / 7 | 25.3x | 25.3x |
| 12e1b779-trough-b24 | 16 | 4 | 0.508 / 0 | 6.199 / 3 | 6.249 / 4 | 12.2x | 12.3x |
| 15be115d-peak-b18 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 15be115d-trough-b0 | 16 | 2 | 1.419 / 0 | 35.268 / 2 | 35.267 / 2 | 24.9x | 24.9x |
| 15be115d-surge-b13 | 16 | 7 | 0.898 / 0 | 20.821 / 7 | 20.821 / 7 | 23.2x | 23.2x |
| 6dd59611-peak-b18 | 16 | 4 | 0.221 / 0 | 0.22 / 0 | 1.405 / 4 | 1.0x | 6.4x |
| 6dd59611-trough-b11 | 16 | 5 | 0.829 / 0 | 16.401 / 4 | 18.46 / 5 | 19.8x | 22.3x |
| 6dd59611-surge-b25 | 16 | 4 | 0.508 / 0 | 5.657 / 2 | 6.249 / 4 | 11.1x | 12.3x |
| 5161c265-peak-b18 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 5161c265-trough-b11 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 5161c265-surge-b4 | 16 | 4 | 0.403 / 0 | 2.978 / 1 | 4.113 / 4 | 7.4x | 10.2x |
| a829129a-peak-b15 | 16 | 2 | 0.795 / 0 | 0.821 / 0 | 11.093 / 2 | 1.0x | 14.0x |
| a829129a-trough-b5 | 16 | 5 | 0.7 / 0 | 6.731 / 3 | 9.225 / 5 | 9.6x | 13.2x |
| a829129a-surge-b16 | 16 | 1 | 0.378 / 0 | 0.378 / 0 | 2.549 / 1 | 1.0x | 6.7x |
| 35fecaed-peak-b4 | 16 | 7 | 0.612 / 0 | 5.29 / 4 | 7.374 / 7 | 8.6x | 12.0x |
| 35fecaed-trough-b26 | 16 | 1 | 0.767 / 0 | 0.767 / 0 | 10.695 / 1 | 1.0x | 13.9x |
| 35fecaed-surge-b13 | 16 | 6 | 0.668 / 0 | 4.109 / 2 | 9.221 / 6 | 6.2x | 13.8x |
| aa293f9a-peak-b1 | 16 | 4 | 0.378 / 0 | 0.378 / 0 | 2.549 / 4 | 1.0x | 6.7x |
| aa293f9a-trough-b27 | 16 | 9 | 0.572 / 0 | 1.675 / 1 | 6.997 / 9 | 2.9x | 12.2x |
| aa293f9a-surge-b9 | 16 | 2 | 0.22 / 0 | 0.22 / 0 | 1.405 / 2 | 1.0x | 6.4x |
| 166ffe19-peak-b18 | 16 | 2 | 0.378 / 0 | 0.378 / 0 | 2.549 / 2 | 1.0x | 6.7x |
| 166ffe19-trough-b27 | 12 | 4 | 0.378 / 0 | 0.378 / 0 | 2.549 / 4 | 1.0x | 6.7x |
| 166ffe19-surge-b7 | 13 | 1 | 0.378 / 0 | 0.378 / 0 | 2.549 / 1 | 1.0x | 6.7x |

Slices where fluidpool_v2 has the lower mean miss time: vs janus 20/28, vs sglang 28/28

### How each request was served

| requests | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| all requests | fluid 115, ipc_hit 374 | cold 61, d2d_fork 33, h2d_wakeup 21, ipc_hit 374 | cold 115, ipc_hit 374 |
| calm, all |  |  |  |
| burst part, all | fluid 115, ipc_hit 374 | cold 61, d2d_fork 33, h2d_wakeup 21, ipc_hit 374 | cold 115, ipc_hit 374 |

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations, burst part | 0 | 61 | 115 |
| requests that needed a fallback path | 0 | 0 | 0 |

### Share of (model, home) pairs that can be activated without a cold read

| part | fluidpool_v2 pairs mean / min, bytes mean / min | janus pairs mean / min, bytes mean / min | sglang pairs mean / min, bytes mean / min |
|---|---|---|---|
| calm | - | - | - |
| burst | 0.99 / 0.7059, 0.98 / 0.6182 | 0.616 / 0.2941, 0.447 / 0.2247 | 0.219 / 0.1176, 0.182 / 0.0593 |

### What the tenants got (per burst kind)

| kind | bursts | fluidpool_v2: obtained share, time to obtain mean / p95 (s) | janus: obtained share, time to obtain mean / p95 (s) | sglang: obtained share, time to obtain mean / p95 (s) |
|---|---|---|---|---|
| dram | 49 | 1.00, 0.00 / 0.01 | 1.00, 0.01 / 0.01 | 1.00, 0.00 / 0.00 |
| ib | 49 | traffic 0.0 GB/s | traffic 0.0 GB/s | traffic 0.0 GB/s |
| ssd_rd | 39 | traffic 0.0 GB/s | traffic 0.0 GB/s | traffic 0.0 GB/s |
| ssd_wr | 12 | traffic 0.0 GB/s | traffic 0.0 GB/s | traffic 0.0 GB/s |
| hbm_idle | 19 | 1.00, 0.00 / 0.00 | 1.00, 0.00 / 0.00 | 1.00, 0.00 / 0.00 |
| hbm_serve | 42 | 1.00, 0.00 / 0.00 | 1.00, 0.00 / 0.00 | 1.00, 0.00 / 0.00 |
| h2d | 11 | traffic 0.0 GB/s | traffic 0.0 GB/s | traffic 0.0 GB/s |

### How the system reacted while a burst was on

| kind | fluidpool_v2: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | janus: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | sglang: bursts answered by a yield, first yield mean / p95 (s), GiB yielded |
|---|---|---|---|
| dram | 31/49, 0.001 / 0.002, 2995.1 | 20/49, 0.002 / 0.002, 2115.8 | 0/49, None / None, 0.0 |
| hbm_idle | 19/19, 0.001 / 0.001, 1293.0 | 0/19, None / None, 0.0 | 0/19, None / None, 0.0 |
| hbm_serve | 0/42, None / None, 0.0 | 0/42, None / None, 0.0 | 0/42, None / None, 0.0 |

### Live graph and integrity

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| graph poll p50 / p99 (ms) | 0.5 / 0.9 | 0.5 / 0.9 | 0.5 / 0.9 |
| pool events | {'evict': 230, 'repair': 153, 'demote': 21} | {'evict_whole': 22} | {} |
| requests / hits / misses / skipped | 489 / 374 / 115 / 3 | 489 / 374 / 115 / 3 | 489 / 374 / 115 / 3 |
| verified restores, bad chunks | 20, 0 | 20, 0 | 20, 0 |
| shed fetches, failed waves, failed bursts | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| adapter fallbacks | none | none | none |
| bytes by source | {'net': 0.724, 'ldram': 0.275, 'file': 0.001} | {'file': 0.833, 'net': 0.095, 'ldram': 0.072} | {'file': 1.0} |
