# Timing Graph Lab — results summary

- rows: 6156; commits: 90308c374cbf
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
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 2,537.6 | 1.561e+08 | 5.5% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 72,501.0 | 5.462e+07 | 1.2% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 3,230.7 | 1.238e+08 | 8.7% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 82,473.1 | 4.850e+07 | 1.1% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 2,690.6 | 1.472e+08 | 8.6% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 73,896.6 | 5.359e+07 | 1.1% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds, tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

| topology | nodes | depth | median width | engine | threads | AT+RT µs | speedup | efficiency | end-to-end µs | e2e speedup | µs/level |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | 100 | 1000 | tbb_dag | 1 | 51,815.4 | 0.11 | 11% | 52,207.2 | 0.11 | 518.15 |
| layered | 100000 | 100 | 1000 | tbb_dag | 6 | 11,500.8 | 0.48 | 8% | 11,915.1 | 0.46 | 115.01 |
| layered | 100000 | 100 | 1000 | tbb_dag | 12 | 7,840.9 | 0.70 | 6% | 8,270.7 | 0.66 | 78.41 |
| layered | 100000 | 100 | 1000 | block | 1 | 5,699.2 | 0.96 | 96% | 9,762.6 | 0.56 | 56.99 |
| layered | 100000 | 100 | 1000 | block | 6 | 3,228.8 | 1.70 | 28% | 7,445.6 | 0.74 | 32.29 |
| layered | 100000 | 100 | 1000 | block | 12 | 5,382.9 | 1.02 | 8% | 9,754.9 | 0.56 | 53.83 |
| layered | 100000 | 100 | 1000 | tbb | 1 | 6,208.0 | 0.88 | 88% | 10,289.8 | 0.53 | 62.08 |
| layered | 100000 | 100 | 1000 | tbb | 6 | 3,604.9 | 1.52 | 25% | 7,703.0 | 0.71 | 36.05 |
| layered | 100000 | 100 | 1000 | tbb | 12 | 3,695.7 | 1.48 | 12% | 7,809.7 | 0.70 | 36.96 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 1 | 870,281.2 | 0.17 | 17% | 874,420.5 | 0.17 | 8702.81 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 6 | 169,192.6 | 0.90 | 15% | 173,354.5 | 0.88 | 1691.93 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 12 | 115,526.5 | 1.32 | 11% | 119,705.0 | 1.27 | 1155.26 |
| layered | 1000000 | 100 | 10000 | block | 1 | 153,962.6 | 0.99 | 99% | 246,387.2 | 0.62 | 1539.63 |
| layered | 1000000 | 100 | 10000 | block | 6 | 56,061.7 | 2.72 | 45% | 148,646.8 | 1.02 | 560.62 |
| layered | 1000000 | 100 | 10000 | block | 12 | 47,954.7 | 3.18 | 26% | 140,695.4 | 1.08 | 479.55 |
| layered | 1000000 | 100 | 10000 | tbb | 1 | 157,361.8 | 0.97 | 97% | 249,804.7 | 0.61 | 1573.62 |
| layered | 1000000 | 100 | 10000 | tbb | 6 | 48,691.3 | 3.13 | 52% | 141,154.3 | 1.08 | 486.91 |
| layered | 1000000 | 100 | 10000 | tbb | 12 | 45,141.0 | 3.37 | 28% | 137,621.0 | 1.11 | 451.41 |
| random | 100000 | 82 | 335 | tbb_dag | 1 | 49,320.5 | 0.13 | 13% | 49,978.7 | 0.13 | 601.47 |
| random | 100000 | 82 | 335 | tbb_dag | 6 | 11,429.0 | 0.55 | 9% | 12,109.2 | 0.52 | 139.38 |
| random | 100000 | 82 | 335 | tbb_dag | 12 | 6,922.4 | 0.91 | 8% | 7,622.2 | 0.83 | 84.42 |
| random | 100000 | 82 | 335 | block | 1 | 6,551.8 | 0.96 | 96% | 11,033.0 | 0.57 | 79.90 |
| random | 100000 | 82 | 335 | block | 6 | 3,293.4 | 1.91 | 32% | 7,922.1 | 0.80 | 40.16 |
| random | 100000 | 82 | 335 | block | 12 | 3,914.7 | 1.61 | 13% | 8,696.8 | 0.73 | 47.74 |
| random | 100000 | 82 | 335 | tbb | 1 | 7,051.6 | 0.89 | 89% | 11,551.5 | 0.55 | 85.99 |
| random | 100000 | 82 | 335 | tbb | 6 | 2,978.9 | 2.12 | 35% | 7,495.1 | 0.84 | 36.33 |
| random | 100000 | 82 | 335 | tbb | 12 | 2,769.7 | 2.28 | 19% | 7,298.6 | 0.86 | 33.78 |
| random | 1000000 | 106 | 1446 | tbb_dag | 1 | 869,438.0 | 0.19 | 19% | 876,111.3 | 0.19 | 8202.24 |
| random | 1000000 | 106 | 1446 | tbb_dag | 6 | 172,956.4 | 0.97 | 16% | 179,652.9 | 0.93 | 1631.66 |
| random | 1000000 | 106 | 1446 | tbb_dag | 12 | 118,515.2 | 1.41 | 12% | 125,226.8 | 1.34 | 1118.07 |
| random | 1000000 | 106 | 1446 | block | 1 | 171,994.7 | 0.97 | 97% | 262,794.1 | 0.64 | 1622.59 |
| random | 1000000 | 106 | 1446 | block | 6 | 59,478.8 | 2.82 | 47% | 150,438.1 | 1.11 | 561.12 |
| random | 1000000 | 106 | 1446 | block | 12 | 51,164.1 | 3.28 | 27% | 142,294.1 | 1.18 | 482.68 |
| random | 1000000 | 106 | 1446 | tbb | 1 | 175,526.8 | 0.96 | 96% | 266,344.6 | 0.63 | 1655.91 |
| random | 1000000 | 106 | 1446 | tbb | 6 | 51,688.0 | 3.24 | 54% | 142,526.0 | 1.18 | 487.62 |
| random | 1000000 | 106 | 1446 | tbb | 12 | 46,964.4 | 3.57 | 30% | 137,820.7 | 1.22 | 443.06 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 1 | 50,781.0 | 0.11 | 11% | 51,175.7 | 0.11 | 507.81 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 6 | 11,338.8 | 0.50 | 8% | 11,755.2 | 0.48 | 113.39 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 12 | 7,142.4 | 0.79 | 7% | 7,576.9 | 0.75 | 71.42 |
| reconvergent | 100000 | 100 | 1000 | block | 1 | 5,828.5 | 0.97 | 97% | 10,012.8 | 0.57 | 58.28 |
| reconvergent | 100000 | 100 | 1000 | block | 6 | 3,300.3 | 1.72 | 29% | 7,634.4 | 0.74 | 33.00 |
| reconvergent | 100000 | 100 | 1000 | block | 12 | 5,568.2 | 1.02 | 8% | 10,053.3 | 0.56 | 55.68 |
| reconvergent | 100000 | 100 | 1000 | tbb | 1 | 6,330.4 | 0.90 | 90% | 10,532.9 | 0.54 | 63.30 |
| reconvergent | 100000 | 100 | 1000 | tbb | 6 | 3,703.9 | 1.53 | 26% | 7,923.4 | 0.72 | 37.04 |
| reconvergent | 100000 | 100 | 1000 | tbb | 12 | 3,795.4 | 1.50 | 12% | 8,030.2 | 0.71 | 37.95 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 1 | 884,609.3 | 0.18 | 18% | 888,830.6 | 0.17 | 8846.09 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 6 | 172,070.1 | 0.90 | 15% | 176,313.1 | 0.88 | 1720.70 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 12 | 117,911.1 | 1.32 | 11% | 122,171.2 | 1.27 | 1179.11 |
| reconvergent | 1000000 | 100 | 10000 | block | 1 | 155,944.3 | 0.99 | 99% | 249,687.4 | 0.62 | 1559.44 |
| reconvergent | 1000000 | 100 | 10000 | block | 6 | 54,472.6 | 2.85 | 47% | 148,374.9 | 1.05 | 544.73 |
| reconvergent | 1000000 | 100 | 10000 | block | 12 | 47,937.2 | 3.23 | 27% | 142,011.3 | 1.09 | 479.37 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 1 | 158,805.3 | 0.98 | 98% | 252,567.5 | 0.61 | 1588.05 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 6 | 48,283.9 | 3.21 | 54% | 142,066.4 | 1.09 | 482.84 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 12 | 45,201.0 | 3.43 | 29% | 139,002.2 | 1.12 | 452.01 |

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 35.2 |
| layered | 1000000 | 310.3 |
| random | 100000 | 38.9 |
| random | 1000000 | 341.0 |
| reconvergent | 100000 | 35.5 |
| reconvergent | 1000000 | 318.2 |

29 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/pool_start/level_parallel_block/t6; layered/100000/csr/arrival/level_parallel_block/t6; layered/100000/csr/required/level_parallel_block/t6; layered/100000/csr/arrival/level_parallel_block/t12; layered/100000/csr/required/level_parallel_block/t12; layered/1000000/csr/arrival/level_parallel_block/t6; layered/1000000/csr/required/level_parallel_block/t6; layered/1000000/csr/pool_start/level_parallel_block/t12; reconvergent/100000/csr/arrival/level_parallel_block/t6; reconvergent/100000/csr/required/level_parallel_block/t6; reconvergent/100000/csr/arrival/level_parallel_block/t12; reconvergent/100000/csr/required/level_parallel_block/t12; reconvergent/100000/csr/arrival/level_parallel_tbb/t12; reconvergent/1000000/csr/pool_start/level_parallel_block/t6; reconvergent/1000000/csr/arrival/level_parallel_block/t6

