# MaaS-trace replay: 4 chunk(s) merged (part0, part1, part2, part3)

119 trace slices (cluster x 6-hour period), 1881 requests, 414 misses per system (identical sequence in every system: True).


## Activation latency of misses, making room + restore (s): mean / p50 / p95 / p99

| group | n | fluidpool_v2 | janus | sglang | janus / v2 (mean, p95) | sglang / v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all misses | 414 | 2.62 / 0.86 / 9.73 / 34.22 | 15.95 / 9.91 / 86.41 / 105.80 | 14.90 / 10.26 / 66.30 / 73.13 | 6.1x, 8.9x | 5.7x, 6.8x |
| peak periods | 151 | 1.86 / 0.78 / 9.63 / 17.78 | 15.75 / 9.92 / 90.13 / 109.36 | 13.74 / 10.25 / 66.34 / 72.78 | 8.5x, 9.4x | 7.4x, 6.9x |
| trough periods | 142 | 3.67 / 0.88 / 13.00 / 74.27 | 17.43 / 9.91 / 87.53 / 110.91 | 16.56 / 10.26 / 65.66 / 93.81 | 4.7x, 6.7x | 4.5x, 5.1x |
| surge periods | 147 | 2.42 / 0.89 / 11.34 / 34.22 | 15.39 / 9.95 / 85.22 / 103.42 | 14.53 / 10.26 / 66.30 / 73.76 | 6.4x, 7.5x | 6.0x, 5.8x |
| during an emergency | 99 | 2.38 / 0.78 / 7.17 / 74.27 | 11.79 / 3.81 / 48.33 / 128.19 | 12.60 / 10.25 / 43.20 / 99.94 | 4.9x, 6.7x | 5.3x, 6.0x |
| a burst on the node | 133 | 1.74 / 0.80 / 7.17 / 13.11 | 14.32 / 6.30 / 86.45 / 110.91 | 14.19 / 10.26 / 66.34 / 93.81 | 8.2x, 12.1x | 8.2x, 9.2x |
| burst fired in flight | 155 | 2.24 / 0.79 / 7.17 / 29.87 | 13.43 / 9.57 / 64.53 / 110.91 | 12.88 / 10.26 / 56.21 / 93.81 | 6.0x, 9.0x | 5.8x, 7.8x |

## Activation latency of misses, restore only (s): mean / p50 / p95 / p99

| group | n | fluidpool_v2 | janus | sglang | janus / v2 (mean, p95) | sglang / v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all misses | 414 | 1.14 / 0.75 / 4.20 / 9.11 | 12.17 / 7.96 / 65.98 / 68.85 | 14.90 / 10.26 / 66.29 / 73.13 | 10.6x, 15.7x | 13.0x, 15.8x |
| peak periods | 151 | 1.16 / 0.70 / 4.08 / 11.10 | 11.69 / 3.48 / 65.73 / 67.10 | 13.74 / 10.25 / 66.33 / 72.78 | 10.1x, 16.1x | 11.8x, 16.3x |
| trough periods | 142 | 1.12 / 0.80 / 3.95 / 6.30 | 13.11 / 9.88 / 65.98 / 87.07 | 16.56 / 10.26 / 65.66 / 93.80 | 11.7x, 16.7x | 14.8x, 16.6x |
| surge periods | 147 | 1.20 / 0.76 / 4.22 / 11.27 | 11.94 / 4.24 / 65.73 / 76.77 | 14.53 / 10.26 / 66.29 / 73.75 | 10.0x, 15.6x | 12.1x, 15.7x |
| during an emergency | 99 | 0.88 / 0.70 / 2.02 / 10.99 | 8.84 / 1.55 / 38.39 / 99.90 | 12.60 / 10.25 / 43.20 / 99.94 | 10.0x, 19.0x | 14.3x, 21.3x |
| a burst on the node | 133 | 1.08 / 0.70 / 4.05 / 9.11 | 11.20 / 2.35 / 66.14 / 87.07 | 14.19 / 10.26 / 66.34 / 93.80 | 10.3x, 16.3x | 13.1x, 16.4x |
| burst fired in flight | 155 | 1.03 / 0.70 / 2.93 / 11.27 | 10.06 / 2.76 / 56.26 / 87.07 | 12.88 / 10.26 / 56.21 / 93.80 | 9.7x, 19.2x | 12.5x, 19.2x |

