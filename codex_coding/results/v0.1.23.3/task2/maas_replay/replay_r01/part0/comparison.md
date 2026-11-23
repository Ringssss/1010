schedule: {"seed": 1, "requests": 492, "calm": 0, "burst_load": 2.0, "amp": 40, "kinds": ["dram", "ib", "ssd_rd", "ssd_wr", "hbm_idle", "hbm_serve", "h2d"], "tenant_container": "maas:events16_part0.json", "sha256": "c6c9b4b0982c63cc914bd3ba16c35b9b76e4c03b75e9973399d0ed968c591abc", "events": 225, "by_kind": {"dram": 50, "hbm_serve": 43, "ib": 50, "ssd_rd": 40, "ssd_wr": 12, "hbm_idle": 19, "h2d": 11}, "during": 121, "mean_concurrency": 1.75, "max_concurrency": 7, "requests_without_burst": 173}

same request sequence and hit/miss pattern in every system: True

### Activation latency: restore only

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 489 | 0.23 / 0.01 / 0.99 / 3.72 | 2.27 / 0.01 / 10.36 / 65.59 | 2.94 / 0.01 / 11.99 / 65.66 | 9.8x, 10.4x | 12.7x, 12.1x |
| misses only | 115 | 0.96 / 0.70 / 3.62 / 5.37 | 9.62 / 2.46 / 65.50 / 65.98 | 12.48 / 10.24 / 65.48 / 71.23 | 10.0x, 18.1x | 13.0x, 18.1x |
| burst part, all | 489 | 0.23 / 0.01 / 0.99 / 3.72 | 2.27 / 0.01 / 10.36 / 65.59 | 2.94 / 0.01 / 11.99 / 65.66 | 9.8x, 10.4x | 12.7x, 12.1x |
| burst part, misses | 115 | 0.96 / 0.70 / 3.62 / 5.37 | 9.62 / 2.46 / 65.50 / 65.98 | 12.48 / 10.24 / 65.48 / 71.23 | 10.0x, 18.1x | 13.0x, 18.1x |
| misses, a burst on the node | 33 | 1.16 / 0.70 / 5.37 / 11.27 | 10.01 / 1.33 / 53.20 / 76.77 | 12.17 / 10.20 / 52.79 / 73.75 | 8.6x, 9.9x | 10.5x, 9.8x |
| misses, no burst on the node | 82 | 0.88 / 0.70 / 3.28 / 4.37 | 9.46 / 2.77 / 65.50 / 65.98 | 12.61 / 10.24 / 65.48 / 71.23 | 10.8x, 20.0x | 14.4x, 20.0x |
| misses, burst fired in flight | 44 | 0.92 / 0.70 / 2.04 / 11.27 | 6.77 / 1.36 / 16.09 / 76.77 | 9.21 / 10.24 / 16.96 / 73.75 | 7.4x, 7.9x | 10.0x, 8.3x |
| misses, dram on the node | 5 | 2.71 / 0.89 / 11.27 / 11.27 | 20.97 / 0.60 / 76.77 / 76.77 | 20.94 / 2.75 / 73.75 / 73.75 | 7.7x, 6.8x | 7.7x, 6.5x |
| misses, ib on the node | 8 | 1.32 / 0.89 / 5.37 / 5.37 | 11.81 / 1.36 / 53.20 / 53.20 | 15.09 / 10.27 / 52.66 / 52.66 | 8.9x, 9.9x | 11.4x, 9.8x |
| misses, ssd_rd on the node | 7 | 2.16 / 0.89 / 11.27 / 11.27 | 20.42 / 11.37 / 76.77 / 76.77 | 20.26 / 11.45 / 73.75 / 73.75 | 9.4x, 6.8x | 9.4x, 6.5x |
| misses, ssd_wr on the node | 7 | 1.16 / 0.89 / 3.41 / 3.41 | 17.96 / 13.38 / 53.00 / 53.00 | 18.35 / 11.99 / 52.79 / 52.79 | 15.5x, 15.5x | 15.8x, 15.5x |
| misses, hbm_idle on the node | 6 | 0.42 / 0.37 / 0.95 / 0.95 | 2.48 / 0.71 / 11.68 / 11.68 | 5.89 / 8.11 / 12.08 / 12.08 | 5.9x, 12.3x | 14.1x, 12.8x |
| misses, hbm_serve on the node | 13 | 0.53 / 0.40 / 1.33 / 1.33 | 3.04 / 0.63 / 13.38 / 13.38 | 6.35 / 6.05 / 12.23 / 12.23 | 5.7x, 10.0x | 11.9x, 9.2x |
| misses, h2d on the node | 1 | 0.05 / 0.05 / 0.05 / 0.05 | 0.73 / 0.73 / 0.73 / 0.73 | 0.22 / 0.22 / 0.22 / 0.22 | 14.4x, 14.4x | 4.4x, 4.4x |
| trace: peak periods, misses | 42 | 1.02 / 0.60 / 3.41 / 11.27 | 8.99 / 1.35 / 53.00 / 76.77 | 11.09 / 9.88 / 52.79 / 73.75 | 8.8x, 15.5x | 10.9x, 15.5x |
| trace: surge periods, misses | 42 | 1.26 / 0.78 / 4.37 / 11.27 | 12.66 / 2.78 / 65.59 / 76.77 | 14.54 / 10.25 / 68.31 / 73.75 | 10.1x, 15.0x | 11.6x, 15.6x |
| trace: trough periods, misses | 42 | 0.92 / 0.79 / 3.00 / 3.72 | 9.66 / 4.43 / 52.89 / 65.98 | 13.79 / 10.25 / 52.75 / 65.66 | 10.5x, 17.6x | 14.9x, 17.6x |
| trace: misses during an emergency | 31 | 0.57 / 0.65 / 1.16 / 1.33 | 4.48 / 1.00 / 11.68 / 27.14 | 8.41 / 9.89 / 27.45 / 43.20 | 7.8x, 10.1x | 14.7x, 23.7x |
| trace: misses outside emergencies | 84 | 1.10 / 0.75 / 3.72 / 11.27 | 11.52 / 2.78 / 65.59 / 76.77 | 13.99 / 10.24 / 65.66 / 73.75 | 10.5x, 17.6x | 12.7x, 17.6x |

