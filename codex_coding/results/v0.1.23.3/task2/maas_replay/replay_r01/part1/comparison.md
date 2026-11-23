schedule: {"seed": 1, "requests": 493, "calm": 0, "burst_load": 2.0, "amp": 40, "kinds": ["dram", "ib", "ssd_rd", "ssd_wr", "hbm_idle", "hbm_serve", "h2d"], "tenant_container": "maas:events16_part1.json", "sha256": "20311c1edaeb7b69c3509a1d7fd6775f12e2e1a8d27cd821e5b8cf3f2815d0d5", "events": 274, "by_kind": {"dram": 68, "ssd_wr": 13, "hbm_idle": 17, "hbm_serve": 49, "ib": 60, "ssd_rd": 51, "h2d": 16}, "during": 136, "mean_concurrency": 2.24, "max_concurrency": 10, "requests_without_burst": 133}

same request sequence and hit/miss pattern in every system: True

### Activation latency: restore only

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 487 | 0.29 / 0.01 / 1.17 / 4.08 | 3.21 / 0.01 / 14.63 / 66.06 | 3.89 / 0.01 / 18.28 / 66.33 | 11.2x, 12.5x | 13.6x, 15.7x |
| misses only | 124 | 1.10 / 0.73 / 3.80 / 9.11 | 12.60 / 9.91 / 65.73 / 68.77 | 15.27 / 10.26 / 66.29 / 69.52 | 11.4x, 17.3x | 13.8x, 17.4x |
| burst part, all | 487 | 0.29 / 0.01 / 1.17 / 4.08 | 3.21 / 0.01 / 14.63 / 66.06 | 3.89 / 0.01 / 18.28 / 66.33 | 11.2x, 12.5x | 13.6x, 15.7x |
| burst part, misses | 124 | 1.10 / 0.73 / 3.80 / 9.11 | 12.60 / 9.91 / 65.73 / 68.77 | 15.27 / 10.26 / 66.29 / 69.52 | 11.4x, 17.3x | 13.8x, 17.4x |
| misses, a burst on the node | 44 | 0.88 / 0.70 / 1.43 / 9.11 | 8.21 / 2.76 / 21.49 / 66.14 | 11.46 / 10.26 / 35.44 / 67.39 | 9.4x, 15.0x | 13.1x, 24.7x |
| misses, no burst on the node | 80 | 1.23 / 0.81 / 4.08 / 13.52 | 15.01 / 10.26 / 66.06 / 68.85 | 17.36 / 10.26 / 66.33 / 72.78 | 12.2x, 16.2x | 14.1x, 16.3x |
| misses, burst fired in flight | 46 | 0.95 / 0.69 / 1.61 / 13.52 | 8.78 / 9.89 / 21.49 / 67.67 | 11.06 / 10.26 / 21.85 / 66.29 | 9.2x, 13.3x | 11.6x, 13.6x |
| misses, dram on the node | 13 | 0.62 / 0.75 / 1.10 / 1.10 | 9.20 / 2.76 / 40.52 / 40.52 | 12.80 / 10.26 / 41.16 / 41.16 | 14.9x, 36.9x | 20.7x, 37.4x |
| misses, ib on the node | 11 | 0.85 / 0.83 / 1.73 / 1.73 | 5.20 / 1.47 / 21.49 / 21.49 | 12.56 / 12.18 / 35.44 / 35.44 | 6.1x, 12.4x | 14.7x, 20.5x |
| misses, ssd_rd on the node | 8 | 1.11 / 1.36 / 1.73 / 1.73 | 9.10 / 14.19 / 21.49 / 21.49 | 15.62 / 15.91 / 35.44 / 35.44 | 8.2x, 12.4x | 14.1x, 20.5x |
| misses, ssd_wr on the node | 6 | 0.97 / 0.88 / 1.73 / 1.73 | 8.15 / 12.18 / 21.49 / 21.49 | 16.06 / 13.60 / 35.44 / 35.44 | 8.4x, 12.4x | 16.5x, 20.5x |
| misses, hbm_idle on the node | 2 | 0.35 / 0.66 / 0.66 / 0.66 | 0.42 / 0.55 / 0.55 / 0.55 | 1.38 / 2.35 / 2.35 / 2.35 | 1.2x, 0.8x | 3.9x, 3.6x |
| misses, hbm_serve on the node | 19 | 0.63 / 0.66 / 1.73 / 1.73 | 4.29 / 1.73 / 21.49 / 21.49 | 8.46 / 10.24 / 21.85 / 21.85 | 6.8x, 12.4x | 13.5x, 12.6x |
| misses, h2d on the node | 5 | 2.29 / 0.68 / 9.11 / 9.11 | 17.50 / 9.92 / 66.14 / 66.14 | 18.08 / 9.91 / 67.39 / 67.39 | 7.7x, 7.3x | 7.9x, 7.4x |
| trace: peak periods, misses | 41 | 0.82 / 0.67 / 3.68 / 4.08 | 11.47 / 7.96 / 65.58 / 66.06 | 13.04 / 10.24 / 66.33 / 72.78 | 14.1x, 17.8x | 16.0x, 18.0x |
| trace: surge periods, misses | 50 | 1.15 / 0.77 / 4.08 / 13.52 | 10.72 / 7.96 / 65.73 / 68.77 | 13.80 / 10.26 / 66.29 / 72.78 | 9.4x, 16.1x | 12.0x, 16.3x |
| trace: trough periods, misses | 43 | 1.26 / 0.73 / 4.25 / 9.11 | 15.74 / 10.25 / 66.06 / 68.85 | 18.72 / 10.26 / 66.19 / 67.39 | 12.5x, 15.5x | 14.9x, 15.6x |
| trace: misses during an emergency | 31 | 0.69 / 0.70 / 1.22 / 1.43 | 7.53 / 2.40 / 25.36 / 38.39 | 11.36 / 10.26 / 35.44 / 38.20 | 10.9x, 20.7x | 16.4x, 29.0x |
| trace: misses outside emergencies | 93 | 1.24 / 0.82 / 4.08 / 13.52 | 14.29 / 9.99 / 66.06 / 68.85 | 16.57 / 10.26 / 66.33 / 72.78 | 11.5x, 16.2x | 13.3x, 16.3x |