## How misses were served

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations | 0 | 244 | 414 |
| activations reading any disk byte | 38 | 244 | 414 |
| bytes read from disk / file | 2.6% | 86.0% | 100.0% |
| (model, home) pairs warm at waves, mean | 98.0% | 61.6% | 21.3% |
| (model, home) pairs warm at waves, min | 55.9% | 29.4% | 8.8% |
| bytes warm at waves, mean | 94.4% | 46.1% | 19.1% |
| kinds | fluid 414 | cold 244, d2d_fork 92, h2d_wakeup 78 | cold 414 |

## Per slice: ratio of mean miss time to fluidpool_v2 (108 slices with misses)

| baseline | v2 faster in | geometric mean ratio | median ratio | min ratio | max ratio |
|---|---|---|---|---|---|
| janus | 102/108 | 5.01x | 6.36x | 0.46x | 29.04x |
| sglang | 107/108 | 7.53x | 8.72x | 0.8x | 27.4x |

## Per cluster: ratio of mean miss time to fluidpool_v2 (40 clusters with misses)

| baseline | v2 faster in | geometric mean ratio | median ratio | min ratio | max ratio |
|---|---|---|---|---|---|
| janus | 40/40 | 5.81x | 6.89x | 1.42x | 29.04x |
| sglang | 40/40 | 6.96x | 7.82x | 2.03x | 21.28x |

## By model family: mean miss time, total (s)

| family | misses | fluidpool_v2 | janus | sglang |
|---|---|---|---|---|
| 0.6B | 28 | 0.32 | 2.58 | 0.33 |
| 8B | 115 | 1.33 | 2.95 | 3.28 |
| 35B | 228 | 2.61 | 11.43 | 13.15 |
| GLM 705 GiB | 43 | 7.61 | 83.36 | 64.73 |

## Per slice detail

