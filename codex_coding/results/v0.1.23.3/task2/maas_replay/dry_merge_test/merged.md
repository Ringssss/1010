# MaaS-trace replay: 1 chunk(s) merged (part0)

31 trace slices (cluster x 6-hour period), 489 requests, 115 misses per system (identical sequence in every system: True).


## Activation latency of misses, making room + restore (s): mean / p50 / p95 / p99

| group | n | fluidpool_v2 | janus | sglang | janus / v2 (mean, p95) | sglang / v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all misses | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.5x | 15.8x, 38.5x |
| peak periods | 42 | 0.64 / 0.77 / 1.45 / 2.96 | 8.29 / 2.55 / 56.87 / 59.44 | 9.95 / 10.70 / 56.87 / 59.44 | 13.0x, 39.3x | 15.6x, 39.3x |
| trough periods | 42 | 0.74 / 0.77 / 1.41 / 2.96 | 8.78 / 2.55 / 56.87 / 59.44 | 11.64 / 10.70 / 56.87 / 59.44 | 11.9x, 40.4x | 15.7x, 40.4x |
| surge periods | 42 | 0.72 / 0.77 / 1.54 / 2.87 | 11.42 / 2.55 / 59.44 / 59.44 | 13.01 / 10.70 / 59.44 / 59.44 | 15.8x, 38.5x | 18.0x, 38.5x |
| during an emergency | 31 | 0.54 / 0.38 / 0.80 / 0.80 | 3.98 / 0.80 / 11.09 / 11.09 | 6.32 / 2.55 / 11.09 / 11.09 | 7.4x, 14.0x | 11.8x, 14.0x |
| a burst on the node | 33 | 0.65 / 0.77 / 1.45 / 2.96 | 9.18 / 0.85 / 56.87 / 59.44 | 10.78 / 10.70 / 56.87 / 59.44 | 14.1x, 39.3x | 16.5x, 39.3x |
| burst fired in flight | 44 | 0.59 / 0.77 / 0.80 / 1.45 | 5.99 / 0.85 / 11.09 / 59.44 | 8.12 / 10.70 / 11.09 / 59.44 | 10.2x, 14.0x | 13.8x, 14.0x |

## Activation latency of misses, restore only (s): mean / p50 / p95 / p99

| group | n | fluidpool_v2 | janus | sglang | janus / v2 (mean, p95) | sglang / v2 (mean, p95) |
|---|---|---|---|---|---|---|
| all misses | 115 | 0.69 / 0.77 / 1.54 / 2.96 | 8.86 / 2.55 / 59.44 / 59.44 | 10.98 / 10.70 / 59.44 / 59.44 | 12.8x, 38.6x | 15.8x, 38.6x |
| peak periods | 42 | 0.64 / 0.77 / 1.45 / 2.96 | 8.29 / 2.55 / 56.87 / 59.44 | 9.95 / 10.70 / 56.87 / 59.44 | 13.0x, 39.3x | 15.6x, 39.3x |
| trough periods | 42 | 0.74 / 0.77 / 1.41 / 2.96 | 8.78 / 2.55 / 56.87 / 59.44 | 11.64 / 10.70 / 56.87 / 59.44 | 11.9x, 40.4x | 15.7x, 40.4x |
| surge periods | 42 | 0.72 / 0.77 / 1.54 / 2.87 | 11.42 / 2.55 / 59.44 / 59.44 | 13.01 / 10.70 / 59.44 / 59.44 | 15.8x, 38.6x | 18.0x, 38.6x |
| during an emergency | 31 | 0.53 / 0.38 / 0.80 / 0.80 | 3.98 / 0.80 / 11.09 / 11.09 | 6.32 / 2.55 / 11.09 / 11.09 | 7.5x, 14.0x | 11.8x, 14.0x |
| a burst on the node | 33 | 0.65 / 0.77 / 1.45 / 2.96 | 9.18 / 0.85 / 56.87 / 59.44 | 10.78 / 10.70 / 56.87 / 59.44 | 14.1x, 39.3x | 16.5x, 39.3x |
| burst fired in flight | 44 | 0.59 / 0.77 / 0.80 / 1.45 | 5.99 / 0.85 / 11.09 / 59.44 | 8.12 / 10.70 / 11.09 / 59.44 | 10.2x, 14.0x | 13.8x, 14.0x |

## How misses were served

