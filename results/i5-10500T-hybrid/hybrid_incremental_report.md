# Timing Graph Lab — results summary

- rows: 38916; commits: 6475d276b63e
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
| layered | 100000 | critical | 0.01% | 40 | level_buckets | 99867 | 106506 | 86846 | 12,559.8 | 5,952.8 | 0.47 |
| layered | 100000 | distributed | 0.01% | 40 | level_buckets | 99810 | 556 | 119 | 91.11 | 6,046.1 | 66.36 |
| layered | 100000 | localized | 0.01% | 40 | level_buckets | 93055 | 668 | 163 | 97.48 | 6,021.6 | 61.77 |
| layered | 100000 | critical | 0.1% | 396 | level_buckets | 99906 | 168444 | 98623 | 19,568.9 | 5,941.0 | 0.30 |
| layered | 100000 | distributed | 0.1% | 396 | level_buckets | 99896 | 24583 | 6915 | 2,532.9 | 5,963.6 | 2.35 |
| layered | 100000 | localized | 0.1% | 396 | level_buckets | 96225 | 6817 | 1949 | 829.6 | 6,011.0 | 7.25 |
| layered | 100000 | critical | 1% | 3960 | level_buckets | 99930 | 188588 | 99859 | 21,919.9 | 5,916.6 | 0.27 |
| layered | 100000 | distributed | 1% | 3960 | level_buckets | 99937 | 145196 | 69102 | 16,772.0 | 5,951.9 | 0.35 |
| layered | 100000 | localized | 1% | 3960 | level_buckets | 99142 | 76011 | 42759 | 9,708.3 | 5,953.1 | 0.61 |
| layered | 1000000 | critical | 0.01% | 396 | level_buckets | 998767 | 1378044 | 875470 | 489,065.3 | 152,528.5 | 0.31 |
| layered | 1000000 | distributed | 0.01% | 396 | level_buckets | 998741 | 22904 | 5756 | 7,329.4 | 154,125.5 | 21.03 |
| layered | 1000000 | localized | 0.01% | 396 | level_buckets | 939436 | 9118 | 2377 | 2,971.7 | 152,782.3 | 51.41 |
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 638,808.5 | 152,337.4 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 72,932.7 | 153,940.2 | 2.11 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 41,335.3 | 152,511.1 | 3.69 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 723,632.9 | 152,661.5 | 0.21 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 574,264.7 | 152,420.4 | 0.27 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 340,098.9 | 152,506.7 | 0.45 |
| random | 100000 | critical | 0.01% | 40 | level_buckets | 98229 | 102974 | 98065 | 12,681.7 | 6,813.3 | 0.54 |
| random | 100000 | distributed | 0.01% | 40 | level_buckets | 89358 | 182 | 26 | 47.94 | 6,742.3 | 140.63 |
| random | 100000 | localized | 0.01% | 40 | level_buckets | 71628 | 2133 | 393 | 268.3 | 6,806.5 | 25.37 |
| random | 100000 | critical | 0.1% | 400 | level_buckets | 98441 | 109518 | 98162 | 13,689.7 | 6,682.4 | 0.49 |
| random | 100000 | distributed | 0.1% | 400 | level_buckets | 97639 | 6419 | 1810 | 928.5 | 6,717.6 | 7.24 |
| random | 100000 | localized | 0.1% | 400 | level_buckets | 60052 | 4293 | 1485 | 653.5 | 6,737.5 | 10.31 |
| random | 100000 | critical | 1% | 4000 | level_buckets | 98815 | 131247 | 98586 | 17,346.4 | 6,707.7 | 0.39 |
| random | 100000 | distributed | 1% | 4000 | level_buckets | 98711 | 77330 | 33803 | 10,185.1 | 6,834.3 | 0.67 |
| random | 100000 | localized | 1% | 4000 | level_buckets | 98485 | 52087 | 14608 | 6,198.8 | 6,730.0 | 1.09 |
| random | 1000000 | critical | 0.01% | 400 | level_buckets | 982207 | 1022760 | 980594 | 353,482.5 | 171,263.9 | 0.48 |
| random | 1000000 | distributed | 0.01% | 400 | level_buckets | 980410 | 5699 | 1366 | 2,144.3 | 167,419.0 | 78.08 |
| random | 1000000 | localized | 0.01% | 400 | level_buckets | 840122 | 2694 | 623 | 1,218.5 | 168,765.8 | 138.51 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 389,426.8 | 167,580.4 | 0.43 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 54,178.4 | 168,742.3 | 3.11 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,390.9 | 168,925.3 | 8.28 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 481,953.5 | 168,905.1 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 351,334.6 | 168,763.5 | 0.48 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 366,685.8 | 168,837.2 | 0.46 |
| reconvergent | 100000 | critical | 0.01% | 40 | level_buckets | 99605 | 136503 | 81745 | 16,656.4 | 6,120.9 | 0.37 |
| reconvergent | 100000 | distributed | 0.01% | 40 | level_buckets | 99815 | 1107 | 272 | 156.9 | 6,213.3 | 39.60 |
| reconvergent | 100000 | localized | 0.01% | 40 | level_buckets | 91992 | 826 | 203 | 114.3 | 6,162.4 | 53.92 |
| reconvergent | 100000 | critical | 0.1% | 396 | level_buckets | 99920 | 168334 | 98993 | 20,522.1 | 6,166.0 | 0.30 |
| reconvergent | 100000 | distributed | 0.1% | 396 | level_buckets | 99897 | 12792 | 3355 | 1,389.2 | 6,154.9 | 4.43 |
| reconvergent | 100000 | localized | 0.1% | 396 | level_buckets | 98016 | 13527 | 3801 | 1,492.4 | 6,161.2 | 4.13 |
| reconvergent | 100000 | critical | 1% | 3960 | level_buckets | 99975 | 188266 | 99884 | 23,259.7 | 6,318.5 | 0.27 |
| reconvergent | 100000 | distributed | 1% | 3960 | level_buckets | 99962 | 161035 | 94246 | 20,088.0 | 6,148.0 | 0.31 |
| reconvergent | 100000 | localized | 1% | 3960 | level_buckets | 98273 | 69800 | 34622 | 9,442.3 | 6,142.4 | 0.65 |
| reconvergent | 1000000 | critical | 0.01% | 396 | level_buckets | 998647 | 1237510 | 653332 | 446,182.6 | 153,870.5 | 0.34 |
| reconvergent | 1000000 | distributed | 0.01% | 396 | level_buckets | 998340 | 7687 | 1754 | 2,653.3 | 154,785.6 | 58.34 |
| reconvergent | 1000000 | localized | 0.01% | 396 | level_buckets | 915365 | 11514 | 3089 | 3,873.8 | 153,549.0 | 39.64 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 630,318.6 | 153,690.9 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 117,184.0 | 153,921.9 | 1.31 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 33,001.8 | 153,837.4 | 4.66 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 729,601.6 | 154,189.0 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 558,785.4 | 153,646.8 | 0.27 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 291,578.4 | 153,961.5 | 0.53 |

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
| layered | 100000 | critical | 0.01% | full recompute | 3,396.5 | 1,721.3 | 1.97 |
| layered | 100000 | distributed | 0.01% | full recompute | 3,452.7 | 1,756.0 | 1.97 |
| layered | 100000 | localized | 0.01% | full recompute | 3,458.8 | 1,757.1 | 1.97 |
| layered | 100000 | critical | 0.1% | full recompute | 3,332.5 | 1,712.2 | 1.95 |
| layered | 100000 | distributed | 0.1% | full recompute | 3,414.4 | 1,724.3 | 1.98 |
| layered | 100000 | localized | 0.1% | full recompute | 3,421.3 | 1,719.4 | 1.99 |
| layered | 100000 | critical | 1% | full recompute | 3,365.3 | 1,741.6 | 1.93 |
| layered | 100000 | distributed | 1% | full recompute | 3,392.1 | 1,731.8 | 1.96 |
| layered | 100000 | localized | 1% | full recompute | 3,397.4 | 1,724.7 | 1.97 |
| layered | 100000 | critical | 0.01% | full recompute | 2,009.5 | 1,392.7 | 1.44 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,054.6 | 1,365.0 | 1.51 |
| layered | 100000 | localized | 0.01% | full recompute | 2,044.3 | 1,359.9 | 1.50 |
| layered | 100000 | critical | 0.1% | full recompute | 2,024.5 | 1,362.5 | 1.49 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,023.9 | 1,377.3 | 1.47 |
| layered | 100000 | localized | 0.1% | full recompute | 2,044.1 | 1,368.8 | 1.49 |
| layered | 100000 | critical | 1% | full recompute | 2,015.2 | 1,376.1 | 1.46 |
| layered | 100000 | distributed | 1% | full recompute | 2,047.6 | 1,380.8 | 1.48 |
| layered | 100000 | localized | 1% | full recompute | 2,034.7 | 1,384.6 | 1.47 |
| layered | 100000 | critical | 0.01% | full recompute | 2,030.1 | 1,390.1 | 1.46 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,064.0 | 1,382.4 | 1.49 |
| layered | 100000 | localized | 0.01% | full recompute | 2,049.1 | 1,383.1 | 1.48 |
| layered | 100000 | critical | 0.1% | full recompute | 2,061.5 | 1,391.5 | 1.48 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,036.6 | 1,375.4 | 1.48 |
| layered | 100000 | localized | 0.1% | full recompute | 2,079.3 | 1,378.2 | 1.51 |
| layered | 100000 | critical | 1% | full recompute | 2,031.3 | 1,397.6 | 1.45 |
| layered | 100000 | distributed | 1% | full recompute | 2,029.1 | 1,380.1 | 1.47 |
| layered | 100000 | localized | 1% | full recompute | 2,130.8 | 1,366.6 | 1.56 |
| layered | 100000 | critical | 0.01% | full recompute | 5,952.8 | 2,704.4 | 2.20 |
| layered | 100000 | distributed | 0.01% | full recompute | 6,046.1 | 2,708.3 | 2.23 |
| layered | 100000 | localized | 0.01% | full recompute | 6,021.6 | 2,713.9 | 2.22 |
| layered | 100000 | critical | 0.1% | full recompute | 5,941.0 | 2,719.2 | 2.18 |
| layered | 100000 | distributed | 0.1% | full recompute | 5,963.6 | 2,704.7 | 2.20 |
| layered | 100000 | localized | 0.1% | full recompute | 6,011.0 | 2,715.4 | 2.21 |
| layered | 100000 | critical | 1% | full recompute | 5,916.6 | 2,727.0 | 2.17 |
| layered | 100000 | distributed | 1% | full recompute | 5,951.9 | 2,705.9 | 2.20 |
| layered | 100000 | localized | 1% | full recompute | 5,953.1 | 2,703.2 | 2.20 |
| layered | 100000 | critical | 0.01% | hybrid_buckets | 7,174.2 | 2,861.8 | 2.51 |
| layered | 100000 | distributed | 0.01% | hybrid_buckets | 92.25 | 92.59 | 1.00 |
| layered | 100000 | localized | 0.01% | hybrid_buckets | 97.63 | 82.52 | 1.18 |
| layered | 100000 | critical | 0.1% | hybrid_buckets | 9,713.5 | 3,877.6 | 2.51 |
| layered | 100000 | distributed | 0.1% | hybrid_buckets | 2,600.5 | 1,565.7 | 1.66 |
| layered | 100000 | localized | 0.1% | hybrid_buckets | 824.8 | 528.8 | 1.56 |
| layered | 100000 | critical | 1% | hybrid_buckets | 10,727.5 | 4,589.5 | 2.34 |
| layered | 100000 | distributed | 1% | hybrid_buckets | 11,350.1 | 5,413.9 | 2.10 |
| layered | 100000 | localized | 1% | hybrid_buckets | 6,424.5 | 2,476.5 | 2.59 |
| layered | 100000 | critical | 0.01% | level_buckets | 12,559.8 | 6,142.0 | 2.04 |
| layered | 100000 | distributed | 0.01% | level_buckets | 91.11 | 95.79 | 0.95 |
| layered | 100000 | localized | 0.01% | level_buckets | 97.48 | 84.32 | 1.16 |
| layered | 100000 | critical | 0.1% | level_buckets | 19,568.9 | 9,805.4 | 2.00 |
| layered | 100000 | distributed | 0.1% | level_buckets | 2,532.9 | 1,714.1 | 1.48 |
| layered | 100000 | localized | 0.1% | level_buckets | 829.6 | 522.5 | 1.59 |
| layered | 100000 | critical | 1% | level_buckets | 21,919.9 | 11,369.7 | 1.93 |
| layered | 100000 | distributed | 1% | level_buckets | 16,772.0 | 9,254.6 | 1.81 |
| layered | 100000 | localized | 1% | level_buckets | 9,708.3 | 4,935.7 | 1.97 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 7,343.6 | 5,883.3 | 1.25 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 92.52 | 99.89 | 0.93 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 98.98 | 88.30 | 1.12 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 11,110.0 | 9,347.9 | 1.19 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,183.1 | 1,730.4 | 1.26 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 760.4 | 504.6 | 1.51 |
| layered | 100000 | critical | 1% | parallel_buckets | 12,937.5 | 11,261.0 | 1.15 |
| layered | 100000 | distributed | 1% | parallel_buckets | 10,126.8 | 8,606.9 | 1.18 |
| layered | 100000 | localized | 1% | parallel_buckets | 6,116.9 | 4,518.0 | 1.35 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 4,582.1 | 5,360.3 | 0.85 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 96.04 | 100.7 | 0.95 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 99.81 | 89.71 | 1.11 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 6,685.1 | 8,012.1 | 0.83 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,104.8 | 1,697.4 | 1.24 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 757.5 | 511.2 | 1.48 |
| layered | 100000 | critical | 1% | parallel_buckets | 7,849.7 | 9,858.0 | 0.80 |
| layered | 100000 | distributed | 1% | parallel_buckets | 7,080.0 | 7,314.7 | 0.97 |
| layered | 100000 | localized | 1% | parallel_buckets | 3,972.7 | 3,809.7 | 1.04 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 4,570.1 | 5,475.6 | 0.83 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 93.84 | 100.2 | 0.94 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 98.72 | 87.95 | 1.12 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 6,845.8 | 8,233.7 | 0.83 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,094.1 | 1,698.7 | 1.23 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 810.5 | 514.9 | 1.57 |
| layered | 100000 | critical | 1% | parallel_buckets | 7,976.4 | 10,032.4 | 0.80 |
| layered | 100000 | distributed | 1% | parallel_buckets | 7,060.5 | 7,398.0 | 0.95 |
| layered | 100000 | localized | 1% | parallel_buckets | 3,960.3 | 3,810.8 | 1.04 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 4,370.6 | 1,973.9 | 2.21 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 90.86 | 94.09 | 0.97 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 98.56 | 83.70 | 1.18 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 5,839.7 | 2,600.0 | 2.25 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,286.3 | 1,511.0 | 1.51 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 821.9 | 499.5 | 1.65 |
| layered | 100000 | critical | 1% | parallel_hybrid | 6,805.1 | 3,314.7 | 2.05 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 7,066.8 | 3,795.7 | 1.86 |
| layered | 100000 | localized | 1% | parallel_hybrid | 4,284.1 | 1,768.4 | 2.42 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 2,750.7 | 1,486.5 | 1.85 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 92.74 | 95.66 | 0.97 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 98.10 | 82.56 | 1.19 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 3,567.4 | 1,939.8 | 1.84 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,151.4 | 1,460.6 | 1.47 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 746.8 | 493.1 | 1.51 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,389.6 | 2,699.5 | 1.63 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 4,600.9 | 2,991.9 | 1.54 |
| layered | 100000 | localized | 1% | parallel_hybrid | 2,797.4 | 1,479.3 | 1.89 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 2,733.6 | 1,505.5 | 1.82 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 91.33 | 93.64 | 0.98 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 99.08 | 84.11 | 1.18 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 3,521.1 | 1,969.5 | 1.79 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,051.4 | 1,821.2 | 1.13 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 741.6 | 494.6 | 1.50 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,309.5 | 2,894.0 | 1.49 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 4,532.9 | 3,016.0 | 1.50 |
| layered | 100000 | localized | 1% | parallel_hybrid | 2,838.1 | 1,480.7 | 1.92 |
| layered | 1000000 | critical | 0.01% | full recompute | 82,421.1 | 14,269.2 | 5.78 |
| layered | 1000000 | distributed | 0.01% | full recompute | 84,080.9 | 14,271.1 | 5.89 |
| layered | 1000000 | localized | 0.01% | full recompute | 83,279.1 | 14,242.8 | 5.85 |
| layered | 1000000 | critical | 0.1% | full recompute | 83,677.0 | 14,251.4 | 5.87 |
| layered | 1000000 | distributed | 0.1% | full recompute | 84,703.1 | 14,267.6 | 5.94 |
| layered | 1000000 | localized | 0.1% | full recompute | 82,968.4 | 14,233.7 | 5.83 |
| layered | 1000000 | critical | 1% | full recompute | 83,605.4 | 14,273.2 | 5.86 |
| layered | 1000000 | distributed | 1% | full recompute | 82,460.7 | 14,277.8 | 5.78 |
| layered | 1000000 | localized | 1% | full recompute | 83,034.8 | 14,257.8 | 5.82 |
| layered | 1000000 | critical | 0.01% | full recompute | 48,283.3 | 8,569.7 | 5.63 |
| layered | 1000000 | distributed | 0.01% | full recompute | 48,165.2 | 8,565.0 | 5.62 |
| layered | 1000000 | localized | 0.01% | full recompute | 48,439.4 | 8,545.7 | 5.67 |
| layered | 1000000 | critical | 0.1% | full recompute | 48,438.0 | 8,577.7 | 5.65 |
| layered | 1000000 | distributed | 0.1% | full recompute | 48,104.7 | 8,553.4 | 5.62 |
| layered | 1000000 | localized | 0.1% | full recompute | 48,481.1 | 8,552.7 | 5.67 |
| layered | 1000000 | critical | 1% | full recompute | 48,497.6 | 8,548.3 | 5.67 |
| layered | 1000000 | distributed | 1% | full recompute | 48,292.6 | 8,552.5 | 5.65 |
| layered | 1000000 | localized | 1% | full recompute | 48,233.5 | 8,538.3 | 5.65 |
| layered | 1000000 | critical | 0.01% | full recompute | 41,574.5 | 6,962.7 | 5.97 |
| layered | 1000000 | distributed | 0.01% | full recompute | 41,684.8 | 6,959.4 | 5.99 |
| layered | 1000000 | localized | 0.01% | full recompute | 41,593.7 | 6,972.9 | 5.97 |
| layered | 1000000 | critical | 0.1% | full recompute | 41,660.1 | 6,974.3 | 5.97 |
| layered | 1000000 | distributed | 0.1% | full recompute | 41,643.4 | 6,968.3 | 5.98 |
| layered | 1000000 | localized | 0.1% | full recompute | 41,610.6 | 6,939.8 | 6.00 |
| layered | 1000000 | critical | 1% | full recompute | 41,592.4 | 6,969.7 | 5.97 |
| layered | 1000000 | distributed | 1% | full recompute | 41,564.9 | 6,975.5 | 5.96 |
| layered | 1000000 | localized | 1% | full recompute | 41,625.5 | 6,965.1 | 5.98 |
| layered | 1000000 | critical | 0.01% | full recompute | 152,528.5 | 29,521.5 | 5.17 |
| layered | 1000000 | distributed | 0.01% | full recompute | 154,125.5 | 29,590.1 | 5.21 |
| layered | 1000000 | localized | 0.01% | full recompute | 152,782.3 | 29,580.3 | 5.17 |
| layered | 1000000 | critical | 0.1% | full recompute | 152,337.4 | 29,505.6 | 5.16 |
| layered | 1000000 | distributed | 0.1% | full recompute | 153,940.2 | 29,558.5 | 5.21 |
| layered | 1000000 | localized | 0.1% | full recompute | 152,511.1 | 29,710.4 | 5.13 |
| layered | 1000000 | critical | 1% | full recompute | 152,661.5 | 29,468.9 | 5.18 |
| layered | 1000000 | distributed | 1% | full recompute | 152,420.4 | 29,660.1 | 5.14 |
| layered | 1000000 | localized | 1% | full recompute | 152,506.7 | 29,716.2 | 5.13 |
| layered | 1000000 | critical | 0.01% | hybrid_buckets | 214,510.1 | 42,428.3 | 5.06 |
| layered | 1000000 | distributed | 0.01% | hybrid_buckets | 7,330.8 | 3,951.5 | 1.86 |
| layered | 1000000 | localized | 0.01% | hybrid_buckets | 2,968.8 | 1,489.8 | 1.99 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets | 240,547.2 | 43,170.8 | 5.57 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets | 72,064.0 | 28,066.7 | 2.57 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets | 41,427.2 | 15,294.5 | 2.71 |
| layered | 1000000 | critical | 1% | hybrid_buckets | 265,385.8 | 57,400.9 | 4.62 |
| layered | 1000000 | distributed | 1% | hybrid_buckets | 266,250.8 | 68,619.6 | 3.88 |
| layered | 1000000 | localized | 1% | hybrid_buckets | 163,630.1 | 40,082.6 | 4.08 |
| layered | 1000000 | critical | 0.01% | level_buckets | 489,065.3 | 124,320.7 | 3.93 |
| layered | 1000000 | distributed | 0.01% | level_buckets | 7,329.4 | 3,953.4 | 1.85 |
| layered | 1000000 | localized | 0.01% | level_buckets | 2,971.7 | 1,480.8 | 2.01 |
| layered | 1000000 | critical | 0.1% | level_buckets | 638,808.5 | 148,828.4 | 4.29 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 72,932.7 | 28,071.9 | 2.60 |
| layered | 1000000 | localized | 0.1% | level_buckets | 41,335.3 | 15,324.1 | 2.70 |
| layered | 1000000 | critical | 1% | level_buckets | 723,632.9 | 176,620.5 | 4.10 |
| layered | 1000000 | distributed | 1% | level_buckets | 574,264.7 | 165,285.7 | 3.47 |
| layered | 1000000 | localized | 1% | level_buckets | 340,098.9 | 96,006.1 | 3.54 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 199,512.9 | 73,949.7 | 2.70 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 6,022.8 | 3,545.0 | 1.70 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,163.7 | 1,203.0 | 1.80 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 250,374.3 | 91,005.9 | 2.75 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 31,652.1 | 17,595.8 | 1.80 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 18,179.1 | 9,604.7 | 1.89 |
| layered | 1000000 | critical | 1% | parallel_buckets | 290,056.8 | 113,438.2 | 2.56 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 247,587.2 | 106,092.4 | 2.33 |
| layered | 1000000 | localized | 1% | parallel_buckets | 153,801.5 | 62,434.2 | 2.46 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 113,592.1 | 47,157.2 | 2.41 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,893.8 | 3,464.9 | 1.70 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,130.6 | 1,191.0 | 1.79 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 142,157.8 | 55,900.3 | 2.54 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 19,679.9 | 11,926.0 | 1.65 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 11,637.0 | 6,638.8 | 1.75 |
| layered | 1000000 | critical | 1% | parallel_buckets | 170,046.9 | 75,373.5 | 2.26 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 148,413.1 | 70,300.9 | 2.11 |
| layered | 1000000 | localized | 1% | parallel_buckets | 93,596.0 | 41,280.5 | 2.27 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 85,831.7 | 42,941.7 | 2.00 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,896.5 | 3,464.5 | 1.70 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,145.7 | 1,187.7 | 1.81 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 108,773.1 | 53,611.0 | 2.03 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 16,780.0 | 10,712.5 | 1.57 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 9,577.2 | 5,783.6 | 1.66 |
| layered | 1000000 | critical | 1% | parallel_buckets | 135,244.7 | 72,704.7 | 1.86 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 115,438.8 | 66,467.6 | 1.74 |
| layered | 1000000 | localized | 1% | parallel_buckets | 73,249.0 | 36,812.8 | 1.99 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 113,108.8 | 22,958.3 | 4.93 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 6,040.6 | 3,526.4 | 1.71 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,167.7 | 1,202.6 | 1.80 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 130,859.2 | 24,137.5 | 5.42 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 31,555.5 | 17,630.6 | 1.79 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 17,989.6 | 9,676.9 | 1.86 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 152,712.5 | 39,089.9 | 3.91 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 151,865.8 | 45,051.7 | 3.37 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 96,664.0 | 26,763.7 | 3.61 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 65,771.4 | 13,148.8 | 5.00 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,898.1 | 3,486.9 | 1.69 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,137.5 | 1,221.6 | 1.75 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 76,346.4 | 14,505.9 | 5.26 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 19,664.6 | 12,021.9 | 1.64 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 11,496.4 | 6,691.7 | 1.72 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 95,388.0 | 29,735.3 | 3.21 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 94,472.5 | 33,098.0 | 2.85 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 62,220.5 | 20,273.3 | 3.07 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 52,924.8 | 10,373.0 | 5.10 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,895.7 | 3,469.6 | 1.70 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,137.9 | 1,220.8 | 1.75 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 61,272.3 | 11,651.7 | 5.26 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 16,773.3 | 10,732.6 | 1.56 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 9,604.7 | 5,811.4 | 1.65 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 80,455.7 | 27,043.4 | 2.98 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 79,569.2 | 29,217.2 | 2.72 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 53,414.2 | 17,946.7 | 2.98 |
| random | 100000 | critical | 0.01% | full recompute | 3,871.2 | 2,056.2 | 1.88 |
| random | 100000 | distributed | 0.01% | full recompute | 3,890.8 | 2,055.0 | 1.89 |
| random | 100000 | localized | 0.01% | full recompute | 3,894.4 | 2,063.8 | 1.89 |
| random | 100000 | critical | 0.1% | full recompute | 3,886.9 | 2,048.8 | 1.90 |
| random | 100000 | distributed | 0.1% | full recompute | 3,938.2 | 2,081.0 | 1.89 |
| random | 100000 | localized | 0.1% | full recompute | 3,891.4 | 2,065.5 | 1.88 |
| random | 100000 | critical | 1% | full recompute | 3,842.8 | 2,043.7 | 1.88 |
| random | 100000 | distributed | 1% | full recompute | 3,892.6 | 2,051.3 | 1.90 |
| random | 100000 | localized | 1% | full recompute | 3,820.6 | 2,060.1 | 1.85 |
| random | 100000 | critical | 0.01% | full recompute | 2,422.0 | 1,230.3 | 1.97 |
| random | 100000 | distributed | 0.01% | full recompute | 2,432.3 | 1,224.9 | 1.99 |
| random | 100000 | localized | 0.01% | full recompute | 2,462.8 | 1,231.7 | 2.00 |
| random | 100000 | critical | 0.1% | full recompute | 2,393.2 | 1,220.3 | 1.96 |
| random | 100000 | distributed | 0.1% | full recompute | 2,487.9 | 1,223.3 | 2.03 |
| random | 100000 | localized | 0.1% | full recompute | 2,479.9 | 1,229.7 | 2.02 |
| random | 100000 | critical | 1% | full recompute | 2,435.3 | 1,218.0 | 2.00 |
| random | 100000 | distributed | 1% | full recompute | 2,409.7 | 1,221.3 | 1.97 |
| random | 100000 | localized | 1% | full recompute | 2,382.7 | 1,221.3 | 1.95 |
| random | 100000 | critical | 0.01% | full recompute | 1,982.8 | 981.8 | 2.02 |
| random | 100000 | distributed | 0.01% | full recompute | 2,042.2 | 983.4 | 2.08 |
| random | 100000 | localized | 0.01% | full recompute | 2,039.9 | 984.0 | 2.07 |
| random | 100000 | critical | 0.1% | full recompute | 1,987.6 | 967.5 | 2.05 |
| random | 100000 | distributed | 0.1% | full recompute | 2,041.0 | 976.8 | 2.09 |
| random | 100000 | localized | 0.1% | full recompute | 2,049.0 | 987.7 | 2.07 |
| random | 100000 | critical | 1% | full recompute | 1,989.0 | 967.1 | 2.06 |
| random | 100000 | distributed | 1% | full recompute | 1,991.9 | 1,101.0 | 1.81 |
| random | 100000 | localized | 1% | full recompute | 1,983.5 | 977.0 | 2.03 |
| random | 100000 | critical | 0.01% | full recompute | 6,813.3 | 4,172.8 | 1.63 |
| random | 100000 | distributed | 0.01% | full recompute | 6,742.3 | 4,210.4 | 1.60 |
| random | 100000 | localized | 0.01% | full recompute | 6,806.5 | 4,213.0 | 1.62 |
| random | 100000 | critical | 0.1% | full recompute | 6,682.4 | 4,179.5 | 1.60 |
| random | 100000 | distributed | 0.1% | full recompute | 6,717.6 | 4,183.4 | 1.61 |
| random | 100000 | localized | 0.1% | full recompute | 6,737.5 | 4,205.4 | 1.60 |
| random | 100000 | critical | 1% | full recompute | 6,707.7 | 4,166.0 | 1.61 |
| random | 100000 | distributed | 1% | full recompute | 6,834.3 | 4,175.5 | 1.64 |
| random | 100000 | localized | 1% | full recompute | 6,730.0 | 4,204.2 | 1.60 |
| random | 100000 | critical | 0.01% | hybrid_buckets | 6,745.3 | 3,187.3 | 2.12 |
| random | 100000 | distributed | 0.01% | hybrid_buckets | 47.22 | 50.90 | 0.93 |
| random | 100000 | localized | 0.01% | hybrid_buckets | 267.3 | 231.6 | 1.15 |
| random | 100000 | critical | 0.1% | hybrid_buckets | 8,172.2 | 3,979.7 | 2.05 |
| random | 100000 | distributed | 0.1% | hybrid_buckets | 918.1 | 876.6 | 1.05 |
| random | 100000 | localized | 0.1% | hybrid_buckets | 658.6 | 584.5 | 1.13 |
| random | 100000 | critical | 1% | hybrid_buckets | 11,020.6 | 5,931.0 | 1.86 |
| random | 100000 | distributed | 1% | hybrid_buckets | 9,875.8 | 5,803.5 | 1.70 |
| random | 100000 | localized | 1% | hybrid_buckets | 8,347.2 | 5,212.8 | 1.60 |
| random | 100000 | critical | 0.01% | level_buckets | 12,681.7 | 9,254.2 | 1.37 |
| random | 100000 | distributed | 0.01% | level_buckets | 47.94 | 50.07 | 0.96 |
| random | 100000 | localized | 0.01% | level_buckets | 268.3 | 234.9 | 1.14 |
| random | 100000 | critical | 0.1% | level_buckets | 13,689.7 | 10,029.8 | 1.36 |
| random | 100000 | distributed | 0.1% | level_buckets | 928.5 | 885.0 | 1.05 |
| random | 100000 | localized | 0.1% | level_buckets | 653.5 | 576.6 | 1.13 |
| random | 100000 | critical | 1% | level_buckets | 17,346.4 | 12,585.7 | 1.38 |
| random | 100000 | distributed | 1% | level_buckets | 10,185.1 | 7,738.4 | 1.32 |
| random | 100000 | localized | 1% | level_buckets | 6,198.8 | 4,971.8 | 1.25 |
| random | 100000 | critical | 0.01% | parallel_buckets | 10,403.5 | 7,940.6 | 1.31 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 48.62 | 50.67 | 0.96 |
| random | 100000 | localized | 0.01% | parallel_buckets | 273.2 | 237.7 | 1.15 |
| random | 100000 | critical | 0.1% | parallel_buckets | 11,331.6 | 8,700.0 | 1.30 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 938.0 | 897.3 | 1.05 |
| random | 100000 | localized | 0.1% | parallel_buckets | 669.3 | 601.9 | 1.11 |
| random | 100000 | critical | 1% | parallel_buckets | 14,011.9 | 10,736.3 | 1.31 |
| random | 100000 | distributed | 1% | parallel_buckets | 8,623.1 | 6,566.8 | 1.31 |
| random | 100000 | localized | 1% | parallel_buckets | 5,766.7 | 4,483.5 | 1.29 |
| random | 100000 | critical | 0.01% | parallel_buckets | 7,727.6 | 6,558.0 | 1.18 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 48.75 | 51.34 | 0.95 |
| random | 100000 | localized | 0.01% | parallel_buckets | 272.8 | 241.4 | 1.13 |
| random | 100000 | critical | 0.1% | parallel_buckets | 8,426.5 | 7,090.8 | 1.19 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 1,080.0 | 894.5 | 1.21 |
| random | 100000 | localized | 0.1% | parallel_buckets | 670.0 | 595.9 | 1.12 |
| random | 100000 | critical | 1% | parallel_buckets | 10,453.9 | 8,677.0 | 1.20 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,989.3 | 5,680.9 | 1.23 |
| random | 100000 | localized | 1% | parallel_buckets | 5,041.9 | 3,965.3 | 1.27 |
| random | 100000 | critical | 0.01% | parallel_buckets | 6,967.3 | 6,094.7 | 1.14 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 49.23 | 53.43 | 0.92 |
| random | 100000 | localized | 0.01% | parallel_buckets | 271.9 | 241.4 | 1.13 |
| random | 100000 | critical | 0.1% | parallel_buckets | 7,776.9 | 6,686.9 | 1.16 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 939.1 | 887.9 | 1.06 |
| random | 100000 | localized | 0.1% | parallel_buckets | 669.4 | 589.4 | 1.14 |
| random | 100000 | critical | 1% | parallel_buckets | 9,526.1 | 8,248.7 | 1.15 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,669.3 | 5,441.5 | 1.23 |
| random | 100000 | localized | 1% | parallel_buckets | 4,773.5 | 3,805.2 | 1.25 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 4,410.3 | 2,019.2 | 2.18 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 47.50 | 48.00 | 0.99 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 267.3 | 232.0 | 1.15 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 5,371.9 | 2,666.4 | 2.01 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 936.4 | 876.4 | 1.07 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 676.6 | 571.0 | 1.18 |
| random | 100000 | critical | 1% | parallel_hybrid | 7,608.2 | 4,243.0 | 1.79 |
| random | 100000 | distributed | 1% | parallel_hybrid | 6,992.9 | 4,375.1 | 1.60 |
| random | 100000 | localized | 1% | parallel_hybrid | 5,680.8 | 3,970.1 | 1.43 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 3,050.7 | 1,436.3 | 2.12 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 47.26 | 47.99 | 0.98 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 268.9 | 230.4 | 1.17 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 3,971.3 | 2,010.7 | 1.98 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 936.5 | 853.1 | 1.10 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 652.0 | 575.9 | 1.13 |
| random | 100000 | critical | 1% | parallel_hybrid | 5,432.7 | 3,226.2 | 1.68 |
| random | 100000 | distributed | 1% | parallel_hybrid | 5,557.3 | 3,421.0 | 1.62 |
| random | 100000 | localized | 1% | parallel_hybrid | 4,832.3 | 3,352.4 | 1.44 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 2,655.6 | 1,290.2 | 2.06 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 47.09 | 48.50 | 0.97 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 267.5 | 228.7 | 1.17 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 4,174.0 | 1,828.4 | 2.28 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 1,091.8 | 870.2 | 1.25 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 658.5 | 572.1 | 1.15 |
| random | 100000 | critical | 1% | parallel_hybrid | 4,872.6 | 2,944.4 | 1.65 |
| random | 100000 | distributed | 1% | parallel_hybrid | 5,151.4 | 3,114.0 | 1.65 |
| random | 100000 | localized | 1% | parallel_hybrid | 4,969.3 | 3,163.7 | 1.57 |
| random | 1000000 | critical | 0.01% | full recompute | 92,517.7 | 21,579.1 | 4.29 |
| random | 1000000 | distributed | 0.01% | full recompute | 91,913.8 | 21,668.6 | 4.24 |
| random | 1000000 | localized | 0.01% | full recompute | 92,633.8 | 21,684.4 | 4.27 |
| random | 1000000 | critical | 0.1% | full recompute | 93,019.9 | 21,753.1 | 4.28 |
| random | 1000000 | distributed | 0.1% | full recompute | 92,869.7 | 21,613.9 | 4.30 |
| random | 1000000 | localized | 0.1% | full recompute | 93,586.7 | 21,653.4 | 4.32 |
| random | 1000000 | critical | 1% | full recompute | 92,348.6 | 21,643.3 | 4.27 |
| random | 1000000 | distributed | 1% | full recompute | 92,707.6 | 21,753.0 | 4.26 |
| random | 1000000 | localized | 1% | full recompute | 93,569.2 | 21,679.2 | 4.32 |
| random | 1000000 | critical | 0.01% | full recompute | 54,476.2 | 12,012.2 | 4.54 |
| random | 1000000 | distributed | 0.01% | full recompute | 54,322.1 | 12,023.5 | 4.52 |
| random | 1000000 | localized | 0.01% | full recompute | 54,350.0 | 12,036.5 | 4.52 |
| random | 1000000 | critical | 0.1% | full recompute | 54,220.2 | 12,001.2 | 4.52 |
| random | 1000000 | distributed | 0.1% | full recompute | 54,386.6 | 11,960.7 | 4.55 |
| random | 1000000 | localized | 0.1% | full recompute | 54,250.2 | 12,020.4 | 4.51 |
| random | 1000000 | critical | 1% | full recompute | 54,236.6 | 11,976.4 | 4.53 |
| random | 1000000 | distributed | 1% | full recompute | 54,659.8 | 12,031.0 | 4.54 |
| random | 1000000 | localized | 1% | full recompute | 54,534.0 | 11,991.3 | 4.55 |
| random | 1000000 | critical | 0.01% | full recompute | 46,349.4 | 8,969.5 | 5.17 |
| random | 1000000 | distributed | 0.01% | full recompute | 46,236.9 | 8,904.2 | 5.19 |
| random | 1000000 | localized | 0.01% | full recompute | 46,587.1 | 8,978.9 | 5.19 |
| random | 1000000 | critical | 0.1% | full recompute | 46,280.0 | 8,952.5 | 5.17 |
| random | 1000000 | distributed | 0.1% | full recompute | 46,466.3 | 8,939.4 | 5.20 |
| random | 1000000 | localized | 0.1% | full recompute | 46,303.7 | 8,952.4 | 5.17 |
| random | 1000000 | critical | 1% | full recompute | 46,100.6 | 8,966.8 | 5.14 |
| random | 1000000 | distributed | 1% | full recompute | 46,338.8 | 8,957.3 | 5.17 |
| random | 1000000 | localized | 1% | full recompute | 46,215.5 | 8,957.9 | 5.16 |
| random | 1000000 | critical | 0.01% | full recompute | 171,263.9 | 47,161.7 | 3.63 |
| random | 1000000 | distributed | 0.01% | full recompute | 167,419.0 | 47,339.3 | 3.54 |
| random | 1000000 | localized | 0.01% | full recompute | 168,765.8 | 47,260.5 | 3.57 |
| random | 1000000 | critical | 0.1% | full recompute | 167,580.4 | 47,349.9 | 3.54 |
| random | 1000000 | distributed | 0.1% | full recompute | 168,742.3 | 47,343.1 | 3.56 |
| random | 1000000 | localized | 0.1% | full recompute | 168,925.3 | 47,293.9 | 3.57 |
| random | 1000000 | critical | 1% | full recompute | 168,905.1 | 47,285.7 | 3.57 |
| random | 1000000 | distributed | 1% | full recompute | 168,763.5 | 47,499.5 | 3.55 |
| random | 1000000 | localized | 1% | full recompute | 168,837.2 | 47,550.6 | 3.55 |
| random | 1000000 | critical | 0.01% | hybrid_buckets | 173,753.1 | 36,787.6 | 4.72 |
| random | 1000000 | distributed | 0.01% | hybrid_buckets | 2,140.9 | 1,604.2 | 1.33 |
| random | 1000000 | localized | 0.01% | hybrid_buckets | 1,223.4 | 971.9 | 1.26 |
| random | 1000000 | critical | 0.1% | hybrid_buckets | 210,966.0 | 51,914.0 | 4.06 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets | 54,184.7 | 27,618.3 | 1.96 |
| random | 1000000 | localized | 0.1% | hybrid_buckets | 20,371.3 | 11,805.1 | 1.73 |
| random | 1000000 | critical | 1% | hybrid_buckets | 289,290.1 | 81,139.7 | 3.57 |
| random | 1000000 | distributed | 1% | hybrid_buckets | 241,620.2 | 79,616.6 | 3.03 |
| random | 1000000 | localized | 1% | hybrid_buckets | 194,360.5 | 55,416.1 | 3.51 |
| random | 1000000 | critical | 0.01% | level_buckets | 353,482.5 | 127,821.0 | 2.77 |
| random | 1000000 | distributed | 0.01% | level_buckets | 2,144.3 | 1,610.1 | 1.33 |
| random | 1000000 | localized | 0.01% | level_buckets | 1,218.5 | 971.8 | 1.25 |
| random | 1000000 | critical | 0.1% | level_buckets | 389,426.8 | 147,392.1 | 2.64 |
| random | 1000000 | distributed | 0.1% | level_buckets | 54,178.4 | 27,333.8 | 1.98 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,390.9 | 11,768.2 | 1.73 |
| random | 1000000 | critical | 1% | level_buckets | 481,953.5 | 191,227.1 | 2.52 |
| random | 1000000 | distributed | 1% | level_buckets | 351,334.6 | 156,471.4 | 2.25 |
| random | 1000000 | localized | 1% | level_buckets | 366,685.8 | 148,313.5 | 2.47 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 220,382.7 | 101,291.7 | 2.18 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,143.6 | 1,618.2 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,219.9 | 967.3 | 1.26 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 240,394.8 | 114,757.6 | 2.09 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 40,914.3 | 21,708.5 | 1.88 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 16,032.9 | 9,649.9 | 1.66 |
| random | 1000000 | critical | 1% | parallel_buckets | 303,691.8 | 148,452.2 | 2.05 |
| random | 1000000 | distributed | 1% | parallel_buckets | 224,210.4 | 122,245.3 | 1.83 |
| random | 1000000 | localized | 1% | parallel_buckets | 237,178.6 | 116,331.9 | 2.04 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 135,363.1 | 69,203.2 | 1.96 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,149.5 | 1,615.3 | 1.33 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,225.6 | 968.1 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 146,840.2 | 77,505.4 | 1.89 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 32,244.1 | 17,751.7 | 1.82 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 14,440.4 | 8,757.6 | 1.65 |
| random | 1000000 | critical | 1% | parallel_buckets | 189,168.3 | 104,847.7 | 1.80 |
| random | 1000000 | distributed | 1% | parallel_buckets | 144,727.3 | 85,932.4 | 1.68 |
| random | 1000000 | localized | 1% | parallel_buckets | 148,584.6 | 83,163.4 | 1.79 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 106,800.8 | 57,531.8 | 1.86 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,185.6 | 1,615.9 | 1.35 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,222.1 | 974.7 | 1.25 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 116,371.2 | 64,292.9 | 1.81 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 27,970.3 | 16,500.4 | 1.70 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 13,540.0 | 8,509.9 | 1.59 |
| random | 1000000 | critical | 1% | parallel_buckets | 150,607.5 | 88,894.0 | 1.69 |
| random | 1000000 | distributed | 1% | parallel_buckets | 115,838.5 | 74,443.8 | 1.56 |
| random | 1000000 | localized | 1% | parallel_buckets | 120,606.2 | 72,192.8 | 1.67 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 95,818.1 | 21,273.0 | 4.50 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,185.5 | 1,612.9 | 1.36 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,221.1 | 965.3 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 122,254.3 | 32,947.5 | 3.71 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 41,301.7 | 21,895.6 | 1.89 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 15,901.9 | 9,819.9 | 1.62 |
| random | 1000000 | critical | 1% | parallel_hybrid | 174,964.4 | 57,394.8 | 3.05 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 149,181.2 | 57,253.7 | 2.61 |
| random | 1000000 | localized | 1% | parallel_hybrid | 113,702.1 | 38,485.7 | 2.95 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 57,486.7 | 13,430.3 | 4.28 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,198.9 | 1,619.5 | 1.36 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,228.0 | 965.0 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 74,974.2 | 21,742.8 | 3.45 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 32,511.3 | 17,644.0 | 1.84 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 14,302.7 | 8,715.4 | 1.64 |
| random | 1000000 | critical | 1% | parallel_hybrid | 109,127.4 | 41,147.2 | 2.65 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 95,780.5 | 42,477.1 | 2.25 |
| random | 1000000 | localized | 1% | parallel_hybrid | 74,196.9 | 29,174.7 | 2.54 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 47,879.2 | 10,900.1 | 4.39 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,193.3 | 1,627.1 | 1.35 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,226.6 | 964.3 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 62,948.6 | 18,076.2 | 3.48 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 27,989.4 | 16,416.2 | 1.70 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 13,569.3 | 8,567.5 | 1.58 |
| random | 1000000 | critical | 1% | parallel_hybrid | 91,549.0 | 35,901.4 | 2.55 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 82,159.8 | 37,638.5 | 2.18 |
| random | 1000000 | localized | 1% | parallel_hybrid | 64,276.6 | 26,259.7 | 2.45 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 3,479.9 | 1,567.3 | 2.22 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 3,517.1 | 1,563.4 | 2.25 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 3,562.9 | 1,582.1 | 2.25 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 3,464.4 | 1,567.4 | 2.21 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 3,475.1 | 1,562.8 | 2.22 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 3,523.5 | 1,565.9 | 2.25 |
| reconvergent | 100000 | critical | 1% | full recompute | 3,467.1 | 1,556.2 | 2.23 |
| reconvergent | 100000 | distributed | 1% | full recompute | 3,439.5 | 1,564.6 | 2.20 |
| reconvergent | 100000 | localized | 1% | full recompute | 3,457.6 | 1,563.3 | 2.21 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,038.6 | 1,006.1 | 2.03 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,065.4 | 1,000.2 | 2.06 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,104.3 | 997.6 | 2.11 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,025.1 | 1,009.1 | 2.01 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,072.8 | 990.3 | 2.09 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,064.2 | 996.9 | 2.07 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,014.9 | 995.4 | 2.02 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,024.4 | 993.9 | 2.04 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,040.6 | 1,000.4 | 2.04 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,052.4 | 1,017.2 | 2.02 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,076.1 | 1,005.7 | 2.06 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,068.9 | 999.8 | 2.07 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,041.3 | 1,017.2 | 2.01 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,060.1 | 1,000.0 | 2.06 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,066.6 | 1,007.5 | 2.05 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,038.0 | 1,003.4 | 2.03 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,043.7 | 1,009.0 | 2.03 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,049.2 | 1,004.8 | 2.04 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 6,120.9 | 2,757.6 | 2.22 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 6,213.3 | 2,750.4 | 2.26 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 6,162.4 | 2,764.2 | 2.23 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 6,166.0 | 2,751.0 | 2.24 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 6,154.9 | 2,756.6 | 2.23 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 6,161.2 | 2,770.4 | 2.22 |
| reconvergent | 100000 | critical | 1% | full recompute | 6,318.5 | 2,759.9 | 2.29 |
| reconvergent | 100000 | distributed | 1% | full recompute | 6,148.0 | 2,756.2 | 2.23 |
| reconvergent | 100000 | localized | 1% | full recompute | 6,142.4 | 2,750.0 | 2.23 |
| reconvergent | 100000 | critical | 0.01% | hybrid_buckets | 9,195.9 | 3,805.7 | 2.42 |
| reconvergent | 100000 | distributed | 0.01% | hybrid_buckets | 173.4 | 152.9 | 1.13 |
| reconvergent | 100000 | localized | 0.01% | hybrid_buckets | 113.4 | 102.9 | 1.10 |
| reconvergent | 100000 | critical | 0.1% | hybrid_buckets | 10,014.4 | 3,969.1 | 2.52 |
| reconvergent | 100000 | distributed | 0.1% | hybrid_buckets | 1,427.3 | 1,209.4 | 1.18 |
| reconvergent | 100000 | localized | 0.1% | hybrid_buckets | 1,702.2 | 1,082.0 | 1.57 |
| reconvergent | 100000 | critical | 1% | hybrid_buckets | 11,491.4 | 4,681.9 | 2.45 |
| reconvergent | 100000 | distributed | 1% | hybrid_buckets | 11,398.0 | 5,189.1 | 2.20 |
| reconvergent | 100000 | localized | 1% | hybrid_buckets | 6,912.8 | 3,257.1 | 2.12 |
| reconvergent | 100000 | critical | 0.01% | level_buckets | 16,656.4 | 8,871.5 | 1.88 |
| reconvergent | 100000 | distributed | 0.01% | level_buckets | 156.9 | 153.0 | 1.03 |
| reconvergent | 100000 | localized | 0.01% | level_buckets | 114.3 | 112.7 | 1.01 |
| reconvergent | 100000 | critical | 0.1% | level_buckets | 20,522.1 | 10,829.6 | 1.89 |
| reconvergent | 100000 | distributed | 0.1% | level_buckets | 1,389.2 | 1,238.0 | 1.12 |
| reconvergent | 100000 | localized | 0.1% | level_buckets | 1,492.4 | 975.8 | 1.53 |
| reconvergent | 100000 | critical | 1% | level_buckets | 23,259.7 | 12,332.9 | 1.89 |
| reconvergent | 100000 | distributed | 1% | level_buckets | 20,088.0 | 11,207.5 | 1.79 |
| reconvergent | 100000 | localized | 1% | level_buckets | 9,442.3 | 5,199.8 | 1.82 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 13,396.2 | 9,890.8 | 1.35 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 159.9 | 159.8 | 1.00 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 114.4 | 110.7 | 1.03 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 16,135.8 | 12,318.6 | 1.31 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,415.9 | 1,234.0 | 1.15 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,553.5 | 1,048.7 | 1.48 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 17,910.4 | 13,887.4 | 1.29 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 15,869.7 | 12,286.4 | 1.29 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 7,719.4 | 5,552.8 | 1.39 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,499.9 | 8,562.5 | 1.11 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 158.6 | 160.9 | 0.99 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 118.3 | 108.1 | 1.09 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 10,859.4 | 10,306.7 | 1.05 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,387.8 | 1,234.0 | 1.12 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,552.5 | 1,059.8 | 1.46 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,051.6 | 11,885.7 | 1.01 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,707.8 | 10,621.4 | 1.10 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 5,884.6 | 4,890.1 | 1.20 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,371.8 | 8,515.4 | 1.10 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 158.2 | 159.8 | 0.99 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 112.9 | 107.5 | 1.05 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 11,061.6 | 10,353.5 | 1.07 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,393.5 | 1,236.7 | 1.13 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,558.3 | 1,065.2 | 1.46 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,157.0 | 11,856.9 | 1.03 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,634.8 | 10,656.9 | 1.09 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 5,957.2 | 4,857.6 | 1.23 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 5,491.1 | 2,318.8 | 2.37 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 156.3 | 151.8 | 1.03 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 113.0 | 103.4 | 1.09 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 5,993.9 | 2,530.3 | 2.37 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,378.5 | 1,276.9 | 1.08 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,668.9 | 876.6 | 1.90 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 6,969.7 | 3,241.4 | 2.15 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 7,254.0 | 3,602.3 | 2.01 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 4,500.6 | 2,084.4 | 2.16 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 3,362.1 | 1,467.5 | 2.29 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 157.7 | 150.9 | 1.05 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 113.5 | 103.8 | 1.09 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,745.2 | 1,700.1 | 2.20 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,374.1 | 1,186.9 | 1.16 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,385.0 | 723.4 | 1.91 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,523.5 | 2,438.6 | 1.85 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,781.8 | 2,700.0 | 1.77 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,966.1 | 1,559.1 | 1.90 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 3,323.1 | 1,503.4 | 2.21 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 157.0 | 150.1 | 1.05 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 112.5 | 102.7 | 1.09 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,715.3 | 1,738.7 | 2.14 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,381.9 | 1,203.0 | 1.15 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,502.4 | 754.6 | 1.99 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,487.7 | 2,462.2 | 1.82 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,680.7 | 2,723.8 | 1.72 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,962.4 | 1,550.5 | 1.91 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 82,916.1 | 15,880.6 | 5.22 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 83,017.8 | 16,067.0 | 5.17 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 83,124.7 | 15,694.2 | 5.30 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 83,257.7 | 15,789.7 | 5.27 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 83,058.2 | 15,799.8 | 5.26 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 83,262.5 | 15,779.5 | 5.28 |
| reconvergent | 1000000 | critical | 1% | full recompute | 82,835.9 | 15,740.5 | 5.26 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 83,789.2 | 15,726.5 | 5.33 |
| reconvergent | 1000000 | localized | 1% | full recompute | 84,533.6 | 15,792.3 | 5.35 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 48,151.9 | 8,998.0 | 5.35 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 48,184.5 | 9,126.5 | 5.28 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 47,529.7 | 9,145.2 | 5.20 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 47,824.1 | 9,105.7 | 5.25 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 47,945.9 | 9,062.9 | 5.29 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 48,510.3 | 9,148.4 | 5.30 |
| reconvergent | 1000000 | critical | 1% | full recompute | 48,841.0 | 9,100.3 | 5.37 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 48,659.7 | 9,070.4 | 5.36 |
| reconvergent | 1000000 | localized | 1% | full recompute | 48,077.2 | 9,151.2 | 5.25 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 41,449.8 | 7,315.6 | 5.67 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 41,621.5 | 7,356.5 | 5.66 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 41,392.0 | 7,354.0 | 5.63 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 41,525.4 | 7,342.0 | 5.66 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 41,448.4 | 7,348.8 | 5.64 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 41,424.9 | 7,332.4 | 5.65 |
| reconvergent | 1000000 | critical | 1% | full recompute | 41,490.2 | 7,342.1 | 5.65 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 41,442.6 | 7,341.0 | 5.65 |
| reconvergent | 1000000 | localized | 1% | full recompute | 41,407.9 | 7,346.2 | 5.64 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 153,870.5 | 32,787.2 | 4.69 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 154,785.6 | 33,371.5 | 4.64 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 153,549.0 | 32,760.8 | 4.69 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 153,690.9 | 32,778.9 | 4.69 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 153,921.9 | 32,623.9 | 4.72 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 153,837.4 | 32,579.5 | 4.72 |
| reconvergent | 1000000 | critical | 1% | full recompute | 154,189.0 | 32,609.7 | 4.73 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 153,646.8 | 33,304.1 | 4.61 |
| reconvergent | 1000000 | localized | 1% | full recompute | 153,961.5 | 33,284.8 | 4.63 |
| reconvergent | 1000000 | critical | 0.01% | hybrid_buckets | 219,660.1 | 46,868.1 | 4.69 |
| reconvergent | 1000000 | distributed | 0.01% | hybrid_buckets | 2,644.1 | 1,851.4 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | hybrid_buckets | 3,883.1 | 1,944.9 | 2.00 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets | 245,789.9 | 48,474.2 | 5.07 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets | 116,518.3 | 33,874.5 | 3.44 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets | 33,046.2 | 13,624.1 | 2.43 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets | 272,282.4 | 61,856.6 | 4.40 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets | 267,087.1 | 72,093.8 | 3.70 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets | 169,429.0 | 46,840.4 | 3.62 |
| reconvergent | 1000000 | critical | 0.01% | level_buckets | 446,182.6 | 122,582.5 | 3.64 |
| reconvergent | 1000000 | distributed | 0.01% | level_buckets | 2,653.3 | 1,853.1 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | level_buckets | 3,873.8 | 1,938.3 | 2.00 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 630,318.6 | 163,874.4 | 3.85 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 117,184.0 | 39,440.9 | 2.97 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 33,001.8 | 13,631.1 | 2.42 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 729,601.6 | 193,731.1 | 3.77 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 558,785.4 | 171,462.2 | 3.26 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 291,578.4 | 92,745.7 | 3.14 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 269,894.3 | 97,967.0 | 2.75 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,642.9 | 1,825.4 | 1.45 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,241.0 | 1,757.5 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 342,914.9 | 124,027.0 | 2.76 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 82,786.1 | 33,698.5 | 2.46 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 24,254.6 | 11,824.9 | 2.05 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 382,034.3 | 147,969.1 | 2.58 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 337,343.9 | 135,114.9 | 2.50 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 182,311.2 | 73,886.7 | 2.47 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 162,057.6 | 71,033.9 | 2.28 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,653.8 | 1,813.0 | 1.46 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,244.2 | 1,745.4 | 1.86 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 197,229.3 | 87,382.7 | 2.26 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 54,846.3 | 26,167.0 | 2.10 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 17,355.8 | 9,350.1 | 1.86 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 230,111.9 | 108,462.1 | 2.12 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 207,839.8 | 101,158.0 | 2.05 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 117,431.4 | 57,838.4 | 2.03 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 120,841.1 | 66,769.0 | 1.81 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,656.7 | 1,805.3 | 1.47 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,268.8 | 1,762.6 | 1.85 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 148,724.5 | 82,838.4 | 1.80 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 43,405.3 | 23,861.8 | 1.82 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 15,219.1 | 8,796.6 | 1.73 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 176,011.7 | 103,023.9 | 1.71 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 158,630.8 | 95,370.8 | 1.66 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 91,214.6 | 54,656.9 | 1.67 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 122,304.9 | 26,541.2 | 4.61 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,658.6 | 1,814.1 | 1.47 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,254.2 | 1,737.1 | 1.87 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 135,780.1 | 27,670.5 | 4.91 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 76,625.0 | 25,897.9 | 2.96 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 24,250.0 | 11,622.1 | 2.09 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 155,994.9 | 41,939.0 | 3.72 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 155,128.8 | 47,450.2 | 3.27 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 101,997.7 | 31,764.8 | 3.21 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 71,729.8 | 15,647.4 | 4.58 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,658.4 | 1,800.6 | 1.48 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,230.5 | 1,755.0 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 79,801.6 | 16,896.9 | 4.72 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 50,415.1 | 19,735.8 | 2.55 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 17,221.4 | 9,323.1 | 1.85 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 98,265.2 | 31,703.1 | 3.10 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 97,427.2 | 34,963.6 | 2.79 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 66,617.4 | 23,692.1 | 2.81 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 58,003.2 | 12,269.3 | 4.73 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,655.7 | 1,807.1 | 1.47 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,226.9 | 1,742.4 | 1.85 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 64,636.2 | 13,530.8 | 4.78 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 41,854.6 | 17,871.5 | 2.34 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 15,191.5 | 8,797.9 | 1.73 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 82,527.1 | 28,374.0 | 2.91 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 81,823.7 | 30,843.9 | 2.65 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 56,590.3 | 21,071.2 | 2.69 |

