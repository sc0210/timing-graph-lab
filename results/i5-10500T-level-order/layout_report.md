# Timing Graph Lab — results summary

- rows: 8856; commits: 8e0030867599
- CPU: Intel(R) Core(TM) i5-10500T CPU @ 2.30GHz; build: Release
- seeds: 20261017, 20261018, 20261019; times are medians over repetitions (µs), then median over seeds; `spread` = (max-min)/median of per-seed medians

## Gate D — correctness

All rows passed verification against the reference engine.

Results not bit-identical to the reference (but within tolerance): none

## Experiment A — Adjacency List vs CSR

_(no data)_

CSR break-even: number of full arrival+required passes after which CSR's (build) cost is repaid:

_(no data)_

## Experiment B — topology (CSR, serial pull)

| topology | nodes | edges | sources | sinks | max fo | max fi | depth | median level width | arrival µs | edges/s | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 2,548.2 | 1.554e+08 | 5.5% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 72,205.8 | 5.484e+07 | 3.6% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 3,372.6 | 1.186e+08 | 3.6% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 83,041.2 | 4.817e+07 | 1.3% |
| reconvergent | 100000 | 396000 | 1000 | 3037 | 16 | 4 | 100 | 1000 | 2,651.4 | 1.494e+08 | 6.4% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 73,356.4 | 5.398e+07 | 1.3% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

| topology | nodes | depth | median width | engine | threads | AT+RT µs | speedup | efficiency | end-to-end µs | e2e speedup | µs/level |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | 100 | 1000 | spin | 1 | 5,598.4 | 1.00 | 100% | 9,678.5 | 0.58 | 55.98 |
| layered | 100000 | 100 | 1000 | spin | 4 | 2,025.1 | 2.76 | 69% | 6,187.7 | 0.90 | 20.25 |
| layered | 100000 | 100 | 1000 | spin | 6 | 2,011.2 | 2.77 | 46% | 6,227.5 | 0.90 | 20.11 |
| layered | 100000 | 100 | 1000 | spin_merged | 1 | 5,787.3 | 0.96 | 96% | 9,867.1 | 0.57 | 57.87 |
| layered | 100000 | 100 | 1000 | spin_merged | 4 | 1,948.3 | 2.86 | 72% | 6,107.3 | 0.91 | 19.48 |
| layered | 100000 | 100 | 1000 | spin_merged | 6 | 1,988.8 | 2.81 | 47% | 6,203.1 | 0.90 | 19.89 |
| layered | 1000000 | 100 | 10000 | spin | 1 | 153,109.4 | 0.99 | 99% | 246,019.4 | 0.62 | 1531.09 |
| layered | 1000000 | 100 | 10000 | spin | 4 | 48,784.8 | 3.11 | 78% | 141,784.3 | 1.07 | 487.85 |
| layered | 1000000 | 100 | 10000 | spin | 6 | 43,812.5 | 3.46 | 58% | 136,874.3 | 1.11 | 438.12 |
| layered | 1000000 | 100 | 10000 | spin_merged | 1 | 153,268.4 | 0.99 | 99% | 246,177.3 | 0.62 | 1532.68 |
| layered | 1000000 | 100 | 10000 | spin_merged | 4 | 48,918.6 | 3.10 | 78% | 141,917.6 | 1.07 | 489.19 |
| layered | 1000000 | 100 | 10000 | spin_merged | 6 | 43,624.6 | 3.48 | 58% | 136,689.5 | 1.11 | 436.25 |
| random | 100000 | 82 | 335 | spin | 1 | 6,620.7 | 0.99 | 99% | 11,192.0 | 0.59 | 80.74 |
| random | 100000 | 82 | 335 | spin | 4 | 2,442.8 | 2.68 | 67% | 7,099.7 | 0.92 | 29.79 |
| random | 100000 | 82 | 335 | spin | 6 | 1,964.9 | 3.34 | 56% | 6,674.4 | 0.98 | 23.96 |
| random | 100000 | 82 | 335 | spin_merged | 1 | 6,764.0 | 0.97 | 97% | 11,335.2 | 0.58 | 82.49 |
| random | 100000 | 82 | 335 | spin_merged | 4 | 2,430.9 | 2.70 | 67% | 7,082.5 | 0.93 | 29.64 |
| random | 100000 | 82 | 335 | spin_merged | 6 | 1,970.6 | 3.33 | 55% | 6,677.3 | 0.98 | 24.03 |
| random | 1000000 | 106 | 1446 | spin | 1 | 170,801.3 | 0.98 | 98% | 262,164.3 | 0.64 | 1611.33 |
| random | 1000000 | 106 | 1446 | spin | 4 | 55,362.9 | 3.03 | 76% | 146,817.2 | 1.14 | 522.29 |
| random | 1000000 | 106 | 1446 | spin | 6 | 49,106.2 | 3.41 | 57% | 140,628.1 | 1.19 | 463.27 |
| random | 1000000 | 106 | 1446 | spin_merged | 1 | 171,278.7 | 0.98 | 98% | 262,641.2 | 0.64 | 1615.84 |
| random | 1000000 | 106 | 1446 | spin_merged | 4 | 55,023.7 | 3.05 | 76% | 146,477.4 | 1.14 | 519.09 |
| random | 1000000 | 106 | 1446 | spin_merged | 6 | 48,412.9 | 3.46 | 58% | 139,932.8 | 1.20 | 456.73 |
| reconvergent | 100000 | 100 | 1000 | spin | 1 | 5,698.0 | 0.99 | 99% | 9,963.4 | 0.57 | 56.98 |
| reconvergent | 100000 | 100 | 1000 | spin | 4 | 1,996.7 | 2.84 | 71% | 6,344.9 | 0.89 | 19.97 |
| reconvergent | 100000 | 100 | 1000 | spin | 6 | 2,023.6 | 2.80 | 47% | 6,423.7 | 0.88 | 20.24 |
| reconvergent | 100000 | 100 | 1000 | spin_merged | 1 | 5,965.3 | 0.95 | 95% | 10,230.5 | 0.55 | 59.65 |
| reconvergent | 100000 | 100 | 1000 | spin_merged | 4 | 1,978.5 | 2.86 | 72% | 6,320.0 | 0.90 | 19.79 |
| reconvergent | 100000 | 100 | 1000 | spin_merged | 6 | 2,006.9 | 2.82 | 47% | 6,404.3 | 0.89 | 20.07 |
| reconvergent | 1000000 | 100 | 10000 | spin | 1 | 155,201.8 | 0.99 | 99% | 248,680.1 | 0.62 | 1552.02 |
| reconvergent | 1000000 | 100 | 10000 | spin | 4 | 49,361.4 | 3.11 | 78% | 142,931.0 | 1.08 | 493.61 |
| reconvergent | 1000000 | 100 | 10000 | spin | 6 | 43,914.3 | 3.50 | 58% | 137,544.1 | 1.12 | 439.14 |
| reconvergent | 1000000 | 100 | 10000 | spin_merged | 1 | 156,336.3 | 0.98 | 98% | 249,813.4 | 0.62 | 1563.36 |
| reconvergent | 1000000 | 100 | 10000 | spin_merged | 4 | 49,567.0 | 3.10 | 78% | 143,133.3 | 1.07 | 495.67 |
| reconvergent | 1000000 | 100 | 10000 | spin_merged | 6 | 42,962.3 | 3.58 | 60% | 136,588.9 | 1.13 | 429.62 |

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Experiment F — node order (CSR vs csr_level)

