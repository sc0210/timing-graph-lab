# Timing Graph Lab — results summary

- rows: 2664; commits: 90308c374cbf
- CPU: Intel(R) Core(TM) i5-10500T CPU @ 2.30GHz; build: Release
- seeds: 20261017, 20261018, 20261019; times are medians over repetitions (µs), then median over seeds; `spread` = (max-min)/median of per-seed medians

## Gate D — correctness

All rows passed verification against the reference engine.

Results not bit-identical to the reference (but within tolerance): none

## Experiment A — Adjacency List vs CSR

| topology | nodes | edges | phase | list µs | csr µs | list/csr | seed spread |
|---|---|---|---|---|---|---|---|
| chain | 100000 | 99999 | build/counting_sort | 12,056.0 | 3,978.1 | 3.03 | 11% |
| chain | 100000 | 99999 | topo_sort/kahn | 10,188.2 | 4,877.5 | 2.09 | 5% |
| chain | 100000 | 99999 | arrival/pull | 1,402.5 | 1,044.2 | 1.34 | 6% |
| chain | 100000 | 99999 | arrival/push | 5,315.5 | 1,604.0 | 3.31 | 16% |
| chain | 100000 | 99999 | required/pull | 1,300.4 | 993.8 | 1.31 | 7% |
| chain | 100000 | 99999 | edge_insert/append|rebuild | 263.0 | 5,587.8 | 0.05 | 9% |
| chain | 100000 | 99999 | structure MiB | 7.6 | 3.8 | 2.00 |  |
| layered | 100000 | 396000 | build/counting_sort | 75,058.0 | 26,862.2 | 2.79 | 1% |
| layered | 100000 | 396000 | topo_sort/kahn | 21,444.8 | 5,713.2 | 3.75 | 2% |
| layered | 100000 | 396000 | arrival/pull | 4,119.9 | 2,135.3 | 1.93 | 3% |
| layered | 100000 | 396000 | arrival/push | 15,886.5 | 3,984.3 | 3.99 | 1% |
| layered | 100000 | 396000 | required/pull | 4,583.3 | 3,014.4 | 1.52 | 8% |
| layered | 100000 | 396000 | edge_insert/append|rebuild | 1,406.7 | 31,559.0 | 0.04 | 6% |
| layered | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.72 |  |
| random | 100000 | 400000 | build/counting_sort | 77,477.8 | 27,156.0 | 2.85 | 4% |
| random | 100000 | 400000 | topo_sort/kahn | 11,936.2 | 6,718.7 | 1.78 | 5% |
| random | 100000 | 400000 | arrival/pull | 5,100.7 | 2,914.1 | 1.75 | 8% |
| random | 100000 | 400000 | arrival/push | 13,683.9 | 4,489.0 | 3.05 | 4% |
| random | 100000 | 400000 | required/pull | 4,795.3 | 3,141.8 | 1.53 | 4% |
| random | 100000 | 400000 | edge_insert/append|rebuild | 891.2 | 32,337.2 | 0.03 | 5% |
| random | 100000 | 400000 | structure MiB | 20.3 | 10.7 | 1.90 |  |
| reconvergent | 100000 | 396000 | build/counting_sort | 74,844.8 | 27,177.6 | 2.75 | 5% |
| reconvergent | 100000 | 396000 | topo_sort/kahn | 21,156.7 | 6,685.9 | 3.16 | 3% |
| reconvergent | 100000 | 396000 | arrival/pull | 4,484.5 | 2,179.3 | 2.06 | 3% |
| reconvergent | 100000 | 396000 | arrival/push | 17,341.5 | 4,115.0 | 4.21 | 6% |
| reconvergent | 100000 | 396000 | required/pull | 4,946.2 | 3,009.1 | 1.64 | 4% |
| reconvergent | 100000 | 396000 | edge_insert/append|rebuild | 1,458.2 | 31,205.6 | 0.05 | 9% |
| reconvergent | 100000 | 396000 | structure MiB | 18.3 | 10.6 | 1.73 |  |

CSR break-even: number of full arrival+required passes after which CSR's (build) cost is repaid:

| topology | nodes | build list | build csr | AT+RT list | AT+RT csr | break-even |
|---|---|---|---|---|---|---|
| chain | 100000 | 12,056.0 | 3,978.1 | 2,702.8 | 2,037.9 | already cheaper to build |
| layered | 100000 | 75,058.0 | 26,862.2 | 8,703.1 | 5,149.7 | already cheaper to build |
| random | 100000 | 77,477.8 | 27,156.0 | 9,896.0 | 6,055.9 | already cheaper to build |
| reconvergent | 100000 | 74,844.8 | 27,177.6 | 9,430.7 | 5,188.4 | already cheaper to build |

## Experiment B — topology (CSR, serial pull)

| topology | nodes | edges | sources | sinks | max fo | max fi | depth | median level width | arrival µs | edges/s | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chain | 100000 | 99999 | 1 | 1 | 1 | 1 | 100000 | 1 | 1,044.2 | 9.577e+07 | 5.1% |
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 2,135.3 | 1.855e+08 | 11.2% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 2,914.1 | 1.373e+08 | 9.7% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 2,179.3 | 1.817e+08 | 93.0% |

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
| chain | 100000 | 4,877.5 | 85.91 | 5,100.0 | 4,382.1 | 0.8/1.0/0.5 | yes | 1,044.2 | 1,123.6 |
| layered | 100000 | 5,713.2 | 111.3 | 7,345.0 | 5,223.4 | 0.8/0.5/0.5 | yes | 2,135.3 | 2,686.9 |
| random | 100000 | 6,718.7 | 118.5 | 7,624.9 | 5,434.3 | 0.8/0.5/0.5 | no | 2,914.1 | 3,251.8 |
| reconvergent | 100000 | 6,685.9 | 114.7 | 7,875.1 | 5,906.5 | 0.8/0.5/0.5 | no | 2,179.3 | 2,711.6 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| chain | 100000 | 27.4 |
| layered | 100000 | 72.7 |
| random | 100000 | 75.3 |
| reconvergent | 100000 | 72.4 |

53 configuration(s) with CV > 10% (median > 100 µs): chain/100000/list/build/push_back/t1; chain/100000/list/topo_indegree/kahn/t1; chain/100000/list/topo_sort/kahn/t1; chain/100000/list/topo_sort/dfs/t1; chain/100000/list/traversal/bfs/t1; chain/100000/list/arrival/pull_dfs_order/t1; chain/100000/list/arrival/pull/t1; chain/100000/list/arrival/push/t1; chain/100000/list/required/pull/t1; chain/100000/list/slack/rt_minus_at/t1; chain/100000/list/edge_insert/append/t1; chain/100000/csr/arrival/pull_dfs_order/t1; layered/100000/list/topo_indegree/kahn/t1; layered/100000/list/topo_sort/kahn/t1; layered/100000/list/topo_sort/dfs/t1