## Experiment G — parallel incremental update

parallel_buckets on a spin-barrier pool. vs serial = level_buckets / parallel_buckets; vs best full = fastest full recompute (serial, or parallel at the same thread count) / parallel_buckets (> 1: updating incrementally is faster than recomputing everything).

| topology | nodes | repr | dist | ratio | evaluated | threads | level_buckets µs | parallel_buckets µs | best full µs | vs serial | vs best full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 106506 | 2 | 12,559.8 | 7,343.6 | 3,396.5 | 1.71 | 0.46 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 4 | 12,559.8 | 4,582.1 | 2,009.5 | 2.74 | 0.44 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 6 | 12,559.8 | 4,570.1 | 2,030.1 | 2.75 | 0.44 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 2 | 19,568.9 | 11,110.0 | 3,332.5 | 1.76 | 0.30 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 4 | 19,568.9 | 6,685.1 | 2,024.5 | 2.93 | 0.30 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 6 | 19,568.9 | 6,845.8 | 2,061.5 | 2.86 | 0.30 |
| layered | 100000 | csr | critical | 1% | 188588 | 2 | 21,919.9 | 12,937.5 | 3,365.3 | 1.69 | 0.26 |
| layered | 100000 | csr | critical | 1% | 188588 | 4 | 21,919.9 | 7,849.7 | 2,015.2 | 2.79 | 0.26 |
| layered | 100000 | csr | critical | 1% | 188588 | 6 | 21,919.9 | 7,976.4 | 2,031.3 | 2.75 | 0.25 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 2 | 91.11 | 92.52 | 3,452.7 | 0.98 | 37.32 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 4 | 91.11 | 96.04 | 2,054.6 | 0.95 | 21.39 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 6 | 91.11 | 93.84 | 2,064.0 | 0.97 | 21.99 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 2 | 2,532.9 | 2,183.1 | 3,414.4 | 1.16 | 1.56 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 4 | 2,532.9 | 2,104.8 | 2,023.9 | 1.20 | 0.96 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 6 | 2,532.9 | 2,094.1 | 2,036.6 | 1.21 | 0.97 |
| layered | 100000 | csr | distributed | 1% | 145196 | 2 | 16,772.0 | 10,126.8 | 3,392.1 | 1.66 | 0.33 |
| layered | 100000 | csr | distributed | 1% | 145196 | 4 | 16,772.0 | 7,080.0 | 2,047.6 | 2.37 | 0.29 |
| layered | 100000 | csr | distributed | 1% | 145196 | 6 | 16,772.0 | 7,060.5 | 2,029.1 | 2.38 | 0.29 |
| layered | 100000 | csr | localized | 0.01% | 668 | 2 | 97.48 | 98.98 | 3,458.8 | 0.98 | 34.94 |
| layered | 100000 | csr | localized | 0.01% | 668 | 4 | 97.48 | 99.81 | 2,044.3 | 0.98 | 20.48 |
| layered | 100000 | csr | localized | 0.01% | 668 | 6 | 97.48 | 98.72 | 2,049.1 | 0.99 | 20.76 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 2 | 829.6 | 760.4 | 3,421.3 | 1.09 | 4.50 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 4 | 829.6 | 757.5 | 2,044.1 | 1.10 | 2.70 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 6 | 829.6 | 810.5 | 2,079.3 | 1.02 | 2.57 |
| layered | 100000 | csr | localized | 1% | 76011 | 2 | 9,708.3 | 6,116.9 | 3,397.4 | 1.59 | 0.56 |
| layered | 100000 | csr | localized | 1% | 76011 | 4 | 9,708.3 | 3,972.7 | 2,034.7 | 2.44 | 0.51 |
| layered | 100000 | csr | localized | 1% | 76011 | 6 | 9,708.3 | 3,960.3 | 2,130.8 | 2.45 | 0.54 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 2 | 6,142.0 | 5,883.3 | 1,721.3 | 1.04 | 0.29 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 4 | 6,142.0 | 5,360.3 | 1,392.7 | 1.15 | 0.26 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 6 | 6,142.0 | 5,475.6 | 1,390.1 | 1.12 | 0.25 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 2 | 9,805.4 | 9,347.9 | 1,712.2 | 1.05 | 0.18 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 4 | 9,805.4 | 8,012.1 | 1,362.5 | 1.22 | 0.17 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 6 | 9,805.4 | 8,233.7 | 1,391.5 | 1.19 | 0.17 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 2 | 11,369.7 | 11,261.0 | 1,741.6 | 1.01 | 0.15 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 4 | 11,369.7 | 9,858.0 | 1,376.1 | 1.15 | 0.14 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 6 | 11,369.7 | 10,032.4 | 1,397.6 | 1.13 | 0.14 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 2 | 95.79 | 99.89 | 1,756.0 | 0.96 | 17.58 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 4 | 95.79 | 100.7 | 1,365.0 | 0.95 | 13.56 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 6 | 95.79 | 100.2 | 1,382.4 | 0.96 | 13.80 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 2 | 1,714.1 | 1,730.4 | 1,724.3 | 0.99 | 1.00 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 4 | 1,714.1 | 1,697.4 | 1,377.3 | 1.01 | 0.81 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 6 | 1,714.1 | 1,698.7 | 1,375.4 | 1.01 | 0.81 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 2 | 9,254.6 | 8,606.9 | 1,731.8 | 1.08 | 0.20 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 4 | 9,254.6 | 7,314.7 | 1,380.8 | 1.27 | 0.19 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 6 | 9,254.6 | 7,398.0 | 1,380.1 | 1.25 | 0.19 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 2 | 84.32 | 88.30 | 1,757.1 | 0.95 | 19.90 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 4 | 84.32 | 89.71 | 1,359.9 | 0.94 | 15.16 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 6 | 84.32 | 87.95 | 1,383.1 | 0.96 | 15.73 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 2 | 522.5 | 504.6 | 1,719.4 | 1.04 | 3.41 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 4 | 522.5 | 511.2 | 1,368.8 | 1.02 | 2.68 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 6 | 522.5 | 514.9 | 1,378.2 | 1.01 | 2.68 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 2 | 4,935.7 | 4,518.0 | 1,724.7 | 1.09 | 0.38 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 4 | 4,935.7 | 3,809.7 | 1,384.6 | 1.30 | 0.36 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 6 | 4,935.7 | 3,810.8 | 1,366.6 | 1.30 | 0.36 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 2 | 489,065.3 | 199,512.9 | 82,421.1 | 2.45 | 0.41 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 4 | 489,065.3 | 113,592.1 | 48,283.3 | 4.31 | 0.43 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 6 | 489,065.3 | 85,831.7 | 41,574.5 | 5.70 | 0.48 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 2 | 638,808.5 | 250,374.3 | 83,677.0 | 2.55 | 0.33 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 4 | 638,808.5 | 142,157.8 | 48,438.0 | 4.49 | 0.34 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 6 | 638,808.5 | 108,773.1 | 41,660.1 | 5.87 | 0.38 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 2 | 723,632.9 | 290,056.8 | 83,605.4 | 2.49 | 0.29 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 4 | 723,632.9 | 170,046.9 | 48,497.6 | 4.26 | 0.29 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 6 | 723,632.9 | 135,244.7 | 41,592.4 | 5.35 | 0.31 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 2 | 7,329.4 | 6,022.8 | 84,080.9 | 1.22 | 13.96 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 4 | 7,329.4 | 5,893.8 | 48,165.2 | 1.24 | 8.17 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 6 | 7,329.4 | 5,896.5 | 41,684.8 | 1.24 | 7.07 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 2 | 72,932.7 | 31,652.1 | 84,703.1 | 2.30 | 2.68 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 4 | 72,932.7 | 19,679.9 | 48,104.7 | 3.71 | 2.44 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 6 | 72,932.7 | 16,780.0 | 41,643.4 | 4.35 | 2.48 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 2 | 574,264.7 | 247,587.2 | 82,460.7 | 2.32 | 0.33 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 4 | 574,264.7 | 148,413.1 | 48,292.6 | 3.87 | 0.33 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 6 | 574,264.7 | 115,438.8 | 41,564.9 | 4.97 | 0.36 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 2 | 2,971.7 | 2,163.7 | 83,279.1 | 1.37 | 38.49 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 4 | 2,971.7 | 2,130.6 | 48,439.4 | 1.39 | 22.74 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 6 | 2,971.7 | 2,145.7 | 41,593.7 | 1.38 | 19.38 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 2 | 41,335.3 | 18,179.1 | 82,968.4 | 2.27 | 4.56 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 4 | 41,335.3 | 11,637.0 | 48,481.1 | 3.55 | 4.17 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 6 | 41,335.3 | 9,577.2 | 41,610.6 | 4.32 | 4.34 |
| layered | 1000000 | csr | localized | 1% | 936536 | 2 | 340,098.9 | 153,801.5 | 83,034.8 | 2.21 | 0.54 |
| layered | 1000000 | csr | localized | 1% | 936536 | 4 | 340,098.9 | 93,596.0 | 48,233.5 | 3.63 | 0.52 |
| layered | 1000000 | csr | localized | 1% | 936536 | 6 | 340,098.9 | 73,249.0 | 41,625.5 | 4.64 | 0.57 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 2 | 124,320.7 | 73,949.7 | 14,269.2 | 1.68 | 0.19 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 4 | 124,320.7 | 47,157.2 | 8,569.7 | 2.64 | 0.18 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 6 | 124,320.7 | 42,941.7 | 6,962.7 | 2.90 | 0.16 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 2 | 148,828.4 | 91,005.9 | 14,251.4 | 1.64 | 0.16 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 4 | 148,828.4 | 55,900.3 | 8,577.7 | 2.66 | 0.15 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 6 | 148,828.4 | 53,611.0 | 6,974.3 | 2.78 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 2 | 176,620.5 | 113,438.2 | 14,273.2 | 1.56 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 4 | 176,620.5 | 75,373.5 | 8,548.3 | 2.34 | 0.11 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 6 | 176,620.5 | 72,704.7 | 6,969.7 | 2.43 | 0.10 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 2 | 3,953.4 | 3,545.0 | 14,271.1 | 1.12 | 4.03 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 4 | 3,953.4 | 3,464.9 | 8,565.0 | 1.14 | 2.47 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 6 | 3,953.4 | 3,464.5 | 6,959.4 | 1.14 | 2.01 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 2 | 28,071.9 | 17,595.8 | 14,267.6 | 1.60 | 0.81 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 4 | 28,071.9 | 11,926.0 | 8,553.4 | 2.35 | 0.72 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 6 | 28,071.9 | 10,712.5 | 6,968.3 | 2.62 | 0.65 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 2 | 165,285.7 | 106,092.4 | 14,277.8 | 1.56 | 0.13 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 4 | 165,285.7 | 70,300.9 | 8,552.5 | 2.35 | 0.12 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 6 | 165,285.7 | 66,467.6 | 6,975.5 | 2.49 | 0.10 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 2 | 1,480.8 | 1,203.0 | 14,242.8 | 1.23 | 11.84 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 4 | 1,480.8 | 1,191.0 | 8,545.7 | 1.24 | 7.18 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 6 | 1,480.8 | 1,187.7 | 6,972.9 | 1.25 | 5.87 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 2 | 15,324.1 | 9,604.7 | 14,233.7 | 1.60 | 1.48 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 4 | 15,324.1 | 6,638.8 | 8,552.7 | 2.31 | 1.29 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 6 | 15,324.1 | 5,783.6 | 6,939.8 | 2.65 | 1.20 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 2 | 96,006.1 | 62,434.2 | 14,257.8 | 1.54 | 0.23 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 4 | 96,006.1 | 41,280.5 | 8,538.3 | 2.33 | 0.21 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 6 | 96,006.1 | 36,812.8 | 6,965.1 | 2.61 | 0.19 |
| random | 100000 | csr | critical | 0.01% | 102974 | 2 | 12,681.7 | 10,403.5 | 3,871.2 | 1.22 | 0.37 |
| random | 100000 | csr | critical | 0.01% | 102974 | 4 | 12,681.7 | 7,727.6 | 2,422.0 | 1.64 | 0.31 |
| random | 100000 | csr | critical | 0.01% | 102974 | 6 | 12,681.7 | 6,967.3 | 1,982.8 | 1.82 | 0.28 |
| random | 100000 | csr | critical | 0.1% | 109518 | 2 | 13,689.7 | 11,331.6 | 3,886.9 | 1.21 | 0.34 |
| random | 100000 | csr | critical | 0.1% | 109518 | 4 | 13,689.7 | 8,426.5 | 2,393.2 | 1.62 | 0.28 |
| random | 100000 | csr | critical | 0.1% | 109518 | 6 | 13,689.7 | 7,776.9 | 1,987.6 | 1.76 | 0.26 |
| random | 100000 | csr | critical | 1% | 131247 | 2 | 17,346.4 | 14,011.9 | 3,842.8 | 1.24 | 0.27 |
| random | 100000 | csr | critical | 1% | 131247 | 4 | 17,346.4 | 10,453.9 | 2,435.3 | 1.66 | 0.23 |
| random | 100000 | csr | critical | 1% | 131247 | 6 | 17,346.4 | 9,526.1 | 1,989.0 | 1.82 | 0.21 |
| random | 100000 | csr | distributed | 0.01% | 182 | 2 | 47.94 | 48.62 | 3,890.8 | 0.99 | 80.03 |
| random | 100000 | csr | distributed | 0.01% | 182 | 4 | 47.94 | 48.75 | 2,432.3 | 0.98 | 49.90 |
| random | 100000 | csr | distributed | 0.01% | 182 | 6 | 47.94 | 49.23 | 2,042.2 | 0.97 | 41.49 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 2 | 928.5 | 938.0 | 3,938.2 | 0.99 | 4.20 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 4 | 928.5 | 1,080.0 | 2,487.9 | 0.86 | 2.30 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 6 | 928.5 | 939.1 | 2,041.0 | 0.99 | 2.17 |
| random | 100000 | csr | distributed | 1% | 77330 | 2 | 10,185.1 | 8,623.1 | 3,892.6 | 1.18 | 0.45 |
| random | 100000 | csr | distributed | 1% | 77330 | 4 | 10,185.1 | 6,989.3 | 2,409.7 | 1.46 | 0.34 |
| random | 100000 | csr | distributed | 1% | 77330 | 6 | 10,185.1 | 6,669.3 | 1,991.9 | 1.53 | 0.30 |
| random | 100000 | csr | localized | 0.01% | 2133 | 2 | 268.3 | 273.2 | 3,894.4 | 0.98 | 14.25 |
| random | 100000 | csr | localized | 0.01% | 2133 | 4 | 268.3 | 272.8 | 2,462.8 | 0.98 | 9.03 |
| random | 100000 | csr | localized | 0.01% | 2133 | 6 | 268.3 | 271.9 | 2,039.9 | 0.99 | 7.50 |
| random | 100000 | csr | localized | 0.1% | 4293 | 2 | 653.5 | 669.3 | 3,891.4 | 0.98 | 5.81 |
| random | 100000 | csr | localized | 0.1% | 4293 | 4 | 653.5 | 670.0 | 2,479.9 | 0.98 | 3.70 |
| random | 100000 | csr | localized | 0.1% | 4293 | 6 | 653.5 | 669.4 | 2,049.0 | 0.98 | 3.06 |
| random | 100000 | csr | localized | 1% | 52087 | 2 | 6,198.8 | 5,766.7 | 3,820.6 | 1.07 | 0.66 |
| random | 100000 | csr | localized | 1% | 52087 | 4 | 6,198.8 | 5,041.9 | 2,382.7 | 1.23 | 0.47 |
| random | 100000 | csr | localized | 1% | 52087 | 6 | 6,198.8 | 4,773.5 | 1,983.5 | 1.30 | 0.42 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 2 | 9,254.2 | 7,940.6 | 2,056.2 | 1.17 | 0.26 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 4 | 9,254.2 | 6,558.0 | 1,230.3 | 1.41 | 0.19 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 6 | 9,254.2 | 6,094.7 | 981.8 | 1.52 | 0.16 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 2 | 10,029.8 | 8,700.0 | 2,048.8 | 1.15 | 0.24 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 4 | 10,029.8 | 7,090.8 | 1,220.3 | 1.41 | 0.17 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 6 | 10,029.8 | 6,686.9 | 967.5 | 1.50 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 2 | 12,585.7 | 10,736.3 | 2,043.7 | 1.17 | 0.19 |
| random | 100000 | csr_level | critical | 1% | 131247 | 4 | 12,585.7 | 8,677.0 | 1,218.0 | 1.45 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 6 | 12,585.7 | 8,248.7 | 967.1 | 1.53 | 0.12 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 2 | 50.07 | 50.67 | 2,055.0 | 0.99 | 40.56 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 4 | 50.07 | 51.34 | 1,224.9 | 0.98 | 23.86 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 6 | 50.07 | 53.43 | 983.4 | 0.94 | 18.41 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 2 | 885.0 | 897.3 | 2,081.0 | 0.99 | 2.32 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 4 | 885.0 | 894.5 | 1,223.3 | 0.99 | 1.37 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 6 | 885.0 | 887.9 | 976.8 | 1.00 | 1.10 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 2 | 7,738.4 | 6,566.8 | 2,051.3 | 1.18 | 0.31 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 4 | 7,738.4 | 5,680.9 | 1,221.3 | 1.36 | 0.21 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 6 | 7,738.4 | 5,441.5 | 1,101.0 | 1.42 | 0.20 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 2 | 234.9 | 237.7 | 2,063.8 | 0.99 | 8.68 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 4 | 234.9 | 241.4 | 1,231.7 | 0.97 | 5.10 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 6 | 234.9 | 241.4 | 984.0 | 0.97 | 4.08 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 2 | 576.6 | 601.9 | 2,065.5 | 0.96 | 3.43 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 4 | 576.6 | 595.9 | 1,229.7 | 0.97 | 2.06 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 6 | 576.6 | 589.4 | 987.7 | 0.98 | 1.68 |
| random | 100000 | csr_level | localized | 1% | 52087 | 2 | 4,971.8 | 4,483.5 | 2,060.1 | 1.11 | 0.46 |
| random | 100000 | csr_level | localized | 1% | 52087 | 4 | 4,971.8 | 3,965.3 | 1,221.3 | 1.25 | 0.31 |
| random | 100000 | csr_level | localized | 1% | 52087 | 6 | 4,971.8 | 3,805.2 | 977.0 | 1.31 | 0.26 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 2 | 353,482.5 | 220,382.7 | 92,517.7 | 1.60 | 0.42 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 4 | 353,482.5 | 135,363.1 | 54,476.2 | 2.61 | 0.40 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 6 | 353,482.5 | 106,800.8 | 46,349.4 | 3.31 | 0.43 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 2 | 389,426.8 | 240,394.8 | 93,019.9 | 1.62 | 0.39 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 4 | 389,426.8 | 146,840.2 | 54,220.2 | 2.65 | 0.37 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 6 | 389,426.8 | 116,371.2 | 46,280.0 | 3.35 | 0.40 |
| random | 1000000 | csr | critical | 1% | 1338564 | 2 | 481,953.5 | 303,691.8 | 92,348.6 | 1.59 | 0.30 |
| random | 1000000 | csr | critical | 1% | 1338564 | 4 | 481,953.5 | 189,168.3 | 54,236.6 | 2.55 | 0.29 |
| random | 1000000 | csr | critical | 1% | 1338564 | 6 | 481,953.5 | 150,607.5 | 46,100.6 | 3.20 | 0.31 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 2 | 2,144.3 | 2,143.6 | 91,913.8 | 1.00 | 42.88 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 4 | 2,144.3 | 2,149.5 | 54,322.1 | 1.00 | 25.27 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 6 | 2,144.3 | 2,185.6 | 46,236.9 | 0.98 | 21.16 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 2 | 54,178.4 | 40,914.3 | 92,869.7 | 1.32 | 2.27 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 4 | 54,178.4 | 32,244.1 | 54,386.6 | 1.68 | 1.69 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 6 | 54,178.4 | 27,970.3 | 46,466.3 | 1.94 | 1.66 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 2 | 351,334.6 | 224,210.4 | 92,707.6 | 1.57 | 0.41 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 4 | 351,334.6 | 144,727.3 | 54,659.8 | 2.43 | 0.38 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 6 | 351,334.6 | 115,838.5 | 46,338.8 | 3.03 | 0.40 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 2 | 1,218.5 | 1,219.9 | 92,633.8 | 1.00 | 75.94 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 4 | 1,218.5 | 1,225.6 | 54,350.0 | 0.99 | 44.34 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 6 | 1,218.5 | 1,222.1 | 46,587.1 | 1.00 | 38.12 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 2 | 20,390.9 | 16,032.9 | 93,586.7 | 1.27 | 5.84 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 4 | 20,390.9 | 14,440.4 | 54,250.2 | 1.41 | 3.76 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 6 | 20,390.9 | 13,540.0 | 46,303.7 | 1.51 | 3.42 |
| random | 1000000 | csr | localized | 1% | 1049201 | 2 | 366,685.8 | 237,178.6 | 93,569.2 | 1.55 | 0.39 |
| random | 1000000 | csr | localized | 1% | 1049201 | 4 | 366,685.8 | 148,584.6 | 54,534.0 | 2.47 | 0.37 |
| random | 1000000 | csr | localized | 1% | 1049201 | 6 | 366,685.8 | 120,606.2 | 46,215.5 | 3.04 | 0.38 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 2 | 127,821.0 | 101,291.7 | 21,579.1 | 1.26 | 0.21 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 4 | 127,821.0 | 69,203.2 | 12,012.2 | 1.85 | 0.17 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 6 | 127,821.0 | 57,531.8 | 8,969.5 | 2.22 | 0.16 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 2 | 147,392.1 | 114,757.6 | 21,753.1 | 1.28 | 0.19 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 4 | 147,392.1 | 77,505.4 | 12,001.2 | 1.90 | 0.15 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 6 | 147,392.1 | 64,292.9 | 8,952.5 | 2.29 | 0.14 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 2 | 191,227.1 | 148,452.2 | 21,643.3 | 1.29 | 0.15 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 4 | 191,227.1 | 104,847.7 | 11,976.4 | 1.82 | 0.11 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 6 | 191,227.1 | 88,894.0 | 8,966.8 | 2.15 | 0.10 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 2 | 1,610.1 | 1,618.2 | 21,668.6 | 0.99 | 13.39 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 4 | 1,610.1 | 1,615.3 | 12,023.5 | 1.00 | 7.44 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 6 | 1,610.1 | 1,615.9 | 8,904.2 | 1.00 | 5.51 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 2 | 27,333.8 | 21,708.5 | 21,613.9 | 1.26 | 1.00 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 4 | 27,333.8 | 17,751.7 | 11,960.7 | 1.54 | 0.67 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 6 | 27,333.8 | 16,500.4 | 8,939.4 | 1.66 | 0.54 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 2 | 156,471.4 | 122,245.3 | 21,753.0 | 1.28 | 0.18 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 4 | 156,471.4 | 85,932.4 | 12,031.0 | 1.82 | 0.14 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 6 | 156,471.4 | 74,443.8 | 8,957.3 | 2.10 | 0.12 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 2 | 971.8 | 967.3 | 21,684.4 | 1.00 | 22.42 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 4 | 971.8 | 968.1 | 12,036.5 | 1.00 | 12.43 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 6 | 971.8 | 974.7 | 8,978.9 | 1.00 | 9.21 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 2 | 11,768.2 | 9,649.9 | 21,653.4 | 1.22 | 2.24 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 4 | 11,768.2 | 8,757.6 | 12,020.4 | 1.34 | 1.37 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 6 | 11,768.2 | 8,509.9 | 8,952.4 | 1.38 | 1.05 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 2 | 148,313.5 | 116,331.9 | 21,679.2 | 1.27 | 0.19 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 4 | 148,313.5 | 83,163.4 | 11,991.3 | 1.78 | 0.14 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 6 | 148,313.5 | 72,192.8 | 8,957.9 | 2.05 | 0.12 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 2 | 16,656.4 | 13,396.2 | 3,479.9 | 1.24 | 0.26 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 4 | 16,656.4 | 9,499.9 | 2,038.6 | 1.75 | 0.21 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 6 | 16,656.4 | 9,371.8 | 2,052.4 | 1.78 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 2 | 20,522.1 | 16,135.8 | 3,464.4 | 1.27 | 0.21 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 4 | 20,522.1 | 10,859.4 | 2,025.1 | 1.89 | 0.19 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 6 | 20,522.1 | 11,061.6 | 2,041.3 | 1.86 | 0.18 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 2 | 23,259.7 | 17,910.4 | 3,467.1 | 1.30 | 0.19 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 4 | 23,259.7 | 12,051.6 | 2,014.9 | 1.93 | 0.17 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 6 | 23,259.7 | 12,157.0 | 2,038.0 | 1.91 | 0.17 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 2 | 156.9 | 159.9 | 3,517.1 | 0.98 | 21.99 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 4 | 156.9 | 158.6 | 2,065.4 | 0.99 | 13.02 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 6 | 156.9 | 158.2 | 2,076.1 | 0.99 | 13.13 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 2 | 1,389.2 | 1,415.9 | 3,475.1 | 0.98 | 2.45 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 4 | 1,389.2 | 1,387.8 | 2,072.8 | 1.00 | 1.49 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 6 | 1,389.2 | 1,393.5 | 2,060.1 | 1.00 | 1.48 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 2 | 20,088.0 | 15,869.7 | 3,439.5 | 1.27 | 0.22 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 4 | 20,088.0 | 11,707.8 | 2,024.4 | 1.72 | 0.17 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 6 | 20,088.0 | 11,634.8 | 2,043.7 | 1.73 | 0.18 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 2 | 114.3 | 114.4 | 3,562.9 | 1.00 | 31.15 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 4 | 114.3 | 118.3 | 2,104.3 | 0.97 | 17.79 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 6 | 114.3 | 112.9 | 2,068.9 | 1.01 | 18.32 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 2 | 1,492.4 | 1,553.5 | 3,523.5 | 0.96 | 2.27 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 4 | 1,492.4 | 1,552.5 | 2,064.2 | 0.96 | 1.33 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 6 | 1,492.4 | 1,558.3 | 2,066.6 | 0.96 | 1.33 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 2 | 9,442.3 | 7,719.4 | 3,457.6 | 1.22 | 0.45 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 4 | 9,442.3 | 5,884.6 | 2,040.6 | 1.60 | 0.35 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 6 | 9,442.3 | 5,957.2 | 2,049.2 | 1.59 | 0.34 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 2 | 8,871.5 | 9,890.8 | 1,567.3 | 0.90 | 0.16 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 4 | 8,871.5 | 8,562.5 | 1,006.1 | 1.04 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 6 | 8,871.5 | 8,515.4 | 1,017.2 | 1.04 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 2 | 10,829.6 | 12,318.6 | 1,567.4 | 0.88 | 0.13 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 4 | 10,829.6 | 10,306.7 | 1,009.1 | 1.05 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 6 | 10,829.6 | 10,353.5 | 1,017.2 | 1.05 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 2 | 12,332.9 | 13,887.4 | 1,556.2 | 0.89 | 0.11 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 4 | 12,332.9 | 11,885.7 | 995.4 | 1.04 | 0.08 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 6 | 12,332.9 | 11,856.9 | 1,003.4 | 1.04 | 0.08 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 2 | 153.0 | 159.8 | 1,563.4 | 0.96 | 9.78 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 4 | 153.0 | 160.9 | 1,000.2 | 0.95 | 6.22 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 6 | 153.0 | 159.8 | 1,005.7 | 0.96 | 6.29 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 2 | 1,238.0 | 1,234.0 | 1,562.8 | 1.00 | 1.27 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 4 | 1,238.0 | 1,234.0 | 990.3 | 1.00 | 0.80 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 6 | 1,238.0 | 1,236.7 | 1,000.0 | 1.00 | 0.81 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 2 | 11,207.5 | 12,286.4 | 1,564.6 | 0.91 | 0.13 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 4 | 11,207.5 | 10,621.4 | 993.9 | 1.06 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 6 | 11,207.5 | 10,656.9 | 1,009.0 | 1.05 | 0.09 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 2 | 112.7 | 110.7 | 1,582.1 | 1.02 | 14.29 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 4 | 112.7 | 108.1 | 997.6 | 1.04 | 9.23 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 6 | 112.7 | 107.5 | 999.8 | 1.05 | 9.30 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 2 | 975.8 | 1,048.7 | 1,565.9 | 0.93 | 1.49 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 4 | 975.8 | 1,059.8 | 996.9 | 0.92 | 0.94 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 6 | 975.8 | 1,065.2 | 1,007.5 | 0.92 | 0.95 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 2 | 5,199.8 | 5,552.8 | 1,563.3 | 0.94 | 0.28 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 4 | 5,199.8 | 4,890.1 | 1,000.4 | 1.06 | 0.20 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 6 | 5,199.8 | 4,857.6 | 1,004.8 | 1.07 | 0.21 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 2 | 446,182.6 | 269,894.3 | 82,916.1 | 1.65 | 0.31 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 4 | 446,182.6 | 162,057.6 | 48,151.9 | 2.75 | 0.30 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 6 | 446,182.6 | 120,841.1 | 41,449.8 | 3.69 | 0.34 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 2 | 630,318.6 | 342,914.9 | 83,257.7 | 1.84 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 4 | 630,318.6 | 197,229.3 | 47,824.1 | 3.20 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 6 | 630,318.6 | 148,724.5 | 41,525.4 | 4.24 | 0.28 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 2 | 729,601.6 | 382,034.3 | 82,835.9 | 1.91 | 0.22 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 4 | 729,601.6 | 230,111.9 | 48,841.0 | 3.17 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 6 | 729,601.6 | 176,011.7 | 41,490.2 | 4.15 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 2 | 2,653.3 | 2,642.9 | 83,017.8 | 1.00 | 31.41 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 4 | 2,653.3 | 2,653.8 | 48,184.5 | 1.00 | 18.16 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 6 | 2,653.3 | 2,656.7 | 41,621.5 | 1.00 | 15.67 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 2 | 117,184.0 | 82,786.1 | 83,058.2 | 1.42 | 1.00 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 4 | 117,184.0 | 54,846.3 | 47,945.9 | 2.14 | 0.87 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 6 | 117,184.0 | 43,405.3 | 41,448.4 | 2.70 | 0.95 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 2 | 558,785.4 | 337,343.9 | 83,789.2 | 1.66 | 0.25 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 4 | 558,785.4 | 207,839.8 | 48,659.7 | 2.69 | 0.23 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 6 | 558,785.4 | 158,630.8 | 41,442.6 | 3.52 | 0.26 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 2 | 3,873.8 | 3,241.0 | 83,124.7 | 1.20 | 25.65 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 4 | 3,873.8 | 3,244.2 | 47,529.7 | 1.19 | 14.65 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 6 | 3,873.8 | 3,268.8 | 41,392.0 | 1.19 | 12.66 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 2 | 33,001.8 | 24,254.6 | 83,262.5 | 1.36 | 3.43 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 4 | 33,001.8 | 17,355.8 | 48,510.3 | 1.90 | 2.80 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 6 | 33,001.8 | 15,219.1 | 41,424.9 | 2.17 | 2.72 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 2 | 291,578.4 | 182,311.2 | 84,533.6 | 1.60 | 0.46 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 4 | 291,578.4 | 117,431.4 | 48,077.2 | 2.48 | 0.41 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 6 | 291,578.4 | 91,214.6 | 41,407.9 | 3.20 | 0.45 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 2 | 122,582.5 | 97,967.0 | 15,880.6 | 1.25 | 0.16 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 4 | 122,582.5 | 71,033.9 | 8,998.0 | 1.73 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 6 | 122,582.5 | 66,769.0 | 7,315.6 | 1.84 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 2 | 163,874.4 | 124,027.0 | 15,789.7 | 1.32 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 4 | 163,874.4 | 87,382.7 | 9,105.7 | 1.88 | 0.10 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 6 | 163,874.4 | 82,838.4 | 7,342.0 | 1.98 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 2 | 193,731.1 | 147,969.1 | 15,740.5 | 1.31 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 4 | 193,731.1 | 108,462.1 | 9,100.3 | 1.79 | 0.08 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 6 | 193,731.1 | 103,023.9 | 7,342.1 | 1.88 | 0.07 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 2 | 1,853.1 | 1,825.4 | 16,067.0 | 1.02 | 8.80 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 4 | 1,853.1 | 1,813.0 | 9,126.5 | 1.02 | 5.03 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 6 | 1,853.1 | 1,805.3 | 7,356.5 | 1.03 | 4.08 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 2 | 39,440.9 | 33,698.5 | 15,799.8 | 1.17 | 0.47 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 4 | 39,440.9 | 26,167.0 | 9,062.9 | 1.51 | 0.35 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 6 | 39,440.9 | 23,861.8 | 7,348.8 | 1.65 | 0.31 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 2 | 171,462.2 | 135,114.9 | 15,726.5 | 1.27 | 0.12 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 4 | 171,462.2 | 101,158.0 | 9,070.4 | 1.69 | 0.09 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 6 | 171,462.2 | 95,370.8 | 7,341.0 | 1.80 | 0.08 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 2 | 1,938.3 | 1,757.5 | 15,694.2 | 1.10 | 8.93 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 4 | 1,938.3 | 1,745.4 | 9,145.2 | 1.11 | 5.24 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 6 | 1,938.3 | 1,762.6 | 7,354.0 | 1.10 | 4.17 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 2 | 13,631.1 | 11,824.9 | 15,779.5 | 1.15 | 1.33 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 4 | 13,631.1 | 9,350.1 | 9,148.4 | 1.46 | 0.98 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 6 | 13,631.1 | 8,796.6 | 7,332.4 | 1.55 | 0.83 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 2 | 92,745.7 | 73,886.7 | 15,792.3 | 1.26 | 0.21 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 4 | 92,745.7 | 57,838.4 | 9,151.2 | 1.60 | 0.16 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 6 | 92,745.7 | 54,656.9 | 7,346.2 | 1.70 | 0.13 |