### Activation latency: making room on the cards + restore

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 489 | 0.46 / 0.01 / 1.44 / 9.73 | 3.16 / 0.01 / 14.55 / 87.49 | 2.94 / 0.01 / 11.99 / 65.66 | 6.8x, 10.1x | 6.4x, 8.3x |
| misses only | 115 | 1.94 / 0.78 / 6.99 / 26.22 | 13.41 / 9.18 / 74.02 / 101.35 | 12.48 / 10.24 / 65.48 / 71.23 | 6.9x, 10.6x | 6.4x, 9.4x |
| burst part, all | 489 | 0.46 / 0.01 / 1.44 / 9.73 | 3.16 / 0.01 / 14.55 / 87.49 | 2.94 / 0.01 / 11.99 / 65.66 | 6.8x, 10.1x | 6.4x, 8.3x |
| burst part, misses | 115 | 1.94 / 0.78 / 6.99 / 26.22 | 13.41 / 9.18 / 74.02 / 101.35 | 12.48 / 10.24 / 65.48 / 71.23 | 6.9x, 10.6x | 6.4x, 9.4x |
| misses, a burst on the node | 33 | 1.47 / 0.71 / 6.99 / 11.61 | 13.08 / 1.36 / 69.73 / 99.26 | 12.17 / 10.20 / 52.79 / 73.76 | 8.9x, 10.0x | 8.3x, 7.6x |
| misses, no burst on the node | 82 | 2.12 / 0.79 / 5.70 / 34.22 | 13.54 / 9.84 / 74.02 / 105.80 | 12.61 / 10.24 / 65.48 / 71.23 | 6.4x, 13.0x | 5.9x, 11.5x |
| misses, burst fired in flight | 44 | 1.19 / 0.78 / 2.80 / 11.61 | 10.83 / 9.23 / 41.23 / 99.26 | 9.21 / 10.24 / 16.96 / 73.76 | 9.1x, 14.7x | 7.7x, 6.1x |
| misses, dram on the node | 5 | 2.78 / 0.89 / 11.61 / 11.61 | 25.46 / 0.60 / 99.26 / 99.26 | 20.94 / 2.75 / 73.76 / 73.76 | 9.2x, 8.6x | 7.5x, 6.4x |
| misses, ib on the node | 8 | 1.49 / 0.89 / 6.71 / 6.71 | 13.33 / 1.36 / 65.34 / 65.34 | 15.09 / 10.27 / 52.66 / 52.66 | 8.9x, 9.7x | 10.1x, 7.8x |
| misses, ssd_rd on the node | 7 | 3.08 / 0.89 / 11.61 / 11.61 | 23.94 / 13.54 / 99.26 / 99.26 | 20.26 / 11.45 / 73.76 / 73.76 | 7.8x, 8.6x | 6.6x, 6.4x |
| misses, ssd_wr on the node | 7 | 1.38 / 0.89 / 4.95 / 4.95 | 20.35 / 13.38 / 69.73 / 69.73 | 18.35 / 11.99 / 52.79 / 52.79 | 14.7x, 14.1x | 13.3x, 10.7x |
| misses, hbm_idle on the node | 6 | 0.50 / 0.70 / 0.95 / 0.95 | 9.24 / 1.36 / 41.23 / 41.23 | 5.89 / 8.11 / 12.08 / 12.08 | 18.6x, 43.6x | 11.8x, 12.8x |
| misses, hbm_serve on the node | 13 | 0.61 / 0.48 / 1.58 / 1.58 | 6.73 / 1.35 / 41.23 / 41.23 | 6.35 / 6.05 / 12.23 / 12.23 | 11.1x, 26.1x | 10.4x, 7.8x |
| misses, h2d on the node | 1 | 0.05 / 0.05 / 0.05 / 0.05 | 0.73 / 0.73 / 0.73 / 0.73 | 0.22 / 0.22 / 0.22 / 0.22 | 14.4x, 14.4x | 4.4x, 4.4x |
| trace: peak periods, misses | 42 | 1.83 / 0.67 / 9.73 / 17.78 | 12.37 / 8.84 / 69.73 / 105.80 | 11.09 / 9.88 / 52.79 / 73.76 | 6.8x, 7.2x | 6.1x, 5.4x |
| trace: surge periods, misses | 42 | 3.01 / 0.89 / 11.61 / 34.22 | 17.20 / 9.96 / 87.49 / 105.80 | 14.54 / 10.25 / 68.31 / 73.76 | 5.7x, 7.5x | 4.8x, 5.9x |
| trace: trough periods, misses | 42 | 1.73 / 0.86 / 4.72 / 26.22 | 14.22 / 9.88 / 55.60 / 101.35 | 13.79 / 10.25 / 52.75 / 65.66 | 8.2x, 11.8x | 8.0x, 11.2x |
| trace: misses during an emergency | 31 | 0.81 / 0.71 / 2.06 / 4.72 | 8.60 / 1.46 / 41.23 / 48.33 | 8.41 / 9.89 / 27.45 / 43.20 | 10.6x, 20.0x | 10.4x, 13.3x |
| trace: misses outside emergencies | 84 | 2.35 / 0.83 / 9.73 / 34.22 | 15.18 / 9.88 / 87.49 / 105.80 | 13.99 / 10.24 / 65.66 / 73.76 | 6.5x, 9.0x | 5.9x, 6.7x |

