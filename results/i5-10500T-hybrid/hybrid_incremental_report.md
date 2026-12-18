# Timing Graph Lab — results summary

- rows: 38916; commits: ffa8007aa878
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
| layered | 100000 | critical | 0.01% | 40 | level_buckets | 99867 | 106506 | 86846 | 14,501.5 | 6,218.7 | 0.43 |
| layered | 100000 | distributed | 0.01% | 40 | level_buckets | 99810 | 556 | 119 | 98.94 | 6,422.3 | 64.91 |
| layered | 100000 | localized | 0.01% | 40 | level_buckets | 93055 | 668 | 163 | 113.8 | 6,407.4 | 56.32 |
| layered | 100000 | critical | 0.1% | 396 | level_buckets | 99906 | 168444 | 98623 | 22,685.6 | 6,339.8 | 0.28 |
| layered | 100000 | distributed | 0.1% | 396 | level_buckets | 99896 | 24583 | 6915 | 2,949.8 | 6,149.3 | 2.08 |
| layered | 100000 | localized | 0.1% | 396 | level_buckets | 96225 | 6817 | 1949 | 952.5 | 6,332.7 | 6.65 |
| layered | 100000 | critical | 1% | 3960 | level_buckets | 99930 | 188588 | 99859 | 24,999.0 | 6,184.3 | 0.25 |
| layered | 100000 | distributed | 1% | 3960 | level_buckets | 99937 | 145196 | 69102 | 20,163.3 | 6,206.6 | 0.31 |
| layered | 100000 | localized | 1% | 3960 | level_buckets | 99142 | 76011 | 42759 | 11,255.0 | 6,375.2 | 0.57 |
| layered | 1000000 | critical | 0.01% | 396 | level_buckets | 998767 | 1378044 | 875470 | 478,654.4 | 152,349.8 | 0.32 |
| layered | 1000000 | distributed | 0.01% | 396 | level_buckets | 998741 | 22904 | 5756 | 7,087.8 | 158,224.8 | 22.32 |
| layered | 1000000 | localized | 0.01% | 396 | level_buckets | 939436 | 9118 | 2377 | 2,934.9 | 155,067.1 | 52.84 |
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 653,075.6 | 157,858.8 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 73,290.0 | 159,747.6 | 2.18 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 39,716.5 | 156,470.9 | 3.94 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 741,203.3 | 157,346.7 | 0.21 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 570,757.7 | 154,246.5 | 0.27 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 344,770.8 | 159,251.6 | 0.46 |
| random | 100000 | critical | 0.01% | 40 | level_buckets | 98229 | 102974 | 98065 | 12,537.2 | 6,803.5 | 0.54 |
| random | 100000 | distributed | 0.01% | 40 | level_buckets | 89358 | 182 | 26 | 47.90 | 6,947.2 | 145.05 |
| random | 100000 | localized | 0.01% | 40 | level_buckets | 71628 | 2133 | 393 | 269.2 | 6,583.5 | 24.45 |
| random | 100000 | critical | 0.1% | 400 | level_buckets | 98441 | 109518 | 98162 | 13,385.2 | 6,562.0 | 0.49 |
| random | 100000 | distributed | 0.1% | 400 | level_buckets | 97639 | 6419 | 1810 | 951.7 | 6,874.4 | 7.22 |
| random | 100000 | localized | 0.1% | 400 | level_buckets | 60052 | 4293 | 1485 | 672.2 | 6,681.8 | 9.94 |
| random | 100000 | critical | 1% | 4000 | level_buckets | 98815 | 131247 | 98586 | 16,906.4 | 6,533.0 | 0.39 |
| random | 100000 | distributed | 1% | 4000 | level_buckets | 98711 | 77330 | 33803 | 10,251.2 | 6,851.8 | 0.67 |
| random | 100000 | localized | 1% | 4000 | level_buckets | 98485 | 52087 | 14608 | 6,092.9 | 6,816.4 | 1.12 |
| random | 1000000 | critical | 0.01% | 400 | level_buckets | 982207 | 1022760 | 980594 | 341,609.8 | 168,124.1 | 0.49 |
| random | 1000000 | distributed | 0.01% | 400 | level_buckets | 980410 | 5699 | 1366 | 2,172.0 | 172,075.1 | 79.22 |
| random | 1000000 | localized | 0.01% | 400 | level_buckets | 840122 | 2694 | 623 | 1,210.4 | 169,239.4 | 139.82 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 379,829.9 | 168,520.2 | 0.44 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 54,593.3 | 168,753.6 | 3.09 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,389.0 | 171,181.7 | 8.40 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 472,891.6 | 168,542.0 | 0.36 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 355,610.3 | 168,471.5 | 0.47 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 362,015.9 | 168,956.7 | 0.47 |
| reconvergent | 100000 | critical | 0.01% | 40 | level_buckets | 99605 | 136503 | 81745 | 17,204.7 | 6,242.4 | 0.36 |
| reconvergent | 100000 | distributed | 0.01% | 40 | level_buckets | 99815 | 1107 | 272 | 165.0 | 6,342.8 | 38.45 |
| reconvergent | 100000 | localized | 0.01% | 40 | level_buckets | 91992 | 826 | 203 | 118.5 | 6,176.3 | 52.10 |
| reconvergent | 100000 | critical | 0.1% | 396 | level_buckets | 99920 | 168334 | 98993 | 20,813.1 | 6,101.2 | 0.29 |
| reconvergent | 100000 | distributed | 0.1% | 396 | level_buckets | 99897 | 12792 | 3355 | 1,489.9 | 6,308.5 | 4.23 |
| reconvergent | 100000 | localized | 0.1% | 396 | level_buckets | 98016 | 13527 | 3801 | 1,555.0 | 6,174.0 | 3.97 |
| reconvergent | 100000 | critical | 1% | 3960 | level_buckets | 99975 | 188266 | 99884 | 23,073.0 | 6,112.4 | 0.26 |
| reconvergent | 100000 | distributed | 1% | 3960 | level_buckets | 99962 | 161035 | 94246 | 20,786.5 | 6,239.9 | 0.30 |
| reconvergent | 100000 | localized | 1% | 3960 | level_buckets | 98273 | 69800 | 34622 | 9,539.5 | 6,163.5 | 0.65 |
| reconvergent | 1000000 | critical | 0.01% | 396 | level_buckets | 998647 | 1237510 | 653332 | 447,965.8 | 153,347.2 | 0.34 |
| reconvergent | 1000000 | distributed | 0.01% | 396 | level_buckets | 998340 | 7687 | 1754 | 2,614.7 | 154,174.7 | 58.97 |
| reconvergent | 1000000 | localized | 0.01% | 396 | level_buckets | 915365 | 11514 | 3089 | 3,775.8 | 154,210.6 | 40.84 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 636,663.7 | 153,800.4 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 114,576.9 | 153,266.9 | 1.34 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 32,434.6 | 153,441.9 | 4.73 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 717,393.6 | 154,082.6 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 551,033.6 | 153,428.7 | 0.28 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 290,806.8 | 153,678.6 | 0.53 |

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
| layered | 100000 | critical | 0.01% | full recompute | 3,560.5 | 1,753.1 | 2.03 |
| layered | 100000 | distributed | 0.01% | full recompute | 3,602.4 | 1,765.8 | 2.04 |
| layered | 100000 | localized | 0.01% | full recompute | 3,560.3 | 1,761.9 | 2.02 |
| layered | 100000 | critical | 0.1% | full recompute | 3,531.3 | 1,738.7 | 2.03 |
| layered | 100000 | distributed | 0.1% | full recompute | 3,535.6 | 1,755.6 | 2.01 |
| layered | 100000 | localized | 0.1% | full recompute | 3,537.4 | 1,741.2 | 2.03 |
| layered | 100000 | critical | 1% | full recompute | 3,496.3 | 1,745.9 | 2.00 |
| layered | 100000 | distributed | 1% | full recompute | 3,505.9 | 1,752.2 | 2.00 |
| layered | 100000 | localized | 1% | full recompute | 3,526.9 | 1,757.9 | 2.01 |
| layered | 100000 | critical | 0.01% | full recompute | 2,121.7 | 1,370.3 | 1.55 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,404.8 | 1,377.7 | 1.75 |
| layered | 100000 | localized | 0.01% | full recompute | 2,121.3 | 1,388.4 | 1.53 |
| layered | 100000 | critical | 0.1% | full recompute | 2,143.5 | 1,380.2 | 1.55 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,087.8 | 1,372.3 | 1.52 |
| layered | 100000 | localized | 0.1% | full recompute | 2,253.7 | 1,378.2 | 1.64 |
| layered | 100000 | critical | 1% | full recompute | 2,187.4 | 1,395.2 | 1.57 |
| layered | 100000 | distributed | 1% | full recompute | 2,676.4 | 1,384.8 | 1.93 |
| layered | 100000 | localized | 1% | full recompute | 2,084.2 | 1,388.4 | 1.50 |
| layered | 100000 | critical | 0.01% | full recompute | 2,783.9 | 1,391.4 | 2.00 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,979.2 | 1,414.2 | 2.11 |
| layered | 100000 | localized | 0.01% | full recompute | 2,779.6 | 1,368.8 | 2.03 |
| layered | 100000 | critical | 0.1% | full recompute | 2,727.3 | 1,391.2 | 1.96 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,723.4 | 1,457.5 | 1.87 |
| layered | 100000 | localized | 0.1% | full recompute | 2,898.6 | 1,449.3 | 2.00 |
| layered | 100000 | critical | 1% | full recompute | 2,853.7 | 1,436.2 | 1.99 |
| layered | 100000 | distributed | 1% | full recompute | 2,764.4 | 1,445.6 | 1.91 |
| layered | 100000 | localized | 1% | full recompute | 2,751.6 | 1,379.9 | 1.99 |
| layered | 100000 | critical | 0.01% | full recompute | 6,218.7 | 2,762.2 | 2.25 |
| layered | 100000 | distributed | 0.01% | full recompute | 6,422.3 | 2,762.3 | 2.33 |
| layered | 100000 | localized | 0.01% | full recompute | 6,407.4 | 2,749.5 | 2.33 |
| layered | 100000 | critical | 0.1% | full recompute | 6,339.8 | 2,774.2 | 2.29 |
| layered | 100000 | distributed | 0.1% | full recompute | 6,149.3 | 2,739.5 | 2.24 |
| layered | 100000 | localized | 0.1% | full recompute | 6,332.7 | 2,754.5 | 2.30 |
| layered | 100000 | critical | 1% | full recompute | 6,184.3 | 2,777.9 | 2.23 |
| layered | 100000 | distributed | 1% | full recompute | 6,206.6 | 2,786.0 | 2.23 |
| layered | 100000 | localized | 1% | full recompute | 6,375.2 | 2,755.1 | 2.31 |
| layered | 100000 | critical | 0.01% | hybrid_buckets | 7,087.7 | 2,706.5 | 2.62 |
| layered | 100000 | distributed | 0.01% | hybrid_buckets | 100.5 | 118.6 | 0.85 |
| layered | 100000 | localized | 0.01% | hybrid_buckets | 113.9 | 101.6 | 1.12 |
| layered | 100000 | critical | 0.1% | hybrid_buckets | 9,412.5 | 3,762.9 | 2.50 |
| layered | 100000 | distributed | 0.1% | hybrid_buckets | 2,961.3 | 1,820.2 | 1.63 |
| layered | 100000 | localized | 0.1% | hybrid_buckets | 1,498.4 | 789.4 | 1.90 |
| layered | 100000 | critical | 1% | hybrid_buckets | 10,270.6 | 4,425.1 | 2.32 |
| layered | 100000 | distributed | 1% | hybrid_buckets | 10,489.4 | 5,304.7 | 1.98 |
| layered | 100000 | localized | 1% | hybrid_buckets | 6,331.7 | 2,512.5 | 2.52 |
| layered | 100000 | critical | 0.01% | level_buckets | 14,501.5 | 6,497.9 | 2.23 |
| layered | 100000 | distributed | 0.01% | level_buckets | 98.94 | 114.8 | 0.86 |
| layered | 100000 | localized | 0.01% | level_buckets | 113.8 | 101.5 | 1.12 |
| layered | 100000 | critical | 0.1% | level_buckets | 22,685.6 | 10,261.6 | 2.21 |
| layered | 100000 | distributed | 0.1% | level_buckets | 2,949.8 | 1,960.0 | 1.51 |
| layered | 100000 | localized | 0.1% | level_buckets | 952.5 | 599.0 | 1.59 |
| layered | 100000 | critical | 1% | level_buckets | 24,999.0 | 11,893.7 | 2.10 |
| layered | 100000 | distributed | 1% | level_buckets | 20,163.3 | 10,052.8 | 2.01 |
| layered | 100000 | localized | 1% | level_buckets | 11,255.0 | 5,247.2 | 2.14 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 8,141.0 | 6,270.0 | 1.30 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 100.7 | 110.0 | 0.91 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 112.3 | 102.9 | 1.09 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 12,282.4 | 9,715.8 | 1.26 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,542.3 | 1,929.4 | 1.32 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 825.5 | 564.5 | 1.46 |
| layered | 100000 | critical | 1% | parallel_buckets | 14,084.2 | 11,375.1 | 1.24 |
| layered | 100000 | distributed | 1% | parallel_buckets | 11,180.7 | 8,724.1 | 1.28 |
| layered | 100000 | localized | 1% | parallel_buckets | 6,504.2 | 4,668.7 | 1.39 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 4,973.3 | 5,386.1 | 0.92 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 102.8 | 111.8 | 0.92 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 110.8 | 104.1 | 1.06 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 7,508.6 | 8,198.6 | 0.92 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,366.4 | 1,889.7 | 1.25 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 847.6 | 571.7 | 1.48 |
| layered | 100000 | critical | 1% | parallel_buckets | 9,078.8 | 10,079.7 | 0.90 |
| layered | 100000 | distributed | 1% | parallel_buckets | 8,356.9 | 7,450.6 | 1.12 |
| layered | 100000 | localized | 1% | parallel_buckets | 4,268.1 | 3,868.5 | 1.10 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 6,077.5 | 5,391.0 | 1.13 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 116.9 | 138.7 | 0.84 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 134.4 | 100.5 | 1.34 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 8,666.1 | 8,438.0 | 1.03 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 3,066.8 | 2,328.2 | 1.32 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 946.9 | 652.0 | 1.45 |
| layered | 100000 | critical | 1% | parallel_buckets | 10,589.0 | 10,287.9 | 1.03 |
| layered | 100000 | distributed | 1% | parallel_buckets | 8,966.1 | 7,941.3 | 1.13 |
| layered | 100000 | localized | 1% | parallel_buckets | 5,139.8 | 4,177.0 | 1.23 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 4,098.1 | 1,826.1 | 2.24 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 98.25 | 99.30 | 0.99 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 113.2 | 98.47 | 1.15 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 5,634.0 | 2,604.6 | 2.16 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,536.2 | 1,688.2 | 1.50 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 1,221.5 | 572.7 | 2.13 |
| layered | 100000 | critical | 1% | parallel_hybrid | 6,425.9 | 3,291.8 | 1.95 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 6,537.1 | 3,813.6 | 1.71 |
| layered | 100000 | localized | 1% | parallel_hybrid | 4,092.6 | 1,861.7 | 2.20 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 2,504.4 | 1,394.9 | 1.80 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 99.13 | 98.98 | 1.00 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 111.1 | 99.76 | 1.11 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 3,409.0 | 1,974.7 | 1.73 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,271.2 | 1,641.0 | 1.38 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 850.9 | 487.2 | 1.75 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,233.2 | 2,706.9 | 1.56 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 4,336.0 | 3,004.3 | 1.44 |
| layered | 100000 | localized | 1% | parallel_hybrid | 2,887.2 | 1,533.4 | 1.88 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 3,342.7 | 1,540.7 | 2.17 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 99.13 | 120.4 | 0.82 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 132.2 | 122.4 | 1.08 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 4,480.9 | 2,122.4 | 2.11 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,972.2 | 1,750.2 | 1.70 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 954.4 | 541.6 | 1.76 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,912.9 | 2,922.9 | 1.68 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 5,224.8 | 3,180.3 | 1.64 |
| layered | 100000 | localized | 1% | parallel_hybrid | 3,407.7 | 1,586.4 | 2.15 |
| layered | 1000000 | critical | 0.01% | full recompute | 83,914.5 | 14,716.1 | 5.70 |
| layered | 1000000 | distributed | 0.01% | full recompute | 85,617.5 | 14,880.0 | 5.75 |
| layered | 1000000 | localized | 0.01% | full recompute | 83,913.6 | 14,738.3 | 5.69 |
| layered | 1000000 | critical | 0.1% | full recompute | 88,738.7 | 14,791.7 | 6.00 |
| layered | 1000000 | distributed | 0.1% | full recompute | 84,495.3 | 14,893.9 | 5.67 |
| layered | 1000000 | localized | 0.1% | full recompute | 84,940.8 | 14,867.5 | 5.71 |
| layered | 1000000 | critical | 1% | full recompute | 81,939.8 | 14,773.2 | 5.55 |
| layered | 1000000 | distributed | 1% | full recompute | 83,804.9 | 14,649.4 | 5.72 |
| layered | 1000000 | localized | 1% | full recompute | 85,534.9 | 14,629.7 | 5.85 |
| layered | 1000000 | critical | 0.01% | full recompute | 50,491.9 | 8,864.1 | 5.70 |
| layered | 1000000 | distributed | 0.01% | full recompute | 53,315.8 | 8,950.6 | 5.96 |
| layered | 1000000 | localized | 0.01% | full recompute | 50,671.7 | 9,455.1 | 5.36 |
| layered | 1000000 | critical | 0.1% | full recompute | 56,644.6 | 8,878.7 | 6.38 |
| layered | 1000000 | distributed | 0.1% | full recompute | 50,624.4 | 8,925.3 | 5.67 |
| layered | 1000000 | localized | 0.1% | full recompute | 50,559.1 | 9,056.4 | 5.58 |
| layered | 1000000 | critical | 1% | full recompute | 48,225.9 | 9,057.4 | 5.32 |
| layered | 1000000 | distributed | 1% | full recompute | 47,989.7 | 9,183.5 | 5.23 |
| layered | 1000000 | localized | 1% | full recompute | 50,740.0 | 8,716.8 | 5.82 |
| layered | 1000000 | critical | 0.01% | full recompute | 51,022.8 | 8,300.8 | 6.15 |
| layered | 1000000 | distributed | 0.01% | full recompute | 52,004.4 | 8,307.1 | 6.26 |
| layered | 1000000 | localized | 0.01% | full recompute | 51,796.2 | 8,249.8 | 6.28 |
| layered | 1000000 | critical | 0.1% | full recompute | 53,736.5 | 8,344.8 | 6.44 |
| layered | 1000000 | distributed | 0.1% | full recompute | 49,766.2 | 8,268.3 | 6.02 |
| layered | 1000000 | localized | 0.1% | full recompute | 52,399.5 | 8,435.5 | 6.21 |
| layered | 1000000 | critical | 1% | full recompute | 41,570.7 | 8,436.6 | 4.93 |
| layered | 1000000 | distributed | 1% | full recompute | 41,845.6 | 8,340.3 | 5.02 |
| layered | 1000000 | localized | 1% | full recompute | 52,507.6 | 8,171.5 | 6.43 |
| layered | 1000000 | critical | 0.01% | full recompute | 152,349.8 | 29,722.0 | 5.13 |
| layered | 1000000 | distributed | 0.01% | full recompute | 158,224.8 | 29,916.1 | 5.29 |
| layered | 1000000 | localized | 0.01% | full recompute | 155,067.1 | 29,806.7 | 5.20 |
| layered | 1000000 | critical | 0.1% | full recompute | 157,858.8 | 29,923.8 | 5.28 |
| layered | 1000000 | distributed | 0.1% | full recompute | 159,747.6 | 29,766.9 | 5.37 |
| layered | 1000000 | localized | 0.1% | full recompute | 156,470.9 | 29,927.6 | 5.23 |
| layered | 1000000 | critical | 1% | full recompute | 157,346.7 | 29,712.9 | 5.30 |
| layered | 1000000 | distributed | 1% | full recompute | 154,246.5 | 29,918.3 | 5.16 |
| layered | 1000000 | localized | 1% | full recompute | 159,251.6 | 29,785.9 | 5.35 |
| layered | 1000000 | critical | 0.01% | hybrid_buckets | 197,678.3 | 40,531.9 | 4.88 |
| layered | 1000000 | distributed | 0.01% | hybrid_buckets | 7,088.9 | 4,466.6 | 1.59 |
| layered | 1000000 | localized | 0.01% | hybrid_buckets | 2,894.0 | 1,617.1 | 1.79 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets | 232,001.5 | 41,311.1 | 5.62 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets | 73,321.4 | 30,440.5 | 2.41 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets | 59,054.9 | 16,117.9 | 3.66 |
| layered | 1000000 | critical | 1% | hybrid_buckets | 245,059.4 | 55,315.8 | 4.43 |
| layered | 1000000 | distributed | 1% | hybrid_buckets | 239,361.1 | 66,584.8 | 3.59 |
| layered | 1000000 | localized | 1% | hybrid_buckets | 154,575.6 | 39,534.7 | 3.91 |
| layered | 1000000 | critical | 0.01% | level_buckets | 478,654.4 | 131,686.7 | 3.63 |
| layered | 1000000 | distributed | 0.01% | level_buckets | 7,087.8 | 4,447.2 | 1.59 |
| layered | 1000000 | localized | 0.01% | level_buckets | 2,934.9 | 1,628.9 | 1.80 |
| layered | 1000000 | critical | 0.1% | level_buckets | 653,075.6 | 160,215.6 | 4.08 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 73,290.0 | 30,501.6 | 2.40 |
| layered | 1000000 | localized | 0.1% | level_buckets | 39,716.5 | 16,109.2 | 2.47 |
| layered | 1000000 | critical | 1% | level_buckets | 741,203.3 | 184,316.6 | 4.02 |
| layered | 1000000 | distributed | 1% | level_buckets | 570,757.7 | 175,368.7 | 3.25 |
| layered | 1000000 | localized | 1% | level_buckets | 344,770.8 | 100,704.2 | 3.42 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 216,534.9 | 75,017.0 | 2.89 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,839.1 | 4,010.3 | 1.46 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,111.5 | 1,294.3 | 1.63 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 266,732.1 | 92,191.2 | 2.89 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 32,620.4 | 18,128.6 | 1.80 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 18,634.9 | 9,842.5 | 1.89 |
| layered | 1000000 | critical | 1% | parallel_buckets | 288,007.7 | 114,153.2 | 2.52 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 258,188.9 | 106,477.5 | 2.42 |
| layered | 1000000 | localized | 1% | parallel_buckets | 157,202.1 | 62,427.3 | 2.52 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 125,016.1 | 47,035.8 | 2.66 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,720.8 | 3,873.4 | 1.48 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,060.4 | 1,237.9 | 1.66 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 164,798.7 | 57,906.9 | 2.85 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 20,877.6 | 12,168.5 | 1.72 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 11,947.1 | 6,652.9 | 1.80 |
| layered | 1000000 | critical | 1% | parallel_buckets | 171,890.4 | 77,993.6 | 2.20 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 148,450.5 | 69,834.7 | 2.13 |
| layered | 1000000 | localized | 1% | parallel_buckets | 96,254.0 | 42,063.0 | 2.29 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 107,202.1 | 45,657.7 | 2.35 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,809.8 | 4,743.0 | 1.22 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,091.6 | 1,238.9 | 1.69 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 137,715.7 | 57,212.6 | 2.41 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 18,593.6 | 12,391.3 | 1.50 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 10,909.8 | 6,855.6 | 1.59 |
| layered | 1000000 | critical | 1% | parallel_buckets | 135,833.8 | 78,397.1 | 1.73 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 121,702.3 | 65,436.8 | 1.86 |
| layered | 1000000 | localized | 1% | parallel_buckets | 79,822.9 | 42,020.0 | 1.90 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 107,963.4 | 21,933.1 | 4.92 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,852.3 | 4,426.2 | 1.32 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,094.6 | 1,282.9 | 1.63 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 123,029.2 | 23,180.6 | 5.31 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 32,452.9 | 18,050.3 | 1.80 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 32,330.8 | 9,807.1 | 3.30 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 140,962.3 | 38,717.4 | 3.64 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 137,628.6 | 43,940.5 | 3.13 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 90,287.5 | 26,501.7 | 3.41 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 66,114.3 | 12,702.2 | 5.20 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,762.1 | 4,295.1 | 1.34 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,075.5 | 1,253.2 | 1.66 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 72,896.3 | 14,560.2 | 5.01 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 20,505.0 | 12,583.7 | 1.63 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 20,275.6 | 6,634.2 | 3.06 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 88,718.9 | 30,322.8 | 2.93 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 87,518.8 | 33,149.5 | 2.64 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 60,115.6 | 20,588.3 | 2.92 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 65,194.9 | 12,174.4 | 5.36 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 6,106.5 | 4,912.0 | 1.24 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,218.9 | 1,542.5 | 1.44 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 74,066.2 | 13,535.1 | 5.47 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 19,987.8 | 12,346.8 | 1.62 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 21,373.4 | 6,758.9 | 3.16 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 94,348.9 | 29,816.3 | 3.16 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 76,552.6 | 31,156.4 | 2.46 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 60,105.1 | 19,303.7 | 3.11 |
| random | 100000 | critical | 0.01% | full recompute | 3,697.4 | 2,050.2 | 1.80 |
| random | 100000 | distributed | 0.01% | full recompute | 3,902.2 | 2,047.0 | 1.91 |
| random | 100000 | localized | 0.01% | full recompute | 3,946.6 | 2,060.8 | 1.92 |
| random | 100000 | critical | 0.1% | full recompute | 3,782.6 | 2,044.0 | 1.85 |
| random | 100000 | distributed | 0.1% | full recompute | 3,889.9 | 2,047.9 | 1.90 |
| random | 100000 | localized | 0.1% | full recompute | 3,917.4 | 2,069.0 | 1.89 |
| random | 100000 | critical | 1% | full recompute | 3,732.3 | 2,048.0 | 1.82 |
| random | 100000 | distributed | 1% | full recompute | 3,849.4 | 2,048.5 | 1.88 |
| random | 100000 | localized | 1% | full recompute | 3,817.1 | 2,071.9 | 1.84 |
| random | 100000 | critical | 0.01% | full recompute | 2,397.0 | 1,224.1 | 1.96 |
| random | 100000 | distributed | 0.01% | full recompute | 2,436.0 | 1,222.1 | 1.99 |
| random | 100000 | localized | 0.01% | full recompute | 2,452.5 | 1,224.1 | 2.00 |
| random | 100000 | critical | 0.1% | full recompute | 2,396.3 | 1,220.4 | 1.96 |
| random | 100000 | distributed | 0.1% | full recompute | 2,413.9 | 1,221.4 | 1.98 |
| random | 100000 | localized | 0.1% | full recompute | 2,445.1 | 1,227.0 | 1.99 |
| random | 100000 | critical | 1% | full recompute | 2,406.2 | 1,238.2 | 1.94 |
| random | 100000 | distributed | 1% | full recompute | 2,372.9 | 1,221.5 | 1.94 |
| random | 100000 | localized | 1% | full recompute | 2,387.7 | 1,220.1 | 1.96 |
| random | 100000 | critical | 0.01% | full recompute | 1,992.2 | 980.7 | 2.03 |
| random | 100000 | distributed | 0.01% | full recompute | 2,006.0 | 1,077.0 | 1.86 |
| random | 100000 | localized | 0.01% | full recompute | 2,021.0 | 1,003.9 | 2.01 |
| random | 100000 | critical | 0.1% | full recompute | 1,974.1 | 979.9 | 2.01 |
| random | 100000 | distributed | 0.1% | full recompute | 2,020.0 | 974.1 | 2.07 |
| random | 100000 | localized | 0.1% | full recompute | 2,073.6 | 987.9 | 2.10 |
| random | 100000 | critical | 1% | full recompute | 1,994.1 | 981.5 | 2.03 |
| random | 100000 | distributed | 1% | full recompute | 1,979.4 | 974.0 | 2.03 |
| random | 100000 | localized | 1% | full recompute | 1,975.8 | 977.0 | 2.02 |
| random | 100000 | critical | 0.01% | full recompute | 6,803.5 | 4,109.7 | 1.66 |
| random | 100000 | distributed | 0.01% | full recompute | 6,947.2 | 4,122.0 | 1.69 |
| random | 100000 | localized | 0.01% | full recompute | 6,583.5 | 4,123.3 | 1.60 |
| random | 100000 | critical | 0.1% | full recompute | 6,562.0 | 4,100.5 | 1.60 |
| random | 100000 | distributed | 0.1% | full recompute | 6,874.4 | 4,111.2 | 1.67 |
| random | 100000 | localized | 0.1% | full recompute | 6,681.8 | 4,106.7 | 1.63 |
| random | 100000 | critical | 1% | full recompute | 6,533.0 | 4,081.5 | 1.60 |
| random | 100000 | distributed | 1% | full recompute | 6,851.8 | 4,099.7 | 1.67 |
| random | 100000 | localized | 1% | full recompute | 6,816.4 | 4,105.8 | 1.66 |
| random | 100000 | critical | 0.01% | hybrid_buckets | 6,151.0 | 2,978.9 | 2.06 |
| random | 100000 | distributed | 0.01% | hybrid_buckets | 47.94 | 49.75 | 0.96 |
| random | 100000 | localized | 0.01% | hybrid_buckets | 267.5 | 238.2 | 1.12 |
| random | 100000 | critical | 0.1% | hybrid_buckets | 7,139.3 | 3,616.8 | 1.97 |
| random | 100000 | distributed | 0.1% | hybrid_buckets | 1,010.5 | 886.0 | 1.14 |
| random | 100000 | localized | 0.1% | hybrid_buckets | 662.8 | 574.4 | 1.15 |
| random | 100000 | critical | 1% | hybrid_buckets | 10,326.7 | 5,809.6 | 1.78 |
| random | 100000 | distributed | 1% | hybrid_buckets | 9,111.6 | 5,459.8 | 1.67 |
| random | 100000 | localized | 1% | hybrid_buckets | 7,277.1 | 4,118.6 | 1.77 |
| random | 100000 | critical | 0.01% | level_buckets | 12,537.2 | 9,177.1 | 1.37 |
| random | 100000 | distributed | 0.01% | level_buckets | 47.90 | 51.38 | 0.93 |
| random | 100000 | localized | 0.01% | level_buckets | 269.2 | 241.3 | 1.12 |
| random | 100000 | critical | 0.1% | level_buckets | 13,385.2 | 9,979.3 | 1.34 |
| random | 100000 | distributed | 0.1% | level_buckets | 951.7 | 896.2 | 1.06 |
| random | 100000 | localized | 0.1% | level_buckets | 672.2 | 584.3 | 1.15 |
| random | 100000 | critical | 1% | level_buckets | 16,906.4 | 12,598.2 | 1.34 |
| random | 100000 | distributed | 1% | level_buckets | 10,251.2 | 7,718.3 | 1.33 |
| random | 100000 | localized | 1% | level_buckets | 6,092.9 | 4,842.3 | 1.26 |
| random | 100000 | critical | 0.01% | parallel_buckets | 10,108.4 | 7,843.0 | 1.29 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 49.81 | 52.09 | 0.96 |
| random | 100000 | localized | 0.01% | parallel_buckets | 295.4 | 244.1 | 1.21 |
| random | 100000 | critical | 0.1% | parallel_buckets | 11,085.7 | 8,543.4 | 1.30 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 963.8 | 905.2 | 1.06 |
| random | 100000 | localized | 0.1% | parallel_buckets | 667.4 | 589.9 | 1.13 |
| random | 100000 | critical | 1% | parallel_buckets | 13,635.6 | 10,916.3 | 1.25 |
| random | 100000 | distributed | 1% | parallel_buckets | 8,527.2 | 6,765.7 | 1.26 |
| random | 100000 | localized | 1% | parallel_buckets | 5,609.9 | 4,560.3 | 1.23 |
| random | 100000 | critical | 0.01% | parallel_buckets | 7,548.5 | 6,495.4 | 1.16 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 48.60 | 51.51 | 0.94 |
| random | 100000 | localized | 0.01% | parallel_buckets | 294.2 | 244.9 | 1.20 |
| random | 100000 | critical | 0.1% | parallel_buckets | 8,425.1 | 7,042.3 | 1.20 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 957.5 | 882.0 | 1.09 |
| random | 100000 | localized | 0.1% | parallel_buckets | 668.7 | 594.3 | 1.13 |
| random | 100000 | critical | 1% | parallel_buckets | 10,361.0 | 8,807.5 | 1.18 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,980.6 | 5,684.0 | 1.23 |
| random | 100000 | localized | 1% | parallel_buckets | 4,958.0 | 3,942.7 | 1.26 |
| random | 100000 | critical | 0.01% | parallel_buckets | 6,924.7 | 6,132.4 | 1.13 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 48.83 | 61.75 | 0.79 |
| random | 100000 | localized | 0.01% | parallel_buckets | 274.2 | 247.6 | 1.11 |
| random | 100000 | critical | 0.1% | parallel_buckets | 7,623.3 | 6,786.2 | 1.12 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 955.7 | 887.7 | 1.08 |
| random | 100000 | localized | 0.1% | parallel_buckets | 673.5 | 642.6 | 1.05 |
| random | 100000 | critical | 1% | parallel_buckets | 9,403.1 | 8,323.2 | 1.13 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,567.5 | 5,491.6 | 1.20 |
| random | 100000 | localized | 1% | parallel_buckets | 4,684.6 | 3,870.4 | 1.21 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 4,074.8 | 1,874.7 | 2.17 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 48.05 | 50.84 | 0.95 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 273.1 | 241.4 | 1.13 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 4,711.8 | 2,343.4 | 2.01 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 964.8 | 892.8 | 1.08 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 652.4 | 577.6 | 1.13 |
| random | 100000 | critical | 1% | parallel_hybrid | 6,443.8 | 3,551.3 | 1.81 |
| random | 100000 | distributed | 1% | parallel_hybrid | 6,077.3 | 3,883.1 | 1.57 |
| random | 100000 | localized | 1% | parallel_hybrid | 4,874.3 | 2,925.5 | 1.67 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 2,774.0 | 1,338.6 | 2.07 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 48.56 | 49.58 | 0.98 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 269.5 | 248.7 | 1.08 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 3,334.1 | 1,727.7 | 1.93 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 962.4 | 870.9 | 1.11 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 670.0 | 572.2 | 1.17 |
| random | 100000 | critical | 1% | parallel_hybrid | 4,306.2 | 2,467.9 | 1.74 |
| random | 100000 | distributed | 1% | parallel_hybrid | 4,447.0 | 3,076.7 | 1.45 |
| random | 100000 | localized | 1% | parallel_hybrid | 3,609.6 | 2,392.9 | 1.51 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 2,497.0 | 1,180.1 | 2.12 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 48.70 | 49.15 | 0.99 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 266.4 | 238.6 | 1.12 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 2,871.6 | 1,558.9 | 1.84 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 962.9 | 863.5 | 1.12 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 658.0 | 572.8 | 1.15 |
| random | 100000 | critical | 1% | parallel_hybrid | 3,740.6 | 2,105.6 | 1.78 |
| random | 100000 | distributed | 1% | parallel_hybrid | 3,981.6 | 2,844.7 | 1.40 |
| random | 100000 | localized | 1% | parallel_hybrid | 3,271.8 | 2,265.1 | 1.44 |
| random | 1000000 | critical | 0.01% | full recompute | 91,381.0 | 21,738.7 | 4.20 |
| random | 1000000 | distributed | 0.01% | full recompute | 93,126.3 | 21,874.8 | 4.26 |
| random | 1000000 | localized | 0.01% | full recompute | 92,002.6 | 21,665.9 | 4.25 |
| random | 1000000 | critical | 0.1% | full recompute | 90,715.8 | 21,841.9 | 4.15 |
| random | 1000000 | distributed | 0.1% | full recompute | 92,655.5 | 21,700.7 | 4.27 |
| random | 1000000 | localized | 0.1% | full recompute | 93,260.9 | 21,933.4 | 4.25 |
| random | 1000000 | critical | 1% | full recompute | 91,402.5 | 21,674.2 | 4.22 |
| random | 1000000 | distributed | 1% | full recompute | 91,320.3 | 21,683.4 | 4.21 |
| random | 1000000 | localized | 1% | full recompute | 93,547.0 | 21,855.1 | 4.28 |
| random | 1000000 | critical | 0.01% | full recompute | 54,268.7 | 12,028.3 | 4.51 |
| random | 1000000 | distributed | 0.01% | full recompute | 54,243.7 | 12,040.7 | 4.51 |
| random | 1000000 | localized | 0.01% | full recompute | 53,861.5 | 12,037.4 | 4.47 |
| random | 1000000 | critical | 0.1% | full recompute | 53,695.8 | 12,048.6 | 4.46 |
| random | 1000000 | distributed | 0.1% | full recompute | 53,717.2 | 11,971.2 | 4.49 |
| random | 1000000 | localized | 0.1% | full recompute | 53,766.6 | 12,102.1 | 4.44 |
| random | 1000000 | critical | 1% | full recompute | 53,607.2 | 11,926.2 | 4.49 |
| random | 1000000 | distributed | 1% | full recompute | 53,948.0 | 11,994.6 | 4.50 |
| random | 1000000 | localized | 1% | full recompute | 54,069.0 | 12,067.0 | 4.48 |
| random | 1000000 | critical | 0.01% | full recompute | 46,225.9 | 8,975.9 | 5.15 |
| random | 1000000 | distributed | 0.01% | full recompute | 46,149.9 | 9,046.0 | 5.10 |
| random | 1000000 | localized | 0.01% | full recompute | 46,167.0 | 8,980.8 | 5.14 |
| random | 1000000 | critical | 0.1% | full recompute | 46,214.6 | 8,978.3 | 5.15 |
| random | 1000000 | distributed | 0.1% | full recompute | 46,187.4 | 8,972.8 | 5.15 |
| random | 1000000 | localized | 0.1% | full recompute | 46,168.0 | 8,991.3 | 5.13 |
| random | 1000000 | critical | 1% | full recompute | 46,108.6 | 8,961.3 | 5.15 |
| random | 1000000 | distributed | 1% | full recompute | 46,064.8 | 9,000.8 | 5.12 |
| random | 1000000 | localized | 1% | full recompute | 46,133.2 | 8,959.0 | 5.15 |
| random | 1000000 | critical | 0.01% | full recompute | 168,124.1 | 46,766.5 | 3.59 |
| random | 1000000 | distributed | 0.01% | full recompute | 172,075.1 | 46,789.8 | 3.68 |
| random | 1000000 | localized | 0.01% | full recompute | 169,239.4 | 46,729.5 | 3.62 |
| random | 1000000 | critical | 0.1% | full recompute | 168,520.2 | 46,779.6 | 3.60 |
| random | 1000000 | distributed | 0.1% | full recompute | 168,753.6 | 46,777.6 | 3.61 |
| random | 1000000 | localized | 0.1% | full recompute | 171,181.7 | 46,752.0 | 3.66 |
| random | 1000000 | critical | 1% | full recompute | 168,542.0 | 46,724.2 | 3.61 |
| random | 1000000 | distributed | 1% | full recompute | 168,471.5 | 46,754.7 | 3.60 |
| random | 1000000 | localized | 1% | full recompute | 168,956.7 | 47,671.6 | 3.54 |
| random | 1000000 | critical | 0.01% | hybrid_buckets | 154,205.5 | 34,806.8 | 4.43 |
| random | 1000000 | distributed | 0.01% | hybrid_buckets | 2,175.6 | 1,619.6 | 1.34 |
| random | 1000000 | localized | 0.01% | hybrid_buckets | 1,217.7 | 933.9 | 1.30 |
| random | 1000000 | critical | 0.1% | hybrid_buckets | 189,190.3 | 48,714.7 | 3.88 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets | 132,787.5 | 35,244.5 | 3.77 |
| random | 1000000 | localized | 0.1% | hybrid_buckets | 20,495.2 | 12,020.1 | 1.71 |
| random | 1000000 | critical | 1% | hybrid_buckets | 254,607.7 | 71,490.2 | 3.56 |
| random | 1000000 | distributed | 1% | hybrid_buckets | 216,831.7 | 74,300.8 | 2.92 |
| random | 1000000 | localized | 1% | hybrid_buckets | 176,493.1 | 53,593.5 | 3.29 |
| random | 1000000 | critical | 0.01% | level_buckets | 341,609.8 | 128,798.1 | 2.65 |
| random | 1000000 | distributed | 0.01% | level_buckets | 2,172.0 | 1,623.6 | 1.34 |
| random | 1000000 | localized | 0.01% | level_buckets | 1,210.4 | 930.2 | 1.30 |
| random | 1000000 | critical | 0.1% | level_buckets | 379,829.9 | 147,845.9 | 2.57 |
| random | 1000000 | distributed | 0.1% | level_buckets | 54,593.3 | 27,538.7 | 1.98 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,389.0 | 12,018.4 | 1.70 |
| random | 1000000 | critical | 1% | level_buckets | 472,891.6 | 191,169.9 | 2.47 |
| random | 1000000 | distributed | 1% | level_buckets | 355,610.3 | 157,350.4 | 2.26 |
| random | 1000000 | localized | 1% | level_buckets | 362,015.9 | 148,880.4 | 2.43 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 217,825.9 | 101,560.5 | 2.14 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,174.9 | 1,616.3 | 1.35 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,216.6 | 934.3 | 1.30 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 241,013.6 | 115,476.6 | 2.09 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 40,960.7 | 21,727.4 | 1.89 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 15,995.2 | 9,642.6 | 1.66 |
| random | 1000000 | critical | 1% | parallel_buckets | 304,034.8 | 148,567.2 | 2.05 |
| random | 1000000 | distributed | 1% | parallel_buckets | 225,582.8 | 121,419.5 | 1.86 |
| random | 1000000 | localized | 1% | parallel_buckets | 233,992.6 | 116,189.9 | 2.01 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 132,875.8 | 68,802.1 | 1.93 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,115.9 | 1,610.9 | 1.31 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,219.8 | 938.5 | 1.30 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 147,571.0 | 78,304.8 | 1.88 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 32,589.9 | 17,820.8 | 1.83 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 14,334.5 | 8,742.7 | 1.64 |
| random | 1000000 | critical | 1% | parallel_buckets | 189,152.4 | 105,036.3 | 1.80 |
| random | 1000000 | distributed | 1% | parallel_buckets | 144,704.1 | 87,100.7 | 1.66 |
| random | 1000000 | localized | 1% | parallel_buckets | 151,006.5 | 83,507.0 | 1.81 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 107,304.0 | 57,863.1 | 1.85 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,131.4 | 1,611.6 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,207.9 | 941.8 | 1.28 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 116,611.1 | 65,032.2 | 1.79 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 27,970.3 | 16,467.2 | 1.70 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 13,529.6 | 8,484.0 | 1.59 |
| random | 1000000 | critical | 1% | parallel_buckets | 151,790.9 | 88,912.8 | 1.71 |
| random | 1000000 | distributed | 1% | parallel_buckets | 116,999.9 | 74,883.0 | 1.56 |
| random | 1000000 | localized | 1% | parallel_buckets | 122,180.0 | 72,125.8 | 1.69 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 86,172.1 | 20,178.1 | 4.27 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,120.4 | 1,612.3 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,217.9 | 943.4 | 1.29 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 107,156.9 | 29,762.9 | 3.60 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 74,487.5 | 21,127.5 | 3.53 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 16,196.0 | 9,763.2 | 1.66 |
| random | 1000000 | critical | 1% | parallel_hybrid | 146,873.4 | 45,248.2 | 3.25 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 130,968.4 | 54,578.2 | 2.40 |
| random | 1000000 | localized | 1% | parallel_hybrid | 107,438.4 | 37,307.5 | 2.88 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 52,157.1 | 12,428.6 | 4.20 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,120.7 | 1,613.9 | 1.31 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,216.7 | 939.5 | 1.30 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 65,660.1 | 19,176.5 | 3.42 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 45,933.4 | 14,289.0 | 3.21 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 14,425.6 | 8,743.0 | 1.65 |
| random | 1000000 | critical | 1% | parallel_hybrid | 93,116.4 | 32,249.4 | 2.89 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 86,390.0 | 40,025.5 | 2.16 |
| random | 1000000 | localized | 1% | parallel_hybrid | 69,922.0 | 28,372.0 | 2.46 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 44,347.0 | 10,127.8 | 4.38 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,127.2 | 1,618.9 | 1.31 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,213.1 | 957.2 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 54,549.5 | 15,483.2 | 3.52 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 39,742.5 | 12,338.3 | 3.22 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 13,628.2 | 8,498.8 | 1.60 |
| random | 1000000 | critical | 1% | parallel_hybrid | 80,265.5 | 28,061.3 | 2.86 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 74,333.0 | 35,144.1 | 2.12 |
| random | 1000000 | localized | 1% | parallel_hybrid | 61,082.5 | 25,597.8 | 2.39 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 3,438.6 | 1,596.9 | 2.15 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 3,517.7 | 1,599.1 | 2.20 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 3,475.0 | 1,594.2 | 2.18 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 3,491.6 | 1,578.6 | 2.21 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 3,519.2 | 1,593.6 | 2.21 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 3,530.1 | 1,610.9 | 2.19 |
| reconvergent | 100000 | critical | 1% | full recompute | 3,478.4 | 1,592.5 | 2.18 |
| reconvergent | 100000 | distributed | 1% | full recompute | 3,470.6 | 1,584.1 | 2.19 |
| reconvergent | 100000 | localized | 1% | full recompute | 3,472.5 | 1,587.5 | 2.19 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,060.9 | 1,003.3 | 2.05 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,082.5 | 1,012.9 | 2.06 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,083.0 | 1,018.8 | 2.04 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,042.3 | 1,002.4 | 2.04 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,086.4 | 1,006.9 | 2.07 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,077.9 | 1,009.0 | 2.06 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,048.1 | 997.2 | 2.05 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,054.0 | 997.6 | 2.06 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,095.0 | 1,010.2 | 2.07 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,086.1 | 1,003.1 | 2.08 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,115.1 | 1,011.9 | 2.09 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,080.8 | 1,009.6 | 2.06 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,066.0 | 1,005.3 | 2.06 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,070.6 | 1,015.2 | 2.04 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,119.9 | 1,024.3 | 2.07 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,077.6 | 1,009.4 | 2.06 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,057.0 | 1,014.8 | 2.03 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,047.7 | 1,010.0 | 2.03 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 6,242.4 | 2,753.1 | 2.27 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 6,342.8 | 2,730.7 | 2.32 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 6,176.3 | 2,737.4 | 2.26 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 6,101.2 | 2,733.3 | 2.23 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 6,308.5 | 2,734.0 | 2.31 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 6,174.0 | 2,729.7 | 2.26 |
| reconvergent | 100000 | critical | 1% | full recompute | 6,112.4 | 2,733.6 | 2.24 |
| reconvergent | 100000 | distributed | 1% | full recompute | 6,239.9 | 2,725.1 | 2.29 |
| reconvergent | 100000 | localized | 1% | full recompute | 6,163.5 | 2,742.9 | 2.25 |
| reconvergent | 100000 | critical | 0.01% | hybrid_buckets | 8,184.8 | 3,593.7 | 2.28 |
| reconvergent | 100000 | distributed | 0.01% | hybrid_buckets | 160.5 | 154.4 | 1.04 |
| reconvergent | 100000 | localized | 0.01% | hybrid_buckets | 115.3 | 104.9 | 1.10 |
| reconvergent | 100000 | critical | 0.1% | hybrid_buckets | 8,931.1 | 3,732.0 | 2.39 |
| reconvergent | 100000 | distributed | 0.1% | hybrid_buckets | 1,517.1 | 1,228.7 | 1.23 |
| reconvergent | 100000 | localized | 0.1% | hybrid_buckets | 2,918.9 | 1,131.6 | 2.58 |
| reconvergent | 100000 | critical | 1% | hybrid_buckets | 9,933.9 | 4,446.1 | 2.23 |
| reconvergent | 100000 | distributed | 1% | hybrid_buckets | 10,555.9 | 4,988.0 | 2.12 |
| reconvergent | 100000 | localized | 1% | hybrid_buckets | 6,470.3 | 3,042.5 | 2.13 |
| reconvergent | 100000 | critical | 0.01% | level_buckets | 17,204.7 | 8,942.4 | 1.92 |
| reconvergent | 100000 | distributed | 0.01% | level_buckets | 165.0 | 154.2 | 1.07 |
| reconvergent | 100000 | localized | 0.01% | level_buckets | 118.5 | 105.9 | 1.12 |
| reconvergent | 100000 | critical | 0.1% | level_buckets | 20,813.1 | 10,930.4 | 1.90 |
| reconvergent | 100000 | distributed | 0.1% | level_buckets | 1,489.9 | 1,240.4 | 1.20 |
| reconvergent | 100000 | localized | 0.1% | level_buckets | 1,555.0 | 976.5 | 1.59 |
| reconvergent | 100000 | critical | 1% | level_buckets | 23,073.0 | 12,349.9 | 1.87 |
| reconvergent | 100000 | distributed | 1% | level_buckets | 20,786.5 | 11,153.3 | 1.86 |
| reconvergent | 100000 | localized | 1% | level_buckets | 9,539.5 | 5,247.4 | 1.82 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 13,303.2 | 9,830.6 | 1.35 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 164.8 | 164.5 | 1.00 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 118.5 | 110.0 | 1.08 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 16,130.6 | 12,160.1 | 1.33 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,487.8 | 1,313.6 | 1.13 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,550.8 | 1,059.6 | 1.46 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 17,743.8 | 14,077.4 | 1.26 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 16,497.1 | 12,243.1 | 1.35 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 7,615.7 | 5,616.0 | 1.36 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,683.8 | 8,377.3 | 1.16 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 163.2 | 163.6 | 1.00 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 119.4 | 110.4 | 1.08 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 10,940.3 | 10,442.8 | 1.05 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,722.1 | 1,274.0 | 1.35 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,575.9 | 1,063.0 | 1.48 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,183.6 | 11,683.1 | 1.04 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,770.8 | 10,471.3 | 1.12 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 5,900.5 | 4,842.1 | 1.22 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,386.0 | 8,345.1 | 1.12 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 166.5 | 162.4 | 1.03 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 118.0 | 110.9 | 1.06 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 11,191.7 | 10,298.7 | 1.09 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,495.4 | 1,263.6 | 1.18 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,783.7 | 1,068.2 | 1.67 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,168.4 | 11,862.5 | 1.03 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,782.4 | 10,856.6 | 1.09 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 5,875.6 | 4,873.5 | 1.21 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 4,979.4 | 2,191.2 | 2.27 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 161.7 | 158.4 | 1.02 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 118.1 | 105.8 | 1.12 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 5,344.5 | 2,389.2 | 2.24 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,488.5 | 1,227.4 | 1.21 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,913.5 | 786.1 | 2.43 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 6,373.4 | 3,106.2 | 2.05 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 6,694.4 | 3,507.8 | 1.91 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 4,129.9 | 1,984.6 | 2.08 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 2,944.2 | 1,439.2 | 2.05 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 162.2 | 151.7 | 1.07 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 117.3 | 112.2 | 1.05 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,263.8 | 1,631.1 | 2.00 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,463.9 | 1,209.7 | 1.21 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,267.1 | 591.6 | 2.14 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,079.3 | 2,355.1 | 1.73 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,174.6 | 2,644.7 | 1.58 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,776.5 | 1,426.2 | 1.95 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 2,898.7 | 1,454.4 | 1.99 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 161.6 | 162.3 | 1.00 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 116.3 | 112.1 | 1.04 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,366.3 | 1,655.2 | 2.03 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,578.4 | 1,241.9 | 1.27 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,247.6 | 596.8 | 2.09 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,017.0 | 2,380.4 | 1.69 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,162.0 | 2,663.1 | 1.56 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,714.2 | 1,434.5 | 1.89 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 83,444.3 | 15,812.1 | 5.28 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 82,609.6 | 15,904.5 | 5.19 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 82,904.0 | 15,804.0 | 5.25 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 83,163.7 | 15,929.3 | 5.22 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 82,718.2 | 15,811.4 | 5.23 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 82,406.5 | 15,839.7 | 5.20 |
| reconvergent | 1000000 | critical | 1% | full recompute | 83,074.1 | 16,118.7 | 5.15 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 82,385.3 | 15,974.0 | 5.16 |
| reconvergent | 1000000 | localized | 1% | full recompute | 82,867.7 | 16,022.6 | 5.17 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 47,933.7 | 9,096.4 | 5.27 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 47,917.2 | 9,274.5 | 5.17 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 47,856.8 | 9,179.1 | 5.21 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 48,358.7 | 9,183.2 | 5.27 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 48,048.9 | 9,200.4 | 5.22 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 48,261.9 | 9,228.1 | 5.23 |
| reconvergent | 1000000 | critical | 1% | full recompute | 47,952.9 | 9,238.8 | 5.19 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 47,761.4 | 9,143.7 | 5.22 |
| reconvergent | 1000000 | localized | 1% | full recompute | 48,335.4 | 9,147.4 | 5.28 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 41,370.1 | 7,361.3 | 5.62 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 41,818.3 | 7,383.9 | 5.66 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 41,453.8 | 7,371.7 | 5.62 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 41,302.7 | 7,401.6 | 5.58 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 41,331.0 | 7,384.1 | 5.60 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 41,393.6 | 7,363.5 | 5.62 |
| reconvergent | 1000000 | critical | 1% | full recompute | 41,363.4 | 7,369.0 | 5.61 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 41,389.9 | 7,356.8 | 5.63 |
| reconvergent | 1000000 | localized | 1% | full recompute | 41,372.9 | 7,345.9 | 5.63 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 153,347.2 | 32,577.8 | 4.71 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 154,174.7 | 32,593.7 | 4.73 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 154,210.6 | 32,763.7 | 4.71 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 153,800.4 | 32,584.4 | 4.72 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 153,266.9 | 32,645.5 | 4.69 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 153,441.9 | 32,588.8 | 4.71 |
| reconvergent | 1000000 | critical | 1% | full recompute | 154,082.6 | 32,574.0 | 4.73 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 153,428.7 | 32,619.5 | 4.70 |
| reconvergent | 1000000 | localized | 1% | full recompute | 153,678.6 | 32,655.4 | 4.71 |
| reconvergent | 1000000 | critical | 0.01% | hybrid_buckets | 191,794.3 | 43,914.7 | 4.37 |
| reconvergent | 1000000 | distributed | 0.01% | hybrid_buckets | 2,616.6 | 1,828.9 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | hybrid_buckets | 3,780.6 | 2,051.0 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets | 217,643.9 | 46,141.3 | 4.72 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets | 123,482.4 | 35,479.2 | 3.48 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets | 32,373.3 | 14,511.1 | 2.23 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets | 242,736.1 | 58,969.9 | 4.12 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets | 236,298.8 | 70,194.2 | 3.37 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets | 150,242.6 | 43,743.1 | 3.43 |
| reconvergent | 1000000 | critical | 0.01% | level_buckets | 447,965.8 | 131,609.4 | 3.40 |
| reconvergent | 1000000 | distributed | 0.01% | level_buckets | 2,614.7 | 1,827.5 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | level_buckets | 3,775.8 | 2,058.4 | 1.83 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 636,663.7 | 166,934.9 | 3.81 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 114,576.9 | 43,167.5 | 2.65 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 32,434.6 | 14,561.6 | 2.23 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 717,393.6 | 197,312.6 | 3.64 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 551,033.6 | 173,808.7 | 3.17 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 290,806.8 | 95,895.1 | 3.03 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 274,741.6 | 97,082.3 | 2.83 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,614.6 | 1,830.5 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,178.3 | 1,783.8 | 1.78 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 345,644.5 | 122,437.2 | 2.82 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 81,556.0 | 33,694.5 | 2.42 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 24,707.3 | 11,572.7 | 2.13 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 388,236.8 | 149,272.7 | 2.60 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 331,889.3 | 132,483.3 | 2.51 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 179,159.9 | 74,346.4 | 2.41 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 164,260.5 | 71,577.3 | 2.29 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,619.9 | 1,819.5 | 1.44 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,219.4 | 1,814.0 | 1.77 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 199,756.8 | 87,911.5 | 2.27 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 54,768.2 | 26,054.7 | 2.10 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 17,094.2 | 9,361.1 | 1.83 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 229,888.5 | 107,873.2 | 2.13 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 206,355.0 | 100,573.8 | 2.05 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 115,733.4 | 57,872.8 | 2.00 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 121,073.7 | 66,266.3 | 1.83 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,605.8 | 1,823.7 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,215.2 | 1,811.3 | 1.78 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 149,122.9 | 82,012.5 | 1.82 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 43,530.9 | 23,865.8 | 1.82 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 15,198.2 | 8,801.0 | 1.73 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 175,950.2 | 105,903.0 | 1.66 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 158,511.3 | 95,844.7 | 1.65 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 91,254.6 | 54,346.8 | 1.68 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 110,233.2 | 24,870.2 | 4.43 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,582.2 | 1,828.4 | 1.41 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,190.2 | 1,790.4 | 1.78 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 122,151.7 | 26,329.1 | 4.64 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 77,201.3 | 24,727.2 | 3.12 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 24,155.2 | 11,622.6 | 2.08 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 139,665.6 | 39,929.6 | 3.50 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 139,527.9 | 46,424.2 | 3.01 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 89,860.8 | 29,788.8 | 3.02 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 63,827.7 | 14,983.5 | 4.26 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,605.7 | 1,828.3 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,202.7 | 1,798.1 | 1.78 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 71,216.7 | 16,189.0 | 4.40 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 49,630.8 | 18,816.7 | 2.64 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 17,342.3 | 9,360.2 | 1.85 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 89,266.5 | 30,457.8 | 2.93 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 88,499.1 | 34,541.0 | 2.56 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 59,472.4 | 22,691.8 | 2.62 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 53,841.8 | 11,833.2 | 4.55 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,624.1 | 1,824.1 | 1.44 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,196.4 | 1,783.8 | 1.79 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 59,851.7 | 13,152.2 | 4.55 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 42,619.8 | 17,277.8 | 2.47 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 15,254.7 | 8,834.0 | 1.73 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 77,496.2 | 27,422.7 | 2.83 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 77,289.1 | 30,517.0 | 2.53 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 52,112.4 | 20,142.5 | 2.59 |

