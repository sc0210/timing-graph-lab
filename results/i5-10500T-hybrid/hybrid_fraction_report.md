# Timing Graph Lab — results summary

- rows: 9828; commits: d5f01f287e88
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
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 647,814.5 | 155,006.8 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 73,721.3 | 155,047.9 | 2.10 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 40,696.7 | 155,000.7 | 3.81 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 733,821.5 | 154,657.6 | 0.21 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 600,579.2 | 153,458.7 | 0.26 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 354,539.8 | 156,468.5 | 0.44 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 386,090.9 | 168,226.8 | 0.44 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 54,506.8 | 167,611.2 | 3.08 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,161.2 | 167,709.3 | 8.32 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 477,492.5 | 167,563.9 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 352,921.5 | 168,575.4 | 0.48 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 363,756.9 | 168,214.7 | 0.46 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 645,038.1 | 156,496.0 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 117,009.1 | 154,889.0 | 1.32 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 34,727.6 | 154,908.7 | 4.46 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 730,796.2 | 155,014.5 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 560,481.1 | 156,647.6 | 0.28 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 292,311.1 | 154,978.4 | 0.53 |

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
| layered | 1000000 | critical | 0.1% | full recompute | 155,006.8 | 29,775.7 | 5.21 |
| layered | 1000000 | distributed | 0.1% | full recompute | 155,047.9 | 29,707.8 | 5.22 |
| layered | 1000000 | localized | 0.1% | full recompute | 155,000.7 | 29,743.3 | 5.21 |
| layered | 1000000 | critical | 1% | full recompute | 154,657.6 | 29,686.3 | 5.21 |
| layered | 1000000 | distributed | 1% | full recompute | 153,458.7 | 29,813.8 | 5.15 |
| layered | 1000000 | localized | 1% | full recompute | 156,468.5 | 29,655.5 | 5.28 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 244,287.7 | 43,070.6 | 5.67 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 82,696.5 | 29,067.8 | 2.84 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 66,066.3 | 16,089.2 | 4.11 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.2 | 269,486.4 | 57,891.9 | 4.65 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 268,808.5 | 68,308.6 | 3.94 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.2 | 164,335.3 | 39,411.2 | 4.17 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 248,095.3 | 43,452.0 | 5.71 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 72,491.8 | 28,210.5 | 2.57 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 40,763.1 | 14,896.6 | 2.74 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.3 | 273,312.2 | 57,501.7 | 4.75 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 266,635.4 | 68,811.1 | 3.87 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.3 | 166,220.1 | 39,535.0 | 4.20 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.4 | 244,493.2 | 44,369.4 | 5.51 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.4 | 75,217.6 | 29,558.9 | 2.54 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.4 | 40,617.9 | 15,173.9 | 2.68 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.4 | 270,535.5 | 58,062.7 | 4.66 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.4 | 274,478.4 | 69,456.5 | 3.95 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.4 | 170,561.3 | 39,798.4 | 4.29 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 245,755.5 | 45,259.9 | 5.43 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 72,618.5 | 29,784.5 | 2.44 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 40,568.0 | 14,894.7 | 2.72 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.5 | 266,752.8 | 58,414.9 | 4.57 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 269,322.5 | 70,001.9 | 3.85 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.5 | 168,420.4 | 41,817.1 | 4.03 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.7 | 250,894.0 | 47,467.0 | 5.29 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.7 | 71,916.1 | 28,076.8 | 2.56 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.7 | 40,712.8 | 14,924.7 | 2.73 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.7 | 269,393.5 | 59,184.9 | 4.55 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.7 | 287,839.1 | 75,636.6 | 3.81 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.7 | 164,204.4 | 40,399.4 | 4.06 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@1 | 493,606.4 | 107,689.8 | 4.58 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 77,230.5 | 29,250.2 | 2.64 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@1 | 41,269.2 | 14,886.5 | 2.77 |
| layered | 1000000 | critical | 1% | hybrid_buckets@1 | 528,768.6 | 118,031.6 | 4.48 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@1 | 568,467.7 | 159,914.0 | 3.55 |
| layered | 1000000 | localized | 1% | hybrid_buckets@1 | 347,581.8 | 90,597.2 | 3.84 |
| layered | 1000000 | critical | 0.1% | level_buckets | 647,814.5 | 149,682.2 | 4.33 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 73,721.3 | 28,543.1 | 2.58 |
| layered | 1000000 | localized | 0.1% | level_buckets | 40,696.7 | 14,912.6 | 2.73 |
| layered | 1000000 | critical | 1% | level_buckets | 733,821.5 | 177,782.5 | 4.13 |
| layered | 1000000 | distributed | 1% | level_buckets | 600,579.2 | 163,889.5 | 3.66 |
| layered | 1000000 | localized | 1% | level_buckets | 354,539.8 | 95,111.8 | 3.73 |
| random | 1000000 | critical | 0.1% | full recompute | 168,226.8 | 47,321.4 | 3.55 |
| random | 1000000 | distributed | 0.1% | full recompute | 167,611.2 | 47,276.2 | 3.55 |
| random | 1000000 | localized | 0.1% | full recompute | 167,709.3 | 47,308.3 | 3.55 |
| random | 1000000 | critical | 1% | full recompute | 167,563.9 | 47,307.0 | 3.54 |
| random | 1000000 | distributed | 1% | full recompute | 168,575.4 | 47,394.7 | 3.56 |
| random | 1000000 | localized | 1% | full recompute | 168,214.7 | 47,353.7 | 3.55 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 213,930.5 | 51,483.6 | 4.16 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 59,430.9 | 28,179.1 | 2.11 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 23,148.7 | 12,517.0 | 1.85 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.2 | 283,311.1 | 77,447.3 | 3.66 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 252,173.3 | 79,668.0 | 3.17 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.2 | 198,157.8 | 56,144.2 | 3.53 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 212,645.0 | 52,799.5 | 4.03 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 55,781.2 | 27,409.3 | 2.04 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 20,168.7 | 11,811.6 | 1.71 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.3 | 285,376.2 | 81,056.2 | 3.52 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 243,226.2 | 80,299.5 | 3.03 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.3 | 194,559.2 | 55,413.4 | 3.51 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.4 | 210,621.6 | 51,939.6 | 4.06 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.4 | 54,482.3 | 27,172.3 | 2.01 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.4 | 20,097.6 | 11,853.2 | 1.70 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.4 | 289,066.8 | 82,844.7 | 3.49 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.4 | 237,319.7 | 81,395.1 | 2.92 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.4 | 192,775.4 | 55,683.2 | 3.46 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 211,316.0 | 52,992.0 | 3.99 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 54,335.1 | 27,110.5 | 2.00 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 20,098.7 | 11,761.2 | 1.71 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.5 | 291,995.9 | 85,538.8 | 3.41 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 238,847.3 | 83,119.9 | 2.87 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.5 | 191,982.0 | 55,469.1 | 3.46 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.7 | 211,183.2 | 53,448.4 | 3.95 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.7 | 54,615.9 | 27,199.9 | 2.01 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.7 | 20,106.4 | 11,828.9 | 1.70 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.7 | 297,704.1 | 90,456.9 | 3.29 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.7 | 235,517.9 | 86,316.1 | 2.73 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.7 | 191,618.3 | 55,616.0 | 3.45 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@1 | 207,134.7 | 54,812.8 | 3.78 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 54,534.0 | 27,190.1 | 2.01 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@1 | 20,236.7 | 11,795.6 | 1.72 |
| random | 1000000 | critical | 1% | hybrid_buckets@1 | 305,163.0 | 100,958.5 | 3.02 |
| random | 1000000 | distributed | 1% | hybrid_buckets@1 | 237,260.5 | 100,430.0 | 2.36 |
| random | 1000000 | localized | 1% | hybrid_buckets@1 | 192,436.3 | 56,145.0 | 3.43 |
| random | 1000000 | critical | 0.1% | level_buckets | 386,090.9 | 147,502.3 | 2.62 |
| random | 1000000 | distributed | 0.1% | level_buckets | 54,506.8 | 27,194.2 | 2.00 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,161.2 | 11,790.2 | 1.71 |
| random | 1000000 | critical | 1% | level_buckets | 477,492.5 | 192,557.5 | 2.48 |
| random | 1000000 | distributed | 1% | level_buckets | 352,921.5 | 156,686.0 | 2.25 |
| random | 1000000 | localized | 1% | level_buckets | 363,756.9 | 146,424.5 | 2.48 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 156,496.0 | 32,643.5 | 4.79 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 154,889.0 | 32,733.4 | 4.73 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 154,908.7 | 32,643.5 | 4.75 |
| reconvergent | 1000000 | critical | 1% | full recompute | 155,014.5 | 32,591.4 | 4.76 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 156,647.6 | 32,710.0 | 4.79 |
| reconvergent | 1000000 | localized | 1% | full recompute | 154,978.4 | 32,630.1 | 4.75 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 249,730.2 | 48,438.0 | 5.16 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 141,179.3 | 34,948.3 | 4.04 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 41,089.2 | 14,482.0 | 2.84 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.2 | 275,209.6 | 61,842.8 | 4.45 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 278,191.9 | 72,221.7 | 3.85 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.2 | 172,802.5 | 45,648.3 | 3.79 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 252,997.4 | 48,550.4 | 5.21 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 121,714.5 | 33,928.4 | 3.59 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 34,863.9 | 13,684.0 | 2.55 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.3 | 278,839.8 | 61,633.7 | 4.52 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 276,634.0 | 72,096.6 | 3.84 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.3 | 175,901.2 | 45,922.9 | 3.83 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.4 | 247,254.6 | 49,033.8 | 5.04 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.4 | 117,001.8 | 34,538.9 | 3.39 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.4 | 34,028.2 | 13,662.2 | 2.49 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.4 | 273,112.3 | 62,227.5 | 4.39 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.4 | 269,373.1 | 72,590.6 | 3.71 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.4 | 174,337.8 | 46,281.9 | 3.77 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 248,761.3 | 49,844.4 | 4.99 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 116,000.3 | 36,196.1 | 3.20 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 34,754.7 | 14,000.8 | 2.48 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.5 | 273,662.0 | 63,328.3 | 4.32 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 272,120.8 | 74,128.0 | 3.67 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.5 | 170,930.1 | 47,041.9 | 3.63 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.7 | 261,098.3 | 53,130.2 | 4.91 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.7 | 116,642.6 | 39,246.1 | 2.97 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.7 | 34,909.4 | 13,716.7 | 2.55 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.7 | 279,371.2 | 63,946.9 | 4.37 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.7 | 297,459.1 | 84,561.2 | 3.52 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.7 | 176,334.6 | 48,720.4 | 3.62 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@1 | 481,830.0 | 119,356.8 | 4.04 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 119,597.6 | 40,664.1 | 2.94 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@1 | 33,249.6 | 13,634.7 | 2.44 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@1 | 509,054.3 | 129,541.1 | 3.93 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@1 | 575,863.9 | 169,613.5 | 3.40 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@1 | 290,306.3 | 93,134.2 | 3.12 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 645,038.1 | 162,261.3 | 3.98 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 117,009.1 | 39,490.1 | 2.96 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 34,727.6 | 13,779.2 | 2.52 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 730,796.2 | 193,813.6 | 3.77 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 560,481.1 | 168,742.0 | 3.32 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 292,311.1 | 90,617.4 | 3.23 |

