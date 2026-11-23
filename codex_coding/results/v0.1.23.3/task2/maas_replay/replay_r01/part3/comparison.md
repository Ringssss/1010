schedule: {"seed": 1, "requests": 464, "calm": 0, "burst_load": 2.0, "amp": 40, "kinds": ["dram", "ib", "ssd_rd", "ssd_wr", "hbm_idle", "hbm_serve", "h2d"], "tenant_container": "maas:events16_part3.json", "sha256": "5beff1ef89e9124627a976b5c088b735dd4290789529b8979b420a8838d778b4", "events": 253, "by_kind": {"ssd_wr": 17, "dram": 65, "hbm_serve": 44, "ib": 51, "ssd_rd": 44, "hbm_idle": 19, "h2d": 13}, "during": 119, "mean_concurrency": 2.13, "max_concurrency": 8, "requests_without_burst": 140}

same request sequence and hit/miss pattern in every system: True

### Activation latency: restore only

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 414 | 0.16 / 0.01 / 0.89 / 3.61 | 1.63 / 0.01 / 9.94 / 56.23 | 2.18 / 0.01 / 12.30 / 55.80 | 10.1x, 11.2x | 13.4x, 13.9x |
| misses only | 62 | 1.02 / 0.73 / 3.95 / 5.16 | 10.82 / 1.55 / 56.27 / 78.04 | 14.48 / 10.26 / 55.90 / 80.71 | 10.6x, 14.2x | 14.2x, 14.1x |
| burst part, all | 414 | 0.16 / 0.01 / 0.89 / 3.61 | 1.63 / 0.01 / 9.94 / 56.23 | 2.18 / 0.01 / 12.30 / 55.80 | 10.1x, 11.2x | 13.4x, 13.9x |
| burst part, misses | 62 | 1.02 / 0.73 / 3.95 / 5.16 | 10.82 / 1.55 / 56.27 / 78.04 | 14.48 / 10.26 / 55.90 / 80.71 | 10.6x, 14.2x | 14.2x, 14.1x |
| misses, a burst on the node | 21 | 1.00 / 0.81 / 3.61 / 4.05 | 9.20 / 1.25 / 56.21 / 78.04 | 14.35 / 11.01 / 55.78 / 80.71 | 9.2x, 15.6x | 14.3x, 15.4x |
| misses, no burst on the node | 41 | 1.03 / 0.73 / 3.95 / 5.16 | 11.65 / 2.36 / 56.27 / 67.10 | 14.55 / 10.13 / 55.90 / 66.66 | 11.3x, 14.2x | 14.1x, 14.1x |
| misses, burst fired in flight | 22 | 0.93 / 0.81 / 2.81 / 3.61 | 8.59 / 1.25 / 56.23 / 78.04 | 13.75 / 11.01 / 56.21 / 80.71 | 9.3x, 20.0x | 14.8x, 20.0x |
| misses, dram on the node | 4 | 0.60 / 0.66 / 0.89 / 0.89 | 3.29 / 1.25 / 11.11 / 11.11 | 6.86 / 11.01 / 11.34 / 11.34 | 5.5x, 12.5x | 11.5x, 12.8x |
| misses, ib on the node | 2 | 0.64 / 1.24 / 1.24 / 1.24 | 0.52 / 0.98 / 0.98 / 0.98 | 5.06 / 9.88 / 9.88 / 9.88 | 0.8x, 0.8x | 7.9x, 8.0x |
| misses, ssd_rd on the node | 5 | 1.77 / 0.53 / 4.05 / 4.05 | 27.81 / 3.97 / 78.04 / 78.04 | 29.67 / 5.51 / 80.71 / 80.71 | 15.7x, 19.2x | 16.8x, 19.9x |
| misses, ssd_wr on the node | 3 | 0.60 / 0.56 / 0.91 / 0.91 | 9.85 / 11.98 / 17.18 / 17.18 | 10.38 / 11.99 / 16.79 / 16.79 | 16.3x, 18.9x | 17.2x, 18.5x |
| misses, hbm_idle on the node | 2 | 0.34 / 0.64 / 0.64 / 0.64 | 0.58 / 1.12 / 1.12 / 1.12 | 5.24 / 10.25 / 10.25 / 10.25 | 1.7x, 1.8x | 15.2x, 16.1x |
| misses, hbm_serve on the node | 6 | 0.89 / 0.90 / 1.40 / 1.40 | 1.40 / 1.38 / 2.96 / 2.96 | 10.90 / 13.11 / 17.83 / 17.83 | 1.6x, 2.1x | 12.2x, 12.8x |
| misses, h2d on the node | 3 | 1.22 / 1.24 / 1.33 / 1.33 | 1.26 / 1.25 / 1.55 / 1.55 | 11.35 / 11.01 / 13.14 / 13.14 | 1.0x, 1.2x | 9.3x, 9.9x |
| trace: peak periods, misses | 29 | 1.11 / 0.76 / 4.05 / 5.16 | 13.14 / 2.96 / 56.23 / 67.10 | 16.04 / 11.04 / 56.21 / 66.66 | 11.9x, 13.9x | 14.5x, 13.9x |
| trace: surge periods, misses | 17 | 1.17 / 0.73 / 4.22 / 4.22 | 11.89 / 2.35 / 78.04 / 78.04 | 14.72 / 10.26 / 80.71 / 80.71 | 10.2x, 18.5x | 12.6x, 19.1x |
| trace: trough periods, misses | 19 | 0.78 / 0.48 / 3.95 / 3.95 | 5.22 / 1.25 / 56.56 / 56.56 | 10.91 / 9.88 / 55.80 / 55.80 | 6.7x, 14.3x | 13.9x, 14.1x |
| trace: misses during an emergency | 9 | 1.09 / 0.90 / 2.81 / 2.81 | 7.29 / 1.25 / 56.23 / 56.23 | 14.94 / 12.31 / 56.21 / 56.21 | 6.7x, 20.0x | 13.7x, 20.0x |
| trace: misses outside emergencies | 53 | 1.01 / 0.66 / 4.05 / 5.16 | 11.42 / 2.35 / 56.56 / 78.04 | 14.40 / 10.13 / 55.90 / 80.71 | 11.3x, 13.9x | 14.3x, 13.8x |

