# Timing Graph Lab — results summary

- rows: 38916; commits: f33479eec9b1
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
| layered | 100000 | critical | 0.01% | 40 | level_buckets | 99867 | 106506 | 86846 | 12,416.6 | 5,920.6 | 0.48 |
| layered | 100000 | distributed | 0.01% | 40 | level_buckets | 99810 | 556 | 119 | 92.27 | 6,009.6 | 65.13 |
| layered | 100000 | localized | 0.01% | 40 | level_buckets | 93055 | 668 | 163 | 98.16 | 6,023.7 | 61.37 |
| layered | 100000 | critical | 0.1% | 396 | level_buckets | 99906 | 168444 | 98623 | 19,432.7 | 5,975.0 | 0.31 |
| layered | 100000 | distributed | 0.1% | 396 | level_buckets | 99896 | 24583 | 6915 | 2,479.6 | 5,954.3 | 2.40 |
| layered | 100000 | localized | 0.1% | 396 | level_buckets | 96225 | 6817 | 1949 | 808.9 | 6,033.5 | 7.46 |
| layered | 100000 | critical | 1% | 3960 | level_buckets | 99930 | 188588 | 99859 | 22,429.2 | 6,068.4 | 0.27 |
| layered | 100000 | distributed | 1% | 3960 | level_buckets | 99937 | 145196 | 69102 | 16,751.4 | 5,908.9 | 0.35 |
| layered | 100000 | localized | 1% | 3960 | level_buckets | 99142 | 76011 | 42759 | 9,702.6 | 5,940.3 | 0.61 |
| layered | 1000000 | critical | 0.01% | 396 | level_buckets | 998767 | 1378044 | 875470 | 498,082.0 | 152,696.7 | 0.31 |
| layered | 1000000 | distributed | 0.01% | 396 | level_buckets | 998741 | 22904 | 5756 | 7,203.8 | 152,118.2 | 21.12 |
| layered | 1000000 | localized | 0.01% | 396 | level_buckets | 939436 | 9118 | 2377 | 2,974.7 | 152,657.9 | 51.32 |
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 640,693.5 | 152,026.1 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 72,114.1 | 152,039.6 | 2.11 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 41,387.2 | 153,877.6 | 3.72 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 724,288.8 | 152,583.1 | 0.21 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 575,771.7 | 152,345.3 | 0.26 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 340,948.9 | 154,496.1 | 0.45 |
| random | 100000 | critical | 0.01% | 40 | level_buckets | 98229 | 102974 | 98065 | 12,444.7 | 6,527.5 | 0.52 |
| random | 100000 | distributed | 0.01% | 40 | level_buckets | 89358 | 182 | 26 | 46.37 | 6,593.0 | 142.19 |
| random | 100000 | localized | 0.01% | 40 | level_buckets | 71628 | 2133 | 393 | 273.6 | 6,613.2 | 24.17 |
| random | 100000 | critical | 0.1% | 400 | level_buckets | 98441 | 109518 | 98162 | 13,699.7 | 6,619.5 | 0.48 |
| random | 100000 | distributed | 0.1% | 400 | level_buckets | 97639 | 6419 | 1810 | 907.5 | 6,590.1 | 7.26 |
| random | 100000 | localized | 0.1% | 400 | level_buckets | 60052 | 4293 | 1485 | 656.5 | 6,614.1 | 10.08 |
| random | 100000 | critical | 1% | 4000 | level_buckets | 98815 | 131247 | 98586 | 16,947.8 | 6,609.4 | 0.39 |
| random | 100000 | distributed | 1% | 4000 | level_buckets | 98711 | 77330 | 33803 | 10,084.7 | 6,639.3 | 0.66 |
| random | 100000 | localized | 1% | 4000 | level_buckets | 98485 | 52087 | 14608 | 6,105.0 | 6,553.3 | 1.07 |
| random | 1000000 | critical | 0.01% | 400 | level_buckets | 982207 | 1022760 | 980594 | 352,722.7 | 171,717.2 | 0.49 |
| random | 1000000 | distributed | 0.01% | 400 | level_buckets | 980410 | 5699 | 1366 | 2,144.3 | 167,872.3 | 78.29 |
| random | 1000000 | localized | 0.01% | 400 | level_buckets | 840122 | 2694 | 623 | 1,251.6 | 169,471.1 | 135.41 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 393,044.7 | 169,734.8 | 0.43 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 54,447.1 | 167,476.4 | 3.08 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,211.3 | 167,476.3 | 8.29 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 477,837.8 | 168,301.3 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 363,181.0 | 171,767.7 | 0.47 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 365,567.5 | 167,934.5 | 0.46 |
| reconvergent | 100000 | critical | 0.01% | 40 | level_buckets | 99605 | 136503 | 81745 | 16,608.1 | 6,075.2 | 0.37 |
| reconvergent | 100000 | distributed | 0.01% | 40 | level_buckets | 99815 | 1107 | 272 | 165.7 | 6,194.2 | 37.39 |
| reconvergent | 100000 | localized | 0.01% | 40 | level_buckets | 91992 | 826 | 203 | 118.1 | 6,154.6 | 52.13 |
| reconvergent | 100000 | critical | 0.1% | 396 | level_buckets | 99920 | 168334 | 98993 | 20,189.2 | 6,003.4 | 0.30 |
| reconvergent | 100000 | distributed | 0.1% | 396 | level_buckets | 99897 | 12792 | 3355 | 1,460.1 | 6,115.4 | 4.19 |
| reconvergent | 100000 | localized | 0.1% | 396 | level_buckets | 98016 | 13527 | 3801 | 1,593.4 | 6,217.7 | 3.90 |
| reconvergent | 100000 | critical | 1% | 3960 | level_buckets | 99975 | 188266 | 99884 | 22,547.1 | 6,026.6 | 0.27 |
| reconvergent | 100000 | distributed | 1% | 3960 | level_buckets | 99962 | 161035 | 94246 | 20,206.8 | 6,105.6 | 0.30 |
| reconvergent | 100000 | localized | 1% | 3960 | level_buckets | 98273 | 69800 | 34622 | 9,213.7 | 6,112.7 | 0.66 |
| reconvergent | 1000000 | critical | 0.01% | 396 | level_buckets | 998647 | 1237510 | 653332 | 446,568.9 | 154,084.2 | 0.35 |
| reconvergent | 1000000 | distributed | 0.01% | 396 | level_buckets | 998340 | 7687 | 1754 | 2,640.5 | 154,082.8 | 58.35 |
| reconvergent | 1000000 | localized | 0.01% | 396 | level_buckets | 915365 | 11514 | 3089 | 3,890.9 | 153,591.7 | 39.47 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 635,693.0 | 154,470.7 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 116,607.1 | 153,871.6 | 1.32 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 33,162.4 | 153,561.2 | 4.63 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 732,458.7 | 154,392.2 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 560,675.6 | 153,412.9 | 0.27 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 295,884.9 | 154,187.8 | 0.52 |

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
| layered | 100000 | critical | 0.01% | full recompute | 3,434.4 | 1,732.4 | 1.98 |
| layered | 100000 | distributed | 0.01% | full recompute | 3,391.1 | 1,750.7 | 1.94 |
| layered | 100000 | localized | 0.01% | full recompute | 3,429.6 | 1,741.3 | 1.97 |
| layered | 100000 | critical | 0.1% | full recompute | 3,412.9 | 1,725.6 | 1.98 |
| layered | 100000 | distributed | 0.1% | full recompute | 3,421.2 | 1,757.6 | 1.95 |
| layered | 100000 | localized | 0.1% | full recompute | 3,458.3 | 1,746.3 | 1.98 |
| layered | 100000 | critical | 1% | full recompute | 3,442.2 | 1,735.2 | 1.98 |
| layered | 100000 | distributed | 1% | full recompute | 3,364.6 | 1,730.1 | 1.94 |
| layered | 100000 | localized | 1% | full recompute | 3,385.6 | 1,750.1 | 1.93 |
| layered | 100000 | critical | 0.01% | full recompute | 2,022.9 | 1,368.0 | 1.48 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,072.2 | 1,378.5 | 1.50 |
| layered | 100000 | localized | 0.01% | full recompute | 2,050.8 | 1,383.5 | 1.48 |
| layered | 100000 | critical | 0.1% | full recompute | 2,015.0 | 1,369.9 | 1.47 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,044.9 | 1,383.3 | 1.48 |
| layered | 100000 | localized | 0.1% | full recompute | 2,045.3 | 1,378.3 | 1.48 |
| layered | 100000 | critical | 1% | full recompute | 2,016.8 | 1,367.8 | 1.47 |
| layered | 100000 | distributed | 1% | full recompute | 2,040.7 | 1,375.5 | 1.48 |
| layered | 100000 | localized | 1% | full recompute | 2,036.3 | 1,377.2 | 1.48 |
| layered | 100000 | critical | 0.01% | full recompute | 2,048.8 | 1,375.1 | 1.49 |
| layered | 100000 | distributed | 0.01% | full recompute | 2,061.4 | 1,385.6 | 1.49 |
| layered | 100000 | localized | 0.01% | full recompute | 2,057.5 | 1,379.3 | 1.49 |
| layered | 100000 | critical | 0.1% | full recompute | 2,025.8 | 1,391.0 | 1.46 |
| layered | 100000 | distributed | 0.1% | full recompute | 2,051.6 | 1,377.3 | 1.49 |
| layered | 100000 | localized | 0.1% | full recompute | 2,065.3 | 1,391.6 | 1.48 |
| layered | 100000 | critical | 1% | full recompute | 2,054.4 | 1,380.2 | 1.49 |
| layered | 100000 | distributed | 1% | full recompute | 2,050.0 | 1,384.9 | 1.48 |
| layered | 100000 | localized | 1% | full recompute | 2,076.9 | 1,382.2 | 1.50 |
| layered | 100000 | critical | 0.01% | full recompute | 5,920.6 | 2,723.8 | 2.17 |
| layered | 100000 | distributed | 0.01% | full recompute | 6,009.6 | 2,712.7 | 2.22 |
| layered | 100000 | localized | 0.01% | full recompute | 6,023.7 | 2,725.5 | 2.21 |
| layered | 100000 | critical | 0.1% | full recompute | 5,975.0 | 2,728.5 | 2.19 |
| layered | 100000 | distributed | 0.1% | full recompute | 5,954.3 | 2,712.9 | 2.19 |
| layered | 100000 | localized | 0.1% | full recompute | 6,033.5 | 2,715.6 | 2.22 |
| layered | 100000 | critical | 1% | full recompute | 6,068.4 | 2,737.5 | 2.22 |
| layered | 100000 | distributed | 1% | full recompute | 5,908.9 | 2,732.8 | 2.16 |
| layered | 100000 | localized | 1% | full recompute | 5,940.3 | 2,730.9 | 2.18 |
| layered | 100000 | critical | 0.01% | hybrid_buckets | 6,575.2 | 2,609.6 | 2.52 |
| layered | 100000 | distributed | 0.01% | hybrid_buckets | 90.46 | 97.45 | 0.93 |
| layered | 100000 | localized | 0.01% | hybrid_buckets | 98.63 | 97.46 | 1.01 |
| layered | 100000 | critical | 0.1% | hybrid_buckets | 8,843.5 | 3,722.4 | 2.38 |
| layered | 100000 | distributed | 0.1% | hybrid_buckets | 2,502.6 | 1,537.6 | 1.63 |
| layered | 100000 | localized | 0.1% | hybrid_buckets | 807.0 | 628.6 | 1.28 |
| layered | 100000 | critical | 1% | hybrid_buckets | 9,936.3 | 4,362.2 | 2.28 |
| layered | 100000 | distributed | 1% | hybrid_buckets | 9,963.4 | 5,164.8 | 1.93 |
| layered | 100000 | localized | 1% | hybrid_buckets | 5,898.6 | 2,337.8 | 2.52 |
| layered | 100000 | critical | 0.01% | level_buckets | 12,416.6 | 6,164.4 | 2.01 |
| layered | 100000 | distributed | 0.01% | level_buckets | 92.27 | 97.96 | 0.94 |
| layered | 100000 | localized | 0.01% | level_buckets | 98.16 | 86.55 | 1.13 |
| layered | 100000 | critical | 0.1% | level_buckets | 19,432.7 | 9,812.2 | 1.98 |
| layered | 100000 | distributed | 0.1% | level_buckets | 2,479.6 | 1,700.9 | 1.46 |
| layered | 100000 | localized | 0.1% | level_buckets | 808.9 | 555.4 | 1.46 |
| layered | 100000 | critical | 1% | level_buckets | 22,429.2 | 11,316.6 | 1.98 |
| layered | 100000 | distributed | 1% | level_buckets | 16,751.4 | 9,347.0 | 1.79 |
| layered | 100000 | localized | 1% | level_buckets | 9,702.6 | 4,938.5 | 1.96 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 7,555.7 | 6,061.1 | 1.25 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 91.96 | 103.6 | 0.89 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 97.31 | 92.88 | 1.05 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 11,314.2 | 9,272.2 | 1.22 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,194.9 | 1,728.1 | 1.27 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 735.6 | 526.3 | 1.40 |
| layered | 100000 | critical | 1% | parallel_buckets | 13,159.2 | 11,149.9 | 1.18 |
| layered | 100000 | distributed | 1% | parallel_buckets | 10,361.2 | 8,527.4 | 1.22 |
| layered | 100000 | localized | 1% | parallel_buckets | 5,966.2 | 4,473.3 | 1.33 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 4,505.5 | 5,228.0 | 0.86 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 92.61 | 103.2 | 0.90 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 98.72 | 91.88 | 1.07 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 6,680.1 | 8,106.9 | 0.82 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,098.1 | 1,703.4 | 1.23 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 740.4 | 519.2 | 1.43 |
| layered | 100000 | critical | 1% | parallel_buckets | 7,901.9 | 9,896.2 | 0.80 |
| layered | 100000 | distributed | 1% | parallel_buckets | 7,042.5 | 7,287.7 | 0.97 |
| layered | 100000 | localized | 1% | parallel_buckets | 3,978.1 | 3,798.3 | 1.05 |
| layered | 100000 | critical | 0.01% | parallel_buckets | 4,579.6 | 5,273.5 | 0.87 |
| layered | 100000 | distributed | 0.01% | parallel_buckets | 92.66 | 102.1 | 0.91 |
| layered | 100000 | localized | 0.01% | parallel_buckets | 99.78 | 91.28 | 1.09 |
| layered | 100000 | critical | 0.1% | parallel_buckets | 6,694.1 | 8,184.8 | 0.82 |
| layered | 100000 | distributed | 0.1% | parallel_buckets | 2,094.9 | 1,691.1 | 1.24 |
| layered | 100000 | localized | 0.1% | parallel_buckets | 743.2 | 539.5 | 1.38 |
| layered | 100000 | critical | 1% | parallel_buckets | 8,004.0 | 9,978.4 | 0.80 |
| layered | 100000 | distributed | 1% | parallel_buckets | 7,221.1 | 7,442.2 | 0.97 |
| layered | 100000 | localized | 1% | parallel_buckets | 4,409.2 | 3,842.1 | 1.15 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 3,808.1 | 1,761.7 | 2.16 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 90.68 | 99.26 | 0.91 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 98.30 | 87.60 | 1.12 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 5,307.6 | 2,501.1 | 2.12 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,177.5 | 1,496.4 | 1.46 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 726.4 | 475.5 | 1.53 |
| layered | 100000 | critical | 1% | parallel_hybrid | 6,363.9 | 3,237.1 | 1.97 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 6,258.5 | 3,669.5 | 1.71 |
| layered | 100000 | localized | 1% | parallel_hybrid | 3,926.8 | 1,699.5 | 2.31 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 2,518.9 | 1,335.3 | 1.89 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 91.63 | 97.64 | 0.94 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 99.46 | 84.66 | 1.17 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 3,388.0 | 1,892.8 | 1.79 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,011.3 | 1,459.0 | 1.38 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 747.9 | 434.1 | 1.72 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,190.5 | 2,648.8 | 1.58 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 4,088.7 | 2,905.3 | 1.41 |
| layered | 100000 | localized | 1% | parallel_hybrid | 2,651.6 | 1,433.6 | 1.85 |
| layered | 100000 | critical | 0.01% | parallel_hybrid | 2,430.4 | 1,366.6 | 1.78 |
| layered | 100000 | distributed | 0.01% | parallel_hybrid | 91.77 | 97.96 | 0.94 |
| layered | 100000 | localized | 0.01% | parallel_hybrid | 98.91 | 86.36 | 1.15 |
| layered | 100000 | critical | 0.1% | parallel_hybrid | 3,389.4 | 1,929.4 | 1.76 |
| layered | 100000 | distributed | 0.1% | parallel_hybrid | 2,000.1 | 1,430.5 | 1.40 |
| layered | 100000 | localized | 0.1% | parallel_hybrid | 726.8 | 434.3 | 1.67 |
| layered | 100000 | critical | 1% | parallel_hybrid | 4,185.1 | 2,689.6 | 1.56 |
| layered | 100000 | distributed | 1% | parallel_hybrid | 4,065.1 | 2,944.7 | 1.38 |
| layered | 100000 | localized | 1% | parallel_hybrid | 2,657.1 | 1,446.4 | 1.84 |
| layered | 1000000 | critical | 0.01% | full recompute | 81,927.2 | 14,275.9 | 5.74 |
| layered | 1000000 | distributed | 0.01% | full recompute | 82,452.7 | 14,299.6 | 5.77 |
| layered | 1000000 | localized | 0.01% | full recompute | 82,125.0 | 14,284.6 | 5.75 |
| layered | 1000000 | critical | 0.1% | full recompute | 83,058.0 | 14,309.3 | 5.80 |
| layered | 1000000 | distributed | 0.1% | full recompute | 81,884.8 | 14,207.7 | 5.76 |
| layered | 1000000 | localized | 0.1% | full recompute | 83,745.1 | 14,363.2 | 5.83 |
| layered | 1000000 | critical | 1% | full recompute | 82,666.6 | 14,256.8 | 5.80 |
| layered | 1000000 | distributed | 1% | full recompute | 83,047.6 | 14,301.1 | 5.81 |
| layered | 1000000 | localized | 1% | full recompute | 82,570.1 | 14,244.2 | 5.80 |
| layered | 1000000 | critical | 0.01% | full recompute | 48,206.9 | 8,577.2 | 5.62 |
| layered | 1000000 | distributed | 0.01% | full recompute | 47,983.7 | 8,556.6 | 5.61 |
| layered | 1000000 | localized | 0.01% | full recompute | 48,374.1 | 8,529.0 | 5.67 |
| layered | 1000000 | critical | 0.1% | full recompute | 47,808.4 | 8,557.3 | 5.59 |
| layered | 1000000 | distributed | 0.1% | full recompute | 48,271.9 | 8,576.9 | 5.63 |
| layered | 1000000 | localized | 0.1% | full recompute | 48,170.3 | 8,565.7 | 5.62 |
| layered | 1000000 | critical | 1% | full recompute | 48,285.8 | 8,558.0 | 5.64 |
| layered | 1000000 | distributed | 1% | full recompute | 48,074.5 | 8,569.4 | 5.61 |
| layered | 1000000 | localized | 1% | full recompute | 47,902.3 | 8,581.8 | 5.58 |
| layered | 1000000 | critical | 0.01% | full recompute | 41,650.6 | 6,979.3 | 5.97 |
| layered | 1000000 | distributed | 0.01% | full recompute | 41,723.5 | 6,966.8 | 5.99 |
| layered | 1000000 | localized | 0.01% | full recompute | 41,597.6 | 6,971.7 | 5.97 |
| layered | 1000000 | critical | 0.1% | full recompute | 41,661.1 | 7,010.1 | 5.94 |
| layered | 1000000 | distributed | 0.1% | full recompute | 41,675.3 | 7,000.1 | 5.95 |
| layered | 1000000 | localized | 0.1% | full recompute | 41,707.2 | 6,980.8 | 5.97 |
| layered | 1000000 | critical | 1% | full recompute | 41,599.9 | 6,990.5 | 5.95 |
| layered | 1000000 | distributed | 1% | full recompute | 41,552.2 | 6,989.9 | 5.94 |
| layered | 1000000 | localized | 1% | full recompute | 41,564.3 | 6,979.6 | 5.96 |
| layered | 1000000 | critical | 0.01% | full recompute | 152,696.7 | 29,621.6 | 5.15 |
| layered | 1000000 | distributed | 0.01% | full recompute | 152,118.2 | 29,503.4 | 5.16 |
| layered | 1000000 | localized | 0.01% | full recompute | 152,657.9 | 29,519.6 | 5.17 |
| layered | 1000000 | critical | 0.1% | full recompute | 152,026.1 | 29,455.2 | 5.16 |
| layered | 1000000 | distributed | 0.1% | full recompute | 152,039.6 | 29,476.3 | 5.16 |
| layered | 1000000 | localized | 0.1% | full recompute | 153,877.6 | 29,582.0 | 5.20 |
| layered | 1000000 | critical | 1% | full recompute | 152,583.1 | 29,429.2 | 5.18 |
| layered | 1000000 | distributed | 1% | full recompute | 152,345.3 | 29,491.0 | 5.17 |
| layered | 1000000 | localized | 1% | full recompute | 154,496.1 | 29,481.8 | 5.24 |
| layered | 1000000 | critical | 0.01% | hybrid_buckets | 195,488.9 | 39,776.4 | 4.91 |
| layered | 1000000 | distributed | 0.01% | hybrid_buckets | 7,201.7 | 3,954.2 | 1.82 |
| layered | 1000000 | localized | 0.01% | hybrid_buckets | 2,973.7 | 1,483.1 | 2.01 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets | 217,743.6 | 40,805.2 | 5.34 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets | 72,056.4 | 28,169.0 | 2.56 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets | 41,464.1 | 14,889.0 | 2.78 |
| layered | 1000000 | critical | 1% | hybrid_buckets | 243,710.5 | 55,222.8 | 4.41 |
| layered | 1000000 | distributed | 1% | hybrid_buckets | 238,262.2 | 64,897.2 | 3.67 |
| layered | 1000000 | localized | 1% | hybrid_buckets | 149,736.0 | 37,997.0 | 3.94 |
| layered | 1000000 | critical | 0.01% | level_buckets | 498,082.0 | 125,124.0 | 3.98 |
| layered | 1000000 | distributed | 0.01% | level_buckets | 7,203.8 | 3,969.0 | 1.82 |
| layered | 1000000 | localized | 0.01% | level_buckets | 2,974.7 | 1,485.6 | 2.00 |
| layered | 1000000 | critical | 0.1% | level_buckets | 640,693.5 | 148,440.9 | 4.32 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 72,114.1 | 28,145.0 | 2.56 |
| layered | 1000000 | localized | 0.1% | level_buckets | 41,387.2 | 14,870.7 | 2.78 |
| layered | 1000000 | critical | 1% | level_buckets | 724,288.8 | 176,637.4 | 4.10 |
| layered | 1000000 | distributed | 1% | level_buckets | 575,771.7 | 162,417.0 | 3.55 |
| layered | 1000000 | localized | 1% | level_buckets | 340,948.9 | 96,100.7 | 3.55 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 200,096.9 | 74,419.4 | 2.69 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,933.2 | 3,577.2 | 1.66 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,136.2 | 1,205.0 | 1.77 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 250,201.1 | 91,056.9 | 2.75 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 31,161.7 | 17,584.6 | 1.77 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 18,170.9 | 9,594.2 | 1.89 |
| layered | 1000000 | critical | 1% | parallel_buckets | 287,136.1 | 113,806.4 | 2.52 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 248,878.8 | 103,609.5 | 2.40 |
| layered | 1000000 | localized | 1% | parallel_buckets | 151,119.3 | 61,927.5 | 2.44 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 113,129.8 | 45,414.7 | 2.49 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,822.3 | 3,513.7 | 1.66 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,100.5 | 1,194.5 | 1.76 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 141,127.6 | 56,181.4 | 2.51 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 19,518.4 | 12,082.2 | 1.62 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 11,655.7 | 6,548.9 | 1.78 |
| layered | 1000000 | critical | 1% | parallel_buckets | 170,494.5 | 76,283.7 | 2.24 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 147,480.1 | 69,851.3 | 2.11 |
| layered | 1000000 | localized | 1% | parallel_buckets | 92,393.8 | 41,088.8 | 2.25 |
| layered | 1000000 | critical | 0.01% | parallel_buckets | 85,864.0 | 41,993.4 | 2.04 |
| layered | 1000000 | distributed | 0.01% | parallel_buckets | 5,800.4 | 3,507.7 | 1.65 |
| layered | 1000000 | localized | 0.01% | parallel_buckets | 2,117.1 | 1,197.7 | 1.77 |
| layered | 1000000 | critical | 0.1% | parallel_buckets | 109,205.5 | 53,589.3 | 2.04 |
| layered | 1000000 | distributed | 0.1% | parallel_buckets | 16,695.6 | 10,716.1 | 1.56 |
| layered | 1000000 | localized | 0.1% | parallel_buckets | 9,650.7 | 5,684.4 | 1.70 |
| layered | 1000000 | critical | 1% | parallel_buckets | 135,435.6 | 74,606.6 | 1.82 |
| layered | 1000000 | distributed | 1% | parallel_buckets | 115,386.9 | 66,732.2 | 1.73 |
| layered | 1000000 | localized | 1% | parallel_buckets | 72,709.2 | 39,175.4 | 1.86 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 103,811.7 | 21,628.2 | 4.80 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,952.3 | 3,551.0 | 1.68 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,142.0 | 1,211.2 | 1.77 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 118,978.5 | 22,883.8 | 5.20 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 31,195.4 | 17,766.6 | 1.76 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 18,349.5 | 9,445.7 | 1.94 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 140,847.5 | 37,935.1 | 3.71 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 136,482.5 | 43,416.9 | 3.14 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 88,443.2 | 25,649.9 | 3.45 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 60,962.0 | 12,451.0 | 4.90 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,805.3 | 3,486.7 | 1.66 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,115.5 | 1,194.1 | 1.77 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 69,880.5 | 13,973.0 | 5.00 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 19,496.9 | 12,013.5 | 1.62 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 11,560.9 | 6,576.3 | 1.76 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 89,471.2 | 29,178.7 | 3.07 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 88,310.5 | 32,108.1 | 2.75 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 58,357.6 | 19,449.4 | 3.00 |
| layered | 1000000 | critical | 0.01% | parallel_hybrid | 50,854.1 | 9,833.2 | 5.17 |
| layered | 1000000 | distributed | 0.01% | parallel_hybrid | 5,800.5 | 3,481.5 | 1.67 |
| layered | 1000000 | localized | 0.01% | parallel_hybrid | 2,120.7 | 1,193.5 | 1.78 |
| layered | 1000000 | critical | 0.1% | parallel_hybrid | 58,416.1 | 11,340.7 | 5.15 |
| layered | 1000000 | distributed | 0.1% | parallel_hybrid | 16,894.1 | 10,782.4 | 1.57 |
| layered | 1000000 | localized | 0.1% | parallel_hybrid | 9,634.7 | 5,685.4 | 1.69 |
| layered | 1000000 | critical | 1% | parallel_hybrid | 77,277.3 | 26,774.4 | 2.89 |
| layered | 1000000 | distributed | 1% | parallel_hybrid | 76,306.9 | 28,692.6 | 2.66 |
| layered | 1000000 | localized | 1% | parallel_hybrid | 51,749.5 | 17,587.8 | 2.94 |
| random | 100000 | critical | 0.01% | full recompute | 3,840.7 | 2,058.9 | 1.87 |
| random | 100000 | distributed | 0.01% | full recompute | 3,855.3 | 2,060.9 | 1.87 |
| random | 100000 | localized | 0.01% | full recompute | 3,918.0 | 2,051.5 | 1.91 |
| random | 100000 | critical | 0.1% | full recompute | 3,878.0 | 2,037.3 | 1.90 |
| random | 100000 | distributed | 0.1% | full recompute | 3,816.2 | 2,081.1 | 1.83 |
| random | 100000 | localized | 0.1% | full recompute | 3,937.7 | 2,072.0 | 1.90 |
| random | 100000 | critical | 1% | full recompute | 3,829.7 | 2,042.9 | 1.87 |
| random | 100000 | distributed | 1% | full recompute | 3,888.1 | 2,045.1 | 1.90 |
| random | 100000 | localized | 1% | full recompute | 3,865.0 | 2,059.8 | 1.88 |
| random | 100000 | critical | 0.01% | full recompute | 2,410.0 | 1,232.5 | 1.96 |
| random | 100000 | distributed | 0.01% | full recompute | 2,434.0 | 1,221.0 | 1.99 |
| random | 100000 | localized | 0.01% | full recompute | 2,452.1 | 1,228.5 | 2.00 |
| random | 100000 | critical | 0.1% | full recompute | 2,394.8 | 1,221.5 | 1.96 |
| random | 100000 | distributed | 0.1% | full recompute | 2,447.9 | 1,223.6 | 2.00 |
| random | 100000 | localized | 0.1% | full recompute | 2,450.3 | 1,223.3 | 2.00 |
| random | 100000 | critical | 1% | full recompute | 2,401.5 | 1,212.7 | 1.98 |
| random | 100000 | distributed | 1% | full recompute | 2,408.4 | 1,231.0 | 1.96 |
| random | 100000 | localized | 1% | full recompute | 2,387.7 | 1,242.3 | 1.92 |
| random | 100000 | critical | 0.01% | full recompute | 1,993.1 | 986.6 | 2.02 |
| random | 100000 | distributed | 0.01% | full recompute | 2,054.9 | 972.8 | 2.11 |
| random | 100000 | localized | 0.01% | full recompute | 2,046.4 | 969.2 | 2.11 |
| random | 100000 | critical | 0.1% | full recompute | 2,003.6 | 967.4 | 2.07 |
| random | 100000 | distributed | 0.1% | full recompute | 2,036.9 | 973.7 | 2.09 |
| random | 100000 | localized | 0.1% | full recompute | 2,046.7 | 979.2 | 2.09 |
| random | 100000 | critical | 1% | full recompute | 1,992.7 | 962.7 | 2.07 |
| random | 100000 | distributed | 1% | full recompute | 2,011.8 | 970.8 | 2.07 |
| random | 100000 | localized | 1% | full recompute | 1,969.8 | 981.4 | 2.01 |
| random | 100000 | critical | 0.01% | full recompute | 6,527.5 | 4,181.1 | 1.56 |
| random | 100000 | distributed | 0.01% | full recompute | 6,593.0 | 4,206.4 | 1.57 |
| random | 100000 | localized | 0.01% | full recompute | 6,613.2 | 4,197.7 | 1.58 |
| random | 100000 | critical | 0.1% | full recompute | 6,619.5 | 4,170.6 | 1.59 |
| random | 100000 | distributed | 0.1% | full recompute | 6,590.1 | 4,197.4 | 1.57 |
| random | 100000 | localized | 0.1% | full recompute | 6,614.1 | 4,203.1 | 1.57 |
| random | 100000 | critical | 1% | full recompute | 6,609.4 | 4,168.5 | 1.59 |
| random | 100000 | distributed | 1% | full recompute | 6,639.3 | 4,159.7 | 1.60 |
| random | 100000 | localized | 1% | full recompute | 6,553.3 | 4,194.3 | 1.56 |
| random | 100000 | critical | 0.01% | hybrid_buckets | 6,045.2 | 3,015.5 | 2.00 |
| random | 100000 | distributed | 0.01% | hybrid_buckets | 46.83 | 48.88 | 0.96 |
| random | 100000 | localized | 0.01% | hybrid_buckets | 267.4 | 226.9 | 1.18 |
| random | 100000 | critical | 0.1% | hybrid_buckets | 7,245.3 | 3,650.5 | 1.98 |
| random | 100000 | distributed | 0.1% | hybrid_buckets | 908.9 | 915.1 | 0.99 |
| random | 100000 | localized | 0.1% | hybrid_buckets | 674.8 | 598.1 | 1.13 |
| random | 100000 | critical | 1% | hybrid_buckets | 10,372.0 | 5,762.9 | 1.80 |
| random | 100000 | distributed | 1% | hybrid_buckets | 8,816.4 | 5,411.1 | 1.63 |
| random | 100000 | localized | 1% | hybrid_buckets | 7,332.3 | 4,422.0 | 1.66 |
| random | 100000 | critical | 0.01% | level_buckets | 12,444.7 | 9,247.1 | 1.35 |
| random | 100000 | distributed | 0.01% | level_buckets | 46.37 | 50.11 | 0.93 |
| random | 100000 | localized | 0.01% | level_buckets | 273.6 | 233.4 | 1.17 |
| random | 100000 | critical | 0.1% | level_buckets | 13,699.7 | 10,044.7 | 1.36 |
| random | 100000 | distributed | 0.1% | level_buckets | 907.5 | 1,032.2 | 0.88 |
| random | 100000 | localized | 0.1% | level_buckets | 656.5 | 595.1 | 1.10 |
| random | 100000 | critical | 1% | level_buckets | 16,947.8 | 12,670.6 | 1.34 |
| random | 100000 | distributed | 1% | level_buckets | 10,084.7 | 7,962.0 | 1.27 |
| random | 100000 | localized | 1% | level_buckets | 6,105.0 | 5,187.7 | 1.18 |
| random | 100000 | critical | 0.01% | parallel_buckets | 10,331.5 | 8,121.7 | 1.27 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 47.42 | 50.85 | 0.93 |
| random | 100000 | localized | 0.01% | parallel_buckets | 270.7 | 236.8 | 1.14 |
| random | 100000 | critical | 0.1% | parallel_buckets | 11,037.1 | 8,706.2 | 1.27 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 915.0 | 907.3 | 1.01 |
| random | 100000 | localized | 0.1% | parallel_buckets | 668.7 | 600.7 | 1.11 |
| random | 100000 | critical | 1% | parallel_buckets | 13,732.1 | 10,636.2 | 1.29 |
| random | 100000 | distributed | 1% | parallel_buckets | 8,436.4 | 6,844.0 | 1.23 |
| random | 100000 | localized | 1% | parallel_buckets | 5,639.9 | 4,627.9 | 1.22 |
| random | 100000 | critical | 0.01% | parallel_buckets | 7,538.3 | 6,508.7 | 1.16 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 47.91 | 50.68 | 0.95 |
| random | 100000 | localized | 0.01% | parallel_buckets | 276.5 | 242.1 | 1.14 |
| random | 100000 | critical | 0.1% | parallel_buckets | 8,420.1 | 7,100.4 | 1.19 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 931.2 | 900.1 | 1.03 |
| random | 100000 | localized | 0.1% | parallel_buckets | 673.4 | 604.2 | 1.11 |
| random | 100000 | critical | 1% | parallel_buckets | 10,524.8 | 8,741.1 | 1.20 |
| random | 100000 | distributed | 1% | parallel_buckets | 7,002.7 | 5,739.7 | 1.22 |
| random | 100000 | localized | 1% | parallel_buckets | 4,954.3 | 4,077.4 | 1.22 |
| random | 100000 | critical | 0.01% | parallel_buckets | 6,934.9 | 6,520.9 | 1.06 |
| random | 100000 | distributed | 0.01% | parallel_buckets | 63.84 | 50.48 | 1.26 |
| random | 100000 | localized | 0.01% | parallel_buckets | 273.6 | 238.3 | 1.15 |
| random | 100000 | critical | 0.1% | parallel_buckets | 7,889.7 | 6,700.2 | 1.18 |
| random | 100000 | distributed | 0.1% | parallel_buckets | 926.7 | 888.6 | 1.04 |
| random | 100000 | localized | 0.1% | parallel_buckets | 661.8 | 681.6 | 0.97 |
| random | 100000 | critical | 1% | parallel_buckets | 9,539.9 | 8,242.8 | 1.16 |
| random | 100000 | distributed | 1% | parallel_buckets | 6,906.7 | 5,446.3 | 1.27 |
| random | 100000 | localized | 1% | parallel_buckets | 4,713.2 | 4,326.5 | 1.09 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 4,047.5 | 1,956.7 | 2.07 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 46.93 | 48.94 | 0.96 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 268.2 | 238.2 | 1.13 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 4,806.3 | 2,397.0 | 2.01 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 912.0 | 899.4 | 1.01 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 649.0 | 598.8 | 1.08 |
| random | 100000 | critical | 1% | parallel_hybrid | 7,136.7 | 3,588.9 | 1.99 |
| random | 100000 | distributed | 1% | parallel_hybrid | 6,474.2 | 3,880.4 | 1.67 |
| random | 100000 | localized | 1% | parallel_hybrid | 5,397.8 | 3,213.3 | 1.68 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 2,854.4 | 1,391.4 | 2.05 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 46.42 | 49.22 | 0.94 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 268.0 | 238.4 | 1.12 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 3,494.7 | 1,803.3 | 1.94 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 914.0 | 873.0 | 1.05 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 645.7 | 609.8 | 1.06 |
| random | 100000 | critical | 1% | parallel_hybrid | 5,056.8 | 2,486.6 | 2.03 |
| random | 100000 | distributed | 1% | parallel_hybrid | 5,027.6 | 3,081.4 | 1.63 |
| random | 100000 | localized | 1% | parallel_hybrid | 4,374.8 | 2,640.9 | 1.66 |
| random | 100000 | critical | 0.01% | parallel_hybrid | 2,484.4 | 1,243.3 | 2.00 |
| random | 100000 | distributed | 0.01% | parallel_hybrid | 47.12 | 48.88 | 0.96 |
| random | 100000 | localized | 0.01% | parallel_hybrid | 269.5 | 230.8 | 1.17 |
| random | 100000 | critical | 0.1% | parallel_hybrid | 3,136.1 | 1,635.0 | 1.92 |
| random | 100000 | distributed | 0.1% | parallel_hybrid | 917.3 | 861.8 | 1.06 |
| random | 100000 | localized | 0.1% | parallel_hybrid | 656.5 | 657.6 | 1.00 |
| random | 100000 | critical | 1% | parallel_hybrid | 4,542.0 | 2,118.8 | 2.14 |
| random | 100000 | distributed | 1% | parallel_hybrid | 4,704.8 | 2,872.1 | 1.64 |
| random | 100000 | localized | 1% | parallel_hybrid | 4,482.3 | 2,462.6 | 1.82 |
| random | 1000000 | critical | 0.01% | full recompute | 94,235.1 | 21,567.2 | 4.37 |
| random | 1000000 | distributed | 0.01% | full recompute | 92,330.4 | 21,597.4 | 4.28 |
| random | 1000000 | localized | 0.01% | full recompute | 93,066.0 | 21,600.5 | 4.31 |
| random | 1000000 | critical | 0.1% | full recompute | 93,014.0 | 22,014.0 | 4.23 |
| random | 1000000 | distributed | 0.1% | full recompute | 91,660.7 | 21,854.5 | 4.19 |
| random | 1000000 | localized | 0.1% | full recompute | 92,904.5 | 21,696.9 | 4.28 |
| random | 1000000 | critical | 1% | full recompute | 92,536.9 | 21,710.2 | 4.26 |
| random | 1000000 | distributed | 1% | full recompute | 93,800.6 | 21,603.2 | 4.34 |
| random | 1000000 | localized | 1% | full recompute | 92,054.4 | 21,563.9 | 4.27 |
| random | 1000000 | critical | 0.01% | full recompute | 54,262.4 | 11,990.2 | 4.53 |
| random | 1000000 | distributed | 0.01% | full recompute | 54,130.5 | 11,977.6 | 4.52 |
| random | 1000000 | localized | 0.01% | full recompute | 54,308.3 | 12,002.5 | 4.52 |
| random | 1000000 | critical | 0.1% | full recompute | 54,271.5 | 12,109.2 | 4.48 |
| random | 1000000 | distributed | 0.1% | full recompute | 54,099.6 | 11,967.2 | 4.52 |
| random | 1000000 | localized | 0.1% | full recompute | 54,422.8 | 12,052.2 | 4.52 |
| random | 1000000 | critical | 1% | full recompute | 54,164.6 | 12,068.3 | 4.49 |
| random | 1000000 | distributed | 1% | full recompute | 54,378.9 | 11,985.1 | 4.54 |
| random | 1000000 | localized | 1% | full recompute | 54,316.6 | 12,006.0 | 4.52 |
| random | 1000000 | critical | 0.01% | full recompute | 46,432.3 | 8,931.1 | 5.20 |
| random | 1000000 | distributed | 0.01% | full recompute | 46,526.6 | 8,933.6 | 5.21 |
| random | 1000000 | localized | 0.01% | full recompute | 46,459.0 | 8,968.5 | 5.18 |
| random | 1000000 | critical | 0.1% | full recompute | 46,346.4 | 8,971.7 | 5.17 |
| random | 1000000 | distributed | 0.1% | full recompute | 46,335.7 | 8,959.1 | 5.17 |
| random | 1000000 | localized | 0.1% | full recompute | 46,345.8 | 8,956.6 | 5.17 |
| random | 1000000 | critical | 1% | full recompute | 46,412.5 | 8,927.1 | 5.20 |
| random | 1000000 | distributed | 1% | full recompute | 46,415.0 | 8,964.3 | 5.18 |
| random | 1000000 | localized | 1% | full recompute | 46,328.3 | 8,937.0 | 5.18 |
| random | 1000000 | critical | 0.01% | full recompute | 171,717.2 | 47,506.5 | 3.61 |
| random | 1000000 | distributed | 0.01% | full recompute | 167,872.3 | 47,233.9 | 3.55 |
| random | 1000000 | localized | 0.01% | full recompute | 169,471.1 | 47,422.5 | 3.57 |
| random | 1000000 | critical | 0.1% | full recompute | 169,734.8 | 47,315.4 | 3.59 |
| random | 1000000 | distributed | 0.1% | full recompute | 167,476.4 | 47,257.1 | 3.54 |
| random | 1000000 | localized | 0.1% | full recompute | 167,476.3 | 47,178.0 | 3.55 |
| random | 1000000 | critical | 1% | full recompute | 168,301.3 | 47,329.7 | 3.56 |
| random | 1000000 | distributed | 1% | full recompute | 171,767.7 | 47,348.0 | 3.63 |
| random | 1000000 | localized | 1% | full recompute | 167,934.5 | 47,197.8 | 3.56 |
| random | 1000000 | critical | 0.01% | hybrid_buckets | 155,890.9 | 35,203.5 | 4.43 |
| random | 1000000 | distributed | 0.01% | hybrid_buckets | 2,133.0 | 1,623.7 | 1.31 |
| random | 1000000 | localized | 0.01% | hybrid_buckets | 1,215.8 | 961.0 | 1.27 |
| random | 1000000 | critical | 0.1% | hybrid_buckets | 195,526.2 | 48,911.9 | 4.00 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets | 54,307.9 | 27,416.5 | 1.98 |
| random | 1000000 | localized | 0.1% | hybrid_buckets | 20,159.7 | 11,810.7 | 1.71 |
| random | 1000000 | critical | 1% | hybrid_buckets | 268,079.8 | 72,087.0 | 3.72 |
| random | 1000000 | distributed | 1% | hybrid_buckets | 226,044.9 | 77,670.9 | 2.91 |
| random | 1000000 | localized | 1% | hybrid_buckets | 178,319.2 | 53,850.3 | 3.31 |
| random | 1000000 | critical | 0.01% | level_buckets | 352,722.7 | 128,560.8 | 2.74 |
| random | 1000000 | distributed | 0.01% | level_buckets | 2,144.3 | 1,620.2 | 1.32 |
| random | 1000000 | localized | 0.01% | level_buckets | 1,251.6 | 975.3 | 1.28 |
| random | 1000000 | critical | 0.1% | level_buckets | 393,044.7 | 145,465.1 | 2.70 |
| random | 1000000 | distributed | 0.1% | level_buckets | 54,447.1 | 27,200.2 | 2.00 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,211.3 | 11,773.9 | 1.72 |
| random | 1000000 | critical | 1% | level_buckets | 477,837.8 | 191,457.0 | 2.50 |
| random | 1000000 | distributed | 1% | level_buckets | 363,181.0 | 157,003.3 | 2.31 |
| random | 1000000 | localized | 1% | level_buckets | 365,567.5 | 146,524.2 | 2.49 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 220,066.0 | 101,582.9 | 2.17 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,137.3 | 1,624.9 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,220.9 | 960.5 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 244,956.0 | 114,726.5 | 2.14 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 41,032.2 | 21,792.5 | 1.88 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 15,966.3 | 9,673.4 | 1.65 |
| random | 1000000 | critical | 1% | parallel_buckets | 302,354.9 | 152,901.1 | 1.98 |
| random | 1000000 | distributed | 1% | parallel_buckets | 227,928.3 | 120,331.2 | 1.89 |
| random | 1000000 | localized | 1% | parallel_buckets | 234,525.0 | 115,634.3 | 2.03 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 133,200.4 | 68,155.1 | 1.95 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,132.8 | 1,617.6 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,220.4 | 963.3 | 1.27 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 148,682.7 | 77,556.4 | 1.92 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 32,407.4 | 17,822.5 | 1.82 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 14,392.7 | 8,718.4 | 1.65 |
| random | 1000000 | critical | 1% | parallel_buckets | 187,716.6 | 104,981.3 | 1.79 |
| random | 1000000 | distributed | 1% | parallel_buckets | 147,182.2 | 87,097.2 | 1.69 |
| random | 1000000 | localized | 1% | parallel_buckets | 148,313.6 | 82,991.3 | 1.79 |
| random | 1000000 | critical | 0.01% | parallel_buckets | 107,158.4 | 57,895.1 | 1.85 |
| random | 1000000 | distributed | 0.01% | parallel_buckets | 2,134.0 | 1,617.1 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_buckets | 1,242.4 | 967.4 | 1.28 |
| random | 1000000 | critical | 0.1% | parallel_buckets | 117,483.2 | 64,569.1 | 1.82 |
| random | 1000000 | distributed | 0.1% | parallel_buckets | 28,120.4 | 16,394.7 | 1.72 |
| random | 1000000 | localized | 0.1% | parallel_buckets | 13,514.8 | 8,450.9 | 1.60 |
| random | 1000000 | critical | 1% | parallel_buckets | 152,395.3 | 89,792.7 | 1.70 |
| random | 1000000 | distributed | 1% | parallel_buckets | 117,132.9 | 74,023.3 | 1.58 |
| random | 1000000 | localized | 1% | parallel_buckets | 121,052.9 | 72,026.9 | 1.68 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 86,661.1 | 20,518.7 | 4.22 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,135.7 | 1,617.6 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,245.7 | 964.5 | 1.29 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 109,348.6 | 30,123.5 | 3.63 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 41,359.3 | 21,902.8 | 1.89 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 15,886.9 | 9,734.1 | 1.63 |
| random | 1000000 | critical | 1% | parallel_hybrid | 162,632.2 | 45,699.5 | 3.56 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 140,280.3 | 55,888.1 | 2.51 |
| random | 1000000 | localized | 1% | parallel_hybrid | 106,063.5 | 37,869.9 | 2.80 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 52,315.5 | 13,037.0 | 4.01 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,129.4 | 1,620.0 | 1.31 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,245.2 | 964.3 | 1.29 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 65,395.2 | 19,314.3 | 3.39 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 32,222.7 | 17,808.6 | 1.81 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 14,459.1 | 8,722.3 | 1.66 |
| random | 1000000 | critical | 1% | parallel_hybrid | 102,875.1 | 32,514.2 | 3.16 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 91,998.0 | 41,806.1 | 2.20 |
| random | 1000000 | localized | 1% | parallel_hybrid | 70,664.5 | 28,906.1 | 2.44 |
| random | 1000000 | critical | 0.01% | parallel_hybrid | 45,248.5 | 10,712.5 | 4.22 |
| random | 1000000 | distributed | 0.01% | parallel_hybrid | 2,142.7 | 1,619.9 | 1.32 |
| random | 1000000 | localized | 0.01% | parallel_hybrid | 1,250.2 | 965.6 | 1.29 |
| random | 1000000 | critical | 0.1% | parallel_hybrid | 54,607.7 | 15,510.8 | 3.52 |
| random | 1000000 | distributed | 0.1% | parallel_hybrid | 27,983.9 | 16,545.7 | 1.69 |
| random | 1000000 | localized | 0.1% | parallel_hybrid | 13,486.7 | 8,533.9 | 1.58 |
| random | 1000000 | critical | 1% | parallel_hybrid | 87,387.2 | 28,512.9 | 3.06 |
| random | 1000000 | distributed | 1% | parallel_hybrid | 79,225.2 | 36,998.9 | 2.14 |
| random | 1000000 | localized | 1% | parallel_hybrid | 61,684.3 | 26,044.7 | 2.37 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 3,374.3 | 1,560.3 | 2.16 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 3,521.4 | 1,556.8 | 2.26 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 3,507.3 | 1,558.5 | 2.25 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 3,460.2 | 1,558.7 | 2.22 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 3,497.5 | 1,568.8 | 2.23 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 3,481.7 | 1,557.1 | 2.24 |
| reconvergent | 100000 | critical | 1% | full recompute | 3,369.3 | 1,563.2 | 2.16 |
| reconvergent | 100000 | distributed | 1% | full recompute | 3,427.9 | 1,538.6 | 2.23 |
| reconvergent | 100000 | localized | 1% | full recompute | 3,476.8 | 1,556.5 | 2.23 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,046.5 | 1,003.6 | 2.04 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,071.3 | 995.1 | 2.08 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,055.2 | 1,005.0 | 2.04 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,030.0 | 994.8 | 2.04 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,067.8 | 991.7 | 2.09 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,084.1 | 999.0 | 2.09 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,022.1 | 995.6 | 2.03 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,050.9 | 1,001.9 | 2.05 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,035.2 | 999.7 | 2.04 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 2,029.8 | 999.5 | 2.03 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 2,079.7 | 1,009.8 | 2.06 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 2,060.8 | 1,004.7 | 2.05 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 2,045.0 | 998.8 | 2.05 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 2,078.8 | 997.0 | 2.08 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 2,087.3 | 1,008.2 | 2.07 |
| reconvergent | 100000 | critical | 1% | full recompute | 2,035.5 | 1,006.8 | 2.02 |
| reconvergent | 100000 | distributed | 1% | full recompute | 2,043.1 | 1,002.3 | 2.04 |
| reconvergent | 100000 | localized | 1% | full recompute | 2,041.8 | 1,002.9 | 2.04 |
| reconvergent | 100000 | critical | 0.01% | full recompute | 6,075.2 | 2,737.3 | 2.22 |
| reconvergent | 100000 | distributed | 0.01% | full recompute | 6,194.2 | 2,746.3 | 2.26 |
| reconvergent | 100000 | localized | 0.01% | full recompute | 6,154.6 | 2,731.3 | 2.25 |
| reconvergent | 100000 | critical | 0.1% | full recompute | 6,003.4 | 2,738.7 | 2.19 |
| reconvergent | 100000 | distributed | 0.1% | full recompute | 6,115.4 | 2,739.8 | 2.23 |
| reconvergent | 100000 | localized | 0.1% | full recompute | 6,217.7 | 2,740.0 | 2.27 |
| reconvergent | 100000 | critical | 1% | full recompute | 6,026.6 | 2,754.6 | 2.19 |
| reconvergent | 100000 | distributed | 1% | full recompute | 6,105.6 | 2,740.0 | 2.23 |
| reconvergent | 100000 | localized | 1% | full recompute | 6,112.7 | 2,754.8 | 2.22 |
| reconvergent | 100000 | critical | 0.01% | hybrid_buckets | 8,237.8 | 3,549.5 | 2.32 |
| reconvergent | 100000 | distributed | 0.01% | hybrid_buckets | 165.8 | 144.5 | 1.15 |
| reconvergent | 100000 | localized | 0.01% | hybrid_buckets | 116.0 | 102.4 | 1.13 |
| reconvergent | 100000 | critical | 0.1% | hybrid_buckets | 8,944.7 | 3,714.5 | 2.41 |
| reconvergent | 100000 | distributed | 0.1% | hybrid_buckets | 1,492.4 | 1,200.9 | 1.24 |
| reconvergent | 100000 | localized | 0.1% | hybrid_buckets | 1,937.4 | 952.6 | 2.03 |
| reconvergent | 100000 | critical | 1% | hybrid_buckets | 10,040.9 | 4,460.6 | 2.25 |
| reconvergent | 100000 | distributed | 1% | hybrid_buckets | 10,164.9 | 4,986.8 | 2.04 |
| reconvergent | 100000 | localized | 1% | hybrid_buckets | 6,087.7 | 3,058.1 | 1.99 |
| reconvergent | 100000 | critical | 0.01% | level_buckets | 16,608.1 | 8,801.2 | 1.89 |
| reconvergent | 100000 | distributed | 0.01% | level_buckets | 165.7 | 156.7 | 1.06 |
| reconvergent | 100000 | localized | 0.01% | level_buckets | 118.1 | 103.6 | 1.14 |
| reconvergent | 100000 | critical | 0.1% | level_buckets | 20,189.2 | 10,837.1 | 1.86 |
| reconvergent | 100000 | distributed | 0.1% | level_buckets | 1,460.1 | 1,185.6 | 1.23 |
| reconvergent | 100000 | localized | 0.1% | level_buckets | 1,593.4 | 939.0 | 1.70 |
| reconvergent | 100000 | critical | 1% | level_buckets | 22,547.1 | 12,429.6 | 1.81 |
| reconvergent | 100000 | distributed | 1% | level_buckets | 20,206.8 | 11,082.7 | 1.82 |
| reconvergent | 100000 | localized | 1% | level_buckets | 9,213.7 | 5,197.9 | 1.77 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 13,234.7 | 9,935.7 | 1.33 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 166.0 | 154.0 | 1.08 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 119.4 | 107.7 | 1.11 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 15,990.2 | 12,145.4 | 1.32 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,437.2 | 1,192.0 | 1.21 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,552.2 | 1,049.0 | 1.48 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 17,555.3 | 13,868.9 | 1.27 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 16,004.4 | 12,074.1 | 1.33 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 7,667.4 | 5,789.9 | 1.32 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,178.1 | 8,463.8 | 1.08 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 164.6 | 155.7 | 1.06 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 124.6 | 107.5 | 1.16 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 11,010.7 | 10,210.5 | 1.08 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,435.8 | 1,199.6 | 1.20 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,555.0 | 1,037.4 | 1.50 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 11,961.0 | 11,797.7 | 1.01 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,654.6 | 10,672.1 | 1.09 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 6,027.0 | 4,848.6 | 1.24 |
| reconvergent | 100000 | critical | 0.01% | parallel_buckets | 9,236.7 | 8,507.1 | 1.09 |
| reconvergent | 100000 | distributed | 0.01% | parallel_buckets | 165.4 | 154.2 | 1.07 |
| reconvergent | 100000 | localized | 0.01% | parallel_buckets | 120.9 | 114.0 | 1.06 |
| reconvergent | 100000 | critical | 0.1% | parallel_buckets | 10,965.9 | 10,283.8 | 1.07 |
| reconvergent | 100000 | distributed | 0.1% | parallel_buckets | 1,449.3 | 1,206.4 | 1.20 |
| reconvergent | 100000 | localized | 0.1% | parallel_buckets | 1,570.4 | 1,048.3 | 1.50 |
| reconvergent | 100000 | critical | 1% | parallel_buckets | 12,011.5 | 11,817.0 | 1.02 |
| reconvergent | 100000 | distributed | 1% | parallel_buckets | 11,698.2 | 10,576.4 | 1.11 |
| reconvergent | 100000 | localized | 1% | parallel_buckets | 5,917.1 | 4,876.6 | 1.21 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 4,983.3 | 2,168.5 | 2.30 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 162.9 | 153.3 | 1.06 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 119.3 | 103.6 | 1.15 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 5,682.3 | 2,372.8 | 2.39 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,437.9 | 1,212.9 | 1.19 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,523.5 | 757.2 | 2.01 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 6,423.6 | 3,166.7 | 2.03 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 6,616.0 | 3,516.5 | 1.88 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 4,090.1 | 1,992.3 | 2.05 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 3,111.7 | 1,413.0 | 2.20 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 165.4 | 144.3 | 1.15 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 116.9 | 102.0 | 1.15 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,531.8 | 1,624.4 | 2.17 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 1,430.7 | 1,148.8 | 1.25 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,224.0 | 614.3 | 1.99 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,265.8 | 2,373.7 | 1.80 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,480.5 | 2,646.5 | 1.69 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,815.9 | 1,438.0 | 1.96 |
| reconvergent | 100000 | critical | 0.01% | parallel_hybrid | 3,034.9 | 1,585.9 | 1.91 |
| reconvergent | 100000 | distributed | 0.01% | parallel_hybrid | 173.6 | 144.9 | 1.20 |
| reconvergent | 100000 | localized | 0.01% | parallel_hybrid | 118.2 | 100.0 | 1.18 |
| reconvergent | 100000 | critical | 0.1% | parallel_hybrid | 3,543.6 | 1,652.3 | 2.14 |
| reconvergent | 100000 | distributed | 0.1% | parallel_hybrid | 2,033.0 | 1,139.9 | 1.78 |
| reconvergent | 100000 | localized | 0.1% | parallel_hybrid | 1,490.0 | 604.7 | 2.46 |
| reconvergent | 100000 | critical | 1% | parallel_hybrid | 4,304.9 | 2,364.5 | 1.82 |
| reconvergent | 100000 | distributed | 1% | parallel_hybrid | 4,448.9 | 2,673.8 | 1.66 |
| reconvergent | 100000 | localized | 1% | parallel_hybrid | 2,789.6 | 1,451.2 | 1.92 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 84,852.7 | 15,647.5 | 5.42 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 82,722.8 | 15,709.3 | 5.27 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 82,905.3 | 15,706.3 | 5.28 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 84,592.2 | 16,057.9 | 5.27 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 83,799.0 | 15,695.4 | 5.34 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 82,463.3 | 15,544.0 | 5.31 |
| reconvergent | 1000000 | critical | 1% | full recompute | 83,649.8 | 15,699.1 | 5.33 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 83,571.7 | 15,599.0 | 5.36 |
| reconvergent | 1000000 | localized | 1% | full recompute | 83,011.6 | 15,713.1 | 5.28 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 48,676.8 | 9,152.5 | 5.32 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 48,297.3 | 9,117.6 | 5.30 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 48,704.2 | 9,041.9 | 5.39 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 48,155.1 | 9,090.8 | 5.30 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 48,704.6 | 9,080.3 | 5.36 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 48,261.0 | 9,118.0 | 5.29 |
| reconvergent | 1000000 | critical | 1% | full recompute | 48,578.0 | 9,030.5 | 5.38 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 48,926.5 | 9,100.5 | 5.38 |
| reconvergent | 1000000 | localized | 1% | full recompute | 48,920.0 | 9,082.3 | 5.39 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 41,449.6 | 7,371.2 | 5.62 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 41,527.1 | 7,352.7 | 5.65 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 41,448.6 | 7,348.0 | 5.64 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 41,319.4 | 7,380.0 | 5.60 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 41,651.7 | 7,361.6 | 5.66 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 41,399.2 | 7,367.8 | 5.62 |
| reconvergent | 1000000 | critical | 1% | full recompute | 41,480.5 | 7,366.6 | 5.63 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 41,570.1 | 7,371.6 | 5.64 |
| reconvergent | 1000000 | localized | 1% | full recompute | 41,631.5 | 7,346.0 | 5.67 |
| reconvergent | 1000000 | critical | 0.01% | full recompute | 154,084.2 | 32,665.1 | 4.72 |
| reconvergent | 1000000 | distributed | 0.01% | full recompute | 154,082.8 | 32,674.1 | 4.72 |
| reconvergent | 1000000 | localized | 0.01% | full recompute | 153,591.7 | 33,042.8 | 4.65 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 154,470.7 | 32,593.9 | 4.74 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 153,871.6 | 32,984.4 | 4.66 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 153,561.2 | 32,930.9 | 4.66 |
| reconvergent | 1000000 | critical | 1% | full recompute | 154,392.2 | 32,601.7 | 4.74 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 153,412.9 | 33,153.2 | 4.63 |
| reconvergent | 1000000 | localized | 1% | full recompute | 154,187.8 | 32,642.7 | 4.72 |
| reconvergent | 1000000 | critical | 0.01% | hybrid_buckets | 199,991.5 | 43,286.3 | 4.62 |
| reconvergent | 1000000 | distributed | 0.01% | hybrid_buckets | 2,640.4 | 1,827.7 | 1.44 |
| reconvergent | 1000000 | localized | 0.01% | hybrid_buckets | 3,863.2 | 1,937.2 | 1.99 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets | 223,126.9 | 45,821.8 | 4.87 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets | 110,137.9 | 32,918.9 | 3.35 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets | 33,203.8 | 13,655.8 | 2.43 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets | 248,311.5 | 59,288.1 | 4.19 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets | 240,722.2 | 69,034.2 | 3.49 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets | 152,771.1 | 43,397.4 | 3.52 |
| reconvergent | 1000000 | critical | 0.01% | level_buckets | 446,568.9 | 122,705.8 | 3.64 |
| reconvergent | 1000000 | distributed | 0.01% | level_buckets | 2,640.5 | 1,819.9 | 1.45 |
| reconvergent | 1000000 | localized | 0.01% | level_buckets | 3,890.9 | 1,927.7 | 2.02 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 635,693.0 | 161,974.4 | 3.92 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 116,607.1 | 40,158.5 | 2.90 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 33,162.4 | 13,667.2 | 2.43 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 732,458.7 | 191,926.7 | 3.82 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 560,675.6 | 168,709.5 | 3.32 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 295,884.9 | 90,733.1 | 3.26 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 271,324.8 | 96,786.9 | 2.80 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,647.4 | 1,815.0 | 1.46 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,216.2 | 1,748.0 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 345,270.8 | 122,893.4 | 2.81 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 82,237.8 | 33,281.1 | 2.47 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 24,329.6 | 11,534.9 | 2.11 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 385,609.4 | 146,900.1 | 2.62 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 335,288.2 | 132,296.0 | 2.53 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 182,069.2 | 73,665.7 | 2.47 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 162,049.0 | 72,523.5 | 2.23 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,652.4 | 1,814.3 | 1.46 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,269.9 | 1,778.4 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 198,954.9 | 87,568.6 | 2.27 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 54,997.1 | 25,832.4 | 2.13 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 17,306.5 | 9,364.5 | 1.85 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 229,577.2 | 107,833.7 | 2.13 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 207,167.5 | 102,039.3 | 2.03 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 118,537.3 | 57,415.7 | 2.06 |
| reconvergent | 1000000 | critical | 0.01% | parallel_buckets | 121,757.3 | 67,374.2 | 1.81 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_buckets | 2,656.7 | 1,811.5 | 1.47 |
| reconvergent | 1000000 | localized | 0.01% | parallel_buckets | 3,224.1 | 1,759.2 | 1.83 |
| reconvergent | 1000000 | critical | 0.1% | parallel_buckets | 149,584.5 | 83,547.9 | 1.79 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_buckets | 43,503.2 | 23,858.8 | 1.82 |
| reconvergent | 1000000 | localized | 0.1% | parallel_buckets | 15,348.3 | 8,845.1 | 1.74 |
| reconvergent | 1000000 | critical | 1% | parallel_buckets | 176,207.5 | 104,188.1 | 1.69 |
| reconvergent | 1000000 | distributed | 1% | parallel_buckets | 159,127.5 | 95,390.7 | 1.67 |
| reconvergent | 1000000 | localized | 1% | parallel_buckets | 91,024.4 | 54,295.4 | 1.68 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 111,647.9 | 25,022.2 | 4.46 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,662.3 | 1,806.8 | 1.47 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,217.1 | 1,747.0 | 1.84 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 124,824.0 | 26,614.7 | 4.69 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 72,917.0 | 24,706.9 | 2.95 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 24,623.8 | 11,640.4 | 2.12 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 145,633.9 | 40,627.8 | 3.58 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 141,599.6 | 46,213.9 | 3.06 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 92,012.5 | 29,780.3 | 3.09 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 66,432.5 | 14,940.6 | 4.45 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,631.6 | 1,808.8 | 1.45 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,236.9 | 1,750.6 | 1.85 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 73,466.6 | 16,357.6 | 4.49 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 48,819.1 | 18,794.3 | 2.60 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 17,533.4 | 9,175.5 | 1.91 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 92,110.0 | 30,802.8 | 2.99 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 90,228.0 | 33,802.1 | 2.67 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 61,060.4 | 22,480.2 | 2.72 |
| reconvergent | 1000000 | critical | 0.01% | parallel_hybrid | 55,373.5 | 11,907.6 | 4.65 |
| reconvergent | 1000000 | distributed | 0.01% | parallel_hybrid | 2,650.4 | 1,849.9 | 1.43 |
| reconvergent | 1000000 | localized | 0.01% | parallel_hybrid | 3,243.6 | 1,744.6 | 1.86 |
| reconvergent | 1000000 | critical | 0.1% | parallel_hybrid | 61,331.4 | 13,190.5 | 4.65 |
| reconvergent | 1000000 | distributed | 0.1% | parallel_hybrid | 40,674.6 | 16,995.3 | 2.39 |
| reconvergent | 1000000 | localized | 0.1% | parallel_hybrid | 15,282.8 | 8,754.3 | 1.75 |
| reconvergent | 1000000 | critical | 1% | parallel_hybrid | 78,768.5 | 27,707.5 | 2.84 |
| reconvergent | 1000000 | distributed | 1% | parallel_hybrid | 78,453.5 | 30,119.2 | 2.60 |
| reconvergent | 1000000 | localized | 1% | parallel_hybrid | 53,770.9 | 20,067.5 | 2.68 |

