# Timing Graph Lab — results summary

- rows: 25956; commits: 1da158b71f85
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
| layered | 100000 | critical | 0.01% | 40 | level_buckets | 99867 | 106506 | 86846 | 14,212.8 | 6,453.9 | 0.45 |
| layered | 100000 | distributed | 0.01% | 40 | level_buckets | 99810 | 556 | 119 | 100.3 | 6,289.2 | 62.73 |
| layered | 100000 | localized | 0.01% | 40 | level_buckets | 93055 | 668 | 163 | 109.8 | 6,377.4 | 58.11 |
| layered | 100000 | critical | 0.1% | 396 | level_buckets | 99906 | 168444 | 98623 | 22,107.1 | 6,261.8 | 0.28 |
| layered | 100000 | distributed | 0.1% | 396 | level_buckets | 99896 | 24583 | 6915 | 2,862.0 | 6,352.1 | 2.22 |
| layered | 100000 | localized | 0.1% | 396 | level_buckets | 96225 | 6817 | 1949 | 899.0 | 6,378.6 | 7.10 |
| layered | 100000 | critical | 1% | 3960 | level_buckets | 99930 | 188588 | 99859 | 25,217.0 | 6,269.1 | 0.25 |
| layered | 100000 | distributed | 1% | 3960 | level_buckets | 99937 | 145196 | 69102 | 19,389.4 | 6,221.7 | 0.32 |
| layered | 100000 | localized | 1% | 3960 | level_buckets | 99142 | 76011 | 42759 | 11,656.1 | 6,478.9 | 0.56 |
| layered | 1000000 | critical | 0.01% | 396 | level_buckets | 998767 | 1378044 | 875470 | 523,561.9 | 156,749.1 | 0.30 |
| layered | 1000000 | distributed | 0.01% | 396 | level_buckets | 998741 | 22904 | 5756 | 7,718.3 | 160,094.4 | 20.74 |
| layered | 1000000 | localized | 0.01% | 396 | level_buckets | 939436 | 9118 | 2377 | 3,071.4 | 158,886.8 | 51.73 |
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 683,732.4 | 159,494.0 | 0.23 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 74,220.1 | 157,119.9 | 2.12 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 43,484.5 | 158,917.3 | 3.65 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 768,891.9 | 157,099.3 | 0.20 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 602,419.5 | 158,695.9 | 0.26 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 350,373.4 | 158,835.2 | 0.45 |
| random | 100000 | critical | 0.01% | 40 | level_buckets | 98229 | 102974 | 98065 | 12,822.1 | 7,040.2 | 0.55 |
| random | 100000 | distributed | 0.01% | 40 | level_buckets | 89358 | 182 | 26 | 46.65 | 7,035.0 | 150.80 |
| random | 100000 | localized | 0.01% | 40 | level_buckets | 71628 | 2133 | 393 | 279.5 | 7,039.2 | 25.19 |
| random | 100000 | critical | 0.1% | 400 | level_buckets | 98441 | 109518 | 98162 | 14,212.4 | 7,038.6 | 0.50 |
| random | 100000 | distributed | 0.1% | 400 | level_buckets | 97639 | 6419 | 1810 | 913.4 | 6,925.8 | 7.58 |
| random | 100000 | localized | 0.1% | 400 | level_buckets | 60052 | 4293 | 1485 | 677.2 | 6,946.4 | 10.26 |
| random | 100000 | critical | 1% | 4000 | level_buckets | 98815 | 131247 | 98586 | 17,663.3 | 6,801.8 | 0.39 |
| random | 100000 | distributed | 1% | 4000 | level_buckets | 98711 | 77330 | 33803 | 10,315.8 | 6,931.5 | 0.67 |
| random | 100000 | localized | 1% | 4000 | level_buckets | 98485 | 52087 | 14608 | 6,425.3 | 6,950.1 | 1.08 |
| random | 1000000 | critical | 0.01% | 400 | level_buckets | 982207 | 1022760 | 980594 | 353,157.6 | 175,273.8 | 0.50 |
| random | 1000000 | distributed | 0.01% | 400 | level_buckets | 980410 | 5699 | 1366 | 2,162.7 | 173,679.7 | 80.31 |
| random | 1000000 | localized | 0.01% | 400 | level_buckets | 840122 | 2694 | 623 | 1,258.2 | 177,789.0 | 141.31 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 390,416.4 | 172,671.2 | 0.44 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 55,639.3 | 173,857.2 | 3.12 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,391.0 | 175,515.6 | 8.61 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 488,833.4 | 173,170.4 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 361,347.8 | 173,879.5 | 0.48 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 374,539.0 | 175,523.8 | 0.47 |
| reconvergent | 100000 | critical | 0.01% | 40 | level_buckets | 99605 | 136503 | 81745 | 17,815.5 | 6,297.2 | 0.35 |
| reconvergent | 100000 | distributed | 0.01% | 40 | level_buckets | 99815 | 1107 | 272 | 161.5 | 6,283.6 | 38.91 |
| reconvergent | 100000 | localized | 0.01% | 40 | level_buckets | 91992 | 826 | 203 | 116.1 | 6,290.2 | 54.18 |
| reconvergent | 100000 | critical | 0.1% | 396 | level_buckets | 99920 | 168334 | 98993 | 21,366.6 | 6,240.1 | 0.29 |
| reconvergent | 100000 | distributed | 0.1% | 396 | level_buckets | 99897 | 12792 | 3355 | 1,437.6 | 6,349.1 | 4.42 |
| reconvergent | 100000 | localized | 0.1% | 396 | level_buckets | 98016 | 13527 | 3801 | 1,550.2 | 6,385.1 | 4.12 |
| reconvergent | 100000 | critical | 1% | 3960 | level_buckets | 99975 | 188266 | 99884 | 23,893.8 | 6,162.8 | 0.26 |
| reconvergent | 100000 | distributed | 1% | 3960 | level_buckets | 99962 | 161035 | 94246 | 20,870.1 | 6,194.7 | 0.30 |
| reconvergent | 100000 | localized | 1% | 3960 | level_buckets | 98273 | 69800 | 34622 | 9,759.2 | 6,171.2 | 0.63 |
| reconvergent | 1000000 | critical | 0.01% | 396 | level_buckets | 998647 | 1237510 | 653332 | 471,032.7 | 158,825.9 | 0.34 |
| reconvergent | 1000000 | distributed | 0.01% | 396 | level_buckets | 998340 | 7687 | 1754 | 2,650.9 | 158,145.7 | 59.66 |
| reconvergent | 1000000 | localized | 0.01% | 396 | level_buckets | 915365 | 11514 | 3089 | 4,003.3 | 158,693.7 | 39.64 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 667,314.5 | 159,562.2 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 124,028.1 | 161,909.7 | 1.31 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 34,991.2 | 160,812.1 | 4.60 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 753,561.1 | 158,040.8 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 592,111.4 | 161,973.1 | 0.27 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 299,533.2 | 162,289.4 | 0.54 |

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
| layered | 100000 | critical | 0.01% | full recompute | 3,519.4 | 1,764.6 | 1.99 |
| layered | 100000 | distributed | 0.01% | full recompute | 3,847.5 | 1,772.4 | 2.17 |
| layered | 100000 | localized | 0.01% | full recompute | 3,642.8 | 1,771.4 | 2.06 |
| layered | 100000 | critical | 0.1% | full recompute | 3,515.4 | 1,759.4 | 2.00 |
| layered | 100000 | distributed | 0.1% | full recompute | 3,545.9 | 1,761.9 | 2.01 |
| layered | 100000 | localized | 0.1% | full recompute | 3,566.3 | 1,772.5 | 2.01 |
| layered | 100000 | critical | 1% | full recompute | 3,602.3 | 1,761.2 | 2.05 |
| layered | 100000 | distributed | 1% | full recompute | 3,537.7 | 1,745.0 | 2.03 |
| layered | 100000 | localized | 1% | full recompute | 3,641.2 | 1,769.8 | 2.06 |
| layered | 100000 | critical | 0.01% | full recompute | 2,190.7 | 1,374.6 | 1.59 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,258.2 | 1,379.9 | 1.64 |
| layered | 100000 | localized | 0.01% | full recompute | 2,216.9 | 1,382.0 | 1.60 |
| layered | 100000 | critical | 0.1% | full recompute | 2,405.0 | 1,376.8 | 1.75 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,144.1 | 1,377.8 | 1.56 |
| layered | 100000 | localized | 0.1% | full recompute | 2,315.5 | 1,368.1 | 1.69 |
| layered | 100000 | critical | 1% | full recompute | 2,149.1 | 1,387.2 | 1.55 |
| layered | 100000 | distributed | 1% | full recompute | 2,148.3 | 1,384.8 | 1.55 |
| layered | 100000 | localized | 1% | full recompute | 2,188.1 | 1,367.8 | 1.60 |
| layered | 100000 | critical | 0.01% | full recompute | 2,759.9 | 1,356.7 | 2.03 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,769.0 | 1,468.2 | 1.89 |
| layered | 100000 | localized | 0.01% | full recompute | 2,874.4 | 1,474.9 | 1.95 |
| layered | 100000 | critical | 0.1% | full recompute | 2,698.7 | 1,410.2 | 1.91 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,752.6 | 1,347.3 | 2.04 |
| layered | 100000 | localized | 0.1% | full recompute | 2,750.2 | 1,409.3 | 1.95 |
| layered | 100000 | critical | 1% | full recompute | 2,888.2 | 1,413.0 | 2.04 |
| layered | 100000 | distributed | 1% | full recompute | 2,716.5 | 1,382.6 | 1.96 |
| layered | 100000 | localized | 1% | full recompute | 2,929.0 | 1,477.9 | 1.98 |
| layered | 100000 | critical | 0.01% | full recompute | 6,453.9 | 2,672.1 | 2.42 |
| layered | 100000 | distributed | 0.01% | full recompute | 6,289.2 | 2,655.9 | 2.37 |
| layered | 100000 | localized | 0.01% | full recompute | 6,377.4 | 2,644.9 | 2.41 |
| layered | 100000 | critical | 0.1% | full recompute | 6,261.8 | 2,663.2 | 2.35 |
| layered | 100000 | distributed | 0.1% | full recompute | 6,352.1 | 2,649.1 | 2.40 |
| layered | 100000 | localized | 0.1% | full recompute | 6,378.6 | 2,650.2 | 2.41 |
| layered | 100000 | critical | 1% | full recompute | 6,269.1 | 2,656.2 | 2.36 |
| layered | 100000 | distributed | 1% | full recompute | 6,221.7 | 2,661.6 | 2.34 |
| layered | 100000 | localized | 1% | full recompute | 6,478.9 | 2,663.9 | 2.43 |
| layered | 100000 | critical | 0.01% | level_buckets | 14,212.8 | 6,469.5 | 2.20 |
| layered | 100000 | distributed | 0.01% | level_buckets | 100.3 | 114.5 | 0.88 |
| layered | 100000 | localized | 0.01% | level_buckets | 109.8 | 92.61 | 1.19 |
| layered | 100000 | critical | 0.1% | level_buckets | 22,107.1 | 9,990.5 | 2.21 |
| layered | 100000 | distributed | 0.1% | level_buckets | 2,862.0 | 1,868.8 | 1.53 |
| layered | 100000 | localized | 0.1% | level_buckets | 899.0 | 569.9 | 1.58 |
| layered | 100000 | critical | 1% | level_buckets | 25,217.0 | 11,906.4 | 2.12 |
| layered | 100000 | distributed | 1% | level_buckets | 19,389.4 | 9,836.5 | 1.97 |
| layered | 100000 | localized | 1% | level_buckets | 11,656.1 | 5,104.6 | 2.28 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 8,783.4 | 6,494.8 | 1.35 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 94.44 | 107.9 | 0.88 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 108.3 | 102.1 | 1.06 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 13,086.0 | 9,806.6 | 1.33 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,488.3 | 1,886.5 | 1.32 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 821.6 | 562.7 | 1.46 |
| layered | 100000 | critical | 1% | parallel_buckets | 16,180.0 | 12,036.7 | 1.34 |
| layered | 100000 | distributed | 1% | parallel_buckets | 12,565.7 | 9,326.7 | 1.35 |
| layered | 100000 | localized | 1% | parallel_buckets | 7,082.1 | 5,145.0 | 1.38 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 5,649.4 | 5,614.8 | 1.01 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 95.15 | 104.4 | 0.91 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 110.3 | 101.4 | 1.09 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 8,410.6 | 8,297.1 | 1.01 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,466.5 | 1,844.9 | 1.34 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 843.3 | 536.6 | 1.57 |
| layered | 100000 | critical | 1% | parallel_buckets | 9,800.8 | 9,933.7 | 0.99 |
| layered | 100000 | distributed | 1% | parallel_buckets | 8,515.9 | 7,766.9 | 1.10 |
| layered | 100000 | localized | 1% | parallel_buckets | 4,590.4 | 4,260.5 | 1.08 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 6,713.1 | 5,660.6 | 1.19 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 115.6 | 129.8 | 0.89 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 111.6 | 96.61 | 1.16 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 9,601.8 | 8,557.2 | 1.12 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,413.0 | 2,188.1 | 1.10 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 978.6 | 621.7 | 1.57 |
| layered | 100000 | critical | 1% | parallel_buckets | 12,038.6 | 10,524.6 | 1.14 |
| layered | 100000 | distributed | 1% | parallel_buckets | 9,435.3 | 8,333.1 | 1.13 |
| layered | 100000 | localized | 1% | parallel_buckets | 5,556.1 | 4,124.5 | 1.35 |
| layered | 1000000 | critical | 0.01% | full recompute | 84,230.1 | 14,902.6 | 5.65 |
| layered | 1000000 | distributed | 0.01% | full recompute | 85,060.9 | 14,763.5 | 5.76 |
| layered | 1000000 | localized | 0.01% | full recompute | 86,972.9 | 14,793.9 | 5.88 |
| layered | 1000000 | critical | 0.1% | full recompute | 85,216.7 | 14,770.0 | 5.77 |
| layered | 1000000 | distributed | 0.1% | full recompute | 84,439.6 | 14,840.8 | 5.69 |
| layered | 1000000 | localized | 0.1% | full recompute | 85,877.4 | 14,834.9 | 5.79 |
| layered | 1000000 | critical | 1% | full recompute | 84,704.2 | 14,951.8 | 5.67 |
| layered | 1000000 | distributed | 1% | full recompute | 85,292.7 | 14,714.4 | 5.80 |
| layered | 1000000 | localized | 1% | full recompute | 84,726.1 | 14,775.2 | 5.73 |
| layered | 1000000 | critical | 0.01% | full recompute | 49,893.5 | 8,958.9 | 5.57 |
| layered | 1000000 | distributed | 0.01% | full recompute | 50,005.5 | 8,952.7 | 5.59 |
| layered | 1000000 | localized | 0.01% | full recompute | 50,503.9 | 8,963.9 | 5.63 |
| layered | 1000000 | critical | 0.1% | full recompute | 49,678.6 | 8,934.6 | 5.56 |
| layered | 1000000 | distributed | 0.1% | full recompute | 50,316.4 | 8,958.3 | 5.62 |
| layered | 1000000 | localized | 0.1% | full recompute | 50,335.6 | 8,882.0 | 5.67 |
| layered | 1000000 | critical | 1% | full recompute | 49,796.7 | 8,973.7 | 5.55 |
| layered | 1000000 | distributed | 1% | full recompute | 50,912.2 | 8,949.7 | 5.69 |
| layered | 1000000 | localized | 1% | full recompute | 50,500.2 | 8,913.0 | 5.67 |
| layered | 1000000 | critical | 0.01% | full recompute | 44,176.3 | 7,403.9 | 5.97 |
| layered | 1000000 | distributed | 0.01% | full recompute | 44,477.6 | 7,225.1 | 6.16 |
| layered | 1000000 | localized | 0.01% | full recompute | 44,326.9 | 7,181.5 | 6.17 |
| layered | 1000000 | critical | 0.1% | full recompute | 44,250.2 | 7,134.3 | 6.20 |
| layered | 1000000 | distributed | 0.1% | full recompute | 44,460.3 | 7,112.8 | 6.25 |
| layered | 1000000 | localized | 0.1% | full recompute | 44,581.0 | 7,259.1 | 6.14 |
| layered | 1000000 | critical | 1% | full recompute | 44,444.5 | 7,213.5 | 6.16 |
| layered | 1000000 | distributed | 1% | full recompute | 44,162.4 | 7,249.8 | 6.09 |
| layered | 1000000 | localized | 1% | full recompute | 44,064.3 | 7,178.1 | 6.14 |
| layered | 1000000 | critical | 0.01% | full recompute | 156,749.1 | 28,569.3 | 5.49 |
| layered | 1000000 | distributed | 0.01% | full recompute | 160,094.4 | 28,551.4 | 5.61 |
| layered | 1000000 | localized | 0.01% | full recompute | 158,886.8 | 28,527.1 | 5.57 |
| layered | 1000000 | critical | 0.1% | full recompute | 159,494.0 | 28,631.3 | 5.57 |
| layered | 1000000 | distributed | 0.1% | full recompute | 157,119.9 | 28,811.5 | 5.45 |
| layered | 1000000 | localized | 0.1% | full recompute | 158,917.3 | 28,683.3 | 5.54 |
| layered | 1000000 | critical | 1% | full recompute | 157,099.3 | 28,728.7 | 5.47 |
| layered | 1000000 | distributed | 1% | full recompute | 158,695.9 | 28,803.8 | 5.51 |
| layered | 1000000 | localized | 1% | full recompute | 158,835.2 | 28,634.4 | 5.55 |
| layered | 1000000 | critical | 0.01% | level_buckets | 523,561.9 | 125,878.6 | 4.16 |
| layered | 1000000 | distributed | 0.01% | level_buckets | 7,718.3 | 4,030.9 | 1.91 |
| layered | 1000000 | localized | 0.01% | level_buckets | 3,071.4 | 1,555.7 | 1.97 |
| layered | 1000000 | critical | 0.1% | level_buckets | 683,732.4 | 150,950.6 | 4.53 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 74,220.1 | 29,205.3 | 2.54 |
| layered | 1000000 | localized | 0.1% | level_buckets | 43,484.5 | 15,268.1 | 2.85 |
| layered | 1000000 | critical | 1% | level_buckets | 768,891.9 | 179,511.4 | 4.28 |
| layered | 1000000 | distributed | 1% | level_buckets | 602,419.5 | 164,805.9 | 3.66 |
| layered | 1000000 | localized | 1% | level_buckets | 350,373.4 | 96,427.1 | 3.63 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 225,444.6 | 83,847.4 | 2.69 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 6,226.1 | 3,671.0 | 1.70 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,293.9 | 1,280.2 | 1.79 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 279,430.1 | 102,402.7 | 2.73 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 35,042.4 | 20,220.2 | 1.73 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 21,224.1 | 10,753.4 | 1.97 |
| layered | 1000000 | critical | 1% | parallel_buckets | 318,964.5 | 125,511.0 | 2.54 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 275,593.1 | 113,426.7 | 2.43 |
| layered | 1000000 | localized | 1% | parallel_buckets | 164,530.8 | 66,901.4 | 2.46 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 127,039.0 | 49,135.2 | 2.59 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 6,104.6 | 3,608.8 | 1.69 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,316.2 | 1,275.3 | 1.82 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 158,495.3 | 61,511.2 | 2.58 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 22,007.2 | 13,427.3 | 1.64 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 14,055.6 | 7,324.5 | 1.92 |
| layered | 1000000 | critical | 1% | parallel_buckets | 185,688.8 | 82,256.9 | 2.26 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 163,229.7 | 74,056.0 | 2.20 |
| layered | 1000000 | localized | 1% | parallel_buckets | 99,729.2 | 44,017.4 | 2.27 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 94,963.0 | 42,610.2 | 2.23 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 6,156.4 | 3,603.3 | 1.71 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,465.2 | 1,273.7 | 1.94 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 119,613.2 | 55,342.1 | 2.16 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 19,649.0 | 11,884.1 | 1.65 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 12,013.9 | 6,345.2 | 1.89 |
| layered | 1000000 | critical | 1% | parallel_buckets | 145,974.9 | 74,405.9 | 1.96 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 124,523.0 | 70,365.7 | 1.77 |
| layered | 1000000 | localized | 1% | parallel_buckets | 77,464.1 | 38,974.7 | 1.99 |
| random | 100000 | critical | 0.01% | full recompute | 3,855.6 | 2,074.9 | 1.86 |
| random | 100000 | distributed | 0.01% | full recompute | 3,818.8 | 2,110.8 | 1.81 |
| random | 100000 | localized | 0.01% | full recompute | 3,913.9 | 2,092.6 | 1.87 |
| random | 100000 | critical | 0.1% | full recompute | 3,909.1 | 2,079.6 | 1.88 |
| random | 100000 | distributed | 0.1% | full recompute | 3,927.5 | 2,089.4 | 1.88 |
| random | 100000 | localized | 0.1% | full recompute | 3,814.5 | 2,081.4 | 1.83 |
| random | 100000 | critical | 1% | full recompute | 3,829.9 | 2,098.5 | 1.83 |
| random | 100000 | distributed | 1% | full recompute | 3,889.2 | 2,066.3 | 1.88 |
| random | 100000 | localized | 1% | full recompute | 3,780.6 | 2,081.6 | 1.82 |
| random | 100000 | critical | 0.01% | full recompute | 2,425.8 | 1,248.8 | 1.94 |
| random | 100000 | distributed | 0.01% | full recompute | 2,457.0 | 1,249.7 | 1.97 |
| random | 100000 | localized | 0.01% | full recompute | 2,412.7 | 1,252.7 | 1.93 |
| random | 100000 | critical | 0.1% | full recompute | 2,386.0 | 1,238.4 | 1.93 |
| random | 100000 | distributed | 0.1% | full recompute | 2,395.3 | 1,246.9 | 1.92 |
| random | 100000 | localized | 0.1% | full recompute | 2,436.8 | 1,244.0 | 1.96 |
| random | 100000 | critical | 1% | full recompute | 2,375.9 | 1,240.4 | 1.92 |
| random | 100000 | distributed | 1% | full recompute | 2,401.3 | 1,259.1 | 1.91 |
| random | 100000 | localized | 1% | full recompute | 2,446.6 | 1,238.7 | 1.98 |
| random | 100000 | critical | 0.01% | full recompute | 2,002.0 | 986.4 | 2.03 |
| random | 100000 | distributed | 0.01% | full recompute | 2,053.3 | 991.2 | 2.07 |
| random | 100000 | localized | 0.01% | full recompute | 2,047.7 | 986.6 | 2.08 |
| random | 100000 | critical | 0.1% | full recompute | 1,995.5 | 982.0 | 2.03 |
| random | 100000 | distributed | 0.1% | full recompute | 2,344.4 | 996.8 | 2.35 |
| random | 100000 | localized | 0.1% | full recompute | 2,025.9 | 1,003.9 | 2.02 |
| random | 100000 | critical | 1% | full recompute | 1,992.5 | 984.4 | 2.02 |
| random | 100000 | distributed | 1% | full recompute | 2,003.3 | 984.3 | 2.04 |
| random | 100000 | localized | 1% | full recompute | 2,020.3 | 987.4 | 2.05 |
| random | 100000 | critical | 0.01% | full recompute | 7,040.2 | 4,233.9 | 1.66 |
| random | 100000 | distributed | 0.01% | full recompute | 7,035.0 | 4,299.1 | 1.64 |
| random | 100000 | localized | 0.01% | full recompute | 7,039.2 | 4,249.3 | 1.66 |
| random | 100000 | critical | 0.1% | full recompute | 7,038.6 | 4,246.2 | 1.66 |
| random | 100000 | distributed | 0.1% | full recompute | 6,925.8 | 4,221.6 | 1.64 |
| random | 100000 | localized | 0.1% | full recompute | 6,946.4 | 4,286.5 | 1.62 |
| random | 100000 | critical | 1% | full recompute | 6,801.8 | 4,252.8 | 1.60 |
| random | 100000 | distributed | 1% | full recompute | 6,931.5 | 4,212.5 | 1.65 |
| random | 100000 | localized | 1% | full recompute | 6,950.1 | 4,295.6 | 1.62 |
| random | 100000 | critical | 0.01% | level_buckets | 12,822.1 | 9,419.7 | 1.36 |
| random | 100000 | distributed | 0.01% | level_buckets | 46.65 | 50.27 | 0.93 |
| random | 100000 | localized | 0.01% | level_buckets | 279.5 | 247.8 | 1.13 |
| random | 100000 | critical | 0.1% | level_buckets | 14,212.4 | 10,178.0 | 1.40 |
| random | 100000 | distributed | 0.1% | level_buckets | 913.4 | 914.0 | 1.00 |
| random | 100000 | localized | 0.1% | level_buckets | 677.2 | 587.0 | 1.15 |
| random | 100000 | critical | 1% | level_buckets | 17,663.3 | 12,812.9 | 1.38 |
| random | 100000 | distributed | 1% | level_buckets | 10,315.8 | 8,056.1 | 1.28 |
| random | 100000 | localized | 1% | level_buckets | 6,425.3 | 5,069.2 | 1.27 |
| random | 100000 | critical | 0.01% | parallel_buckets | 10,981.5 | 8,275.4 | 1.33 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 50.47 | 52.86 | 0.95 |
| random | 100000 | localized | 0.01% | parallel_buckets | 300.0 | 240.6 | 1.25 |
| random | 100000 | critical | 0.1% | parallel_buckets | 12,028.7 | 9,005.9 | 1.34 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 926.6 | 902.8 | 1.03 |
| random | 100000 | localized | 0.1% | parallel_buckets | 687.7 | 595.8 | 1.15 |
| random | 100000 | critical | 1% | parallel_buckets | 14,701.7 | 11,576.4 | 1.27 |
| random | 100000 | distributed | 1% | parallel_buckets | 8,931.6 | 7,147.2 | 1.25 |
| random | 100000 | localized | 1% | parallel_buckets | 6,061.9 | 4,809.2 | 1.26 |
| random | 100000 | critical | 0.01% | parallel_buckets | 7,802.4 | 6,495.4 | 1.20 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 49.59 | 49.86 | 0.99 |
| random | 100000 | localized | 0.01% | parallel_buckets | 280.7 | 242.5 | 1.16 |
| random | 100000 | critical | 0.1% | parallel_buckets | 8,727.0 | 7,166.9 | 1.22 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 910.1 | 903.1 | 1.01 |
| random | 100000 | localized | 0.1% | parallel_buckets | 678.6 | 592.7 | 1.14 |
| random | 100000 | critical | 1% | parallel_buckets | 10,805.2 | 8,733.1 | 1.24 |
| random | 100000 | distributed | 1% | parallel_buckets | 7,265.3 | 5,963.7 | 1.22 |
| random | 100000 | localized | 1% | parallel_buckets | 5,048.4 | 4,268.2 | 1.18 |
| random | 100000 | critical | 0.01% | parallel_buckets | 6,972.9 | 5,965.0 | 1.17 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 46.08 | 49.68 | 0.93 |
| random | 100000 | localized | 0.01% | parallel_buckets | 323.1 | 241.6 | 1.34 |
| random | 100000 | critical | 0.1% | parallel_buckets | 7,774.4 | 6,629.9 | 1.17 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 938.7 | 905.5 | 1.04 |
| random | 100000 | localized | 0.1% | parallel_buckets | 675.8 | 599.2 | 1.13 |
| random | 100000 | critical | 1% | parallel_buckets | 9,678.3 | 8,342.6 | 1.16 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,738.9 | 5,658.5 | 1.19 |
| random | 100000 | localized | 1% | parallel_buckets | 5,525.0 | 4,071.4 | 1.36 |
| random | 1000000 | critical | 0.01% | full recompute | 94,350.4 | 22,430.6 | 4.21 |
| random | 1000000 | distributed | 0.01% | full recompute | 92,807.9 | 22,191.9 | 4.18 |
| random | 1000000 | localized | 0.01% | full recompute | 93,932.4 | 22,110.8 | 4.25 |
| random | 1000000 | critical | 0.1% | full recompute | 93,371.9 | 22,228.9 | 4.20 |
| random | 1000000 | distributed | 0.1% | full recompute | 94,356.6 | 22,343.9 | 4.22 |
| random | 1000000 | localized | 0.1% | full recompute | 94,878.6 | 22,352.6 | 4.24 |
| random | 1000000 | critical | 1% | full recompute | 93,169.0 | 22,342.8 | 4.17 |
| random | 1000000 | distributed | 1% | full recompute | 94,010.6 | 22,331.3 | 4.21 |
| random | 1000000 | localized | 1% | full recompute | 94,411.3 | 22,157.5 | 4.26 |
| random | 1000000 | critical | 0.01% | full recompute | 55,967.7 | 12,531.8 | 4.47 |
| random | 1000000 | distributed | 0.01% | full recompute | 55,490.6 | 12,528.4 | 4.43 |
| random | 1000000 | localized | 0.01% | full recompute | 55,908.8 | 12,410.8 | 4.50 |
| random | 1000000 | critical | 0.1% | full recompute | 55,917.3 | 12,428.2 | 4.50 |
| random | 1000000 | distributed | 0.1% | full recompute | 56,097.3 | 12,469.4 | 4.50 |
| random | 1000000 | localized | 0.1% | full recompute | 55,732.2 | 12,520.4 | 4.45 |
| random | 1000000 | critical | 1% | full recompute | 55,555.7 | 12,404.9 | 4.48 |
| random | 1000000 | distributed | 1% | full recompute | 56,009.5 | 12,511.1 | 4.48 |
| random | 1000000 | localized | 1% | full recompute | 55,484.6 | 12,497.4 | 4.44 |
| random | 1000000 | critical | 0.01% | full recompute | 48,170.3 | 9,485.2 | 5.08 |
| random | 1000000 | distributed | 0.01% | full recompute | 48,114.7 | 9,247.9 | 5.20 |
| random | 1000000 | localized | 0.01% | full recompute | 48,163.8 | 9,547.7 | 5.04 |
| random | 1000000 | critical | 0.1% | full recompute | 48,126.9 | 9,344.9 | 5.15 |
| random | 1000000 | distributed | 0.1% | full recompute | 48,174.5 | 9,485.8 | 5.08 |
| random | 1000000 | localized | 0.1% | full recompute | 48,312.2 | 9,319.3 | 5.18 |
| random | 1000000 | critical | 1% | full recompute | 48,129.4 | 9,451.5 | 5.09 |
| random | 1000000 | distributed | 1% | full recompute | 48,088.9 | 9,419.9 | 5.11 |
| random | 1000000 | localized | 1% | full recompute | 48,068.0 | 9,246.2 | 5.20 |
| random | 1000000 | critical | 0.01% | full recompute | 175,273.8 | 48,227.6 | 3.63 |
| random | 1000000 | distributed | 0.01% | full recompute | 173,679.7 | 48,753.7 | 3.56 |
| random | 1000000 | localized | 0.01% | full recompute | 177,789.0 | 48,393.5 | 3.67 |
| random | 1000000 | critical | 0.1% | full recompute | 172,671.2 | 48,382.0 | 3.57 |
| random | 1000000 | distributed | 0.1% | full recompute | 173,857.2 | 48,534.0 | 3.58 |
| random | 1000000 | localized | 0.1% | full recompute | 175,515.6 | 48,802.3 | 3.60 |
| random | 1000000 | critical | 1% | full recompute | 173,170.4 | 48,967.9 | 3.54 |
| random | 1000000 | distributed | 1% | full recompute | 173,879.5 | 48,452.4 | 3.59 |
| random | 1000000 | localized | 1% | full recompute | 175,523.8 | 48,780.9 | 3.60 |
| random | 1000000 | critical | 0.01% | level_buckets | 353,157.6 | 132,145.0 | 2.67 |
| random | 1000000 | distributed | 0.01% | level_buckets | 2,162.7 | 1,670.2 | 1.29 |
| random | 1000000 | localized | 0.01% | level_buckets | 1,258.2 | 972.8 | 1.29 |
| random | 1000000 | critical | 0.1% | level_buckets | 390,416.4 | 149,962.7 | 2.60 |
| random | 1000000 | distributed | 0.1% | level_buckets | 55,639.3 | 28,478.6 | 1.95 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,391.0 | 12,037.9 | 1.69 |
| random | 1000000 | critical | 1% | level_buckets | 488,833.4 | 198,529.6 | 2.46 |
| random | 1000000 | distributed | 1% | level_buckets | 361,347.8 | 160,647.4 | 2.25 |
| random | 1000000 | localized | 1% | level_buckets | 374,539.0 | 149,167.8 | 2.51 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 230,802.9 | 107,964.8 | 2.14 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,163.7 | 1,718.5 | 1.26 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,266.4 | 976.7 | 1.30 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 254,450.0 | 120,567.2 | 2.11 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 43,655.1 | 23,310.8 | 1.87 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 16,579.1 | 10,123.3 | 1.64 |
| random | 1000000 | critical | 1% | parallel_buckets | 322,031.2 | 160,393.8 | 2.01 |
| random | 1000000 | distributed | 1% | parallel_buckets | 244,702.2 | 132,113.2 | 1.85 |
| random | 1000000 | localized | 1% | parallel_buckets | 248,234.1 | 121,657.7 | 2.04 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 139,547.2 | 71,649.2 | 1.95 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,147.1 | 1,642.3 | 1.31 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,265.4 | 981.3 | 1.29 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 153,297.5 | 80,947.1 | 1.89 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 33,753.7 | 18,752.1 | 1.80 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 14,714.3 | 9,209.6 | 1.60 |
| random | 1000000 | critical | 1% | parallel_buckets | 199,240.2 | 109,375.9 | 1.82 |
| random | 1000000 | distributed | 1% | parallel_buckets | 151,717.3 | 91,300.0 | 1.66 |
| random | 1000000 | localized | 1% | parallel_buckets | 155,217.0 | 86,382.4 | 1.80 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 112,179.4 | 62,307.0 | 1.80 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,160.7 | 1,642.9 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,259.7 | 970.9 | 1.30 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 122,520.6 | 69,555.9 | 1.76 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 29,158.0 | 17,235.2 | 1.69 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 13,977.0 | 8,664.4 | 1.61 |
| random | 1000000 | critical | 1% | parallel_buckets | 159,039.2 | 95,841.6 | 1.66 |
| random | 1000000 | distributed | 1% | parallel_buckets | 121,926.0 | 79,446.6 | 1.53 |
| random | 1000000 | localized | 1% | parallel_buckets | 126,566.6 | 77,464.2 | 1.63 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 3,455.0 | 1,590.0 | 2.17 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 3,558.5 | 1,572.9 | 2.26 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 3,707.9 | 1,588.3 | 2.33 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 3,509.1 | 1,567.7 | 2.24 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 3,533.2 | 1,579.8 | 2.24 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 3,675.0 | 1,592.2 | 2.31 |
| reconvergent | 100000 | critical | 1% | full recompute | 3,533.8 | 1,589.7 | 2.22 |
| reconvergent | 100000 | distributed | 1% | full recompute | 3,597.8 | 1,573.3 | 2.29 |
| reconvergent | 100000 | localized | 1% | full recompute | 3,555.2 | 1,568.6 | 2.27 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,061.7 | 1,000.4 | 2.06 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,081.5 | 1,007.2 | 2.07 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,131.2 | 1,013.9 | 2.10 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,061.6 | 1,000.4 | 2.06 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,356.9 | 999.5 | 2.36 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,082.4 | 1,017.7 | 2.05 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,050.7 | 996.1 | 2.06 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,099.9 | 1,007.7 | 2.08 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,073.2 | 1,001.3 | 2.07 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,098.6 | 1,012.5 | 2.07 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,136.9 | 1,008.9 | 2.12 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,090.7 | 1,013.9 | 2.06 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,132.4 | 1,015.3 | 2.10 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,237.3 | 1,004.6 | 2.23 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,106.3 | 1,021.0 | 2.06 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,058.8 | 1,010.7 | 2.04 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,079.7 | 1,011.8 | 2.06 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,110.5 | 1,011.9 | 2.09 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 6,297.2 | 2,641.3 | 2.38 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 6,283.6 | 2,608.9 | 2.41 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 6,290.2 | 2,623.0 | 2.40 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 6,240.1 | 2,627.8 | 2.37 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 6,349.1 | 2,638.2 | 2.41 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 6,385.1 | 2,621.7 | 2.44 |
| reconvergent | 100000 | critical | 1% | full recompute | 6,162.8 | 2,632.3 | 2.34 |
| reconvergent | 100000 | distributed | 1% | full recompute | 6,194.7 | 2,631.4 | 2.35 |
| reconvergent | 100000 | localized | 1% | full recompute | 6,171.2 | 2,619.7 | 2.36 |
| reconvergent | 100000 | critical | 0.01% | level_buckets | 17,815.5 | 9,174.4 | 1.94 |
| reconvergent | 100000 | distributed | 0.01% | level_buckets | 161.5 | 150.7 | 1.07 |
| reconvergent | 100000 | localized | 0.01% | level_buckets | 116.1 | 105.2 | 1.10 |
| reconvergent | 100000 | critical | 0.1% | level_buckets | 21,366.6 | 11,191.7 | 1.91 |
| reconvergent | 100000 | distributed | 0.1% | level_buckets | 1,437.6 | 1,194.2 | 1.20 |
| reconvergent | 100000 | localized | 0.1% | level_buckets | 1,550.2 | 967.0 | 1.60 |
| reconvergent | 100000 | critical | 1% | level_buckets | 23,893.8 | 12,759.3 | 1.87 |
| reconvergent | 100000 | distributed | 1% | level_buckets | 20,870.1 | 11,494.0 | 1.82 |
| reconvergent | 100000 | localized | 1% | level_buckets | 9,759.2 | 5,544.2 | 1.76 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 14,591.1 | 10,274.4 | 1.42 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 156.1 | 154.2 | 1.01 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 125.2 | 107.2 | 1.17 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 17,552.8 | 12,705.0 | 1.38 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,445.5 | 1,213.1 | 1.19 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,685.7 | 1,081.2 | 1.56 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 19,430.4 | 14,652.1 | 1.33 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 17,247.7 | 12,943.7 | 1.33 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 8,309.2 | 6,139.1 | 1.35 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,773.3 | 8,385.6 | 1.17 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 161.7 | 154.5 | 1.05 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 113.9 | 106.2 | 1.07 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 11,520.9 | 10,370.5 | 1.11 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,466.8 | 1,207.7 | 1.21 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,707.1 | 1,103.7 | 1.55 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,671.3 | 11,686.2 | 1.08 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 12,298.0 | 10,657.9 | 1.15 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 6,238.1 | 5,066.3 | 1.23 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,772.3 | 8,597.1 | 1.14 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 164.1 | 155.0 | 1.06 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 114.9 | 107.7 | 1.07 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 12,002.5 | 10,389.4 | 1.16 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,474.6 | 1,216.9 | 1.21 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,615.5 | 1,305.3 | 1.24 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,889.3 | 11,817.4 | 1.09 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 12,250.0 | 10,796.3 | 1.13 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 6,111.4 | 4,922.9 | 1.24 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 84,831.8 | 16,177.4 | 5.24 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 85,767.0 | 16,333.6 | 5.25 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 84,921.7 | 16,189.5 | 5.25 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 85,627.9 | 16,634.2 | 5.15 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 85,648.5 | 16,474.5 | 5.20 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 85,883.1 | 16,211.3 | 5.30 |
| reconvergent | 1000000 | critical | 1% | full recompute | 85,715.9 | 16,190.9 | 5.29 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 86,295.4 | 16,132.0 | 5.35 |
| reconvergent | 1000000 | localized | 1% | full recompute | 86,975.5 | 16,194.7 | 5.37 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 50,460.0 | 9,553.1 | 5.28 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 50,142.9 | 9,478.9 | 5.29 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 50,813.7 | 9,433.2 | 5.39 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 50,018.2 | 9,427.4 | 5.31 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 50,147.7 | 9,476.7 | 5.29 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 50,550.3 | 9,446.0 | 5.35 |
| reconvergent | 1000000 | critical | 1% | full recompute | 50,205.3 | 9,540.9 | 5.26 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 50,652.7 | 9,432.7 | 5.37 |
| reconvergent | 1000000 | localized | 1% | full recompute | 50,003.0 | 9,523.9 | 5.25 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 43,849.9 | 7,715.3 | 5.68 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 43,821.0 | 7,656.8 | 5.72 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 43,908.2 | 7,744.1 | 5.67 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 43,487.5 | 7,615.8 | 5.71 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 43,854.9 | 7,734.6 | 5.67 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 43,984.1 | 7,575.3 | 5.81 |
| reconvergent | 1000000 | critical | 1% | full recompute | 43,910.7 | 7,445.8 | 5.90 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 43,754.7 | 7,740.2 | 5.65 |
| reconvergent | 1000000 | localized | 1% | full recompute | 43,913.7 | 7,583.6 | 5.79 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 158,825.9 | 32,165.6 | 4.94 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 158,145.7 | 32,097.2 | 4.93 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 158,693.7 | 32,611.2 | 4.87 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 159,562.2 | 32,170.4 | 4.96 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 161,909.7 | 32,119.2 | 5.04 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 160,812.1 | 32,376.9 | 4.97 |
| reconvergent | 1000000 | critical | 1% | full recompute | 158,040.8 | 32,015.8 | 4.94 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 161,973.1 | 32,202.2 | 5.03 |
| reconvergent | 1000000 | localized | 1% | full recompute | 162,289.4 | 32,063.5 | 5.06 |
| reconvergent | 1000000 | critical | 0.01% | level_buckets | 471,032.7 | 124,203.8 | 3.79 |
| reconvergent | 1000000 | distributed | 0.01% | level_buckets | 2,650.9 | 1,839.8 | 1.44 |
| reconvergent | 1000000 | localized | 0.01% | level_buckets | 4,003.3 | 2,026.3 | 1.98 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 667,314.5 | 164,063.5 | 4.07 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 124,028.1 | 40,252.4 | 3.08 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 34,991.2 | 14,242.6 | 2.46 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 753,561.1 | 195,244.7 | 3.86 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 592,111.4 | 170,720.4 | 3.47 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 299,533.2 | 91,732.1 | 3.27 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 287,124.5 | 103,617.8 | 2.77 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,654.7 | 1,829.8 | 1.45 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,342.4 | 1,864.9 | 1.79 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 364,138.0 | 133,062.9 | 2.74 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 87,688.8 | 36,942.8 | 2.37 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 26,169.1 | 12,600.4 | 2.08 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 411,713.2 | 159,127.1 | 2.59 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 356,644.3 | 141,406.6 | 2.52 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 195,871.1 | 79,830.4 | 2.45 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 168,888.0 | 72,957.0 | 2.31 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,730.5 | 1,905.3 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,407.4 | 1,873.0 | 1.82 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 209,079.5 | 89,377.9 | 2.34 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 56,594.9 | 27,196.4 | 2.08 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 18,143.7 | 9,663.8 | 1.88 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 242,472.7 | 110,497.7 | 2.19 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 215,933.1 | 103,842.4 | 2.08 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 120,886.5 | 58,011.1 | 2.08 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 126,840.1 | 65,764.4 | 1.93 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,758.0 | 1,829.8 | 1.51 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,354.1 | 1,899.6 | 1.77 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 155,965.3 | 81,488.8 | 1.91 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 44,985.0 | 24,553.1 | 1.83 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 16,043.7 | 9,169.1 | 1.75 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 183,990.7 | 102,516.0 | 1.79 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 164,067.6 | 95,449.7 | 1.72 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 93,726.4 | 53,836.1 | 1.74 |