| | fluidpool_v2 | janus | sglang |
|---|---|---|---|
| cold activations | 0 | 61 | 115 |
| activations reading any disk byte | 1 | 61 | 115 |
| bytes read from disk / file | 0.1% | 83.3% | 100.0% |
| (model, home) pairs warm at waves, mean | 99.0% | 61.6% | 21.9% |
| (model, home) pairs warm at waves, min | 70.6% | 29.4% | 11.8% |
| bytes warm at waves, mean | 98.0% | 44.7% | 18.2% |
| kinds | fluid 115 | cold 61, d2d_fork 33, h2d_wakeup 21 | cold 115 |

## Per slice: ratio of mean miss time to fluidpool_v2 (28 slices with misses)

| baseline | v2 faster in | geometric mean ratio | median ratio | min ratio | max ratio |
|---|---|---|---|---|---|
| janus | 20/28 | 4.68x | 7.39x | 1.0x | 25.33x |
| sglang | 28/28 | 12.1x | 13.18x | 6.36x | 25.33x |

## Per cluster: ratio of mean miss time to fluidpool_v2 (11 clusters with misses)

| baseline | v2 faster in | geometric mean ratio | median ratio | min ratio | max ratio |
|---|---|---|---|---|---|
| janus | 10/11 | 7.61x | 7.39x | 1.0x | 23.7x |
| sglang | 11/11 | 13.66x | 12.99x | 6.74x | 23.7x |

## By model family: mean miss time, total (s)

| family | misses | fluidpool_v2 | janus | sglang |
|---|---|---|---|---|
| 0.6B | 10 | 0.06 | 0.08 | 0.26 |
| 8B | 38 | 0.39 | 1.01 | 2.55 |
| 35B | 58 | 0.79 | 7.81 | 10.97 |
| GLM 705 GiB | 9 | 2.09 | 58.58 | 58.58 |

## Per slice detail

| slice | period | misses | fluidpool_v2 | janus | sglang |
|---|---|---|---|---|---|
| 12e1b779-peak+surge-b14 | peak+surge | 7 | 0.94 | 23.69 | 23.69 |
| 12e1b779-trough-b24 | trough | 4 | 0.51 | 6.20 | 6.25 |
| 15be115d-surge-b13 | surge | 7 | 0.90 | 20.82 | 20.82 |
| 15be115d-trough-b0 | trough | 2 | 1.42 | 35.27 | 35.27 |
| 166ffe19-peak-b18 | peak | 2 | 0.38 | 0.38 | 2.55 |
| 166ffe19-surge-b7 | surge | 1 | 0.38 | 0.38 | 2.55 |
| 166ffe19-trough-b27 | trough | 4 | 0.38 | 0.38 | 2.55 |
| 25d10428-peak-b17 | peak | 3 | 0.52 | 4.67 | 5.40 |
| 25d10428-surge-b5 | surge | 1 | 0.80 | 0.85 | 11.09 |
| 25d10428-trough-b27 | trough | 4 | 0.78 | 8.33 | 10.89 |
| 300ba195-peak+surge-b13 | peak+surge | 4 | 0.49 | 2.99 | 6.05 |
| 300ba195-trough-b22 | trough | 3 | 0.78 | 4.12 | 10.83 |
| 35fecaed-peak-b4 | peak | 7 | 0.61 | 5.29 | 7.37 |
| 35fecaed-surge-b13 | surge | 6 | 0.67 | 4.11 | 9.22 |
| 35fecaed-trough-b26 | trough | 1 | 0.77 | 0.77 | 10.70 |
| 47675276-peak-b18 | peak | 9 | 0.85 | 12.75 | 12.99 |
| 47675276-surge-b7 | surge | 5 | 1.18 | 18.98 | 18.97 |
| 47675276-trough-b21 | trough | 5 | 1.14 | 18.98 | 18.97 |
| 5161c265-surge-b4 | surge | 4 | 0.40 | 2.98 | 4.11 |
| 6dd59611-peak-b18 | peak | 4 | 0.22 | 0.22 | 1.41 |
| 6dd59611-surge-b25 | surge | 4 | 0.51 | 5.66 | 6.25 |
| 6dd59611-trough-b11 | trough | 5 | 0.83 | 16.40 | 18.46 |
| a829129a-peak-b15 | peak | 2 | 0.80 | 0.82 | 11.09 |
| a829129a-surge-b16 | surge | 1 | 0.38 | 0.38 | 2.55 |
| a829129a-trough-b5 | trough | 5 | 0.70 | 6.73 | 9.22 |
| aa293f9a-peak-b1 | peak | 4 | 0.38 | 0.38 | 2.55 |
| aa293f9a-surge-b9 | surge | 2 | 0.22 | 0.22 | 1.41 |
| aa293f9a-trough-b27 | trough | 9 | 0.57 | 1.68 | 7.00 |
