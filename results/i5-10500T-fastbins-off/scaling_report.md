# Timing Graph Lab — results summary

- rows: 7992; commits: eba2a6adcd3e
- CPU: Intel(R) Core(TM) i5-10500T CPU @ 2.30GHz; build: Release
- seeds: 20261017, 20261018, 20261019; times are medians over repetitions (µs), then median over seeds; `spread` = (max-min)/median of per-seed medians

## Gate D — correctness

All rows passed verification against the reference engine.

Results not bit-identical to the reference (but within tolerance): none

## Experiment A — Adjacency List vs CSR

| topology | nodes | edges | phase | list µs | csr µs | list/csr | seed spread |
|---|---|---|---|---|---|---|---|
| layered | 10000 | 39600 | build/counting_sort | 7,862.0 | 1,240.2 | 6.34 | 17% |
| layered | 10000 | 39600 | topo_sort/kahn | 645.0 | 494.1 | 1.31 | 28% |
| layered | 10000 | 39600 | arrival/pull | 237.9 | 155.8 | 1.53 | 64% |
| layered | 10000 | 39600 | arrival/push | 429.3 | 332.1 | 1.29 | 37% |
| layered | 10000 | 39600 | required/pull | 342.5 | 274.4 | 1.25 | 31% |
| layered | 10000 | 39600 | edge_insert/append|rebuild | 122.5 | 1,656.7 | 0.07 | 35% |
| layered | 10000 | 39600 | structure MiB | 1.8 | 1.1 | 1.72 |  |
| layered | 100000 | 396000 | build/counting_sort | 137,414.7 | 35,975.5 | 3.82 | 13% |
| layered | 100000 | 396000 | topo_sort/kahn | 18,252.4 | 7,010.6 | 2.60 | 15% |
| layered | 100000 | 396000 | arrival/pull | 6,013.7 | 3,588.9 | 1.68 | 24% |
| layered | 100000 | 396000 | arrival/push | 20,426.3 | 5,613.3 | 3.64 | 29% |
| layered | 100000 | 396000 | required/pull | 7,215.4 | 4,037.5 | 1.79 | 40% |
| layered | 100000 | 396000 | edge_insert/append|rebuild | 2,014.6 | 39,937.8 | 0.05 | 12% |
| layered | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.72 |  |
| layered | 500000 | 1980000 | build/counting_sort | 744,173.9 | 451,788.1 | 1.65 | 19% |
| layered | 500000 | 1980000 | topo_sort/kahn | 124,362.2 | 70,576.7 | 1.76 | 32% |
| layered | 500000 | 1980000 | arrival/pull | 35,437.1 | 30,165.9 | 1.17 | 25% |
| layered | 500000 | 1980000 | arrival/push | 129,708.1 | 111,978.1 | 1.16 | 17% |
| layered | 500000 | 1980000 | required/pull | 38,885.4 | 33,842.5 | 1.15 | 20% |
| layered | 500000 | 1980000 | edge_insert/append|rebuild | 9,876.9 | 446,400.7 | 0.02 | 27% |
| layered | 500000 | 1980000 | structure MiB | 91.4 | 52.9 | 1.73 |  |
| layered | 1000000 | 3960000 | build/counting_sort | 1,620,997.7 | 1,054,728.3 | 1.54 | 4% |
| layered | 1000000 | 3960000 | topo_sort/kahn | 259,028.9 | 201,766.1 | 1.28 | 10% |
| layered | 1000000 | 3960000 | arrival/pull | 76,263.9 | 72,421.8 | 1.05 | 4% |
| layered | 1000000 | 3960000 | arrival/push | 275,761.3 | 250,530.1 | 1.10 | 8% |
| layered | 1000000 | 3960000 | required/pull | 85,418.2 | 81,447.1 | 1.05 | 3% |
| layered | 1000000 | 3960000 | edge_insert/append|rebuild | 20,279.1 | 1,098,767.9 | 0.02 | 5% |
| layered | 1000000 | 3960000 | structure MiB | 182.8 | 105.9 | 1.73 |  |
| random | 10000 | 40000 | build/counting_sort | 4,448.2 | 1,032.9 | 4.31 | 3% |
| random | 10000 | 40000 | topo_sort/kahn | 505.8 | 492.7 | 1.03 | 2% |
| random | 10000 | 40000 | arrival/pull | 258.9 | 238.3 | 1.09 | 2% |
| random | 10000 | 40000 | arrival/push | 307.5 | 283.2 | 1.09 | 3% |
| random | 10000 | 40000 | required/pull | 267.9 | 246.7 | 1.09 | 2% |
| random | 10000 | 40000 | edge_insert/append|rebuild | 44.18 | 1,442.7 | 0.03 | 9% |
| random | 10000 | 40000 | structure MiB | 2.0 | 1.1 | 1.90 |  |
| random | 100000 | 400000 | build/counting_sort | 73,078.9 | 26,320.8 | 2.78 | 2% |
| random | 100000 | 400000 | topo_sort/kahn | 11,046.0 | 6,541.4 | 1.69 | 2% |
| random | 100000 | 400000 | arrival/pull | 4,815.1 | 2,911.9 | 1.65 | 3% |
| random | 100000 | 400000 | arrival/push | 13,199.7 | 4,439.3 | 2.97 | 8% |
| random | 100000 | 400000 | required/pull | 4,532.8 | 3,030.0 | 1.50 | 4% |
| random | 100000 | 400000 | edge_insert/append|rebuild | 962.6 | 30,729.0 | 0.03 | 5% |
| random | 100000 | 400000 | structure MiB | 20.3 | 10.7 | 1.90 |  |
| random | 500000 | 2000000 | build/counting_sort | 692,120.0 | 463,407.4 | 1.49 | 15% |
| random | 500000 | 2000000 | topo_sort/kahn | 100,636.5 | 66,733.5 | 1.51 | 29% |
| random | 500000 | 2000000 | arrival/pull | 39,169.1 | 34,304.2 | 1.14 | 66% |
| random | 500000 | 2000000 | arrival/push | 107,995.6 | 90,336.5 | 1.20 | 39% |
| random | 500000 | 2000000 | required/pull | 38,782.4 | 34,801.2 | 1.11 | 51% |
| random | 500000 | 2000000 | edge_insert/append|rebuild | 7,573.7 | 438,159.7 | 0.02 | 19% |
| random | 500000 | 2000000 | structure MiB | 101.5 | 53.4 | 1.90 |  |
| random | 1000000 | 4000000 | build/counting_sort | 1,719,632.8 | 1,243,679.2 | 1.38 | 11% |
| random | 1000000 | 4000000 | topo_sort/kahn | 275,619.9 | 239,657.1 | 1.15 | 23% |
| random | 1000000 | 4000000 | arrival/pull | 115,351.2 | 103,530.1 | 1.11 | 31% |
| random | 1000000 | 4000000 | arrival/push | 326,262.3 | 283,701.7 | 1.15 | 16% |
| random | 1000000 | 4000000 | required/pull | 113,394.9 | 104,821.1 | 1.08 | 26% |
| random | 1000000 | 4000000 | edge_insert/append|rebuild | 17,948.4 | 1,267,643.3 | 0.01 | 18% |
| random | 1000000 | 4000000 | structure MiB | 202.9 | 106.8 | 1.90 |  |
| reconvergent | 10000 | 39600 | build/counting_sort | 5,025.8 | 1,023.2 | 4.91 | 0% |
| reconvergent | 10000 | 39600 | topo_sort/kahn | 530.7 | 501.0 | 1.06 | 2% |
| reconvergent | 10000 | 39600 | arrival/pull | 169.4 | 145.5 | 1.16 | 1% |
| reconvergent | 10000 | 39600 | arrival/push | 297.4 | 272.6 | 1.09 | 1% |
| reconvergent | 10000 | 39600 | required/pull | 257.4 | 241.4 | 1.07 | 1% |
| reconvergent | 10000 | 39600 | edge_insert/append|rebuild | 75.42 | 1,419.9 | 0.05 | 11% |
| reconvergent | 10000 | 39600 | structure MiB | 1.8 | 1.1 | 1.73 |  |
| reconvergent | 100000 | 396000 | build/counting_sort | 81,879.7 | 26,180.5 | 3.13 | 3% |
| reconvergent | 100000 | 396000 | topo_sort/kahn | 13,079.2 | 6,790.0 | 1.93 | 2% |
| reconvergent | 100000 | 396000 | arrival/pull | 4,193.8 | 2,289.9 | 1.83 | 8% |
| reconvergent | 100000 | 396000 | arrival/push | 16,504.7 | 4,135.3 | 3.99 | 3% |
| reconvergent | 100000 | 396000 | required/pull | 4,623.9 | 3,036.4 | 1.52 | 5% |
| reconvergent | 100000 | 396000 | edge_insert/append|rebuild | 1,510.0 | 30,624.1 | 0.05 | 4% |
| reconvergent | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.73 |  |
| reconvergent | 500000 | 1980000 | build/counting_sort | 944,234.9 | 584,456.6 | 1.62 | 30% |
| reconvergent | 500000 | 1980000 | topo_sort/kahn | 146,636.9 | 116,216.4 | 1.26 | 45% |
| reconvergent | 500000 | 1980000 | arrival/pull | 53,829.1 | 43,340.5 | 1.24 | 45% |
| reconvergent | 500000 | 1980000 | arrival/push | 168,312.8 | 153,486.7 | 1.10 | 34% |
| reconvergent | 500000 | 1980000 | required/pull | 54,252.3 | 55,307.3 | 0.98 | 40% |
| reconvergent | 500000 | 1980000 | edge_insert/append|rebuild | 12,149.6 | 581,439.2 | 0.02 | 29% |
| reconvergent | 500000 | 1980000 | structure MiB | 91.4 | 52.9 | 1.73 |  |
| reconvergent | 1000000 | 3960000 | build/counting_sort | 1,683,493.2 | 1,093,786.7 | 1.54 | 6% |
| reconvergent | 1000000 | 3960000 | topo_sort/kahn | 282,187.6 | 217,446.4 | 1.30 | 13% |
| reconvergent | 1000000 | 3960000 | arrival/pull | 82,222.5 | 77,258.7 | 1.06 | 7% |
| reconvergent | 1000000 | 3960000 | arrival/push | 322,838.5 | 274,235.2 | 1.18 | 10% |
| reconvergent | 1000000 | 3960000 | required/pull | 91,474.1 | 82,949.2 | 1.10 | 7% |
| reconvergent | 1000000 | 3960000 | edge_insert/append|rebuild | 21,196.1 | 1,088,104.2 | 0.02 | 6% |
| reconvergent | 1000000 | 3960000 | structure MiB | 182.8 | 105.9 | 1.73 |  |