## Experiment G — parallel incremental update

parallel_buckets on a spin-barrier pool. vs serial = level_buckets / parallel_buckets; vs best full = fastest full recompute (serial, or parallel at the same thread count) / parallel_buckets (> 1: updating incrementally is faster than recomputing everything).

| topology | nodes | repr | dist | ratio | evaluated | threads | level_buckets µs | parallel_buckets µs | best full µs | vs serial | vs best full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 106506 | 2 | 14,212.8 | 8,783.4 | 3,519.4 | 1.62 | 0.40 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 4 | 14,212.8 | 5,649.4 | 2,190.7 | 2.52 | 0.39 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 6 | 14,212.8 | 6,713.1 | 2,759.9 | 2.12 | 0.41 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 2 | 22,107.1 | 13,086.0 | 3,515.4 | 1.69 | 0.27 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 4 | 22,107.1 | 8,410.6 | 2,405.0 | 2.63 | 0.29 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 6 | 22,107.1 | 9,601.8 | 2,698.7 | 2.30 | 0.28 |
| layered | 100000 | csr | critical | 1% | 188588 | 2 | 25,217.0 | 16,180.0 | 3,602.3 | 1.56 | 0.22 |
| layered | 100000 | csr | critical | 1% | 188588 | 4 | 25,217.0 | 9,800.8 | 2,149.1 | 2.57 | 0.22 |
| layered | 100000 | csr | critical | 1% | 188588 | 6 | 25,217.0 | 12,038.6 | 2,888.2 | 2.09 | 0.24 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 2 | 100.3 | 94.44 | 3,847.5 | 1.06 | 40.74 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 4 | 100.3 | 95.15 | 2,258.2 | 1.05 | 23.73 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 6 | 100.3 | 115.6 | 2,769.0 | 0.87 | 23.95 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 2 | 2,862.0 | 2,488.3 | 3,545.9 | 1.15 | 1.43 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 4 | 2,862.0 | 2,466.5 | 2,144.1 | 1.16 | 0.87 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 6 | 2,862.0 | 2,413.0 | 2,752.6 | 1.19 | 1.14 |
| layered | 100000 | csr | distributed | 1% | 145196 | 2 | 19,389.4 | 12,565.7 | 3,537.7 | 1.54 | 0.28 |
| layered | 100000 | csr | distributed | 1% | 145196 | 4 | 19,389.4 | 8,515.9 | 2,148.3 | 2.28 | 0.25 |
| layered | 100000 | csr | distributed | 1% | 145196 | 6 | 19,389.4 | 9,435.3 | 2,716.5 | 2.05 | 0.29 |
| layered | 100000 | csr | localized | 0.01% | 668 | 2 | 109.8 | 108.3 | 3,642.8 | 1.01 | 33.64 |
| layered | 100000 | csr | localized | 0.01% | 668 | 4 | 109.8 | 110.3 | 2,216.9 | 0.99 | 20.09 |
| layered | 100000 | csr | localized | 0.01% | 668 | 6 | 109.8 | 111.6 | 2,874.4 | 0.98 | 25.76 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 2 | 899.0 | 821.6 | 3,566.3 | 1.09 | 4.34 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 4 | 899.0 | 843.3 | 2,315.5 | 1.07 | 2.75 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 6 | 899.0 | 978.6 | 2,750.2 | 0.92 | 2.81 |
| layered | 100000 | csr | localized | 1% | 76011 | 2 | 11,656.1 | 7,082.1 | 3,641.2 | 1.65 | 0.51 |
| layered | 100000 | csr | localized | 1% | 76011 | 4 | 11,656.1 | 4,590.4 | 2,188.1 | 2.54 | 0.48 |
| layered | 100000 | csr | localized | 1% | 76011 | 6 | 11,656.1 | 5,556.1 | 2,929.0 | 2.10 | 0.53 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 2 | 6,469.5 | 6,494.8 | 1,764.6 | 1.00 | 0.27 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 4 | 6,469.5 | 5,614.8 | 1,374.6 | 1.15 | 0.24 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 6 | 6,469.5 | 5,660.6 | 1,356.7 | 1.14 | 0.24 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 2 | 9,990.5 | 9,806.6 | 1,759.4 | 1.02 | 0.18 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 4 | 9,990.5 | 8,297.1 | 1,376.8 | 1.20 | 0.17 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 6 | 9,990.5 | 8,557.2 | 1,410.2 | 1.17 | 0.16 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 2 | 11,906.4 | 12,036.7 | 1,761.2 | 0.99 | 0.15 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 4 | 11,906.4 | 9,933.7 | 1,387.2 | 1.20 | 0.14 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 6 | 11,906.4 | 10,524.6 | 1,413.0 | 1.13 | 0.13 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 2 | 114.5 | 107.9 | 1,772.4 | 1.06 | 16.43 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 4 | 114.5 | 104.4 | 1,379.9 | 1.10 | 13.22 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 6 | 114.5 | 129.8 | 1,468.2 | 0.88 | 11.32 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 2 | 1,868.8 | 1,886.5 | 1,761.9 | 0.99 | 0.93 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 4 | 1,868.8 | 1,844.9 | 1,377.8 | 1.01 | 0.75 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 6 | 1,868.8 | 2,188.1 | 1,347.3 | 0.85 | 0.62 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 2 | 9,836.5 | 9,326.7 | 1,745.0 | 1.05 | 0.19 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 4 | 9,836.5 | 7,766.9 | 1,384.8 | 1.27 | 0.18 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 6 | 9,836.5 | 8,333.1 | 1,382.6 | 1.18 | 0.17 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 2 | 92.61 | 102.1 | 1,771.4 | 0.91 | 17.35 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 4 | 92.61 | 101.4 | 1,382.0 | 0.91 | 13.63 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 6 | 92.61 | 96.61 | 1,474.9 | 0.96 | 15.27 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 2 | 569.9 | 562.7 | 1,772.5 | 1.01 | 3.15 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 4 | 569.9 | 536.6 | 1,368.1 | 1.06 | 2.55 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 6 | 569.9 | 621.7 | 1,409.3 | 0.92 | 2.27 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 2 | 5,104.6 | 5,145.0 | 1,769.8 | 0.99 | 0.34 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 4 | 5,104.6 | 4,260.5 | 1,367.8 | 1.20 | 0.32 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 6 | 5,104.6 | 4,124.5 | 1,477.9 | 1.24 | 0.36 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 2 | 523,561.9 | 225,444.6 | 84,230.1 | 2.32 | 0.37 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 4 | 523,561.9 | 127,039.0 | 49,893.5 | 4.12 | 0.39 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 6 | 523,561.9 | 94,963.0 | 44,176.3 | 5.51 | 0.47 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 2 | 683,732.4 | 279,430.1 | 85,216.7 | 2.45 | 0.30 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 4 | 683,732.4 | 158,495.3 | 49,678.6 | 4.31 | 0.31 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 6 | 683,732.4 | 119,613.2 | 44,250.2 | 5.72 | 0.37 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 2 | 768,891.9 | 318,964.5 | 84,704.2 | 2.41 | 0.27 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 4 | 768,891.9 | 185,688.8 | 49,796.7 | 4.14 | 0.27 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 6 | 768,891.9 | 145,974.9 | 44,444.5 | 5.27 | 0.30 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 2 | 7,718.3 | 6,226.1 | 85,060.9 | 1.24 | 13.66 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 4 | 7,718.3 | 6,104.6 | 50,005.5 | 1.26 | 8.19 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 6 | 7,718.3 | 6,156.4 | 44,477.6 | 1.25 | 7.22 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 2 | 74,220.1 | 35,042.4 | 84,439.6 | 2.12 | 2.41 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 4 | 74,220.1 | 22,007.2 | 50,316.4 | 3.37 | 2.29 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 6 | 74,220.1 | 19,649.0 | 44,460.3 | 3.78 | 2.26 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 2 | 602,419.5 | 275,593.1 | 85,292.7 | 2.19 | 0.31 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 4 | 602,419.5 | 163,229.7 | 50,912.2 | 3.69 | 0.31 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 6 | 602,419.5 | 124,523.0 | 44,162.4 | 4.84 | 0.35 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 2 | 3,071.4 | 2,293.9 | 86,972.9 | 1.34 | 37.92 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 4 | 3,071.4 | 2,316.2 | 50,503.9 | 1.33 | 21.80 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 6 | 3,071.4 | 2,465.2 | 44,326.9 | 1.25 | 17.98 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 2 | 43,484.5 | 21,224.1 | 85,877.4 | 2.05 | 4.05 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 4 | 43,484.5 | 14,055.6 | 50,335.6 | 3.09 | 3.58 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 6 | 43,484.5 | 12,013.9 | 44,581.0 | 3.62 | 3.71 |
| layered | 1000000 | csr | localized | 1% | 936536 | 2 | 350,373.4 | 164,530.8 | 84,726.1 | 2.13 | 0.51 |
| layered | 1000000 | csr | localized | 1% | 936536 | 4 | 350,373.4 | 99,729.2 | 50,500.2 | 3.51 | 0.51 |
| layered | 1000000 | csr | localized | 1% | 936536 | 6 | 350,373.4 | 77,464.1 | 44,064.3 | 4.52 | 0.57 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 2 | 125,878.6 | 83,847.4 | 14,902.6 | 1.50 | 0.18 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 4 | 125,878.6 | 49,135.2 | 8,958.9 | 2.56 | 0.18 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 6 | 125,878.6 | 42,610.2 | 7,403.9 | 2.95 | 0.17 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 2 | 150,950.6 | 102,402.7 | 14,770.0 | 1.47 | 0.14 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 4 | 150,950.6 | 61,511.2 | 8,934.6 | 2.45 | 0.15 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 6 | 150,950.6 | 55,342.1 | 7,134.3 | 2.73 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 2 | 179,511.4 | 125,511.0 | 14,951.8 | 1.43 | 0.12 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 4 | 179,511.4 | 82,256.9 | 8,973.7 | 2.18 | 0.11 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 6 | 179,511.4 | 74,405.9 | 7,213.5 | 2.41 | 0.10 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 2 | 4,030.9 | 3,671.0 | 14,763.5 | 1.10 | 4.02 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 4 | 4,030.9 | 3,608.8 | 8,952.7 | 1.12 | 2.48 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 6 | 4,030.9 | 3,603.3 | 7,225.1 | 1.12 | 2.01 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 2 | 29,205.3 | 20,220.2 | 14,840.8 | 1.44 | 0.73 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 4 | 29,205.3 | 13,427.3 | 8,958.3 | 2.18 | 0.67 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 6 | 29,205.3 | 11,884.1 | 7,112.8 | 2.46 | 0.60 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 2 | 164,805.9 | 113,426.7 | 14,714.4 | 1.45 | 0.13 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 4 | 164,805.9 | 74,056.0 | 8,949.7 | 2.23 | 0.12 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 6 | 164,805.9 | 70,365.7 | 7,249.8 | 2.34 | 0.10 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 2 | 1,555.7 | 1,280.2 | 14,793.9 | 1.22 | 11.56 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 4 | 1,555.7 | 1,275.3 | 8,963.9 | 1.22 | 7.03 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 6 | 1,555.7 | 1,273.7 | 7,181.5 | 1.22 | 5.64 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 2 | 15,268.1 | 10,753.4 | 14,834.9 | 1.42 | 1.38 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 4 | 15,268.1 | 7,324.5 | 8,882.0 | 2.08 | 1.21 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 6 | 15,268.1 | 6,345.2 | 7,259.1 | 2.41 | 1.14 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 2 | 96,427.1 | 66,901.4 | 14,775.2 | 1.44 | 0.22 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 4 | 96,427.1 | 44,017.4 | 8,913.0 | 2.19 | 0.20 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 6 | 96,427.1 | 38,974.7 | 7,178.1 | 2.47 | 0.18 |
| random | 100000 | csr | critical | 0.01% | 102974 | 2 | 12,822.1 | 10,981.5 | 3,855.6 | 1.17 | 0.35 |
| random | 100000 | csr | critical | 0.01% | 102974 | 4 | 12,822.1 | 7,802.4 | 2,425.8 | 1.64 | 0.31 |
| random | 100000 | csr | critical | 0.01% | 102974 | 6 | 12,822.1 | 6,972.9 | 2,002.0 | 1.84 | 0.29 |
| random | 100000 | csr | critical | 0.1% | 109518 | 2 | 14,212.4 | 12,028.7 | 3,909.1 | 1.18 | 0.32 |
| random | 100000 | csr | critical | 0.1% | 109518 | 4 | 14,212.4 | 8,727.0 | 2,386.0 | 1.63 | 0.27 |
| random | 100000 | csr | critical | 0.1% | 109518 | 6 | 14,212.4 | 7,774.4 | 1,995.5 | 1.83 | 0.26 |
| random | 100000 | csr | critical | 1% | 131247 | 2 | 17,663.3 | 14,701.7 | 3,829.9 | 1.20 | 0.26 |
| random | 100000 | csr | critical | 1% | 131247 | 4 | 17,663.3 | 10,805.2 | 2,375.9 | 1.63 | 0.22 |
| random | 100000 | csr | critical | 1% | 131247 | 6 | 17,663.3 | 9,678.3 | 1,992.5 | 1.83 | 0.21 |
| random | 100000 | csr | distributed | 0.01% | 182 | 2 | 46.65 | 50.47 | 3,818.8 | 0.92 | 75.66 |
| random | 100000 | csr | distributed | 0.01% | 182 | 4 | 46.65 | 49.59 | 2,457.0 | 0.94 | 49.54 |
| random | 100000 | csr | distributed | 0.01% | 182 | 6 | 46.65 | 46.08 | 2,053.3 | 1.01 | 44.56 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 2 | 913.4 | 926.6 | 3,927.5 | 0.99 | 4.24 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 4 | 913.4 | 910.1 | 2,395.3 | 1.00 | 2.63 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 6 | 913.4 | 938.7 | 2,344.4 | 0.97 | 2.50 |
| random | 100000 | csr | distributed | 1% | 77330 | 2 | 10,315.8 | 8,931.6 | 3,889.2 | 1.15 | 0.44 |
| random | 100000 | csr | distributed | 1% | 77330 | 4 | 10,315.8 | 7,265.3 | 2,401.3 | 1.42 | 0.33 |
| random | 100000 | csr | distributed | 1% | 77330 | 6 | 10,315.8 | 6,738.9 | 2,003.3 | 1.53 | 0.30 |
| random | 100000 | csr | localized | 0.01% | 2133 | 2 | 279.5 | 300.0 | 3,913.9 | 0.93 | 13.05 |
| random | 100000 | csr | localized | 0.01% | 2133 | 4 | 279.5 | 280.7 | 2,412.7 | 1.00 | 8.59 |
| random | 100000 | csr | localized | 0.01% | 2133 | 6 | 279.5 | 323.1 | 2,047.7 | 0.86 | 6.34 |
| random | 100000 | csr | localized | 0.1% | 4293 | 2 | 677.2 | 687.7 | 3,814.5 | 0.98 | 5.55 |
| random | 100000 | csr | localized | 0.1% | 4293 | 4 | 677.2 | 678.6 | 2,436.8 | 1.00 | 3.59 |
| random | 100000 | csr | localized | 0.1% | 4293 | 6 | 677.2 | 675.8 | 2,025.9 | 1.00 | 3.00 |
| random | 100000 | csr | localized | 1% | 52087 | 2 | 6,425.3 | 6,061.9 | 3,780.6 | 1.06 | 0.62 |
| random | 100000 | csr | localized | 1% | 52087 | 4 | 6,425.3 | 5,048.4 | 2,446.6 | 1.27 | 0.48 |
| random | 100000 | csr | localized | 1% | 52087 | 6 | 6,425.3 | 5,525.0 | 2,020.3 | 1.16 | 0.37 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 2 | 9,419.7 | 8,275.4 | 2,074.9 | 1.14 | 0.25 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 4 | 9,419.7 | 6,495.4 | 1,248.8 | 1.45 | 0.19 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 6 | 9,419.7 | 5,965.0 | 986.4 | 1.58 | 0.17 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 2 | 10,178.0 | 9,005.9 | 2,079.6 | 1.13 | 0.23 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 4 | 10,178.0 | 7,166.9 | 1,238.4 | 1.42 | 0.17 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 6 | 10,178.0 | 6,629.9 | 982.0 | 1.54 | 0.15 |
| random | 100000 | csr_level | critical | 1% | 131247 | 2 | 12,812.9 | 11,576.4 | 2,098.5 | 1.11 | 0.18 |
| random | 100000 | csr_level | critical | 1% | 131247 | 4 | 12,812.9 | 8,733.1 | 1,240.4 | 1.47 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 6 | 12,812.9 | 8,342.6 | 984.4 | 1.54 | 0.12 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 2 | 50.27 | 52.86 | 2,110.8 | 0.95 | 39.93 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 4 | 50.27 | 49.86 | 1,249.7 | 1.01 | 25.06 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 6 | 50.27 | 49.68 | 991.2 | 1.01 | 19.95 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 2 | 914.0 | 902.8 | 2,089.4 | 1.01 | 2.31 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 4 | 914.0 | 903.1 | 1,246.9 | 1.01 | 1.38 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 6 | 914.0 | 905.5 | 996.8 | 1.01 | 1.10 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 2 | 8,056.1 | 7,147.2 | 2,066.3 | 1.13 | 0.29 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 4 | 8,056.1 | 5,963.7 | 1,259.1 | 1.35 | 0.21 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 6 | 8,056.1 | 5,658.5 | 984.3 | 1.42 | 0.17 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 2 | 247.8 | 240.6 | 2,092.6 | 1.03 | 8.70 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 4 | 247.8 | 242.5 | 1,252.7 | 1.02 | 5.17 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 6 | 247.8 | 241.6 | 986.6 | 1.03 | 4.08 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 2 | 587.0 | 595.8 | 2,081.4 | 0.99 | 3.49 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 4 | 587.0 | 592.7 | 1,244.0 | 0.99 | 2.10 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 6 | 587.0 | 599.2 | 1,003.9 | 0.98 | 1.68 |
| random | 100000 | csr_level | localized | 1% | 52087 | 2 | 5,069.2 | 4,809.2 | 2,081.6 | 1.05 | 0.43 |
| random | 100000 | csr_level | localized | 1% | 52087 | 4 | 5,069.2 | 4,268.2 | 1,238.7 | 1.19 | 0.29 |
| random | 100000 | csr_level | localized | 1% | 52087 | 6 | 5,069.2 | 4,071.4 | 987.4 | 1.25 | 0.24 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 2 | 353,157.6 | 230,802.9 | 94,350.4 | 1.53 | 0.41 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 4 | 353,157.6 | 139,547.2 | 55,967.7 | 2.53 | 0.40 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 6 | 353,157.6 | 112,179.4 | 48,170.3 | 3.15 | 0.43 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 2 | 390,416.4 | 254,450.0 | 93,371.9 | 1.53 | 0.37 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 4 | 390,416.4 | 153,297.5 | 55,917.3 | 2.55 | 0.36 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 6 | 390,416.4 | 122,520.6 | 48,126.9 | 3.19 | 0.39 |
| random | 1000000 | csr | critical | 1% | 1338564 | 2 | 488,833.4 | 322,031.2 | 93,169.0 | 1.52 | 0.29 |
| random | 1000000 | csr | critical | 1% | 1338564 | 4 | 488,833.4 | 199,240.2 | 55,555.7 | 2.45 | 0.28 |
| random | 1000000 | csr | critical | 1% | 1338564 | 6 | 488,833.4 | 159,039.2 | 48,129.4 | 3.07 | 0.30 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 2 | 2,162.7 | 2,163.7 | 92,807.9 | 1.00 | 42.89 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 4 | 2,162.7 | 2,147.1 | 55,490.6 | 1.01 | 25.84 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 6 | 2,162.7 | 2,160.7 | 48,114.7 | 1.00 | 22.27 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 2 | 55,639.3 | 43,655.1 | 94,356.6 | 1.27 | 2.16 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 4 | 55,639.3 | 33,753.7 | 56,097.3 | 1.65 | 1.66 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 6 | 55,639.3 | 29,158.0 | 48,174.5 | 1.91 | 1.65 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 2 | 361,347.8 | 244,702.2 | 94,010.6 | 1.48 | 0.38 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 4 | 361,347.8 | 151,717.3 | 56,009.5 | 2.38 | 0.37 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 6 | 361,347.8 | 121,926.0 | 48,088.9 | 2.96 | 0.39 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 2 | 1,258.2 | 1,266.4 | 93,932.4 | 0.99 | 74.18 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 4 | 1,258.2 | 1,265.4 | 55,908.8 | 0.99 | 44.18 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 6 | 1,258.2 | 1,259.7 | 48,163.8 | 1.00 | 38.24 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 2 | 20,391.0 | 16,579.1 | 94,878.6 | 1.23 | 5.72 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 4 | 20,391.0 | 14,714.3 | 55,732.2 | 1.39 | 3.79 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 6 | 20,391.0 | 13,977.0 | 48,312.2 | 1.46 | 3.46 |
| random | 1000000 | csr | localized | 1% | 1049201 | 2 | 374,539.0 | 248,234.1 | 94,411.3 | 1.51 | 0.38 |
| random | 1000000 | csr | localized | 1% | 1049201 | 4 | 374,539.0 | 155,217.0 | 55,484.6 | 2.41 | 0.36 |
| random | 1000000 | csr | localized | 1% | 1049201 | 6 | 374,539.0 | 126,566.6 | 48,068.0 | 2.96 | 0.38 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 2 | 132,145.0 | 107,964.8 | 22,430.6 | 1.22 | 0.21 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 4 | 132,145.0 | 71,649.2 | 12,531.8 | 1.84 | 0.17 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 6 | 132,145.0 | 62,307.0 | 9,485.2 | 2.12 | 0.15 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 2 | 149,962.7 | 120,567.2 | 22,228.9 | 1.24 | 0.18 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 4 | 149,962.7 | 80,947.1 | 12,428.2 | 1.85 | 0.15 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 6 | 149,962.7 | 69,555.9 | 9,344.9 | 2.16 | 0.13 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 2 | 198,529.6 | 160,393.8 | 22,342.8 | 1.24 | 0.14 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 4 | 198,529.6 | 109,375.9 | 12,404.9 | 1.82 | 0.11 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 6 | 198,529.6 | 95,841.6 | 9,451.5 | 2.07 | 0.10 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 2 | 1,670.2 | 1,718.5 | 22,191.9 | 0.97 | 12.91 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 4 | 1,670.2 | 1,642.3 | 12,528.4 | 1.02 | 7.63 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 6 | 1,670.2 | 1,642.9 | 9,247.9 | 1.02 | 5.63 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 2 | 28,478.6 | 23,310.8 | 22,343.9 | 1.22 | 0.96 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 4 | 28,478.6 | 18,752.1 | 12,469.4 | 1.52 | 0.66 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 6 | 28,478.6 | 17,235.2 | 9,485.8 | 1.65 | 0.55 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 2 | 160,647.4 | 132,113.2 | 22,331.3 | 1.22 | 0.17 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 4 | 160,647.4 | 91,300.0 | 12,511.1 | 1.76 | 0.14 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 6 | 160,647.4 | 79,446.6 | 9,419.9 | 2.02 | 0.12 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 2 | 972.8 | 976.7 | 22,110.8 | 1.00 | 22.64 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 4 | 972.8 | 981.3 | 12,410.8 | 0.99 | 12.65 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 6 | 972.8 | 970.9 | 9,547.7 | 1.00 | 9.83 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 2 | 12,037.9 | 10,123.3 | 22,352.6 | 1.19 | 2.21 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 4 | 12,037.9 | 9,209.6 | 12,520.4 | 1.31 | 1.36 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 6 | 12,037.9 | 8,664.4 | 9,319.3 | 1.39 | 1.08 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 2 | 149,167.8 | 121,657.7 | 22,157.5 | 1.23 | 0.18 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 4 | 149,167.8 | 86,382.4 | 12,497.4 | 1.73 | 0.14 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 6 | 149,167.8 | 77,464.2 | 9,246.2 | 1.93 | 0.12 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 2 | 17,815.5 | 14,591.1 | 3,455.0 | 1.22 | 0.24 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 4 | 17,815.5 | 9,773.3 | 2,061.7 | 1.82 | 0.21 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 6 | 17,815.5 | 9,772.3 | 2,098.6 | 1.82 | 0.21 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 2 | 21,366.6 | 17,552.8 | 3,509.1 | 1.22 | 0.20 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 4 | 21,366.6 | 11,520.9 | 2,061.6 | 1.85 | 0.18 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 6 | 21,366.6 | 12,002.5 | 2,132.4 | 1.78 | 0.18 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 2 | 23,893.8 | 19,430.4 | 3,533.8 | 1.23 | 0.18 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 4 | 23,893.8 | 12,671.3 | 2,050.7 | 1.89 | 0.16 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 6 | 23,893.8 | 12,889.3 | 2,058.8 | 1.85 | 0.16 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 2 | 161.5 | 156.1 | 3,558.5 | 1.03 | 22.79 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 4 | 161.5 | 161.7 | 2,081.5 | 1.00 | 12.87 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 6 | 161.5 | 164.1 | 2,136.9 | 0.98 | 13.02 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 2 | 1,437.6 | 1,445.5 | 3,533.2 | 0.99 | 2.44 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 4 | 1,437.6 | 1,466.8 | 2,356.9 | 0.98 | 1.61 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 6 | 1,437.6 | 1,474.6 | 2,237.3 | 0.97 | 1.52 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 2 | 20,870.1 | 17,247.7 | 3,597.8 | 1.21 | 0.21 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 4 | 20,870.1 | 12,298.0 | 2,099.9 | 1.70 | 0.17 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 6 | 20,870.1 | 12,250.0 | 2,079.7 | 1.70 | 0.17 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 2 | 116.1 | 125.2 | 3,707.9 | 0.93 | 29.61 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 4 | 116.1 | 113.9 | 2,131.2 | 1.02 | 18.71 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 6 | 116.1 | 114.9 | 2,090.7 | 1.01 | 18.19 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 2 | 1,550.2 | 1,685.7 | 3,675.0 | 0.92 | 2.18 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 4 | 1,550.2 | 1,707.1 | 2,082.4 | 0.91 | 1.22 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 6 | 1,550.2 | 1,615.5 | 2,106.3 | 0.96 | 1.30 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 2 | 9,759.2 | 8,309.2 | 3,555.2 | 1.17 | 0.43 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 4 | 9,759.2 | 6,238.1 | 2,073.2 | 1.56 | 0.33 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 6 | 9,759.2 | 6,111.4 | 2,110.5 | 1.60 | 0.35 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 2 | 9,174.4 | 10,274.4 | 1,590.0 | 0.89 | 0.15 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 4 | 9,174.4 | 8,385.6 | 1,000.4 | 1.09 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 6 | 9,174.4 | 8,597.1 | 1,012.5 | 1.07 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 2 | 11,191.7 | 12,705.0 | 1,567.7 | 0.88 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 4 | 11,191.7 | 10,370.5 | 1,000.4 | 1.08 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 6 | 11,191.7 | 10,389.4 | 1,015.3 | 1.08 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 2 | 12,759.3 | 14,652.1 | 1,589.7 | 0.87 | 0.11 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 4 | 12,759.3 | 11,686.2 | 996.1 | 1.09 | 0.09 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 6 | 12,759.3 | 11,817.4 | 1,010.7 | 1.08 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 2 | 150.7 | 154.2 | 1,572.9 | 0.98 | 10.20 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 4 | 150.7 | 154.5 | 1,007.2 | 0.98 | 6.52 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 6 | 150.7 | 155.0 | 1,008.9 | 0.97 | 6.51 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 2 | 1,194.2 | 1,213.1 | 1,579.8 | 0.98 | 1.30 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 4 | 1,194.2 | 1,207.7 | 999.5 | 0.99 | 0.83 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 6 | 1,194.2 | 1,216.9 | 1,004.6 | 0.98 | 0.83 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 2 | 11,494.0 | 12,943.7 | 1,573.3 | 0.89 | 0.12 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 4 | 11,494.0 | 10,657.9 | 1,007.7 | 1.08 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 6 | 11,494.0 | 10,796.3 | 1,011.8 | 1.06 | 0.09 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 2 | 105.2 | 107.2 | 1,588.3 | 0.98 | 14.82 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 4 | 105.2 | 106.2 | 1,013.9 | 0.99 | 9.55 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 6 | 105.2 | 107.7 | 1,013.9 | 0.98 | 9.41 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 2 | 967.0 | 1,081.2 | 1,592.2 | 0.89 | 1.47 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 4 | 967.0 | 1,103.7 | 1,017.7 | 0.88 | 0.92 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 6 | 967.0 | 1,305.3 | 1,021.0 | 0.74 | 0.78 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 2 | 5,544.2 | 6,139.1 | 1,568.6 | 0.90 | 0.26 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 4 | 5,544.2 | 5,066.3 | 1,001.3 | 1.09 | 0.20 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 6 | 5,544.2 | 4,922.9 | 1,011.9 | 1.13 | 0.21 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 2 | 471,032.7 | 287,124.5 | 84,831.8 | 1.64 | 0.30 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 4 | 471,032.7 | 168,888.0 | 50,460.0 | 2.79 | 0.30 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 6 | 471,032.7 | 126,840.1 | 43,849.9 | 3.71 | 0.35 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 2 | 667,314.5 | 364,138.0 | 85,627.9 | 1.83 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 4 | 667,314.5 | 209,079.5 | 50,018.2 | 3.19 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 6 | 667,314.5 | 155,965.3 | 43,487.5 | 4.28 | 0.28 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 2 | 753,561.1 | 411,713.2 | 85,715.9 | 1.83 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 4 | 753,561.1 | 242,472.7 | 50,205.3 | 3.11 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 6 | 753,561.1 | 183,990.7 | 43,910.7 | 4.10 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 2 | 2,650.9 | 2,654.7 | 85,767.0 | 1.00 | 32.31 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 4 | 2,650.9 | 2,730.5 | 50,142.9 | 0.97 | 18.36 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 6 | 2,650.9 | 2,758.0 | 43,821.0 | 0.96 | 15.89 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 2 | 124,028.1 | 87,688.8 | 85,648.5 | 1.41 | 0.98 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 4 | 124,028.1 | 56,594.9 | 50,147.7 | 2.19 | 0.89 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 6 | 124,028.1 | 44,985.0 | 43,854.9 | 2.76 | 0.97 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 2 | 592,111.4 | 356,644.3 | 86,295.4 | 1.66 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 4 | 592,111.4 | 215,933.1 | 50,652.7 | 2.74 | 0.23 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 6 | 592,111.4 | 164,067.6 | 43,754.7 | 3.61 | 0.27 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 2 | 4,003.3 | 3,342.4 | 84,921.7 | 1.20 | 25.41 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 4 | 4,003.3 | 3,407.4 | 50,813.7 | 1.17 | 14.91 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 6 | 4,003.3 | 3,354.1 | 43,908.2 | 1.19 | 13.09 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 2 | 34,991.2 | 26,169.1 | 85,883.1 | 1.34 | 3.28 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 4 | 34,991.2 | 18,143.7 | 50,550.3 | 1.93 | 2.79 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 6 | 34,991.2 | 16,043.7 | 43,984.1 | 2.18 | 2.74 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 2 | 299,533.2 | 195,871.1 | 86,975.5 | 1.53 | 0.44 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 4 | 299,533.2 | 120,886.5 | 50,003.0 | 2.48 | 0.41 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 6 | 299,533.2 | 93,726.4 | 43,913.7 | 3.20 | 0.47 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 2 | 124,203.8 | 103,617.8 | 16,177.4 | 1.20 | 0.16 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 4 | 124,203.8 | 72,957.0 | 9,553.1 | 1.70 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 6 | 124,203.8 | 65,764.4 | 7,715.3 | 1.89 | 0.12 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 2 | 164,063.5 | 133,062.9 | 16,634.2 | 1.23 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 4 | 164,063.5 | 89,377.9 | 9,427.4 | 1.84 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 6 | 164,063.5 | 81,488.8 | 7,615.8 | 2.01 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 2 | 195,244.7 | 159,127.1 | 16,190.9 | 1.23 | 0.10 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 4 | 195,244.7 | 110,497.7 | 9,540.9 | 1.77 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 6 | 195,244.7 | 102,516.0 | 7,445.8 | 1.90 | 0.07 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 2 | 1,839.8 | 1,829.8 | 16,333.6 | 1.01 | 8.93 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 4 | 1,839.8 | 1,905.3 | 9,478.9 | 0.97 | 4.98 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 6 | 1,839.8 | 1,829.8 | 7,656.8 | 1.01 | 4.18 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 2 | 40,252.4 | 36,942.8 | 16,474.5 | 1.09 | 0.45 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 4 | 40,252.4 | 27,196.4 | 9,476.7 | 1.48 | 0.35 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 6 | 40,252.4 | 24,553.1 | 7,734.6 | 1.64 | 0.32 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 2 | 170,720.4 | 141,406.6 | 16,132.0 | 1.21 | 0.11 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 4 | 170,720.4 | 103,842.4 | 9,432.7 | 1.64 | 0.09 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 6 | 170,720.4 | 95,449.7 | 7,740.2 | 1.79 | 0.08 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 2 | 2,026.3 | 1,864.9 | 16,189.5 | 1.09 | 8.68 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 4 | 2,026.3 | 1,873.0 | 9,433.2 | 1.08 | 5.04 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 6 | 2,026.3 | 1,899.6 | 7,744.1 | 1.07 | 4.08 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 2 | 14,242.6 | 12,600.4 | 16,211.3 | 1.13 | 1.29 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 4 | 14,242.6 | 9,663.8 | 9,446.0 | 1.47 | 0.98 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 6 | 14,242.6 | 9,169.1 | 7,575.3 | 1.55 | 0.83 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 2 | 91,732.1 | 79,830.4 | 16,194.7 | 1.15 | 0.20 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 4 | 91,732.1 | 58,011.1 | 9,523.9 | 1.58 | 0.16 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 6 | 91,732.1 | 53,836.1 | 7,583.6 | 1.70 | 0.14 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 68.7 |
| layered | 1000000 | 640.6 |
| random | 100000 | 69.8 |
| random | 1000000 | 655.2 |
| reconvergent | 100000 | 68.0 |
| reconvergent | 1000000 | 641.5 |

64 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/incremental/level_buckets/t1; layered/100000/csr/full_recompute/pull/t1; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/level_buckets/t1; layered/100000/csr/full_recompute/level_parallel_spin_merged/t2; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_buckets/t6

