schedule: {"seed": 1, "requests": 507, "calm": 0, "burst_load": 2.0, "amp": 40, "kinds": ["dram", "ib", "ssd_rd", "ssd_wr", "hbm_idle", "hbm_serve", "h2d"], "tenant_container": "maas:events16_part2.json", "sha256": "06896d6b0b4b63a8e1c6bde25144de9a00bdcb75e717da777f731e52509e38f9", "events": 274, "by_kind": {"dram": 69, "hbm_serve": 47, "ib": 68, "ssd_rd": 41, "hbm_idle": 22, "h2d": 15, "ssd_wr": 12}, "during": 138, "mean_concurrency": 2.1, "max_concurrency": 8, "requests_without_burst": 145}

same request sequence and hit/miss pattern in every system: True

### Activation latency: restore only

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 491 | 0.34 / 0.01 / 1.36 / 6.23 | 3.47 / 0.01 / 12.58 / 66.67 | 3.96 / 0.01 / 15.16 / 66.74 | 10.2x, 9.2x | 11.6x, 11.1x |
| misses only | 113 | 1.44 / 0.83 / 5.67 / 10.99 | 15.04 / 10.27 / 66.39 / 87.07 | 17.18 / 11.02 / 66.64 / 93.80 | 10.5x, 11.7x | 11.9x, 11.8x |
| burst part, all | 491 | 0.34 / 0.01 / 1.36 / 6.23 | 3.47 / 0.01 / 12.58 / 66.67 | 3.96 / 0.01 / 15.16 / 66.74 | 10.2x, 9.2x | 11.6x, 11.1x |
| burst part, misses | 113 | 1.44 / 0.83 / 5.67 / 10.99 | 15.04 / 10.27 / 66.39 / 87.07 | 17.18 / 11.02 / 66.64 / 93.80 | 10.5x, 11.7x | 11.9x, 11.8x |
| misses, a burst on the node | 35 | 1.32 / 0.65 / 6.30 / 6.93 | 17.28 / 10.97 / 87.07 / 99.90 | 19.42 / 12.16 / 93.80 / 99.94 | 13.1x, 13.8x | 14.7x, 14.9x |
| misses, no burst on the node | 78 | 1.49 / 0.87 / 5.67 / 11.10 | 14.04 / 10.27 / 66.37 / 66.82 | 16.17 / 11.02 / 66.57 / 69.45 | 9.4x, 11.7x | 10.9x, 11.7x |
| misses, burst fired in flight | 43 | 1.29 / 0.75 / 5.02 / 10.99 | 15.54 / 9.90 / 66.39 / 99.90 | 18.15 / 11.44 / 66.74 / 99.94 | 12.1x, 13.2x | 14.1x, 13.3x |
| misses, dram on the node | 6 | 0.96 / 0.86 / 2.76 / 2.76 | 15.71 / 10.97 / 66.33 / 66.33 | 18.36 / 11.02 / 73.13 / 73.13 | 16.3x, 24.0x | 19.1x, 26.5x |
| misses, ib on the node | 15 | 2.06 / 1.04 / 6.93 / 6.93 | 20.86 / 11.03 / 99.90 / 99.90 | 21.79 / 12.16 / 99.94 / 99.94 | 10.1x, 14.4x | 10.6x, 14.4x |
| misses, ssd_rd on the node | 7 | 0.97 / 0.91 / 2.93 / 2.93 | 19.31 / 12.18 / 87.07 / 87.07 | 23.48 / 15.16 / 93.80 / 93.80 | 20.0x, 29.7x | 24.3x, 32.0x |
| misses, ssd_wr on the node | 2 | 2.88 / 5.01 / 5.01 / 5.01 | 43.04 / 56.25 / 56.25 / 56.25 | 45.89 / 56.29 / 56.29 / 56.29 | 14.9x, 11.2x | 15.9x, 11.2x |
| misses, hbm_idle on the node | 1 | 0.31 / 0.31 / 0.31 / 0.31 | 0.43 / 0.43 / 0.43 / 0.43 | 2.37 / 2.37 / 2.37 / 2.37 | 1.4x, 1.4x | 7.6x, 7.6x |
| misses, hbm_serve on the node | 14 | 0.56 / 0.63 / 0.98 / 0.98 | 5.97 / 2.08 / 19.25 / 19.25 | 8.88 / 10.36 / 21.57 / 21.57 | 10.6x, 19.6x | 15.7x, 21.9x |
| misses, h2d on the node | 3 | 1.05 / 0.98 / 1.79 / 1.79 | 8.30 / 9.95 / 12.19 / 12.19 | 8.36 / 10.05 / 12.28 / 12.28 | 7.9x, 6.8x | 7.9x, 6.9x |
| trace: peak periods, misses | 39 | 1.72 / 0.86 / 10.99 / 11.10 | 13.76 / 10.26 / 66.39 / 66.72 | 15.64 / 11.01 / 66.74 / 69.45 | 8.0x, 6.0x | 9.1x, 6.1x |
| trace: surge periods, misses | 38 | 1.22 / 0.76 / 5.67 / 6.23 | 12.75 / 9.89 / 66.67 / 66.82 | 15.38 / 10.83 / 66.29 / 66.64 | 10.5x, 11.8x | 12.6x, 11.7x |
| trace: trough periods, misses | 38 | 1.35 / 0.90 / 5.02 / 6.30 | 17.90 / 10.46 / 87.07 / 99.90 | 19.99 / 11.93 / 93.80 / 99.94 | 13.2x, 17.3x | 14.8x, 18.7x |
| trace: misses during an emergency | 28 | 1.36 / 0.75 / 6.30 / 10.99 | 15.61 / 10.43 / 66.39 / 99.90 | 17.86 / 12.16 / 66.74 / 99.94 | 11.5x, 10.5x | 13.1x, 10.6x |
| trace: misses outside emergencies | 85 | 1.46 / 0.90 / 5.02 / 11.10 | 14.86 / 10.27 / 66.37 / 87.07 | 16.96 / 11.02 / 66.57 / 93.80 | 10.1x, 13.2x | 11.6x, 13.3x |