### Activation latency: making room on the cards + restore

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 414 | 0.36 / 0.01 / 1.19 / 4.76 | 2.04 / 0.01 / 11.34 / 64.53 | 2.18 / 0.01 / 12.30 / 55.80 | 5.7x, 9.5x | 6.1x, 10.3x |
| misses only | 62 | 2.32 / 0.88 / 5.50 / 45.48 | 13.53 / 5.44 / 64.71 / 94.36 | 14.48 / 10.26 / 55.90 / 80.71 | 5.8x, 11.8x | 6.2x, 10.2x |
| burst part, all | 414 | 0.36 / 0.01 / 1.19 / 4.76 | 2.04 / 0.01 / 11.34 / 64.53 | 2.18 / 0.01 / 12.30 / 55.80 | 5.7x, 9.5x | 6.1x, 10.3x |
| burst part, misses | 62 | 2.32 / 0.88 / 5.50 / 45.48 | 13.53 / 5.44 / 64.71 / 94.36 | 14.48 / 10.26 / 55.90 / 80.71 | 5.8x, 11.8x | 6.2x, 10.2x |
| misses, a burst on the node | 21 | 2.31 / 1.13 / 4.76 / 15.70 | 12.11 / 2.96 / 64.15 / 86.45 | 14.35 / 11.01 / 55.78 / 80.71 | 5.2x, 13.5x | 6.2x, 11.7x |
| misses, no burst on the node | 41 | 2.33 / 0.78 / 5.50 / 45.48 | 14.25 / 6.96 / 64.71 / 94.36 | 14.55 / 10.13 / 55.90 / 66.67 | 6.1x, 11.8x | 6.2x, 10.2x |
| misses, burst fired in flight | 22 | 1.49 / 0.90 / 4.29 / 4.76 | 11.49 / 2.35 / 64.53 / 86.45 | 13.75 / 11.01 / 56.21 / 80.71 | 7.7x, 15.0x | 9.2x, 13.1x |
| misses, dram on the node | 4 | 1.52 / 2.02 / 2.35 / 2.35 | 9.13 / 8.61 / 19.25 / 19.25 | 6.86 / 11.01 / 11.34 / 11.34 | 6.0x, 8.2x | 4.5x, 4.8x |
| misses, ib on the node | 2 | 0.64 / 1.24 / 1.24 / 1.24 | 0.52 / 0.98 / 0.98 / 0.98 | 5.06 / 9.88 / 9.88 / 9.88 | 0.8x, 0.8x | 7.9x, 8.0x |
| misses, ssd_rd on the node | 5 | 5.68 / 4.11 / 15.70 / 15.70 | 31.46 / 4.10 / 86.45 / 86.45 | 29.67 / 5.51 / 80.71 / 80.71 | 5.5x, 5.5x | 5.2x, 5.1x |
| misses, ssd_wr on the node | 3 | 0.60 / 0.56 / 0.91 / 0.91 | 9.85 / 11.98 / 17.18 / 17.18 | 10.38 / 11.99 / 16.79 / 16.79 | 16.3x, 18.9x | 17.2x, 18.5x |
| misses, hbm_idle on the node | 2 | 0.34 / 0.64 / 0.64 / 0.64 | 0.58 / 1.12 / 1.12 / 1.12 | 5.24 / 10.25 / 10.25 / 10.25 | 1.7x, 1.8x | 15.2x, 16.1x |
| misses, hbm_serve on the node | 6 | 1.39 / 0.90 / 4.29 / 4.29 | 3.18 / 1.38 / 12.24 / 12.24 | 10.90 / 13.11 / 17.83 / 17.83 | 2.3x, 2.8x | 7.9x, 4.2x |
| misses, h2d on the node | 3 | 2.63 / 2.37 / 4.29 / 4.29 | 7.79 / 10.14 / 12.24 / 12.24 | 11.35 / 11.01 / 13.14 / 13.14 | 3.0x, 2.8x | 4.3x, 3.1x |
| trace: peak periods, misses | 29 | 1.23 / 0.90 / 4.11 / 5.50 | 16.21 / 8.12 / 64.71 / 94.36 | 16.04 / 11.04 / 56.21 / 66.67 | 13.2x, 15.8x | 13.1x, 13.7x |
| trace: surge periods, misses | 17 | 2.44 / 0.98 / 15.70 / 15.70 | 14.37 / 4.10 / 86.45 / 86.45 | 14.72 / 10.26 / 80.71 / 80.71 | 5.9x, 5.5x | 6.0x, 5.1x |
| trace: trough periods, misses | 19 | 3.72 / 0.64 / 45.48 / 45.48 | 7.68 / 2.36 / 59.32 / 59.32 | 10.91 / 9.88 / 55.80 / 55.80 | 2.1x, 1.3x | 2.9x, 1.2x |
| trace: misses during an emergency | 9 | 1.43 / 0.90 / 4.29 / 4.29 | 9.40 / 1.25 / 64.53 / 64.53 | 14.94 / 12.31 / 56.21 / 56.21 | 6.6x, 15.0x | 10.5x, 13.1x |
| trace: misses outside emergencies | 53 | 2.48 / 0.87 / 7.58 / 45.48 | 14.23 / 6.96 / 68.10 / 94.36 | 14.40 / 10.13 / 55.90 / 80.71 | 5.7x, 9.0x | 5.8x, 7.4x |

