# Timing Graph Lab — results summary

- rows: 5616; commits: d71d8ebbe852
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
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 1,233.4 | 3.211e+08 | 5.5% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 23,156.1 | 1.710e+08 | 1.1% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 3,148.2 | 1.271e+08 | 3.6% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 70,390.5 | 5.683e+07 | 1.2% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 1,309.3 | 3.024e+08 | 3.8% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 24,406.0 | 1.623e+08 | 1.1% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

| topology | nodes | depth | median width | engine | threads | AT+RT µs | speedup | efficiency | end-to-end µs | e2e speedup | µs/level |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | 100 | 1000 | spin | 1 | 3,388.5 | 0.99 | 99% | 5,410.9 | 0.62 | 33.88 |
| layered | 100000 | 100 | 1000 | spin | 4 | 1,796.8 | 1.87 | 47% | 3,897.4 | 0.86 | 17.97 |
| layered | 100000 | 100 | 1000 | spin | 6 | 1,773.9 | 1.90 | 32% | 3,926.3 | 0.86 | 17.74 |
| layered | 1000000 | 100 | 10000 | spin | 1 | 52,562.1 | 1.00 | 100% | 83,443.6 | 0.63 | 525.62 |
| layered | 1000000 | 100 | 10000 | spin | 4 | 16,304.4 | 3.22 | 81% | 47,273.9 | 1.11 | 163.04 |
| layered | 1000000 | 100 | 10000 | spin | 6 | 13,478.8 | 3.90 | 65% | 44,514.0 | 1.18 | 134.79 |
| random | 100000 | 82 | 335 | spin | 1 | 6,318.7 | 0.97 | 97% | 10,615.6 | 0.58 | 77.06 |
| random | 100000 | 82 | 335 | spin | 4 | 2,331.5 | 2.63 | 66% | 6,713.3 | 0.91 | 28.43 |
| random | 100000 | 82 | 335 | spin | 6 | 2,038.0 | 3.01 | 50% | 6,481.8 | 0.94 | 24.85 |
| random | 1000000 | 106 | 1446 | spin | 1 | 143,169.1 | 0.98 | 98% | 218,601.8 | 0.64 | 1350.65 |
| random | 1000000 | 106 | 1446 | spin | 4 | 45,121.2 | 3.12 | 78% | 120,646.4 | 1.17 | 425.67 |
| random | 1000000 | 106 | 1446 | spin | 6 | 37,949.1 | 3.71 | 62% | 113,535.9 | 1.24 | 358.01 |
| reconvergent | 100000 | 100 | 1000 | spin | 1 | 3,518.2 | 0.98 | 98% | 5,617.2 | 0.62 | 35.18 |
| reconvergent | 100000 | 100 | 1000 | spin | 4 | 1,501.0 | 2.31 | 58% | 3,677.5 | 0.94 | 15.01 |
| reconvergent | 100000 | 100 | 1000 | spin | 6 | 1,514.9 | 2.29 | 38% | 3,746.9 | 0.92 | 15.15 |
| reconvergent | 1000000 | 100 | 10000 | spin | 1 | 54,765.7 | 1.00 | 100% | 91,311.4 | 0.60 | 547.66 |
| reconvergent | 1000000 | 100 | 10000 | spin | 4 | 17,564.7 | 3.12 | 78% | 54,198.9 | 1.01 | 175.65 |
| reconvergent | 1000000 | 100 | 10000 | spin | 6 | 14,100.7 | 3.89 | 65% | 50,800.7 | 1.08 | 141.01 |

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Experiment F — node order (CSR vs csr_level)

csr_level = the same graph with nodes renumbered in level order. relabel = CSR build + Kahn sort + renumbering, paid once per graph; break-even = full AT+RT passes after which it is repaid.