## Experiment H — hybrid incremental update (sweep dense levels)

hybrid = level buckets, but a level whose bucket holds >= dense_fraction of it is evaluated whole and changed nodes queue nothing until the sweep has passed every level they feed, or until a level changes fewer than dense_exit of its nodes: then they queue their dependents past it. speedup = buckets / hybrid; vs best full = fastest full recompute (serial, or parallel at the same thread count) / hybrid. The incremental time includes applying the edge-delay edits; 'vs full, edits excluded' subtracts that part (apply_us), which a full recompute after the same edits also has to pay.

| topology | nodes | repr | dist | ratio | threads | evaluated | buckets µs | hybrid µs | best full µs | speedup | vs best full | vs full, edits excluded |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 1 | 106506 → 114350 | 12,559.8 | 7,174.2 | 5,952.8 | 1.75 | 0.83 | 0.83 |
| layered | 100000 | csr | critical | 0.01% | 2 | 106506 → 114350 | 7,343.6 | 4,370.6 | 3,396.5 | 1.68 | 0.78 | 0.78 |
| layered | 100000 | csr | critical | 0.01% | 4 | 106506 → 114350 | 4,582.1 | 2,750.7 | 2,009.5 | 1.67 | 0.73 | 0.73 |
| layered | 100000 | csr | critical | 0.01% | 6 | 106506 → 114350 | 4,570.1 | 2,733.6 | 2,030.1 | 1.67 | 0.74 | 0.75 |
| layered | 100000 | csr | critical | 0.1% | 1 | 168444 → 178123 | 19,568.9 | 9,713.5 | 5,941.0 | 2.01 | 0.61 | 0.62 |
| layered | 100000 | csr | critical | 0.1% | 2 | 168444 → 178123 | 11,110.0 | 5,839.7 | 3,332.5 | 1.90 | 0.57 | 0.58 |
| layered | 100000 | csr | critical | 0.1% | 4 | 168444 → 178123 | 6,685.1 | 3,567.4 | 2,024.5 | 1.87 | 0.57 | 0.58 |
| layered | 100000 | csr | critical | 0.1% | 6 | 168444 → 178123 | 6,845.8 | 3,521.1 | 2,061.5 | 1.94 | 0.59 | 0.60 |
| layered | 100000 | csr | critical | 1% | 1 | 188588 → 194027 | 21,919.9 | 10,727.5 | 5,916.6 | 2.04 | 0.55 | 0.60 |
| layered | 100000 | csr | critical | 1% | 2 | 188588 → 194027 | 12,937.5 | 6,805.1 | 3,365.3 | 1.90 | 0.49 | 0.56 |
| layered | 100000 | csr | critical | 1% | 4 | 188588 → 194027 | 7,849.7 | 4,389.6 | 2,015.2 | 1.79 | 0.46 | 0.56 |
| layered | 100000 | csr | critical | 1% | 6 | 188588 → 194027 | 7,976.4 | 4,309.5 | 2,031.3 | 1.85 | 0.47 | 0.58 |
| layered | 100000 | csr | distributed | 0.01% | 1 | 556 → 556 | 91.11 | 92.25 | 6,046.1 | 0.99 | 65.54 | 76.24 |
| layered | 100000 | csr | distributed | 0.01% | 2 | 556 → 556 | 92.52 | 90.86 | 3,452.7 | 1.02 | 38.00 | 44.20 |
| layered | 100000 | csr | distributed | 0.01% | 4 | 556 → 556 | 96.04 | 92.74 | 2,054.6 | 1.04 | 22.15 | 25.72 |
| layered | 100000 | csr | distributed | 0.01% | 6 | 556 → 556 | 93.84 | 91.33 | 2,064.0 | 1.03 | 22.60 | 26.33 |
| layered | 100000 | csr | distributed | 0.1% | 1 | 24583 → 30290 | 2,532.9 | 2,600.5 | 5,963.6 | 0.97 | 2.29 | 2.38 |
| layered | 100000 | csr | distributed | 0.1% | 2 | 24583 → 30290 | 2,183.1 | 2,286.3 | 3,414.4 | 0.95 | 1.49 | 1.56 |
| layered | 100000 | csr | distributed | 0.1% | 4 | 24583 → 30290 | 2,104.8 | 2,151.4 | 2,023.9 | 0.98 | 0.94 | 0.99 |
| layered | 100000 | csr | distributed | 0.1% | 6 | 24583 → 30290 | 2,094.1 | 2,051.4 | 2,036.6 | 1.02 | 0.99 | 1.04 |
| layered | 100000 | csr | distributed | 1% | 1 | 145196 → 185757 | 16,772.0 | 11,350.1 | 5,951.9 | 1.48 | 0.52 | 0.57 |
| layered | 100000 | csr | distributed | 1% | 2 | 145196 → 185757 | 10,126.8 | 7,066.8 | 3,392.1 | 1.43 | 0.48 | 0.54 |
| layered | 100000 | csr | distributed | 1% | 4 | 145196 → 185757 | 7,080.0 | 4,600.9 | 2,047.6 | 1.54 | 0.45 | 0.54 |
| layered | 100000 | csr | distributed | 1% | 6 | 145196 → 185757 | 7,060.5 | 4,532.9 | 2,029.1 | 1.56 | 0.45 | 0.54 |
| layered | 100000 | csr | localized | 0.01% | 1 | 668 → 668 | 97.48 | 97.63 | 6,021.6 | 1.00 | 61.68 | 69.59 |
| layered | 100000 | csr | localized | 0.01% | 2 | 668 → 668 | 98.98 | 98.56 | 3,458.8 | 1.00 | 35.09 | 39.71 |
| layered | 100000 | csr | localized | 0.01% | 4 | 668 → 668 | 99.81 | 98.10 | 2,044.3 | 1.02 | 20.84 | 23.58 |
| layered | 100000 | csr | localized | 0.01% | 6 | 668 → 668 | 98.72 | 99.08 | 2,049.1 | 1.00 | 20.68 | 23.46 |
| layered | 100000 | csr | localized | 0.1% | 1 | 6817 → 6817 | 829.6 | 824.8 | 6,011.0 | 1.01 | 7.29 | 8.14 |
| layered | 100000 | csr | localized | 0.1% | 2 | 6817 → 6817 | 760.4 | 821.9 | 3,421.3 | 0.93 | 4.16 | 4.64 |
| layered | 100000 | csr | localized | 0.1% | 4 | 6817 → 6817 | 757.5 | 746.8 | 2,044.1 | 1.01 | 2.74 | 3.09 |
| layered | 100000 | csr | localized | 0.1% | 6 | 6817 → 6817 | 810.5 | 741.6 | 2,079.3 | 1.09 | 2.80 | 3.16 |
| layered | 100000 | csr | localized | 1% | 1 | 76011 → 88459 | 9,708.3 | 6,424.5 | 5,953.1 | 1.51 | 0.93 | 1.03 |
| layered | 100000 | csr | localized | 1% | 2 | 76011 → 88459 | 6,116.9 | 4,284.1 | 3,397.4 | 1.43 | 0.79 | 0.94 |
| layered | 100000 | csr | localized | 1% | 4 | 76011 → 88459 | 3,972.7 | 2,797.4 | 2,034.7 | 1.42 | 0.73 | 0.95 |
| layered | 100000 | csr | localized | 1% | 6 | 76011 → 88459 | 3,960.3 | 2,838.1 | 2,130.8 | 1.40 | 0.75 | 0.98 |
| layered | 100000 | csr_level | critical | 0.01% | 1 | 106506 → 121792 | 6,142.0 | 2,861.8 | 2,704.4 | 2.15 | 0.94 | 0.95 |
| layered | 100000 | csr_level | critical | 0.01% | 2 | 106506 → 121792 | 5,883.3 | 1,973.9 | 1,721.3 | 2.98 | 0.87 | 0.88 |
| layered | 100000 | csr_level | critical | 0.01% | 4 | 106506 → 121792 | 5,360.3 | 1,486.5 | 1,392.7 | 3.61 | 0.94 | 0.94 |
| layered | 100000 | csr_level | critical | 0.01% | 6 | 106506 → 121792 | 5,475.6 | 1,505.5 | 1,390.1 | 3.64 | 0.92 | 0.93 |
| layered | 100000 | csr_level | critical | 0.1% | 1 | 168444 → 180046 | 9,805.4 | 3,877.6 | 2,719.2 | 2.53 | 0.70 | 0.72 |
| layered | 100000 | csr_level | critical | 0.1% | 2 | 168444 → 180046 | 9,347.9 | 2,600.0 | 1,712.2 | 3.60 | 0.66 | 0.69 |
| layered | 100000 | csr_level | critical | 0.1% | 4 | 168444 → 180046 | 8,012.1 | 1,939.8 | 1,362.5 | 4.13 | 0.70 | 0.74 |
| layered | 100000 | csr_level | critical | 0.1% | 6 | 168444 → 180046 | 8,233.7 | 1,969.5 | 1,391.5 | 4.18 | 0.71 | 0.74 |
| layered | 100000 | csr_level | critical | 1% | 1 | 188588 → 195334 | 11,369.7 | 4,589.5 | 2,727.0 | 2.48 | 0.59 | 0.71 |
| layered | 100000 | csr_level | critical | 1% | 2 | 188588 → 195334 | 11,261.0 | 3,314.7 | 1,741.6 | 3.40 | 0.53 | 0.69 |
| layered | 100000 | csr_level | critical | 1% | 4 | 188588 → 195334 | 9,858.0 | 2,699.5 | 1,376.1 | 3.65 | 0.51 | 0.71 |
| layered | 100000 | csr_level | critical | 1% | 6 | 188588 → 195334 | 10,032.4 | 2,894.0 | 1,397.6 | 3.47 | 0.48 | 0.66 |
| layered | 100000 | csr_level | distributed | 0.01% | 1 | 556 → 556 | 95.79 | 92.59 | 2,708.3 | 1.03 | 29.25 | 33.67 |
| layered | 100000 | csr_level | distributed | 0.01% | 2 | 556 → 556 | 99.89 | 94.09 | 1,756.0 | 1.06 | 18.66 | 21.44 |
| layered | 100000 | csr_level | distributed | 0.01% | 4 | 556 → 556 | 100.7 | 95.66 | 1,365.0 | 1.05 | 14.27 | 16.40 |
| layered | 100000 | csr_level | distributed | 0.01% | 6 | 556 → 556 | 100.2 | 93.64 | 1,382.4 | 1.07 | 14.76 | 17.01 |
| layered | 100000 | csr_level | distributed | 0.1% | 1 | 24583 → 32248 | 1,714.1 | 1,565.7 | 2,704.7 | 1.09 | 1.73 | 1.85 |
| layered | 100000 | csr_level | distributed | 0.1% | 2 | 24583 → 32248 | 1,730.4 | 1,511.0 | 1,724.3 | 1.15 | 1.14 | 1.23 |
| layered | 100000 | csr_level | distributed | 0.1% | 4 | 24583 → 32248 | 1,697.4 | 1,460.6 | 1,377.3 | 1.16 | 0.94 | 1.02 |
| layered | 100000 | csr_level | distributed | 0.1% | 6 | 24583 → 32248 | 1,698.7 | 1,821.2 | 1,375.4 | 0.93 | 0.76 | 0.80 |
| layered | 100000 | csr_level | distributed | 1% | 1 | 145196 → 188851 | 9,254.6 | 5,413.9 | 2,705.9 | 1.71 | 0.50 | 0.60 |
| layered | 100000 | csr_level | distributed | 1% | 2 | 145196 → 188851 | 8,606.9 | 3,795.7 | 1,731.8 | 2.27 | 0.46 | 0.60 |
| layered | 100000 | csr_level | distributed | 1% | 4 | 145196 → 188851 | 7,314.7 | 2,991.9 | 1,380.8 | 2.44 | 0.46 | 0.66 |
| layered | 100000 | csr_level | distributed | 1% | 6 | 145196 → 188851 | 7,398.0 | 3,016.0 | 1,380.1 | 2.45 | 0.46 | 0.65 |
| layered | 100000 | csr_level | localized | 0.01% | 1 | 668 → 668 | 84.32 | 82.52 | 2,713.9 | 1.02 | 32.89 | 36.89 |
| layered | 100000 | csr_level | localized | 0.01% | 2 | 668 → 668 | 88.30 | 83.70 | 1,757.1 | 1.06 | 20.99 | 23.49 |
| layered | 100000 | csr_level | localized | 0.01% | 4 | 668 → 668 | 89.71 | 82.56 | 1,359.9 | 1.09 | 16.47 | 18.54 |
| layered | 100000 | csr_level | localized | 0.01% | 6 | 668 → 668 | 87.95 | 84.11 | 1,383.1 | 1.05 | 16.44 | 18.40 |
| layered | 100000 | csr_level | localized | 0.1% | 1 | 6817 → 8552 | 522.5 | 528.8 | 2,715.4 | 0.99 | 5.13 | 5.93 |
| layered | 100000 | csr_level | localized | 0.1% | 2 | 6817 → 8552 | 504.6 | 499.5 | 1,719.4 | 1.01 | 3.44 | 4.02 |
| layered | 100000 | csr_level | localized | 0.1% | 4 | 6817 → 8552 | 511.2 | 493.1 | 1,368.8 | 1.04 | 2.78 | 3.24 |
| layered | 100000 | csr_level | localized | 0.1% | 6 | 6817 → 8552 | 514.9 | 494.6 | 1,378.2 | 1.04 | 2.79 | 3.28 |
| layered | 100000 | csr_level | localized | 1% | 1 | 76011 → 89777 | 4,935.7 | 2,476.5 | 2,703.2 | 1.99 | 1.09 | 1.27 |
| layered | 100000 | csr_level | localized | 1% | 2 | 76011 → 89777 | 4,518.0 | 1,768.4 | 1,724.7 | 2.55 | 0.98 | 1.22 |
| layered | 100000 | csr_level | localized | 1% | 4 | 76011 → 89777 | 3,809.7 | 1,479.3 | 1,384.6 | 2.58 | 0.94 | 1.24 |
| layered | 100000 | csr_level | localized | 1% | 6 | 76011 → 89777 | 3,810.8 | 1,480.7 | 1,366.6 | 2.57 | 0.92 | 1.22 |
| layered | 1000000 | csr | critical | 0.01% | 1 | 1378044 → 1504625 | 489,065.3 | 214,510.1 | 152,528.5 | 2.28 | 0.71 | 0.71 |
| layered | 1000000 | csr | critical | 0.01% | 2 | 1378044 → 1504625 | 199,512.9 | 113,108.8 | 82,421.1 | 1.76 | 0.73 | 0.73 |
| layered | 1000000 | csr | critical | 0.01% | 4 | 1378044 → 1504625 | 113,592.1 | 65,771.4 | 48,283.3 | 1.73 | 0.73 | 0.74 |
| layered | 1000000 | csr | critical | 0.01% | 6 | 1378044 → 1504625 | 85,831.7 | 52,924.8 | 41,574.5 | 1.62 | 0.79 | 0.79 |
| layered | 1000000 | csr | critical | 0.1% | 1 | 1712759 → 1828941 | 638,808.5 | 240,547.2 | 152,337.4 | 2.66 | 0.63 | 0.64 |
| layered | 1000000 | csr | critical | 0.1% | 2 | 1712759 → 1828941 | 250,374.3 | 130,859.2 | 83,677.0 | 1.91 | 0.64 | 0.65 |
| layered | 1000000 | csr | critical | 0.1% | 4 | 1712759 → 1828941 | 142,157.8 | 76,346.4 | 48,438.0 | 1.86 | 0.63 | 0.65 |
| layered | 1000000 | csr | critical | 0.1% | 6 | 1712759 → 1828941 | 108,773.1 | 61,272.3 | 41,660.1 | 1.78 | 0.68 | 0.70 |
| layered | 1000000 | csr | critical | 1% | 1 | 1901230 → 1949251 | 723,632.9 | 265,385.8 | 152,661.5 | 2.73 | 0.58 | 0.61 |
| layered | 1000000 | csr | critical | 1% | 2 | 1901230 → 1949251 | 290,056.8 | 152,712.5 | 83,605.4 | 1.90 | 0.55 | 0.61 |
| layered | 1000000 | csr | critical | 1% | 4 | 1901230 → 1949251 | 170,046.9 | 95,388.0 | 48,497.6 | 1.78 | 0.51 | 0.61 |
| layered | 1000000 | csr | critical | 1% | 6 | 1901230 → 1949251 | 135,244.7 | 80,455.7 | 41,592.4 | 1.68 | 0.52 | 0.65 |
| layered | 1000000 | csr | distributed | 0.01% | 1 | 22904 → 22904 | 7,329.4 | 7,330.8 | 154,125.5 | 1.00 | 21.02 | 21.64 |
| layered | 1000000 | csr | distributed | 0.01% | 2 | 22904 → 22904 | 6,022.8 | 6,040.6 | 84,080.9 | 1.00 | 13.92 | 14.42 |
| layered | 1000000 | csr | distributed | 0.01% | 4 | 22904 → 22904 | 5,893.8 | 5,898.1 | 48,165.2 | 1.00 | 8.17 | 8.47 |
| layered | 1000000 | csr | distributed | 0.01% | 6 | 22904 → 22904 | 5,896.5 | 5,895.7 | 41,684.8 | 1.00 | 7.07 | 7.33 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 240570 → 240570 | 72,932.7 | 72,064.0 | 153,940.2 | 1.01 | 2.14 | 2.19 |
| layered | 1000000 | csr | distributed | 0.1% | 2 | 240570 → 240570 | 31,652.1 | 31,555.5 | 84,703.1 | 1.00 | 2.68 | 2.84 |
| layered | 1000000 | csr | distributed | 0.1% | 4 | 240570 → 240570 | 19,679.9 | 19,664.6 | 48,104.7 | 1.00 | 2.45 | 2.68 |
| layered | 1000000 | csr | distributed | 0.1% | 6 | 240570 → 240570 | 16,780.0 | 16,773.3 | 41,643.4 | 1.00 | 2.48 | 2.77 |
| layered | 1000000 | csr | distributed | 1% | 1 | 1605092 → 1863077 | 574,264.7 | 266,250.8 | 152,420.4 | 2.16 | 0.57 | 0.61 |
| layered | 1000000 | csr | distributed | 1% | 2 | 1605092 → 1863077 | 247,587.2 | 151,865.8 | 82,460.7 | 1.63 | 0.54 | 0.61 |
| layered | 1000000 | csr | distributed | 1% | 4 | 1605092 → 1863077 | 148,413.1 | 94,472.5 | 48,292.6 | 1.57 | 0.51 | 0.62 |
| layered | 1000000 | csr | distributed | 1% | 6 | 1605092 → 1863077 | 115,438.8 | 79,569.2 | 41,564.9 | 1.45 | 0.52 | 0.66 |
| layered | 1000000 | csr | localized | 0.01% | 1 | 9118 → 9118 | 2,971.7 | 2,968.8 | 152,782.3 | 1.00 | 51.46 | 54.67 |
| layered | 1000000 | csr | localized | 0.01% | 2 | 9118 → 9118 | 2,163.7 | 2,167.7 | 83,279.1 | 1.00 | 38.42 | 41.79 |
| layered | 1000000 | csr | localized | 0.01% | 4 | 9118 → 9118 | 2,130.6 | 2,137.5 | 48,439.4 | 1.00 | 22.66 | 24.67 |
| layered | 1000000 | csr | localized | 0.01% | 6 | 9118 → 9118 | 2,145.7 | 2,137.9 | 41,593.7 | 1.00 | 19.46 | 21.19 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 132671 → 132671 | 41,335.3 | 41,427.2 | 152,511.1 | 1.00 | 3.68 | 3.82 |
| layered | 1000000 | csr | localized | 0.1% | 2 | 132671 → 132671 | 18,179.1 | 17,989.6 | 82,968.4 | 1.01 | 4.61 | 5.02 |
| layered | 1000000 | csr | localized | 0.1% | 4 | 132671 → 132671 | 11,637.0 | 11,496.4 | 48,481.1 | 1.01 | 4.22 | 4.83 |
| layered | 1000000 | csr | localized | 0.1% | 6 | 132671 → 132671 | 9,577.2 | 9,604.7 | 41,610.6 | 1.00 | 4.33 | 5.11 |
| layered | 1000000 | csr | localized | 1% | 1 | 936536 → 1038872 | 340,098.9 | 163,630.1 | 152,506.7 | 2.08 | 0.93 | 1.02 |
| layered | 1000000 | csr | localized | 1% | 2 | 936536 → 1038872 | 153,801.5 | 96,664.0 | 83,034.8 | 1.59 | 0.86 | 1.01 |
| layered | 1000000 | csr | localized | 1% | 4 | 936536 → 1038872 | 93,596.0 | 62,220.5 | 48,233.5 | 1.50 | 0.78 | 1.01 |
| layered | 1000000 | csr | localized | 1% | 6 | 936536 → 1038872 | 73,249.0 | 53,414.2 | 41,625.5 | 1.37 | 0.78 | 1.06 |
| layered | 1000000 | csr_level | critical | 0.01% | 1 | 1378044 → 1563399 | 124,320.7 | 42,428.3 | 29,521.5 | 2.93 | 0.70 | 0.70 |
| layered | 1000000 | csr_level | critical | 0.01% | 2 | 1378044 → 1563399 | 73,949.7 | 22,958.3 | 14,269.2 | 3.22 | 0.62 | 0.63 |
| layered | 1000000 | csr_level | critical | 0.01% | 4 | 1378044 → 1563399 | 47,157.2 | 13,148.8 | 8,569.7 | 3.59 | 0.65 | 0.66 |
| layered | 1000000 | csr_level | critical | 0.01% | 6 | 1378044 → 1563399 | 42,941.7 | 10,373.0 | 6,962.7 | 4.14 | 0.67 | 0.68 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 1712759 → 1848936 | 148,828.4 | 43,170.8 | 29,505.6 | 3.45 | 0.68 | 0.71 |
| layered | 1000000 | csr_level | critical | 0.1% | 2 | 1712759 → 1848936 | 91,005.9 | 24,137.5 | 14,251.4 | 3.77 | 0.59 | 0.63 |
| layered | 1000000 | csr_level | critical | 0.1% | 4 | 1712759 → 1848936 | 55,900.3 | 14,505.9 | 8,577.7 | 3.85 | 0.59 | 0.67 |
| layered | 1000000 | csr_level | critical | 0.1% | 6 | 1712759 → 1848936 | 53,611.0 | 11,651.7 | 6,974.3 | 4.60 | 0.60 | 0.70 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 1901230 → 1954652 | 176,620.5 | 57,400.9 | 29,468.9 | 3.08 | 0.51 | 0.71 |
| layered | 1000000 | csr_level | critical | 1% | 2 | 1901230 → 1954652 | 113,438.2 | 39,089.9 | 14,273.2 | 2.90 | 0.37 | 0.62 |
| layered | 1000000 | csr_level | critical | 1% | 4 | 1901230 → 1954652 | 75,373.5 | 29,735.3 | 8,548.3 | 2.53 | 0.29 | 0.62 |
| layered | 1000000 | csr_level | critical | 1% | 6 | 1901230 → 1954652 | 72,704.7 | 27,043.4 | 6,969.7 | 2.69 | 0.26 | 0.63 |
| layered | 1000000 | csr_level | distributed | 0.01% | 1 | 22904 → 22904 | 3,953.4 | 3,951.5 | 29,590.1 | 1.00 | 7.49 | 7.91 |
| layered | 1000000 | csr_level | distributed | 0.01% | 2 | 22904 → 22904 | 3,545.0 | 3,526.4 | 14,271.1 | 1.01 | 4.05 | 4.31 |
| layered | 1000000 | csr_level | distributed | 0.01% | 4 | 22904 → 22904 | 3,464.9 | 3,486.9 | 8,565.0 | 0.99 | 2.46 | 2.62 |
| layered | 1000000 | csr_level | distributed | 0.01% | 6 | 22904 → 22904 | 3,464.5 | 3,469.6 | 6,959.4 | 1.00 | 2.01 | 2.14 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 240570 → 240570 | 28,071.9 | 28,066.7 | 29,558.5 | 1.00 | 1.05 | 1.12 |
| layered | 1000000 | csr_level | distributed | 0.1% | 2 | 240570 → 240570 | 17,595.8 | 17,630.6 | 14,267.6 | 1.00 | 0.81 | 0.90 |
| layered | 1000000 | csr_level | distributed | 0.1% | 4 | 240570 → 240570 | 11,926.0 | 12,021.9 | 8,553.4 | 0.99 | 0.71 | 0.83 |
| layered | 1000000 | csr_level | distributed | 0.1% | 6 | 240570 → 240570 | 10,712.5 | 10,732.6 | 6,968.3 | 1.00 | 0.65 | 0.78 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 1605092 → 1895609 | 165,285.7 | 68,619.6 | 29,660.1 | 2.41 | 0.43 | 0.57 |
| layered | 1000000 | csr_level | distributed | 1% | 2 | 1605092 → 1895609 | 106,092.4 | 45,051.7 | 14,277.8 | 2.35 | 0.32 | 0.50 |
| layered | 1000000 | csr_level | distributed | 1% | 4 | 1605092 → 1895609 | 70,300.9 | 33,098.0 | 8,552.5 | 2.12 | 0.26 | 0.52 |
| layered | 1000000 | csr_level | distributed | 1% | 6 | 1605092 → 1895609 | 66,467.6 | 29,217.2 | 6,975.5 | 2.27 | 0.24 | 0.55 |
| layered | 1000000 | csr_level | localized | 0.01% | 1 | 9118 → 9118 | 1,480.8 | 1,489.8 | 29,580.3 | 0.99 | 19.86 | 21.77 |
| layered | 1000000 | csr_level | localized | 0.01% | 2 | 9118 → 9118 | 1,203.0 | 1,202.6 | 14,242.8 | 1.00 | 11.84 | 13.29 |
| layered | 1000000 | csr_level | localized | 0.01% | 4 | 9118 → 9118 | 1,191.0 | 1,221.6 | 8,545.7 | 0.97 | 7.00 | 7.87 |
| layered | 1000000 | csr_level | localized | 0.01% | 6 | 9118 → 9118 | 1,187.7 | 1,220.8 | 6,972.9 | 0.97 | 5.71 | 6.43 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 132671 → 184815 | 15,324.1 | 15,294.5 | 29,710.4 | 1.00 | 1.94 | 2.10 |
| layered | 1000000 | csr_level | localized | 0.1% | 2 | 132671 → 184815 | 9,604.7 | 9,676.9 | 14,233.7 | 0.99 | 1.47 | 1.67 |
| layered | 1000000 | csr_level | localized | 0.1% | 4 | 132671 → 184815 | 6,638.8 | 6,691.7 | 8,552.7 | 0.99 | 1.28 | 1.54 |
| layered | 1000000 | csr_level | localized | 0.1% | 6 | 132671 → 184815 | 5,783.6 | 5,811.4 | 6,939.8 | 1.00 | 1.19 | 1.50 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 936536 → 1038872 | 96,006.1 | 40,082.6 | 29,716.2 | 2.40 | 0.74 | 1.02 |
| layered | 1000000 | csr_level | localized | 1% | 2 | 936536 → 1038872 | 62,434.2 | 26,763.7 | 14,257.8 | 2.33 | 0.53 | 0.88 |
| layered | 1000000 | csr_level | localized | 1% | 4 | 936536 → 1038872 | 41,280.5 | 20,273.3 | 8,538.3 | 2.04 | 0.42 | 0.87 |
| layered | 1000000 | csr_level | localized | 1% | 6 | 936536 → 1038872 | 36,812.8 | 17,946.7 | 6,965.1 | 2.05 | 0.39 | 0.93 |
| random | 100000 | csr | critical | 0.01% | 1 | 102974 → 104247 | 12,681.7 | 6,745.3 | 6,813.3 | 1.88 | 1.01 | 1.01 |
| random | 100000 | csr | critical | 0.01% | 2 | 102974 → 104247 | 10,403.5 | 4,410.3 | 3,871.2 | 2.36 | 0.88 | 0.88 |
| random | 100000 | csr | critical | 0.01% | 4 | 102974 → 104247 | 7,727.6 | 3,050.7 | 2,422.0 | 2.53 | 0.79 | 0.80 |
| random | 100000 | csr | critical | 0.01% | 6 | 102974 → 104247 | 6,967.3 | 2,655.6 | 1,982.8 | 2.62 | 0.75 | 0.75 |
| random | 100000 | csr | critical | 0.1% | 1 | 109518 → 113336 | 13,689.7 | 8,172.2 | 6,682.4 | 1.68 | 0.82 | 0.83 |
| random | 100000 | csr | critical | 0.1% | 2 | 109518 → 113336 | 11,331.6 | 5,371.9 | 3,886.9 | 2.11 | 0.72 | 0.74 |
| random | 100000 | csr | critical | 0.1% | 4 | 109518 → 113336 | 8,426.5 | 3,971.3 | 2,393.2 | 2.12 | 0.60 | 0.62 |
| random | 100000 | csr | critical | 0.1% | 6 | 109518 → 113336 | 7,776.9 | 4,174.0 | 1,987.6 | 1.86 | 0.48 | 0.49 |
| random | 100000 | csr | critical | 1% | 1 | 131247 → 144890 | 17,346.4 | 11,020.6 | 6,707.7 | 1.57 | 0.61 | 0.66 |
| random | 100000 | csr | critical | 1% | 2 | 131247 → 144890 | 14,011.9 | 7,608.2 | 3,842.8 | 1.84 | 0.51 | 0.57 |
| random | 100000 | csr | critical | 1% | 4 | 131247 → 144890 | 10,453.9 | 5,432.7 | 2,435.3 | 1.92 | 0.45 | 0.53 |
| random | 100000 | csr | critical | 1% | 6 | 131247 → 144890 | 9,526.1 | 4,872.6 | 1,989.0 | 1.96 | 0.41 | 0.49 |
| random | 100000 | csr | distributed | 0.01% | 1 | 182 → 182 | 47.94 | 47.22 | 6,742.3 | 1.02 | 142.79 | 195.89 |
| random | 100000 | csr | distributed | 0.01% | 2 | 182 → 182 | 48.62 | 47.50 | 3,890.8 | 1.02 | 81.91 | 112.28 |
| random | 100000 | csr | distributed | 0.01% | 4 | 182 → 182 | 48.75 | 47.26 | 2,432.3 | 1.03 | 51.46 | 70.99 |
| random | 100000 | csr | distributed | 0.01% | 6 | 182 → 182 | 49.23 | 47.09 | 2,042.2 | 1.05 | 43.37 | 60.00 |
| random | 100000 | csr | distributed | 0.1% | 1 | 6419 → 6419 | 928.5 | 918.1 | 6,717.6 | 1.01 | 7.32 | 8.18 |
| random | 100000 | csr | distributed | 0.1% | 2 | 6419 → 6419 | 938.0 | 936.4 | 3,938.2 | 1.00 | 4.21 | 4.68 |
| random | 100000 | csr | distributed | 0.1% | 4 | 6419 → 6419 | 1,080.0 | 936.5 | 2,487.9 | 1.15 | 2.66 | 2.97 |
| random | 100000 | csr | distributed | 0.1% | 6 | 6419 → 6419 | 939.1 | 1,091.8 | 2,041.0 | 0.86 | 1.87 | 2.06 |
| random | 100000 | csr | distributed | 1% | 1 | 77330 → 115836 | 10,185.1 | 9,875.8 | 6,834.3 | 1.03 | 0.69 | 0.76 |
| random | 100000 | csr | distributed | 1% | 2 | 77330 → 115836 | 8,623.1 | 6,992.9 | 3,892.6 | 1.23 | 0.56 | 0.63 |
| random | 100000 | csr | distributed | 1% | 4 | 77330 → 115836 | 6,989.3 | 5,557.3 | 2,409.7 | 1.26 | 0.43 | 0.51 |
| random | 100000 | csr | distributed | 1% | 6 | 77330 → 115836 | 6,669.3 | 5,151.4 | 1,991.9 | 1.29 | 0.39 | 0.46 |
| random | 100000 | csr | localized | 0.01% | 1 | 2133 → 2133 | 268.3 | 267.3 | 6,806.5 | 1.00 | 25.47 | 26.62 |
| random | 100000 | csr | localized | 0.01% | 2 | 2133 → 2133 | 273.2 | 267.3 | 3,894.4 | 1.02 | 14.57 | 15.21 |
| random | 100000 | csr | localized | 0.01% | 4 | 2133 → 2133 | 272.8 | 268.9 | 2,462.8 | 1.01 | 9.16 | 9.57 |
| random | 100000 | csr | localized | 0.01% | 6 | 2133 → 2133 | 271.9 | 267.5 | 2,039.9 | 1.02 | 7.63 | 7.97 |
| random | 100000 | csr | localized | 0.1% | 1 | 4293 → 4293 | 653.5 | 658.6 | 6,737.5 | 0.99 | 10.23 | 11.74 |
| random | 100000 | csr | localized | 0.1% | 2 | 4293 → 4293 | 669.3 | 676.6 | 3,891.4 | 0.99 | 5.75 | 6.60 |
| random | 100000 | csr | localized | 0.1% | 4 | 4293 → 4293 | 670.0 | 652.0 | 2,479.9 | 1.03 | 3.80 | 4.37 |
| random | 100000 | csr | localized | 0.1% | 6 | 4293 → 4293 | 669.4 | 658.5 | 2,049.0 | 1.02 | 3.11 | 3.58 |
| random | 100000 | csr | localized | 1% | 1 | 52087 → 102203 | 6,198.8 | 8,347.2 | 6,730.0 | 0.74 | 0.81 | 0.88 |
| random | 100000 | csr | localized | 1% | 2 | 52087 → 102203 | 5,766.7 | 5,680.8 | 3,820.6 | 1.02 | 0.67 | 0.76 |
| random | 100000 | csr | localized | 1% | 4 | 52087 → 102203 | 5,041.9 | 4,832.3 | 2,382.7 | 1.04 | 0.49 | 0.57 |
| random | 100000 | csr | localized | 1% | 6 | 52087 → 102203 | 4,773.5 | 4,969.3 | 1,983.5 | 0.96 | 0.40 | 0.46 |
| random | 100000 | csr_level | critical | 0.01% | 1 | 102974 → 105497 | 9,254.2 | 3,187.3 | 4,172.8 | 2.90 | 1.31 | 1.31 |
| random | 100000 | csr_level | critical | 0.01% | 2 | 102974 → 105497 | 7,940.6 | 2,019.2 | 2,056.2 | 3.93 | 1.02 | 1.02 |
| random | 100000 | csr_level | critical | 0.01% | 4 | 102974 → 105497 | 6,558.0 | 1,436.3 | 1,230.3 | 4.57 | 0.86 | 0.86 |
| random | 100000 | csr_level | critical | 0.01% | 6 | 102974 → 105497 | 6,094.7 | 1,290.2 | 981.8 | 4.72 | 0.76 | 0.77 |
| random | 100000 | csr_level | critical | 0.1% | 1 | 109518 → 115266 | 10,029.8 | 3,979.7 | 4,179.5 | 2.52 | 1.05 | 1.08 |
| random | 100000 | csr_level | critical | 0.1% | 2 | 109518 → 115266 | 8,700.0 | 2,666.4 | 2,048.8 | 3.26 | 0.77 | 0.80 |
| random | 100000 | csr_level | critical | 0.1% | 4 | 109518 → 115266 | 7,090.8 | 2,010.7 | 1,220.3 | 3.53 | 0.61 | 0.64 |
| random | 100000 | csr_level | critical | 0.1% | 6 | 109518 → 115266 | 6,686.9 | 1,828.4 | 967.5 | 3.66 | 0.53 | 0.56 |
| random | 100000 | csr_level | critical | 1% | 1 | 131247 → 150992 | 12,585.7 | 5,931.0 | 4,166.0 | 2.12 | 0.70 | 0.80 |
| random | 100000 | csr_level | critical | 1% | 2 | 131247 → 150992 | 10,736.3 | 4,243.0 | 2,043.7 | 2.53 | 0.48 | 0.59 |
| random | 100000 | csr_level | critical | 1% | 4 | 131247 → 150992 | 8,677.0 | 3,226.2 | 1,218.0 | 2.69 | 0.38 | 0.49 |
| random | 100000 | csr_level | critical | 1% | 6 | 131247 → 150992 | 8,248.7 | 2,944.4 | 967.1 | 2.80 | 0.33 | 0.44 |
| random | 100000 | csr_level | distributed | 0.01% | 1 | 182 → 182 | 50.07 | 50.90 | 4,210.4 | 0.98 | 82.73 | 110.67 |
| random | 100000 | csr_level | distributed | 0.01% | 2 | 182 → 182 | 50.67 | 48.00 | 2,055.0 | 1.06 | 42.81 | 58.05 |
| random | 100000 | csr_level | distributed | 0.01% | 4 | 182 → 182 | 51.34 | 47.99 | 1,224.9 | 1.07 | 25.52 | 34.56 |
| random | 100000 | csr_level | distributed | 0.01% | 6 | 182 → 182 | 53.43 | 48.50 | 983.4 | 1.10 | 20.28 | 27.28 |
| random | 100000 | csr_level | distributed | 0.1% | 1 | 6419 → 6534 | 885.0 | 876.6 | 4,183.4 | 1.01 | 4.77 | 5.42 |
| random | 100000 | csr_level | distributed | 0.1% | 2 | 6419 → 6534 | 897.3 | 876.4 | 2,081.0 | 1.02 | 2.37 | 2.70 |
| random | 100000 | csr_level | distributed | 0.1% | 4 | 6419 → 6534 | 894.5 | 853.1 | 1,223.3 | 1.05 | 1.43 | 1.64 |
| random | 100000 | csr_level | distributed | 0.1% | 6 | 6419 → 6534 | 887.9 | 870.2 | 976.8 | 1.02 | 1.12 | 1.28 |
| random | 100000 | csr_level | distributed | 1% | 1 | 77330 → 122133 | 7,738.4 | 5,803.5 | 4,175.5 | 1.33 | 0.72 | 0.85 |
| random | 100000 | csr_level | distributed | 1% | 2 | 77330 → 122133 | 6,566.8 | 4,375.1 | 2,051.3 | 1.50 | 0.47 | 0.60 |
| random | 100000 | csr_level | distributed | 1% | 4 | 77330 → 122133 | 5,680.9 | 3,421.0 | 1,221.3 | 1.66 | 0.36 | 0.49 |
| random | 100000 | csr_level | distributed | 1% | 6 | 77330 → 122133 | 5,441.5 | 3,114.0 | 1,101.0 | 1.75 | 0.35 | 0.50 |
| random | 100000 | csr_level | localized | 0.01% | 1 | 2133 → 2133 | 234.9 | 231.6 | 4,213.0 | 1.01 | 18.19 | 19.09 |
| random | 100000 | csr_level | localized | 0.01% | 2 | 2133 → 2133 | 237.7 | 232.0 | 2,063.8 | 1.02 | 8.90 | 9.34 |
| random | 100000 | csr_level | localized | 0.01% | 4 | 2133 → 2133 | 241.4 | 230.4 | 1,231.7 | 1.05 | 5.35 | 5.61 |
| random | 100000 | csr_level | localized | 0.01% | 6 | 2133 → 2133 | 241.4 | 228.7 | 984.0 | 1.06 | 4.30 | 4.52 |
| random | 100000 | csr_level | localized | 0.1% | 1 | 4293 → 4293 | 576.6 | 584.5 | 4,205.4 | 0.99 | 7.19 | 8.45 |
| random | 100000 | csr_level | localized | 0.1% | 2 | 4293 → 4293 | 601.9 | 571.0 | 2,065.5 | 1.05 | 3.62 | 4.26 |
| random | 100000 | csr_level | localized | 0.1% | 4 | 4293 → 4293 | 595.9 | 575.9 | 1,229.7 | 1.03 | 2.14 | 2.52 |
| random | 100000 | csr_level | localized | 0.1% | 6 | 4293 → 4293 | 589.4 | 572.1 | 987.7 | 1.03 | 1.73 | 2.03 |
| random | 100000 | csr_level | localized | 1% | 1 | 52087 → 105194 | 4,971.8 | 5,212.8 | 4,204.2 | 0.95 | 0.81 | 0.93 |
| random | 100000 | csr_level | localized | 1% | 2 | 52087 → 105194 | 4,483.5 | 3,970.1 | 2,060.1 | 1.13 | 0.52 | 0.63 |
| random | 100000 | csr_level | localized | 1% | 4 | 52087 → 105194 | 3,965.3 | 3,352.4 | 1,221.3 | 1.18 | 0.36 | 0.46 |
| random | 100000 | csr_level | localized | 1% | 6 | 52087 → 105194 | 3,805.2 | 3,163.7 | 977.0 | 1.20 | 0.31 | 0.40 |
| random | 1000000 | csr | critical | 0.01% | 1 | 1022760 → 1034620 | 353,482.5 | 173,753.1 | 171,263.9 | 2.03 | 0.99 | 0.99 |
| random | 1000000 | csr | critical | 0.01% | 2 | 1022760 → 1034620 | 220,382.7 | 95,818.1 | 92,517.7 | 2.30 | 0.97 | 0.97 |
| random | 1000000 | csr | critical | 0.01% | 4 | 1022760 → 1034620 | 135,363.1 | 57,486.7 | 54,476.2 | 2.35 | 0.95 | 0.95 |
| random | 1000000 | csr | critical | 0.01% | 6 | 1022760 → 1034620 | 106,800.8 | 47,879.2 | 46,349.4 | 2.23 | 0.97 | 0.97 |
| random | 1000000 | csr | critical | 0.1% | 1 | 1112611 → 1157119 | 389,426.8 | 210,966.0 | 167,580.4 | 1.85 | 0.79 | 0.80 |
| random | 1000000 | csr | critical | 0.1% | 2 | 1112611 → 1157119 | 240,394.8 | 122,254.3 | 93,019.9 | 1.97 | 0.76 | 0.77 |
| random | 1000000 | csr | critical | 0.1% | 4 | 1112611 → 1157119 | 146,840.2 | 74,974.2 | 54,220.2 | 1.96 | 0.72 | 0.74 |
| random | 1000000 | csr | critical | 0.1% | 6 | 1112611 → 1157119 | 116,371.2 | 62,948.6 | 46,280.0 | 1.85 | 0.74 | 0.76 |
| random | 1000000 | csr | critical | 1% | 1 | 1338564 → 1475803 | 481,953.5 | 289,290.1 | 168,905.1 | 1.67 | 0.58 | 0.62 |
| random | 1000000 | csr | critical | 1% | 2 | 1338564 → 1475803 | 303,691.8 | 174,964.4 | 92,348.6 | 1.74 | 0.53 | 0.58 |
| random | 1000000 | csr | critical | 1% | 4 | 1338564 → 1475803 | 189,168.3 | 109,127.4 | 54,236.6 | 1.73 | 0.50 | 0.58 |
| random | 1000000 | csr | critical | 1% | 6 | 1338564 → 1475803 | 150,607.5 | 91,549.0 | 46,100.6 | 1.65 | 0.50 | 0.61 |
| random | 1000000 | csr | distributed | 0.01% | 1 | 5699 → 5699 | 2,144.3 | 2,140.9 | 167,419.0 | 1.00 | 78.20 | 86.65 |
| random | 1000000 | csr | distributed | 0.01% | 2 | 5699 → 5699 | 2,143.6 | 2,185.5 | 91,913.8 | 0.98 | 42.06 | 46.59 |
| random | 1000000 | csr | distributed | 0.01% | 4 | 5699 → 5699 | 2,149.5 | 2,198.9 | 54,322.1 | 0.98 | 24.70 | 27.30 |
| random | 1000000 | csr | distributed | 0.01% | 6 | 5699 → 5699 | 2,185.6 | 2,193.3 | 46,236.9 | 1.00 | 21.08 | 23.28 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 181814 → 181961 | 54,178.4 | 54,184.7 | 168,742.3 | 1.00 | 3.11 | 3.22 |
| random | 1000000 | csr | distributed | 0.1% | 2 | 181814 → 181961 | 40,914.3 | 41,301.7 | 92,869.7 | 0.99 | 2.25 | 2.35 |
| random | 1000000 | csr | distributed | 0.1% | 4 | 181814 → 181961 | 32,244.1 | 32,511.3 | 54,386.6 | 0.99 | 1.67 | 1.77 |
| random | 1000000 | csr | distributed | 0.1% | 6 | 181814 → 181961 | 27,970.3 | 27,989.4 | 46,466.3 | 1.00 | 1.66 | 1.77 |
| random | 1000000 | csr | distributed | 1% | 1 | 1030288 → 1221547 | 351,334.6 | 241,620.2 | 168,763.5 | 1.45 | 0.70 | 0.75 |
| random | 1000000 | csr | distributed | 1% | 2 | 1030288 → 1221547 | 224,210.4 | 149,181.2 | 92,707.6 | 1.50 | 0.62 | 0.70 |
| random | 1000000 | csr | distributed | 1% | 4 | 1030288 → 1221547 | 144,727.3 | 95,780.5 | 54,659.8 | 1.51 | 0.57 | 0.70 |
| random | 1000000 | csr | distributed | 1% | 6 | 1030288 → 1221547 | 115,838.5 | 82,159.8 | 46,338.8 | 1.41 | 0.56 | 0.71 |
| random | 1000000 | csr | localized | 0.01% | 1 | 2694 → 2694 | 1,218.5 | 1,223.4 | 168,765.8 | 1.00 | 137.95 | 160.57 |
| random | 1000000 | csr | localized | 0.01% | 2 | 2694 → 2694 | 1,219.9 | 1,221.1 | 92,633.8 | 1.00 | 75.86 | 88.37 |
| random | 1000000 | csr | localized | 0.01% | 4 | 2694 → 2694 | 1,225.6 | 1,228.0 | 54,350.0 | 1.00 | 44.26 | 51.80 |
| random | 1000000 | csr | localized | 0.01% | 6 | 2694 → 2694 | 1,222.1 | 1,226.6 | 46,587.1 | 1.00 | 37.98 | 44.20 |
| random | 1000000 | csr | localized | 0.1% | 1 | 58534 → 58544 | 20,390.9 | 20,371.3 | 168,925.3 | 1.00 | 8.29 | 8.94 |
| random | 1000000 | csr | localized | 0.1% | 2 | 58534 → 58544 | 16,032.9 | 15,901.9 | 93,586.7 | 1.01 | 5.89 | 6.49 |
| random | 1000000 | csr | localized | 0.1% | 4 | 58534 → 58544 | 14,440.4 | 14,302.7 | 54,250.2 | 1.01 | 3.79 | 4.23 |
| random | 1000000 | csr | localized | 0.1% | 6 | 58534 → 58544 | 13,540.0 | 13,569.3 | 46,303.7 | 1.00 | 3.41 | 3.83 |
| random | 1000000 | csr | localized | 1% | 1 | 1049201 → 1064799 | 366,685.8 | 194,360.5 | 168,837.2 | 1.89 | 0.87 | 0.93 |
| random | 1000000 | csr | localized | 1% | 2 | 1049201 → 1064799 | 237,178.6 | 113,702.1 | 93,569.2 | 2.09 | 0.82 | 0.93 |
| random | 1000000 | csr | localized | 1% | 4 | 1049201 → 1064799 | 148,584.6 | 74,196.9 | 54,534.0 | 2.00 | 0.73 | 0.90 |
| random | 1000000 | csr | localized | 1% | 6 | 1049201 → 1064799 | 120,606.2 | 64,276.6 | 46,215.5 | 1.88 | 0.72 | 0.91 |
| random | 1000000 | csr_level | critical | 0.01% | 1 | 1022760 → 1045228 | 127,821.0 | 36,787.6 | 47,161.7 | 3.47 | 1.28 | 1.29 |
| random | 1000000 | csr_level | critical | 0.01% | 2 | 1022760 → 1045228 | 101,291.7 | 21,273.0 | 21,579.1 | 4.76 | 1.01 | 1.02 |
| random | 1000000 | csr_level | critical | 0.01% | 4 | 1022760 → 1045228 | 69,203.2 | 13,430.3 | 12,012.2 | 5.15 | 0.89 | 0.91 |
| random | 1000000 | csr_level | critical | 0.01% | 6 | 1022760 → 1045228 | 57,531.8 | 10,900.1 | 8,969.5 | 5.28 | 0.82 | 0.84 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 1112611 → 1175020 | 147,392.1 | 51,914.0 | 47,349.9 | 2.84 | 0.91 | 0.94 |
| random | 1000000 | csr_level | critical | 0.1% | 2 | 1112611 → 1175020 | 114,757.6 | 32,947.5 | 21,753.1 | 3.48 | 0.66 | 0.69 |
| random | 1000000 | csr_level | critical | 0.1% | 4 | 1112611 → 1175020 | 77,505.4 | 21,742.8 | 12,001.2 | 3.56 | 0.55 | 0.60 |
| random | 1000000 | csr_level | critical | 0.1% | 6 | 1112611 → 1175020 | 64,292.9 | 18,076.2 | 8,952.5 | 3.56 | 0.50 | 0.54 |
| random | 1000000 | csr_level | critical | 1% | 1 | 1338564 → 1570808 | 191,227.1 | 81,139.7 | 47,285.7 | 2.36 | 0.58 | 0.72 |
| random | 1000000 | csr_level | critical | 1% | 2 | 1338564 → 1570808 | 148,452.2 | 57,394.8 | 21,643.3 | 2.59 | 0.38 | 0.51 |
| random | 1000000 | csr_level | critical | 1% | 4 | 1338564 → 1570808 | 104,847.7 | 41,147.2 | 11,976.4 | 2.55 | 0.29 | 0.46 |
| random | 1000000 | csr_level | critical | 1% | 6 | 1338564 → 1570808 | 88,894.0 | 35,901.4 | 8,966.8 | 2.48 | 0.25 | 0.43 |
| random | 1000000 | csr_level | distributed | 0.01% | 1 | 5699 → 5699 | 1,610.1 | 1,604.2 | 47,339.3 | 1.00 | 29.51 | 34.29 |
| random | 1000000 | csr_level | distributed | 0.01% | 2 | 5699 → 5699 | 1,618.2 | 1,612.9 | 21,668.6 | 1.00 | 13.43 | 15.65 |
| random | 1000000 | csr_level | distributed | 0.01% | 4 | 5699 → 5699 | 1,615.3 | 1,619.5 | 12,023.5 | 1.00 | 7.42 | 8.61 |
| random | 1000000 | csr_level | distributed | 0.01% | 6 | 5699 → 5699 | 1,615.9 | 1,627.1 | 8,904.2 | 0.99 | 5.47 | 6.35 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 181814 → 186734 | 27,333.8 | 27,618.3 | 47,343.1 | 0.99 | 1.71 | 1.83 |
| random | 1000000 | csr_level | distributed | 0.1% | 2 | 181814 → 186734 | 21,708.5 | 21,895.6 | 21,613.9 | 0.99 | 0.99 | 1.08 |
| random | 1000000 | csr_level | distributed | 0.1% | 4 | 181814 → 186734 | 17,751.7 | 17,644.0 | 11,960.7 | 1.01 | 0.68 | 0.75 |
| random | 1000000 | csr_level | distributed | 0.1% | 6 | 181814 → 186734 | 16,500.4 | 16,416.2 | 8,939.4 | 1.01 | 0.54 | 0.61 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 1030288 → 1265039 | 156,471.4 | 79,616.6 | 47,499.5 | 1.97 | 0.60 | 0.76 |
| random | 1000000 | csr_level | distributed | 1% | 2 | 1030288 → 1265039 | 122,245.3 | 57,253.7 | 21,753.0 | 2.14 | 0.38 | 0.54 |
| random | 1000000 | csr_level | distributed | 1% | 4 | 1030288 → 1265039 | 85,932.4 | 42,477.1 | 12,031.0 | 2.02 | 0.28 | 0.47 |
| random | 1000000 | csr_level | distributed | 1% | 6 | 1030288 → 1265039 | 74,443.8 | 37,638.5 | 8,957.3 | 1.98 | 0.24 | 0.43 |
| random | 1000000 | csr_level | localized | 0.01% | 1 | 2694 → 2694 | 971.8 | 971.9 | 47,260.5 | 1.00 | 48.63 | 59.59 |
| random | 1000000 | csr_level | localized | 0.01% | 2 | 2694 → 2694 | 967.3 | 965.3 | 21,684.4 | 1.00 | 22.46 | 27.58 |
| random | 1000000 | csr_level | localized | 0.01% | 4 | 2694 → 2694 | 968.1 | 965.0 | 12,036.5 | 1.00 | 12.47 | 15.31 |
| random | 1000000 | csr_level | localized | 0.01% | 6 | 2694 → 2694 | 974.7 | 964.3 | 8,978.9 | 1.01 | 9.31 | 11.43 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 58534 → 58775 | 11,768.2 | 11,805.1 | 47,293.9 | 1.00 | 4.01 | 4.56 |
| random | 1000000 | csr_level | localized | 0.1% | 2 | 58534 → 58775 | 9,649.9 | 9,819.9 | 21,653.4 | 0.98 | 2.21 | 2.58 |
| random | 1000000 | csr_level | localized | 0.1% | 4 | 58534 → 58775 | 8,757.6 | 8,715.4 | 12,020.4 | 1.00 | 1.38 | 1.65 |
| random | 1000000 | csr_level | localized | 0.1% | 6 | 58534 → 58775 | 8,509.9 | 8,567.5 | 8,952.4 | 0.99 | 1.04 | 1.26 |
| random | 1000000 | csr_level | localized | 1% | 1 | 1049201 → 1076783 | 148,313.5 | 55,416.1 | 47,550.6 | 2.68 | 0.86 | 1.12 |
| random | 1000000 | csr_level | localized | 1% | 2 | 1049201 → 1076783 | 116,331.9 | 38,485.7 | 21,679.2 | 3.02 | 0.56 | 0.86 |
| random | 1000000 | csr_level | localized | 1% | 4 | 1049201 → 1076783 | 83,163.4 | 29,174.7 | 11,991.3 | 2.85 | 0.41 | 0.75 |
| random | 1000000 | csr_level | localized | 1% | 6 | 1049201 → 1076783 | 72,192.8 | 26,259.7 | 8,957.9 | 2.75 | 0.34 | 0.68 |
| reconvergent | 100000 | csr | critical | 0.01% | 1 | 136503 → 150448 | 16,656.4 | 9,195.9 | 6,120.9 | 1.81 | 0.67 | 0.67 |
| reconvergent | 100000 | csr | critical | 0.01% | 2 | 136503 → 150448 | 13,396.2 | 5,491.1 | 3,479.9 | 2.44 | 0.63 | 0.64 |
| reconvergent | 100000 | csr | critical | 0.01% | 4 | 136503 → 150448 | 9,499.9 | 3,362.1 | 2,038.6 | 2.83 | 0.61 | 0.61 |
| reconvergent | 100000 | csr | critical | 0.01% | 6 | 136503 → 150448 | 9,371.8 | 3,323.1 | 2,052.4 | 2.82 | 0.62 | 0.62 |
| reconvergent | 100000 | csr | critical | 0.1% | 1 | 168334 → 179707 | 20,522.1 | 10,014.4 | 6,166.0 | 2.05 | 0.62 | 0.62 |
| reconvergent | 100000 | csr | critical | 0.1% | 2 | 168334 → 179707 | 16,135.8 | 5,993.9 | 3,464.4 | 2.69 | 0.58 | 0.59 |
| reconvergent | 100000 | csr | critical | 0.1% | 4 | 168334 → 179707 | 10,859.4 | 3,745.2 | 2,025.1 | 2.90 | 0.54 | 0.56 |
| reconvergent | 100000 | csr | critical | 0.1% | 6 | 168334 → 179707 | 11,061.6 | 3,715.3 | 2,041.3 | 2.98 | 0.55 | 0.56 |
| reconvergent | 100000 | csr | critical | 1% | 1 | 188266 → 193467 | 23,259.7 | 11,491.4 | 6,318.5 | 2.02 | 0.55 | 0.59 |
| reconvergent | 100000 | csr | critical | 1% | 2 | 188266 → 193467 | 17,910.4 | 6,969.7 | 3,467.1 | 2.57 | 0.50 | 0.56 |
| reconvergent | 100000 | csr | critical | 1% | 4 | 188266 → 193467 | 12,051.6 | 4,523.5 | 2,014.9 | 2.66 | 0.45 | 0.54 |
| reconvergent | 100000 | csr | critical | 1% | 6 | 188266 → 193467 | 12,157.0 | 4,487.7 | 2,038.0 | 2.71 | 0.45 | 0.56 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1 | 1107 → 1107 | 156.9 | 173.4 | 6,213.3 | 0.90 | 35.84 | 38.74 |
| reconvergent | 100000 | csr | distributed | 0.01% | 2 | 1107 → 1107 | 159.9 | 156.3 | 3,517.1 | 1.02 | 22.50 | 24.48 |
| reconvergent | 100000 | csr | distributed | 0.01% | 4 | 1107 → 1107 | 158.6 | 157.7 | 2,065.4 | 1.01 | 13.09 | 14.26 |
| reconvergent | 100000 | csr | distributed | 0.01% | 6 | 1107 → 1107 | 158.2 | 157.0 | 2,076.1 | 1.01 | 13.22 | 14.40 |
| reconvergent | 100000 | csr | distributed | 0.1% | 1 | 12792 → 13288 | 1,389.2 | 1,427.3 | 6,154.9 | 0.97 | 4.31 | 4.62 |
| reconvergent | 100000 | csr | distributed | 0.1% | 2 | 12792 → 13288 | 1,415.9 | 1,378.5 | 3,475.1 | 1.03 | 2.52 | 2.71 |
| reconvergent | 100000 | csr | distributed | 0.1% | 4 | 12792 → 13288 | 1,387.8 | 1,374.1 | 2,072.8 | 1.01 | 1.51 | 1.62 |
| reconvergent | 100000 | csr | distributed | 0.1% | 6 | 12792 → 13288 | 1,393.5 | 1,381.9 | 2,060.1 | 1.01 | 1.49 | 1.60 |
| reconvergent | 100000 | csr | distributed | 1% | 1 | 161035 → 181892 | 20,088.0 | 11,398.0 | 6,148.0 | 1.76 | 0.54 | 0.58 |
| reconvergent | 100000 | csr | distributed | 1% | 2 | 161035 → 181892 | 15,869.7 | 7,254.0 | 3,439.5 | 2.19 | 0.47 | 0.54 |
| reconvergent | 100000 | csr | distributed | 1% | 4 | 161035 → 181892 | 11,707.8 | 4,781.8 | 2,024.4 | 2.45 | 0.42 | 0.51 |
| reconvergent | 100000 | csr | distributed | 1% | 6 | 161035 → 181892 | 11,634.8 | 4,680.7 | 2,043.7 | 2.49 | 0.44 | 0.53 |
| reconvergent | 100000 | csr | localized | 0.01% | 1 | 826 → 826 | 114.3 | 113.4 | 6,162.4 | 1.01 | 54.33 | 60.52 |
| reconvergent | 100000 | csr | localized | 0.01% | 2 | 826 → 826 | 114.4 | 113.0 | 3,562.9 | 1.01 | 31.52 | 35.06 |
| reconvergent | 100000 | csr | localized | 0.01% | 4 | 826 → 826 | 118.3 | 113.5 | 2,104.3 | 1.04 | 18.54 | 20.65 |
| reconvergent | 100000 | csr | localized | 0.01% | 6 | 826 → 826 | 112.9 | 112.5 | 2,068.9 | 1.00 | 18.40 | 20.48 |
| reconvergent | 100000 | csr | localized | 0.1% | 1 | 13527 → 16521 | 1,492.4 | 1,702.2 | 6,161.2 | 0.88 | 3.62 | 3.81 |
| reconvergent | 100000 | csr | localized | 0.1% | 2 | 13527 → 16521 | 1,553.5 | 1,668.9 | 3,523.5 | 0.93 | 2.11 | 2.23 |
| reconvergent | 100000 | csr | localized | 0.1% | 4 | 13527 → 16521 | 1,552.5 | 1,385.0 | 2,064.2 | 1.12 | 1.49 | 1.59 |
| reconvergent | 100000 | csr | localized | 0.1% | 6 | 13527 → 16521 | 1,558.3 | 1,502.4 | 2,066.6 | 1.04 | 1.38 | 1.46 |
| reconvergent | 100000 | csr | localized | 1% | 1 | 69800 → 87456 | 9,442.3 | 6,912.8 | 6,142.4 | 1.37 | 0.89 | 0.98 |
| reconvergent | 100000 | csr | localized | 1% | 2 | 69800 → 87456 | 7,719.4 | 4,500.6 | 3,457.6 | 1.72 | 0.77 | 0.90 |
| reconvergent | 100000 | csr | localized | 1% | 4 | 69800 → 87456 | 5,884.6 | 2,966.1 | 2,040.6 | 1.98 | 0.69 | 0.89 |
| reconvergent | 100000 | csr | localized | 1% | 6 | 69800 → 87456 | 5,957.2 | 2,962.4 | 2,049.2 | 2.01 | 0.69 | 0.90 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 1 | 136503 → 151719 | 8,871.5 | 3,805.7 | 2,757.6 | 2.33 | 0.72 | 0.73 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 2 | 136503 → 151719 | 9,890.8 | 2,318.8 | 1,567.3 | 4.27 | 0.68 | 0.68 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 4 | 136503 → 151719 | 8,562.5 | 1,467.5 | 1,006.1 | 5.83 | 0.69 | 0.69 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 6 | 136503 → 151719 | 8,515.4 | 1,503.4 | 1,017.2 | 5.66 | 0.68 | 0.68 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 1 | 168334 → 182279 | 10,829.6 | 3,969.1 | 2,751.0 | 2.73 | 0.69 | 0.71 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 2 | 168334 → 182279 | 12,318.6 | 2,530.3 | 1,567.4 | 4.87 | 0.62 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 4 | 168334 → 182279 | 10,306.7 | 1,700.1 | 1,009.1 | 6.06 | 0.59 | 0.63 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 6 | 168334 → 182279 | 10,353.5 | 1,738.7 | 1,017.2 | 5.95 | 0.59 | 0.62 |
| reconvergent | 100000 | csr_level | critical | 1% | 1 | 188266 → 194690 | 12,332.9 | 4,681.9 | 2,759.9 | 2.63 | 0.59 | 0.72 |
| reconvergent | 100000 | csr_level | critical | 1% | 2 | 188266 → 194690 | 13,887.4 | 3,241.4 | 1,556.2 | 4.28 | 0.48 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 1% | 4 | 188266 → 194690 | 11,885.7 | 2,438.6 | 995.4 | 4.87 | 0.41 | 0.62 |
| reconvergent | 100000 | csr_level | critical | 1% | 6 | 188266 → 194690 | 11,856.9 | 2,462.2 | 1,003.4 | 4.82 | 0.41 | 0.61 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1 | 1107 → 1107 | 153.0 | 152.9 | 2,750.4 | 1.00 | 17.99 | 19.54 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 2 | 1107 → 1107 | 159.8 | 151.8 | 1,563.4 | 1.05 | 10.30 | 11.21 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 4 | 1107 → 1107 | 160.9 | 150.9 | 1,000.2 | 1.07 | 6.63 | 7.22 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 6 | 1107 → 1107 | 159.8 | 150.1 | 1,005.7 | 1.06 | 6.70 | 7.30 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 1 | 12792 → 13961 | 1,238.0 | 1,209.4 | 2,756.6 | 1.02 | 2.28 | 2.50 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 2 | 12792 → 13961 | 1,234.0 | 1,276.9 | 1,562.8 | 0.97 | 1.22 | 1.34 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 4 | 12792 → 13961 | 1,234.0 | 1,186.9 | 990.3 | 1.04 | 0.83 | 0.92 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 6 | 12792 → 13961 | 1,236.7 | 1,203.0 | 1,000.0 | 1.03 | 0.83 | 0.91 |
| reconvergent | 100000 | csr_level | distributed | 1% | 1 | 161035 → 185137 | 11,207.5 | 5,189.1 | 2,756.2 | 2.16 | 0.53 | 0.64 |
| reconvergent | 100000 | csr_level | distributed | 1% | 2 | 161035 → 185137 | 12,286.4 | 3,602.3 | 1,564.6 | 3.41 | 0.43 | 0.58 |
| reconvergent | 100000 | csr_level | distributed | 1% | 4 | 161035 → 185137 | 10,621.4 | 2,700.0 | 993.9 | 3.93 | 0.37 | 0.56 |
| reconvergent | 100000 | csr_level | distributed | 1% | 6 | 161035 → 185137 | 10,656.9 | 2,723.8 | 1,009.0 | 3.91 | 0.37 | 0.56 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 1 | 826 → 826 | 112.7 | 102.9 | 2,764.2 | 1.10 | 26.86 | 29.84 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 2 | 826 → 826 | 110.7 | 103.4 | 1,582.1 | 1.07 | 15.30 | 17.07 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 4 | 826 → 826 | 108.1 | 103.8 | 997.6 | 1.04 | 9.61 | 10.69 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 6 | 826 → 826 | 107.5 | 102.7 | 999.8 | 1.05 | 9.73 | 10.83 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 1 | 13527 → 25700 | 975.8 | 1,082.0 | 2,770.4 | 0.90 | 2.56 | 2.76 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 2 | 13527 → 25700 | 1,048.7 | 876.6 | 1,565.9 | 1.20 | 1.79 | 1.96 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 4 | 13527 → 25700 | 1,059.8 | 723.4 | 996.9 | 1.47 | 1.38 | 1.55 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 6 | 13527 → 25700 | 1,065.2 | 754.6 | 1,007.5 | 1.41 | 1.34 | 1.49 |
| reconvergent | 100000 | csr_level | localized | 1% | 1 | 69800 → 89370 | 5,199.8 | 3,257.1 | 2,750.0 | 1.60 | 0.84 | 0.97 |
| reconvergent | 100000 | csr_level | localized | 1% | 2 | 69800 → 89370 | 5,552.8 | 2,084.4 | 1,563.3 | 2.66 | 0.75 | 0.94 |
| reconvergent | 100000 | csr_level | localized | 1% | 4 | 69800 → 89370 | 4,890.1 | 1,559.1 | 1,000.4 | 3.14 | 0.64 | 0.88 |
| reconvergent | 100000 | csr_level | localized | 1% | 6 | 69800 → 89370 | 4,857.6 | 1,550.5 | 1,004.8 | 3.13 | 0.65 | 0.90 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1 | 1237510 → 1530261 | 446,182.6 | 219,660.1 | 153,870.5 | 2.03 | 0.70 | 0.70 |
| reconvergent | 1000000 | csr | critical | 0.01% | 2 | 1237510 → 1530261 | 269,894.3 | 122,304.9 | 82,916.1 | 2.21 | 0.68 | 0.68 |
| reconvergent | 1000000 | csr | critical | 0.01% | 4 | 1237510 → 1530261 | 162,057.6 | 71,729.8 | 48,151.9 | 2.26 | 0.67 | 0.67 |
| reconvergent | 1000000 | csr | critical | 0.01% | 6 | 1237510 → 1530261 | 120,841.1 | 58,003.2 | 41,449.8 | 2.08 | 0.71 | 0.72 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 1648663 → 1780961 | 630,318.6 | 245,789.9 | 153,690.9 | 2.56 | 0.63 | 0.63 |
| reconvergent | 1000000 | csr | critical | 0.1% | 2 | 1648663 → 1780961 | 342,914.9 | 135,780.1 | 83,257.7 | 2.53 | 0.61 | 0.62 |
| reconvergent | 1000000 | csr | critical | 0.1% | 4 | 1648663 → 1780961 | 197,229.3 | 79,801.6 | 47,824.1 | 2.47 | 0.60 | 0.61 |
| reconvergent | 1000000 | csr | critical | 0.1% | 6 | 1648663 → 1780961 | 148,724.5 | 64,636.2 | 41,525.4 | 2.30 | 0.64 | 0.66 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 1877097 → 1933829 | 729,601.6 | 272,282.4 | 154,189.0 | 2.68 | 0.57 | 0.60 |
| reconvergent | 1000000 | csr | critical | 1% | 2 | 1877097 → 1933829 | 382,034.3 | 155,994.9 | 82,835.9 | 2.45 | 0.53 | 0.59 |
| reconvergent | 1000000 | csr | critical | 1% | 4 | 1877097 → 1933829 | 230,111.9 | 98,265.2 | 48,841.0 | 2.34 | 0.50 | 0.60 |
| reconvergent | 1000000 | csr | critical | 1% | 6 | 1877097 → 1933829 | 176,011.7 | 82,527.1 | 41,490.2 | 2.13 | 0.50 | 0.63 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 1 | 7687 → 7687 | 2,653.3 | 2,644.1 | 154,785.6 | 1.00 | 58.54 | 63.50 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 2 | 7687 → 7687 | 2,642.9 | 2,658.6 | 83,017.8 | 0.99 | 31.23 | 33.84 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 4 | 7687 → 7687 | 2,653.8 | 2,658.4 | 48,184.5 | 1.00 | 18.13 | 19.64 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 6 | 7687 → 7687 | 2,656.7 | 2,655.7 | 41,621.5 | 1.00 | 15.67 | 16.98 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 374199 → 457638 | 117,184.0 | 116,518.3 | 153,921.9 | 1.01 | 1.32 | 1.34 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 2 | 374199 → 457638 | 82,786.1 | 76,625.0 | 83,058.2 | 1.08 | 1.08 | 1.11 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 4 | 374199 → 457638 | 54,846.3 | 50,415.1 | 47,945.9 | 1.09 | 0.95 | 0.98 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 6 | 374199 → 457638 | 43,405.3 | 41,854.6 | 41,448.4 | 1.04 | 0.99 | 1.03 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 1508836 → 1813562 | 558,785.4 | 267,087.1 | 153,646.8 | 2.09 | 0.58 | 0.61 |
| reconvergent | 1000000 | csr | distributed | 1% | 2 | 1508836 → 1813562 | 337,343.9 | 155,128.8 | 83,789.2 | 2.17 | 0.54 | 0.60 |
| reconvergent | 1000000 | csr | distributed | 1% | 4 | 1508836 → 1813562 | 207,839.8 | 97,427.2 | 48,659.7 | 2.13 | 0.50 | 0.60 |
| reconvergent | 1000000 | csr | distributed | 1% | 6 | 1508836 → 1813562 | 158,630.8 | 81,823.7 | 41,442.6 | 1.94 | 0.51 | 0.63 |
| reconvergent | 1000000 | csr | localized | 0.01% | 1 | 11514 → 11514 | 3,873.8 | 3,883.1 | 153,549.0 | 1.00 | 39.54 | 41.38 |
| reconvergent | 1000000 | csr | localized | 0.01% | 2 | 11514 → 11514 | 3,241.0 | 3,254.2 | 83,124.7 | 1.00 | 25.54 | 26.99 |
| reconvergent | 1000000 | csr | localized | 0.01% | 4 | 11514 → 11514 | 3,244.2 | 3,230.5 | 47,529.7 | 1.00 | 14.71 | 15.55 |
| reconvergent | 1000000 | csr | localized | 0.01% | 6 | 11514 → 11514 | 3,268.8 | 3,226.9 | 41,392.0 | 1.01 | 12.83 | 13.55 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 105338 → 105338 | 33,001.8 | 33,046.2 | 153,837.4 | 1.00 | 4.66 | 4.87 |
| reconvergent | 1000000 | csr | localized | 0.1% | 2 | 105338 → 105338 | 24,254.6 | 24,250.0 | 83,262.5 | 1.00 | 3.43 | 3.66 |
| reconvergent | 1000000 | csr | localized | 0.1% | 4 | 105338 → 105338 | 17,355.8 | 17,221.4 | 48,510.3 | 1.01 | 2.82 | 3.08 |
| reconvergent | 1000000 | csr | localized | 0.1% | 6 | 105338 → 105338 | 15,219.1 | 15,191.5 | 41,424.9 | 1.00 | 2.73 | 3.02 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 795586 → 1039313 | 291,578.4 | 169,429.0 | 153,961.5 | 1.72 | 0.91 | 0.99 |
| reconvergent | 1000000 | csr | localized | 1% | 2 | 795586 → 1039313 | 182,311.2 | 101,997.7 | 84,533.6 | 1.79 | 0.83 | 0.96 |
| reconvergent | 1000000 | csr | localized | 1% | 4 | 795586 → 1039313 | 117,431.4 | 66,617.4 | 48,077.2 | 1.76 | 0.72 | 0.91 |
| reconvergent | 1000000 | csr | localized | 1% | 6 | 795586 → 1039313 | 91,214.6 | 56,590.3 | 41,407.9 | 1.61 | 0.73 | 0.97 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1 | 1237510 → 1569931 | 122,582.5 | 46,868.1 | 32,787.2 | 2.62 | 0.70 | 0.70 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 2 | 1237510 → 1569931 | 97,967.0 | 26,541.2 | 15,880.6 | 3.69 | 0.60 | 0.60 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 4 | 1237510 → 1569931 | 71,033.9 | 15,647.4 | 8,998.0 | 4.54 | 0.58 | 0.58 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 6 | 1237510 → 1569931 | 66,769.0 | 12,269.3 | 7,315.6 | 5.44 | 0.60 | 0.61 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 1648663 → 1813372 | 163,874.4 | 48,474.2 | 32,778.9 | 3.38 | 0.68 | 0.70 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 2 | 1648663 → 1813372 | 124,027.0 | 27,670.5 | 15,789.7 | 4.48 | 0.57 | 0.61 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 4 | 1648663 → 1813372 | 87,382.7 | 16,896.9 | 9,105.7 | 5.17 | 0.54 | 0.60 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 6 | 1648663 → 1813372 | 82,838.4 | 13,530.8 | 7,342.0 | 6.12 | 0.54 | 0.62 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 1877097 → 1946264 | 193,731.1 | 61,856.6 | 32,609.7 | 3.13 | 0.53 | 0.71 |
| reconvergent | 1000000 | csr_level | critical | 1% | 2 | 1877097 → 1946264 | 147,969.1 | 41,939.0 | 15,740.5 | 3.53 | 0.38 | 0.61 |
| reconvergent | 1000000 | csr_level | critical | 1% | 4 | 1877097 → 1946264 | 108,462.1 | 31,703.1 | 9,100.3 | 3.42 | 0.29 | 0.59 |
| reconvergent | 1000000 | csr_level | critical | 1% | 6 | 1877097 → 1946264 | 103,023.9 | 28,374.0 | 7,342.1 | 3.63 | 0.26 | 0.60 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 1 | 7687 → 7687 | 1,853.1 | 1,851.4 | 33,371.5 | 1.00 | 18.02 | 20.44 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 2 | 7687 → 7687 | 1,825.4 | 1,814.1 | 16,067.0 | 1.01 | 8.86 | 10.09 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 4 | 7687 → 7687 | 1,813.0 | 1,800.6 | 9,126.5 | 1.01 | 5.07 | 5.78 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 6 | 7687 → 7687 | 1,805.3 | 1,807.1 | 7,356.5 | 1.00 | 4.07 | 4.63 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 374199 → 589697 | 39,440.9 | 33,874.5 | 32,623.9 | 1.16 | 0.96 | 1.02 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 2 | 374199 → 589697 | 33,698.5 | 25,897.9 | 15,799.8 | 1.30 | 0.61 | 0.65 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 4 | 374199 → 589697 | 26,167.0 | 19,735.8 | 9,062.9 | 1.33 | 0.46 | 0.50 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 6 | 374199 → 589697 | 23,861.8 | 17,871.5 | 7,348.8 | 1.34 | 0.41 | 0.46 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 1508836 → 1851885 | 171,462.2 | 72,093.8 | 33,304.1 | 2.38 | 0.46 | 0.60 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 2 | 1508836 → 1851885 | 135,114.9 | 47,450.2 | 15,726.5 | 2.85 | 0.33 | 0.51 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 4 | 1508836 → 1851885 | 101,158.0 | 34,963.6 | 9,070.4 | 2.89 | 0.26 | 0.49 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 6 | 1508836 → 1851885 | 95,370.8 | 30,843.9 | 7,341.0 | 3.09 | 0.24 | 0.52 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 1 | 11514 → 11514 | 1,938.3 | 1,944.9 | 32,760.8 | 1.00 | 16.84 | 18.19 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 2 | 11514 → 11514 | 1,757.5 | 1,737.1 | 15,694.2 | 1.01 | 9.03 | 9.86 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 4 | 11514 → 11514 | 1,745.4 | 1,755.0 | 9,145.2 | 0.99 | 5.21 | 5.69 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 6 | 11514 → 11514 | 1,762.6 | 1,742.4 | 7,354.0 | 1.01 | 4.22 | 4.61 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 105338 → 105338 | 13,631.1 | 13,624.1 | 32,579.5 | 1.00 | 2.39 | 2.64 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 2 | 105338 → 105338 | 11,824.9 | 11,622.1 | 15,779.5 | 1.02 | 1.36 | 1.53 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 4 | 105338 → 105338 | 9,350.1 | 9,323.1 | 9,148.4 | 1.00 | 0.98 | 1.14 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 6 | 105338 → 105338 | 8,796.6 | 8,797.9 | 7,332.4 | 1.00 | 0.83 | 0.98 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 795586 → 1069623 | 92,745.7 | 46,840.4 | 33,284.8 | 1.98 | 0.71 | 0.95 |
| reconvergent | 1000000 | csr_level | localized | 1% | 2 | 795586 → 1069623 | 73,886.7 | 31,764.8 | 15,792.3 | 2.33 | 0.50 | 0.79 |
| reconvergent | 1000000 | csr_level | localized | 1% | 4 | 795586 → 1069623 | 57,838.4 | 23,692.1 | 9,151.2 | 2.44 | 0.39 | 0.76 |
| reconvergent | 1000000 | csr_level | localized | 1% | 6 | 795586 → 1069623 | 54,656.9 | 21,071.2 | 7,346.2 | 2.59 | 0.35 | 0.78 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 69.3 |
| layered | 1000000 | 653.5 |
| random | 100000 | 71.2 |
| random | 1000000 | 667.8 |
| reconvergent | 100000 | 69.4 |
| reconvergent | 1000000 | 655.0 |

139 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_hybrid/t2; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_hybrid/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_hybrid/t2; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr_level/incremental/parallel_buckets/t6; layered/100000/csr_level/incremental/parallel_hybrid/t4; layered/100000/csr_level/incremental/parallel_buckets/t4; layered/100000/csr_level/full_recompute/level_parallel_spin_merged/t4