### Activation latency: making room on the cards + restore

| requests | n | fluidpool_v2 mean / p50 / p95 / p99 (s) | janus mean / p50 / p95 / p99 (s) | sglang mean / p50 / p95 / p99 (s) | janus / fluidpool_v2 (mean, p95) | sglang / fluidpool_v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all requests | 491 | 0.77 / 0.01 / 3.41 / 13.58 | 4.44 / 0.01 / 16.57 / 103.42 | 3.96 / 0.01 / 15.16 / 66.75 | 5.7x, 4.9x | 5.1x, 4.4x |
| misses only | 113 | 3.31 / 0.93 / 11.34 / 35.52 | 19.24 / 10.39 / 90.38 / 110.91 | 17.18 / 11.02 / 66.64 / 93.81 | 5.8x, 8.0x | 5.2x, 5.9x |
| burst part, all | 491 | 0.77 / 0.01 / 3.41 / 13.58 | 4.44 / 0.01 / 16.57 / 103.42 | 3.96 / 0.01 / 15.16 / 66.75 | 5.7x, 4.9x | 5.1x, 4.4x |
| burst part, misses | 113 | 3.31 / 0.93 / 11.34 / 35.52 | 19.24 / 10.39 / 90.38 / 110.91 | 17.18 / 11.02 / 66.64 / 93.81 | 5.8x, 8.0x | 5.2x, 5.9x |
| misses, a burst on the node | 35 | 1.76 / 0.87 / 7.17 / 8.81 | 21.23 / 10.97 / 110.91 / 128.19 | 19.42 / 12.16 / 93.81 / 99.94 | 12.1x, 15.5x | 11.0x, 13.1x |
| misses, no burst on the node | 78 | 4.01 / 0.95 / 15.28 / 89.89 | 18.35 / 10.39 / 90.24 / 109.36 | 16.18 / 11.02 / 66.57 / 69.45 | 4.6x, 5.9x | 4.0x, 4.4x |
| misses, burst fired in flight | 43 | 1.99 / 0.87 / 7.17 / 15.28 | 19.17 / 10.97 / 90.24 / 128.19 | 18.15 / 11.44 / 66.75 / 99.94 | 9.7x, 12.6x | 9.1x, 9.3x |
| misses, dram on the node | 6 | 1.53 / 0.98 / 3.41 / 3.41 | 19.77 / 10.97 / 89.40 / 89.40 | 18.36 / 11.02 / 73.13 / 73.13 | 12.9x, 26.2x | 12.0x, 21.5x |
| misses, ib on the node | 15 | 2.82 / 1.77 / 8.81 / 8.81 | 26.44 / 11.03 / 128.19 / 128.19 | 21.79 / 12.16 / 99.94 / 99.94 | 9.4x, 14.5x | 7.7x, 11.3x |
| misses, ssd_rd on the node | 7 | 1.01 / 0.91 / 3.07 / 3.07 | 22.87 / 12.18 / 110.91 / 110.91 | 23.48 / 15.16 / 93.81 / 93.81 | 22.7x, 36.1x | 23.3x, 30.5x |
| misses, ssd_wr on the node | 2 | 3.13 / 5.38 / 5.38 / 5.38 | 48.06 / 63.88 / 63.88 / 63.88 | 45.90 / 56.29 / 56.29 / 56.29 | 15.4x, 11.9x | 14.7x, 10.5x |
| misses, hbm_idle on the node | 1 | 0.31 / 0.31 / 0.31 / 0.31 | 0.43 / 0.43 / 0.43 / 0.43 | 2.37 / 2.37 / 2.37 / 2.37 | 1.4x, 1.4x | 7.6x, 7.6x |
| misses, hbm_serve on the node | 14 | 0.57 / 0.63 / 0.98 / 0.98 | 6.37 / 2.92 / 19.25 / 19.25 | 8.88 / 10.36 / 21.57 / 21.57 | 11.2x, 19.6x | 15.6x, 21.9x |
| misses, h2d on the node | 3 | 1.05 / 0.98 / 1.79 / 1.79 | 8.30 / 9.95 / 12.19 / 12.19 | 8.36 / 10.05 / 12.28 / 12.28 | 7.9x, 6.8x | 7.9x, 6.9x |
| trace: peak periods, misses | 39 | 2.57 / 0.93 / 11.27 / 18.92 | 18.21 / 10.68 / 104.42 / 109.36 | 15.64 / 11.01 / 66.75 / 69.45 | 7.1x, 9.3x | 6.1x, 5.9x |
| trace: surge periods, misses | 38 | 2.83 / 0.90 / 13.58 / 35.52 | 15.76 / 9.89 / 86.41 / 103.42 | 15.38 / 10.83 / 66.30 / 66.64 | 5.6x, 6.4x | 5.4x, 4.9x |
| trace: trough periods, misses | 38 | 4.54 / 1.02 / 15.28 / 89.89 | 23.00 / 12.18 / 110.91 / 128.19 | 19.99 / 11.93 / 93.81 / 99.94 | 5.1x, 7.3x | 4.4x, 6.1x |
| trace: misses during an emergency | 28 | 2.31 / 0.87 / 11.27 / 13.58 | 19.54 / 12.18 / 90.24 / 128.19 | 17.86 / 12.16 / 66.75 / 99.94 | 8.5x, 8.0x | 7.7x, 5.9x |
| trace: misses outside emergencies | 85 | 3.65 / 0.95 / 11.34 / 89.89 | 19.14 / 10.37 / 90.38 / 110.91 | 16.96 / 11.02 / 66.57 / 93.81 | 5.2x, 8.0x | 4.6x, 5.9x |