CSR break-even: number of full arrival+required passes after which CSR's (build) cost is repaid:

| topology | nodes | build list | build csr | AT+RT list | AT+RT csr | break-even |
|---|---|---|---|---|---|---|
| layered | 10000 | 7,862.0 | 1,240.2 | 580.3 | 430.2 | already cheaper to build |
| layered | 100000 | 137,414.7 | 35,975.5 | 13,229.1 | 7,626.4 | already cheaper to build |
| layered | 500000 | 744,173.9 | 451,788.1 | 74,322.5 | 64,008.4 | already cheaper to build |
| layered | 1000000 | 1,620,997.7 | 1,054,728.3 | 161,682.0 | 153,868.9 | already cheaper to build |
| random | 10000 | 4,448.2 | 1,032.9 | 526.8 | 485.1 | already cheaper to build |
| random | 100000 | 73,078.9 | 26,320.8 | 9,347.9 | 5,941.9 | already cheaper to build |
| random | 500000 | 692,120.0 | 463,407.4 | 77,951.5 | 69,105.4 | already cheaper to build |
| random | 1000000 | 1,719,632.8 | 1,243,679.2 | 228,746.1 | 208,351.2 | already cheaper to build |
| reconvergent | 10000 | 5,025.8 | 1,023.2 | 426.8 | 386.8 | already cheaper to build |
| reconvergent | 100000 | 81,879.7 | 26,180.5 | 8,817.7 | 5,326.3 | already cheaper to build |
| reconvergent | 500000 | 944,234.9 | 584,456.6 | 108,081.3 | 98,647.7 | already cheaper to build |
| reconvergent | 1000000 | 1,683,493.2 | 1,093,786.7 | 173,696.6 | 160,207.8 | already cheaper to build |