### Cold bytes per activation (file + NVMe + peer staging) / all bytes, misses only

| system | mean | p50 | p95 | max | activations with any cold byte | cold GiB total |
|---|---|---|---|---|---|---|
| fluidpool_v2 | 0.004 | 0.000 | 0.011 | 0.141 | 5/62 | 28.5 |
| janus | 0.484 | 0.000 | 1.000 | 1.000 | 30/62 | 3822.1 |
| sglang | 1.000 | 1.000 | 1.000 | 1.000 | 62/62 | 5133.3 |

### Per trace slice (cluster x period): misses, total_s mean; cold activations

| slice | requests | misses | fluidpool_v2 mean / cold | janus mean / cold | sglang mean / cold | janus / fluidpool_v2 | sglang / fluidpool_v2 |
|---|---|---|---|---|---|---|---|
| 87e735ea-peak-b15 | 16 | 8 | 0.565 / 0 | 9.718 / 7 | 9.851 / 8 | 17.2x | 17.4x |
| 87e735ea-trough-b21 | 16 | 2 | 0.44 / 0 | 0.759 / 0 | 6.3 / 2 | 1.7x | 14.3x |
| 87e735ea-surge-b25 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 48994d1f-peak-b14 | 16 | 2 | 0.962 / 0 | 6.16 / 1 | 10.614 / 2 | 6.4x | 11.0x |
| 48994d1f-trough-b9 | 16 | 1 | 0.474 / 0 | 2.356 / 1 | 2.347 / 1 | 5.0x | 5.0x |
| 48994d1f-surge-b13 | 16 | 4 | 0.997 / 0 | 7.583 / 2 | 6.591 / 4 | 7.6x | 6.6x |
| fd725c8f-peak-b14 | 16 | 5 | 1.1 / 0 | 3.23 / 0 | 7.169 / 5 | 2.9x | 6.5x |
| fd725c8f-trough-b9 | 16 | 4 | 3.78 / 0 | 8.489 / 0 | 15.012 / 4 | 2.2x | 4.0x |
| fd725c8f-surge-b3 | 16 | 1 | 1.555 / 0 | 1.069 / 0 | 11.336 / 1 | 0.7x | 7.3x |
| 6ca26d7e-peak+surge-b26 | 16 | 3 | 1.267 / 0 | 7.275 / 1 | 8.288 / 3 | 5.7x | 6.5x |
| 6ca26d7e-trough-b17 | 16 | 3 | 0.709 / 0 | 3.425 / 0 | 7.856 / 3 | 4.8x | 11.1x |
| c176be71-peak-b18 | 16 | 1 | 0.033 / 0 | 0.067 / 0 | 0.399 / 1 | 2.0x | 12.1x |
| c176be71-trough-b12 | 16 | 1 | 0.07 / 0 | 0.045 / 0 | 0.224 / 1 | 0.6x | 3.2x |
| c176be71-surge-b17 | 16 | 3 | 0.735 / 0 | 1.333 / 1 | 5.666 / 3 | 1.8x | 7.7x |
| 152146f3-peak-b20 | 16 | 2 | 0.319 / 0 | 0.41 / 0 | 2.55 / 2 | 1.3x | 8.0x |
| 152146f3-trough-b3 | 16 | 1 | 0.238 / 0 | 2.354 / 1 | 2.347 / 1 | 9.9x | 9.9x |
| 152146f3-surge-b24 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| b070d950-peak-b18 | 16 | 1 | 0.904 / 0 | 1.181 / 0 | 17.829 / 1 | 1.3x | 19.7x |
| b070d950-trough-b0 | 16 | 2 | 0.39 / 0 | 3.685 / 0 | 10.687 / 2 | 9.4x | 27.4x |
| b070d950-surge-b13 | 16 | 1 | 0.734 / 0 | 12.179 / 1 | 12.301 / 1 | 16.6x | 16.8x |
| 6b0124da-peak-b24 | 16 | 7 | 2.616 / 0 | 48.567 / 7 | 40.161 / 7 | 18.6x | 15.4x |
| 6b0124da-trough-b18 | 16 | 5 | 10.208 / 0 | 17.629 / 4 | 16.953 / 5 | 1.7x | 1.7x |
| 6b0124da-surge-b10 | 16 | 5 | 5.854 / 0 | 34.991 / 4 | 31.682 / 5 | 6.0x | 5.4x |
| 4a5a4421-peak-b15 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 4a5a4421-trough-b5 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 4a5a4421-surge-b16 | 14 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 904b84c6-peak-b11 | 0 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 904b84c6-trough-b14 | 0 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 904b84c6-surge-b10 | 0 | 0 | - / 0 | - / 0 | - / 0 | - | - |