| topology | nodes | engine | threads | AT+RT csr µs | AT+RT csr_level µs | csr/csr_level | relabel µs | break-even |
|---|---|---|---|---|---|---|---|---|
| layered | 100000 | serial | 1 | 3,363.9 | 2,493.3 | 1.35 | 11,927.8 | 13.7 |
| layered | 100000 | spin | 1 | 3,388.5 | 2,444.4 | 1.39 | 11,927.8 | 12.6 |
| layered | 100000 | spin | 4 | 1,796.8 | 1,392.7 | 1.29 | 11,927.8 | 29.5 |
| layered | 100000 | spin | 6 | 1,773.9 | 1,393.3 | 1.27 | 11,927.8 | 31.3 |
| layered | 1000000 | serial | 1 | 52,518.1 | 26,859.3 | 1.96 | 179,418.7 | 7.0 |
| layered | 1000000 | spin | 1 | 52,562.1 | 26,247.0 | 2.00 | 179,418.7 | 6.8 |
| layered | 1000000 | spin | 4 | 16,304.4 | 8,359.5 | 1.95 | 179,418.7 | 22.6 |
| layered | 1000000 | spin | 6 | 13,478.8 | 6,826.2 | 1.97 | 179,418.7 | 27.0 |
| random | 100000 | serial | 1 | 6,124.3 | 4,077.6 | 1.50 | 34,345.8 | 16.8 |
| random | 100000 | spin | 1 | 6,318.7 | 3,719.3 | 1.70 | 34,345.8 | 13.2 |
| random | 100000 | spin | 4 | 2,331.5 | 1,374.1 | 1.70 | 34,345.8 | 35.9 |
| random | 100000 | spin | 6 | 2,038.0 | 1,101.7 | 1.85 | 34,345.8 | 36.7 |
| random | 1000000 | serial | 1 | 140,942.2 | 46,338.0 | 3.04 | 1,149,106.4 | 12.1 |
| random | 1000000 | spin | 1 | 143,169.1 | 41,224.6 | 3.47 | 1,149,106.4 | 11.3 |
| random | 1000000 | spin | 4 | 45,121.2 | 13,462.9 | 3.35 | 1,149,106.4 | 36.3 |
| random | 1000000 | spin | 6 | 37,949.1 | 10,335.4 | 3.67 | 1,149,106.4 | 41.6 |
| reconvergent | 100000 | serial | 1 | 3,465.0 | 2,522.4 | 1.37 | 13,484.1 | 14.3 |
| reconvergent | 100000 | spin | 1 | 3,518.2 | 2,483.9 | 1.42 | 13,484.1 | 13.0 |
| reconvergent | 100000 | spin | 4 | 1,501.0 | 1,055.9 | 1.42 | 13,484.1 | 30.3 |
| reconvergent | 100000 | spin | 6 | 1,514.9 | 1,031.8 | 1.47 | 13,484.1 | 27.9 |
| reconvergent | 1000000 | serial | 1 | 54,804.9 | 29,809.4 | 1.84 | 197,761.9 | 7.9 |
| reconvergent | 1000000 | spin | 1 | 54,765.7 | 28,755.5 | 1.90 | 197,761.9 | 7.6 |
| reconvergent | 1000000 | spin | 4 | 17,564.7 | 9,886.9 | 1.78 | 197,761.9 | 25.8 |
| reconvergent | 1000000 | spin | 6 | 14,100.7 | 7,757.6 | 1.82 | 197,761.9 | 31.2 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 52.4 |
| layered | 1000000 | 485.4 |
| random | 100000 | 53.4 |
| random | 1000000 | 481.1 |
| reconvergent | 100000 | 52.4 |
| reconvergent | 1000000 | 485.3 |

26 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/pool_start/level_parallel_spin/t6; layered/100000/csr_level/arrival/pull/t1; layered/100000/csr_level/arrival/push/t1; layered/1000000/csr/build/counting_sort/t1; layered/1000000/csr/arrival/level_parallel_spin/t6; layered/1000000/csr/required/level_parallel_spin/t6; reconvergent/100000/csr_level/required/level_parallel_spin/t4; reconvergent/1000000/csr/build/counting_sort/t1; reconvergent/1000000/csr/arrival/level_parallel_spin/t4; reconvergent/1000000/csr/required/level_parallel_spin/t4; reconvergent/1000000/csr/arrival/level_parallel_spin/t6; reconvergent/1000000/csr/required/level_parallel_spin/t6; reconvergent/1000000/csr_level/pool_start/level_parallel_spin/t6; random/100000/csr/slack/rt_minus_at/t1; random/100000/csr/arrival/level_parallel_spin/t4

