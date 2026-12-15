# Timing Graph Lab — results summary

- rows: 7992; commits: 90308c374cbf
- CPU: Intel(R) Core(TM) i5-10500T CPU @ 2.30GHz; build: Release
- seeds: 20261017, 20261018, 20261019; times are medians over repetitions (µs), then median over seeds; `spread` = (max-min)/median of per-seed medians

## Gate D — correctness

All rows passed verification against the reference engine.

Results not bit-identical to the reference (but within tolerance): none

## Experiment A — Adjacency List vs CSR

| topology | nodes | edges | phase | list µs | csr µs | list/csr | seed spread |
|---|---|---|---|---|---|---|---|
| layered | 10000 | 39600 | build/counting_sort | 4,017.2 | 1,044.8 | 3.85 | 62% |
| layered | 10000 | 39600 | topo_sort/kahn | 910.6 | 438.4 | 2.08 | 29% |
| layered | 10000 | 39600 | arrival/pull | 171.2 | 144.8 | 1.18 | 16% |
| layered | 10000 | 39600 | arrival/push | 305.0 | 276.9 | 1.10 | 64% |
| layered | 10000 | 39600 | required/pull | 256.2 | 239.7 | 1.07 | 9% |
| layered | 10000 | 39600 | edge_insert/append|rebuild | 47.26 | 1,578.2 | 0.03 | 44% |
| layered | 10000 | 39600 | structure MiB | 1.8 | 1.1 | 1.72 |  |
| layered | 100000 | 396000 | build/counting_sort | 76,033.2 | 27,239.5 | 2.79 | 4% |
| layered | 100000 | 396000 | topo_sort/kahn | 22,117.2 | 5,726.9 | 3.86 | 4% |
| layered | 100000 | 396000 | arrival/pull | 4,254.7 | 2,174.2 | 1.96 | 14% |
| layered | 100000 | 396000 | arrival/push | 16,298.8 | 4,170.9 | 3.91 | 5% |
| layered | 100000 | 396000 | required/pull | 4,884.7 | 2,988.7 | 1.63 | 4% |
| layered | 100000 | 396000 | edge_insert/append|rebuild | 1,425.7 | 31,971.3 | 0.04 | 5% |
| layered | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.72 |  |
| layered | 500000 | 1980000 | build/counting_sort | 677,715.3 | 413,980.2 | 1.64 | 3% |
| layered | 500000 | 1980000 | topo_sort/kahn | 190,184.6 | 63,805.8 | 2.98 | 5% |
| layered | 500000 | 1980000 | arrival/pull | 33,827.4 | 28,330.0 | 1.19 | 3% |
| layered | 500000 | 1980000 | arrival/push | 127,561.8 | 105,209.5 | 1.21 | 5% |
| layered | 500000 | 1980000 | required/pull | 37,420.6 | 32,033.1 | 1.17 | 5% |
| layered | 500000 | 1980000 | edge_insert/append|rebuild | 9,733.9 | 408,681.9 | 0.02 | 5% |
| layered | 500000 | 1980000 | structure MiB | 91.4 | 52.9 | 1.73 |  |
| layered | 1000000 | 3960000 | build/counting_sort | 1,504,985.8 | 1,071,785.5 | 1.40 | 2% |
| layered | 1000000 | 3960000 | topo_sort/kahn | 446,795.9 | 212,974.3 | 2.10 | 3% |
| layered | 1000000 | 3960000 | arrival/pull | 77,801.5 | 73,699.7 | 1.06 | 3% |
| layered | 1000000 | 3960000 | arrival/push | 286,895.1 | 259,893.9 | 1.10 | 2% |
| layered | 1000000 | 3960000 | required/pull | 86,047.2 | 81,622.2 | 1.05 | 2% |
| layered | 1000000 | 3960000 | edge_insert/append|rebuild | 24,594.0 | 1,117,103.9 | 0.02 | 3% |
| layered | 1000000 | 3960000 | structure MiB | 182.8 | 105.9 | 1.73 |  |
| random | 10000 | 40000 | build/counting_sort | 3,861.8 | 1,037.6 | 3.72 | 1% |
| random | 10000 | 40000 | topo_sort/kahn | 713.5 | 483.7 | 1.48 | 3% |
| random | 10000 | 40000 | arrival/pull | 257.4 | 238.1 | 1.08 | 3% |
| random | 10000 | 40000 | arrival/push | 310.1 | 275.0 | 1.13 | 2% |
| random | 10000 | 40000 | required/pull | 267.1 | 250.6 | 1.07 | 3% |
| random | 10000 | 40000 | edge_insert/append|rebuild | 34.93 | 1,555.0 | 0.02 | 10% |
| random | 10000 | 40000 | structure MiB | 2.0 | 1.1 | 1.90 |  |
| random | 100000 | 400000 | build/counting_sort | 70,297.1 | 26,728.7 | 2.63 | 3% |
| random | 100000 | 400000 | topo_sort/kahn | 11,726.3 | 6,473.9 | 1.81 | 2% |
| random | 100000 | 400000 | arrival/pull | 4,897.8 | 2,945.0 | 1.66 | 4% |
| random | 100000 | 400000 | arrival/push | 13,325.9 | 4,485.3 | 2.97 | 2% |
| random | 100000 | 400000 | required/pull | 4,664.0 | 3,103.9 | 1.50 | 3% |
| random | 100000 | 400000 | edge_insert/append|rebuild | 855.9 | 32,232.4 | 0.03 | 4% |
| random | 100000 | 400000 | structure MiB | 20.3 | 10.7 | 1.90 |  |
| random | 500000 | 2000000 | build/counting_sort | 680,737.3 | 422,084.0 | 1.61 | 2% |
| random | 500000 | 2000000 | topo_sort/kahn | 99,610.6 | 57,610.2 | 1.73 | 2% |
| random | 500000 | 2000000 | arrival/pull | 39,030.7 | 32,808.9 | 1.19 | 2% |
| random | 500000 | 2000000 | arrival/push | 104,988.4 | 86,597.0 | 1.21 | 2% |
| random | 500000 | 2000000 | required/pull | 38,304.0 | 33,679.2 | 1.14 | 2% |
| random | 500000 | 2000000 | edge_insert/append|rebuild | 7,029.2 | 419,525.9 | 0.02 | 4% |
| random | 500000 | 2000000 | structure MiB | 101.5 | 53.4 | 1.90 |  |
| random | 1000000 | 4000000 | build/counting_sort | 1,517,159.8 | 1,036,791.8 | 1.46 | 3% |
| random | 1000000 | 4000000 | topo_sort/kahn | 223,343.7 | 174,661.9 | 1.28 | 3% |
| random | 1000000 | 4000000 | arrival/pull | 88,158.2 | 83,616.9 | 1.05 | 3% |
| random | 1000000 | 4000000 | arrival/push | 251,122.2 | 230,701.6 | 1.09 | 3% |
| random | 1000000 | 4000000 | required/pull | 88,193.3 | 85,294.8 | 1.03 | 3% |
| random | 1000000 | 4000000 | edge_insert/append|rebuild | 15,444.7 | 1,100,389.7 | 0.01 | 4% |
| random | 1000000 | 4000000 | structure MiB | 202.9 | 106.8 | 1.90 |  |
| reconvergent | 10000 | 39600 | build/counting_sort | 3,990.7 | 1,012.3 | 3.94 | 4% |
| reconvergent | 10000 | 39600 | topo_sort/kahn | 954.3 | 497.4 | 1.92 | 1% |
| reconvergent | 10000 | 39600 | arrival/pull | 167.3 | 142.7 | 1.17 | 5% |
| reconvergent | 10000 | 39600 | arrival/push | 295.5 | 266.1 | 1.11 | 3% |
| reconvergent | 10000 | 39600 | required/pull | 257.5 | 240.8 | 1.07 | 3% |
| reconvergent | 10000 | 39600 | edge_insert/append|rebuild | 47.86 | 1,427.9 | 0.03 | 3% |
| reconvergent | 10000 | 39600 | structure MiB | 1.8 | 1.1 | 1.73 |  |
| reconvergent | 100000 | 396000 | build/counting_sort | 76,651.4 | 26,833.7 | 2.86 | 8% |
| reconvergent | 100000 | 396000 | topo_sort/kahn | 21,681.5 | 6,709.1 | 3.23 | 3% |
| reconvergent | 100000 | 396000 | arrival/pull | 4,556.7 | 2,180.4 | 2.09 | 16% |
| reconvergent | 100000 | 396000 | arrival/push | 17,260.7 | 4,180.7 | 4.13 | 3% |
| reconvergent | 100000 | 396000 | required/pull | 5,127.9 | 3,162.0 | 1.62 | 11% |
| reconvergent | 100000 | 396000 | edge_insert/append|rebuild | 1,391.4 | 31,886.5 | 0.04 | 7% |
| reconvergent | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.73 |  |
| reconvergent | 500000 | 1980000 | build/counting_sort | 661,535.5 | 388,528.6 | 1.70 | 10% |
| reconvergent | 500000 | 1980000 | topo_sort/kahn | 185,154.8 | 64,227.8 | 2.88 | 15% |
| reconvergent | 500000 | 1980000 | arrival/pull | 34,034.8 | 28,621.7 | 1.19 | 7% |
| reconvergent | 500000 | 1980000 | arrival/push | 126,668.8 | 102,142.0 | 1.24 | 9% |
| reconvergent | 500000 | 1980000 | required/pull | 37,230.5 | 31,975.7 | 1.16 | 7% |
| reconvergent | 500000 | 1980000 | edge_insert/append|rebuild | 9,693.3 | 409,688.8 | 0.02 | 4% |
| reconvergent | 500000 | 1980000 | structure MiB | 91.4 | 52.9 | 1.73 |  |
| reconvergent | 1000000 | 3960000 | build/counting_sort | 1,468,697.4 | 1,032,642.2 | 1.42 | 6% |
| reconvergent | 1000000 | 3960000 | topo_sort/kahn | 428,293.3 | 199,663.8 | 2.15 | 2% |
| reconvergent | 1000000 | 3960000 | arrival/pull | 76,568.6 | 72,804.3 | 1.05 | 3% |
| reconvergent | 1000000 | 3960000 | arrival/push | 280,447.0 | 258,781.6 | 1.08 | 1% |
| reconvergent | 1000000 | 3960000 | required/pull | 84,692.6 | 80,295.0 | 1.05 | 2% |
| reconvergent | 1000000 | 3960000 | edge_insert/append|rebuild | 23,456.7 | 1,070,393.5 | 0.02 | 2% |
| reconvergent | 1000000 | 3960000 | structure MiB | 182.8 | 105.9 | 1.73 |  |