### Activation latency: making room on the cards + restore

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 487 | 0.71 / 0.01 / 2.43 / 13.11 | 4.21 / 0.01 / 17.77 / 85.95 | 3.90 / 0.01 / 18.28 / 66.34 | 5.9x, 7.3x | 5.5x, 7.5x |
| misses only | 124 | 2.76 / 0.83 / 12.86 / 29.87 | 16.52 / 10.27 / 84.00 / 101.33 | 15.27 / 10.26 / 66.30 / 69.52 | 6.0x, 6.5x | 5.5x, 5.2x |
| burst part, all | 487 | 0.71 / 0.01 / 2.43 / 13.11 | 4.21 / 0.01 / 17.77 / 85.95 | 3.90 / 0.01 / 18.28 / 66.34 | 5.9x, 7.3x | 5.5x, 7.5x |
| burst part, misses | 124 | 2.76 / 0.83 / 12.86 / 29.87 | 16.52 / 10.27 / 84.00 / 101.33 | 15.27 / 10.26 / 66.30 / 69.52 | 6.0x, 6.5x | 5.5x, 5.2x |
| misses, a burst on the node | 44 | 1.65 / 0.72 / 9.31 / 13.11 | 10.81 / 8.53 / 36.85 / 92.79 | 11.46 / 10.26 / 35.44 / 67.39 | 6.6x, 4.0x | 7.0x, 3.8x |
| misses, no burst on the node | 80 | 3.37 / 0.90 / 13.62 / 74.27 | 19.66 / 11.70 / 85.95 / 109.53 | 17.37 / 10.26 / 66.34 / 72.78 | 5.8x, 6.3x | 5.2x, 4.9x |
| misses, burst fired in flight | 46 | 3.82 / 0.73 / 13.62 / 74.27 | 11.48 / 10.99 / 29.64 / 82.46 | 11.06 / 10.26 / 21.85 / 66.30 | 3.0x, 2.2x | 2.9x, 1.6x |
| misses, dram on the node | 13 | 0.74 / 0.75 / 2.15 / 2.15 | 10.68 / 8.65 / 40.56 / 40.56 | 12.81 / 10.26 / 41.16 / 41.16 | 14.4x, 18.9x | 17.3x, 19.2x |
| misses, ib on the node | 11 | 1.57 / 0.83 / 5.91 / 5.91 | 7.30 / 1.73 / 25.11 / 25.11 | 12.56 / 12.18 / 35.44 / 35.44 | 4.7x, 4.3x | 8.0x, 6.0x |
| misses, ssd_rd on the node | 8 | 3.54 / 1.77 / 13.11 / 13.11 | 11.96 / 14.29 / 25.11 / 25.11 | 15.62 / 15.91 / 35.44 / 35.44 | 3.4x, 1.9x | 4.4x, 2.7x |
| misses, ssd_wr on the node | 6 | 1.01 / 0.88 / 1.77 / 1.77 | 9.33 / 12.43 / 25.11 / 25.11 | 16.06 / 13.60 / 35.44 / 35.44 | 9.2x, 14.2x | 15.8x, 20.0x |
| misses, hbm_idle on the node | 2 | 0.63 / 0.70 / 0.70 / 0.70 | 18.71 / 36.85 / 36.85 / 36.85 | 1.38 / 2.35 / 2.35 / 2.35 | 29.8x, 52.4x | 2.2x, 3.3x |
| misses, hbm_serve on the node | 19 | 0.89 / 0.66 / 5.91 / 5.91 | 5.75 / 3.48 / 25.11 / 25.11 | 8.46 / 10.24 / 21.85 / 21.85 | 6.4x, 4.3x | 9.5x, 3.7x |
| misses, h2d on the node | 5 | 4.70 / 0.68 / 12.86 / 12.86 | 23.12 / 9.92 / 92.79 / 92.79 | 18.08 / 9.91 / 67.39 / 67.39 | 4.9x, 7.2x | 3.8x, 5.2x |
| trace: peak periods, misses | 41 | 1.68 / 0.76 / 9.63 / 13.11 | 16.56 / 10.93 / 85.95 / 109.53 | 13.04 / 10.25 / 66.34 / 72.78 | 9.9x, 8.9x | 7.8x, 6.9x |
| trace: surge periods, misses | 50 | 1.59 / 0.84 / 4.92 / 13.62 | 13.95 / 10.27 / 82.46 / 85.95 | 13.81 / 10.26 / 66.30 / 72.78 | 8.8x, 16.8x | 8.7x, 13.5x |
| trace: trough periods, misses | 43 | 4.78 / 0.88 / 21.18 / 74.27 | 19.96 / 10.27 / 84.00 / 101.33 | 18.72 / 10.26 / 66.19 / 67.39 | 4.2x, 4.0x | 3.9x, 3.1x |
| trace: misses during an emergency | 31 | 4.31 / 0.71 / 29.87 / 74.27 | 8.67 / 8.53 / 29.64 / 38.39 | 11.36 / 10.26 / 35.44 / 38.20 | 2.0x, 1.0x | 2.6x, 1.2x |
| trace: misses outside emergencies | 93 | 2.24 / 0.85 / 12.86 / 21.18 | 19.13 / 11.70 / 85.95 / 109.53 | 16.57 / 10.26 / 66.34 / 72.78 | 8.5x, 6.7x | 7.4x, 5.2x |