| slice | period | misses | fluidpool_v2 | janus | sglang |
|---|---|---|---|---|---|
| 11c796ad-peak-b14 | peak | 2 | 0.61 | 8.73 | 5.34 |
| 11c796ad-surge-b2 | surge | 1 | 0.04 | 0.23 | 0.22 |
| 11c796ad-trough-b1 | trough | 2 | 0.76 | 1.69 | 6.30 |
| 12e1b779-peak+surge-b14 | peak+surge | 7 | 4.61 | 39.69 | 28.09 |
| 12e1b779-trough-b24 | trough | 4 | 0.65 | 6.25 | 6.18 |
| 152146f3-peak-b20 | peak | 2 | 0.32 | 0.41 | 2.55 |
| 152146f3-trough-b3 | trough | 1 | 0.24 | 2.35 | 2.35 |
| 15be115d-surge-b13 | surge | 7 | 6.99 | 24.35 | 22.29 |
| 15be115d-trough-b0 | trough | 2 | 13.50 | 51.03 | 38.54 |
| 166ffe19-peak-b18 | peak | 2 | 0.31 | 0.51 | 2.55 |
| 166ffe19-surge-b7 | surge | 1 | 0.13 | 0.40 | 2.35 |
| 166ffe19-trough-b27 | trough | 4 | 0.34 | 0.59 | 3.64 |
| 16c7cba4-peak-b18 | peak | 4 | 0.88 | 10.22 | 9.04 |
| 16c7cba4-surge-b16 | surge | 4 | 1.68 | 9.79 | 8.71 |
| 16c7cba4-trough-b24 | trough | 4 | 3.72 | 37.17 | 30.14 |
| 1fff2857-peak+surge-b0 | peak+surge | 1 | 0.41 | 0.51 | 4.68 |
| 1fff2857-trough-b22 | trough | 3 | 0.77 | 9.07 | 9.36 |
| 25d10428-peak-b17 | peak | 3 | 0.43 | 4.50 | 4.98 |
| 25d10428-surge-b5 | surge | 1 | 0.79 | 1.29 | 10.25 |
| 25d10428-trough-b27 | trough | 4 | 1.19 | 9.82 | 10.08 |
| 297c7d2f-peak-b3 | peak | 2 | 3.02 | 41.57 | 38.14 |
| 297c7d2f-surge-b2 | surge | 6 | 1.78 | 18.22 | 20.88 |
| 297c7d2f-trough-b23 | trough | 4 | 2.76 | 38.05 | 34.02 |
| 300ba195-peak+surge-b13 | peak+surge | 4 | 5.23 | 4.88 | 5.86 |
| 300ba195-trough-b22 | trough | 3 | 1.30 | 13.00 | 10.32 |
| 35fecaed-peak-b4 | peak | 7 | 0.74 | 4.72 | 7.42 |
| 35fecaed-surge-b13 | surge | 6 | 1.11 | 6.84 | 10.12 |
| 35fecaed-trough-b26 | trough | 1 | 4.72 | 9.23 | 9.89 |
| 47675276-peak-b18 | peak | 9 | 1.08 | 15.65 | 13.33 |
| 47675276-surge-b7 | surge | 5 | 1.46 | 28.44 | 23.52 |
| 47675276-trough-b21 | trough | 5 | 2.11 | 29.25 | 19.95 |
| 48994d1f-peak-b14 | peak | 2 | 0.96 | 6.16 | 10.61 |
| 48994d1f-surge-b13 | surge | 4 | 1.00 | 7.58 | 6.59 |
| 48994d1f-trough-b9 | trough | 1 | 0.47 | 2.36 | 2.35 |
| 4aaf7c9d-peak-b14 | peak | 6 | 0.39 | 10.00 | 1.78 |
| 4aaf7c9d-surge-b17 | surge | 7 | 1.30 | 13.79 | 17.76 |
| 4aaf7c9d-trough-b7 | trough | 2 | 0.46 | 0.41 | 2.55 |
| 5161c265-surge-b4 | surge | 4 | 0.47 | 13.62 | 3.89 |
| 5d670c0a-peak+surge-b12 | peak+surge | 2 | 2.75 | 4.34 | 6.28 |
| 5d670c0a-trough-b8 | trough | 1 | 0.90 | 0.42 | 2.34 |
| 695f3443-peak-b15 | peak | 2 | 0.80 | 5.86 | 12.00 |
| 695f3443-surge-b5 | surge | 7 | 7.68 | 25.09 | 19.27 |
| 695f3443-trough-b25 | trough | 1 | 5.70 | 18.47 | 11.02 |
| 6a2e1759-peak-b18 | peak | 3 | 0.88 | 1.52 | 5.87 |
| 6a2e1759-surge-b4 | surge | 3 | 3.23 | 32.37 | 26.94 |
| 6a2e1759-trough-b25 | trough | 4 | 1.28 | 15.66 | 8.69 |
| 6b0124da-peak-b24 | peak | 7 | 2.62 | 48.57 | 40.16 |
| 6b0124da-surge-b10 | surge | 5 | 5.85 | 34.99 | 31.68 |
| 6b0124da-trough-b18 | trough | 5 | 10.21 | 17.63 | 16.95 |
| 6ca26d7e-peak+surge-b26 | peak+surge | 3 | 1.27 | 7.28 | 8.29 |
| 6ca26d7e-trough-b17 | trough | 3 | 0.71 | 3.42 | 7.86 |
| 6dd59611-peak-b18 | peak | 4 | 0.93 | 4.26 | 3.25 |
| 6dd59611-surge-b25 | surge | 4 | 1.77 | 3.05 | 5.77 |
| 6dd59611-trough-b11 | trough | 5 | 1.07 | 16.43 | 24.13 |
| 7392bcc6-peak-b15 | peak | 5 | 3.54 | 30.41 | 20.12 |
| 7392bcc6-surge-b13 | surge | 4 | 0.61 | 5.32 | 12.20 |
| 7392bcc6-trough-b21 | trough | 6 | 0.78 | 5.65 | 6.77 |
| 7f0b52be-peak-b26 | peak | 5 | 1.92 | 27.79 | 22.39 |
| 7f0b52be-surge-b5 | surge | 5 | 0.84 | 8.80 | 10.18 |
| 7f0b52be-trough-b12 | trough | 5 | 19.46 | 24.88 | 22.57 |
| 87e735ea-peak-b15 | peak | 8 | 0.56 | 9.72 | 9.85 |
| 87e735ea-trough-b21 | trough | 2 | 0.44 | 0.76 | 6.30 |
| a0e03dca-peak-b19 | peak | 3 | 0.74 | 1.89 | 5.25 |
| a0e03dca-surge-b4 | surge | 2 | 6.24 | 43.89 | 38.28 |
| a0e03dca-trough-b21 | trough | 1 | 0.41 | 0.41 | 2.35 |
| a829129a-peak-b15 | peak | 2 | 0.84 | 7.21 | 10.90 |
| a829129a-surge-b16 | surge | 1 | 0.12 | 2.36 | 2.35 |
| a829129a-trough-b5 | trough | 5 | 1.03 | 18.54 | 13.64 |
| aa293f9a-peak-b1 | peak | 4 | 0.33 | 0.57 | 4.71 |
| aa293f9a-surge-b9 | surge | 2 | 0.17 | 0.24 | 1.28 |
| aa293f9a-trough-b27 | trough | 9 | 0.81 | 6.58 | 10.37 |
| aca15fe4-surge-b24 | surge | 4 | 0.68 | 4.46 | 11.27 |
| aca15fe4-trough-b25 | trough | 3 | 1.06 | 3.58 | 15.89 |
| b070d950-peak-b18 | peak | 1 | 0.90 | 1.18 | 17.83 |
| b070d950-surge-b13 | surge | 1 | 0.73 | 12.18 | 12.30 |
| b070d950-trough-b0 | trough | 2 | 0.39 | 3.69 | 10.69 |
| b466e1dd-peak+surge-b1 | peak+surge | 9 | 1.33 | 20.62 | 14.62 |
| b466e1dd-trough-b27 | trough | 7 | 1.86 | 19.93 | 16.54 |
| b73bbb25-peak-b1 | peak | 3 | 0.62 | 3.77 | 7.49 |
| b73bbb25-surge-b0 | surge | 2 | 0.65 | 4.94 | 6.51 |
| b73bbb25-trough-b9 | trough | 1 | 0.90 | 0.92 | 10.26 |
| bc54c1e8-peak-b19 | peak | 1 | 1.18 | 3.48 | 10.24 |
| bc54c1e8-surge-b1 | surge | 6 | 0.94 | 9.14 | 12.18 |
| bc54c1e8-trough-b24 | trough | 5 | 12.23 | 46.36 | 34.50 |
| c0c1249a-peak-b7 | peak | 11 | 3.03 | 31.50 | 24.96 |
| c0c1249a-surge-b6 | surge | 8 | 3.53 | 27.33 | 23.92 |
| c0c1249a-trough-b21 | trough | 10 | 3.05 | 26.35 | 26.94 |
| c176be71-peak-b18 | peak | 1 | 0.03 | 0.07 | 0.40 |
| c176be71-surge-b17 | surge | 3 | 0.73 | 1.33 | 5.67 |
| c176be71-trough-b12 | trough | 1 | 0.07 | 0.04 | 0.22 |
| ce016c0b-peak-b18 | peak | 5 | 0.66 | 0.79 | 4.15 |
| ce016c0b-surge-b6 | surge | 1 | 0.13 | 0.41 | 2.34 |
| ce016c0b-trough-b11 | trough | 2 | 0.18 | 3.04 | 1.28 |
| d386859a-peak-b18 | peak | 3 | 0.50 | 4.99 | 8.64 |
| d386859a-surge-b16 | surge | 4 | 0.68 | 8.52 | 8.99 |
| d386859a-trough-b27 | trough | 6 | 13.32 | 23.76 | 20.03 |
| d94105a5-peak-b26 | peak | 8 | 6.01 | 32.56 | 24.27 |
| d94105a5-surge-b13 | surge | 4 | 0.49 | 3.86 | 4.33 |
| d94105a5-trough-b6 | trough | 10 | 3.20 | 32.69 | 29.66 |
| dbbd6bda-peak-b18 | peak | 4 | 0.54 | 6.85 | 8.33 |
| dbbd6bda-surge-b1 | surge | 5 | 2.71 | 11.53 | 10.74 |
| dbbd6bda-trough-b23 | trough | 1 | 8.60 | 16.62 | 9.97 |
| f652c18d-peak-b18 | peak | 1 | 12.86 | 11.73 | 10.34 |
| f652c18d-surge-b12 | surge | 3 | 1.30 | 7.18 | 5.76 |
| f652c18d-trough-b27 | trough | 3 | 1.19 | 7.08 | 4.54 |
| fd725c8f-peak-b14 | peak | 5 | 1.10 | 3.23 | 7.17 |
| fd725c8f-surge-b3 | surge | 1 | 1.55 | 1.07 | 11.34 |
| fd725c8f-trough-b9 | trough | 4 | 3.78 | 8.49 | 15.01 |