## Experiment B — topology (CSR, serial pull)

| topology | nodes | edges | sources | sinks | max fo | max fi | depth | median level width | arrival µs | edges/s | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 10000 | 39600 | 100 | 284 | 14 | 4 | 100 | 100 | 155.8 | 2.541e+08 | 19.7% |
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 3,588.9 | 1.103e+08 | 27.8% |
| layered | 500000 | 1980000 | 5000 | 14046 | 16 | 4 | 100 | 5000 | 30,165.9 | 6.564e+07 | 35.1% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 72,421.8 | 5.468e+07 | 19.6% |
| random | 10000 | 40000 | 227 | 1965 | 47 | 14 | 60 | 80 | 238.3 | 1.678e+08 | 4.0% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 2,911.9 | 1.374e+08 | 61.9% |
| random | 500000 | 2000000 | 9177 | 99712 | 52 | 16 | 97 | 1244 | 34,304.2 | 5.830e+07 | 26.1% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 103,530.1 | 3.864e+07 | 28.1% |
| reconvergent | 10000 | 39600 | 100 | 301 | 15 | 4 | 100 | 100 | 145.5 | 2.723e+08 | 2.5% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 2,289.9 | 1.729e+08 | 10.3% |
| reconvergent | 500000 | 1980000 | 5000 | 15015 | 21 | 4 | 100 | 5000 | 43,340.5 | 4.568e+07 | 37.0% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 77,258.7 | 5.126e+07 | 35.1% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