### Cold bytes per activation (file + NVMe + peer staging) / all bytes, misses only

| system | mean | p50 | p95 | max | activations with any cold byte | cold GiB total |
|---|---|---|---|---|---|---|
| fluidpool_v2 | 0.006 | 0.000 | 0.016 | 0.327 | 9/124 | 343.0 |
| janus | 0.621 | 1.000 | 1.000 | 1.000 | 77/124 | 10722.8 |
| sglang | 1.000 | 1.000 | 1.000 | 1.000 | 124/124 | 12385.6 |

### Per trace slice (cluster x period): misses, total_s mean; cold activations

| slice | requests | misses | fluidpool_v2 mean / cold | janus mean / cold | sglang mean / cold | janus / fluidpool_v2 | sglang / fluidpool_v2 |
|---|---|---|---|---|---|---|---|
| b466e1dd-peak+surge-b1 | 16 | 9 | 1.333 / 0 | 20.621 / 8 | 14.622 / 9 | 15.5x | 11.0x |
| b466e1dd-trough-b27 | 16 | 7 | 1.858 / 0 | 19.928 / 5 | 16.537 / 7 | 10.7x | 8.9x |
| d386859a-peak-b18 | 16 | 3 | 0.504 / 0 | 4.992 / 2 | 8.645 / 3 | 9.9x | 17.2x |
| d386859a-trough-b27 | 16 | 6 | 13.319 / 0 | 23.76 / 5 | 20.028 / 6 | 1.8x | 1.5x |
| d386859a-surge-b16 | 16 | 4 | 0.682 / 0 | 8.521 / 3 | 8.987 / 4 | 12.5x | 13.2x |
| dbbd6bda-peak-b18 | 16 | 4 | 0.539 / 0 | 6.849 / 1 | 8.328 / 4 | 12.7x | 15.5x |
| dbbd6bda-trough-b23 | 16 | 1 | 8.602 / 0 | 16.619 / 1 | 9.968 / 1 | 1.9x | 1.2x |
| dbbd6bda-surge-b1 | 16 | 5 | 2.71 / 0 | 11.525 / 3 | 10.744 / 5 | 4.3x | 4.0x |
| bc54c1e8-peak-b19 | 16 | 1 | 1.176 / 0 | 3.484 / 0 | 10.238 / 1 | 3.0x | 8.7x |
| bc54c1e8-trough-b24 | 16 | 5 | 12.227 / 0 | 46.358 / 5 | 34.501 / 5 | 3.8x | 2.8x |
| bc54c1e8-surge-b1 | 16 | 6 | 0.943 / 0 | 9.136 / 5 | 12.175 / 6 | 9.7x | 12.9x |
| 11c796ad-peak-b14 | 16 | 2 | 0.612 / 0 | 8.73 / 1 | 5.336 / 2 | 14.3x | 8.7x |
| 11c796ad-trough-b1 | 16 | 2 | 0.763 / 0 | 1.694 / 1 | 6.303 / 2 | 2.2x | 8.3x |
| 11c796ad-surge-b2 | 16 | 1 | 0.044 / 0 | 0.23 / 1 | 0.223 / 1 | 5.2x | 5.1x |
| b73bbb25-peak-b1 | 16 | 3 | 0.619 / 0 | 3.766 / 1 | 7.492 / 3 | 6.1x | 12.1x |
| b73bbb25-trough-b9 | 16 | 1 | 0.896 / 0 | 0.917 / 0 | 10.263 / 1 | 1.0x | 11.5x |
| b73bbb25-surge-b0 | 16 | 2 | 0.647 / 0 | 4.94 / 0 | 6.509 / 2 | 7.6x | 10.1x |
| aca15fe4-peak-b2 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| aca15fe4-trough-b25 | 16 | 3 | 1.057 / 0 | 3.58 / 0 | 15.888 / 3 | 3.4x | 15.0x |
| aca15fe4-surge-b24 | 16 | 4 | 0.681 / 0 | 4.456 / 0 | 11.273 / 4 | 6.5x | 16.6x |
| c0c1249a-peak-b7 | 16 | 11 | 3.031 / 0 | 31.499 / 11 | 24.963 / 11 | 10.4x | 8.2x |
| c0c1249a-trough-b21 | 16 | 10 | 3.054 / 0 | 26.346 / 8 | 26.936 / 10 | 8.6x | 8.8x |
| c0c1249a-surge-b6 | 16 | 8 | 3.532 / 0 | 27.329 / 6 | 23.92 / 8 | 7.7x | 6.8x |
| f652c18d-peak-b18 | 16 | 1 | 12.86 / 0 | 11.729 / 1 | 10.344 / 1 | 0.9x | 0.8x |
| f652c18d-trough-b27 | 16 | 3 | 1.189 / 0 | 7.085 / 2 | 4.537 / 3 | 6.0x | 3.8x |
| f652c18d-surge-b12 | 16 | 3 | 1.305 / 0 | 7.176 / 1 | 5.758 / 3 | 5.5x | 4.4x |
| 1fff2857-peak+surge-b0 | 16 | 1 | 0.408 / 0 | 0.513 / 0 | 4.684 / 1 | 1.3x | 11.5x |
| 1fff2857-trough-b22 | 16 | 3 | 0.768 / 0 | 9.067 / 2 | 9.358 / 3 | 11.8x | 12.2x |
| 4aaf7c9d-peak-b14 | 16 | 6 | 0.387 / 0 | 10.004 / 0 | 1.782 / 6 | 25.9x | 4.6x |
| 4aaf7c9d-trough-b7 | 13 | 2 | 0.464 / 0 | 0.408 / 0 | 2.549 / 2 | 0.9x | 5.5x |
| 4aaf7c9d-surge-b17 | 10 | 7 | 1.297 / 0 | 13.787 / 4 | 17.76 / 7 | 10.6x | 13.7x |