## Experiment G — parallel incremental update

parallel_buckets on a spin-barrier pool. vs serial = level_buckets / parallel_buckets; vs best full = fastest full recompute (serial, or parallel at the same thread count) / parallel_buckets (> 1: updating incrementally is faster than recomputing everything).

| topology | nodes | repr | dist | ratio | evaluated | threads | level_buckets µs | parallel_buckets µs | best full µs | vs serial | vs best full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 106506 | 2 | 14,501.5 | 8,141.0 | 3,560.5 | 1.78 | 0.44 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 4 | 14,501.5 | 4,973.3 | 2,121.7 | 2.92 | 0.43 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 6 | 14,501.5 | 6,077.5 | 2,783.9 | 2.39 | 0.46 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 2 | 22,685.6 | 12,282.4 | 3,531.3 | 1.85 | 0.29 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 4 | 22,685.6 | 7,508.6 | 2,143.5 | 3.02 | 0.29 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 6 | 22,685.6 | 8,666.1 | 2,727.3 | 2.62 | 0.31 |
| layered | 100000 | csr | critical | 1% | 188588 | 2 | 24,999.0 | 14,084.2 | 3,496.3 | 1.77 | 0.25 |
| layered | 100000 | csr | critical | 1% | 188588 | 4 | 24,999.0 | 9,078.8 | 2,187.4 | 2.75 | 0.24 |
| layered | 100000 | csr | critical | 1% | 188588 | 6 | 24,999.0 | 10,589.0 | 2,853.7 | 2.36 | 0.27 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 2 | 98.94 | 100.7 | 3,602.4 | 0.98 | 35.79 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 4 | 98.94 | 102.8 | 2,404.8 | 0.96 | 23.39 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 6 | 98.94 | 116.9 | 2,979.2 | 0.85 | 25.49 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 2 | 2,949.8 | 2,542.3 | 3,535.6 | 1.16 | 1.39 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 4 | 2,949.8 | 2,366.4 | 2,087.8 | 1.25 | 0.88 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 6 | 2,949.8 | 3,066.8 | 2,723.4 | 0.96 | 0.89 |
| layered | 100000 | csr | distributed | 1% | 145196 | 2 | 20,163.3 | 11,180.7 | 3,505.9 | 1.80 | 0.31 |
| layered | 100000 | csr | distributed | 1% | 145196 | 4 | 20,163.3 | 8,356.9 | 2,676.4 | 2.41 | 0.32 |
| layered | 100000 | csr | distributed | 1% | 145196 | 6 | 20,163.3 | 8,966.1 | 2,764.4 | 2.25 | 0.31 |
| layered | 100000 | csr | localized | 0.01% | 668 | 2 | 113.8 | 112.3 | 3,560.3 | 1.01 | 31.71 |
| layered | 100000 | csr | localized | 0.01% | 668 | 4 | 113.8 | 110.8 | 2,121.3 | 1.03 | 19.14 |
| layered | 100000 | csr | localized | 0.01% | 668 | 6 | 113.8 | 134.4 | 2,779.6 | 0.85 | 20.68 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 2 | 952.5 | 825.5 | 3,537.4 | 1.15 | 4.29 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 4 | 952.5 | 847.6 | 2,253.7 | 1.12 | 2.66 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 6 | 952.5 | 946.9 | 2,898.6 | 1.01 | 3.06 |
| layered | 100000 | csr | localized | 1% | 76011 | 2 | 11,255.0 | 6,504.2 | 3,526.9 | 1.73 | 0.54 |
| layered | 100000 | csr | localized | 1% | 76011 | 4 | 11,255.0 | 4,268.1 | 2,084.2 | 2.64 | 0.49 |
| layered | 100000 | csr | localized | 1% | 76011 | 6 | 11,255.0 | 5,139.8 | 2,751.6 | 2.19 | 0.54 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 2 | 6,497.9 | 6,270.0 | 1,753.1 | 1.04 | 0.28 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 4 | 6,497.9 | 5,386.1 | 1,370.3 | 1.21 | 0.25 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 6 | 6,497.9 | 5,391.0 | 1,391.4 | 1.21 | 0.26 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 2 | 10,261.6 | 9,715.8 | 1,738.7 | 1.06 | 0.18 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 4 | 10,261.6 | 8,198.6 | 1,380.2 | 1.25 | 0.17 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 6 | 10,261.6 | 8,438.0 | 1,391.2 | 1.22 | 0.16 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 2 | 11,893.7 | 11,375.1 | 1,745.9 | 1.05 | 0.15 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 4 | 11,893.7 | 10,079.7 | 1,395.2 | 1.18 | 0.14 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 6 | 11,893.7 | 10,287.9 | 1,436.2 | 1.16 | 0.14 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 2 | 114.8 | 110.0 | 1,765.8 | 1.04 | 16.05 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 4 | 114.8 | 111.8 | 1,377.7 | 1.03 | 12.32 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 6 | 114.8 | 138.7 | 1,414.2 | 0.83 | 10.20 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 2 | 1,960.0 | 1,929.4 | 1,755.6 | 1.02 | 0.91 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 4 | 1,960.0 | 1,889.7 | 1,372.3 | 1.04 | 0.73 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 6 | 1,960.0 | 2,328.2 | 1,457.5 | 0.84 | 0.63 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 2 | 10,052.8 | 8,724.1 | 1,752.2 | 1.15 | 0.20 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 4 | 10,052.8 | 7,450.6 | 1,384.8 | 1.35 | 0.19 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 6 | 10,052.8 | 7,941.3 | 1,445.6 | 1.27 | 0.18 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 2 | 101.5 | 102.9 | 1,761.9 | 0.99 | 17.12 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 4 | 101.5 | 104.1 | 1,388.4 | 0.98 | 13.33 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 6 | 101.5 | 100.5 | 1,368.8 | 1.01 | 13.62 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 2 | 599.0 | 564.5 | 1,741.2 | 1.06 | 3.08 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 4 | 599.0 | 571.7 | 1,378.2 | 1.05 | 2.41 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 6 | 599.0 | 652.0 | 1,449.3 | 0.92 | 2.22 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 2 | 5,247.2 | 4,668.7 | 1,757.9 | 1.12 | 0.38 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 4 | 5,247.2 | 3,868.5 | 1,388.4 | 1.36 | 0.36 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 6 | 5,247.2 | 4,177.0 | 1,379.9 | 1.26 | 0.33 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 2 | 478,654.4 | 216,534.9 | 83,914.5 | 2.21 | 0.39 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 4 | 478,654.4 | 125,016.1 | 50,491.9 | 3.83 | 0.40 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 6 | 478,654.4 | 107,202.1 | 51,022.8 | 4.46 | 0.48 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 2 | 653,075.6 | 266,732.1 | 88,738.7 | 2.45 | 0.33 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 4 | 653,075.6 | 164,798.7 | 56,644.6 | 3.96 | 0.34 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 6 | 653,075.6 | 137,715.7 | 53,736.5 | 4.74 | 0.39 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 2 | 741,203.3 | 288,007.7 | 81,939.8 | 2.57 | 0.28 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 4 | 741,203.3 | 171,890.4 | 48,225.9 | 4.31 | 0.28 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 6 | 741,203.3 | 135,833.8 | 41,570.7 | 5.46 | 0.31 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 2 | 7,087.8 | 5,839.1 | 85,617.5 | 1.21 | 14.66 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 4 | 7,087.8 | 5,720.8 | 53,315.8 | 1.24 | 9.32 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 6 | 7,087.8 | 5,809.8 | 52,004.4 | 1.22 | 8.95 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 2 | 73,290.0 | 32,620.4 | 84,495.3 | 2.25 | 2.59 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 4 | 73,290.0 | 20,877.6 | 50,624.4 | 3.51 | 2.42 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 6 | 73,290.0 | 18,593.6 | 49,766.2 | 3.94 | 2.68 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 2 | 570,757.7 | 258,188.9 | 83,804.9 | 2.21 | 0.32 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 4 | 570,757.7 | 148,450.5 | 47,989.7 | 3.84 | 0.32 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 6 | 570,757.7 | 121,702.3 | 41,845.6 | 4.69 | 0.34 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 2 | 2,934.9 | 2,111.5 | 83,913.6 | 1.39 | 39.74 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 4 | 2,934.9 | 2,060.4 | 50,671.7 | 1.42 | 24.59 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 6 | 2,934.9 | 2,091.6 | 51,796.2 | 1.40 | 24.76 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 2 | 39,716.5 | 18,634.9 | 84,940.8 | 2.13 | 4.56 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 4 | 39,716.5 | 11,947.1 | 50,559.1 | 3.32 | 4.23 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 6 | 39,716.5 | 10,909.8 | 52,399.5 | 3.64 | 4.80 |
| layered | 1000000 | csr | localized | 1% | 936536 | 2 | 344,770.8 | 157,202.1 | 85,534.9 | 2.19 | 0.54 |
| layered | 1000000 | csr | localized | 1% | 936536 | 4 | 344,770.8 | 96,254.0 | 50,740.0 | 3.58 | 0.53 |
| layered | 1000000 | csr | localized | 1% | 936536 | 6 | 344,770.8 | 79,822.9 | 52,507.6 | 4.32 | 0.66 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 2 | 131,686.7 | 75,017.0 | 14,716.1 | 1.76 | 0.20 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 4 | 131,686.7 | 47,035.8 | 8,864.1 | 2.80 | 0.19 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 6 | 131,686.7 | 45,657.7 | 8,300.8 | 2.88 | 0.18 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 2 | 160,215.6 | 92,191.2 | 14,791.7 | 1.74 | 0.16 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 4 | 160,215.6 | 57,906.9 | 8,878.7 | 2.77 | 0.15 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 6 | 160,215.6 | 57,212.6 | 8,344.8 | 2.80 | 0.15 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 2 | 184,316.6 | 114,153.2 | 14,773.2 | 1.61 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 4 | 184,316.6 | 77,993.6 | 9,057.4 | 2.36 | 0.12 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 6 | 184,316.6 | 78,397.1 | 8,436.6 | 2.35 | 0.11 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 2 | 4,447.2 | 4,010.3 | 14,880.0 | 1.11 | 3.71 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 4 | 4,447.2 | 3,873.4 | 8,950.6 | 1.15 | 2.31 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 6 | 4,447.2 | 4,743.0 | 8,307.1 | 0.94 | 1.75 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 2 | 30,501.6 | 18,128.6 | 14,893.9 | 1.68 | 0.82 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 4 | 30,501.6 | 12,168.5 | 8,925.3 | 2.51 | 0.73 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 6 | 30,501.6 | 12,391.3 | 8,268.3 | 2.46 | 0.67 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 2 | 175,368.7 | 106,477.5 | 14,649.4 | 1.65 | 0.14 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 4 | 175,368.7 | 69,834.7 | 9,183.5 | 2.51 | 0.13 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 6 | 175,368.7 | 65,436.8 | 8,340.3 | 2.68 | 0.13 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 2 | 1,628.9 | 1,294.3 | 14,738.3 | 1.26 | 11.39 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 4 | 1,628.9 | 1,237.9 | 9,455.1 | 1.32 | 7.64 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 6 | 1,628.9 | 1,238.9 | 8,249.8 | 1.31 | 6.66 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 2 | 16,109.2 | 9,842.5 | 14,867.5 | 1.64 | 1.51 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 4 | 16,109.2 | 6,652.9 | 9,056.4 | 2.42 | 1.36 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 6 | 16,109.2 | 6,855.6 | 8,435.5 | 2.35 | 1.23 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 2 | 100,704.2 | 62,427.3 | 14,629.7 | 1.61 | 0.23 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 4 | 100,704.2 | 42,063.0 | 8,716.8 | 2.39 | 0.21 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 6 | 100,704.2 | 42,020.0 | 8,171.5 | 2.40 | 0.19 |
| random | 100000 | csr | critical | 0.01% | 102974 | 2 | 12,537.2 | 10,108.4 | 3,697.4 | 1.24 | 0.37 |
| random | 100000 | csr | critical | 0.01% | 102974 | 4 | 12,537.2 | 7,548.5 | 2,397.0 | 1.66 | 0.32 |
| random | 100000 | csr | critical | 0.01% | 102974 | 6 | 12,537.2 | 6,924.7 | 1,992.2 | 1.81 | 0.29 |
| random | 100000 | csr | critical | 0.1% | 109518 | 2 | 13,385.2 | 11,085.7 | 3,782.6 | 1.21 | 0.34 |
| random | 100000 | csr | critical | 0.1% | 109518 | 4 | 13,385.2 | 8,425.1 | 2,396.3 | 1.59 | 0.28 |
| random | 100000 | csr | critical | 0.1% | 109518 | 6 | 13,385.2 | 7,623.3 | 1,974.1 | 1.76 | 0.26 |
| random | 100000 | csr | critical | 1% | 131247 | 2 | 16,906.4 | 13,635.6 | 3,732.3 | 1.24 | 0.27 |
| random | 100000 | csr | critical | 1% | 131247 | 4 | 16,906.4 | 10,361.0 | 2,406.2 | 1.63 | 0.23 |
| random | 100000 | csr | critical | 1% | 131247 | 6 | 16,906.4 | 9,403.1 | 1,994.1 | 1.80 | 0.21 |
| random | 100000 | csr | distributed | 0.01% | 182 | 2 | 47.90 | 49.81 | 3,902.2 | 0.96 | 78.34 |
| random | 100000 | csr | distributed | 0.01% | 182 | 4 | 47.90 | 48.60 | 2,436.0 | 0.99 | 50.13 |
| random | 100000 | csr | distributed | 0.01% | 182 | 6 | 47.90 | 48.83 | 2,006.0 | 0.98 | 41.08 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 2 | 951.7 | 963.8 | 3,889.9 | 0.99 | 4.04 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 4 | 951.7 | 957.5 | 2,413.9 | 0.99 | 2.52 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 6 | 951.7 | 955.7 | 2,020.0 | 1.00 | 2.11 |
| random | 100000 | csr | distributed | 1% | 77330 | 2 | 10,251.2 | 8,527.2 | 3,849.4 | 1.20 | 0.45 |
| random | 100000 | csr | distributed | 1% | 77330 | 4 | 10,251.2 | 6,980.6 | 2,372.9 | 1.47 | 0.34 |
| random | 100000 | csr | distributed | 1% | 77330 | 6 | 10,251.2 | 6,567.5 | 1,979.4 | 1.56 | 0.30 |
| random | 100000 | csr | localized | 0.01% | 2133 | 2 | 269.2 | 295.4 | 3,946.6 | 0.91 | 13.36 |
| random | 100000 | csr | localized | 0.01% | 2133 | 4 | 269.2 | 294.2 | 2,452.5 | 0.92 | 8.34 |
| random | 100000 | csr | localized | 0.01% | 2133 | 6 | 269.2 | 274.2 | 2,021.0 | 0.98 | 7.37 |
| random | 100000 | csr | localized | 0.1% | 4293 | 2 | 672.2 | 667.4 | 3,917.4 | 1.01 | 5.87 |
| random | 100000 | csr | localized | 0.1% | 4293 | 4 | 672.2 | 668.7 | 2,445.1 | 1.01 | 3.66 |
| random | 100000 | csr | localized | 0.1% | 4293 | 6 | 672.2 | 673.5 | 2,073.6 | 1.00 | 3.08 |
| random | 100000 | csr | localized | 1% | 52087 | 2 | 6,092.9 | 5,609.9 | 3,817.1 | 1.09 | 0.68 |
| random | 100000 | csr | localized | 1% | 52087 | 4 | 6,092.9 | 4,958.0 | 2,387.7 | 1.23 | 0.48 |
| random | 100000 | csr | localized | 1% | 52087 | 6 | 6,092.9 | 4,684.6 | 1,975.8 | 1.30 | 0.42 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 2 | 9,177.1 | 7,843.0 | 2,050.2 | 1.17 | 0.26 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 4 | 9,177.1 | 6,495.4 | 1,224.1 | 1.41 | 0.19 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 6 | 9,177.1 | 6,132.4 | 980.7 | 1.50 | 0.16 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 2 | 9,979.3 | 8,543.4 | 2,044.0 | 1.17 | 0.24 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 4 | 9,979.3 | 7,042.3 | 1,220.4 | 1.42 | 0.17 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 6 | 9,979.3 | 6,786.2 | 979.9 | 1.47 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 2 | 12,598.2 | 10,916.3 | 2,048.0 | 1.15 | 0.19 |
| random | 100000 | csr_level | critical | 1% | 131247 | 4 | 12,598.2 | 8,807.5 | 1,238.2 | 1.43 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 6 | 12,598.2 | 8,323.2 | 981.5 | 1.51 | 0.12 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 2 | 51.38 | 52.09 | 2,047.0 | 0.99 | 39.30 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 4 | 51.38 | 51.51 | 1,222.1 | 1.00 | 23.73 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 6 | 51.38 | 61.75 | 1,077.0 | 0.83 | 17.44 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 2 | 896.2 | 905.2 | 2,047.9 | 0.99 | 2.26 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 4 | 896.2 | 882.0 | 1,221.4 | 1.02 | 1.38 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 6 | 896.2 | 887.7 | 974.1 | 1.01 | 1.10 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 2 | 7,718.3 | 6,765.7 | 2,048.5 | 1.14 | 0.30 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 4 | 7,718.3 | 5,684.0 | 1,221.5 | 1.36 | 0.21 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 6 | 7,718.3 | 5,491.6 | 974.0 | 1.41 | 0.18 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 2 | 241.3 | 244.1 | 2,060.8 | 0.99 | 8.44 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 4 | 241.3 | 244.9 | 1,224.1 | 0.99 | 5.00 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 6 | 241.3 | 247.6 | 1,003.9 | 0.97 | 4.05 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 2 | 584.3 | 589.9 | 2,069.0 | 0.99 | 3.51 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 4 | 584.3 | 594.3 | 1,227.0 | 0.98 | 2.06 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 6 | 584.3 | 642.6 | 987.9 | 0.91 | 1.54 |
| random | 100000 | csr_level | localized | 1% | 52087 | 2 | 4,842.3 | 4,560.3 | 2,071.9 | 1.06 | 0.45 |
| random | 100000 | csr_level | localized | 1% | 52087 | 4 | 4,842.3 | 3,942.7 | 1,220.1 | 1.23 | 0.31 |
| random | 100000 | csr_level | localized | 1% | 52087 | 6 | 4,842.3 | 3,870.4 | 977.0 | 1.25 | 0.25 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 2 | 341,609.8 | 217,825.9 | 91,381.0 | 1.57 | 0.42 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 4 | 341,609.8 | 132,875.8 | 54,268.7 | 2.57 | 0.41 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 6 | 341,609.8 | 107,304.0 | 46,225.9 | 3.18 | 0.43 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 2 | 379,829.9 | 241,013.6 | 90,715.8 | 1.58 | 0.38 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 4 | 379,829.9 | 147,571.0 | 53,695.8 | 2.57 | 0.36 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 6 | 379,829.9 | 116,611.1 | 46,214.6 | 3.26 | 0.40 |
| random | 1000000 | csr | critical | 1% | 1338564 | 2 | 472,891.6 | 304,034.8 | 91,402.5 | 1.56 | 0.30 |
| random | 1000000 | csr | critical | 1% | 1338564 | 4 | 472,891.6 | 189,152.4 | 53,607.2 | 2.50 | 0.28 |
| random | 1000000 | csr | critical | 1% | 1338564 | 6 | 472,891.6 | 151,790.9 | 46,108.6 | 3.12 | 0.30 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 2 | 2,172.0 | 2,174.9 | 93,126.3 | 1.00 | 42.82 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 4 | 2,172.0 | 2,115.9 | 54,243.7 | 1.03 | 25.64 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 6 | 2,172.0 | 2,131.4 | 46,149.9 | 1.02 | 21.65 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 2 | 54,593.3 | 40,960.7 | 92,655.5 | 1.33 | 2.26 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 4 | 54,593.3 | 32,589.9 | 53,717.2 | 1.68 | 1.65 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 6 | 54,593.3 | 27,970.3 | 46,187.4 | 1.95 | 1.65 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 2 | 355,610.3 | 225,582.8 | 91,320.3 | 1.58 | 0.40 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 4 | 355,610.3 | 144,704.1 | 53,948.0 | 2.46 | 0.37 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 6 | 355,610.3 | 116,999.9 | 46,064.8 | 3.04 | 0.39 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 2 | 1,210.4 | 1,216.6 | 92,002.6 | 0.99 | 75.62 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 4 | 1,210.4 | 1,219.8 | 53,861.5 | 0.99 | 44.16 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 6 | 1,210.4 | 1,207.9 | 46,167.0 | 1.00 | 38.22 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 2 | 20,389.0 | 15,995.2 | 93,260.9 | 1.27 | 5.83 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 4 | 20,389.0 | 14,334.5 | 53,766.6 | 1.42 | 3.75 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 6 | 20,389.0 | 13,529.6 | 46,168.0 | 1.51 | 3.41 |
| random | 1000000 | csr | localized | 1% | 1049201 | 2 | 362,015.9 | 233,992.6 | 93,547.0 | 1.55 | 0.40 |
| random | 1000000 | csr | localized | 1% | 1049201 | 4 | 362,015.9 | 151,006.5 | 54,069.0 | 2.40 | 0.36 |
| random | 1000000 | csr | localized | 1% | 1049201 | 6 | 362,015.9 | 122,180.0 | 46,133.2 | 2.96 | 0.38 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 2 | 128,798.1 | 101,560.5 | 21,738.7 | 1.27 | 0.21 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 4 | 128,798.1 | 68,802.1 | 12,028.3 | 1.87 | 0.17 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 6 | 128,798.1 | 57,863.1 | 8,975.9 | 2.23 | 0.16 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 2 | 147,845.9 | 115,476.6 | 21,841.9 | 1.28 | 0.19 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 4 | 147,845.9 | 78,304.8 | 12,048.6 | 1.89 | 0.15 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 6 | 147,845.9 | 65,032.2 | 8,978.3 | 2.27 | 0.14 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 2 | 191,169.9 | 148,567.2 | 21,674.2 | 1.29 | 0.15 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 4 | 191,169.9 | 105,036.3 | 11,926.2 | 1.82 | 0.11 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 6 | 191,169.9 | 88,912.8 | 8,961.3 | 2.15 | 0.10 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 2 | 1,623.6 | 1,616.3 | 21,874.8 | 1.00 | 13.53 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 4 | 1,623.6 | 1,610.9 | 12,040.7 | 1.01 | 7.47 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 6 | 1,623.6 | 1,611.6 | 9,046.0 | 1.01 | 5.61 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 2 | 27,538.7 | 21,727.4 | 21,700.7 | 1.27 | 1.00 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 4 | 27,538.7 | 17,820.8 | 11,971.2 | 1.55 | 0.67 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 6 | 27,538.7 | 16,467.2 | 8,972.8 | 1.67 | 0.54 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 2 | 157,350.4 | 121,419.5 | 21,683.4 | 1.30 | 0.18 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 4 | 157,350.4 | 87,100.7 | 11,994.6 | 1.81 | 0.14 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 6 | 157,350.4 | 74,883.0 | 9,000.8 | 2.10 | 0.12 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 2 | 930.2 | 934.3 | 21,665.9 | 1.00 | 23.19 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 4 | 930.2 | 938.5 | 12,037.4 | 0.99 | 12.83 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 6 | 930.2 | 941.8 | 8,980.8 | 0.99 | 9.54 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 2 | 12,018.4 | 9,642.6 | 21,933.4 | 1.25 | 2.27 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 4 | 12,018.4 | 8,742.7 | 12,102.1 | 1.37 | 1.38 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 6 | 12,018.4 | 8,484.0 | 8,991.3 | 1.42 | 1.06 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 2 | 148,880.4 | 116,189.9 | 21,855.1 | 1.28 | 0.19 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 4 | 148,880.4 | 83,507.0 | 12,067.0 | 1.78 | 0.14 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 6 | 148,880.4 | 72,125.8 | 8,959.0 | 2.06 | 0.12 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 2 | 17,204.7 | 13,303.2 | 3,438.6 | 1.29 | 0.26 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 4 | 17,204.7 | 9,683.8 | 2,060.9 | 1.78 | 0.21 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 6 | 17,204.7 | 9,386.0 | 2,086.1 | 1.83 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 2 | 20,813.1 | 16,130.6 | 3,491.6 | 1.29 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 4 | 20,813.1 | 10,940.3 | 2,042.3 | 1.90 | 0.19 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 6 | 20,813.1 | 11,191.7 | 2,066.0 | 1.86 | 0.18 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 2 | 23,073.0 | 17,743.8 | 3,478.4 | 1.30 | 0.20 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 4 | 23,073.0 | 12,183.6 | 2,048.1 | 1.89 | 0.17 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 6 | 23,073.0 | 12,168.4 | 2,077.6 | 1.90 | 0.17 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 2 | 165.0 | 164.8 | 3,517.7 | 1.00 | 21.34 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 4 | 165.0 | 163.2 | 2,082.5 | 1.01 | 12.76 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 6 | 165.0 | 166.5 | 2,115.1 | 0.99 | 12.71 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 2 | 1,489.9 | 1,487.8 | 3,519.2 | 1.00 | 2.37 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 4 | 1,489.9 | 1,722.1 | 2,086.4 | 0.87 | 1.21 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 6 | 1,489.9 | 1,495.4 | 2,070.6 | 1.00 | 1.38 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 2 | 20,786.5 | 16,497.1 | 3,470.6 | 1.26 | 0.21 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 4 | 20,786.5 | 11,770.8 | 2,054.0 | 1.77 | 0.17 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 6 | 20,786.5 | 11,782.4 | 2,057.0 | 1.76 | 0.17 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 2 | 118.5 | 118.5 | 3,475.0 | 1.00 | 29.34 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 4 | 118.5 | 119.4 | 2,083.0 | 0.99 | 17.45 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 6 | 118.5 | 118.0 | 2,080.8 | 1.00 | 17.64 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 2 | 1,555.0 | 1,550.8 | 3,530.1 | 1.00 | 2.28 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 4 | 1,555.0 | 1,575.9 | 2,077.9 | 0.99 | 1.32 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 6 | 1,555.0 | 1,783.7 | 2,119.9 | 0.87 | 1.19 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 2 | 9,539.5 | 7,615.7 | 3,472.5 | 1.25 | 0.46 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 4 | 9,539.5 | 5,900.5 | 2,095.0 | 1.62 | 0.36 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 6 | 9,539.5 | 5,875.6 | 2,047.7 | 1.62 | 0.35 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 2 | 8,942.4 | 9,830.6 | 1,596.9 | 0.91 | 0.16 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 4 | 8,942.4 | 8,377.3 | 1,003.3 | 1.07 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 6 | 8,942.4 | 8,345.1 | 1,003.1 | 1.07 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 2 | 10,930.4 | 12,160.1 | 1,578.6 | 0.90 | 0.13 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 4 | 10,930.4 | 10,442.8 | 1,002.4 | 1.05 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 6 | 10,930.4 | 10,298.7 | 1,005.3 | 1.06 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 2 | 12,349.9 | 14,077.4 | 1,592.5 | 0.88 | 0.11 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 4 | 12,349.9 | 11,683.1 | 997.2 | 1.06 | 0.09 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 6 | 12,349.9 | 11,862.5 | 1,009.4 | 1.04 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 2 | 154.2 | 164.5 | 1,599.1 | 0.94 | 9.72 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 4 | 154.2 | 163.6 | 1,012.9 | 0.94 | 6.19 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 6 | 154.2 | 162.4 | 1,011.9 | 0.95 | 6.23 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 2 | 1,240.4 | 1,313.6 | 1,593.6 | 0.94 | 1.21 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 4 | 1,240.4 | 1,274.0 | 1,006.9 | 0.97 | 0.79 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 6 | 1,240.4 | 1,263.6 | 1,015.2 | 0.98 | 0.80 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 2 | 11,153.3 | 12,243.1 | 1,584.1 | 0.91 | 0.13 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 4 | 11,153.3 | 10,471.3 | 997.6 | 1.07 | 0.10 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 6 | 11,153.3 | 10,856.6 | 1,014.8 | 1.03 | 0.09 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 2 | 105.9 | 110.0 | 1,594.2 | 0.96 | 14.49 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 4 | 105.9 | 110.4 | 1,018.8 | 0.96 | 9.23 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 6 | 105.9 | 110.9 | 1,009.6 | 0.96 | 9.11 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 2 | 976.5 | 1,059.6 | 1,610.9 | 0.92 | 1.52 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 4 | 976.5 | 1,063.0 | 1,009.0 | 0.92 | 0.95 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 6 | 976.5 | 1,068.2 | 1,024.3 | 0.91 | 0.96 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 2 | 5,247.4 | 5,616.0 | 1,587.5 | 0.93 | 0.28 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 4 | 5,247.4 | 4,842.1 | 1,010.2 | 1.08 | 0.21 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 6 | 5,247.4 | 4,873.5 | 1,010.0 | 1.08 | 0.21 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 2 | 447,965.8 | 274,741.6 | 83,444.3 | 1.63 | 0.30 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 4 | 447,965.8 | 164,260.5 | 47,933.7 | 2.73 | 0.29 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 6 | 447,965.8 | 121,073.7 | 41,370.1 | 3.70 | 0.34 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 2 | 636,663.7 | 345,644.5 | 83,163.7 | 1.84 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 4 | 636,663.7 | 199,756.8 | 48,358.7 | 3.19 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 6 | 636,663.7 | 149,122.9 | 41,302.7 | 4.27 | 0.28 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 2 | 717,393.6 | 388,236.8 | 83,074.1 | 1.85 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 4 | 717,393.6 | 229,888.5 | 47,952.9 | 3.12 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 6 | 717,393.6 | 175,950.2 | 41,363.4 | 4.08 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 2 | 2,614.7 | 2,614.6 | 82,609.6 | 1.00 | 31.60 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 4 | 2,614.7 | 2,619.9 | 47,917.2 | 1.00 | 18.29 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 6 | 2,614.7 | 2,605.8 | 41,818.3 | 1.00 | 16.05 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 2 | 114,576.9 | 81,556.0 | 82,718.2 | 1.40 | 1.01 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 4 | 114,576.9 | 54,768.2 | 48,048.9 | 2.09 | 0.88 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 6 | 114,576.9 | 43,530.9 | 41,331.0 | 2.63 | 0.95 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 2 | 551,033.6 | 331,889.3 | 82,385.3 | 1.66 | 0.25 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 4 | 551,033.6 | 206,355.0 | 47,761.4 | 2.67 | 0.23 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 6 | 551,033.6 | 158,511.3 | 41,389.9 | 3.48 | 0.26 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 2 | 3,775.8 | 3,178.3 | 82,904.0 | 1.19 | 26.08 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 4 | 3,775.8 | 3,219.4 | 47,856.8 | 1.17 | 14.87 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 6 | 3,775.8 | 3,215.2 | 41,453.8 | 1.17 | 12.89 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 2 | 32,434.6 | 24,707.3 | 82,406.5 | 1.31 | 3.34 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 4 | 32,434.6 | 17,094.2 | 48,261.9 | 1.90 | 2.82 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 6 | 32,434.6 | 15,198.2 | 41,393.6 | 2.13 | 2.72 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 2 | 290,806.8 | 179,159.9 | 82,867.7 | 1.62 | 0.46 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 4 | 290,806.8 | 115,733.4 | 48,335.4 | 2.51 | 0.42 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 6 | 290,806.8 | 91,254.6 | 41,372.9 | 3.19 | 0.45 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 2 | 131,609.4 | 97,082.3 | 15,812.1 | 1.36 | 0.16 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 4 | 131,609.4 | 71,577.3 | 9,096.4 | 1.84 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 6 | 131,609.4 | 66,266.3 | 7,361.3 | 1.99 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 2 | 166,934.9 | 122,437.2 | 15,929.3 | 1.36 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 4 | 166,934.9 | 87,911.5 | 9,183.2 | 1.90 | 0.10 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 6 | 166,934.9 | 82,012.5 | 7,401.6 | 2.04 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 2 | 197,312.6 | 149,272.7 | 16,118.7 | 1.32 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 4 | 197,312.6 | 107,873.2 | 9,238.8 | 1.83 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 6 | 197,312.6 | 105,903.0 | 7,369.0 | 1.86 | 0.07 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 2 | 1,827.5 | 1,830.5 | 15,904.5 | 1.00 | 8.69 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 4 | 1,827.5 | 1,819.5 | 9,274.5 | 1.00 | 5.10 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 6 | 1,827.5 | 1,823.7 | 7,383.9 | 1.00 | 4.05 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 2 | 43,167.5 | 33,694.5 | 15,811.4 | 1.28 | 0.47 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 4 | 43,167.5 | 26,054.7 | 9,200.4 | 1.66 | 0.35 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 6 | 43,167.5 | 23,865.8 | 7,384.1 | 1.81 | 0.31 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 2 | 173,808.7 | 132,483.3 | 15,974.0 | 1.31 | 0.12 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 4 | 173,808.7 | 100,573.8 | 9,143.7 | 1.73 | 0.09 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 6 | 173,808.7 | 95,844.7 | 7,356.8 | 1.81 | 0.08 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 2 | 2,058.4 | 1,783.8 | 15,804.0 | 1.15 | 8.86 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 4 | 2,058.4 | 1,814.0 | 9,179.1 | 1.13 | 5.06 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 6 | 2,058.4 | 1,811.3 | 7,371.7 | 1.14 | 4.07 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 2 | 14,561.6 | 11,572.7 | 15,839.7 | 1.26 | 1.37 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 4 | 14,561.6 | 9,361.1 | 9,228.1 | 1.56 | 0.99 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 6 | 14,561.6 | 8,801.0 | 7,363.5 | 1.65 | 0.84 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 2 | 95,895.1 | 74,346.4 | 16,022.6 | 1.29 | 0.22 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 4 | 95,895.1 | 57,872.8 | 9,147.4 | 1.66 | 0.16 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 6 | 95,895.1 | 54,346.8 | 7,345.9 | 1.76 | 0.14 |