CSR break-even: number of full arrival+required passes after which CSR's (build) cost is repaid:

| topology | nodes | build list | build csr | AT+RT list | AT+RT csr | break-even |
|---|---|---|---|---|---|---|
| layered | 10000 | 4,017.2 | 1,044.8 | 427.4 | 384.5 | already cheaper to build |
| layered | 100000 | 76,033.2 | 27,239.5 | 9,139.4 | 5,162.9 | already cheaper to build |
| layered | 500000 | 677,715.3 | 413,980.2 | 71,248.1 | 60,363.2 | already cheaper to build |
| layered | 1000000 | 1,504,985.8 | 1,071,785.5 | 163,848.7 | 155,321.9 | already cheaper to build |
| random | 10000 | 3,861.8 | 1,037.6 | 524.5 | 488.8 | already cheaper to build |
| random | 100000 | 70,297.1 | 26,728.7 | 9,561.7 | 6,048.9 | already cheaper to build |
| random | 500000 | 680,737.3 | 422,084.0 | 77,334.8 | 66,488.1 | already cheaper to build |
| random | 1000000 | 1,517,159.8 | 1,036,791.8 | 176,351.5 | 168,911.7 | already cheaper to build |
| reconvergent | 10000 | 3,990.7 | 1,012.3 | 424.8 | 383.6 | already cheaper to build |
| reconvergent | 100000 | 76,651.4 | 26,833.7 | 9,684.6 | 5,342.4 | already cheaper to build |
| reconvergent | 500000 | 661,535.5 | 388,528.6 | 71,265.3 | 60,597.5 | already cheaper to build |
| reconvergent | 1000000 | 1,468,697.4 | 1,032,642.2 | 161,261.2 | 153,099.4 | already cheaper to build |