### Cold bytes per activation (file + NVMe + peer staging) / all bytes, misses only

| system | mean | p50 | p95 | max | activations with any cold byte | cold GiB total |
|---|---|---|---|---|---|---|
| fluidpool_v2 | 0.018 | 0.000 | 0.081 | 1.000 | 17/113 | 425.1 |
| janus | 0.681 | 1.000 | 1.000 | 1.000 | 77/113 | 12703.3 |
| sglang | 1.000 | 1.000 | 1.000 | 1.000 | 113/113 | 13850.1 |

### Per trace slice (cluster x period): misses, total_s mean; cold activations

| slice | requests | misses | fluidpool_v2 mean / cold | janus mean / cold | sglang mean / cold | janus / fluidpool_v2 | sglang / fluidpool_v2 |
|---|---|---|---|---|---|---|---|
| 16c7cba4-peak-b18 | 16 | 4 | 0.881 / 0 | 10.217 / 4 | 9.043 / 4 | 11.6x | 10.3x |
| 16c7cba4-trough-b24 | 16 | 4 | 3.72 / 0 | 37.169 / 3 | 30.141 / 4 | 10.0x | 8.1x |
| 16c7cba4-surge-b16 | 16 | 4 | 1.682 / 0 | 9.792 / 4 | 8.713 / 4 | 5.8x | 5.2x |
| 695f3443-peak-b15 | 16 | 2 | 0.8 / 0 | 5.861 / 1 | 11.998 / 2 | 7.3x | 15.0x |
| 695f3443-trough-b25 | 16 | 1 | 5.703 / 0 | 18.467 / 1 | 11.015 / 1 | 3.2x | 1.9x |
| 695f3443-surge-b5 | 16 | 7 | 7.676 / 0 | 25.094 / 6 | 19.268 / 7 | 3.3x | 2.5x |
| a0e03dca-peak-b19 | 16 | 3 | 0.74 / 0 | 1.889 / 1 | 5.255 / 3 | 2.6x | 7.1x |
| a0e03dca-trough-b21 | 16 | 1 | 0.41 / 0 | 0.415 / 0 | 2.346 / 1 | 1.0x | 5.7x |
| a0e03dca-surge-b4 | 16 | 2 | 6.239 / 0 | 43.89 / 1 | 38.285 / 2 | 7.0x | 6.1x |
| 7f0b52be-peak-b26 | 16 | 5 | 1.92 / 0 | 27.788 / 5 | 22.385 / 5 | 14.5x | 11.7x |
| 7f0b52be-trough-b12 | 16 | 5 | 19.463 / 0 | 24.875 / 4 | 22.574 / 5 | 1.3x | 1.2x |
| 7f0b52be-surge-b5 | 16 | 5 | 0.838 / 0 | 8.799 / 4 | 10.181 / 5 | 10.5x | 12.1x |
| 7392bcc6-peak-b15 | 16 | 5 | 3.541 / 0 | 30.413 / 5 | 20.123 / 5 | 8.6x | 5.7x |
| 7392bcc6-trough-b21 | 16 | 6 | 0.776 / 0 | 5.652 / 2 | 6.766 / 6 | 7.3x | 8.7x |
| 7392bcc6-surge-b13 | 16 | 4 | 0.611 / 0 | 5.317 / 1 | 12.197 / 4 | 8.7x | 20.0x |
| 6a2e1759-peak-b18 | 16 | 3 | 0.881 / 0 | 1.519 / 0 | 5.872 / 3 | 1.7x | 6.7x |
| 6a2e1759-trough-b25 | 16 | 4 | 1.278 / 0 | 15.659 / 2 | 8.685 / 4 | 12.3x | 6.8x |
| 6a2e1759-surge-b4 | 16 | 3 | 3.232 / 0 | 32.365 / 2 | 26.94 / 3 | 10.0x | 8.3x |
| 297c7d2f-peak-b3 | 16 | 2 | 3.016 / 0 | 41.567 / 2 | 38.138 / 2 | 13.8x | 12.6x |
| 297c7d2f-trough-b23 | 16 | 4 | 2.76 / 0 | 38.047 / 4 | 34.019 / 4 | 13.8x | 12.3x |
| 297c7d2f-surge-b2 | 16 | 6 | 1.781 / 0 | 18.221 / 5 | 20.879 / 6 | 10.2x | 11.7x |
| d94105a5-peak-b26 | 16 | 8 | 6.009 / 0 | 32.565 / 7 | 24.266 / 8 | 5.4x | 4.0x |
| d94105a5-trough-b6 | 16 | 10 | 3.203 / 0 | 32.69 / 10 | 29.663 / 10 | 10.2x | 9.3x |
| d94105a5-surge-b13 | 16 | 4 | 0.486 / 0 | 3.864 / 3 | 4.327 / 4 | 8.0x | 8.9x |
| 5d670c0a-peak+surge-b12 | 16 | 2 | 2.747 / 0 | 4.338 / 0 | 6.277 / 2 | 1.6x | 2.3x |
| 5d670c0a-trough-b8 | 16 | 1 | 0.9 / 0 | 0.416 / 0 | 2.343 / 1 | 0.5x | 2.6x |
| ce016c0b-peak-b18 | 16 | 5 | 0.662 / 0 | 0.791 / 0 | 4.154 / 5 | 1.2x | 6.3x |
| ce016c0b-trough-b11 | 14 | 2 | 0.184 / 0 | 3.045 / 0 | 1.282 / 2 | 16.5x | 7.0x |
| ce016c0b-surge-b6 | 16 | 1 | 0.126 / 0 | 0.405 / 0 | 2.344 / 1 | 3.2x | 18.6x |
| abb94894-peak-b9 | 16 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| abb94894-trough-b24 | 13 | 0 | - / 0 | - / 0 | - / 0 | - | - |
| abb94894-surge-b7 | 0 | 0 | - / 0 | - / 0 | - / 0 | - | - |