csr_level = the same graph with nodes renumbered in level order. relabel = CSR build + Kahn sort + renumbering, paid once per graph; break-even = full AT+RT passes after which it is repaid.

| topology | nodes | engine | threads | AT+RT csr µs | AT+RT csr_level µs | csr/csr_level | relabel µs | break-even |
|---|---|---|---|---|---|---|---|---|
| layered | 100000 | serial | 1 | 5,580.9 | 2,492.4 | 2.24 | 34,832.6 | 11.3 |
| layered | 100000 | spin | 1 | 5,598.4 | 2,450.9 | 2.28 | 34,832.6 | 11.1 |
| layered | 100000 | spin | 4 | 2,025.1 | 1,397.9 | 1.45 | 34,832.6 | 55.5 |
| layered | 100000 | spin | 6 | 2,011.2 | 1,392.4 | 1.44 | 34,832.6 | 56.3 |
| layered | 100000 | spin_merged | 1 | 5,787.3 | 2,442.8 | 2.37 | 34,832.6 | 10.4 |
| layered | 100000 | spin_merged | 4 | 1,948.3 | 1,380.0 | 1.41 | 34,832.6 | 61.3 |
| layered | 100000 | spin_merged | 6 | 1,988.8 | 1,399.3 | 1.42 | 34,832.6 | 59.1 |
| layered | 1000000 | serial | 1 | 151,805.2 | 26,799.4 | 5.66 | 1,286,913.5 | 10.3 |
| layered | 1000000 | spin | 1 | 153,109.4 | 26,262.8 | 5.83 | 1,286,913.5 | 10.1 |
| layered | 1000000 | spin | 4 | 48,784.8 | 8,376.9 | 5.82 | 1,286,913.5 | 31.8 |
| layered | 1000000 | spin | 6 | 43,812.5 | 6,792.3 | 6.45 | 1,286,913.5 | 34.8 |
| layered | 1000000 | spin_merged | 1 | 153,268.4 | 26,256.3 | 5.84 | 1,286,913.5 | 10.1 |
| layered | 1000000 | spin_merged | 4 | 48,918.6 | 8,353.1 | 5.86 | 1,286,913.5 | 31.7 |
| layered | 1000000 | spin_merged | 6 | 43,624.6 | 6,946.7 | 6.28 | 1,286,913.5 | 35.1 |
| random | 100000 | serial | 1 | 6,558.7 | 4,089.2 | 1.60 | 35,898.9 | 14.5 |
| random | 100000 | spin | 1 | 6,620.7 | 3,724.6 | 1.78 | 35,898.9 | 12.4 |
| random | 100000 | spin | 4 | 2,442.8 | 1,365.5 | 1.79 | 35,898.9 | 33.3 |
| random | 100000 | spin | 6 | 1,964.9 | 1,081.0 | 1.82 | 35,898.9 | 40.6 |
| random | 100000 | spin_merged | 1 | 6,764.0 | 3,715.3 | 1.82 | 35,898.9 | 11.8 |
| random | 100000 | spin_merged | 4 | 2,430.9 | 1,339.0 | 1.82 | 35,898.9 | 32.9 |
| random | 100000 | spin_merged | 6 | 1,970.6 | 1,061.9 | 1.86 | 35,898.9 | 39.5 |
| random | 1000000 | serial | 1 | 167,597.3 | 46,521.9 | 3.60 | 1,260,991.1 | 10.4 |
| random | 1000000 | spin | 1 | 170,801.3 | 41,254.9 | 4.14 | 1,260,991.1 | 9.7 |
| random | 1000000 | spin | 4 | 55,362.9 | 13,908.6 | 3.98 | 1,260,991.1 | 30.4 |
| random | 1000000 | spin | 6 | 49,106.2 | 10,555.7 | 4.65 | 1,260,991.1 | 32.7 |
| random | 1000000 | spin_merged | 1 | 171,278.7 | 41,993.8 | 4.08 | 1,260,991.1 | 9.8 |
| random | 1000000 | spin_merged | 4 | 55,023.7 | 13,818.8 | 3.98 | 1,260,991.1 | 30.6 |
| random | 1000000 | spin_merged | 6 | 48,412.9 | 10,216.0 | 4.74 | 1,260,991.1 | 33.0 |
| reconvergent | 100000 | serial | 1 | 5,668.1 | 2,517.7 | 2.25 | 35,686.2 | 11.3 |
| reconvergent | 100000 | spin | 1 | 5,698.0 | 2,499.8 | 2.28 | 35,686.2 | 11.2 |
| reconvergent | 100000 | spin | 4 | 1,996.7 | 1,055.4 | 1.89 | 35,686.2 | 37.9 |
| reconvergent | 100000 | spin | 6 | 2,023.6 | 1,038.7 | 1.95 | 35,686.2 | 36.2 |
| reconvergent | 100000 | spin_merged | 1 | 5,965.3 | 2,483.6 | 2.40 | 35,686.2 | 10.2 |
| reconvergent | 100000 | spin_merged | 4 | 1,978.5 | 1,035.9 | 1.91 | 35,686.2 | 37.9 |
| reconvergent | 100000 | spin_merged | 6 | 2,006.9 | 1,040.0 | 1.93 | 35,686.2 | 36.9 |
| reconvergent | 1000000 | serial | 1 | 153,746.6 | 30,054.6 | 5.12 | 1,282,566.8 | 10.4 |
| reconvergent | 1000000 | spin | 1 | 155,201.8 | 29,036.3 | 5.35 | 1,282,566.8 | 10.2 |
| reconvergent | 1000000 | spin | 4 | 49,361.4 | 9,813.1 | 5.03 | 1,282,566.8 | 32.4 |
| reconvergent | 1000000 | spin | 6 | 43,914.3 | 8,174.9 | 5.37 | 1,282,566.8 | 35.9 |
| reconvergent | 1000000 | spin_merged | 1 | 156,336.3 | 28,945.1 | 5.40 | 1,282,566.8 | 10.1 |
| reconvergent | 1000000 | spin_merged | 4 | 49,567.0 | 9,881.9 | 5.02 | 1,282,566.8 | 32.3 |
| reconvergent | 1000000 | spin_merged | 6 | 42,962.3 | 7,687.6 | 5.59 | 1,282,566.8 | 36.4 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 52.1 |
| layered | 1000000 | 485.3 |
| random | 100000 | 53.3 |
| random | 1000000 | 481.1 |
| reconvergent | 100000 | 52.1 |
| reconvergent | 1000000 | 485.3 |

63 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/slack/rt_minus_at/t1; layered/100000/csr/arrival/level_parallel_spin/t4; layered/100000/csr/required/level_parallel_spin/t4; layered/100000/csr/arrival/level_parallel_spin/t6; layered/100000/csr/required/level_parallel_spin/t6; layered/100000/csr/arrival/level_parallel_spin_merged/t1; layered/100000/csr/required/level_parallel_spin_merged/t1; layered/100000/csr/arrival/level_parallel_spin_merged/t4; layered/100000/csr/required/level_parallel_spin_merged/t4; layered/100000/csr/arrival/level_parallel_spin_merged/t6; layered/100000/csr/required/level_parallel_spin_merged/t6; layered/100000/csr_level/pool_start/level_parallel_spin_merged/t6; layered/1000000/csr/arrival/level_parallel_spin/t6; layered/1000000/csr/required/level_parallel_spin/t6; layered/1000000/csr/pool_start/level_parallel_spin_merged/t6