Slices where fluidpool_v2 has the lower mean miss time: vs janus 19/21, vs sglang 21/21

### How each request was served

| requests | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| all requests | fluid 62, ipc_hit 352 | cold 30, d2d_fork 13, h2d_wakeup 19, ipc_hit 352 | cold 62, ipc_hit 352 |
| calm, all |  |  |  |
| burst part, all | fluid 62, ipc_hit 352 | cold 30, d2d_fork 13, h2d_wakeup 19, ipc_hit 352 | cold 62, ipc_hit 352 |

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations, burst part | 0 | 30 | 62 |
| requests that needed a fallback path | 0 | 2 | 0 |

### Share of (model, home) pairs that can be activated without a cold read

| part | fluidpool_v2 pairs mean / min, bytes mean / min | janus pairs mean / min, bytes mean / min | sglang pairs mean / min, bytes mean / min |
|---|---|---|---|
| calm | - | - | - |
| burst | 0.992 / 0.8529, 0.964 / 0.5853 | 0.642 / 0.2941, 0.476 / 0.1633 | 0.234 / 0.0882, 0.204 / 0.0906 |

### What the tenants got (per burst kind)

| kind | bursts | fluidpool_v2: obtained share, time to obtain mean / p95 (s) | janus: obtained share, time to obtain mean / p95 (s) | sglang: obtained share, time to obtain mean / p95 (s) |
|---|---|---|---|---|
| dram | 55 | 1.00, 97.15 / 148.12 | 1.00, 95.12 / 146.05 | 1.00, 95.52 / 148.69 |
| ib | 44 | traffic 34.149 GB/s | traffic 33.945 GB/s | traffic 33.805 GB/s |
| ssd_rd | 39 | traffic 4.912 GB/s | traffic 5.215 GB/s | traffic 5.167 GB/s |
| ssd_wr | 16 | traffic 2.113 GB/s | traffic 2.294 GB/s | traffic 2.046 GB/s |
| hbm_idle | 13 | 1.00, 1.97 / 18.92 | 1.00, 0.30 / 0.30 | 1.00, 0.30 / 0.30 |
| hbm_serve | 38 | 1.00, 2.23 / 16.59 | 1.00, 5.10 / 36.40 | 1.00, 0.30 / 0.30 |
| h2d | 11 | traffic 46.755 GB/s | traffic 46.75 GB/s | traffic 46.832 GB/s |