### Cold bytes per activation (file + NVMe + peer staging) / all bytes, misses only

| system | mean | p50 | p95 | max | activations with any cold byte | cold GiB total |
|---|---|---|---|---|---|---|
| fluidpool_v2 | 0.009 | 0.000 | 0.000 | 0.455 | 5/115 | 257.4 |
| janus | 0.522 | 1.000 | 1.000 | 1.000 | 60/115 | 8051.9 |
| sglang | 1.000 | 1.000 | 1.000 | 1.000 | 115/115 | 9688.9 |

### Per trace slice (cluster x period): misses, total_s mean; cold activations

| slice | requests | misses | fluidpool_v2 mean / cold | janus mean / cold | sglang mean / cold | janus / fluidpool_v2 | sglang / fluidpool_v2 |
|---|---|---|---|---|---|---|---|
| 47675276-peak-b18 | 16 | 9 | 1.076 / 0 | 15.651 / 8 | 13.331 / 9 | 14.5x | 12.4x |
| 47675276-trough-b21 | 16 | 5 | 2.108 / 0 | 29.246 / 5 | 19.945 / 5 | 13.9x | 9.5x |
| 47675276-surge-b7 | 16 | 5 | 1.459 / 0 | 28.441 / 5 | 23.515 / 5 | 19.5x | 16.1x |
| 25d10428-peak-b17 | 16 | 3 | 0.431 / 0 | 4.504 / 2 | 4.981 / 3 | 10.5x | 11.6x |
| 25d10428-trough-b27 | 16 | 4 | 1.194 / 0 | 9.824 / 3 | 10.08 / 4 | 8.2x | 8.4x |
| 25d10428-surge-b5 | 16 | 1 | 0.793 / 0 | 1.292 / 0 | 10.25 / 1 | 1.6x | 12.9x |
| 300ba195-peak+surge-b13 | 16 | 4 | 5.229 / 0 | 4.882 / 1 | 5.864 / 4 | 0.9x | 1.1x |
| 300ba195-trough-b22 | 16 | 3 | 1.305 / 0 | 13.001 / 2 | 10.319 / 3 | 10.0x | 7.9x |
| 12e1b779-peak+surge-b14 | 16 | 7 | 4.613 / 0 | 39.693 / 7 | 28.091 / 7 | 8.6x | 6.1x |
| 12e1b779-trough-b24 | 16 | 4 | 0.652 / 0 | 6.249 / 3 | 6.182 / 4 | 9.6x | 9.5x |
| 15be115d-peak-b18 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 15be115d-trough-b0 | 16 | 2 | 13.498 / 0 | 51.032 / 2 | 38.539 / 2 | 3.8x | 2.9x |
| 15be115d-surge-b13 | 16 | 7 | 6.989 / 0 | 24.347 / 6 | 22.294 / 7 | 3.5x | 3.2x |
| 6dd59611-peak-b18 | 16 | 4 | 0.933 / 0 | 4.264 / 0 | 3.247 / 4 | 4.6x | 3.5x |
| 6dd59611-trough-b11 | 16 | 5 | 1.071 / 0 | 16.43 / 4 | 24.133 / 5 | 15.3x | 22.5x |
| 6dd59611-surge-b25 | 16 | 4 | 1.769 / 0 | 3.049 / 1 | 5.768 / 4 | 1.7x | 3.3x |
| 5161c265-peak-b18 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 5161c265-trough-b11 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| 5161c265-surge-b4 | 16 | 4 | 0.469 / 0 | 13.622 / 1 | 3.889 / 4 | 29.0x | 8.3x |
| a829129a-peak-b15 | 16 | 2 | 0.836 / 0 | 7.208 / 0 | 10.901 / 2 | 8.6x | 13.0x |
| a829129a-trough-b5 | 16 | 5 | 1.034 / 0 | 18.543 / 3 | 13.636 / 5 | 17.9x | 13.2x |
| a829129a-surge-b16 | 16 | 1 | 0.122 / 0 | 2.356 / 1 | 2.346 / 1 | 19.3x | 19.2x |
| 35fecaed-peak-b4 | 16 | 7 | 0.743 / 0 | 4.723 / 3 | 7.421 / 7 | 6.4x | 10.0x |
| 35fecaed-trough-b26 | 16 | 1 | 4.723 / 0 | 9.232 / 0 | 9.887 / 1 | 2.0x | 2.1x |
| 35fecaed-surge-b13 | 16 | 6 | 1.106 / 0 | 6.845 / 2 | 10.115 / 6 | 6.2x | 9.1x |
| aa293f9a-peak-b1 | 16 | 4 | 0.329 / 0 | 0.567 / 0 | 4.71 / 4 | 1.7x | 14.3x |
| aa293f9a-trough-b27 | 16 | 9 | 0.808 / 0 | 6.579 / 1 | 10.367 / 9 | 8.1x | 12.8x |
| aa293f9a-surge-b9 | 16 | 2 | 0.168 / 0 | 0.244 / 0 | 1.282 / 2 | 1.5x | 7.6x |
| 166ffe19-peak-b18 | 16 | 2 | 0.306 / 0 | 0.513 / 0 | 2.546 / 2 | 1.7x | 8.3x |
| 166ffe19-trough-b27 | 12 | 4 | 0.343 / 0 | 0.589 / 0 | 3.636 / 4 | 1.7x | 10.6x |
| 166ffe19-surge-b7 | 13 | 1 | 0.128 / 0 | 0.403 / 0 | 2.348 / 1 | 3.1x | 18.3x |