## Experiment G — parallel incremental update

parallel_buckets on a spin-barrier pool. vs serial = level_buckets / parallel_buckets; vs best full = fastest full recompute (serial, or parallel at the same thread count) / parallel_buckets (> 1: updating incrementally is faster than recomputing everything).

| topology | nodes | repr | dist | ratio | evaluated | threads | level_buckets µs | parallel_buckets µs | best full µs | vs serial | vs best full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 106506 | 2 | 12,416.6 | 7,555.7 | 3,434.4 | 1.64 | 0.45 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 4 | 12,416.6 | 4,505.5 | 2,022.9 | 2.76 | 0.45 |
| layered | 100000 | csr | critical | 0.01% | 106506 | 6 | 12,416.6 | 4,579.6 | 2,048.8 | 2.71 | 0.45 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 2 | 19,432.7 | 11,314.2 | 3,412.9 | 1.72 | 0.30 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 4 | 19,432.7 | 6,680.1 | 2,015.0 | 2.91 | 0.30 |
| layered | 100000 | csr | critical | 0.1% | 168444 | 6 | 19,432.7 | 6,694.1 | 2,025.8 | 2.90 | 0.30 |
| layered | 100000 | csr | critical | 1% | 188588 | 2 | 22,429.2 | 13,159.2 | 3,442.2 | 1.70 | 0.26 |
| layered | 100000 | csr | critical | 1% | 188588 | 4 | 22,429.2 | 7,901.9 | 2,016.8 | 2.84 | 0.26 |
| layered | 100000 | csr | critical | 1% | 188588 | 6 | 22,429.2 | 8,004.0 | 2,054.4 | 2.80 | 0.26 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 2 | 92.27 | 91.96 | 3,391.1 | 1.00 | 36.88 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 4 | 92.27 | 92.61 | 2,072.2 | 1.00 | 22.38 |
| layered | 100000 | csr | distributed | 0.01% | 556 | 6 | 92.27 | 92.66 | 2,061.4 | 1.00 | 22.25 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 2 | 2,479.6 | 2,194.9 | 3,421.2 | 1.13 | 1.56 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 4 | 2,479.6 | 2,098.1 | 2,044.9 | 1.18 | 0.97 |
| layered | 100000 | csr | distributed | 0.1% | 24583 | 6 | 2,479.6 | 2,094.9 | 2,051.6 | 1.18 | 0.98 |
| layered | 100000 | csr | distributed | 1% | 145196 | 2 | 16,751.4 | 10,361.2 | 3,364.6 | 1.62 | 0.32 |
| layered | 100000 | csr | distributed | 1% | 145196 | 4 | 16,751.4 | 7,042.5 | 2,040.7 | 2.38 | 0.29 |
| layered | 100000 | csr | distributed | 1% | 145196 | 6 | 16,751.4 | 7,221.1 | 2,050.0 | 2.32 | 0.28 |
| layered | 100000 | csr | localized | 0.01% | 668 | 2 | 98.16 | 97.31 | 3,429.6 | 1.01 | 35.25 |
| layered | 100000 | csr | localized | 0.01% | 668 | 4 | 98.16 | 98.72 | 2,050.8 | 0.99 | 20.77 |
| layered | 100000 | csr | localized | 0.01% | 668 | 6 | 98.16 | 99.78 | 2,057.5 | 0.98 | 20.62 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 2 | 808.9 | 735.6 | 3,458.3 | 1.10 | 4.70 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 4 | 808.9 | 740.4 | 2,045.3 | 1.09 | 2.76 |
| layered | 100000 | csr | localized | 0.1% | 6817 | 6 | 808.9 | 743.2 | 2,065.3 | 1.09 | 2.78 |
| layered | 100000 | csr | localized | 1% | 76011 | 2 | 9,702.6 | 5,966.2 | 3,385.6 | 1.63 | 0.57 |
| layered | 100000 | csr | localized | 1% | 76011 | 4 | 9,702.6 | 3,978.1 | 2,036.3 | 2.44 | 0.51 |
| layered | 100000 | csr | localized | 1% | 76011 | 6 | 9,702.6 | 4,409.2 | 2,076.9 | 2.20 | 0.47 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 2 | 6,164.4 | 6,061.1 | 1,732.4 | 1.02 | 0.29 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 4 | 6,164.4 | 5,228.0 | 1,368.0 | 1.18 | 0.26 |
| layered | 100000 | csr_level | critical | 0.01% | 106506 | 6 | 6,164.4 | 5,273.5 | 1,375.1 | 1.17 | 0.26 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 2 | 9,812.2 | 9,272.2 | 1,725.6 | 1.06 | 0.19 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 4 | 9,812.2 | 8,106.9 | 1,369.9 | 1.21 | 0.17 |
| layered | 100000 | csr_level | critical | 0.1% | 168444 | 6 | 9,812.2 | 8,184.8 | 1,391.0 | 1.20 | 0.17 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 2 | 11,316.6 | 11,149.9 | 1,735.2 | 1.01 | 0.16 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 4 | 11,316.6 | 9,896.2 | 1,367.8 | 1.14 | 0.14 |
| layered | 100000 | csr_level | critical | 1% | 188588 | 6 | 11,316.6 | 9,978.4 | 1,380.2 | 1.13 | 0.14 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 2 | 97.96 | 103.6 | 1,750.7 | 0.95 | 16.90 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 4 | 97.96 | 103.2 | 1,378.5 | 0.95 | 13.36 |
| layered | 100000 | csr_level | distributed | 0.01% | 556 | 6 | 97.96 | 102.1 | 1,385.6 | 0.96 | 13.57 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 2 | 1,700.9 | 1,728.1 | 1,757.6 | 0.98 | 1.02 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 4 | 1,700.9 | 1,703.4 | 1,383.3 | 1.00 | 0.81 |
| layered | 100000 | csr_level | distributed | 0.1% | 24583 | 6 | 1,700.9 | 1,691.1 | 1,377.3 | 1.01 | 0.81 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 2 | 9,347.0 | 8,527.4 | 1,730.1 | 1.10 | 0.20 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 4 | 9,347.0 | 7,287.7 | 1,375.5 | 1.28 | 0.19 |
| layered | 100000 | csr_level | distributed | 1% | 145196 | 6 | 9,347.0 | 7,442.2 | 1,384.9 | 1.26 | 0.19 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 2 | 86.55 | 92.88 | 1,741.3 | 0.93 | 18.75 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 4 | 86.55 | 91.88 | 1,383.5 | 0.94 | 15.06 |
| layered | 100000 | csr_level | localized | 0.01% | 668 | 6 | 86.55 | 91.28 | 1,379.3 | 0.95 | 15.11 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 2 | 555.4 | 526.3 | 1,746.3 | 1.06 | 3.32 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 4 | 555.4 | 519.2 | 1,378.3 | 1.07 | 2.65 |
| layered | 100000 | csr_level | localized | 0.1% | 6817 | 6 | 555.4 | 539.5 | 1,391.6 | 1.03 | 2.58 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 2 | 4,938.5 | 4,473.3 | 1,750.1 | 1.10 | 0.39 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 4 | 4,938.5 | 3,798.3 | 1,377.2 | 1.30 | 0.36 |
| layered | 100000 | csr_level | localized | 1% | 76011 | 6 | 4,938.5 | 3,842.1 | 1,382.2 | 1.29 | 0.36 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 2 | 498,082.0 | 200,096.9 | 81,927.2 | 2.49 | 0.41 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 4 | 498,082.0 | 113,129.8 | 48,206.9 | 4.40 | 0.43 |
| layered | 1000000 | csr | critical | 0.01% | 1378044 | 6 | 498,082.0 | 85,864.0 | 41,650.6 | 5.80 | 0.49 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 2 | 640,693.5 | 250,201.1 | 83,058.0 | 2.56 | 0.33 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 4 | 640,693.5 | 141,127.6 | 47,808.4 | 4.54 | 0.34 |
| layered | 1000000 | csr | critical | 0.1% | 1712759 | 6 | 640,693.5 | 109,205.5 | 41,661.1 | 5.87 | 0.38 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 2 | 724,288.8 | 287,136.1 | 82,666.6 | 2.52 | 0.29 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 4 | 724,288.8 | 170,494.5 | 48,285.8 | 4.25 | 0.28 |
| layered | 1000000 | csr | critical | 1% | 1901230 | 6 | 724,288.8 | 135,435.6 | 41,599.9 | 5.35 | 0.31 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 2 | 7,203.8 | 5,933.2 | 82,452.7 | 1.21 | 13.90 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 4 | 7,203.8 | 5,822.3 | 47,983.7 | 1.24 | 8.24 |
| layered | 1000000 | csr | distributed | 0.01% | 22904 | 6 | 7,203.8 | 5,800.4 | 41,723.5 | 1.24 | 7.19 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 2 | 72,114.1 | 31,161.7 | 81,884.8 | 2.31 | 2.63 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 4 | 72,114.1 | 19,518.4 | 48,271.9 | 3.69 | 2.47 |
| layered | 1000000 | csr | distributed | 0.1% | 240570 | 6 | 72,114.1 | 16,695.6 | 41,675.3 | 4.32 | 2.50 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 2 | 575,771.7 | 248,878.8 | 83,047.6 | 2.31 | 0.33 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 4 | 575,771.7 | 147,480.1 | 48,074.5 | 3.90 | 0.33 |
| layered | 1000000 | csr | distributed | 1% | 1605092 | 6 | 575,771.7 | 115,386.9 | 41,552.2 | 4.99 | 0.36 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 2 | 2,974.7 | 2,136.2 | 82,125.0 | 1.39 | 38.44 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 4 | 2,974.7 | 2,100.5 | 48,374.1 | 1.42 | 23.03 |
| layered | 1000000 | csr | localized | 0.01% | 9118 | 6 | 2,974.7 | 2,117.1 | 41,597.6 | 1.41 | 19.65 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 2 | 41,387.2 | 18,170.9 | 83,745.1 | 2.28 | 4.61 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 4 | 41,387.2 | 11,655.7 | 48,170.3 | 3.55 | 4.13 |
| layered | 1000000 | csr | localized | 0.1% | 132671 | 6 | 41,387.2 | 9,650.7 | 41,707.2 | 4.29 | 4.32 |
| layered | 1000000 | csr | localized | 1% | 936536 | 2 | 340,948.9 | 151,119.3 | 82,570.1 | 2.26 | 0.55 |
| layered | 1000000 | csr | localized | 1% | 936536 | 4 | 340,948.9 | 92,393.8 | 47,902.3 | 3.69 | 0.52 |
| layered | 1000000 | csr | localized | 1% | 936536 | 6 | 340,948.9 | 72,709.2 | 41,564.3 | 4.69 | 0.57 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 2 | 125,124.0 | 74,419.4 | 14,275.9 | 1.68 | 0.19 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 4 | 125,124.0 | 45,414.7 | 8,577.2 | 2.76 | 0.19 |
| layered | 1000000 | csr_level | critical | 0.01% | 1378044 | 6 | 125,124.0 | 41,993.4 | 6,979.3 | 2.98 | 0.17 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 2 | 148,440.9 | 91,056.9 | 14,309.3 | 1.63 | 0.16 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 4 | 148,440.9 | 56,181.4 | 8,557.3 | 2.64 | 0.15 |
| layered | 1000000 | csr_level | critical | 0.1% | 1712759 | 6 | 148,440.9 | 53,589.3 | 7,010.1 | 2.77 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 2 | 176,637.4 | 113,806.4 | 14,256.8 | 1.55 | 0.13 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 4 | 176,637.4 | 76,283.7 | 8,558.0 | 2.32 | 0.11 |
| layered | 1000000 | csr_level | critical | 1% | 1901230 | 6 | 176,637.4 | 74,606.6 | 6,990.5 | 2.37 | 0.09 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 2 | 3,969.0 | 3,577.2 | 14,299.6 | 1.11 | 4.00 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 4 | 3,969.0 | 3,513.7 | 8,556.6 | 1.13 | 2.44 |
| layered | 1000000 | csr_level | distributed | 0.01% | 22904 | 6 | 3,969.0 | 3,507.7 | 6,966.8 | 1.13 | 1.99 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 2 | 28,145.0 | 17,584.6 | 14,207.7 | 1.60 | 0.81 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 4 | 28,145.0 | 12,082.2 | 8,576.9 | 2.33 | 0.71 |
| layered | 1000000 | csr_level | distributed | 0.1% | 240570 | 6 | 28,145.0 | 10,716.1 | 7,000.1 | 2.63 | 0.65 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 2 | 162,417.0 | 103,609.5 | 14,301.1 | 1.57 | 0.14 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 4 | 162,417.0 | 69,851.3 | 8,569.4 | 2.33 | 0.12 |
| layered | 1000000 | csr_level | distributed | 1% | 1605092 | 6 | 162,417.0 | 66,732.2 | 6,989.9 | 2.43 | 0.10 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 2 | 1,485.6 | 1,205.0 | 14,284.6 | 1.23 | 11.85 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 4 | 1,485.6 | 1,194.5 | 8,529.0 | 1.24 | 7.14 |
| layered | 1000000 | csr_level | localized | 0.01% | 9118 | 6 | 1,485.6 | 1,197.7 | 6,971.7 | 1.24 | 5.82 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 2 | 14,870.7 | 9,594.2 | 14,363.2 | 1.55 | 1.50 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 4 | 14,870.7 | 6,548.9 | 8,565.7 | 2.27 | 1.31 |
| layered | 1000000 | csr_level | localized | 0.1% | 132671 | 6 | 14,870.7 | 5,684.4 | 6,980.8 | 2.62 | 1.23 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 2 | 96,100.7 | 61,927.5 | 14,244.2 | 1.55 | 0.23 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 4 | 96,100.7 | 41,088.8 | 8,581.8 | 2.34 | 0.21 |
| layered | 1000000 | csr_level | localized | 1% | 936536 | 6 | 96,100.7 | 39,175.4 | 6,979.6 | 2.45 | 0.18 |
| random | 100000 | csr | critical | 0.01% | 102974 | 2 | 12,444.7 | 10,331.5 | 3,840.7 | 1.20 | 0.37 |
| random | 100000 | csr | critical | 0.01% | 102974 | 4 | 12,444.7 | 7,538.3 | 2,410.0 | 1.65 | 0.32 |
| random | 100000 | csr | critical | 0.01% | 102974 | 6 | 12,444.7 | 6,934.9 | 1,993.1 | 1.79 | 0.29 |
| random | 100000 | csr | critical | 0.1% | 109518 | 2 | 13,699.7 | 11,037.1 | 3,878.0 | 1.24 | 0.35 |
| random | 100000 | csr | critical | 0.1% | 109518 | 4 | 13,699.7 | 8,420.1 | 2,394.8 | 1.63 | 0.28 |
| random | 100000 | csr | critical | 0.1% | 109518 | 6 | 13,699.7 | 7,889.7 | 2,003.6 | 1.74 | 0.25 |
| random | 100000 | csr | critical | 1% | 131247 | 2 | 16,947.8 | 13,732.1 | 3,829.7 | 1.23 | 0.28 |
| random | 100000 | csr | critical | 1% | 131247 | 4 | 16,947.8 | 10,524.8 | 2,401.5 | 1.61 | 0.23 |
| random | 100000 | csr | critical | 1% | 131247 | 6 | 16,947.8 | 9,539.9 | 1,992.7 | 1.78 | 0.21 |
| random | 100000 | csr | distributed | 0.01% | 182 | 2 | 46.37 | 47.42 | 3,855.3 | 0.98 | 81.30 |
| random | 100000 | csr | distributed | 0.01% | 182 | 4 | 46.37 | 47.91 | 2,434.0 | 0.97 | 50.80 |
| random | 100000 | csr | distributed | 0.01% | 182 | 6 | 46.37 | 63.84 | 2,054.9 | 0.73 | 32.19 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 2 | 907.5 | 915.0 | 3,816.2 | 0.99 | 4.17 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 4 | 907.5 | 931.2 | 2,447.9 | 0.97 | 2.63 |
| random | 100000 | csr | distributed | 0.1% | 6419 | 6 | 907.5 | 926.7 | 2,036.9 | 0.98 | 2.20 |
| random | 100000 | csr | distributed | 1% | 77330 | 2 | 10,084.7 | 8,436.4 | 3,888.1 | 1.20 | 0.46 |
| random | 100000 | csr | distributed | 1% | 77330 | 4 | 10,084.7 | 7,002.7 | 2,408.4 | 1.44 | 0.34 |
| random | 100000 | csr | distributed | 1% | 77330 | 6 | 10,084.7 | 6,906.7 | 2,011.8 | 1.46 | 0.29 |
| random | 100000 | csr | localized | 0.01% | 2133 | 2 | 273.6 | 270.7 | 3,918.0 | 1.01 | 14.47 |
| random | 100000 | csr | localized | 0.01% | 2133 | 4 | 273.6 | 276.5 | 2,452.1 | 0.99 | 8.87 |
| random | 100000 | csr | localized | 0.01% | 2133 | 6 | 273.6 | 273.6 | 2,046.4 | 1.00 | 7.48 |
| random | 100000 | csr | localized | 0.1% | 4293 | 2 | 656.5 | 668.7 | 3,937.7 | 0.98 | 5.89 |
| random | 100000 | csr | localized | 0.1% | 4293 | 4 | 656.5 | 673.4 | 2,450.3 | 0.97 | 3.64 |
| random | 100000 | csr | localized | 0.1% | 4293 | 6 | 656.5 | 661.8 | 2,046.7 | 0.99 | 3.09 |
| random | 100000 | csr | localized | 1% | 52087 | 2 | 6,105.0 | 5,639.9 | 3,865.0 | 1.08 | 0.69 |
| random | 100000 | csr | localized | 1% | 52087 | 4 | 6,105.0 | 4,954.3 | 2,387.7 | 1.23 | 0.48 |
| random | 100000 | csr | localized | 1% | 52087 | 6 | 6,105.0 | 4,713.2 | 1,969.8 | 1.30 | 0.42 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 2 | 9,247.1 | 8,121.7 | 2,058.9 | 1.14 | 0.25 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 4 | 9,247.1 | 6,508.7 | 1,232.5 | 1.42 | 0.19 |
| random | 100000 | csr_level | critical | 0.01% | 102974 | 6 | 9,247.1 | 6,520.9 | 986.6 | 1.42 | 0.15 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 2 | 10,044.7 | 8,706.2 | 2,037.3 | 1.15 | 0.23 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 4 | 10,044.7 | 7,100.4 | 1,221.5 | 1.41 | 0.17 |
| random | 100000 | csr_level | critical | 0.1% | 109518 | 6 | 10,044.7 | 6,700.2 | 967.4 | 1.50 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 2 | 12,670.6 | 10,636.2 | 2,042.9 | 1.19 | 0.19 |
| random | 100000 | csr_level | critical | 1% | 131247 | 4 | 12,670.6 | 8,741.1 | 1,212.7 | 1.45 | 0.14 |
| random | 100000 | csr_level | critical | 1% | 131247 | 6 | 12,670.6 | 8,242.8 | 962.7 | 1.54 | 0.12 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 2 | 50.11 | 50.85 | 2,060.9 | 0.99 | 40.53 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 4 | 50.11 | 50.68 | 1,221.0 | 0.99 | 24.09 |
| random | 100000 | csr_level | distributed | 0.01% | 182 | 6 | 50.11 | 50.48 | 972.8 | 0.99 | 19.27 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 2 | 1,032.2 | 907.3 | 2,081.1 | 1.14 | 2.29 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 4 | 1,032.2 | 900.1 | 1,223.6 | 1.15 | 1.36 |
| random | 100000 | csr_level | distributed | 0.1% | 6419 | 6 | 1,032.2 | 888.6 | 973.7 | 1.16 | 1.10 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 2 | 7,962.0 | 6,844.0 | 2,045.1 | 1.16 | 0.30 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 4 | 7,962.0 | 5,739.7 | 1,231.0 | 1.39 | 0.21 |
| random | 100000 | csr_level | distributed | 1% | 77330 | 6 | 7,962.0 | 5,446.3 | 970.8 | 1.46 | 0.18 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 2 | 233.4 | 236.8 | 2,051.5 | 0.99 | 8.66 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 4 | 233.4 | 242.1 | 1,228.5 | 0.96 | 5.07 |
| random | 100000 | csr_level | localized | 0.01% | 2133 | 6 | 233.4 | 238.3 | 969.2 | 0.98 | 4.07 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 2 | 595.1 | 600.7 | 2,072.0 | 0.99 | 3.45 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 4 | 595.1 | 604.2 | 1,223.3 | 0.98 | 2.02 |
| random | 100000 | csr_level | localized | 0.1% | 4293 | 6 | 595.1 | 681.6 | 979.2 | 0.87 | 1.44 |
| random | 100000 | csr_level | localized | 1% | 52087 | 2 | 5,187.7 | 4,627.9 | 2,059.8 | 1.12 | 0.45 |
| random | 100000 | csr_level | localized | 1% | 52087 | 4 | 5,187.7 | 4,077.4 | 1,242.3 | 1.27 | 0.30 |
| random | 100000 | csr_level | localized | 1% | 52087 | 6 | 5,187.7 | 4,326.5 | 981.4 | 1.20 | 0.23 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 2 | 352,722.7 | 220,066.0 | 94,235.1 | 1.60 | 0.43 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 4 | 352,722.7 | 133,200.4 | 54,262.4 | 2.65 | 0.41 |
| random | 1000000 | csr | critical | 0.01% | 1022760 | 6 | 352,722.7 | 107,158.4 | 46,432.3 | 3.29 | 0.43 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 2 | 393,044.7 | 244,956.0 | 93,014.0 | 1.60 | 0.38 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 4 | 393,044.7 | 148,682.7 | 54,271.5 | 2.64 | 0.37 |
| random | 1000000 | csr | critical | 0.1% | 1112611 | 6 | 393,044.7 | 117,483.2 | 46,346.4 | 3.35 | 0.39 |
| random | 1000000 | csr | critical | 1% | 1338564 | 2 | 477,837.8 | 302,354.9 | 92,536.9 | 1.58 | 0.31 |
| random | 1000000 | csr | critical | 1% | 1338564 | 4 | 477,837.8 | 187,716.6 | 54,164.6 | 2.55 | 0.29 |
| random | 1000000 | csr | critical | 1% | 1338564 | 6 | 477,837.8 | 152,395.3 | 46,412.5 | 3.14 | 0.30 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 2 | 2,144.3 | 2,137.3 | 92,330.4 | 1.00 | 43.20 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 4 | 2,144.3 | 2,132.8 | 54,130.5 | 1.01 | 25.38 |
| random | 1000000 | csr | distributed | 0.01% | 5699 | 6 | 2,144.3 | 2,134.0 | 46,526.6 | 1.00 | 21.80 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 2 | 54,447.1 | 41,032.2 | 91,660.7 | 1.33 | 2.23 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 4 | 54,447.1 | 32,407.4 | 54,099.6 | 1.68 | 1.67 |
| random | 1000000 | csr | distributed | 0.1% | 181814 | 6 | 54,447.1 | 28,120.4 | 46,335.7 | 1.94 | 1.65 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 2 | 363,181.0 | 227,928.3 | 93,800.6 | 1.59 | 0.41 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 4 | 363,181.0 | 147,182.2 | 54,378.9 | 2.47 | 0.37 |
| random | 1000000 | csr | distributed | 1% | 1030288 | 6 | 363,181.0 | 117,132.9 | 46,415.0 | 3.10 | 0.40 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 2 | 1,251.6 | 1,220.9 | 93,066.0 | 1.03 | 76.23 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 4 | 1,251.6 | 1,220.4 | 54,308.3 | 1.03 | 44.50 |
| random | 1000000 | csr | localized | 0.01% | 2694 | 6 | 1,251.6 | 1,242.4 | 46,459.0 | 1.01 | 37.39 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 2 | 20,211.3 | 15,966.3 | 92,904.5 | 1.27 | 5.82 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 4 | 20,211.3 | 14,392.7 | 54,422.8 | 1.40 | 3.78 |
| random | 1000000 | csr | localized | 0.1% | 58534 | 6 | 20,211.3 | 13,514.8 | 46,345.8 | 1.50 | 3.43 |
| random | 1000000 | csr | localized | 1% | 1049201 | 2 | 365,567.5 | 234,525.0 | 92,054.4 | 1.56 | 0.39 |
| random | 1000000 | csr | localized | 1% | 1049201 | 4 | 365,567.5 | 148,313.6 | 54,316.6 | 2.46 | 0.37 |
| random | 1000000 | csr | localized | 1% | 1049201 | 6 | 365,567.5 | 121,052.9 | 46,328.3 | 3.02 | 0.38 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 2 | 128,560.8 | 101,582.9 | 21,567.2 | 1.27 | 0.21 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 4 | 128,560.8 | 68,155.1 | 11,990.2 | 1.89 | 0.18 |
| random | 1000000 | csr_level | critical | 0.01% | 1022760 | 6 | 128,560.8 | 57,895.1 | 8,931.1 | 2.22 | 0.15 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 2 | 145,465.1 | 114,726.5 | 22,014.0 | 1.27 | 0.19 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 4 | 145,465.1 | 77,556.4 | 12,109.2 | 1.88 | 0.16 |
| random | 1000000 | csr_level | critical | 0.1% | 1112611 | 6 | 145,465.1 | 64,569.1 | 8,971.7 | 2.25 | 0.14 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 2 | 191,457.0 | 152,901.1 | 21,710.2 | 1.25 | 0.14 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 4 | 191,457.0 | 104,981.3 | 12,068.3 | 1.82 | 0.11 |
| random | 1000000 | csr_level | critical | 1% | 1338564 | 6 | 191,457.0 | 89,792.7 | 8,927.1 | 2.13 | 0.10 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 2 | 1,620.2 | 1,624.9 | 21,597.4 | 1.00 | 13.29 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 4 | 1,620.2 | 1,617.6 | 11,977.6 | 1.00 | 7.40 |
| random | 1000000 | csr_level | distributed | 0.01% | 5699 | 6 | 1,620.2 | 1,617.1 | 8,933.6 | 1.00 | 5.52 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 2 | 27,200.2 | 21,792.5 | 21,854.5 | 1.25 | 1.00 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 4 | 27,200.2 | 17,822.5 | 11,967.2 | 1.53 | 0.67 |
| random | 1000000 | csr_level | distributed | 0.1% | 181814 | 6 | 27,200.2 | 16,394.7 | 8,959.1 | 1.66 | 0.55 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 2 | 157,003.3 | 120,331.2 | 21,603.2 | 1.30 | 0.18 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 4 | 157,003.3 | 87,097.2 | 11,985.1 | 1.80 | 0.14 |
| random | 1000000 | csr_level | distributed | 1% | 1030288 | 6 | 157,003.3 | 74,023.3 | 8,964.3 | 2.12 | 0.12 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 2 | 975.3 | 960.5 | 21,600.5 | 1.02 | 22.49 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 4 | 975.3 | 963.3 | 12,002.5 | 1.01 | 12.46 |
| random | 1000000 | csr_level | localized | 0.01% | 2694 | 6 | 975.3 | 967.4 | 8,968.5 | 1.01 | 9.27 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 2 | 11,773.9 | 9,673.4 | 21,696.9 | 1.22 | 2.24 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 4 | 11,773.9 | 8,718.4 | 12,052.2 | 1.35 | 1.38 |
| random | 1000000 | csr_level | localized | 0.1% | 58534 | 6 | 11,773.9 | 8,450.9 | 8,956.6 | 1.39 | 1.06 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 2 | 146,524.2 | 115,634.3 | 21,563.9 | 1.27 | 0.19 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 4 | 146,524.2 | 82,991.3 | 12,006.0 | 1.77 | 0.14 |
| random | 1000000 | csr_level | localized | 1% | 1049201 | 6 | 146,524.2 | 72,026.9 | 8,937.0 | 2.03 | 0.12 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 2 | 16,608.1 | 13,234.7 | 3,374.3 | 1.25 | 0.25 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 4 | 16,608.1 | 9,178.1 | 2,046.5 | 1.81 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.01% | 136503 | 6 | 16,608.1 | 9,236.7 | 2,029.8 | 1.80 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 2 | 20,189.2 | 15,990.2 | 3,460.2 | 1.26 | 0.22 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 4 | 20,189.2 | 11,010.7 | 2,030.0 | 1.83 | 0.18 |
| reconvergent | 100000 | csr | critical | 0.1% | 168334 | 6 | 20,189.2 | 10,965.9 | 2,045.0 | 1.84 | 0.19 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 2 | 22,547.1 | 17,555.3 | 3,369.3 | 1.28 | 0.19 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 4 | 22,547.1 | 11,961.0 | 2,022.1 | 1.89 | 0.17 |
| reconvergent | 100000 | csr | critical | 1% | 188266 | 6 | 22,547.1 | 12,011.5 | 2,035.5 | 1.88 | 0.17 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 2 | 165.7 | 166.0 | 3,521.4 | 1.00 | 21.21 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 4 | 165.7 | 164.6 | 2,071.3 | 1.01 | 12.58 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1107 | 6 | 165.7 | 165.4 | 2,079.7 | 1.00 | 12.57 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 2 | 1,460.1 | 1,437.2 | 3,497.5 | 1.02 | 2.43 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 4 | 1,460.1 | 1,435.8 | 2,067.8 | 1.02 | 1.44 |
| reconvergent | 100000 | csr | distributed | 0.1% | 12792 | 6 | 1,460.1 | 1,449.3 | 2,078.8 | 1.01 | 1.43 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 2 | 20,206.8 | 16,004.4 | 3,427.9 | 1.26 | 0.21 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 4 | 20,206.8 | 11,654.6 | 2,050.9 | 1.73 | 0.18 |
| reconvergent | 100000 | csr | distributed | 1% | 161035 | 6 | 20,206.8 | 11,698.2 | 2,043.1 | 1.73 | 0.17 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 2 | 118.1 | 119.4 | 3,507.3 | 0.99 | 29.38 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 4 | 118.1 | 124.6 | 2,055.2 | 0.95 | 16.49 |
| reconvergent | 100000 | csr | localized | 0.01% | 826 | 6 | 118.1 | 120.9 | 2,060.8 | 0.98 | 17.04 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 2 | 1,593.4 | 1,552.2 | 3,481.7 | 1.03 | 2.24 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 4 | 1,593.4 | 1,555.0 | 2,084.1 | 1.02 | 1.34 |
| reconvergent | 100000 | csr | localized | 0.1% | 13527 | 6 | 1,593.4 | 1,570.4 | 2,087.3 | 1.01 | 1.33 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 2 | 9,213.7 | 7,667.4 | 3,476.8 | 1.20 | 0.45 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 4 | 9,213.7 | 6,027.0 | 2,035.2 | 1.53 | 0.34 |
| reconvergent | 100000 | csr | localized | 1% | 69800 | 6 | 9,213.7 | 5,917.1 | 2,041.8 | 1.56 | 0.35 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 2 | 8,801.2 | 9,935.7 | 1,560.3 | 0.89 | 0.16 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 4 | 8,801.2 | 8,463.8 | 1,003.6 | 1.04 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 136503 | 6 | 8,801.2 | 8,507.1 | 999.5 | 1.03 | 0.12 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 2 | 10,837.1 | 12,145.4 | 1,558.7 | 0.89 | 0.13 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 4 | 10,837.1 | 10,210.5 | 994.8 | 1.06 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 168334 | 6 | 10,837.1 | 10,283.8 | 998.8 | 1.05 | 0.10 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 2 | 12,429.6 | 13,868.9 | 1,563.2 | 0.90 | 0.11 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 4 | 12,429.6 | 11,797.7 | 995.6 | 1.05 | 0.08 |
| reconvergent | 100000 | csr_level | critical | 1% | 188266 | 6 | 12,429.6 | 11,817.0 | 1,006.8 | 1.05 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 2 | 156.7 | 154.0 | 1,556.8 | 1.02 | 10.11 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 4 | 156.7 | 155.7 | 995.1 | 1.01 | 6.39 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1107 | 6 | 156.7 | 154.2 | 1,009.8 | 1.02 | 6.55 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 2 | 1,185.6 | 1,192.0 | 1,568.8 | 0.99 | 1.32 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 4 | 1,185.6 | 1,199.6 | 991.7 | 0.99 | 0.83 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 12792 | 6 | 1,185.6 | 1,206.4 | 997.0 | 0.98 | 0.83 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 2 | 11,082.7 | 12,074.1 | 1,538.6 | 0.92 | 0.13 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 4 | 11,082.7 | 10,672.1 | 1,001.9 | 1.04 | 0.09 |
| reconvergent | 100000 | csr_level | distributed | 1% | 161035 | 6 | 11,082.7 | 10,576.4 | 1,002.3 | 1.05 | 0.09 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 2 | 103.6 | 107.7 | 1,558.5 | 0.96 | 14.47 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 4 | 103.6 | 107.5 | 1,005.0 | 0.96 | 9.35 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 826 | 6 | 103.6 | 114.0 | 1,004.7 | 0.91 | 8.82 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 2 | 939.0 | 1,049.0 | 1,557.1 | 0.90 | 1.48 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 4 | 939.0 | 1,037.4 | 999.0 | 0.91 | 0.96 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 13527 | 6 | 939.0 | 1,048.3 | 1,008.2 | 0.90 | 0.96 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 2 | 5,197.9 | 5,789.9 | 1,556.5 | 0.90 | 0.27 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 4 | 5,197.9 | 4,848.6 | 999.7 | 1.07 | 0.21 |
| reconvergent | 100000 | csr_level | localized | 1% | 69800 | 6 | 5,197.9 | 4,876.6 | 1,002.9 | 1.07 | 0.21 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 2 | 446,568.9 | 271,324.8 | 84,852.7 | 1.65 | 0.31 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 4 | 446,568.9 | 162,049.0 | 48,676.8 | 2.76 | 0.30 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1237510 | 6 | 446,568.9 | 121,757.3 | 41,449.6 | 3.67 | 0.34 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 2 | 635,693.0 | 345,270.8 | 84,592.2 | 1.84 | 0.25 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 4 | 635,693.0 | 198,954.9 | 48,155.1 | 3.20 | 0.24 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1648663 | 6 | 635,693.0 | 149,584.5 | 41,319.4 | 4.25 | 0.28 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 2 | 732,458.7 | 385,609.4 | 83,649.8 | 1.90 | 0.22 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 4 | 732,458.7 | 229,577.2 | 48,578.0 | 3.19 | 0.21 |
| reconvergent | 1000000 | csr | critical | 1% | 1877097 | 6 | 732,458.7 | 176,207.5 | 41,480.5 | 4.16 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 2 | 2,640.5 | 2,647.4 | 82,722.8 | 1.00 | 31.25 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 4 | 2,640.5 | 2,652.4 | 48,297.3 | 1.00 | 18.21 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 7687 | 6 | 2,640.5 | 2,656.7 | 41,527.1 | 0.99 | 15.63 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 2 | 116,607.1 | 82,237.8 | 83,799.0 | 1.42 | 1.02 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 4 | 116,607.1 | 54,997.1 | 48,704.6 | 2.12 | 0.89 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 374199 | 6 | 116,607.1 | 43,503.2 | 41,651.7 | 2.68 | 0.96 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 2 | 560,675.6 | 335,288.2 | 83,571.7 | 1.67 | 0.25 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 4 | 560,675.6 | 207,167.5 | 48,926.5 | 2.71 | 0.24 |
| reconvergent | 1000000 | csr | distributed | 1% | 1508836 | 6 | 560,675.6 | 159,127.5 | 41,570.1 | 3.52 | 0.26 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 2 | 3,890.9 | 3,216.2 | 82,905.3 | 1.21 | 25.78 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 4 | 3,890.9 | 3,269.9 | 48,704.2 | 1.19 | 14.89 |
| reconvergent | 1000000 | csr | localized | 0.01% | 11514 | 6 | 3,890.9 | 3,224.1 | 41,448.6 | 1.21 | 12.86 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 2 | 33,162.4 | 24,329.6 | 82,463.3 | 1.36 | 3.39 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 4 | 33,162.4 | 17,306.5 | 48,261.0 | 1.92 | 2.79 |
| reconvergent | 1000000 | csr | localized | 0.1% | 105338 | 6 | 33,162.4 | 15,348.3 | 41,399.2 | 2.16 | 2.70 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 2 | 295,884.9 | 182,069.2 | 83,011.6 | 1.63 | 0.46 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 4 | 295,884.9 | 118,537.3 | 48,920.0 | 2.50 | 0.41 |
| reconvergent | 1000000 | csr | localized | 1% | 795586 | 6 | 295,884.9 | 91,024.4 | 41,631.5 | 3.25 | 0.46 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 2 | 122,705.8 | 96,786.9 | 15,647.5 | 1.27 | 0.16 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 4 | 122,705.8 | 72,523.5 | 9,152.5 | 1.69 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1237510 | 6 | 122,705.8 | 67,374.2 | 7,371.2 | 1.82 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 2 | 161,974.4 | 122,893.4 | 16,057.9 | 1.32 | 0.13 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 4 | 161,974.4 | 87,568.6 | 9,090.8 | 1.85 | 0.10 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1648663 | 6 | 161,974.4 | 83,547.9 | 7,380.0 | 1.94 | 0.09 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 2 | 191,926.7 | 146,900.1 | 15,699.1 | 1.31 | 0.11 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 4 | 191,926.7 | 107,833.7 | 9,030.5 | 1.78 | 0.08 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1877097 | 6 | 191,926.7 | 104,188.1 | 7,366.6 | 1.84 | 0.07 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 2 | 1,819.9 | 1,815.0 | 15,709.3 | 1.00 | 8.66 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 4 | 1,819.9 | 1,814.3 | 9,117.6 | 1.00 | 5.03 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 7687 | 6 | 1,819.9 | 1,811.5 | 7,352.7 | 1.00 | 4.06 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 2 | 40,158.5 | 33,281.1 | 15,695.4 | 1.21 | 0.47 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 4 | 40,158.5 | 25,832.4 | 9,080.3 | 1.55 | 0.35 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 374199 | 6 | 40,158.5 | 23,858.8 | 7,361.6 | 1.68 | 0.31 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 2 | 168,709.5 | 132,296.0 | 15,599.0 | 1.28 | 0.12 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 4 | 168,709.5 | 102,039.3 | 9,100.5 | 1.65 | 0.09 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1508836 | 6 | 168,709.5 | 95,390.7 | 7,371.6 | 1.77 | 0.08 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 2 | 1,927.7 | 1,748.0 | 15,706.3 | 1.10 | 8.99 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 4 | 1,927.7 | 1,778.4 | 9,041.9 | 1.08 | 5.08 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 11514 | 6 | 1,927.7 | 1,759.2 | 7,348.0 | 1.10 | 4.18 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 2 | 13,667.2 | 11,534.9 | 15,544.0 | 1.18 | 1.35 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 4 | 13,667.2 | 9,364.5 | 9,118.0 | 1.46 | 0.97 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 105338 | 6 | 13,667.2 | 8,845.1 | 7,367.8 | 1.55 | 0.83 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 2 | 90,733.1 | 73,665.7 | 15,713.1 | 1.23 | 0.21 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 4 | 90,733.1 | 57,415.7 | 9,082.3 | 1.58 | 0.16 |
| reconvergent | 1000000 | csr_level | localized | 1% | 795586 | 6 | 90,733.1 | 54,295.4 | 7,346.0 | 1.67 | 0.14 |