## Experiment B — topology (CSR, serial pull)

| topology | nodes | edges | sources | sinks | max fo | max fi | depth | median level width | arrival µs | edges/s | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 10000 | 39600 | 100 | 284 | 14 | 4 | 100 | 100 | 144.8 | 2.734e+08 | 3.5% |
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 2,174.2 | 1.821e+08 | 14.5% |
| layered | 500000 | 1980000 | 5000 | 14046 | 16 | 4 | 100 | 5000 | 28,330.0 | 6.989e+07 | 3.6% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 73,699.7 | 5.373e+07 | 3.2% |
| random | 10000 | 40000 | 227 | 1965 | 47 | 14 | 60 | 80 | 238.1 | 1.680e+08 | 1.2% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 2,945.0 | 1.358e+08 | 4.2% |
| random | 500000 | 2000000 | 9177 | 99712 | 52 | 16 | 97 | 1244 | 32,808.9 | 6.096e+07 | 2.2% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 83,616.9 | 4.784e+07 | 0.8% |
| reconvergent | 10000 | 39600 | 100 | 301 | 15 | 4 | 100 | 100 | 142.7 | 2.774e+08 | 2.7% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 2,180.4 | 1.816e+08 | 13.4% |
| reconvergent | 500000 | 1980000 | 5000 | 15015 | 21 | 4 | 100 | 5000 | 28,621.7 | 6.918e+07 | 1.4% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 72,804.3 | 5.439e+07 | 1.0% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds, tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