Slices where fluidpool_v2 has the lower mean miss time: vs janus 28/29, vs sglang 29/29

### How each request was served

| requests | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| all requests | fluid 113, ipc_hit 378 | cold 77, d2d_fork 21, h2d_wakeup 15, ipc_hit 378 | cold 113, ipc_hit 378 |
| calm, all |  |  |  |
| burst part, all | fluid 113, ipc_hit 378 | cold 77, d2d_fork 21, h2d_wakeup 15, ipc_hit 378 | cold 113, ipc_hit 378 |

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations, burst part | 0 | 77 | 113 |
| requests that needed a fallback path | 0 | 0 | 0 |

### Share of (model, home) pairs that can be activated without a cold read

| part | fluidpool_v2 pairs mean / min, bytes mean / min | janus pairs mean / min, bytes mean / min | sglang pairs mean / min, bytes mean / min |
|---|---|---|---|
| calm | - | - | - |
| burst | 0.984 / 0.7353, 0.957 / 0.4702 | 0.573 / 0.2941, 0.455 / 0.1848 | 0.197 / 0.0882, 0.194 / 0.0658 |

### What the tenants got (per burst kind)

| kind | bursts | fluidpool_v2: obtained share, time to obtain mean / p95 (s) | janus: obtained share, time to obtain mean / p95 (s) | sglang: obtained share, time to obtain mean / p95 (s) |
|---|---|---|---|---|
| dram | 66 | 1.00, 90.63 / 139.98 | 1.00, 90.56 / 140.06 | 1.00, 90.17 / 138.78 |
| ib | 66 | traffic 38.608 GB/s | traffic 38.148 GB/s | traffic 37.547 GB/s |
| ssd_rd | 41 | traffic 5.058 GB/s | traffic 5.101 GB/s | traffic 5.027 GB/s |
| ssd_wr | 11 | traffic 2.595 GB/s | traffic 2.711 GB/s | traffic 2.695 GB/s |
| hbm_idle | 21 | 0.95, 3.06 / 16.52 | 1.00, 0.30 / 0.30 | 1.00, 0.30 / 0.30 |
| hbm_serve | 45 | 1.00, 2.65 / 18.78 | 1.00, 7.75 / 35.93 | 1.00, 0.30 / 0.31 |
| h2d | 13 | traffic 46.203 GB/s | traffic 45.988 GB/s | traffic 45.992 GB/s |