_(no data)_

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

| topology | nodes | kahn µs | (indegree init) | dfs µs | bfs µs | aux MiB k/d/b | BFS order valid | AT kahn-order | AT dfs-order |
|---|---|---|---|---|---|---|---|---|---|
| layered | 10000 | 494.1 | 12.06 | 601.0 | 463.9 | 0.1/0.0/0.0 | yes | 155.8 | 213.1 |
| layered | 100000 | 7,010.6 | 132.7 | 9,750.3 | 5,796.8 | 0.8/0.5/0.5 | yes | 3,588.9 | 3,996.9 |
| layered | 500000 | 70,576.7 | 532.4 | 65,820.5 | 38,881.7 | 3.8/2.4/2.4 | yes | 30,165.9 | 31,319.0 |
| layered | 1000000 | 201,766.1 | 1,048.6 | 156,954.3 | 101,439.1 | 7.6/4.8/4.8 | yes | 72,421.8 | 72,530.4 |
| random | 10000 | 492.7 | 7.40 | 534.0 | 428.9 | 0.1/0.0/0.0 | no | 238.3 | 241.3 |
| random | 100000 | 6,541.4 | 110.9 | 7,447.5 | 5,384.2 | 0.8/0.5/0.5 | no | 2,911.9 | 3,129.5 |
| random | 500000 | 66,733.5 | 551.9 | 65,485.8 | 43,591.1 | 3.8/2.4/2.4 | no | 34,304.2 | 33,901.7 |
| random | 1000000 | 239,657.1 | 1,296.3 | 213,869.7 | 130,207.5 | 7.6/4.8/4.8 | no | 103,530.1 | 97,588.7 |
| reconvergent | 10000 | 501.0 | 8.20 | 540.6 | 466.3 | 0.1/0.0/0.0 | no | 145.5 | 151.4 |
| reconvergent | 100000 | 6,790.0 | 110.5 | 7,745.2 | 5,903.6 | 0.8/0.5/0.5 | no | 2,289.9 | 2,638.7 |
| reconvergent | 500000 | 116,216.4 | 701.3 | 115,665.8 | 68,144.4 | 3.8/2.4/2.4 | no | 43,340.5 | 49,192.0 |
| reconvergent | 1000000 | 217,446.4 | 1,042.9 | 177,393.0 | 108,168.0 | 7.6/4.8/4.8 | no | 77,258.7 | 75,756.1 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 10000 | 18.1 |
| layered | 100000 | 69.7 |
| layered | 500000 | 333.1 |
| layered | 1000000 | 646.5 |
| random | 10000 | 18.1 |
| random | 100000 | 74.5 |
| random | 500000 | 340.3 |
| random | 1000000 | 676.4 |
| reconvergent | 10000 | 18.1 |
| reconvergent | 100000 | 69.9 |
| reconvergent | 500000 | 333.5 |
| reconvergent | 1000000 | 661.7 |

177 configuration(s) with CV > 10% (median > 100 µs): layered/10000/list/build/push_back/t1; layered/10000/list/topo_sort/kahn/t1; layered/10000/list/topo_sort/dfs/t1; layered/10000/list/traversal/bfs/t1; layered/10000/list/arrival/pull_dfs_order/t1; layered/10000/list/arrival/pull/t1; layered/10000/list/arrival/push/t1; layered/10000/list/required/pull/t1; layered/10000/list/edge_insert/append/t1; layered/10000/csr/topo_sort/kahn/t1; layered/10000/csr/topo_sort/dfs/t1; layered/10000/csr/traversal/bfs/t1; layered/10000/csr/arrival/pull_dfs_order/t1; layered/10000/csr/arrival/pull/t1; layered/10000/csr/arrival/push/t1