Slices where fluidpool_v2 has the lower mean miss time: vs janus 28/30, vs sglang 29/30

### How each request was served

| requests | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| all requests | fluid 124, ipc_hit 363 | cold 77, d2d_fork 25, h2d_wakeup 22, ipc_hit 363 | cold 124, ipc_hit 363 |
| calm, all |  |  |  |
| burst part, all | fluid 124, ipc_hit 363 | cold 77, d2d_fork 25, h2d_wakeup 22, ipc_hit 363 | cold 124, ipc_hit 363 |

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations, burst part | 0 | 77 | 124 |
| requests that needed a fallback path | 0 | 0 | 0 |

### Share of (model, home) pairs that can be activated without a cold read

| part | fluidpool_v2 pairs mean / min, bytes mean / min | janus pairs mean / min, bytes mean / min | sglang pairs mean / min, bytes mean / min |
|---|---|---|---|
| calm | - | - | - |
| burst | 0.977 / 0.6471, 0.93 / 0.3781 | 0.634 / 0.3824, 0.468 / 0.2107 | 0.21 / 0.1176, 0.189 / 0.0599 |

### What the tenants got (per burst kind)

| kind | bursts | fluidpool_v2: obtained share, time to obtain mean / p95 (s) | janus: obtained share, time to obtain mean / p95 (s) | sglang: obtained share, time to obtain mean / p95 (s) |
|---|---|---|---|---|
| dram | 66 | 1.00, 89.62 / 145.43 | 1.00, 91.76 / 149.02 | 1.00, 90.31 / 147.49 |
| ib | 58 | traffic 36.497 GB/s | traffic 36.467 GB/s | traffic 36.598 GB/s |
| ssd_rd | 48 | traffic 5.001 GB/s | traffic 4.948 GB/s | traffic 4.797 GB/s |
| ssd_wr | 13 | traffic 2.365 GB/s | traffic 2.482 GB/s | traffic 2.343 GB/s |
| hbm_idle | 16 | 0.97, 3.25 / 18.63 | 1.00, 0.32 / 0.60 | 1.00, 0.30 / 0.33 |
| hbm_serve | 48 | 1.00, 2.27 / 16.30 | 1.00, 6.04 / 36.61 | 1.00, 0.30 / 0.31 |
| h2d | 16 | traffic 42.539 GB/s | traffic 43.62 GB/s | traffic 43.582 GB/s |