### How the system reacted while a burst was on

| kind | fluidpool_v2: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | janus: bursts answered by a yield, first yield mean / p95 (s), GiB yielded | sglang: bursts answered by a yield, first yield mean / p95 (s), GiB yielded |
|---|---|---|---|
| dram | 63/66, 18.09 / 62.615, 9245.7 | 17/66, 73.517 / 109.758, 1199.8 | 0/66, None / None, 0.0 |
| hbm_idle | 19/21, 1.011 / 16.129, 924.3 | 0/21, None / None, 0.0 | 0/21, None / None, 0.0 |
| hbm_serve | 0/45, None / None, 0.0 | 0/45, None / None, 0.0 | 0/45, None / None, 0.0 |

### Live graph and integrity

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| graph poll p50 / p99 (ms) | 3.8619888946413994 / 6.599590182304382 | 3.2394863665103912 / 5.421493202447891 | 3.834121860563755 / 5.3466917015612125 |
| pool events | {'prestage': 30, 'demote': 153, 'evict': 6958, 'repair': 153, 'settle': 360} | {'evict_whole': 33} | {} |
| requests / hits / misses / skipped | 491 / 378 / 113 / 16 | 491 / 378 / 113 / 16 | 491 / 378 / 113 / 16 |
| verified restores, bad chunks | 24, 0 | 24, 0 | 24, 0 |
| shed fetches, failed waves, failed bursts | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| adapter fallbacks | none | none | none |
| bytes by source | {'net': 0.586, 'ldram': 0.245, 'relay': 0.129, 'rstage': 0.017, 'file': 0.013, 'lhbm': 0.01, 'lssd': 0.001} | {'file': 0.769, 'rstage': 0.149, 'net': 0.043, 'ldram': 0.039} | {'file': 0.787, 'rstage': 0.213} |