## Experiment H — dense_fraction sweep

Incremental time per dense_fraction (or fraction/exit; µs, edits excluded where apply_us is recorded); level_buckets never sweeps; full = serial full recompute.

| topology | nodes | repr | dist | ratio | threads | level_buckets | hybrid_buckets@0.2 | hybrid_buckets@0.3 | hybrid_buckets@0.4 | hybrid_buckets@0.5 | hybrid_buckets@0.7 | hybrid_buckets@1 | full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 1000000 | csr | critical | 0.1% | 1 | 646,110.8 | 242,584.8 | 246,395.1 | 242,778.4 | 244,031.9 | 249,255.2 | 491,877.7 | 155,006.8 |
| layered | 1000000 | csr | critical | 1% | 1 | 717,483.0 | 253,090.8 | 256,756.9 | 254,093.8 | 250,397.8 | 253,201.5 | 511,862.0 | 154,657.6 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 71,975.9 | 80,974.1 | 70,759.3 | 73,498.5 | 70,889.5 | 70,190.5 | 75,430.6 | 155,047.9 |
| layered | 1000000 | csr | distributed | 1% | 1 | 584,041.6 | 252,400.3 | 250,055.0 | 257,776.8 | 252,761.2 | 271,335.3 | 551,370.4 | 153,458.7 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 39,211.6 | 64,605.7 | 39,267.4 | 39,150.6 | 39,107.3 | 39,229.4 | 39,739.9 | 155,000.7 |
| layered | 1000000 | csr | localized | 1% | 1 | 340,280.3 | 150,323.6 | 151,965.2 | 156,380.0 | 154,180.5 | 150,144.8 | 333,449.4 | 156,468.5 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 147,978.2 | 41,376.8 | 41,745.3 | 42,647.9 | 43,542.1 | 45,784.9 | 106,001.3 | 29,775.7 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 161,625.9 | 41,848.0 | 41,608.7 | 41,965.9 | 42,169.3 | 43,284.7 | 102,090.5 | 29,686.3 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 26,777.0 | 27,308.9 | 26,468.5 | 27,790.7 | 28,024.4 | 26,326.7 | 27,438.4 | 29,707.8 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 147,109.1 | 51,670.3 | 52,259.1 | 52,701.6 | 53,339.0 | 59,032.4 | 143,282.0 | 29,813.8 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 13,755.8 | 14,929.3 | 13,742.4 | 13,997.4 | 13,735.6 | 13,763.4 | 13,691.9 | 29,743.3 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 84,495.3 | 28,837.7 | 29,010.2 | 29,089.6 | 31,110.6 | 29,955.8 | 79,549.5 | 29,655.5 |
| random | 1000000 | csr | critical | 0.1% | 1 | 384,386.9 | 212,250.3 | 210,941.1 | 208,899.0 | 209,640.9 | 209,459.9 | 205,435.3 | 168,226.8 |
| random | 1000000 | csr | critical | 1% | 1 | 461,054.1 | 266,995.1 | 269,040.4 | 272,589.8 | 275,622.0 | 281,299.6 | 288,680.6 | 167,563.9 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 52,743.6 | 57,672.5 | 54,017.9 | 52,718.3 | 52,538.9 | 52,855.0 | 52,778.6 | 167,611.2 |
| random | 1000000 | csr | distributed | 1% | 1 | 336,137.2 | 235,430.8 | 226,399.3 | 220,480.9 | 221,718.2 | 218,755.0 | 220,412.7 | 168,575.4 |
| random | 1000000 | csr | localized | 0.1% | 1 | 18,700.2 | 21,708.8 | 18,729.7 | 18,622.6 | 18,628.2 | 18,653.4 | 18,787.1 | 167,709.3 |
| random | 1000000 | csr | localized | 1% | 1 | 350,181.1 | 184,570.2 | 180,901.4 | 179,192.6 | 178,155.0 | 178,115.8 | 178,842.3 | 168,214.7 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 145,923.9 | 49,909.8 | 51,234.8 | 50,360.8 | 51,421.6 | 51,867.3 | 53,229.4 | 47,321.4 |
| random | 1000000 | csr_level | critical | 1% | 1 | 177,688.9 | 62,576.4 | 66,150.5 | 67,986.4 | 70,712.0 | 75,513.4 | 86,074.8 | 47,307.0 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 25,395.8 | 26,392.3 | 25,573.9 | 25,369.8 | 25,301.9 | 25,410.4 | 25,406.6 | 47,276.2 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 139,840.9 | 62,917.2 | 63,139.2 | 64,592.5 | 66,199.4 | 69,452.1 | 83,612.2 | 47,394.7 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 10,357.9 | 11,100.1 | 10,377.6 | 10,411.5 | 10,318.6 | 10,395.6 | 10,358.9 | 47,308.3 |
| random | 1000000 | csr_level | localized | 1% | 1 | 133,236.9 | 42,990.1 | 42,238.0 | 42,368.4 | 42,292.2 | 42,440.2 | 42,927.3 | 47,353.7 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 643,328.2 | 247,994.1 | 251,282.9 | 245,552.6 | 247,053.7 | 259,383.0 | 480,137.4 | 156,496.0 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 714,543.5 | 258,663.2 | 262,514.5 | 256,825.9 | 257,400.8 | 263,138.1 | 492,853.9 | 155,014.5 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 115,283.2 | 139,456.3 | 119,927.8 | 115,266.4 | 114,281.0 | 114,913.4 | 117,878.7 | 154,889.0 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 543,912.1 | 261,637.2 | 259,907.2 | 252,900.0 | 255,653.0 | 280,913.5 | 558,828.2 | 156,647.6 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 33,254.4 | 39,613.1 | 33,342.8 | 32,555.7 | 33,273.2 | 33,443.4 | 31,783.4 | 154,908.7 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 278,174.5 | 158,718.6 | 161,380.6 | 159,954.3 | 156,780.1 | 162,212.1 | 276,269.1 | 154,978.4 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 160,573.1 | 46,753.7 | 46,853.5 | 47,354.6 | 48,131.5 | 51,452.5 | 117,635.4 | 32,643.5 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 178,019.2 | 46,062.1 | 45,785.2 | 46,525.4 | 47,193.7 | 48,233.2 | 113,741.9 | 32,591.4 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 37,723.0 | 33,193.4 | 32,151.2 | 32,779.5 | 34,433.2 | 37,482.2 | 38,858.9 | 32,733.4 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 152,160.9 | 55,624.6 | 55,032.4 | 56,031.0 | 57,176.5 | 68,065.5 | 152,651.4 | 32,710.0 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 12,502.0 | 13,187.0 | 12,396.6 | 12,375.6 | 12,720.7 | 12,435.4 | 12,340.7 | 32,643.5 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 78,849.7 | 33,926.8 | 34,144.5 | 34,460.5 | 35,037.5 | 37,125.4 | 81,364.6 | 32,630.1 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 1000000 | 640.2 |
| random | 1000000 | 649.2 |
| reconvergent | 1000000 | 638.5 |

7 configuration(s) with CV > 10% (median > 100 µs): layered/1000000/csr_level/incremental/level_buckets/t1; layered/1000000/csr_level/full_recompute/pull/t1; layered/1000000/csr_level/incremental/level_buckets/t1; layered/1000000/csr/incremental/hybrid_buckets@0.5/t1; reconvergent/1000000/csr/incremental/hybrid_buckets@0.2/t1; random/1000000/csr/incremental/hybrid_buckets@0.4/t1; random/1000000/csr/incremental/hybrid_buckets@0.5/t1