## Experiment H — hybrid incremental update (sweep dense levels)

hybrid = level buckets, but a level whose bucket holds >= dense_fraction of it is evaluated whole and changed nodes queue nothing until the sweep has passed every level they feed. speedup = buckets / hybrid; vs best full = fastest full recompute (serial, or parallel at the same thread count) / hybrid. The incremental time includes applying the edge-delay edits; 'vs full, edits excluded' subtracts that part (apply_us), which a full recompute after the same edits also has to pay.

| topology | nodes | repr | dist | ratio | threads | evaluated | buckets µs | hybrid µs | best full µs | speedup | vs best full | vs full, edits excluded |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 1 | 106506 → 128554 | 14,501.5 | 7,087.7 | 6,218.7 | 2.05 | 0.88 | 0.88 |
| layered | 100000 | csr | critical | 0.01% | 2 | 106506 → 128554 | 8,141.0 | 4,098.1 | 3,560.5 | 1.99 | 0.87 | 0.87 |
| layered | 100000 | csr | critical | 0.01% | 4 | 106506 → 128554 | 4,973.3 | 2,504.4 | 2,121.7 | 1.99 | 0.85 | 0.85 |
| layered | 100000 | csr | critical | 0.01% | 6 | 106506 → 128554 | 6,077.5 | 3,342.7 | 2,783.9 | 1.82 | 0.83 | 0.84 |
| layered | 100000 | csr | critical | 0.1% | 1 | 168444 → 180046 | 22,685.6 | 9,412.5 | 6,339.8 | 2.41 | 0.67 | 0.68 |
| layered | 100000 | csr | critical | 0.1% | 2 | 168444 → 180046 | 12,282.4 | 5,634.0 | 3,531.3 | 2.18 | 0.63 | 0.64 |
| layered | 100000 | csr | critical | 0.1% | 4 | 168444 → 180046 | 7,508.6 | 3,409.0 | 2,143.5 | 2.20 | 0.63 | 0.65 |
| layered | 100000 | csr | critical | 0.1% | 6 | 168444 → 180046 | 8,666.1 | 4,480.9 | 2,727.3 | 1.93 | 0.61 | 0.62 |
| layered | 100000 | csr | critical | 1% | 1 | 188588 → 195334 | 24,999.0 | 10,270.6 | 6,184.3 | 2.43 | 0.60 | 0.66 |
| layered | 100000 | csr | critical | 1% | 2 | 188588 → 195334 | 14,084.2 | 6,425.9 | 3,496.3 | 2.19 | 0.54 | 0.63 |
| layered | 100000 | csr | critical | 1% | 4 | 188588 → 195334 | 9,078.8 | 4,233.2 | 2,187.4 | 2.14 | 0.52 | 0.65 |
| layered | 100000 | csr | critical | 1% | 6 | 188588 → 195334 | 10,589.0 | 4,912.9 | 2,853.7 | 2.16 | 0.58 | 0.70 |
| layered | 100000 | csr | distributed | 0.01% | 1 | 556 → 556 | 98.94 | 100.5 | 6,422.3 | 0.98 | 63.91 | 74.38 |
| layered | 100000 | csr | distributed | 0.01% | 2 | 556 → 556 | 100.7 | 98.25 | 3,602.4 | 1.02 | 36.67 | 43.07 |
| layered | 100000 | csr | distributed | 0.01% | 4 | 556 → 556 | 102.8 | 99.13 | 2,404.8 | 1.04 | 24.26 | 28.20 |
| layered | 100000 | csr | distributed | 0.01% | 6 | 556 → 556 | 116.9 | 99.13 | 2,979.2 | 1.18 | 30.05 | 34.91 |
| layered | 100000 | csr | distributed | 0.1% | 1 | 24583 → 32248 | 2,949.8 | 2,961.3 | 6,149.3 | 1.00 | 2.08 | 2.15 |
| layered | 100000 | csr | distributed | 0.1% | 2 | 24583 → 32248 | 2,542.3 | 2,536.2 | 3,535.6 | 1.00 | 1.39 | 1.45 |
| layered | 100000 | csr | distributed | 0.1% | 4 | 24583 → 32248 | 2,366.4 | 2,271.2 | 2,087.8 | 1.04 | 0.92 | 0.96 |
| layered | 100000 | csr | distributed | 0.1% | 6 | 24583 → 32248 | 3,066.8 | 2,972.2 | 2,723.4 | 1.03 | 0.92 | 0.95 |
| layered | 100000 | csr | distributed | 1% | 1 | 145196 → 189495 | 20,163.3 | 10,489.4 | 6,206.6 | 1.92 | 0.59 | 0.64 |
| layered | 100000 | csr | distributed | 1% | 2 | 145196 → 189495 | 11,180.7 | 6,537.1 | 3,505.9 | 1.71 | 0.54 | 0.62 |
| layered | 100000 | csr | distributed | 1% | 4 | 145196 → 189495 | 8,356.9 | 4,336.0 | 2,676.4 | 1.93 | 0.62 | 0.77 |
| layered | 100000 | csr | distributed | 1% | 6 | 145196 → 189495 | 8,966.1 | 5,224.8 | 2,764.4 | 1.72 | 0.53 | 0.63 |
| layered | 100000 | csr | localized | 0.01% | 1 | 668 → 668 | 113.8 | 113.9 | 6,407.4 | 1.00 | 56.24 | 63.08 |
| layered | 100000 | csr | localized | 0.01% | 2 | 668 → 668 | 112.3 | 113.2 | 3,560.3 | 0.99 | 31.44 | 35.19 |
| layered | 100000 | csr | localized | 0.01% | 4 | 668 → 668 | 110.8 | 111.1 | 2,121.3 | 1.00 | 19.10 | 21.45 |
| layered | 100000 | csr | localized | 0.01% | 6 | 668 → 668 | 134.4 | 132.2 | 2,779.6 | 1.02 | 21.03 | 23.15 |
| layered | 100000 | csr | localized | 0.1% | 1 | 6817 → 23501 | 952.5 | 1,498.4 | 6,332.7 | 0.64 | 4.23 | 4.50 |
| layered | 100000 | csr | localized | 0.1% | 2 | 6817 → 23501 | 825.5 | 1,221.5 | 3,537.4 | 0.68 | 2.90 | 3.13 |
| layered | 100000 | csr | localized | 0.1% | 4 | 6817 → 23501 | 847.6 | 850.9 | 2,253.7 | 1.00 | 2.65 | 2.96 |
| layered | 100000 | csr | localized | 0.1% | 6 | 6817 → 23501 | 946.9 | 954.4 | 2,898.6 | 0.99 | 3.04 | 3.36 |
| layered | 100000 | csr | localized | 1% | 1 | 76011 → 101384 | 11,255.0 | 6,331.7 | 6,375.2 | 1.78 | 1.01 | 1.13 |
| layered | 100000 | csr | localized | 1% | 2 | 76011 → 101384 | 6,504.2 | 4,092.6 | 3,526.9 | 1.59 | 0.86 | 1.04 |
| layered | 100000 | csr | localized | 1% | 4 | 76011 → 101384 | 4,268.1 | 2,887.2 | 2,084.2 | 1.48 | 0.72 | 0.96 |
| layered | 100000 | csr | localized | 1% | 6 | 76011 → 101384 | 5,139.8 | 3,407.7 | 2,751.6 | 1.51 | 0.81 | 1.02 |
| layered | 100000 | csr_level | critical | 0.01% | 1 | 106506 → 128554 | 6,497.9 | 2,706.5 | 2,762.2 | 2.40 | 1.02 | 1.03 |
| layered | 100000 | csr_level | critical | 0.01% | 2 | 106506 → 128554 | 6,270.0 | 1,826.1 | 1,753.1 | 3.43 | 0.96 | 0.97 |
| layered | 100000 | csr_level | critical | 0.01% | 4 | 106506 → 128554 | 5,386.1 | 1,394.9 | 1,370.3 | 3.86 | 0.98 | 0.99 |
| layered | 100000 | csr_level | critical | 0.01% | 6 | 106506 → 128554 | 5,391.0 | 1,540.7 | 1,391.4 | 3.50 | 0.90 | 0.91 |
| layered | 100000 | csr_level | critical | 0.1% | 1 | 168444 → 180046 | 10,261.6 | 3,762.9 | 2,774.2 | 2.73 | 0.74 | 0.76 |
| layered | 100000 | csr_level | critical | 0.1% | 2 | 168444 → 180046 | 9,715.8 | 2,604.6 | 1,738.7 | 3.73 | 0.67 | 0.70 |
| layered | 100000 | csr_level | critical | 0.1% | 4 | 168444 → 180046 | 8,198.6 | 1,974.7 | 1,380.2 | 4.15 | 0.70 | 0.74 |
| layered | 100000 | csr_level | critical | 0.1% | 6 | 168444 → 180046 | 8,438.0 | 2,122.4 | 1,391.2 | 3.98 | 0.66 | 0.69 |
| layered | 100000 | csr_level | critical | 1% | 1 | 188588 → 195334 | 11,893.7 | 4,425.1 | 2,777.9 | 2.69 | 0.63 | 0.77 |
| layered | 100000 | csr_level | critical | 1% | 2 | 188588 → 195334 | 11,375.1 | 3,291.8 | 1,745.9 | 3.46 | 0.53 | 0.71 |
| layered | 100000 | csr_level | critical | 1% | 4 | 188588 → 195334 | 10,079.7 | 2,706.9 | 1,395.2 | 3.72 | 0.52 | 0.76 |
| layered | 100000 | csr_level | critical | 1% | 6 | 188588 → 195334 | 10,287.9 | 2,922.9 | 1,436.2 | 3.52 | 0.49 | 0.69 |
| layered | 100000 | csr_level | distributed | 0.01% | 1 | 556 → 556 | 114.8 | 118.6 | 2,762.3 | 0.97 | 23.30 | 26.51 |
| layered | 100000 | csr_level | distributed | 0.01% | 2 | 556 → 556 | 110.0 | 99.30 | 1,765.8 | 1.11 | 17.78 | 20.52 |
| layered | 100000 | csr_level | distributed | 0.01% | 4 | 556 → 556 | 111.8 | 98.98 | 1,377.7 | 1.13 | 13.92 | 16.28 |
| layered | 100000 | csr_level | distributed | 0.01% | 6 | 556 → 556 | 138.7 | 120.4 | 1,414.2 | 1.15 | 11.74 | 13.16 |
| layered | 100000 | csr_level | distributed | 0.1% | 1 | 24583 → 32248 | 1,960.0 | 1,820.2 | 2,739.5 | 1.08 | 1.51 | 1.60 |
| layered | 100000 | csr_level | distributed | 0.1% | 2 | 24583 → 32248 | 1,929.4 | 1,688.2 | 1,755.6 | 1.14 | 1.04 | 1.11 |
| layered | 100000 | csr_level | distributed | 0.1% | 4 | 24583 → 32248 | 1,889.7 | 1,641.0 | 1,372.3 | 1.15 | 0.84 | 0.90 |
| layered | 100000 | csr_level | distributed | 0.1% | 6 | 24583 → 32248 | 2,328.2 | 1,750.2 | 1,457.5 | 1.33 | 0.83 | 0.89 |
| layered | 100000 | csr_level | distributed | 1% | 1 | 145196 → 189495 | 10,052.8 | 5,304.7 | 2,786.0 | 1.90 | 0.53 | 0.64 |
| layered | 100000 | csr_level | distributed | 1% | 2 | 145196 → 189495 | 8,724.1 | 3,813.6 | 1,752.2 | 2.29 | 0.46 | 0.61 |
| layered | 100000 | csr_level | distributed | 1% | 4 | 145196 → 189495 | 7,450.6 | 3,004.3 | 1,384.8 | 2.48 | 0.46 | 0.67 |
| layered | 100000 | csr_level | distributed | 1% | 6 | 145196 → 189495 | 7,941.3 | 3,180.3 | 1,445.6 | 2.50 | 0.45 | 0.65 |
| layered | 100000 | csr_level | localized | 0.01% | 1 | 668 → 668 | 101.5 | 101.6 | 2,749.5 | 1.00 | 27.06 | 30.02 |
| layered | 100000 | csr_level | localized | 0.01% | 2 | 668 → 668 | 102.9 | 98.47 | 1,761.9 | 1.05 | 17.89 | 19.88 |
| layered | 100000 | csr_level | localized | 0.01% | 4 | 668 → 668 | 104.1 | 99.76 | 1,388.4 | 1.04 | 13.92 | 15.46 |
| layered | 100000 | csr_level | localized | 0.01% | 6 | 668 → 668 | 100.5 | 122.4 | 1,368.8 | 0.82 | 11.19 | 12.24 |
| layered | 100000 | csr_level | localized | 0.1% | 1 | 6817 → 23501 | 599.0 | 789.4 | 2,754.5 | 0.76 | 3.49 | 3.88 |
| layered | 100000 | csr_level | localized | 0.1% | 2 | 6817 → 23501 | 564.5 | 572.7 | 1,741.2 | 0.99 | 3.04 | 3.52 |
| layered | 100000 | csr_level | localized | 0.1% | 4 | 6817 → 23501 | 571.7 | 487.2 | 1,378.2 | 1.17 | 2.83 | 3.37 |
| layered | 100000 | csr_level | localized | 0.1% | 6 | 6817 → 23501 | 652.0 | 541.6 | 1,449.3 | 1.20 | 2.68 | 3.14 |
| layered | 100000 | csr_level | localized | 1% | 1 | 76011 → 101384 | 5,247.2 | 2,512.5 | 2,755.1 | 2.09 | 1.10 | 1.29 |
| layered | 100000 | csr_level | localized | 1% | 2 | 76011 → 101384 | 4,668.7 | 1,861.7 | 1,757.9 | 2.51 | 0.94 | 1.20 |
| layered | 100000 | csr_level | localized | 1% | 4 | 76011 → 101384 | 3,868.5 | 1,533.4 | 1,388.4 | 2.52 | 0.91 | 1.22 |
| layered | 100000 | csr_level | localized | 1% | 6 | 76011 → 101384 | 4,177.0 | 1,586.4 | 1,379.9 | 2.63 | 0.87 | 1.20 |
| layered | 1000000 | csr | critical | 0.01% | 1 | 1378044 → 1563399 | 478,654.4 | 197,678.3 | 152,349.8 | 2.42 | 0.77 | 0.77 |
| layered | 1000000 | csr | critical | 0.01% | 2 | 1378044 → 1563399 | 216,534.9 | 107,963.4 | 83,914.5 | 2.01 | 0.78 | 0.78 |
| layered | 1000000 | csr | critical | 0.01% | 4 | 1378044 → 1563399 | 125,016.1 | 66,114.3 | 50,491.9 | 1.89 | 0.76 | 0.77 |
| layered | 1000000 | csr | critical | 0.01% | 6 | 1378044 → 1563399 | 107,202.1 | 65,194.9 | 51,022.8 | 1.64 | 0.78 | 0.79 |
| layered | 1000000 | csr | critical | 0.1% | 1 | 1712759 → 1848936 | 653,075.6 | 232,001.5 | 157,858.8 | 2.81 | 0.68 | 0.69 |
| layered | 1000000 | csr | critical | 0.1% | 2 | 1712759 → 1848936 | 266,732.1 | 123,029.2 | 88,738.7 | 2.17 | 0.72 | 0.73 |
| layered | 1000000 | csr | critical | 0.1% | 4 | 1712759 → 1848936 | 164,798.7 | 72,896.3 | 56,644.6 | 2.26 | 0.78 | 0.80 |
| layered | 1000000 | csr | critical | 0.1% | 6 | 1712759 → 1848936 | 137,715.7 | 74,066.2 | 53,736.5 | 1.86 | 0.73 | 0.74 |
| layered | 1000000 | csr | critical | 1% | 1 | 1901230 → 1954652 | 741,203.3 | 245,059.4 | 157,346.7 | 3.02 | 0.64 | 0.69 |
| layered | 1000000 | csr | critical | 1% | 2 | 1901230 → 1954652 | 288,007.7 | 140,962.3 | 81,939.8 | 2.04 | 0.58 | 0.66 |
| layered | 1000000 | csr | critical | 1% | 4 | 1901230 → 1954652 | 171,890.4 | 88,718.9 | 48,225.9 | 1.94 | 0.54 | 0.67 |
| layered | 1000000 | csr | critical | 1% | 6 | 1901230 → 1954652 | 135,833.8 | 94,348.9 | 41,570.7 | 1.44 | 0.44 | 0.54 |
| layered | 1000000 | csr | distributed | 0.01% | 1 | 22904 → 22904 | 7,087.8 | 7,088.9 | 158,224.8 | 1.00 | 22.32 | 23.01 |
| layered | 1000000 | csr | distributed | 0.01% | 2 | 22904 → 22904 | 5,839.1 | 5,852.3 | 85,617.5 | 1.00 | 14.63 | 15.18 |
| layered | 1000000 | csr | distributed | 0.01% | 4 | 22904 → 22904 | 5,720.8 | 5,762.1 | 53,315.8 | 0.99 | 9.25 | 9.61 |
| layered | 1000000 | csr | distributed | 0.01% | 6 | 22904 → 22904 | 5,809.8 | 6,106.5 | 52,004.4 | 0.95 | 8.52 | 8.83 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 240570 → 240570 | 73,290.0 | 73,321.4 | 159,747.6 | 1.00 | 2.18 | 2.23 |
| layered | 1000000 | csr | distributed | 0.1% | 2 | 240570 → 240570 | 32,620.4 | 32,452.9 | 84,495.3 | 1.01 | 2.60 | 2.75 |
| layered | 1000000 | csr | distributed | 0.1% | 4 | 240570 → 240570 | 20,877.6 | 20,505.0 | 50,624.4 | 1.02 | 2.47 | 2.70 |
| layered | 1000000 | csr | distributed | 0.1% | 6 | 240570 → 240570 | 18,593.6 | 19,987.8 | 49,766.2 | 0.93 | 2.49 | 2.73 |
| layered | 1000000 | csr | distributed | 1% | 1 | 1605092 → 1895609 | 570,757.7 | 239,361.1 | 154,246.5 | 2.38 | 0.64 | 0.69 |
| layered | 1000000 | csr | distributed | 1% | 2 | 1605092 → 1895609 | 258,188.9 | 137,628.6 | 83,804.9 | 1.88 | 0.61 | 0.69 |
| layered | 1000000 | csr | distributed | 1% | 4 | 1605092 → 1895609 | 148,450.5 | 87,518.8 | 47,989.7 | 1.70 | 0.55 | 0.68 |
| layered | 1000000 | csr | distributed | 1% | 6 | 1605092 → 1895609 | 121,702.3 | 76,552.6 | 41,845.6 | 1.59 | 0.55 | 0.70 |
| layered | 1000000 | csr | localized | 0.01% | 1 | 9118 → 9118 | 2,934.9 | 2,894.0 | 155,067.1 | 1.01 | 53.58 | 57.04 |
| layered | 1000000 | csr | localized | 0.01% | 2 | 9118 → 9118 | 2,111.5 | 2,094.6 | 83,913.6 | 1.01 | 40.06 | 43.71 |
| layered | 1000000 | csr | localized | 0.01% | 4 | 9118 → 9118 | 2,060.4 | 2,075.5 | 50,671.7 | 0.99 | 24.41 | 26.64 |
| layered | 1000000 | csr | localized | 0.01% | 6 | 9118 → 9118 | 2,091.6 | 2,218.9 | 51,796.2 | 0.94 | 23.34 | 25.32 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 132671 → 496438 | 39,716.5 | 59,054.9 | 156,470.9 | 0.67 | 2.65 | 2.72 |
| layered | 1000000 | csr | localized | 0.1% | 2 | 132671 → 496438 | 18,634.9 | 32,330.8 | 84,940.8 | 0.58 | 2.63 | 2.75 |
| layered | 1000000 | csr | localized | 0.1% | 4 | 132671 → 496438 | 11,947.1 | 20,275.6 | 50,559.1 | 0.59 | 2.49 | 2.69 |
| layered | 1000000 | csr | localized | 0.1% | 6 | 132671 → 496438 | 10,909.8 | 21,373.4 | 52,399.5 | 0.51 | 2.45 | 2.64 |
| layered | 1000000 | csr | localized | 1% | 1 | 936536 → 1038916 | 344,770.8 | 154,575.6 | 159,251.6 | 2.23 | 1.03 | 1.14 |
| layered | 1000000 | csr | localized | 1% | 2 | 936536 → 1038916 | 157,202.1 | 90,287.5 | 85,534.9 | 1.74 | 0.95 | 1.13 |
| layered | 1000000 | csr | localized | 1% | 4 | 936536 → 1038916 | 96,254.0 | 60,115.6 | 50,740.0 | 1.60 | 0.84 | 1.11 |
| layered | 1000000 | csr | localized | 1% | 6 | 936536 → 1038916 | 79,822.9 | 60,105.1 | 52,507.6 | 1.33 | 0.87 | 1.15 |
| layered | 1000000 | csr_level | critical | 0.01% | 1 | 1378044 → 1563399 | 131,686.7 | 40,531.9 | 29,722.0 | 3.25 | 0.73 | 0.74 |
| layered | 1000000 | csr_level | critical | 0.01% | 2 | 1378044 → 1563399 | 75,017.0 | 21,933.1 | 14,716.1 | 3.42 | 0.67 | 0.68 |
| layered | 1000000 | csr_level | critical | 0.01% | 4 | 1378044 → 1563399 | 47,035.8 | 12,702.2 | 8,864.1 | 3.70 | 0.70 | 0.71 |
| layered | 1000000 | csr_level | critical | 0.01% | 6 | 1378044 → 1563399 | 45,657.7 | 12,174.4 | 8,300.8 | 3.75 | 0.68 | 0.69 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 1712759 → 1848936 | 160,215.6 | 41,311.1 | 29,923.8 | 3.88 | 0.72 | 0.76 |
| layered | 1000000 | csr_level | critical | 0.1% | 2 | 1712759 → 1848936 | 92,191.2 | 23,180.6 | 14,791.7 | 3.98 | 0.64 | 0.69 |
| layered | 1000000 | csr_level | critical | 0.1% | 4 | 1712759 → 1848936 | 57,906.9 | 14,560.2 | 8,878.7 | 3.98 | 0.61 | 0.69 |
| layered | 1000000 | csr_level | critical | 0.1% | 6 | 1712759 → 1848936 | 57,212.6 | 13,535.1 | 8,344.8 | 4.23 | 0.62 | 0.71 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 1901230 → 1954652 | 184,316.6 | 55,315.8 | 29,712.9 | 3.33 | 0.54 | 0.76 |
| layered | 1000000 | csr_level | critical | 1% | 2 | 1901230 → 1954652 | 114,153.2 | 38,717.4 | 14,773.2 | 2.95 | 0.38 | 0.67 |
| layered | 1000000 | csr_level | critical | 1% | 4 | 1901230 → 1954652 | 77,993.6 | 30,322.8 | 9,057.4 | 2.57 | 0.30 | 0.66 |
| layered | 1000000 | csr_level | critical | 1% | 6 | 1901230 → 1954652 | 78,397.1 | 29,816.3 | 8,436.6 | 2.63 | 0.28 | 0.64 |
| layered | 1000000 | csr_level | distributed | 0.01% | 1 | 22904 → 22904 | 4,447.2 | 4,466.6 | 29,916.1 | 1.00 | 6.70 | 7.06 |
| layered | 1000000 | csr_level | distributed | 0.01% | 2 | 22904 → 22904 | 4,010.3 | 4,426.2 | 14,880.0 | 0.91 | 3.36 | 3.54 |
| layered | 1000000 | csr_level | distributed | 0.01% | 4 | 22904 → 22904 | 3,873.4 | 4,295.1 | 8,950.6 | 0.90 | 2.08 | 2.20 |
| layered | 1000000 | csr_level | distributed | 0.01% | 6 | 22904 → 22904 | 4,743.0 | 4,912.0 | 8,307.1 | 0.97 | 1.69 | 1.78 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 240570 → 240570 | 30,501.6 | 30,440.5 | 29,766.9 | 1.00 | 0.98 | 1.04 |
| layered | 1000000 | csr_level | distributed | 0.1% | 2 | 240570 → 240570 | 18,128.6 | 18,050.3 | 14,893.9 | 1.00 | 0.83 | 0.91 |
| layered | 1000000 | csr_level | distributed | 0.1% | 4 | 240570 → 240570 | 12,168.5 | 12,583.7 | 8,925.3 | 0.97 | 0.71 | 0.83 |
| layered | 1000000 | csr_level | distributed | 0.1% | 6 | 240570 → 240570 | 12,391.3 | 12,346.8 | 8,268.3 | 1.00 | 0.67 | 0.78 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 1605092 → 1895609 | 175,368.7 | 66,584.8 | 29,918.3 | 2.63 | 0.45 | 0.60 |
| layered | 1000000 | csr_level | distributed | 1% | 2 | 1605092 → 1895609 | 106,477.5 | 43,940.5 | 14,649.4 | 2.42 | 0.33 | 0.54 |
| layered | 1000000 | csr_level | distributed | 1% | 4 | 1605092 → 1895609 | 69,834.7 | 33,149.5 | 9,183.5 | 2.11 | 0.28 | 0.57 |
| layered | 1000000 | csr_level | distributed | 1% | 6 | 1605092 → 1895609 | 65,436.8 | 31,156.4 | 8,340.3 | 2.10 | 0.27 | 0.57 |
| layered | 1000000 | csr_level | localized | 0.01% | 1 | 9118 → 9118 | 1,628.9 | 1,617.1 | 29,806.7 | 1.01 | 18.43 | 20.12 |
| layered | 1000000 | csr_level | localized | 0.01% | 2 | 9118 → 9118 | 1,294.3 | 1,282.9 | 14,738.3 | 1.01 | 11.49 | 12.83 |
| layered | 1000000 | csr_level | localized | 0.01% | 4 | 9118 → 9118 | 1,237.9 | 1,253.2 | 9,455.1 | 0.99 | 7.54 | 8.44 |
| layered | 1000000 | csr_level | localized | 0.01% | 6 | 9118 → 9118 | 1,238.9 | 1,542.5 | 8,249.8 | 0.80 | 5.35 | 5.86 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 132671 → 496438 | 16,109.2 | 16,117.9 | 29,927.6 | 1.00 | 1.86 | 2.00 |
| layered | 1000000 | csr_level | localized | 0.1% | 2 | 132671 → 496438 | 9,842.5 | 9,807.1 | 14,867.5 | 1.00 | 1.52 | 1.73 |
| layered | 1000000 | csr_level | localized | 0.1% | 4 | 132671 → 496438 | 6,652.9 | 6,634.2 | 9,056.4 | 1.00 | 1.37 | 1.66 |
| layered | 1000000 | csr_level | localized | 0.1% | 6 | 132671 → 496438 | 6,855.6 | 6,758.9 | 8,435.5 | 1.01 | 1.25 | 1.52 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 936536 → 1038916 | 100,704.2 | 39,534.7 | 29,785.9 | 2.55 | 0.75 | 1.05 |
| layered | 1000000 | csr_level | localized | 1% | 2 | 936536 → 1038916 | 62,427.3 | 26,501.7 | 14,629.7 | 2.36 | 0.55 | 0.94 |
| layered | 1000000 | csr_level | localized | 1% | 4 | 936536 → 1038916 | 42,063.0 | 20,588.3 | 8,716.8 | 2.04 | 0.42 | 0.90 |
| layered | 1000000 | csr_level | localized | 1% | 6 | 936536 → 1038916 | 42,020.0 | 19,303.7 | 8,171.5 | 2.18 | 0.42 | 0.96 |
| random | 100000 | csr | critical | 0.01% | 1 | 102974 → 107199 | 12,537.2 | 6,151.0 | 6,803.5 | 2.04 | 1.11 | 1.11 |
| random | 100000 | csr | critical | 0.01% | 2 | 102974 → 107199 | 10,108.4 | 4,074.8 | 3,697.4 | 2.48 | 0.91 | 0.91 |
| random | 100000 | csr | critical | 0.01% | 4 | 102974 → 107199 | 7,548.5 | 2,774.0 | 2,397.0 | 2.72 | 0.86 | 0.87 |
| random | 100000 | csr | critical | 0.01% | 6 | 102974 → 107199 | 6,924.7 | 2,497.0 | 1,992.2 | 2.77 | 0.80 | 0.80 |
| random | 100000 | csr | critical | 0.1% | 1 | 109518 → 117557 | 13,385.2 | 7,139.3 | 6,562.0 | 1.87 | 0.92 | 0.93 |
| random | 100000 | csr | critical | 0.1% | 2 | 109518 → 117557 | 11,085.7 | 4,711.8 | 3,782.6 | 2.35 | 0.80 | 0.82 |
| random | 100000 | csr | critical | 0.1% | 4 | 109518 → 117557 | 8,425.1 | 3,334.1 | 2,396.3 | 2.53 | 0.72 | 0.74 |
| random | 100000 | csr | critical | 0.1% | 6 | 109518 → 117557 | 7,623.3 | 2,871.6 | 1,974.1 | 2.65 | 0.69 | 0.71 |
| random | 100000 | csr | critical | 1% | 1 | 131247 → 198051 | 16,906.4 | 10,326.7 | 6,533.0 | 1.64 | 0.63 | 0.69 |
| random | 100000 | csr | critical | 1% | 2 | 131247 → 198051 | 13,635.6 | 6,443.8 | 3,732.3 | 2.12 | 0.58 | 0.66 |
| random | 100000 | csr | critical | 1% | 4 | 131247 → 198051 | 10,361.0 | 4,306.2 | 2,406.2 | 2.41 | 0.56 | 0.69 |
| random | 100000 | csr | critical | 1% | 6 | 131247 → 198051 | 9,403.1 | 3,740.6 | 1,994.1 | 2.51 | 0.53 | 0.68 |
| random | 100000 | csr | distributed | 0.01% | 1 | 182 → 182 | 47.90 | 47.94 | 6,947.2 | 1.00 | 144.91 | 195.74 |
| random | 100000 | csr | distributed | 0.01% | 2 | 182 → 182 | 49.81 | 48.05 | 3,902.2 | 1.04 | 81.21 | 109.61 |
| random | 100000 | csr | distributed | 0.01% | 4 | 182 → 182 | 48.60 | 48.56 | 2,436.0 | 1.00 | 50.16 | 68.12 |
| random | 100000 | csr | distributed | 0.01% | 6 | 182 → 182 | 48.83 | 48.70 | 2,006.0 | 1.00 | 41.19 | 55.57 |
| random | 100000 | csr | distributed | 0.1% | 1 | 6419 → 6534 | 951.7 | 1,010.5 | 6,874.4 | 0.94 | 6.80 | 7.52 |
| random | 100000 | csr | distributed | 0.1% | 2 | 6419 → 6534 | 963.8 | 964.8 | 3,889.9 | 1.00 | 4.03 | 4.48 |
| random | 100000 | csr | distributed | 0.1% | 4 | 6419 → 6534 | 957.5 | 962.4 | 2,413.9 | 0.99 | 2.51 | 2.79 |
| random | 100000 | csr | distributed | 0.1% | 6 | 6419 → 6534 | 955.7 | 962.9 | 2,020.0 | 0.99 | 2.10 | 2.33 |
| random | 100000 | csr | distributed | 1% | 1 | 77330 → 123582 | 10,251.2 | 9,111.6 | 6,851.8 | 1.13 | 0.75 | 0.83 |
| random | 100000 | csr | distributed | 1% | 2 | 77330 → 123582 | 8,527.2 | 6,077.3 | 3,849.4 | 1.40 | 0.63 | 0.73 |
| random | 100000 | csr | distributed | 1% | 4 | 77330 → 123582 | 6,980.6 | 4,447.0 | 2,372.9 | 1.57 | 0.53 | 0.65 |
| random | 100000 | csr | distributed | 1% | 6 | 77330 → 123582 | 6,567.5 | 3,981.6 | 1,979.4 | 1.65 | 0.50 | 0.63 |
| random | 100000 | csr | localized | 0.01% | 1 | 2133 → 2133 | 269.2 | 267.5 | 6,583.5 | 1.01 | 24.61 | 25.68 |
| random | 100000 | csr | localized | 0.01% | 2 | 2133 → 2133 | 295.4 | 273.1 | 3,946.6 | 1.08 | 14.45 | 15.05 |
| random | 100000 | csr | localized | 0.01% | 4 | 2133 → 2133 | 294.2 | 269.5 | 2,452.5 | 1.09 | 9.10 | 9.49 |
| random | 100000 | csr | localized | 0.01% | 6 | 2133 → 2133 | 274.2 | 266.4 | 2,021.0 | 1.03 | 7.59 | 7.91 |
| random | 100000 | csr | localized | 0.1% | 1 | 4293 → 4293 | 672.2 | 662.8 | 6,681.8 | 1.01 | 10.08 | 11.55 |
| random | 100000 | csr | localized | 0.1% | 2 | 4293 → 4293 | 667.4 | 652.4 | 3,917.4 | 1.02 | 6.00 | 6.89 |
| random | 100000 | csr | localized | 0.1% | 4 | 4293 → 4293 | 668.7 | 670.0 | 2,445.1 | 1.00 | 3.65 | 4.20 |
| random | 100000 | csr | localized | 0.1% | 6 | 4293 → 4293 | 673.5 | 658.0 | 2,073.6 | 1.02 | 3.15 | 3.62 |
| random | 100000 | csr | localized | 1% | 1 | 52087 → 111605 | 6,092.9 | 7,277.1 | 6,816.4 | 0.84 | 0.94 | 1.03 |
| random | 100000 | csr | localized | 1% | 2 | 52087 → 111605 | 5,609.9 | 4,874.3 | 3,817.1 | 1.15 | 0.78 | 0.91 |
| random | 100000 | csr | localized | 1% | 4 | 52087 → 111605 | 4,958.0 | 3,609.6 | 2,387.7 | 1.37 | 0.66 | 0.81 |
| random | 100000 | csr | localized | 1% | 6 | 52087 → 111605 | 4,684.6 | 3,271.8 | 1,975.8 | 1.43 | 0.60 | 0.76 |
| random | 100000 | csr_level | critical | 0.01% | 1 | 102974 → 107199 | 9,177.1 | 2,978.9 | 4,109.7 | 3.08 | 1.38 | 1.39 |
| random | 100000 | csr_level | critical | 0.01% | 2 | 102974 → 107199 | 7,843.0 | 1,874.7 | 2,050.2 | 4.18 | 1.09 | 1.10 |
| random | 100000 | csr_level | critical | 0.01% | 4 | 102974 → 107199 | 6,495.4 | 1,338.6 | 1,224.1 | 4.85 | 0.91 | 0.92 |
| random | 100000 | csr_level | critical | 0.01% | 6 | 102974 → 107199 | 6,132.4 | 1,180.1 | 980.7 | 5.20 | 0.83 | 0.84 |
| random | 100000 | csr_level | critical | 0.1% | 1 | 109518 → 117557 | 9,979.3 | 3,616.8 | 4,100.5 | 2.76 | 1.13 | 1.16 |
| random | 100000 | csr_level | critical | 0.1% | 2 | 109518 → 117557 | 8,543.4 | 2,343.4 | 2,044.0 | 3.65 | 0.87 | 0.91 |
| random | 100000 | csr_level | critical | 0.1% | 4 | 109518 → 117557 | 7,042.3 | 1,727.7 | 1,220.4 | 4.08 | 0.71 | 0.75 |
| random | 100000 | csr_level | critical | 0.1% | 6 | 109518 → 117557 | 6,786.2 | 1,558.9 | 979.9 | 4.35 | 0.63 | 0.67 |
| random | 100000 | csr_level | critical | 1% | 1 | 131247 → 198051 | 12,598.2 | 5,809.6 | 4,081.5 | 2.17 | 0.70 | 0.80 |
| random | 100000 | csr_level | critical | 1% | 2 | 131247 → 198051 | 10,916.3 | 3,551.3 | 2,048.0 | 3.07 | 0.58 | 0.73 |
| random | 100000 | csr_level | critical | 1% | 4 | 131247 → 198051 | 8,807.5 | 2,467.9 | 1,238.2 | 3.57 | 0.50 | 0.72 |
| random | 100000 | csr_level | critical | 1% | 6 | 131247 → 198051 | 8,323.2 | 2,105.6 | 981.5 | 3.95 | 0.47 | 0.71 |
| random | 100000 | csr_level | distributed | 0.01% | 1 | 182 → 182 | 51.38 | 49.75 | 4,122.0 | 1.03 | 82.85 | 110.20 |
| random | 100000 | csr_level | distributed | 0.01% | 2 | 182 → 182 | 52.09 | 50.84 | 2,047.0 | 1.02 | 40.27 | 53.26 |
| random | 100000 | csr_level | distributed | 0.01% | 4 | 182 → 182 | 51.51 | 49.58 | 1,222.1 | 1.04 | 24.65 | 33.01 |
| random | 100000 | csr_level | distributed | 0.01% | 6 | 182 → 182 | 61.75 | 49.15 | 1,077.0 | 1.26 | 21.91 | 29.23 |
| random | 100000 | csr_level | distributed | 0.1% | 1 | 6419 → 6534 | 896.2 | 886.0 | 4,111.2 | 1.01 | 4.64 | 5.25 |
| random | 100000 | csr_level | distributed | 0.1% | 2 | 6419 → 6534 | 905.2 | 892.8 | 2,047.9 | 1.01 | 2.29 | 2.60 |
| random | 100000 | csr_level | distributed | 0.1% | 4 | 6419 → 6534 | 882.0 | 870.9 | 1,221.4 | 1.01 | 1.40 | 1.59 |
| random | 100000 | csr_level | distributed | 0.1% | 6 | 6419 → 6534 | 887.7 | 863.5 | 974.1 | 1.03 | 1.13 | 1.28 |
| random | 100000 | csr_level | distributed | 1% | 1 | 77330 → 123582 | 7,718.3 | 5,459.8 | 4,099.7 | 1.41 | 0.75 | 0.90 |
| random | 100000 | csr_level | distributed | 1% | 2 | 77330 → 123582 | 6,765.7 | 3,883.1 | 2,048.5 | 1.74 | 0.53 | 0.69 |
| random | 100000 | csr_level | distributed | 1% | 4 | 77330 → 123582 | 5,684.0 | 3,076.7 | 1,221.5 | 1.85 | 0.40 | 0.57 |
| random | 100000 | csr_level | distributed | 1% | 6 | 77330 → 123582 | 5,491.6 | 2,844.7 | 974.0 | 1.93 | 0.34 | 0.50 |
| random | 100000 | csr_level | localized | 0.01% | 1 | 2133 → 2133 | 241.3 | 238.2 | 4,123.3 | 1.01 | 17.31 | 18.10 |
| random | 100000 | csr_level | localized | 0.01% | 2 | 2133 → 2133 | 244.1 | 241.4 | 2,060.8 | 1.01 | 8.54 | 8.93 |
| random | 100000 | csr_level | localized | 0.01% | 4 | 2133 → 2133 | 244.9 | 248.7 | 1,224.1 | 0.98 | 4.92 | 5.14 |
| random | 100000 | csr_level | localized | 0.01% | 6 | 2133 → 2133 | 247.6 | 238.6 | 1,003.9 | 1.04 | 4.21 | 4.40 |
| random | 100000 | csr_level | localized | 0.1% | 1 | 4293 → 4293 | 584.3 | 574.4 | 4,106.7 | 1.02 | 7.15 | 8.38 |
| random | 100000 | csr_level | localized | 0.1% | 2 | 4293 → 4293 | 589.9 | 577.6 | 2,069.0 | 1.02 | 3.58 | 4.20 |
| random | 100000 | csr_level | localized | 0.1% | 4 | 4293 → 4293 | 594.3 | 572.2 | 1,227.0 | 1.04 | 2.14 | 2.52 |
| random | 100000 | csr_level | localized | 0.1% | 6 | 4293 → 4293 | 642.6 | 572.8 | 987.9 | 1.12 | 1.72 | 2.02 |
| random | 100000 | csr_level | localized | 1% | 1 | 52087 → 111605 | 4,842.3 | 4,118.6 | 4,105.8 | 1.18 | 1.00 | 1.20 |
| random | 100000 | csr_level | localized | 1% | 2 | 52087 → 111605 | 4,560.3 | 2,925.5 | 2,071.9 | 1.56 | 0.71 | 0.93 |
| random | 100000 | csr_level | localized | 1% | 4 | 52087 → 111605 | 3,942.7 | 2,392.9 | 1,220.1 | 1.65 | 0.51 | 0.72 |
| random | 100000 | csr_level | localized | 1% | 6 | 52087 → 111605 | 3,870.4 | 2,265.1 | 977.0 | 1.71 | 0.43 | 0.62 |
| random | 1000000 | csr | critical | 0.01% | 1 | 1022760 → 1064101 | 341,609.8 | 154,205.5 | 168,124.1 | 2.22 | 1.09 | 1.09 |
| random | 1000000 | csr | critical | 0.01% | 2 | 1022760 → 1064101 | 217,825.9 | 86,172.1 | 91,381.0 | 2.53 | 1.06 | 1.06 |
| random | 1000000 | csr | critical | 0.01% | 4 | 1022760 → 1064101 | 132,875.8 | 52,157.1 | 54,268.7 | 2.55 | 1.04 | 1.04 |
| random | 1000000 | csr | critical | 0.01% | 6 | 1022760 → 1064101 | 107,304.0 | 44,347.0 | 46,225.9 | 2.42 | 1.04 | 1.05 |
| random | 1000000 | csr | critical | 0.1% | 1 | 1112611 → 1203743 | 379,829.9 | 189,190.3 | 168,520.2 | 2.01 | 0.89 | 0.90 |
| random | 1000000 | csr | critical | 0.1% | 2 | 1112611 → 1203743 | 241,013.6 | 107,156.9 | 90,715.8 | 2.25 | 0.85 | 0.86 |
| random | 1000000 | csr | critical | 0.1% | 4 | 1112611 → 1203743 | 147,571.0 | 65,660.1 | 53,695.8 | 2.25 | 0.82 | 0.84 |
| random | 1000000 | csr | critical | 0.1% | 6 | 1112611 → 1203743 | 116,611.1 | 54,549.5 | 46,214.6 | 2.14 | 0.85 | 0.87 |
| random | 1000000 | csr | critical | 1% | 1 | 1338564 → 1980033 | 472,891.6 | 254,607.7 | 168,542.0 | 1.86 | 0.66 | 0.71 |
| random | 1000000 | csr | critical | 1% | 2 | 1338564 → 1980033 | 304,034.8 | 146,873.4 | 91,402.5 | 2.07 | 0.62 | 0.70 |
| random | 1000000 | csr | critical | 1% | 4 | 1338564 → 1980033 | 189,152.4 | 93,116.4 | 53,607.2 | 2.03 | 0.58 | 0.70 |
| random | 1000000 | csr | critical | 1% | 6 | 1338564 → 1980033 | 151,790.9 | 80,265.5 | 46,108.6 | 1.89 | 0.57 | 0.72 |
| random | 1000000 | csr | distributed | 0.01% | 1 | 5699 → 5699 | 2,172.0 | 2,175.6 | 172,075.1 | 1.00 | 79.09 | 87.83 |
| random | 1000000 | csr | distributed | 0.01% | 2 | 5699 → 5699 | 2,174.9 | 2,120.4 | 93,126.3 | 1.03 | 43.92 | 48.86 |
| random | 1000000 | csr | distributed | 0.01% | 4 | 5699 → 5699 | 2,115.9 | 2,120.7 | 54,243.7 | 1.00 | 25.58 | 28.45 |
| random | 1000000 | csr | distributed | 0.01% | 6 | 5699 → 5699 | 2,131.4 | 2,127.2 | 46,149.9 | 1.00 | 21.70 | 24.11 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 181814 → 946161 | 54,593.3 | 132,787.5 | 168,753.6 | 0.41 | 1.27 | 1.29 |
| random | 1000000 | csr | distributed | 0.1% | 2 | 181814 → 946161 | 40,960.7 | 74,487.5 | 92,655.5 | 0.55 | 1.24 | 1.27 |
| random | 1000000 | csr | distributed | 0.1% | 4 | 181814 → 946161 | 32,589.9 | 45,933.4 | 53,717.2 | 0.71 | 1.17 | 1.22 |
| random | 1000000 | csr | distributed | 0.1% | 6 | 181814 → 946161 | 27,970.3 | 39,742.5 | 46,187.4 | 0.70 | 1.16 | 1.22 |
| random | 1000000 | csr | distributed | 1% | 1 | 1030288 → 1281140 | 355,610.3 | 216,831.7 | 168,471.5 | 1.64 | 0.78 | 0.84 |
| random | 1000000 | csr | distributed | 1% | 2 | 1030288 → 1281140 | 225,582.8 | 130,968.4 | 91,320.3 | 1.72 | 0.70 | 0.80 |
| random | 1000000 | csr | distributed | 1% | 4 | 1030288 → 1281140 | 144,704.1 | 86,390.0 | 53,948.0 | 1.68 | 0.62 | 0.77 |
| random | 1000000 | csr | distributed | 1% | 6 | 1030288 → 1281140 | 116,999.9 | 74,333.0 | 46,064.8 | 1.57 | 0.62 | 0.80 |
| random | 1000000 | csr | localized | 0.01% | 1 | 2694 → 2694 | 1,210.4 | 1,217.7 | 169,239.4 | 0.99 | 138.99 | 162.28 |
| random | 1000000 | csr | localized | 0.01% | 2 | 2694 → 2694 | 1,216.6 | 1,217.9 | 92,002.6 | 1.00 | 75.54 | 88.04 |
| random | 1000000 | csr | localized | 0.01% | 4 | 2694 → 2694 | 1,219.8 | 1,216.7 | 53,861.5 | 1.00 | 44.27 | 51.28 |
| random | 1000000 | csr | localized | 0.01% | 6 | 2694 → 2694 | 1,207.9 | 1,213.1 | 46,167.0 | 1.00 | 38.06 | 44.05 |
| random | 1000000 | csr | localized | 0.1% | 1 | 58534 → 70547 | 20,389.0 | 20,495.2 | 171,181.7 | 0.99 | 8.35 | 9.00 |
| random | 1000000 | csr | localized | 0.1% | 2 | 58534 → 70547 | 15,995.2 | 16,196.0 | 93,260.9 | 0.99 | 5.76 | 6.32 |
| random | 1000000 | csr | localized | 0.1% | 4 | 58534 → 70547 | 14,334.5 | 14,425.6 | 53,766.6 | 0.99 | 3.73 | 4.14 |
| random | 1000000 | csr | localized | 0.1% | 6 | 58534 → 70547 | 13,529.6 | 13,628.2 | 46,168.0 | 0.99 | 3.39 | 3.79 |
| random | 1000000 | csr | localized | 1% | 1 | 1049201 → 1095360 | 362,015.9 | 176,493.1 | 168,956.7 | 2.05 | 0.96 | 1.04 |
| random | 1000000 | csr | localized | 1% | 2 | 1049201 → 1095360 | 233,992.6 | 107,438.4 | 93,547.0 | 2.18 | 0.87 | 1.00 |
| random | 1000000 | csr | localized | 1% | 4 | 1049201 → 1095360 | 151,006.5 | 69,922.0 | 54,069.0 | 2.16 | 0.77 | 0.97 |
| random | 1000000 | csr | localized | 1% | 6 | 1049201 → 1095360 | 122,180.0 | 61,082.5 | 46,133.2 | 2.00 | 0.76 | 0.98 |
| random | 1000000 | csr_level | critical | 0.01% | 1 | 1022760 → 1064101 | 128,798.1 | 34,806.8 | 46,766.5 | 3.70 | 1.34 | 1.35 |
| random | 1000000 | csr_level | critical | 0.01% | 2 | 1022760 → 1064101 | 101,560.5 | 20,178.1 | 21,738.7 | 5.03 | 1.08 | 1.09 |
| random | 1000000 | csr_level | critical | 0.01% | 4 | 1022760 → 1064101 | 68,802.1 | 12,428.6 | 12,028.3 | 5.54 | 0.97 | 0.98 |
| random | 1000000 | csr_level | critical | 0.01% | 6 | 1022760 → 1064101 | 57,863.1 | 10,127.8 | 8,975.9 | 5.71 | 0.89 | 0.90 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 1112611 → 1203743 | 147,845.9 | 48,714.7 | 46,779.6 | 3.03 | 0.96 | 0.99 |
| random | 1000000 | csr_level | critical | 0.1% | 2 | 1112611 → 1203743 | 115,476.6 | 29,762.9 | 21,841.9 | 3.88 | 0.73 | 0.77 |
| random | 1000000 | csr_level | critical | 0.1% | 4 | 1112611 → 1203743 | 78,304.8 | 19,176.5 | 12,048.6 | 4.08 | 0.63 | 0.68 |
| random | 1000000 | csr_level | critical | 0.1% | 6 | 1112611 → 1203743 | 65,032.2 | 15,483.2 | 8,978.3 | 4.20 | 0.58 | 0.65 |
| random | 1000000 | csr_level | critical | 1% | 1 | 1338564 → 1980033 | 191,169.9 | 71,490.2 | 46,724.2 | 2.67 | 0.65 | 0.83 |
| random | 1000000 | csr_level | critical | 1% | 2 | 1338564 → 1980033 | 148,567.2 | 45,248.2 | 21,674.2 | 3.28 | 0.48 | 0.71 |
| random | 1000000 | csr_level | critical | 1% | 4 | 1338564 → 1980033 | 105,036.3 | 32,249.4 | 11,926.2 | 3.26 | 0.37 | 0.69 |
| random | 1000000 | csr_level | critical | 1% | 6 | 1338564 → 1980033 | 88,912.8 | 28,061.3 | 8,961.3 | 3.17 | 0.32 | 0.68 |
| random | 1000000 | csr_level | distributed | 0.01% | 1 | 5699 → 5699 | 1,623.6 | 1,619.6 | 46,789.8 | 1.00 | 28.89 | 33.57 |
| random | 1000000 | csr_level | distributed | 0.01% | 2 | 5699 → 5699 | 1,616.3 | 1,612.3 | 21,874.8 | 1.00 | 13.57 | 15.75 |
| random | 1000000 | csr_level | distributed | 0.01% | 4 | 5699 → 5699 | 1,610.9 | 1,613.9 | 12,040.7 | 1.00 | 7.46 | 8.66 |
| random | 1000000 | csr_level | distributed | 0.01% | 6 | 5699 → 5699 | 1,611.6 | 1,618.9 | 9,046.0 | 1.00 | 5.59 | 6.48 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 181814 → 946161 | 27,538.7 | 35,244.5 | 46,777.6 | 0.78 | 1.33 | 1.40 |
| random | 1000000 | csr_level | distributed | 0.1% | 2 | 181814 → 946161 | 21,727.4 | 21,127.5 | 21,700.7 | 1.03 | 1.03 | 1.12 |
| random | 1000000 | csr_level | distributed | 0.1% | 4 | 181814 → 946161 | 17,820.8 | 14,289.0 | 11,971.2 | 1.25 | 0.84 | 0.96 |
| random | 1000000 | csr_level | distributed | 0.1% | 6 | 181814 → 946161 | 16,467.2 | 12,338.3 | 8,972.8 | 1.33 | 0.73 | 0.85 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 1030288 → 1281140 | 157,350.4 | 74,300.8 | 46,754.7 | 2.12 | 0.63 | 0.81 |
| random | 1000000 | csr_level | distributed | 1% | 2 | 1030288 → 1281140 | 121,419.5 | 54,578.2 | 21,683.4 | 2.22 | 0.40 | 0.57 |
| random | 1000000 | csr_level | distributed | 1% | 4 | 1030288 → 1281140 | 87,100.7 | 40,025.5 | 11,994.6 | 2.18 | 0.30 | 0.52 |
| random | 1000000 | csr_level | distributed | 1% | 6 | 1030288 → 1281140 | 74,883.0 | 35,144.1 | 9,000.8 | 2.13 | 0.26 | 0.49 |
| random | 1000000 | csr_level | localized | 0.01% | 1 | 2694 → 2694 | 930.2 | 933.9 | 46,729.5 | 1.00 | 50.04 | 61.54 |
| random | 1000000 | csr_level | localized | 0.01% | 2 | 2694 → 2694 | 934.3 | 943.4 | 21,665.9 | 0.99 | 22.96 | 27.66 |
| random | 1000000 | csr_level | localized | 0.01% | 4 | 2694 → 2694 | 938.5 | 939.5 | 12,037.4 | 1.00 | 12.81 | 15.38 |
| random | 1000000 | csr_level | localized | 0.01% | 6 | 2694 → 2694 | 941.8 | 957.2 | 8,980.8 | 0.98 | 9.38 | 11.32 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 58534 → 70547 | 12,018.4 | 12,020.1 | 46,752.0 | 1.00 | 3.89 | 4.43 |
| random | 1000000 | csr_level | localized | 0.1% | 2 | 58534 → 70547 | 9,642.6 | 9,763.2 | 21,933.4 | 0.99 | 2.25 | 2.64 |
| random | 1000000 | csr_level | localized | 0.1% | 4 | 58534 → 70547 | 8,742.7 | 8,743.0 | 12,102.1 | 1.00 | 1.38 | 1.66 |
| random | 1000000 | csr_level | localized | 0.1% | 6 | 58534 → 70547 | 8,484.0 | 8,498.8 | 8,991.3 | 1.00 | 1.06 | 1.28 |
| random | 1000000 | csr_level | localized | 1% | 1 | 1049201 → 1095360 | 148,880.4 | 53,593.5 | 47,671.6 | 2.78 | 0.89 | 1.18 |
| random | 1000000 | csr_level | localized | 1% | 2 | 1049201 → 1095360 | 116,189.9 | 37,307.5 | 21,855.1 | 3.11 | 0.59 | 0.91 |
| random | 1000000 | csr_level | localized | 1% | 4 | 1049201 → 1095360 | 83,507.0 | 28,372.0 | 12,067.0 | 2.94 | 0.43 | 0.80 |
| random | 1000000 | csr_level | localized | 1% | 6 | 1049201 → 1095360 | 72,125.8 | 25,597.8 | 8,959.0 | 2.82 | 0.35 | 0.73 |
| reconvergent | 100000 | csr | critical | 0.01% | 1 | 136503 → 156846 | 17,204.7 | 8,184.8 | 6,242.4 | 2.10 | 0.76 | 0.76 |
| reconvergent | 100000 | csr | critical | 0.01% | 2 | 136503 → 156846 | 13,303.2 | 4,979.4 | 3,438.6 | 2.67 | 0.69 | 0.69 |
| reconvergent | 100000 | csr | critical | 0.01% | 4 | 136503 → 156846 | 9,683.8 | 2,944.2 | 2,060.9 | 3.29 | 0.70 | 0.70 |
| reconvergent | 100000 | csr | critical | 0.01% | 6 | 136503 → 156846 | 9,386.0 | 2,898.7 | 2,086.1 | 3.24 | 0.72 | 0.72 |
| reconvergent | 100000 | csr | critical | 0.1% | 1 | 168334 → 182279 | 20,813.1 | 8,931.1 | 6,101.2 | 2.33 | 0.68 | 0.69 |
| reconvergent | 100000 | csr | critical | 0.1% | 2 | 168334 → 182279 | 16,130.6 | 5,344.5 | 3,491.6 | 3.02 | 0.65 | 0.67 |
| reconvergent | 100000 | csr | critical | 0.1% | 4 | 168334 → 182279 | 10,940.3 | 3,263.8 | 2,042.3 | 3.35 | 0.63 | 0.64 |
| reconvergent | 100000 | csr | critical | 0.1% | 6 | 168334 → 182279 | 11,191.7 | 3,366.3 | 2,066.0 | 3.32 | 0.61 | 0.63 |
| reconvergent | 100000 | csr | critical | 1% | 1 | 188266 → 194690 | 23,073.0 | 9,933.9 | 6,112.4 | 2.32 | 0.62 | 0.67 |
| reconvergent | 100000 | csr | critical | 1% | 2 | 188266 → 194690 | 17,743.8 | 6,373.4 | 3,478.4 | 2.78 | 0.55 | 0.62 |
| reconvergent | 100000 | csr | critical | 1% | 4 | 188266 → 194690 | 12,183.6 | 4,079.3 | 2,048.1 | 2.99 | 0.50 | 0.62 |
| reconvergent | 100000 | csr | critical | 1% | 6 | 188266 → 194690 | 12,168.4 | 4,017.0 | 2,077.6 | 3.03 | 0.52 | 0.64 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1 | 1107 → 1107 | 165.0 | 160.5 | 6,342.8 | 1.03 | 39.53 | 42.82 |
| reconvergent | 100000 | csr | distributed | 0.01% | 2 | 1107 → 1107 | 164.8 | 161.7 | 3,517.7 | 1.02 | 21.75 | 23.63 |
| reconvergent | 100000 | csr | distributed | 0.01% | 4 | 1107 → 1107 | 163.2 | 162.2 | 2,082.5 | 1.01 | 12.84 | 13.89 |
| reconvergent | 100000 | csr | distributed | 0.01% | 6 | 1107 → 1107 | 166.5 | 161.6 | 2,115.1 | 1.03 | 13.09 | 14.16 |
| reconvergent | 100000 | csr | distributed | 0.1% | 1 | 12792 → 13961 | 1,489.9 | 1,517.1 | 6,308.5 | 0.98 | 4.16 | 4.44 |
| reconvergent | 100000 | csr | distributed | 0.1% | 2 | 12792 → 13961 | 1,487.8 | 1,488.5 | 3,519.2 | 1.00 | 2.36 | 2.53 |
| reconvergent | 100000 | csr | distributed | 0.1% | 4 | 12792 → 13961 | 1,722.1 | 1,463.9 | 2,086.4 | 1.18 | 1.43 | 1.53 |
| reconvergent | 100000 | csr | distributed | 0.1% | 6 | 12792 → 13961 | 1,495.4 | 1,578.4 | 2,070.6 | 0.95 | 1.31 | 1.40 |
| reconvergent | 100000 | csr | distributed | 1% | 1 | 161035 → 185137 | 20,786.5 | 10,555.9 | 6,239.9 | 1.97 | 0.59 | 0.64 |
| reconvergent | 100000 | csr | distributed | 1% | 2 | 161035 → 185137 | 16,497.1 | 6,694.4 | 3,470.6 | 2.46 | 0.52 | 0.59 |
| reconvergent | 100000 | csr | distributed | 1% | 4 | 161035 → 185137 | 11,770.8 | 4,174.6 | 2,054.0 | 2.82 | 0.49 | 0.61 |
| reconvergent | 100000 | csr | distributed | 1% | 6 | 161035 → 185137 | 11,782.4 | 4,162.0 | 2,057.0 | 2.83 | 0.49 | 0.61 |
| reconvergent | 100000 | csr | localized | 0.01% | 1 | 826 → 826 | 118.5 | 115.3 | 6,176.3 | 1.03 | 53.58 | 59.23 |
| reconvergent | 100000 | csr | localized | 0.01% | 2 | 826 → 826 | 118.5 | 118.1 | 3,475.0 | 1.00 | 29.41 | 32.65 |
| reconvergent | 100000 | csr | localized | 0.01% | 4 | 826 → 826 | 119.4 | 117.3 | 2,083.0 | 1.02 | 17.76 | 19.65 |
| reconvergent | 100000 | csr | localized | 0.01% | 6 | 826 → 826 | 118.0 | 116.3 | 2,080.8 | 1.01 | 17.89 | 19.78 |
| reconvergent | 100000 | csr | localized | 0.1% | 1 | 13527 → 50145 | 1,555.0 | 2,918.9 | 6,174.0 | 0.53 | 2.12 | 2.18 |
| reconvergent | 100000 | csr | localized | 0.1% | 2 | 13527 → 50145 | 1,550.8 | 1,913.5 | 3,530.1 | 0.81 | 1.84 | 1.93 |
| reconvergent | 100000 | csr | localized | 0.1% | 4 | 13527 → 50145 | 1,575.9 | 1,267.1 | 2,077.9 | 1.24 | 1.64 | 1.76 |
| reconvergent | 100000 | csr | localized | 0.1% | 6 | 13527 → 50145 | 1,783.7 | 1,247.6 | 2,119.9 | 1.43 | 1.70 | 1.82 |
| reconvergent | 100000 | csr | localized | 1% | 1 | 69800 → 105591 | 9,539.5 | 6,470.3 | 6,163.5 | 1.47 | 0.95 | 1.06 |
| reconvergent | 100000 | csr | localized | 1% | 2 | 69800 → 105591 | 7,615.7 | 4,129.9 | 3,472.5 | 1.84 | 0.84 | 1.00 |
| reconvergent | 100000 | csr | localized | 1% | 4 | 69800 → 105591 | 5,900.5 | 2,776.5 | 2,095.0 | 2.13 | 0.75 | 1.00 |
| reconvergent | 100000 | csr | localized | 1% | 6 | 69800 → 105591 | 5,875.6 | 2,714.2 | 2,047.7 | 2.16 | 0.75 | 1.00 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 1 | 136503 → 156846 | 8,942.4 | 3,593.7 | 2,753.1 | 2.49 | 0.77 | 0.77 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 2 | 136503 → 156846 | 9,830.6 | 2,191.2 | 1,596.9 | 4.49 | 0.73 | 0.73 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 4 | 136503 → 156846 | 8,377.3 | 1,439.2 | 1,003.3 | 5.82 | 0.70 | 0.70 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 6 | 136503 → 156846 | 8,345.1 | 1,454.4 | 1,003.1 | 5.74 | 0.69 | 0.70 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 1 | 168334 → 182279 | 10,930.4 | 3,732.0 | 2,733.3 | 2.93 | 0.73 | 0.75 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 2 | 168334 → 182279 | 12,160.1 | 2,389.2 | 1,578.6 | 5.09 | 0.66 | 0.69 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 4 | 168334 → 182279 | 10,442.8 | 1,631.1 | 1,002.4 | 6.40 | 0.61 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 6 | 168334 → 182279 | 10,298.7 | 1,655.2 | 1,005.3 | 6.22 | 0.61 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 1% | 1 | 188266 → 194690 | 12,349.9 | 4,446.1 | 2,733.6 | 2.78 | 0.61 | 0.75 |
| reconvergent | 100000 | csr_level | critical | 1% | 2 | 188266 → 194690 | 14,077.4 | 3,106.2 | 1,592.5 | 4.53 | 0.51 | 0.69 |
| reconvergent | 100000 | csr_level | critical | 1% | 4 | 188266 → 194690 | 11,683.1 | 2,355.1 | 997.2 | 4.96 | 0.42 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 1% | 6 | 188266 → 194690 | 11,862.5 | 2,380.4 | 1,009.4 | 4.98 | 0.42 | 0.65 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1 | 1107 → 1107 | 154.2 | 154.4 | 2,730.7 | 1.00 | 17.69 | 19.20 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 2 | 1107 → 1107 | 164.5 | 158.4 | 1,599.1 | 1.04 | 10.09 | 10.93 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 4 | 1107 → 1107 | 163.6 | 151.7 | 1,012.9 | 1.08 | 6.68 | 7.25 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 6 | 1107 → 1107 | 162.4 | 162.3 | 1,011.9 | 1.00 | 6.23 | 6.75 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 1 | 12792 → 13961 | 1,240.4 | 1,228.7 | 2,734.0 | 1.01 | 2.23 | 2.43 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 2 | 12792 → 13961 | 1,313.6 | 1,227.4 | 1,593.6 | 1.07 | 1.30 | 1.42 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 4 | 12792 → 13961 | 1,274.0 | 1,209.7 | 1,006.9 | 1.05 | 0.83 | 0.91 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 6 | 12792 → 13961 | 1,263.6 | 1,241.9 | 1,015.2 | 1.02 | 0.82 | 0.89 |
| reconvergent | 100000 | csr_level | distributed | 1% | 1 | 161035 → 185137 | 11,153.3 | 4,988.0 | 2,725.1 | 2.24 | 0.55 | 0.66 |
| reconvergent | 100000 | csr_level | distributed | 1% | 2 | 161035 → 185137 | 12,243.1 | 3,507.8 | 1,584.1 | 3.49 | 0.45 | 0.61 |
| reconvergent | 100000 | csr_level | distributed | 1% | 4 | 161035 → 185137 | 10,471.3 | 2,644.7 | 997.6 | 3.96 | 0.38 | 0.57 |
| reconvergent | 100000 | csr_level | distributed | 1% | 6 | 161035 → 185137 | 10,856.6 | 2,663.1 | 1,014.8 | 4.08 | 0.38 | 0.57 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 1 | 826 → 826 | 105.9 | 104.9 | 2,737.4 | 1.01 | 26.09 | 28.84 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 2 | 826 → 826 | 110.0 | 105.8 | 1,594.2 | 1.04 | 15.07 | 16.60 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 4 | 826 → 826 | 110.4 | 112.2 | 1,018.8 | 0.98 | 9.08 | 10.02 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 6 | 826 → 826 | 110.9 | 112.1 | 1,009.6 | 0.99 | 9.01 | 9.74 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 1 | 13527 → 50145 | 976.5 | 1,131.6 | 2,729.7 | 0.86 | 2.41 | 2.58 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 2 | 13527 → 50145 | 1,059.6 | 786.1 | 1,610.9 | 1.35 | 2.05 | 2.26 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 4 | 13527 → 50145 | 1,063.0 | 591.6 | 1,009.0 | 1.80 | 1.71 | 1.95 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 6 | 13527 → 50145 | 1,068.2 | 596.8 | 1,024.3 | 1.79 | 1.72 | 1.96 |
| reconvergent | 100000 | csr_level | localized | 1% | 1 | 69800 → 105591 | 5,247.4 | 3,042.5 | 2,742.9 | 1.72 | 0.90 | 1.04 |
| reconvergent | 100000 | csr_level | localized | 1% | 2 | 69800 → 105591 | 5,616.0 | 1,984.6 | 1,587.5 | 2.83 | 0.80 | 1.01 |
| reconvergent | 100000 | csr_level | localized | 1% | 4 | 69800 → 105591 | 4,842.1 | 1,426.2 | 1,010.2 | 3.39 | 0.71 | 0.99 |
| reconvergent | 100000 | csr_level | localized | 1% | 6 | 69800 → 105591 | 4,873.5 | 1,434.5 | 1,010.0 | 3.40 | 0.70 | 0.97 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1 | 1237510 → 1569931 | 447,965.8 | 191,794.3 | 153,347.2 | 2.34 | 0.80 | 0.80 |
| reconvergent | 1000000 | csr | critical | 0.01% | 2 | 1237510 → 1569931 | 274,741.6 | 110,233.2 | 83,444.3 | 2.49 | 0.76 | 0.76 |
| reconvergent | 1000000 | csr | critical | 0.01% | 4 | 1237510 → 1569931 | 164,260.5 | 63,827.7 | 47,933.7 | 2.57 | 0.75 | 0.75 |
| reconvergent | 1000000 | csr | critical | 0.01% | 6 | 1237510 → 1569931 | 121,073.7 | 53,841.8 | 41,370.1 | 2.25 | 0.77 | 0.77 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 1648663 → 1813372 | 636,663.7 | 217,643.9 | 153,800.4 | 2.93 | 0.71 | 0.71 |
| reconvergent | 1000000 | csr | critical | 0.1% | 2 | 1648663 → 1813372 | 345,644.5 | 122,151.7 | 83,163.7 | 2.83 | 0.68 | 0.69 |
| reconvergent | 1000000 | csr | critical | 0.1% | 4 | 1648663 → 1813372 | 199,756.8 | 71,216.7 | 48,358.7 | 2.80 | 0.68 | 0.70 |
| reconvergent | 1000000 | csr | critical | 0.1% | 6 | 1648663 → 1813372 | 149,122.9 | 59,851.7 | 41,302.7 | 2.49 | 0.69 | 0.71 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 1877097 → 1946264 | 717,393.6 | 242,736.1 | 154,082.6 | 2.96 | 0.63 | 0.68 |
| reconvergent | 1000000 | csr | critical | 1% | 2 | 1877097 → 1946264 | 388,236.8 | 139,665.6 | 83,074.1 | 2.78 | 0.59 | 0.67 |
| reconvergent | 1000000 | csr | critical | 1% | 4 | 1877097 → 1946264 | 229,888.5 | 89,266.5 | 47,952.9 | 2.58 | 0.54 | 0.66 |
| reconvergent | 1000000 | csr | critical | 1% | 6 | 1877097 → 1946264 | 175,950.2 | 77,496.2 | 41,363.4 | 2.27 | 0.53 | 0.68 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 1 | 7687 → 7687 | 2,614.7 | 2,616.6 | 154,174.7 | 1.00 | 58.92 | 63.96 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 2 | 7687 → 7687 | 2,614.6 | 2,582.2 | 82,609.6 | 1.01 | 31.99 | 34.75 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 4 | 7687 → 7687 | 2,619.9 | 2,605.7 | 47,917.2 | 1.01 | 18.39 | 19.99 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 6 | 7687 → 7687 | 2,605.8 | 2,624.1 | 41,818.3 | 0.99 | 15.94 | 17.29 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 374199 → 827300 | 114,576.9 | 123,482.4 | 153,266.9 | 0.93 | 1.24 | 1.26 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 2 | 374199 → 827300 | 81,556.0 | 77,201.3 | 82,718.2 | 1.06 | 1.07 | 1.10 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 4 | 374199 → 827300 | 54,768.2 | 49,630.8 | 48,048.9 | 1.10 | 0.97 | 1.00 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 6 | 374199 → 827300 | 43,530.9 | 42,619.8 | 41,331.0 | 1.02 | 0.97 | 1.01 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 1508836 → 1851885 | 551,033.6 | 236,298.8 | 153,428.7 | 2.33 | 0.65 | 0.70 |
| reconvergent | 1000000 | csr | distributed | 1% | 2 | 1508836 → 1851885 | 331,889.3 | 139,527.9 | 82,385.3 | 2.38 | 0.59 | 0.67 |
| reconvergent | 1000000 | csr | distributed | 1% | 4 | 1508836 → 1851885 | 206,355.0 | 88,499.1 | 47,761.4 | 2.33 | 0.54 | 0.66 |
| reconvergent | 1000000 | csr | distributed | 1% | 6 | 1508836 → 1851885 | 158,511.3 | 77,289.1 | 41,389.9 | 2.05 | 0.54 | 0.68 |
| reconvergent | 1000000 | csr | localized | 0.01% | 1 | 11514 → 11514 | 3,775.8 | 3,780.6 | 154,210.6 | 1.00 | 40.79 | 42.75 |
| reconvergent | 1000000 | csr | localized | 0.01% | 2 | 11514 → 11514 | 3,178.3 | 3,190.2 | 82,904.0 | 1.00 | 25.99 | 27.48 |
| reconvergent | 1000000 | csr | localized | 0.01% | 4 | 11514 → 11514 | 3,219.4 | 3,202.7 | 47,856.8 | 1.01 | 14.94 | 15.79 |
| reconvergent | 1000000 | csr | localized | 0.01% | 6 | 11514 → 11514 | 3,215.2 | 3,196.4 | 41,453.8 | 1.01 | 12.97 | 13.71 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 105338 → 105338 | 32,434.6 | 32,373.3 | 153,441.9 | 1.00 | 4.74 | 4.96 |
| reconvergent | 1000000 | csr | localized | 0.1% | 2 | 105338 → 105338 | 24,707.3 | 24,155.2 | 82,406.5 | 1.02 | 3.41 | 3.63 |
| reconvergent | 1000000 | csr | localized | 0.1% | 4 | 105338 → 105338 | 17,094.2 | 17,342.3 | 48,261.9 | 0.99 | 2.78 | 3.04 |
| reconvergent | 1000000 | csr | localized | 0.1% | 6 | 105338 → 105338 | 15,198.2 | 15,254.7 | 41,393.6 | 1.00 | 2.71 | 3.00 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 795586 → 1069623 | 290,806.8 | 150,242.6 | 153,678.6 | 1.94 | 1.02 | 1.13 |
| reconvergent | 1000000 | csr | localized | 1% | 2 | 795586 → 1069623 | 179,159.9 | 89,860.8 | 82,867.7 | 1.99 | 0.92 | 1.10 |
| reconvergent | 1000000 | csr | localized | 1% | 4 | 795586 → 1069623 | 115,733.4 | 59,472.4 | 48,335.4 | 1.95 | 0.81 | 1.07 |
| reconvergent | 1000000 | csr | localized | 1% | 6 | 795586 → 1069623 | 91,254.6 | 52,112.4 | 41,372.9 | 1.75 | 0.79 | 1.09 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1 | 1237510 → 1569931 | 131,609.4 | 43,914.7 | 32,577.8 | 3.00 | 0.74 | 0.75 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 2 | 1237510 → 1569931 | 97,082.3 | 24,870.2 | 15,812.1 | 3.90 | 0.64 | 0.64 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 4 | 1237510 → 1569931 | 71,577.3 | 14,983.5 | 9,096.4 | 4.78 | 0.61 | 0.62 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 6 | 1237510 → 1569931 | 66,266.3 | 11,833.2 | 7,361.3 | 5.60 | 0.62 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 1648663 → 1813372 | 166,934.9 | 46,141.3 | 32,584.4 | 3.62 | 0.71 | 0.73 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 2 | 1648663 → 1813372 | 122,437.2 | 26,329.1 | 15,929.3 | 4.65 | 0.61 | 0.65 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 4 | 1648663 → 1813372 | 87,911.5 | 16,189.0 | 9,183.2 | 5.43 | 0.57 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 6 | 1648663 → 1813372 | 82,012.5 | 13,152.2 | 7,401.6 | 6.24 | 0.56 | 0.64 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 1877097 → 1946264 | 197,312.6 | 58,969.9 | 32,574.0 | 3.35 | 0.55 | 0.75 |
| reconvergent | 1000000 | csr_level | critical | 1% | 2 | 1877097 → 1946264 | 149,272.7 | 39,929.6 | 16,118.7 | 3.74 | 0.40 | 0.67 |
| reconvergent | 1000000 | csr_level | critical | 1% | 4 | 1877097 → 1946264 | 107,873.2 | 30,457.8 | 9,238.8 | 3.54 | 0.30 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 1% | 6 | 1877097 → 1946264 | 105,903.0 | 27,422.7 | 7,369.0 | 3.86 | 0.27 | 0.63 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 1 | 7687 → 7687 | 1,827.5 | 1,828.9 | 32,593.7 | 1.00 | 17.82 | 20.26 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 2 | 7687 → 7687 | 1,830.5 | 1,828.4 | 15,904.5 | 1.00 | 8.70 | 9.88 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 4 | 7687 → 7687 | 1,819.5 | 1,828.3 | 9,274.5 | 1.00 | 5.07 | 5.76 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 6 | 7687 → 7687 | 1,823.7 | 1,824.1 | 7,383.9 | 1.00 | 4.05 | 4.60 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 374199 → 827300 | 43,167.5 | 35,479.2 | 32,645.5 | 1.22 | 0.92 | 0.97 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 2 | 374199 → 827300 | 33,694.5 | 24,727.2 | 15,811.4 | 1.36 | 0.64 | 0.69 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 4 | 374199 → 827300 | 26,054.7 | 18,816.7 | 9,200.4 | 1.38 | 0.49 | 0.54 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 6 | 374199 → 827300 | 23,865.8 | 17,277.8 | 7,384.1 | 1.38 | 0.43 | 0.48 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 1508836 → 1851885 | 173,808.7 | 70,194.2 | 32,619.5 | 2.48 | 0.46 | 0.61 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 2 | 1508836 → 1851885 | 132,483.3 | 46,424.2 | 15,974.0 | 2.85 | 0.34 | 0.54 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 4 | 1508836 → 1851885 | 100,573.8 | 34,541.0 | 9,143.7 | 2.91 | 0.26 | 0.51 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 6 | 1508836 → 1851885 | 95,844.7 | 30,517.0 | 7,356.8 | 3.14 | 0.24 | 0.53 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 1 | 11514 → 11514 | 2,058.4 | 2,051.0 | 32,763.7 | 1.00 | 15.97 | 17.21 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 2 | 11514 → 11514 | 1,783.8 | 1,790.4 | 15,804.0 | 1.00 | 8.83 | 9.60 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 4 | 11514 → 11514 | 1,814.0 | 1,798.1 | 9,179.1 | 1.01 | 5.10 | 5.56 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 6 | 11514 → 11514 | 1,811.3 | 1,783.8 | 7,371.7 | 1.02 | 4.13 | 4.50 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 105338 → 105338 | 14,561.6 | 14,511.1 | 32,588.8 | 1.00 | 2.25 | 2.46 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 2 | 105338 → 105338 | 11,572.7 | 11,622.6 | 15,839.7 | 1.00 | 1.36 | 1.53 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 4 | 105338 → 105338 | 9,361.1 | 9,360.2 | 9,228.1 | 1.00 | 0.99 | 1.14 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 6 | 105338 → 105338 | 8,801.0 | 8,834.0 | 7,363.5 | 1.00 | 0.83 | 0.97 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 795586 → 1069623 | 95,895.1 | 43,743.1 | 32,655.4 | 2.19 | 0.75 | 1.02 |
| reconvergent | 1000000 | csr_level | localized | 1% | 2 | 795586 → 1069623 | 74,346.4 | 29,788.8 | 16,022.6 | 2.50 | 0.54 | 0.88 |
| reconvergent | 1000000 | csr_level | localized | 1% | 4 | 795586 → 1069623 | 57,872.8 | 22,691.8 | 9,147.4 | 2.55 | 0.40 | 0.83 |
| reconvergent | 1000000 | csr_level | localized | 1% | 6 | 795586 → 1069623 | 54,346.8 | 20,142.5 | 7,345.9 | 2.70 | 0.36 | 0.86 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 70.4 |
| layered | 1000000 | 650.2 |
| random | 100000 | 71.5 |
| random | 1000000 | 664.2 |
| reconvergent | 100000 | 69.3 |
| reconvergent | 1000000 | 652.4 |

152 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/incremental/hybrid_buckets/t1; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_hybrid/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t2; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_hybrid/t4; layered/100000/csr/incremental/parallel_hybrid/t4; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t4

