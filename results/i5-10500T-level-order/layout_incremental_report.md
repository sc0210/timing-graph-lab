# Timing Graph Lab — results summary

- rows: 6498; commits: 8e0030867599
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

_(no data)_

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

| topology | nodes | dist | ratio | edges | mode | affected | evaluated | changed | inc µs | full µs | S_inc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | critical | 0.01% | 40 | early_stop | 99867 | 106506 | 86846 | 23,645.2 | 6,046.3 | 0.26 |
| layered | 100000 | critical | 0.01% | 40 | level_buckets | 99867 | 106506 | 86846 | 13,404.5 | 6,046.3 | 0.45 |
| layered | 100000 | distributed | 0.01% | 40 | early_stop | 99810 | 556 | 119 | 116.9 | 6,036.7 | 51.64 |
| layered | 100000 | distributed | 0.01% | 40 | level_buckets | 99810 | 556 | 119 | 90.55 | 6,036.7 | 66.66 |
| layered | 100000 | localized | 0.01% | 40 | early_stop | 93055 | 668 | 163 | 118.1 | 6,201.7 | 52.50 |
| layered | 100000 | localized | 0.01% | 40 | level_buckets | 93055 | 668 | 163 | 99.46 | 6,201.7 | 62.35 |
| layered | 100000 | critical | 0.1% | 396 | early_stop | 99906 | 168444 | 98623 | 37,871.7 | 6,063.0 | 0.16 |
| layered | 100000 | critical | 0.1% | 396 | level_buckets | 99906 | 168444 | 98623 | 21,143.5 | 6,063.0 | 0.29 |
| layered | 100000 | distributed | 0.1% | 396 | early_stop | 99896 | 24583 | 6915 | 4,763.5 | 6,028.9 | 1.27 |
| layered | 100000 | distributed | 0.1% | 396 | level_buckets | 99896 | 24583 | 6915 | 2,680.7 | 6,028.9 | 2.25 |
| layered | 100000 | localized | 0.1% | 396 | early_stop | 96225 | 6817 | 1949 | 1,327.5 | 6,147.7 | 4.63 |
| layered | 100000 | localized | 0.1% | 396 | level_buckets | 96225 | 6817 | 1949 | 880.8 | 6,147.7 | 6.98 |
| layered | 100000 | critical | 1% | 3960 | early_stop | 99930 | 188588 | 99859 | 45,143.6 | 6,052.6 | 0.13 |
| layered | 100000 | critical | 1% | 3960 | level_buckets | 99930 | 188588 | 99859 | 23,730.2 | 6,052.6 | 0.26 |
| layered | 100000 | distributed | 1% | 3960 | early_stop | 99937 | 145196 | 69102 | 36,233.8 | 6,052.3 | 0.17 |
| layered | 100000 | distributed | 1% | 3960 | level_buckets | 99937 | 145196 | 69102 | 18,464.3 | 6,052.3 | 0.33 |
| layered | 100000 | localized | 1% | 3960 | early_stop | 99142 | 76011 | 42759 | 18,762.1 | 6,049.1 | 0.32 |
| layered | 100000 | localized | 1% | 3960 | level_buckets | 99142 | 76011 | 42759 | 10,421.2 | 6,049.1 | 0.58 |
| layered | 100000 | critical | 5% | 19800 | early_stop | 99950 | 193978 | 99928 | 53,216.6 | 6,103.5 | 0.11 |
| layered | 100000 | critical | 5% | 19800 | level_buckets | 99950 | 193978 | 99928 | 27,459.8 | 6,103.5 | 0.22 |
| layered | 100000 | distributed | 5% | 19800 | early_stop | 99950 | 189307 | 99758 | 53,633.3 | 6,022.1 | 0.11 |
| layered | 100000 | distributed | 5% | 19800 | level_buckets | 99950 | 189307 | 99758 | 27,072.5 | 6,022.1 | 0.22 |
| layered | 100000 | localized | 5% | 19800 | early_stop | 99527 | 105884 | 99167 | 26,893.2 | 6,061.6 | 0.23 |
| layered | 100000 | localized | 5% | 19800 | level_buckets | 99527 | 105884 | 99167 | 16,628.3 | 6,061.6 | 0.36 |
| random | 100000 | critical | 0.01% | 40 | early_stop | 98229 | 102974 | 98065 | 30,985.1 | 7,102.1 | 0.23 |
| random | 100000 | critical | 0.01% | 40 | level_buckets | 98229 | 102974 | 98065 | 13,752.2 | 7,102.1 | 0.52 |
| random | 100000 | distributed | 0.01% | 40 | early_stop | 89358 | 182 | 26 | 50.21 | 6,969.3 | 138.79 |
| random | 100000 | distributed | 0.01% | 40 | level_buckets | 89358 | 182 | 26 | 44.62 | 6,969.3 | 156.18 |
| random | 100000 | localized | 0.01% | 40 | early_stop | 71628 | 2133 | 393 | 498.2 | 6,976.4 | 14.00 |
| random | 100000 | localized | 0.01% | 40 | level_buckets | 71628 | 2133 | 393 | 295.0 | 6,976.4 | 23.65 |
| random | 100000 | critical | 0.1% | 400 | early_stop | 98441 | 109518 | 98162 | 33,023.6 | 7,086.8 | 0.21 |
| random | 100000 | critical | 0.1% | 400 | level_buckets | 98441 | 109518 | 98162 | 14,775.5 | 7,086.8 | 0.48 |
| random | 100000 | distributed | 0.1% | 400 | early_stop | 97639 | 6419 | 1810 | 1,645.8 | 6,938.9 | 4.22 |
| random | 100000 | distributed | 0.1% | 400 | level_buckets | 97639 | 6419 | 1810 | 963.6 | 6,938.9 | 7.20 |
| random | 100000 | localized | 0.1% | 400 | early_stop | 60052 | 4293 | 1485 | 1,153.3 | 6,906.6 | 5.99 |
| random | 100000 | localized | 0.1% | 400 | level_buckets | 60052 | 4293 | 1485 | 660.2 | 6,906.6 | 10.46 |
| random | 100000 | critical | 1% | 4000 | early_stop | 98815 | 131247 | 98586 | 40,321.6 | 6,870.4 | 0.17 |
| random | 100000 | critical | 1% | 4000 | level_buckets | 98815 | 131247 | 98586 | 18,361.4 | 6,870.4 | 0.37 |
| random | 100000 | distributed | 1% | 4000 | early_stop | 98711 | 77330 | 33803 | 23,624.5 | 6,822.3 | 0.29 |
| random | 100000 | distributed | 1% | 4000 | level_buckets | 98711 | 77330 | 33803 | 11,084.2 | 6,822.3 | 0.62 |
| random | 100000 | localized | 1% | 4000 | early_stop | 98485 | 52087 | 14608 | 14,827.7 | 6,855.2 | 0.46 |
| random | 100000 | localized | 1% | 4000 | level_buckets | 98485 | 52087 | 14608 | 6,701.4 | 6,855.2 | 1.02 |
| random | 100000 | critical | 5% | 20000 | early_stop | 99086 | 153377 | 98976 | 50,131.9 | 6,775.4 | 0.14 |
| random | 100000 | critical | 5% | 20000 | level_buckets | 99086 | 153377 | 98976 | 24,319.6 | 6,775.4 | 0.28 |
| random | 100000 | distributed | 5% | 20000 | early_stop | 99006 | 137720 | 98479 | 46,260.8 | 6,921.6 | 0.15 |
| random | 100000 | distributed | 5% | 20000 | level_buckets | 99006 | 137720 | 98479 | 22,395.1 | 6,921.6 | 0.31 |
| random | 100000 | localized | 5% | 20000 | early_stop | 98677 | 117768 | 98239 | 38,923.3 | 6,780.6 | 0.17 |
| random | 100000 | localized | 5% | 20000 | level_buckets | 98677 | 117768 | 98239 | 19,049.0 | 6,780.6 | 0.36 |
| reconvergent | 100000 | critical | 0.01% | 40 | early_stop | 99605 | 136503 | 81745 | 33,966.6 | 6,240.3 | 0.18 |
| reconvergent | 100000 | critical | 0.01% | 40 | level_buckets | 99605 | 136503 | 81745 | 17,582.3 | 6,240.3 | 0.35 |
| reconvergent | 100000 | distributed | 0.01% | 40 | early_stop | 99815 | 1107 | 272 | 226.9 | 6,299.3 | 27.76 |
| reconvergent | 100000 | distributed | 0.01% | 40 | level_buckets | 99815 | 1107 | 272 | 166.4 | 6,299.3 | 37.86 |
| reconvergent | 100000 | localized | 0.01% | 40 | early_stop | 91992 | 826 | 203 | 167.6 | 6,350.4 | 37.89 |
| reconvergent | 100000 | localized | 0.01% | 40 | level_buckets | 91992 | 826 | 203 | 120.5 | 6,350.4 | 52.71 |
| reconvergent | 100000 | critical | 0.1% | 396 | early_stop | 99920 | 168334 | 98993 | 41,552.7 | 6,136.8 | 0.15 |
| reconvergent | 100000 | critical | 0.1% | 396 | level_buckets | 99920 | 168334 | 98993 | 21,438.0 | 6,136.8 | 0.29 |
| reconvergent | 100000 | distributed | 0.1% | 396 | early_stop | 99897 | 12792 | 3355 | 2,594.3 | 6,366.2 | 2.45 |
| reconvergent | 100000 | distributed | 0.1% | 396 | level_buckets | 99897 | 12792 | 3355 | 1,513.0 | 6,366.2 | 4.21 |
| reconvergent | 100000 | localized | 0.1% | 396 | early_stop | 98016 | 13527 | 3801 | 2,908.5 | 6,171.6 | 2.12 |
| reconvergent | 100000 | localized | 0.1% | 396 | level_buckets | 98016 | 13527 | 3801 | 1,613.6 | 6,171.6 | 3.82 |
| reconvergent | 100000 | critical | 1% | 3960 | early_stop | 99975 | 188266 | 99884 | 47,975.2 | 6,296.2 | 0.13 |
| reconvergent | 100000 | critical | 1% | 3960 | level_buckets | 99975 | 188266 | 99884 | 24,001.3 | 6,296.2 | 0.26 |
| reconvergent | 100000 | distributed | 1% | 3960 | early_stop | 99962 | 161035 | 94246 | 42,588.5 | 6,227.9 | 0.15 |
| reconvergent | 100000 | distributed | 1% | 3960 | level_buckets | 99962 | 161035 | 94246 | 21,782.6 | 6,227.9 | 0.29 |
| reconvergent | 100000 | localized | 1% | 3960 | early_stop | 98273 | 69800 | 34622 | 18,189.4 | 6,193.6 | 0.34 |
| reconvergent | 100000 | localized | 1% | 3960 | level_buckets | 98273 | 69800 | 34622 | 9,897.3 | 6,193.6 | 0.63 |
| reconvergent | 100000 | critical | 5% | 19800 | early_stop | 99988 | 193617 | 99973 | 55,235.4 | 6,183.1 | 0.11 |
| reconvergent | 100000 | critical | 5% | 19800 | level_buckets | 99988 | 193617 | 99973 | 27,369.8 | 6,183.1 | 0.23 |
| reconvergent | 100000 | distributed | 5% | 19800 | early_stop | 99982 | 185870 | 99722 | 55,380.0 | 6,098.6 | 0.11 |
| reconvergent | 100000 | distributed | 5% | 19800 | level_buckets | 99982 | 185870 | 99722 | 27,005.7 | 6,098.6 | 0.23 |
| reconvergent | 100000 | localized | 5% | 19800 | early_stop | 98522 | 110681 | 97488 | 30,714.7 | 6,145.8 | 0.20 |
| reconvergent | 100000 | localized | 5% | 19800 | level_buckets | 98522 | 110681 | 97488 | 17,374.3 | 6,145.8 | 0.35 |

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