Slices where fluidpool_v2 has the lower mean miss time: vs janus 27/28, vs sglang 28/28

### How each request was served

| requests | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| all requests | fluid 115, ipc_hit 374 | cold 60, d2d_fork 33, h2d_wakeup 22, ipc_hit 374 | cold 115, ipc_hit 374 |
| calm, all |  |  |  |
| burst part, all | fluid 115, ipc_hit 374 | cold 60, d2d_fork 33, h2d_wakeup 22, ipc_hit 374 | cold 115, ipc_hit 374 |

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations, burst part | 0 | 60 | 115 |
| requests that needed a fallback path | 0 | 1 | 0 |

### Share of (model, home) pairs that can be activated without a cold read

| part | fluidpool_v2 pairs mean / min, bytes mean / min | janus pairs mean / min, bytes mean / min | sglang pairs mean / min, bytes mean / min |
|---|---|---|---|
| calm | - | - | - |
| burst | 0.974 / 0.5588, 0.933 / 0.2861 | 0.621 / 0.3235, 0.451 / 0.2247 | 0.219 / 0.1176, 0.182 / 0.0593 |

### What the tenants got (per burst kind)

| kind | bursts | fluidpool_v2: obtained share, time to obtain mean / p95 (s) | janus: obtained share, time to obtain mean / p95 (s) | sglang: obtained share, time to obtain mean / p95 (s) |
|---|---|---|---|---|
| dram | 49 | 1.00, 99.73 / 144.49 | 1.00, 98.62 / 141.56 | 1.00, 98.22 / 142.38 |
| ib | 49 | traffic 33.749 GB/s | traffic 32.507 GB/s | traffic 32.947 GB/s |
| ssd_rd | 39 | traffic 4.871 GB/s | traffic 5.056 GB/s | traffic 5.017 GB/s |
| ssd_wr | 12 | traffic 2.263 GB/s | traffic 2.281 GB/s | traffic 2.273 GB/s |
| hbm_idle | 19 | 1.00, 3.02 / 31.24 | 1.00, 0.30 / 0.30 | 1.00, 0.30 / 0.30 |
| hbm_serve | 42 | 1.00, 2.09 / 12.35 | 1.00, 9.04 / 40.51 | 1.00, 0.30 / 0.30 |
| h2d | 11 | traffic 45.144 GB/s | traffic 43.791 GB/s | traffic 45.592 GB/s |