### How the system reacted while a burst was on

| kind | fluidpool_v2: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | janus: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | sglang: bursts answered by a yield, first yield mean / p95 (s), GiB yielded |
|---|---|---|---|
| dram | 63/66, 15.432 / 48.06, 9632.0 | 23/66, 64.365 / 101.641, 2045.4 | 0/66, None / None, 0.0 |
| hbm_idle | 14/16, 2.634 / 18.342, 855.4 | 0/16, None / None, 0.0 | 0/16, None / None, 0.0 |
| hbm_serve | 0/48, None / None, 0.0 | 0/48, None / None, 0.0 | 0/48, None / None, 0.0 |

### Live graph and integrity

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| graph poll p50 / p99 (ms) | 3.8096769712865353 / 6.439231801778078 | 3.0857641249895096 / 5.024998914450407 | 3.253245260566473 / 3.9553679525852203 |
| pool events | {'prestage': 26, 'demote': 156, 'evict': 7236, 'repair': 147, 'settle': 332} | {'evict_whole': 45} | {} |
| requests / hits / misses / skipped | 487 / 363 / 124 / 6 | 487 / 363 / 124 / 6 | 487 / 363 / 124 / 6 |
| verified restores, bad chunks | 20, 0 | 20, 0 | 20, 0 |
| shed fetches, failed waves, failed bursts | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| adapter fallbacks | none | none | none |
| bytes by source | {'net': 0.53, 'ldram': 0.27, 'relay': 0.138, 'lhbm': 0.034, 'rstage': 0.015, 'file': 0.012, 'lssd': 0.0} | {'file': 0.73, 'rstage': 0.135, 'ldram': 0.069, 'net': 0.065} | {'file': 0.76, 'rstage': 0.24} |
