# Timing Graph Lab — results summary

- rows: 4158; commits: d71d8ebbe852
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
| chain | 100000 | 99999 | 1 | 1 | 1 | 1 | 100000 | 1 | 1,034.1 | 9.670e+07 | 8.2% |
| layered | 100000 | 399800 | 50 | 1603 | 15 | 4 | 2000 | 50 | 2,474.1 | 1.616e+08 | 8.0% |
| reconvergent | 100000 | 399800 | 50 | 1827 | 15 | 4 | 2000 | 50 | 2,460.7 | 1.625e+08 | 5.5% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

| topology | nodes | depth | median width | engine | threads | AT+RT µs | speedup | efficiency | end-to-end µs | e2e speedup | µs/level |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chain | 100000 | 100000 | 1 | spin | 1 | 7,290.9 | 0.28 | 28% | 9,382.1 | 0.22 | 0.07 |
| chain | 100000 | 100000 | 1 | spin | 2 | 33,379.1 | 0.06 | 3% | 35,511.9 | 0.06 | 0.33 |
| chain | 100000 | 100000 | 1 | spin | 4 | 69,299.5 | 0.03 | 1% | 71,461.0 | 0.03 | 0.69 |
| chain | 100000 | 100000 | 1 | spin | 6 | 98,834.2 | 0.02 | 0% | 101,049.3 | 0.02 | 0.99 |
| chain | 100000 | 100000 | 1 | spin_merged | 1 | 5,110.9 | 0.40 | 40% | 7,202.0 | 0.28 | 0.05 |
| chain | 100000 | 100000 | 1 | spin_merged | 2 | 4,852.6 | 0.42 | 21% | 6,983.2 | 0.29 | 0.05 |
| chain | 100000 | 100000 | 1 | spin_merged | 4 | 4,933.7 | 0.41 | 10% | 7,093.6 | 0.29 | 0.05 |
| chain | 100000 | 100000 | 1 | spin_merged | 6 | 4,826.8 | 0.42 | 7% | 7,033.2 | 0.29 | 0.05 |
| layered | 100000 | 2000 | 50 | block | 1 | 5,929.8 | 0.88 | 88% | 9,783.0 | 0.54 | 2.96 |
| layered | 100000 | 2000 | 50 | block | 2 | 8,175.5 | 0.64 | 32% | 12,073.3 | 0.43 | 4.09 |
| layered | 100000 | 2000 | 50 | block | 4 | 9,116.7 | 0.58 | 14% | 13,042.0 | 0.40 | 4.56 |
| layered | 100000 | 2000 | 50 | block | 6 | 11,295.5 | 0.46 | 8% | 15,285.7 | 0.34 | 5.65 |
| layered | 100000 | 2000 | 50 | block_merged | 1 | 5,798.2 | 0.90 | 90% | 9,651.3 | 0.54 | 2.90 |
| layered | 100000 | 2000 | 50 | block_merged | 2 | 5,943.5 | 0.88 | 44% | 9,839.5 | 0.53 | 2.97 |
| layered | 100000 | 2000 | 50 | block_merged | 4 | 5,891.5 | 0.89 | 22% | 9,815.5 | 0.53 | 2.95 |
| layered | 100000 | 2000 | 50 | block_merged | 6 | 6,033.9 | 0.87 | 14% | 10,017.6 | 0.52 | 3.02 |
| layered | 100000 | 2000 | 50 | spin | 1 | 5,632.5 | 0.93 | 93% | 9,486.0 | 0.55 | 2.82 |
| layered | 100000 | 2000 | 50 | spin | 2 | 6,040.7 | 0.87 | 43% | 9,939.5 | 0.53 | 3.02 |
| layered | 100000 | 2000 | 50 | spin | 4 | 6,386.8 | 0.82 | 21% | 10,311.8 | 0.51 | 3.19 |
| layered | 100000 | 2000 | 50 | spin | 6 | 6,666.5 | 0.79 | 13% | 10,655.5 | 0.49 | 3.33 |
| layered | 100000 | 2000 | 50 | spin_merged | 1 | 5,842.8 | 0.90 | 90% | 9,696.1 | 0.54 | 2.92 |
| layered | 100000 | 2000 | 50 | spin_merged | 2 | 5,770.9 | 0.91 | 45% | 9,669.4 | 0.54 | 2.89 |
| layered | 100000 | 2000 | 50 | spin_merged | 4 | 5,829.2 | 0.90 | 22% | 9,757.7 | 0.54 | 2.91 |
| layered | 100000 | 2000 | 50 | spin_merged | 6 | 5,954.7 | 0.88 | 15% | 9,941.1 | 0.53 | 2.98 |
| reconvergent | 100000 | 2000 | 50 | block | 1 | 5,884.7 | 0.89 | 89% | 9,822.4 | 0.54 | 2.94 |
| reconvergent | 100000 | 2000 | 50 | block | 2 | 8,303.9 | 0.63 | 32% | 12,288.7 | 0.43 | 4.15 |
| reconvergent | 100000 | 2000 | 50 | block | 4 | 9,151.2 | 0.57 | 14% | 13,163.8 | 0.40 | 4.58 |
| reconvergent | 100000 | 2000 | 50 | block | 6 | 11,257.5 | 0.47 | 8% | 15,331.5 | 0.34 | 5.63 |
| reconvergent | 100000 | 2000 | 50 | block_merged | 1 | 5,850.9 | 0.90 | 90% | 9,788.6 | 0.54 | 2.93 |
| reconvergent | 100000 | 2000 | 50 | block_merged | 2 | 5,989.1 | 0.88 | 44% | 9,970.9 | 0.53 | 2.99 |
| reconvergent | 100000 | 2000 | 50 | block_merged | 4 | 6,017.5 | 0.87 | 22% | 10,027.5 | 0.52 | 3.01 |
| reconvergent | 100000 | 2000 | 50 | block_merged | 6 | 6,012.9 | 0.87 | 15% | 10,082.4 | 0.52 | 3.01 |
| reconvergent | 100000 | 2000 | 50 | spin | 1 | 5,639.2 | 0.93 | 93% | 9,577.1 | 0.55 | 2.82 |
| reconvergent | 100000 | 2000 | 50 | spin | 2 | 6,167.0 | 0.85 | 43% | 10,152.1 | 0.52 | 3.08 |
| reconvergent | 100000 | 2000 | 50 | spin | 4 | 6,242.7 | 0.84 | 21% | 10,254.6 | 0.51 | 3.12 |
| reconvergent | 100000 | 2000 | 50 | spin | 6 | 6,628.7 | 0.79 | 13% | 10,704.3 | 0.49 | 3.31 |
| reconvergent | 100000 | 2000 | 50 | spin_merged | 1 | 5,876.2 | 0.89 | 89% | 9,813.9 | 0.54 | 2.94 |
| reconvergent | 100000 | 2000 | 50 | spin_merged | 2 | 5,859.9 | 0.90 | 45% | 9,840.8 | 0.53 | 2.93 |
| reconvergent | 100000 | 2000 | 50 | spin_merged | 4 | 5,872.6 | 0.90 | 22% | 9,885.7 | 0.53 | 2.94 |
| reconvergent | 100000 | 2000 | 50 | spin_merged | 6 | 5,942.9 | 0.88 | 15% | 10,015.5 | 0.52 | 2.97 |

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| chain | 100000 | 19.9 |
| layered | 100000 | 36.4 |
| reconvergent | 100000 | 36.4 |

25 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/arrival/level_parallel_spin/t6; layered/100000/csr/required/level_parallel_spin/t6; layered/100000/csr/arrival/level_parallel_block/t6; layered/100000/csr/required/level_parallel_block/t6; layered/100000/csr/arrival/level_parallel_spin_merged/t4; layered/100000/csr/pool_start/level_parallel_spin_merged/t6; layered/100000/csr/arrival/level_parallel_spin_merged/t6; layered/100000/csr/required/level_parallel_spin_merged/t6; layered/100000/csr/pool_start/level_parallel_block_merged/t6; reconvergent/100000/csr/slack/rt_minus_at/t1; reconvergent/100000/csr/pool_start/level_parallel_spin/t6; reconvergent/100000/csr/arrival/level_parallel_spin/t6; reconvergent/100000/csr/required/level_parallel_spin/t6; reconvergent/100000/csr/arrival/level_parallel_block/t4; reconvergent/100000/csr/required/level_parallel_block/t4