### How the system reacted while a burst was on

| kind | fluidpool_v2: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | janus: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | sglang: bursts answered by a yield, first yield mean / p95 (s), GiB yielded |
|---|---|---|---|
| dram | 52/55, 21.541 / 75.745, 6973.9 | 16/55, 69.004 / 119.692, 1348.9 | 0/55, None / None, 0.0 |
| hbm_idle | 12/13, 1.724 / 18.636, 856.8 | 0/13, None / None, 0.0 | 0/13, None / None, 0.0 |
| hbm_serve | 0/38, None / None, 0.0 | 0/38, None / None, 0.0 | 0/38, None / None, 0.0 |

### Live graph and integrity

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| graph poll p50 / p99 (ms) | 3.849347122013569 / 8.335025981068611 | 3.758483100682497 / 5.07619371637702 | 3.7461211904883385 / 5.396420136094093 |
| pool events | {'prestage': 31, 'demote': 94, 'evict': 5349, 'repair': 132, 'settle': 271} | {'evict_whole': 34} | {} |
| requests / hits / misses / skipped | 414 / 352 / 62 / 50 | 414 / 352 / 62 / 50 | 414 / 352 / 62 / 50 |
| verified restores, bad chunks | 19, 0 | 19, 0 | 19, 0 |
| shed fetches, failed waves, failed bursts | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| adapter fallbacks | none | none | none |
| bytes by source | {'net': 0.63, 'ldram': 0.223, 'relay': 0.129, 'lhbm': 0.013, 'rstage': 0.004, 'file': 0.002} | {'file': 0.606, 'ldram': 0.18, 'rstage': 0.138, 'net': 0.075} | {'file': 0.717, 'rstage': 0.283} |