_(no data)_

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

| topology | nodes | kahn µs | (indegree init) | dfs µs | bfs µs | aux MiB k/d/b | BFS order valid | AT kahn-order | AT dfs-order |
|---|---|---|---|---|---|---|---|---|---|
| layered | 10000 | 438.4 | 8.32 | 522.9 | 414.6 | 0.1/0.0/0.0 | yes | 144.8 | 152.9 |
| layered | 100000 | 5,726.9 | 110.7 | 7,515.2 | 5,156.4 | 0.8/0.5/0.5 | yes | 2,174.2 | 2,786.4 |
| layered | 500000 | 63,805.8 | 519.0 | 58,145.8 | 37,560.0 | 3.8/2.4/2.4 | yes | 28,330.0 | 28,684.6 |
| layered | 1000000 | 212,974.3 | 1,030.8 | 164,899.2 | 105,933.4 | 7.6/4.8/4.8 | yes | 73,699.7 | 73,340.1 |
| random | 10000 | 483.7 | 7.45 | 527.6 | 432.6 | 0.1/0.0/0.0 | no | 238.1 | 240.5 |
| random | 100000 | 6,473.9 | 110.9 | 7,604.9 | 5,482.5 | 0.8/0.5/0.5 | no | 2,945.0 | 3,228.3 |
| random | 500000 | 57,610.2 | 524.0 | 59,869.4 | 39,909.3 | 3.8/2.4/2.4 | no | 32,808.9 | 32,726.5 |
| random | 1000000 | 174,661.9 | 1,025.4 | 161,768.7 | 103,861.9 | 7.6/4.8/4.8 | no | 83,616.9 | 82,739.1 |
| reconvergent | 10000 | 497.4 | 8.00 | 552.3 | 465.6 | 0.1/0.0/0.0 | no | 142.7 | 147.0 |
| reconvergent | 100000 | 6,709.1 | 112.0 | 8,054.4 | 5,963.8 | 0.8/0.5/0.5 | no | 2,180.4 | 2,724.9 |
| reconvergent | 500000 | 64,227.8 | 519.9 | 61,472.6 | 40,272.9 | 3.8/2.4/2.4 | no | 28,621.7 | 28,659.5 |
| reconvergent | 1000000 | 199,663.8 | 1,018.0 | 166,759.9 | 100,442.1 | 7.6/4.8/4.8 | no | 72,804.3 | 71,961.5 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 10000 | 17.9 |
| layered | 100000 | 72.7 |
| layered | 500000 | 343.1 |
| layered | 1000000 | 653.6 |
| random | 10000 | 17.9 |
| random | 100000 | 75.3 |
| random | 500000 | 341.1 |
| random | 1000000 | 690.8 |
| reconvergent | 10000 | 17.9 |
| reconvergent | 100000 | 72.5 |
| reconvergent | 500000 | 319.6 |
| reconvergent | 1000000 | 653.2 |

67 configuration(s) with CV > 10% (median > 100 µs): layered/10000/list/topo_indegree/kahn/t1; layered/10000/list/topo_sort/kahn/t1; layered/10000/list/arrival/pull_dfs_order/t1; layered/10000/list/arrival/pull/t1; layered/10000/list/arrival/push/t1; layered/10000/list/required/pull/t1; layered/10000/csr/topo_sort/dfs/t1; layered/10000/csr/traversal/bfs/t1; layered/10000/csr/arrival/pull_dfs_order/t1; layered/100000/list/topo_indegree/kahn/t1; layered/100000/list/topo_sort/kahn/t1; layered/100000/list/arrival/pull_dfs_order/t1; layered/100000/list/arrival/pull/t1; layered/100000/list/required/pull/t1; layered/100000/list/slack/rt_minus_at/t1