### How the system reacted while a burst was on

| kind | fluidpool_v2: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | janus: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | sglang: bursts answered by a yield, first yield mean / p95 (s), GiB yielded |
|---|---|---|---|
| dram | 46/49, 15.14 / 57.734, 7896.2 | 17/49, 65.934 / 105.863, 2042.6 | 0/49, None / None, 0.0 |
| hbm_idle | 18/19, 2.755 / 30.97, 1117.9 | 0/19, None / None, 0.0 | 0/19, None / None, 0.0 |
| hbm_serve | 0/42, None / None, 0.0 | 0/42, None / None, 0.0 | 0/42, None / None, 0.0 |

### Live graph and integrity

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| graph poll p50 / p99 (ms) | 3.8513028994202614 / 11.654901318252087 | 3.9349738508462906 / 6.0384077951312065 | 3.144779708236456 / 4.580733831971884 |
| pool events | {'repair': 146, 'prestage': 27, 'settle': 314, 'demote': 141, 'evict': 5928} | {'evict_whole': 42} | {} |
| requests / hits / misses / skipped | 489 / 374 / 115 / 3 | 489 / 374 / 115 / 3 | 489 / 374 / 115 / 3 |
| verified restores, bad chunks | 20, 0 | 20, 0 | 20, 0 |
| shed fetches, failed waves, failed bursts | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| adapter fallbacks | none | none | none |
| bytes by source | {'net': 0.564, 'ldram': 0.216, 'relay': 0.169, 'lhbm': 0.025, 'rstage': 0.017, 'file': 0.009, 'lssd': 0.0} | {'file': 0.671, 'rstage': 0.16, 'net': 0.095, 'ldram': 0.074} | {'file': 0.708, 'rstage': 0.292} |