_(no data)_

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Experiment F — node order (CSR vs csr_level)

csr_level = the same graph with nodes renumbered in level order. relabel = CSR build + Kahn sort + renumbering, paid once per graph; break-even = full AT+RT passes after which it is repaid.

_(no data)_

| topology | nodes | dist | ratio | mode | csr µs | csr_level µs | csr/csr_level |
|---|---|---|---|---|---|---|---|
| layered | 100000 | critical | 0.01% | full recompute | 6,046.3 | 2,643.3 | 2.29 |
| layered | 100000 | distributed | 0.01% | full recompute | 6,036.7 | 2,576.9 | 2.34 |
| layered | 100000 | localized | 0.01% | full recompute | 6,201.7 | 2,587.0 | 2.40 |
| layered | 100000 | critical | 0.1% | full recompute | 6,063.0 | 2,635.9 | 2.30 |
| layered | 100000 | distributed | 0.1% | full recompute | 6,028.9 | 2,594.4 | 2.32 |
| layered | 100000 | localized | 0.1% | full recompute | 6,147.7 | 2,588.7 | 2.37 |
| layered | 100000 | critical | 1% | full recompute | 6,052.6 | 2,647.6 | 2.29 |
| layered | 100000 | distributed | 1% | full recompute | 6,052.3 | 2,631.9 | 2.30 |
| layered | 100000 | localized | 1% | full recompute | 6,049.1 | 2,630.5 | 2.30 |
| layered | 100000 | critical | 5% | full recompute | 6,103.5 | 2,639.0 | 2.31 |
| layered | 100000 | distributed | 5% | full recompute | 6,022.1 | 2,635.1 | 2.29 |
| layered | 100000 | localized | 5% | full recompute | 6,061.6 | 2,638.9 | 2.30 |
| layered | 100000 | critical | 0.01% | early_stop | 23,645.2 | 14,731.8 | 1.61 |
| layered | 100000 | distributed | 0.01% | early_stop | 116.9 | 124.4 | 0.94 |
| layered | 100000 | localized | 0.01% | early_stop | 118.1 | 121.3 | 0.97 |
| layered | 100000 | critical | 0.1% | early_stop | 37,871.7 | 24,067.1 | 1.57 |
| layered | 100000 | distributed | 0.1% | early_stop | 4,763.5 | 3,318.5 | 1.44 |
| layered | 100000 | localized | 0.1% | early_stop | 1,327.5 | 887.7 | 1.50 |
| layered | 100000 | critical | 1% | early_stop | 45,143.6 | 29,515.1 | 1.53 |
| layered | 100000 | distributed | 1% | early_stop | 36,233.8 | 23,260.3 | 1.56 |
| layered | 100000 | localized | 1% | early_stop | 18,762.1 | 10,963.6 | 1.71 |
| layered | 100000 | critical | 5% | early_stop | 53,216.6 | 36,108.4 | 1.47 |
| layered | 100000 | distributed | 5% | early_stop | 53,633.3 | 37,057.0 | 1.45 |
| layered | 100000 | localized | 5% | early_stop | 26,893.2 | 16,478.7 | 1.63 |
| layered | 100000 | critical | 0.01% | level_buckets | 13,404.5 | 6,416.0 | 2.09 |
| layered | 100000 | distributed | 0.01% | level_buckets | 90.55 | 101.0 | 0.90 |
| layered | 100000 | localized | 0.01% | level_buckets | 99.46 | 89.89 | 1.11 |
| layered | 100000 | critical | 0.1% | level_buckets | 21,143.5 | 10,298.9 | 2.05 |
| layered | 100000 | distributed | 0.1% | level_buckets | 2,680.7 | 1,842.8 | 1.45 |
| layered | 100000 | localized | 0.1% | level_buckets | 880.8 | 571.0 | 1.54 |
| layered | 100000 | critical | 1% | level_buckets | 23,730.2 | 12,014.3 | 1.98 |
| layered | 100000 | distributed | 1% | level_buckets | 18,464.3 | 9,942.2 | 1.86 |
| layered | 100000 | localized | 1% | level_buckets | 10,421.2 | 5,214.8 | 2.00 |
| layered | 100000 | critical | 5% | level_buckets | 27,459.8 | 15,216.4 | 1.80 |
| layered | 100000 | distributed | 5% | level_buckets | 27,072.5 | 15,710.4 | 1.72 |
| layered | 100000 | localized | 5% | level_buckets | 16,628.3 | 7,812.1 | 2.13 |
| random | 100000 | critical | 0.01% | full recompute | 7,102.1 | 4,237.6 | 1.68 |
| random | 100000 | distributed | 0.01% | full recompute | 6,969.3 | 4,419.9 | 1.58 |
| random | 100000 | localized | 0.01% | full recompute | 6,976.4 | 4,303.1 | 1.62 |
| random | 100000 | critical | 0.1% | full recompute | 7,086.8 | 4,250.7 | 1.67 |
| random | 100000 | distributed | 0.1% | full recompute | 6,938.9 | 4,344.5 | 1.60 |
| random | 100000 | localized | 0.1% | full recompute | 6,906.6 | 4,353.4 | 1.59 |
| random | 100000 | critical | 1% | full recompute | 6,870.4 | 4,288.7 | 1.60 |
| random | 100000 | distributed | 1% | full recompute | 6,822.3 | 4,413.0 | 1.55 |
| random | 100000 | localized | 1% | full recompute | 6,855.2 | 4,236.9 | 1.62 |
| random | 100000 | critical | 5% | full recompute | 6,775.4 | 4,285.0 | 1.58 |
| random | 100000 | distributed | 5% | full recompute | 6,921.6 | 4,259.5 | 1.62 |
| random | 100000 | localized | 5% | full recompute | 6,780.6 | 4,249.3 | 1.60 |
| random | 100000 | critical | 0.01% | early_stop | 30,985.1 | 23,378.9 | 1.33 |
| random | 100000 | distributed | 0.01% | early_stop | 50.21 | 58.57 | 0.86 |
| random | 100000 | localized | 0.01% | early_stop | 498.2 | 480.2 | 1.04 |
| random | 100000 | critical | 0.1% | early_stop | 33,023.6 | 25,036.4 | 1.32 |
| random | 100000 | distributed | 0.1% | early_stop | 1,645.8 | 1,573.7 | 1.05 |
| random | 100000 | localized | 0.1% | early_stop | 1,153.3 | 1,031.2 | 1.12 |
| random | 100000 | critical | 1% | early_stop | 40,321.6 | 30,543.6 | 1.32 |
| random | 100000 | distributed | 1% | early_stop | 23,624.5 | 17,713.5 | 1.33 |
| random | 100000 | localized | 1% | early_stop | 14,827.7 | 11,489.3 | 1.29 |
| random | 100000 | critical | 5% | early_stop | 50,131.9 | 38,290.3 | 1.31 |
| random | 100000 | distributed | 5% | early_stop | 46,260.8 | 35,927.5 | 1.29 |
| random | 100000 | localized | 5% | early_stop | 38,923.3 | 30,602.5 | 1.27 |
| random | 100000 | critical | 0.01% | level_buckets | 13,752.2 | 9,971.3 | 1.38 |
| random | 100000 | distributed | 0.01% | level_buckets | 44.62 | 50.22 | 0.89 |
| random | 100000 | localized | 0.01% | level_buckets | 295.0 | 250.7 | 1.18 |
| random | 100000 | critical | 0.1% | level_buckets | 14,775.5 | 10,626.3 | 1.39 |
| random | 100000 | distributed | 0.1% | level_buckets | 963.6 | 935.2 | 1.03 |
| random | 100000 | localized | 0.1% | level_buckets | 660.2 | 608.4 | 1.09 |
| random | 100000 | critical | 1% | level_buckets | 18,361.4 | 13,246.0 | 1.39 |
| random | 100000 | distributed | 1% | level_buckets | 11,084.2 | 8,427.0 | 1.32 |
| random | 100000 | localized | 1% | level_buckets | 6,701.4 | 5,329.0 | 1.26 |
| random | 100000 | critical | 5% | level_buckets | 24,319.6 | 18,057.5 | 1.35 |
| random | 100000 | distributed | 5% | level_buckets | 22,395.1 | 17,586.9 | 1.27 |
| random | 100000 | localized | 5% | level_buckets | 19,049.0 | 14,782.6 | 1.29 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 6,240.3 | 2,684.9 | 2.32 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 6,299.3 | 2,626.1 | 2.40 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 6,350.4 | 2,628.8 | 2.42 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 6,136.8 | 2,676.2 | 2.29 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 6,366.2 | 2,639.9 | 2.41 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 6,171.6 | 2,647.3 | 2.33 |
| reconvergent | 100000 | critical | 1% | full recompute | 6,296.2 | 2,677.0 | 2.35 |
| reconvergent | 100000 | distributed | 1% | full recompute | 6,227.9 | 2,679.9 | 2.32 |
| reconvergent | 100000 | localized | 1% | full recompute | 6,193.6 | 2,683.7 | 2.31 |
| reconvergent | 100000 | critical | 5% | full recompute | 6,183.1 | 2,668.0 | 2.32 |
| reconvergent | 100000 | distributed | 5% | full recompute | 6,098.6 | 2,674.2 | 2.28 |
| reconvergent | 100000 | localized | 5% | full recompute | 6,145.8 | 2,672.7 | 2.30 |
| reconvergent | 100000 | critical | 0.01% | early_stop | 33,966.6 | 21,235.1 | 1.60 |
| reconvergent | 100000 | distributed | 0.01% | early_stop | 226.9 | 225.7 | 1.01 |
| reconvergent | 100000 | localized | 0.01% | early_stop | 167.6 | 157.7 | 1.06 |
| reconvergent | 100000 | critical | 0.1% | early_stop | 41,552.7 | 26,771.8 | 1.55 |
| reconvergent | 100000 | distributed | 0.1% | early_stop | 2,594.3 | 2,074.5 | 1.25 |
| reconvergent | 100000 | localized | 0.1% | early_stop | 2,908.5 | 1,876.4 | 1.55 |
| reconvergent | 100000 | critical | 1% | early_stop | 47,975.2 | 31,475.0 | 1.52 |
| reconvergent | 100000 | distributed | 1% | early_stop | 42,588.5 | 27,107.5 | 1.57 |
| reconvergent | 100000 | localized | 1% | early_stop | 18,189.4 | 11,074.2 | 1.64 |
| reconvergent | 100000 | critical | 5% | early_stop | 55,235.4 | 38,409.3 | 1.44 |
| reconvergent | 100000 | distributed | 5% | early_stop | 55,380.0 | 38,256.0 | 1.45 |
| reconvergent | 100000 | localized | 5% | early_stop | 30,714.7 | 19,602.9 | 1.57 |
| reconvergent | 100000 | critical | 0.01% | level_buckets | 17,582.3 | 9,313.7 | 1.89 |
| reconvergent | 100000 | distributed | 0.01% | level_buckets | 166.4 | 163.9 | 1.02 |
| reconvergent | 100000 | localized | 0.01% | level_buckets | 120.5 | 111.7 | 1.08 |
| reconvergent | 100000 | critical | 0.1% | level_buckets | 21,438.0 | 11,526.8 | 1.86 |
| reconvergent | 100000 | distributed | 0.1% | level_buckets | 1,513.0 | 1,320.6 | 1.15 |
| reconvergent | 100000 | localized | 0.1% | level_buckets | 1,613.6 | 1,038.4 | 1.55 |
| reconvergent | 100000 | critical | 1% | level_buckets | 24,001.3 | 13,069.9 | 1.84 |
| reconvergent | 100000 | distributed | 1% | level_buckets | 21,782.6 | 11,887.6 | 1.83 |
| reconvergent | 100000 | localized | 1% | level_buckets | 9,897.3 | 5,407.0 | 1.83 |
| reconvergent | 100000 | critical | 5% | level_buckets | 27,369.8 | 16,061.3 | 1.70 |
| reconvergent | 100000 | distributed | 5% | level_buckets | 27,005.7 | 16,599.2 | 1.63 |
| reconvergent | 100000 | localized | 5% | level_buckets | 17,374.3 | 9,008.4 | 1.93 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 66.9 |
| random | 100000 | 67.8 |
| reconvergent | 100000 | 66.3 |

14 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/early_stop/t1; layered/100000/csr_level/incremental/level_buckets/t1; layered/100000/csr_level/incremental/level_buckets/t1; reconvergent/100000/csr/incremental/level_buckets/t1; reconvergent/100000/csr/incremental/level_buckets/t1; reconvergent/100000/csr_level/incremental/level_buckets/t1; random/100000/csr/incremental/early_stop/t1; random/100000/csr/incremental/level_buckets/t1; random/100000/csr/incremental/level_buckets/t1; random/100000/csr_level/incremental/early_stop/t1; random/100000/csr_level/incremental/level_buckets/t1; random/100000/csr_level/incremental/level_buckets/t1