## Experiment H — hybrid incremental update (sweep dense levels)

hybrid = level buckets, but a level whose bucket holds >= dense_fraction of it is evaluated whole and changed nodes queue nothing until the sweep has passed every level they feed, or until a level changes fewer than dense_exit of its nodes: then they queue their dependents past it. speedup = buckets / hybrid; vs best full = fastest full recompute (serial, or parallel at the same thread count) / hybrid. The incremental time includes applying the edge-delay edits; 'vs full, edits excluded' subtracts that part (apply_us), which a full recompute after the same edits also has to pay.

| topology | nodes | repr | dist | ratio | threads | evaluated | buckets µs | hybrid µs | best full µs | speedup | vs best full | vs full, edits excluded |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 100000 | csr | critical | 0.01% | 1 | 106506 → 126610 | 12,416.6 | 6,575.2 | 5,920.6 | 1.89 | 0.90 | 0.90 |
| layered | 100000 | csr | critical | 0.01% | 2 | 106506 → 126610 | 7,555.7 | 3,808.1 | 3,434.4 | 1.98 | 0.90 | 0.90 |
| layered | 100000 | csr | critical | 0.01% | 4 | 106506 → 126610 | 4,505.5 | 2,518.9 | 2,022.9 | 1.79 | 0.80 | 0.81 |
| layered | 100000 | csr | critical | 0.01% | 6 | 106506 → 126610 | 4,579.6 | 2,430.4 | 2,048.8 | 1.88 | 0.84 | 0.85 |
| layered | 100000 | csr | critical | 0.1% | 1 | 168444 → 178123 | 19,432.7 | 8,843.5 | 5,975.0 | 2.20 | 0.68 | 0.68 |
| layered | 100000 | csr | critical | 0.1% | 2 | 168444 → 178123 | 11,314.2 | 5,307.6 | 3,412.9 | 2.13 | 0.64 | 0.65 |
| layered | 100000 | csr | critical | 0.1% | 4 | 168444 → 178123 | 6,680.1 | 3,388.0 | 2,015.0 | 1.97 | 0.59 | 0.61 |
| layered | 100000 | csr | critical | 0.1% | 6 | 168444 → 178123 | 6,694.1 | 3,389.4 | 2,025.8 | 1.98 | 0.60 | 0.62 |
| layered | 100000 | csr | critical | 1% | 1 | 188588 → 194027 | 22,429.2 | 9,936.3 | 6,068.4 | 2.26 | 0.61 | 0.66 |
| layered | 100000 | csr | critical | 1% | 2 | 188588 → 194027 | 13,159.2 | 6,363.9 | 3,442.2 | 2.07 | 0.54 | 0.62 |
| layered | 100000 | csr | critical | 1% | 4 | 188588 → 194027 | 7,901.9 | 4,190.5 | 2,016.8 | 1.89 | 0.48 | 0.60 |
| layered | 100000 | csr | critical | 1% | 6 | 188588 → 194027 | 8,004.0 | 4,185.1 | 2,054.4 | 1.91 | 0.49 | 0.61 |
| layered | 100000 | csr | distributed | 0.01% | 1 | 556 → 556 | 92.27 | 90.46 | 6,009.6 | 1.02 | 66.43 | 76.88 |
| layered | 100000 | csr | distributed | 0.01% | 2 | 556 → 556 | 91.96 | 90.68 | 3,391.1 | 1.01 | 37.39 | 43.43 |
| layered | 100000 | csr | distributed | 0.01% | 4 | 556 → 556 | 92.61 | 91.63 | 2,072.2 | 1.01 | 22.61 | 26.19 |
| layered | 100000 | csr | distributed | 0.01% | 6 | 556 → 556 | 92.66 | 91.77 | 2,061.4 | 1.01 | 22.46 | 26.04 |
| layered | 100000 | csr | distributed | 0.1% | 1 | 24583 → 30290 | 2,479.6 | 2,502.6 | 5,954.3 | 0.99 | 2.38 | 2.47 |
| layered | 100000 | csr | distributed | 0.1% | 2 | 24583 → 30290 | 2,194.9 | 2,177.5 | 3,421.2 | 1.01 | 1.57 | 1.64 |
| layered | 100000 | csr | distributed | 0.1% | 4 | 24583 → 30290 | 2,098.1 | 2,011.3 | 2,044.9 | 1.04 | 1.02 | 1.07 |
| layered | 100000 | csr | distributed | 0.1% | 6 | 24583 → 30290 | 2,094.9 | 2,000.1 | 2,051.6 | 1.05 | 1.03 | 1.08 |
| layered | 100000 | csr | distributed | 1% | 1 | 145196 → 185757 | 16,751.4 | 9,963.4 | 5,908.9 | 1.68 | 0.59 | 0.65 |
| layered | 100000 | csr | distributed | 1% | 2 | 145196 → 185757 | 10,361.2 | 6,258.5 | 3,364.6 | 1.66 | 0.54 | 0.62 |
| layered | 100000 | csr | distributed | 1% | 4 | 145196 → 185757 | 7,042.5 | 4,088.7 | 2,040.7 | 1.72 | 0.50 | 0.62 |
| layered | 100000 | csr | distributed | 1% | 6 | 145196 → 185757 | 7,221.1 | 4,065.1 | 2,050.0 | 1.78 | 0.50 | 0.63 |
| layered | 100000 | csr | localized | 0.01% | 1 | 668 → 668 | 98.16 | 98.63 | 6,023.7 | 1.00 | 61.07 | 68.58 |
| layered | 100000 | csr | localized | 0.01% | 2 | 668 → 668 | 97.31 | 98.30 | 3,429.6 | 0.99 | 34.89 | 39.28 |
| layered | 100000 | csr | localized | 0.01% | 4 | 668 → 668 | 98.72 | 99.46 | 2,050.8 | 0.99 | 20.62 | 23.18 |
| layered | 100000 | csr | localized | 0.01% | 6 | 668 → 668 | 99.78 | 98.91 | 2,057.5 | 1.01 | 20.80 | 23.43 |
| layered | 100000 | csr | localized | 0.1% | 1 | 6817 → 6817 | 808.9 | 807.0 | 6,033.5 | 1.00 | 7.48 | 8.33 |
| layered | 100000 | csr | localized | 0.1% | 2 | 6817 → 6817 | 735.6 | 726.4 | 3,458.3 | 1.01 | 4.76 | 5.38 |
| layered | 100000 | csr | localized | 0.1% | 4 | 6817 → 6817 | 740.4 | 747.9 | 2,045.3 | 0.99 | 2.73 | 3.08 |
| layered | 100000 | csr | localized | 0.1% | 6 | 6817 → 6817 | 743.2 | 726.8 | 2,065.3 | 1.02 | 2.84 | 3.21 |
| layered | 100000 | csr | localized | 1% | 1 | 76011 → 90822 | 9,702.6 | 5,898.6 | 5,940.3 | 1.64 | 1.01 | 1.13 |
| layered | 100000 | csr | localized | 1% | 2 | 76011 → 90822 | 5,966.2 | 3,926.8 | 3,385.6 | 1.52 | 0.86 | 1.04 |
| layered | 100000 | csr | localized | 1% | 4 | 76011 → 90822 | 3,978.1 | 2,651.6 | 2,036.3 | 1.50 | 0.77 | 1.02 |
| layered | 100000 | csr | localized | 1% | 6 | 76011 → 90822 | 4,409.2 | 2,657.1 | 2,076.9 | 1.66 | 0.78 | 1.04 |
| layered | 100000 | csr_level | critical | 0.01% | 1 | 106506 → 128554 | 6,164.4 | 2,609.6 | 2,723.8 | 2.36 | 1.04 | 1.05 |
| layered | 100000 | csr_level | critical | 0.01% | 2 | 106506 → 128554 | 6,061.1 | 1,761.7 | 1,732.4 | 3.44 | 0.98 | 0.99 |
| layered | 100000 | csr_level | critical | 0.01% | 4 | 106506 → 128554 | 5,228.0 | 1,335.3 | 1,368.0 | 3.92 | 1.02 | 1.03 |
| layered | 100000 | csr_level | critical | 0.01% | 6 | 106506 → 128554 | 5,273.5 | 1,366.6 | 1,375.1 | 3.86 | 1.01 | 1.02 |
| layered | 100000 | csr_level | critical | 0.1% | 1 | 168444 → 180046 | 9,812.2 | 3,722.4 | 2,728.5 | 2.64 | 0.73 | 0.75 |
| layered | 100000 | csr_level | critical | 0.1% | 2 | 168444 → 180046 | 9,272.2 | 2,501.1 | 1,725.6 | 3.71 | 0.69 | 0.72 |
| layered | 100000 | csr_level | critical | 0.1% | 4 | 168444 → 180046 | 8,106.9 | 1,892.8 | 1,369.9 | 4.28 | 0.72 | 0.77 |
| layered | 100000 | csr_level | critical | 0.1% | 6 | 168444 → 180046 | 8,184.8 | 1,929.4 | 1,391.0 | 4.24 | 0.72 | 0.76 |
| layered | 100000 | csr_level | critical | 1% | 1 | 188588 → 195334 | 11,316.6 | 4,362.2 | 2,737.5 | 2.59 | 0.63 | 0.76 |
| layered | 100000 | csr_level | critical | 1% | 2 | 188588 → 195334 | 11,149.9 | 3,237.1 | 1,735.2 | 3.44 | 0.54 | 0.70 |
| layered | 100000 | csr_level | critical | 1% | 4 | 188588 → 195334 | 9,896.2 | 2,648.8 | 1,367.8 | 3.74 | 0.52 | 0.74 |
| layered | 100000 | csr_level | critical | 1% | 6 | 188588 → 195334 | 9,978.4 | 2,689.6 | 1,380.2 | 3.71 | 0.51 | 0.72 |
| layered | 100000 | csr_level | distributed | 0.01% | 1 | 556 → 556 | 97.96 | 97.45 | 2,712.7 | 1.01 | 27.84 | 32.05 |
| layered | 100000 | csr_level | distributed | 0.01% | 2 | 556 → 556 | 103.6 | 99.26 | 1,750.7 | 1.04 | 17.64 | 20.18 |
| layered | 100000 | csr_level | distributed | 0.01% | 4 | 556 → 556 | 103.2 | 97.64 | 1,378.5 | 1.06 | 14.12 | 16.17 |
| layered | 100000 | csr_level | distributed | 0.01% | 6 | 556 → 556 | 102.1 | 97.96 | 1,385.6 | 1.04 | 14.15 | 16.23 |
| layered | 100000 | csr_level | distributed | 0.1% | 1 | 24583 → 32248 | 1,700.9 | 1,537.6 | 2,712.9 | 1.11 | 1.76 | 1.89 |
| layered | 100000 | csr_level | distributed | 0.1% | 2 | 24583 → 32248 | 1,728.1 | 1,496.4 | 1,757.6 | 1.15 | 1.17 | 1.26 |
| layered | 100000 | csr_level | distributed | 0.1% | 4 | 24583 → 32248 | 1,703.4 | 1,459.0 | 1,383.3 | 1.17 | 0.95 | 1.02 |
| layered | 100000 | csr_level | distributed | 0.1% | 6 | 24583 → 32248 | 1,691.1 | 1,430.5 | 1,377.3 | 1.18 | 0.96 | 1.04 |
| layered | 100000 | csr_level | distributed | 1% | 1 | 145196 → 189495 | 9,347.0 | 5,164.8 | 2,732.8 | 1.81 | 0.53 | 0.64 |
| layered | 100000 | csr_level | distributed | 1% | 2 | 145196 → 189495 | 8,527.4 | 3,669.5 | 1,730.1 | 2.32 | 0.47 | 0.63 |
| layered | 100000 | csr_level | distributed | 1% | 4 | 145196 → 189495 | 7,287.7 | 2,905.3 | 1,375.5 | 2.51 | 0.47 | 0.69 |
| layered | 100000 | csr_level | distributed | 1% | 6 | 145196 → 189495 | 7,442.2 | 2,944.7 | 1,384.9 | 2.53 | 0.47 | 0.68 |
| layered | 100000 | csr_level | localized | 0.01% | 1 | 668 → 668 | 86.55 | 97.46 | 2,725.5 | 0.89 | 27.97 | 31.22 |
| layered | 100000 | csr_level | localized | 0.01% | 2 | 668 → 668 | 92.88 | 87.60 | 1,741.3 | 1.06 | 19.88 | 22.37 |
| layered | 100000 | csr_level | localized | 0.01% | 4 | 668 → 668 | 91.88 | 84.66 | 1,383.5 | 1.09 | 16.34 | 18.43 |
| layered | 100000 | csr_level | localized | 0.01% | 6 | 668 → 668 | 91.28 | 86.36 | 1,379.3 | 1.06 | 15.97 | 17.99 |
| layered | 100000 | csr_level | localized | 0.1% | 1 | 6817 → 15932 | 555.4 | 628.6 | 2,715.6 | 0.88 | 4.32 | 4.90 |
| layered | 100000 | csr_level | localized | 0.1% | 2 | 6817 → 15932 | 526.3 | 475.5 | 1,746.3 | 1.11 | 3.67 | 4.33 |
| layered | 100000 | csr_level | localized | 0.1% | 4 | 6817 → 15932 | 519.2 | 434.1 | 1,378.3 | 1.20 | 3.18 | 3.81 |
| layered | 100000 | csr_level | localized | 0.1% | 6 | 6817 → 15932 | 539.5 | 434.3 | 1,391.6 | 1.24 | 3.20 | 3.85 |
| layered | 100000 | csr_level | localized | 1% | 1 | 76011 → 92140 | 4,938.5 | 2,337.8 | 2,730.9 | 2.11 | 1.17 | 1.38 |
| layered | 100000 | csr_level | localized | 1% | 2 | 76011 → 92140 | 4,473.3 | 1,699.5 | 1,750.1 | 2.63 | 1.03 | 1.31 |
| layered | 100000 | csr_level | localized | 1% | 4 | 76011 → 92140 | 3,798.3 | 1,433.6 | 1,377.2 | 2.65 | 0.96 | 1.28 |
| layered | 100000 | csr_level | localized | 1% | 6 | 76011 → 92140 | 3,842.1 | 1,446.4 | 1,382.2 | 2.66 | 0.96 | 1.27 |
| layered | 1000000 | csr | critical | 0.01% | 1 | 1378044 → 1504625 | 498,082.0 | 195,488.9 | 152,696.7 | 2.55 | 0.78 | 0.78 |
| layered | 1000000 | csr | critical | 0.01% | 2 | 1378044 → 1504625 | 200,096.9 | 103,811.7 | 81,927.2 | 1.93 | 0.79 | 0.79 |
| layered | 1000000 | csr | critical | 0.01% | 4 | 1378044 → 1504625 | 113,129.8 | 60,962.0 | 48,206.9 | 1.86 | 0.79 | 0.79 |
| layered | 1000000 | csr | critical | 0.01% | 6 | 1378044 → 1504625 | 85,864.0 | 50,854.1 | 41,650.6 | 1.69 | 0.82 | 0.82 |
| layered | 1000000 | csr | critical | 0.1% | 1 | 1712759 → 1828941 | 640,693.5 | 217,743.6 | 152,026.1 | 2.94 | 0.70 | 0.70 |
| layered | 1000000 | csr | critical | 0.1% | 2 | 1712759 → 1828941 | 250,201.1 | 118,978.5 | 83,058.0 | 2.10 | 0.70 | 0.71 |
| layered | 1000000 | csr | critical | 0.1% | 4 | 1712759 → 1828941 | 141,127.6 | 69,880.5 | 47,808.4 | 2.02 | 0.68 | 0.70 |
| layered | 1000000 | csr | critical | 0.1% | 6 | 1712759 → 1828941 | 109,205.5 | 58,416.1 | 41,661.1 | 1.87 | 0.71 | 0.73 |
| layered | 1000000 | csr | critical | 1% | 1 | 1901230 → 1949251 | 724,288.8 | 243,710.5 | 152,583.1 | 2.97 | 0.63 | 0.67 |
| layered | 1000000 | csr | critical | 1% | 2 | 1901230 → 1949251 | 287,136.1 | 140,847.5 | 82,666.6 | 2.04 | 0.59 | 0.66 |
| layered | 1000000 | csr | critical | 1% | 4 | 1901230 → 1949251 | 170,494.5 | 89,471.2 | 48,285.8 | 1.91 | 0.54 | 0.66 |
| layered | 1000000 | csr | critical | 1% | 6 | 1901230 → 1949251 | 135,435.6 | 77,277.3 | 41,599.9 | 1.75 | 0.54 | 0.68 |
| layered | 1000000 | csr | distributed | 0.01% | 1 | 22904 → 22904 | 7,203.8 | 7,201.7 | 152,118.2 | 1.00 | 21.12 | 21.74 |
| layered | 1000000 | csr | distributed | 0.01% | 2 | 22904 → 22904 | 5,933.2 | 5,952.3 | 82,452.7 | 1.00 | 13.85 | 14.35 |
| layered | 1000000 | csr | distributed | 0.01% | 4 | 22904 → 22904 | 5,822.3 | 5,805.3 | 47,983.7 | 1.00 | 8.27 | 8.57 |
| layered | 1000000 | csr | distributed | 0.01% | 6 | 22904 → 22904 | 5,800.4 | 5,800.5 | 41,723.5 | 1.00 | 7.19 | 7.46 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 240570 → 240570 | 72,114.1 | 72,056.4 | 152,039.6 | 1.00 | 2.11 | 2.16 |
| layered | 1000000 | csr | distributed | 0.1% | 2 | 240570 → 240570 | 31,161.7 | 31,195.4 | 81,884.8 | 1.00 | 2.62 | 2.78 |
| layered | 1000000 | csr | distributed | 0.1% | 4 | 240570 → 240570 | 19,518.4 | 19,496.9 | 48,271.9 | 1.00 | 2.48 | 2.72 |
| layered | 1000000 | csr | distributed | 0.1% | 6 | 240570 → 240570 | 16,695.6 | 16,894.1 | 41,675.3 | 0.99 | 2.47 | 2.75 |
| layered | 1000000 | csr | distributed | 1% | 1 | 1605092 → 1863077 | 575,771.7 | 238,262.2 | 152,345.3 | 2.42 | 0.64 | 0.69 |
| layered | 1000000 | csr | distributed | 1% | 2 | 1605092 → 1863077 | 248,878.8 | 136,482.5 | 83,047.6 | 1.82 | 0.61 | 0.69 |
| layered | 1000000 | csr | distributed | 1% | 4 | 1605092 → 1863077 | 147,480.1 | 88,310.5 | 48,074.5 | 1.67 | 0.54 | 0.67 |
| layered | 1000000 | csr | distributed | 1% | 6 | 1605092 → 1863077 | 115,386.9 | 76,306.9 | 41,552.2 | 1.51 | 0.54 | 0.70 |
| layered | 1000000 | csr | localized | 0.01% | 1 | 9118 → 9118 | 2,974.7 | 2,973.7 | 152,657.9 | 1.00 | 51.34 | 54.45 |
| layered | 1000000 | csr | localized | 0.01% | 2 | 9118 → 9118 | 2,136.2 | 2,142.0 | 82,125.0 | 1.00 | 38.34 | 41.64 |
| layered | 1000000 | csr | localized | 0.01% | 4 | 9118 → 9118 | 2,100.5 | 2,115.5 | 48,374.1 | 0.99 | 22.87 | 24.85 |
| layered | 1000000 | csr | localized | 0.01% | 6 | 9118 → 9118 | 2,117.1 | 2,120.7 | 41,597.6 | 1.00 | 19.61 | 21.31 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 132671 → 132671 | 41,387.2 | 41,464.1 | 153,877.6 | 1.00 | 3.71 | 3.85 |
| layered | 1000000 | csr | localized | 0.1% | 2 | 132671 → 132671 | 18,170.9 | 18,349.5 | 83,745.1 | 0.99 | 4.56 | 4.97 |
| layered | 1000000 | csr | localized | 0.1% | 4 | 132671 → 132671 | 11,655.7 | 11,560.9 | 48,170.3 | 1.01 | 4.17 | 4.79 |
| layered | 1000000 | csr | localized | 0.1% | 6 | 132671 → 132671 | 9,650.7 | 9,634.7 | 41,707.2 | 1.00 | 4.33 | 5.11 |
| layered | 1000000 | csr | localized | 1% | 1 | 936536 → 1038872 | 340,948.9 | 149,736.0 | 154,496.1 | 2.28 | 1.03 | 1.14 |
| layered | 1000000 | csr | localized | 1% | 2 | 936536 → 1038872 | 151,119.3 | 88,443.2 | 82,570.1 | 1.71 | 0.93 | 1.11 |
| layered | 1000000 | csr | localized | 1% | 4 | 936536 → 1038872 | 92,393.8 | 58,357.6 | 47,902.3 | 1.58 | 0.82 | 1.08 |
| layered | 1000000 | csr | localized | 1% | 6 | 936536 → 1038872 | 72,709.2 | 51,749.5 | 41,564.3 | 1.41 | 0.80 | 1.10 |
| layered | 1000000 | csr_level | critical | 0.01% | 1 | 1378044 → 1563399 | 125,124.0 | 39,776.4 | 29,621.6 | 3.15 | 0.74 | 0.75 |
| layered | 1000000 | csr_level | critical | 0.01% | 2 | 1378044 → 1563399 | 74,419.4 | 21,628.2 | 14,275.9 | 3.44 | 0.66 | 0.67 |
| layered | 1000000 | csr_level | critical | 0.01% | 4 | 1378044 → 1563399 | 45,414.7 | 12,451.0 | 8,577.2 | 3.65 | 0.69 | 0.70 |
| layered | 1000000 | csr_level | critical | 0.01% | 6 | 1378044 → 1563399 | 41,993.4 | 9,833.2 | 6,979.3 | 4.27 | 0.71 | 0.73 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 1712759 → 1848936 | 148,440.9 | 40,805.2 | 29,455.2 | 3.64 | 0.72 | 0.75 |
| layered | 1000000 | csr_level | critical | 0.1% | 2 | 1712759 → 1848936 | 91,056.9 | 22,883.8 | 14,309.3 | 3.98 | 0.63 | 0.67 |
| layered | 1000000 | csr_level | critical | 0.1% | 4 | 1712759 → 1848936 | 56,181.4 | 13,973.0 | 8,557.3 | 4.02 | 0.61 | 0.70 |
| layered | 1000000 | csr_level | critical | 0.1% | 6 | 1712759 → 1848936 | 53,589.3 | 11,340.7 | 7,010.1 | 4.73 | 0.62 | 0.73 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 1901230 → 1954652 | 176,637.4 | 55,222.8 | 29,429.2 | 3.20 | 0.53 | 0.75 |
| layered | 1000000 | csr_level | critical | 1% | 2 | 1901230 → 1954652 | 113,806.4 | 37,935.1 | 14,256.8 | 3.00 | 0.38 | 0.65 |
| layered | 1000000 | csr_level | critical | 1% | 4 | 1901230 → 1954652 | 76,283.7 | 29,178.7 | 8,558.0 | 2.61 | 0.29 | 0.65 |
| layered | 1000000 | csr_level | critical | 1% | 6 | 1901230 → 1954652 | 74,606.6 | 26,774.4 | 6,990.5 | 2.79 | 0.26 | 0.65 |
| layered | 1000000 | csr_level | distributed | 0.01% | 1 | 22904 → 22904 | 3,969.0 | 3,954.2 | 29,503.4 | 1.00 | 7.46 | 7.89 |
| layered | 1000000 | csr_level | distributed | 0.01% | 2 | 22904 → 22904 | 3,577.2 | 3,551.0 | 14,299.6 | 1.01 | 4.03 | 4.29 |
| layered | 1000000 | csr_level | distributed | 0.01% | 4 | 22904 → 22904 | 3,513.7 | 3,486.7 | 8,556.6 | 1.01 | 2.45 | 2.62 |
| layered | 1000000 | csr_level | distributed | 0.01% | 6 | 22904 → 22904 | 3,507.7 | 3,481.5 | 6,966.8 | 1.01 | 2.00 | 2.13 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 240570 → 240570 | 28,145.0 | 28,169.0 | 29,476.3 | 1.00 | 1.05 | 1.12 |
| layered | 1000000 | csr_level | distributed | 0.1% | 2 | 240570 → 240570 | 17,584.6 | 17,766.6 | 14,207.7 | 0.99 | 0.80 | 0.89 |
| layered | 1000000 | csr_level | distributed | 0.1% | 4 | 240570 → 240570 | 12,082.2 | 12,013.5 | 8,576.9 | 1.01 | 0.71 | 0.84 |
| layered | 1000000 | csr_level | distributed | 0.1% | 6 | 240570 → 240570 | 10,716.1 | 10,782.4 | 7,000.1 | 0.99 | 0.65 | 0.78 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 1605092 → 1895609 | 162,417.0 | 64,897.2 | 29,491.0 | 2.50 | 0.45 | 0.61 |
| layered | 1000000 | csr_level | distributed | 1% | 2 | 1605092 → 1895609 | 103,609.5 | 43,416.9 | 14,301.1 | 2.39 | 0.33 | 0.53 |
| layered | 1000000 | csr_level | distributed | 1% | 4 | 1605092 → 1895609 | 69,851.3 | 32,108.1 | 8,569.4 | 2.18 | 0.27 | 0.55 |
| layered | 1000000 | csr_level | distributed | 1% | 6 | 1605092 → 1895609 | 66,732.2 | 28,692.6 | 6,989.9 | 2.33 | 0.24 | 0.58 |
| layered | 1000000 | csr_level | localized | 0.01% | 1 | 9118 → 9118 | 1,485.6 | 1,483.1 | 29,519.6 | 1.00 | 19.90 | 21.88 |
| layered | 1000000 | csr_level | localized | 0.01% | 2 | 9118 → 9118 | 1,205.0 | 1,211.2 | 14,284.6 | 0.99 | 11.79 | 13.26 |
| layered | 1000000 | csr_level | localized | 0.01% | 4 | 9118 → 9118 | 1,194.5 | 1,194.1 | 8,529.0 | 1.00 | 7.14 | 8.05 |
| layered | 1000000 | csr_level | localized | 0.01% | 6 | 9118 → 9118 | 1,197.7 | 1,193.5 | 6,971.7 | 1.00 | 5.84 | 6.59 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 132671 → 223738 | 14,870.7 | 14,889.0 | 29,582.0 | 1.00 | 1.99 | 2.15 |
| layered | 1000000 | csr_level | localized | 0.1% | 2 | 132671 → 223738 | 9,594.2 | 9,445.7 | 14,363.2 | 1.02 | 1.52 | 1.73 |
| layered | 1000000 | csr_level | localized | 0.1% | 4 | 132671 → 223738 | 6,548.9 | 6,576.3 | 8,565.7 | 1.00 | 1.30 | 1.58 |
| layered | 1000000 | csr_level | localized | 0.1% | 6 | 132671 → 223738 | 5,684.4 | 5,685.4 | 6,980.8 | 1.00 | 1.23 | 1.54 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 936536 → 1038872 | 96,100.7 | 37,997.0 | 29,481.8 | 2.53 | 0.78 | 1.07 |
| layered | 1000000 | csr_level | localized | 1% | 2 | 936536 → 1038872 | 61,927.5 | 25,649.9 | 14,244.2 | 2.41 | 0.56 | 0.94 |
| layered | 1000000 | csr_level | localized | 1% | 4 | 936536 → 1038872 | 41,088.8 | 19,449.4 | 8,581.8 | 2.11 | 0.44 | 0.96 |
| layered | 1000000 | csr_level | localized | 1% | 6 | 936536 → 1038872 | 39,175.4 | 17,587.8 | 6,979.6 | 2.23 | 0.40 | 0.99 |
| random | 100000 | csr | critical | 0.01% | 1 | 102974 → 104247 | 12,444.7 | 6,045.2 | 6,527.5 | 2.06 | 1.08 | 1.08 |
| random | 100000 | csr | critical | 0.01% | 2 | 102974 → 104247 | 10,331.5 | 4,047.5 | 3,840.7 | 2.55 | 0.95 | 0.95 |
| random | 100000 | csr | critical | 0.01% | 4 | 102974 → 104247 | 7,538.3 | 2,854.4 | 2,410.0 | 2.64 | 0.84 | 0.85 |
| random | 100000 | csr | critical | 0.01% | 6 | 102974 → 104247 | 6,934.9 | 2,484.4 | 1,993.1 | 2.79 | 0.80 | 0.81 |
| random | 100000 | csr | critical | 0.1% | 1 | 109518 → 114977 | 13,699.7 | 7,245.3 | 6,619.5 | 1.89 | 0.91 | 0.93 |
| random | 100000 | csr | critical | 0.1% | 2 | 109518 → 114977 | 11,037.1 | 4,806.3 | 3,878.0 | 2.30 | 0.81 | 0.82 |
| random | 100000 | csr | critical | 0.1% | 4 | 109518 → 114977 | 8,420.1 | 3,494.7 | 2,394.8 | 2.41 | 0.69 | 0.70 |
| random | 100000 | csr | critical | 0.1% | 6 | 109518 → 114977 | 7,889.7 | 3,136.1 | 2,003.6 | 2.52 | 0.64 | 0.66 |
| random | 100000 | csr | critical | 1% | 1 | 131247 → 144890 | 16,947.8 | 10,372.0 | 6,609.4 | 1.63 | 0.64 | 0.69 |
| random | 100000 | csr | critical | 1% | 2 | 131247 → 144890 | 13,732.1 | 7,136.7 | 3,829.7 | 1.92 | 0.54 | 0.61 |
| random | 100000 | csr | critical | 1% | 4 | 131247 → 144890 | 10,524.8 | 5,056.8 | 2,401.5 | 2.08 | 0.47 | 0.56 |
| random | 100000 | csr | critical | 1% | 6 | 131247 → 144890 | 9,539.9 | 4,542.0 | 1,992.7 | 2.10 | 0.44 | 0.53 |
| random | 100000 | csr | distributed | 0.01% | 1 | 182 → 182 | 46.37 | 46.83 | 6,593.0 | 0.99 | 140.80 | 192.92 |
| random | 100000 | csr | distributed | 0.01% | 2 | 182 → 182 | 47.42 | 46.93 | 3,855.3 | 1.01 | 82.15 | 112.31 |
| random | 100000 | csr | distributed | 0.01% | 4 | 182 → 182 | 47.91 | 46.42 | 2,434.0 | 1.03 | 52.43 | 71.75 |
| random | 100000 | csr | distributed | 0.01% | 6 | 182 → 182 | 63.84 | 47.12 | 2,054.9 | 1.35 | 43.61 | 59.95 |
| random | 100000 | csr | distributed | 0.1% | 1 | 6419 → 6419 | 907.5 | 908.9 | 6,590.1 | 1.00 | 7.25 | 8.12 |
| random | 100000 | csr | distributed | 0.1% | 2 | 6419 → 6419 | 915.0 | 912.0 | 3,816.2 | 1.00 | 4.18 | 4.69 |
| random | 100000 | csr | distributed | 0.1% | 4 | 6419 → 6419 | 931.2 | 914.0 | 2,447.9 | 1.02 | 2.68 | 3.00 |
| random | 100000 | csr | distributed | 0.1% | 6 | 6419 → 6419 | 926.7 | 917.3 | 2,036.9 | 1.01 | 2.22 | 2.49 |
| random | 100000 | csr | distributed | 1% | 1 | 77330 → 115836 | 10,084.7 | 8,816.4 | 6,639.3 | 1.14 | 0.75 | 0.83 |
| random | 100000 | csr | distributed | 1% | 2 | 77330 → 115836 | 8,436.4 | 6,474.2 | 3,888.1 | 1.30 | 0.60 | 0.69 |
| random | 100000 | csr | distributed | 1% | 4 | 77330 → 115836 | 7,002.7 | 5,027.6 | 2,408.4 | 1.39 | 0.48 | 0.57 |
| random | 100000 | csr | distributed | 1% | 6 | 77330 → 115836 | 6,906.7 | 4,704.8 | 2,011.8 | 1.47 | 0.43 | 0.52 |
| random | 100000 | csr | localized | 0.01% | 1 | 2133 → 2133 | 273.6 | 267.4 | 6,613.2 | 1.02 | 24.73 | 25.80 |
| random | 100000 | csr | localized | 0.01% | 2 | 2133 → 2133 | 270.7 | 268.2 | 3,918.0 | 1.01 | 14.61 | 15.27 |
| random | 100000 | csr | localized | 0.01% | 4 | 2133 → 2133 | 276.5 | 268.0 | 2,452.1 | 1.03 | 9.15 | 9.57 |
| random | 100000 | csr | localized | 0.01% | 6 | 2133 → 2133 | 273.6 | 269.5 | 2,046.4 | 1.02 | 7.59 | 7.92 |
| random | 100000 | csr | localized | 0.1% | 1 | 4293 → 4293 | 656.5 | 674.8 | 6,614.1 | 0.97 | 9.80 | 11.22 |
| random | 100000 | csr | localized | 0.1% | 2 | 4293 → 4293 | 668.7 | 649.0 | 3,937.7 | 1.03 | 6.07 | 6.98 |
| random | 100000 | csr | localized | 0.1% | 4 | 4293 → 4293 | 673.4 | 645.7 | 2,450.3 | 1.04 | 3.79 | 4.37 |
| random | 100000 | csr | localized | 0.1% | 6 | 4293 → 4293 | 661.8 | 656.5 | 2,046.7 | 1.01 | 3.12 | 3.58 |
| random | 100000 | csr | localized | 1% | 1 | 52087 → 102203 | 6,105.0 | 7,332.3 | 6,553.3 | 0.83 | 0.89 | 0.98 |
| random | 100000 | csr | localized | 1% | 2 | 52087 → 102203 | 5,639.9 | 5,397.8 | 3,865.0 | 1.04 | 0.72 | 0.82 |
| random | 100000 | csr | localized | 1% | 4 | 52087 → 102203 | 4,954.3 | 4,374.8 | 2,387.7 | 1.13 | 0.55 | 0.64 |
| random | 100000 | csr | localized | 1% | 6 | 52087 → 102203 | 4,713.2 | 4,482.3 | 1,969.8 | 1.05 | 0.44 | 0.52 |
| random | 100000 | csr_level | critical | 0.01% | 1 | 102974 → 105497 | 9,247.1 | 3,015.5 | 4,181.1 | 3.07 | 1.39 | 1.39 |
| random | 100000 | csr_level | critical | 0.01% | 2 | 102974 → 105497 | 8,121.7 | 1,956.7 | 2,058.9 | 4.15 | 1.05 | 1.06 |
| random | 100000 | csr_level | critical | 0.01% | 4 | 102974 → 105497 | 6,508.7 | 1,391.4 | 1,232.5 | 4.68 | 0.89 | 0.89 |
| random | 100000 | csr_level | critical | 0.01% | 6 | 102974 → 105497 | 6,520.9 | 1,243.3 | 986.6 | 5.24 | 0.79 | 0.80 |
| random | 100000 | csr_level | critical | 0.1% | 1 | 109518 → 116854 | 10,044.7 | 3,650.5 | 4,170.6 | 2.75 | 1.14 | 1.17 |
| random | 100000 | csr_level | critical | 0.1% | 2 | 109518 → 116854 | 8,706.2 | 2,397.0 | 2,037.3 | 3.63 | 0.85 | 0.89 |
| random | 100000 | csr_level | critical | 0.1% | 4 | 109518 → 116854 | 7,100.4 | 1,803.3 | 1,221.5 | 3.94 | 0.68 | 0.71 |
| random | 100000 | csr_level | critical | 0.1% | 6 | 109518 → 116854 | 6,700.2 | 1,635.0 | 967.4 | 4.10 | 0.59 | 0.63 |
| random | 100000 | csr_level | critical | 1% | 1 | 131247 → 198051 | 12,670.6 | 5,762.9 | 4,168.5 | 2.20 | 0.72 | 0.83 |
| random | 100000 | csr_level | critical | 1% | 2 | 131247 → 198051 | 10,636.2 | 3,588.9 | 2,042.9 | 2.96 | 0.57 | 0.72 |
| random | 100000 | csr_level | critical | 1% | 4 | 131247 → 198051 | 8,741.1 | 2,486.6 | 1,212.7 | 3.52 | 0.49 | 0.69 |
| random | 100000 | csr_level | critical | 1% | 6 | 131247 → 198051 | 8,242.8 | 2,118.8 | 962.7 | 3.89 | 0.45 | 0.70 |
| random | 100000 | csr_level | distributed | 0.01% | 1 | 182 → 182 | 50.11 | 48.88 | 4,206.4 | 1.03 | 86.06 | 116.12 |
| random | 100000 | csr_level | distributed | 0.01% | 2 | 182 → 182 | 50.85 | 48.94 | 2,060.9 | 1.04 | 42.11 | 56.55 |
| random | 100000 | csr_level | distributed | 0.01% | 4 | 182 → 182 | 50.68 | 49.22 | 1,221.0 | 1.03 | 24.81 | 33.16 |
| random | 100000 | csr_level | distributed | 0.01% | 6 | 182 → 182 | 50.48 | 48.88 | 972.8 | 1.03 | 19.90 | 26.67 |
| random | 100000 | csr_level | distributed | 0.1% | 1 | 6419 → 6534 | 1,032.2 | 915.1 | 4,197.4 | 1.13 | 4.59 | 5.20 |
| random | 100000 | csr_level | distributed | 0.1% | 2 | 6419 → 6534 | 907.3 | 899.4 | 2,081.1 | 1.01 | 2.31 | 2.62 |
| random | 100000 | csr_level | distributed | 0.1% | 4 | 6419 → 6534 | 900.1 | 873.0 | 1,223.6 | 1.03 | 1.40 | 1.59 |
| random | 100000 | csr_level | distributed | 0.1% | 6 | 6419 → 6534 | 888.6 | 861.8 | 973.7 | 1.03 | 1.13 | 1.29 |
| random | 100000 | csr_level | distributed | 1% | 1 | 77330 → 123582 | 7,962.0 | 5,411.1 | 4,159.7 | 1.47 | 0.77 | 0.92 |
| random | 100000 | csr_level | distributed | 1% | 2 | 77330 → 123582 | 6,844.0 | 3,880.4 | 2,045.1 | 1.76 | 0.53 | 0.69 |
| random | 100000 | csr_level | distributed | 1% | 4 | 77330 → 123582 | 5,739.7 | 3,081.4 | 1,231.0 | 1.86 | 0.40 | 0.57 |
| random | 100000 | csr_level | distributed | 1% | 6 | 77330 → 123582 | 5,446.3 | 2,872.1 | 970.8 | 1.90 | 0.34 | 0.50 |
| random | 100000 | csr_level | localized | 0.01% | 1 | 2133 → 2133 | 233.4 | 226.9 | 4,197.7 | 1.03 | 18.50 | 19.44 |
| random | 100000 | csr_level | localized | 0.01% | 2 | 2133 → 2133 | 236.8 | 238.2 | 2,051.5 | 0.99 | 8.61 | 9.06 |
| random | 100000 | csr_level | localized | 0.01% | 4 | 2133 → 2133 | 242.1 | 238.4 | 1,228.5 | 1.02 | 5.15 | 5.41 |
| random | 100000 | csr_level | localized | 0.01% | 6 | 2133 → 2133 | 238.3 | 230.8 | 969.2 | 1.03 | 4.20 | 4.41 |
| random | 100000 | csr_level | localized | 0.1% | 1 | 4293 → 4293 | 595.1 | 598.1 | 4,203.1 | 0.99 | 7.03 | 8.28 |
| random | 100000 | csr_level | localized | 0.1% | 2 | 4293 → 4293 | 600.7 | 598.8 | 2,072.0 | 1.00 | 3.46 | 4.07 |
| random | 100000 | csr_level | localized | 0.1% | 4 | 4293 → 4293 | 604.2 | 609.8 | 1,223.3 | 0.99 | 2.01 | 2.34 |
| random | 100000 | csr_level | localized | 0.1% | 6 | 4293 → 4293 | 681.6 | 657.6 | 979.2 | 1.04 | 1.49 | 1.72 |
| random | 100000 | csr_level | localized | 1% | 1 | 52087 → 105194 | 5,187.7 | 4,422.0 | 4,194.3 | 1.17 | 0.95 | 1.13 |
| random | 100000 | csr_level | localized | 1% | 2 | 52087 → 105194 | 4,627.9 | 3,213.3 | 2,059.8 | 1.44 | 0.64 | 0.82 |
| random | 100000 | csr_level | localized | 1% | 4 | 52087 → 105194 | 4,077.4 | 2,640.9 | 1,242.3 | 1.54 | 0.47 | 0.64 |
| random | 100000 | csr_level | localized | 1% | 6 | 52087 → 105194 | 4,326.5 | 2,462.6 | 981.4 | 1.76 | 0.40 | 0.55 |
| random | 1000000 | csr | critical | 0.01% | 1 | 1022760 → 1034620 | 352,722.7 | 155,890.9 | 171,717.2 | 2.26 | 1.10 | 1.10 |
| random | 1000000 | csr | critical | 0.01% | 2 | 1022760 → 1034620 | 220,066.0 | 86,661.1 | 94,235.1 | 2.54 | 1.09 | 1.09 |
| random | 1000000 | csr | critical | 0.01% | 4 | 1022760 → 1034620 | 133,200.4 | 52,315.5 | 54,262.4 | 2.55 | 1.04 | 1.04 |
| random | 1000000 | csr | critical | 0.01% | 6 | 1022760 → 1034620 | 107,158.4 | 45,248.5 | 46,432.3 | 2.37 | 1.03 | 1.03 |
| random | 1000000 | csr | critical | 0.1% | 1 | 1112611 → 1173065 | 393,044.7 | 195,526.2 | 169,734.8 | 2.01 | 0.87 | 0.88 |
| random | 1000000 | csr | critical | 0.1% | 2 | 1112611 → 1173065 | 244,956.0 | 109,348.6 | 93,014.0 | 2.24 | 0.85 | 0.86 |
| random | 1000000 | csr | critical | 0.1% | 4 | 1112611 → 1173065 | 148,682.7 | 65,395.2 | 54,271.5 | 2.27 | 0.83 | 0.85 |
| random | 1000000 | csr | critical | 0.1% | 6 | 1112611 → 1173065 | 117,483.2 | 54,607.7 | 46,346.4 | 2.15 | 0.85 | 0.88 |
| random | 1000000 | csr | critical | 1% | 1 | 1338564 → 1475803 | 477,837.8 | 268,079.8 | 168,301.3 | 1.78 | 0.63 | 0.67 |
| random | 1000000 | csr | critical | 1% | 2 | 1338564 → 1475803 | 302,354.9 | 162,632.2 | 92,536.9 | 1.86 | 0.57 | 0.63 |
| random | 1000000 | csr | critical | 1% | 4 | 1338564 → 1475803 | 187,716.6 | 102,875.1 | 54,164.6 | 1.82 | 0.53 | 0.63 |
| random | 1000000 | csr | critical | 1% | 6 | 1338564 → 1475803 | 152,395.3 | 87,387.2 | 46,412.5 | 1.74 | 0.53 | 0.65 |
| random | 1000000 | csr | distributed | 0.01% | 1 | 5699 → 5699 | 2,144.3 | 2,133.0 | 167,872.3 | 1.01 | 78.70 | 87.27 |
| random | 1000000 | csr | distributed | 0.01% | 2 | 5699 → 5699 | 2,137.3 | 2,135.7 | 92,330.4 | 1.00 | 43.23 | 47.89 |
| random | 1000000 | csr | distributed | 0.01% | 4 | 5699 → 5699 | 2,132.8 | 2,129.4 | 54,130.5 | 1.00 | 25.42 | 28.19 |
| random | 1000000 | csr | distributed | 0.01% | 6 | 5699 → 5699 | 2,134.0 | 2,142.7 | 46,526.6 | 1.00 | 21.71 | 24.07 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 181814 → 181961 | 54,447.1 | 54,307.9 | 167,476.4 | 1.00 | 3.08 | 3.19 |
| random | 1000000 | csr | distributed | 0.1% | 2 | 181814 → 181961 | 41,032.2 | 41,359.3 | 91,660.7 | 0.99 | 2.22 | 2.31 |
| random | 1000000 | csr | distributed | 0.1% | 4 | 181814 → 181961 | 32,407.4 | 32,222.7 | 54,099.6 | 1.01 | 1.68 | 1.78 |
| random | 1000000 | csr | distributed | 0.1% | 6 | 181814 → 181961 | 28,120.4 | 27,983.9 | 46,335.7 | 1.00 | 1.66 | 1.77 |
| random | 1000000 | csr | distributed | 1% | 1 | 1030288 → 1237648 | 363,181.0 | 226,044.9 | 171,767.7 | 1.61 | 0.76 | 0.82 |
| random | 1000000 | csr | distributed | 1% | 2 | 1030288 → 1237648 | 227,928.3 | 140,280.3 | 93,800.6 | 1.62 | 0.67 | 0.76 |
| random | 1000000 | csr | distributed | 1% | 4 | 1030288 → 1237648 | 147,182.2 | 91,998.0 | 54,378.9 | 1.60 | 0.59 | 0.73 |
| random | 1000000 | csr | distributed | 1% | 6 | 1030288 → 1237648 | 117,132.9 | 79,225.2 | 46,415.0 | 1.48 | 0.59 | 0.75 |
| random | 1000000 | csr | localized | 0.01% | 1 | 2694 → 2694 | 1,251.6 | 1,215.8 | 169,471.1 | 1.03 | 139.39 | 163.06 |
| random | 1000000 | csr | localized | 0.01% | 2 | 2694 → 2694 | 1,220.9 | 1,245.7 | 93,066.0 | 0.98 | 74.71 | 87.08 |
| random | 1000000 | csr | localized | 0.01% | 4 | 2694 → 2694 | 1,220.4 | 1,245.2 | 54,308.3 | 0.98 | 43.61 | 50.82 |
| random | 1000000 | csr | localized | 0.01% | 6 | 2694 → 2694 | 1,242.4 | 1,250.2 | 46,459.0 | 0.99 | 37.16 | 43.23 |
| random | 1000000 | csr | localized | 0.1% | 1 | 58534 → 58544 | 20,211.3 | 20,159.7 | 167,476.3 | 1.00 | 8.31 | 8.94 |
| random | 1000000 | csr | localized | 0.1% | 2 | 58534 → 58544 | 15,966.3 | 15,886.9 | 92,904.5 | 1.00 | 5.85 | 6.43 |
| random | 1000000 | csr | localized | 0.1% | 4 | 58534 → 58544 | 14,392.7 | 14,459.1 | 54,422.8 | 1.00 | 3.76 | 4.18 |
| random | 1000000 | csr | localized | 0.1% | 6 | 58534 → 58544 | 13,514.8 | 13,486.7 | 46,345.8 | 1.00 | 3.44 | 3.85 |
| random | 1000000 | csr | localized | 1% | 1 | 1049201 → 1066123 | 365,567.5 | 178,319.2 | 167,934.5 | 2.05 | 0.94 | 1.02 |
| random | 1000000 | csr | localized | 1% | 2 | 1049201 → 1066123 | 234,525.0 | 106,063.5 | 92,054.4 | 2.21 | 0.87 | 1.00 |
| random | 1000000 | csr | localized | 1% | 4 | 1049201 → 1066123 | 148,313.6 | 70,664.5 | 54,316.6 | 2.10 | 0.77 | 0.95 |
| random | 1000000 | csr | localized | 1% | 6 | 1049201 → 1066123 | 121,052.9 | 61,684.3 | 46,328.3 | 1.96 | 0.75 | 0.96 |
| random | 1000000 | csr_level | critical | 0.01% | 1 | 1022760 → 1045228 | 128,560.8 | 35,203.5 | 47,506.5 | 3.65 | 1.35 | 1.36 |
| random | 1000000 | csr_level | critical | 0.01% | 2 | 1022760 → 1045228 | 101,582.9 | 20,518.7 | 21,567.2 | 4.95 | 1.05 | 1.06 |
| random | 1000000 | csr_level | critical | 0.01% | 4 | 1022760 → 1045228 | 68,155.1 | 13,037.0 | 11,990.2 | 5.23 | 0.92 | 0.93 |
| random | 1000000 | csr_level | critical | 0.01% | 6 | 1022760 → 1045228 | 57,895.1 | 10,712.5 | 8,931.1 | 5.40 | 0.83 | 0.85 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 1112611 → 1190966 | 145,465.1 | 48,911.9 | 47,315.4 | 2.97 | 0.97 | 1.00 |
| random | 1000000 | csr_level | critical | 0.1% | 2 | 1112611 → 1190966 | 114,726.5 | 30,123.5 | 22,014.0 | 3.81 | 0.73 | 0.77 |
| random | 1000000 | csr_level | critical | 0.1% | 4 | 1112611 → 1190966 | 77,556.4 | 19,314.3 | 12,109.2 | 4.02 | 0.63 | 0.68 |
| random | 1000000 | csr_level | critical | 0.1% | 6 | 1112611 → 1190966 | 64,569.1 | 15,510.8 | 8,971.7 | 4.16 | 0.58 | 0.64 |
| random | 1000000 | csr_level | critical | 1% | 1 | 1338564 → 1980033 | 191,457.0 | 72,087.0 | 47,329.7 | 2.66 | 0.66 | 0.83 |
| random | 1000000 | csr_level | critical | 1% | 2 | 1338564 → 1980033 | 152,901.1 | 45,699.5 | 21,710.2 | 3.35 | 0.48 | 0.70 |
| random | 1000000 | csr_level | critical | 1% | 4 | 1338564 → 1980033 | 104,981.3 | 32,514.2 | 12,068.3 | 3.23 | 0.37 | 0.69 |
| random | 1000000 | csr_level | critical | 1% | 6 | 1338564 → 1980033 | 89,792.7 | 28,512.9 | 8,927.1 | 3.15 | 0.31 | 0.66 |
| random | 1000000 | csr_level | distributed | 0.01% | 1 | 5699 → 5699 | 1,620.2 | 1,623.7 | 47,233.9 | 1.00 | 29.09 | 33.85 |
| random | 1000000 | csr_level | distributed | 0.01% | 2 | 5699 → 5699 | 1,624.9 | 1,617.6 | 21,597.4 | 1.00 | 13.35 | 15.55 |
| random | 1000000 | csr_level | distributed | 0.01% | 4 | 5699 → 5699 | 1,617.6 | 1,620.0 | 11,977.6 | 1.00 | 7.39 | 8.61 |
| random | 1000000 | csr_level | distributed | 0.01% | 6 | 5699 → 5699 | 1,617.1 | 1,619.9 | 8,933.6 | 1.00 | 5.52 | 6.42 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 181814 → 186734 | 27,200.2 | 27,416.5 | 47,257.1 | 0.99 | 1.72 | 1.84 |
| random | 1000000 | csr_level | distributed | 0.1% | 2 | 181814 → 186734 | 21,792.5 | 21,902.8 | 21,854.5 | 0.99 | 1.00 | 1.09 |
| random | 1000000 | csr_level | distributed | 0.1% | 4 | 181814 → 186734 | 17,822.5 | 17,808.6 | 11,967.2 | 1.00 | 0.67 | 0.75 |
| random | 1000000 | csr_level | distributed | 0.1% | 6 | 181814 → 186734 | 16,394.7 | 16,545.7 | 8,959.1 | 0.99 | 0.54 | 0.61 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 1030288 → 1281140 | 157,003.3 | 77,670.9 | 47,348.0 | 2.02 | 0.61 | 0.78 |
| random | 1000000 | csr_level | distributed | 1% | 2 | 1030288 → 1281140 | 120,331.2 | 55,888.1 | 21,603.2 | 2.15 | 0.39 | 0.55 |
| random | 1000000 | csr_level | distributed | 1% | 4 | 1030288 → 1281140 | 87,097.2 | 41,806.1 | 11,985.1 | 2.08 | 0.29 | 0.48 |
| random | 1000000 | csr_level | distributed | 1% | 6 | 1030288 → 1281140 | 74,023.3 | 36,998.9 | 8,964.3 | 2.00 | 0.24 | 0.45 |
| random | 1000000 | csr_level | localized | 0.01% | 1 | 2694 → 2694 | 975.3 | 961.0 | 47,422.5 | 1.01 | 49.35 | 60.62 |
| random | 1000000 | csr_level | localized | 0.01% | 2 | 2694 → 2694 | 960.5 | 964.5 | 21,600.5 | 1.00 | 22.39 | 27.48 |
| random | 1000000 | csr_level | localized | 0.01% | 4 | 2694 → 2694 | 963.3 | 964.3 | 12,002.5 | 1.00 | 12.45 | 15.28 |
| random | 1000000 | csr_level | localized | 0.01% | 6 | 2694 → 2694 | 967.4 | 965.6 | 8,968.5 | 1.00 | 9.29 | 11.40 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 58534 → 58775 | 11,773.9 | 11,810.7 | 47,178.0 | 1.00 | 3.99 | 4.55 |
| random | 1000000 | csr_level | localized | 0.1% | 2 | 58534 → 58775 | 9,673.4 | 9,734.1 | 21,696.9 | 0.99 | 2.23 | 2.62 |
| random | 1000000 | csr_level | localized | 0.1% | 4 | 58534 → 58775 | 8,718.4 | 8,722.3 | 12,052.2 | 1.00 | 1.38 | 1.65 |
| random | 1000000 | csr_level | localized | 0.1% | 6 | 58534 → 58775 | 8,450.9 | 8,533.9 | 8,956.6 | 0.99 | 1.05 | 1.26 |
| random | 1000000 | csr_level | localized | 1% | 1 | 1049201 → 1078107 | 146,524.2 | 53,850.3 | 47,197.8 | 2.72 | 0.88 | 1.16 |
| random | 1000000 | csr_level | localized | 1% | 2 | 1049201 → 1078107 | 115,634.3 | 37,869.9 | 21,563.9 | 3.05 | 0.57 | 0.87 |
| random | 1000000 | csr_level | localized | 1% | 4 | 1049201 → 1078107 | 82,991.3 | 28,906.1 | 12,006.0 | 2.87 | 0.42 | 0.76 |
| random | 1000000 | csr_level | localized | 1% | 6 | 1049201 → 1078107 | 72,026.9 | 26,044.7 | 8,937.0 | 2.77 | 0.34 | 0.69 |
| reconvergent | 100000 | csr | critical | 0.01% | 1 | 136503 → 154251 | 16,608.1 | 8,237.8 | 6,075.2 | 2.02 | 0.74 | 0.74 |
| reconvergent | 100000 | csr | critical | 0.01% | 2 | 136503 → 154251 | 13,234.7 | 4,983.3 | 3,374.3 | 2.66 | 0.68 | 0.68 |
| reconvergent | 100000 | csr | critical | 0.01% | 4 | 136503 → 154251 | 9,178.1 | 3,111.7 | 2,046.5 | 2.95 | 0.66 | 0.66 |
| reconvergent | 100000 | csr | critical | 0.01% | 6 | 136503 → 154251 | 9,236.7 | 3,034.9 | 2,029.8 | 3.04 | 0.67 | 0.67 |
| reconvergent | 100000 | csr | critical | 0.1% | 1 | 168334 → 179707 | 20,189.2 | 8,944.7 | 6,003.4 | 2.26 | 0.67 | 0.68 |
| reconvergent | 100000 | csr | critical | 0.1% | 2 | 168334 → 179707 | 15,990.2 | 5,682.3 | 3,460.2 | 2.81 | 0.61 | 0.62 |
| reconvergent | 100000 | csr | critical | 0.1% | 4 | 168334 → 179707 | 11,010.7 | 3,531.8 | 2,030.0 | 3.12 | 0.57 | 0.59 |
| reconvergent | 100000 | csr | critical | 0.1% | 6 | 168334 → 179707 | 10,965.9 | 3,543.6 | 2,045.0 | 3.09 | 0.58 | 0.59 |
| reconvergent | 100000 | csr | critical | 1% | 1 | 188266 → 193467 | 22,547.1 | 10,040.9 | 6,026.6 | 2.25 | 0.60 | 0.65 |
| reconvergent | 100000 | csr | critical | 1% | 2 | 188266 → 193467 | 17,555.3 | 6,423.6 | 3,369.3 | 2.73 | 0.52 | 0.60 |
| reconvergent | 100000 | csr | critical | 1% | 4 | 188266 → 193467 | 11,961.0 | 4,265.8 | 2,022.1 | 2.80 | 0.47 | 0.58 |
| reconvergent | 100000 | csr | critical | 1% | 6 | 188266 → 193467 | 12,011.5 | 4,304.9 | 2,035.5 | 2.79 | 0.47 | 0.58 |
| reconvergent | 100000 | csr | distributed | 0.01% | 1 | 1107 → 1107 | 165.7 | 165.8 | 6,194.2 | 1.00 | 37.36 | 40.51 |
| reconvergent | 100000 | csr | distributed | 0.01% | 2 | 1107 → 1107 | 166.0 | 162.9 | 3,521.4 | 1.02 | 21.62 | 23.46 |
| reconvergent | 100000 | csr | distributed | 0.01% | 4 | 1107 → 1107 | 164.6 | 165.4 | 2,071.3 | 1.00 | 12.52 | 13.59 |
| reconvergent | 100000 | csr | distributed | 0.01% | 6 | 1107 → 1107 | 165.4 | 173.6 | 2,079.7 | 0.95 | 11.98 | 12.95 |
| reconvergent | 100000 | csr | distributed | 0.1% | 1 | 12792 → 13288 | 1,460.1 | 1,492.4 | 6,115.4 | 0.98 | 4.10 | 4.38 |
| reconvergent | 100000 | csr | distributed | 0.1% | 2 | 12792 → 13288 | 1,437.2 | 1,437.9 | 3,497.5 | 1.00 | 2.43 | 2.61 |
| reconvergent | 100000 | csr | distributed | 0.1% | 4 | 12792 → 13288 | 1,435.8 | 1,430.7 | 2,067.8 | 1.00 | 1.45 | 1.55 |
| reconvergent | 100000 | csr | distributed | 0.1% | 6 | 12792 → 13288 | 1,449.3 | 2,033.0 | 2,078.8 | 0.71 | 1.02 | 1.07 |
| reconvergent | 100000 | csr | distributed | 1% | 1 | 161035 → 181892 | 20,206.8 | 10,164.9 | 6,105.6 | 1.99 | 0.60 | 0.65 |
| reconvergent | 100000 | csr | distributed | 1% | 2 | 161035 → 181892 | 16,004.4 | 6,616.0 | 3,427.9 | 2.42 | 0.52 | 0.59 |
| reconvergent | 100000 | csr | distributed | 1% | 4 | 161035 → 181892 | 11,654.6 | 4,480.5 | 2,050.9 | 2.60 | 0.46 | 0.56 |
| reconvergent | 100000 | csr | distributed | 1% | 6 | 161035 → 181892 | 11,698.2 | 4,448.9 | 2,043.1 | 2.63 | 0.46 | 0.56 |
| reconvergent | 100000 | csr | localized | 0.01% | 1 | 826 → 826 | 118.1 | 116.0 | 6,154.6 | 1.02 | 53.05 | 58.83 |
| reconvergent | 100000 | csr | localized | 0.01% | 2 | 826 → 826 | 119.4 | 119.3 | 3,507.3 | 1.00 | 29.40 | 32.59 |
| reconvergent | 100000 | csr | localized | 0.01% | 4 | 826 → 826 | 124.6 | 116.9 | 2,055.2 | 1.07 | 17.59 | 19.52 |
| reconvergent | 100000 | csr | localized | 0.01% | 6 | 826 → 826 | 120.9 | 118.2 | 2,060.8 | 1.02 | 17.43 | 19.35 |
| reconvergent | 100000 | csr | localized | 0.1% | 1 | 13527 → 21346 | 1,593.4 | 1,937.4 | 6,217.7 | 0.82 | 3.21 | 3.36 |
| reconvergent | 100000 | csr | localized | 0.1% | 2 | 13527 → 21346 | 1,552.2 | 1,523.5 | 3,481.7 | 1.02 | 2.29 | 2.42 |
| reconvergent | 100000 | csr | localized | 0.1% | 4 | 13527 → 21346 | 1,555.0 | 1,224.0 | 2,084.1 | 1.27 | 1.70 | 1.84 |
| reconvergent | 100000 | csr | localized | 0.1% | 6 | 13527 → 21346 | 1,570.4 | 1,490.0 | 2,087.3 | 1.05 | 1.40 | 1.49 |
| reconvergent | 100000 | csr | localized | 1% | 1 | 69800 → 90254 | 9,213.7 | 6,087.7 | 6,112.7 | 1.51 | 1.00 | 1.13 |
| reconvergent | 100000 | csr | localized | 1% | 2 | 69800 → 90254 | 7,667.4 | 4,090.1 | 3,476.8 | 1.87 | 0.85 | 1.02 |
| reconvergent | 100000 | csr | localized | 1% | 4 | 69800 → 90254 | 6,027.0 | 2,815.9 | 2,035.2 | 2.14 | 0.72 | 0.94 |
| reconvergent | 100000 | csr | localized | 1% | 6 | 69800 → 90254 | 5,917.1 | 2,789.6 | 2,041.8 | 2.12 | 0.73 | 0.96 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 1 | 136503 → 156846 | 8,801.2 | 3,549.5 | 2,737.3 | 2.48 | 0.77 | 0.77 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 2 | 136503 → 156846 | 9,935.7 | 2,168.5 | 1,560.3 | 4.58 | 0.72 | 0.72 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 4 | 136503 → 156846 | 8,463.8 | 1,413.0 | 1,003.6 | 5.99 | 0.71 | 0.72 |
| reconvergent | 100000 | csr_level | critical | 0.01% | 6 | 136503 → 156846 | 8,507.1 | 1,585.9 | 999.5 | 5.36 | 0.63 | 0.64 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 1 | 168334 → 182279 | 10,837.1 | 3,714.5 | 2,738.7 | 2.92 | 0.74 | 0.76 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 2 | 168334 → 182279 | 12,145.4 | 2,372.8 | 1,558.7 | 5.12 | 0.66 | 0.69 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 4 | 168334 → 182279 | 10,210.5 | 1,624.4 | 994.8 | 6.29 | 0.61 | 0.65 |
| reconvergent | 100000 | csr_level | critical | 0.1% | 6 | 168334 → 182279 | 10,283.8 | 1,652.3 | 998.8 | 6.22 | 0.60 | 0.64 |
| reconvergent | 100000 | csr_level | critical | 1% | 1 | 188266 → 194690 | 12,429.6 | 4,460.6 | 2,754.6 | 2.79 | 0.62 | 0.76 |
| reconvergent | 100000 | csr_level | critical | 1% | 2 | 188266 → 194690 | 13,868.9 | 3,166.7 | 1,563.2 | 4.38 | 0.49 | 0.67 |
| reconvergent | 100000 | csr_level | critical | 1% | 4 | 188266 → 194690 | 11,797.7 | 2,373.7 | 995.6 | 4.97 | 0.42 | 0.64 |
| reconvergent | 100000 | csr_level | critical | 1% | 6 | 188266 → 194690 | 11,817.0 | 2,364.5 | 1,006.8 | 5.00 | 0.43 | 0.65 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 1 | 1107 → 1107 | 156.7 | 144.5 | 2,746.3 | 1.08 | 19.01 | 20.78 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 2 | 1107 → 1107 | 154.0 | 153.3 | 1,556.8 | 1.00 | 10.16 | 11.05 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 4 | 1107 → 1107 | 155.7 | 144.3 | 995.1 | 1.08 | 6.89 | 7.54 |
| reconvergent | 100000 | csr_level | distributed | 0.01% | 6 | 1107 → 1107 | 154.2 | 144.9 | 1,009.8 | 1.06 | 6.97 | 7.62 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 1 | 12792 → 13961 | 1,185.6 | 1,200.9 | 2,739.8 | 0.99 | 2.28 | 2.50 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 2 | 12792 → 13961 | 1,192.0 | 1,212.9 | 1,568.8 | 0.98 | 1.29 | 1.42 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 4 | 12792 → 13961 | 1,199.6 | 1,148.8 | 991.7 | 1.04 | 0.86 | 0.95 |
| reconvergent | 100000 | csr_level | distributed | 0.1% | 6 | 12792 → 13961 | 1,206.4 | 1,139.9 | 997.0 | 1.06 | 0.87 | 0.96 |
| reconvergent | 100000 | csr_level | distributed | 1% | 1 | 161035 → 185137 | 11,082.7 | 4,986.8 | 2,740.0 | 2.22 | 0.55 | 0.67 |
| reconvergent | 100000 | csr_level | distributed | 1% | 2 | 161035 → 185137 | 12,074.1 | 3,516.5 | 1,538.6 | 3.43 | 0.44 | 0.59 |
| reconvergent | 100000 | csr_level | distributed | 1% | 4 | 161035 → 185137 | 10,672.1 | 2,646.5 | 1,001.9 | 4.03 | 0.38 | 0.57 |
| reconvergent | 100000 | csr_level | distributed | 1% | 6 | 161035 → 185137 | 10,576.4 | 2,673.8 | 1,002.3 | 3.96 | 0.37 | 0.56 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 1 | 826 → 826 | 103.6 | 102.4 | 2,731.3 | 1.01 | 26.68 | 29.59 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 2 | 826 → 826 | 107.7 | 103.6 | 1,558.5 | 1.04 | 15.04 | 16.64 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 4 | 826 → 826 | 107.5 | 102.0 | 1,005.0 | 1.05 | 9.85 | 10.90 |
| reconvergent | 100000 | csr_level | localized | 0.01% | 6 | 826 → 826 | 114.0 | 100.0 | 1,004.7 | 1.14 | 10.04 | 11.13 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 1 | 13527 → 27911 | 939.0 | 952.6 | 2,740.0 | 0.99 | 2.88 | 3.13 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 2 | 13527 → 27911 | 1,049.0 | 757.2 | 1,557.1 | 1.39 | 2.06 | 2.29 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 4 | 13527 → 27911 | 1,037.4 | 614.3 | 999.0 | 1.69 | 1.63 | 1.86 |
| reconvergent | 100000 | csr_level | localized | 0.1% | 6 | 13527 → 27911 | 1,048.3 | 604.7 | 1,008.2 | 1.73 | 1.67 | 1.91 |
| reconvergent | 100000 | csr_level | localized | 1% | 1 | 69800 → 90863 | 5,197.9 | 3,058.1 | 2,754.8 | 1.70 | 0.90 | 1.04 |
| reconvergent | 100000 | csr_level | localized | 1% | 2 | 69800 → 90863 | 5,789.9 | 1,992.3 | 1,556.5 | 2.91 | 0.78 | 0.98 |
| reconvergent | 100000 | csr_level | localized | 1% | 4 | 69800 → 90863 | 4,848.6 | 1,438.0 | 999.7 | 3.37 | 0.70 | 0.98 |
| reconvergent | 100000 | csr_level | localized | 1% | 6 | 69800 → 90863 | 4,876.6 | 1,451.2 | 1,002.9 | 3.36 | 0.69 | 0.96 |
| reconvergent | 1000000 | csr | critical | 0.01% | 1 | 1237510 → 1530261 | 446,568.9 | 199,991.5 | 154,084.2 | 2.23 | 0.77 | 0.77 |
| reconvergent | 1000000 | csr | critical | 0.01% | 2 | 1237510 → 1530261 | 271,324.8 | 111,647.9 | 84,852.7 | 2.43 | 0.76 | 0.76 |
| reconvergent | 1000000 | csr | critical | 0.01% | 4 | 1237510 → 1530261 | 162,049.0 | 66,432.5 | 48,676.8 | 2.44 | 0.73 | 0.74 |
| reconvergent | 1000000 | csr | critical | 0.01% | 6 | 1237510 → 1530261 | 121,757.3 | 55,373.5 | 41,449.6 | 2.20 | 0.75 | 0.75 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 1648663 → 1780961 | 635,693.0 | 223,126.9 | 154,470.7 | 2.85 | 0.69 | 0.70 |
| reconvergent | 1000000 | csr | critical | 0.1% | 2 | 1648663 → 1780961 | 345,270.8 | 124,824.0 | 84,592.2 | 2.77 | 0.68 | 0.69 |
| reconvergent | 1000000 | csr | critical | 0.1% | 4 | 1648663 → 1780961 | 198,954.9 | 73,466.6 | 48,155.1 | 2.71 | 0.66 | 0.67 |
| reconvergent | 1000000 | csr | critical | 0.1% | 6 | 1648663 → 1780961 | 149,584.5 | 61,331.4 | 41,319.4 | 2.44 | 0.67 | 0.69 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 1877097 → 1933829 | 732,458.7 | 248,311.5 | 154,392.2 | 2.95 | 0.62 | 0.66 |
| reconvergent | 1000000 | csr | critical | 1% | 2 | 1877097 → 1933829 | 385,609.4 | 145,633.9 | 83,649.8 | 2.65 | 0.57 | 0.65 |
| reconvergent | 1000000 | csr | critical | 1% | 4 | 1877097 → 1933829 | 229,577.2 | 92,110.0 | 48,578.0 | 2.49 | 0.53 | 0.64 |
| reconvergent | 1000000 | csr | critical | 1% | 6 | 1877097 → 1933829 | 176,207.5 | 78,768.5 | 41,480.5 | 2.24 | 0.53 | 0.66 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 1 | 7687 → 7687 | 2,640.5 | 2,640.4 | 154,082.8 | 1.00 | 58.36 | 63.32 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 2 | 7687 → 7687 | 2,647.4 | 2,662.3 | 82,722.8 | 0.99 | 31.07 | 33.70 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 4 | 7687 → 7687 | 2,652.4 | 2,631.6 | 48,297.3 | 1.01 | 18.35 | 19.93 |
| reconvergent | 1000000 | csr | distributed | 0.01% | 6 | 7687 → 7687 | 2,656.7 | 2,650.4 | 41,527.1 | 1.00 | 15.67 | 17.00 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 374199 → 457638 | 116,607.1 | 110,137.9 | 153,871.6 | 1.06 | 1.40 | 1.42 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 2 | 374199 → 457638 | 82,237.8 | 72,917.0 | 83,799.0 | 1.13 | 1.15 | 1.18 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 4 | 374199 → 457638 | 54,997.1 | 48,819.1 | 48,704.6 | 1.13 | 1.00 | 1.03 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 6 | 374199 → 457638 | 43,503.2 | 40,674.6 | 41,651.7 | 1.07 | 1.02 | 1.07 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 1508836 → 1813562 | 560,675.6 | 240,722.2 | 153,412.9 | 2.33 | 0.64 | 0.68 |
| reconvergent | 1000000 | csr | distributed | 1% | 2 | 1508836 → 1813562 | 335,288.2 | 141,599.6 | 83,571.7 | 2.37 | 0.59 | 0.67 |
| reconvergent | 1000000 | csr | distributed | 1% | 4 | 1508836 → 1813562 | 207,167.5 | 90,228.0 | 48,926.5 | 2.30 | 0.54 | 0.66 |
| reconvergent | 1000000 | csr | distributed | 1% | 6 | 1508836 → 1813562 | 159,127.5 | 78,453.5 | 41,570.1 | 2.03 | 0.53 | 0.67 |
| reconvergent | 1000000 | csr | localized | 0.01% | 1 | 11514 → 11514 | 3,890.9 | 3,863.2 | 153,591.7 | 1.01 | 39.76 | 41.63 |
| reconvergent | 1000000 | csr | localized | 0.01% | 2 | 11514 → 11514 | 3,216.2 | 3,217.1 | 82,905.3 | 1.00 | 25.77 | 27.24 |
| reconvergent | 1000000 | csr | localized | 0.01% | 4 | 11514 → 11514 | 3,269.9 | 3,236.9 | 48,704.2 | 1.01 | 15.05 | 15.90 |
| reconvergent | 1000000 | csr | localized | 0.01% | 6 | 11514 → 11514 | 3,224.1 | 3,243.6 | 41,448.6 | 0.99 | 12.78 | 13.50 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 105338 → 105338 | 33,162.4 | 33,203.8 | 153,561.2 | 1.00 | 4.62 | 4.84 |
| reconvergent | 1000000 | csr | localized | 0.1% | 2 | 105338 → 105338 | 24,329.6 | 24,623.8 | 82,463.3 | 0.99 | 3.35 | 3.56 |
| reconvergent | 1000000 | csr | localized | 0.1% | 4 | 105338 → 105338 | 17,306.5 | 17,533.4 | 48,261.0 | 0.99 | 2.75 | 3.00 |
| reconvergent | 1000000 | csr | localized | 0.1% | 6 | 105338 → 105338 | 15,348.3 | 15,282.8 | 41,399.2 | 1.00 | 2.71 | 3.00 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 795586 → 1050213 | 295,884.9 | 152,771.1 | 154,187.8 | 1.94 | 1.01 | 1.11 |
| reconvergent | 1000000 | csr | localized | 1% | 2 | 795586 → 1050213 | 182,069.2 | 92,012.5 | 83,011.6 | 1.98 | 0.90 | 1.06 |
| reconvergent | 1000000 | csr | localized | 1% | 4 | 795586 → 1050213 | 118,537.3 | 61,060.4 | 48,920.0 | 1.94 | 0.80 | 1.04 |
| reconvergent | 1000000 | csr | localized | 1% | 6 | 795586 → 1050213 | 91,024.4 | 53,770.9 | 41,631.5 | 1.69 | 0.77 | 1.05 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 1 | 1237510 → 1569931 | 122,705.8 | 43,286.3 | 32,665.1 | 2.83 | 0.75 | 0.76 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 2 | 1237510 → 1569931 | 96,786.9 | 25,022.2 | 15,647.5 | 3.87 | 0.63 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 4 | 1237510 → 1569931 | 72,523.5 | 14,940.6 | 9,152.5 | 4.85 | 0.61 | 0.62 |
| reconvergent | 1000000 | csr_level | critical | 0.01% | 6 | 1237510 → 1569931 | 67,374.2 | 11,907.6 | 7,371.2 | 5.66 | 0.62 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 1648663 → 1813372 | 161,974.4 | 45,821.8 | 32,593.9 | 3.53 | 0.71 | 0.74 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 2 | 1648663 → 1813372 | 122,893.4 | 26,614.7 | 16,057.9 | 4.62 | 0.60 | 0.64 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 4 | 1648663 → 1813372 | 87,568.6 | 16,357.6 | 9,090.8 | 5.35 | 0.56 | 0.62 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 6 | 1648663 → 1813372 | 83,547.9 | 13,190.5 | 7,380.0 | 6.33 | 0.56 | 0.64 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 1877097 → 1946264 | 191,926.7 | 59,288.1 | 32,601.7 | 3.24 | 0.55 | 0.75 |
| reconvergent | 1000000 | csr_level | critical | 1% | 2 | 1877097 → 1946264 | 146,900.1 | 40,627.8 | 15,699.1 | 3.62 | 0.39 | 0.63 |
| reconvergent | 1000000 | csr_level | critical | 1% | 4 | 1877097 → 1946264 | 107,833.7 | 30,802.8 | 9,030.5 | 3.50 | 0.29 | 0.60 |
| reconvergent | 1000000 | csr_level | critical | 1% | 6 | 1877097 → 1946264 | 104,188.1 | 27,707.5 | 7,366.6 | 3.76 | 0.27 | 0.62 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 1 | 7687 → 7687 | 1,819.9 | 1,827.7 | 32,674.1 | 1.00 | 17.88 | 20.34 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 2 | 7687 → 7687 | 1,815.0 | 1,806.8 | 15,709.3 | 1.00 | 8.69 | 9.90 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 4 | 7687 → 7687 | 1,814.3 | 1,808.8 | 9,117.6 | 1.00 | 5.04 | 5.73 |
| reconvergent | 1000000 | csr_level | distributed | 0.01% | 6 | 7687 → 7687 | 1,811.5 | 1,849.9 | 7,352.7 | 0.98 | 3.97 | 4.52 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 374199 → 627197 | 40,158.5 | 32,918.9 | 32,984.4 | 1.22 | 1.00 | 1.06 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 2 | 374199 → 627197 | 33,281.1 | 24,706.9 | 15,695.4 | 1.35 | 0.64 | 0.68 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 4 | 374199 → 627197 | 25,832.4 | 18,794.3 | 9,080.3 | 1.37 | 0.48 | 0.53 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 6 | 374199 → 627197 | 23,858.8 | 16,995.3 | 7,361.6 | 1.40 | 0.43 | 0.48 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 1508836 → 1851885 | 168,709.5 | 69,034.2 | 33,153.2 | 2.44 | 0.48 | 0.64 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 2 | 1508836 → 1851885 | 132,296.0 | 46,213.9 | 15,599.0 | 2.86 | 0.34 | 0.53 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 4 | 1508836 → 1851885 | 102,039.3 | 33,802.1 | 9,100.5 | 3.02 | 0.27 | 0.53 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 6 | 1508836 → 1851885 | 95,390.7 | 30,119.2 | 7,371.6 | 3.17 | 0.24 | 0.55 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 1 | 11514 → 11514 | 1,927.7 | 1,937.2 | 33,042.8 | 1.00 | 17.06 | 18.43 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 2 | 11514 → 11514 | 1,748.0 | 1,747.0 | 15,706.3 | 1.00 | 8.99 | 9.80 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 4 | 11514 → 11514 | 1,778.4 | 1,750.6 | 9,041.9 | 1.02 | 5.17 | 5.63 |
| reconvergent | 1000000 | csr_level | localized | 0.01% | 6 | 11514 → 11514 | 1,759.2 | 1,744.6 | 7,348.0 | 1.01 | 4.21 | 4.59 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 105338 → 105338 | 13,667.2 | 13,655.8 | 32,930.9 | 1.00 | 2.41 | 2.66 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 2 | 105338 → 105338 | 11,534.9 | 11,640.4 | 15,544.0 | 0.99 | 1.34 | 1.50 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 4 | 105338 → 105338 | 9,364.5 | 9,175.5 | 9,118.0 | 1.02 | 0.99 | 1.16 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 6 | 105338 → 105338 | 8,845.1 | 8,754.3 | 7,367.8 | 1.01 | 0.84 | 0.99 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 795586 → 1069623 | 90,733.1 | 43,397.4 | 32,642.7 | 2.09 | 0.75 | 1.03 |
| reconvergent | 1000000 | csr_level | localized | 1% | 2 | 795586 → 1069623 | 73,665.7 | 29,780.3 | 15,713.1 | 2.47 | 0.53 | 0.86 |
| reconvergent | 1000000 | csr_level | localized | 1% | 4 | 795586 → 1069623 | 57,415.7 | 22,480.2 | 9,082.3 | 2.55 | 0.40 | 0.84 |
| reconvergent | 1000000 | csr_level | localized | 1% | 6 | 795586 → 1069623 | 54,295.4 | 20,067.5 | 7,346.0 | 2.71 | 0.37 | 0.87 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 69.6 |
| layered | 1000000 | 653.2 |
| random | 100000 | 71.4 |
| random | 1000000 | 667.3 |
| reconvergent | 100000 | 69.3 |
| reconvergent | 1000000 | 654.9 |

126 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_hybrid/t6; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_hybrid/t2; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/full_recompute/level_parallel_spin_merged/t4; layered/100000/csr/incremental/parallel_hybrid/t6; layered/100000/csr/incremental/hybrid_buckets/t1; layered/100000/csr/incremental/parallel_buckets/t4; layered/100000/csr/incremental/parallel_buckets/t6; layered/100000/csr/full_recompute/level_parallel_spin_merged/t6

