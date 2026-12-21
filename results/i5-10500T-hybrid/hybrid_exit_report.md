# Timing Graph Lab — results summary

- rows: 8190; commits: 6d3c37a3a571, 7119165bab30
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
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999085 | 1712759 | 994600 | 643,384.3 | 153,885.4 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999060 | 240570 | 62015 | 77,620.0 | 153,552.1 | 1.98 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 41,495.6 | 154,333.2 | 3.72 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999414 | 1901230 | 998449 | 729,914.0 | 153,419.0 | 0.21 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999348 | 1605092 | 775632 | 577,990.9 | 154,034.4 | 0.27 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 990464 | 936536 | 534673 | 340,403.8 | 154,166.0 | 0.45 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984347 | 1112611 | 981827 | 383,631.4 | 168,212.3 | 0.44 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 181814 | 46047 | 54,619.3 | 167,942.9 | 3.07 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 58534 | 14953 | 20,155.0 | 169,330.2 | 8.40 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 987951 | 1338564 | 985717 | 478,252.7 | 168,275.4 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 1030288 | 521328 | 351,975.2 | 167,926.2 | 0.48 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984307 | 1049201 | 980108 | 365,678.6 | 168,264.8 | 0.46 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999265 | 1648663 | 989429 | 651,908.3 | 155,659.5 | 0.24 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999011 | 374199 | 111806 | 118,414.2 | 155,556.0 | 1.31 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 33,514.4 | 155,431.4 | 4.64 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999732 | 1877097 | 998754 | 740,521.1 | 155,562.1 | 0.21 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1508836 | 714965 | 571,788.3 | 155,605.1 | 0.27 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 992699 | 795586 | 378140 | 294,468.3 | 155,003.5 | 0.53 |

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
| layered | 1000000 | critical | 0.1% | full recompute | 153,885.4 | 29,508.1 | 5.22 |
| layered | 1000000 | distributed | 0.1% | full recompute | 153,552.1 | 29,494.4 | 5.21 |
| layered | 1000000 | localized | 0.1% | full recompute | 154,333.2 | 29,574.3 | 5.22 |
| layered | 1000000 | critical | 1% | full recompute | 153,419.0 | 29,553.7 | 5.19 |
| layered | 1000000 | distributed | 1% | full recompute | 154,034.4 | 29,507.9 | 5.22 |
| layered | 1000000 | localized | 1% | full recompute | 154,166.0 | 29,527.9 | 5.22 |
| layered | 1000000 | critical | 0.1% | level_buckets | 643,384.3 | 150,859.8 | 4.26 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 77,620.0 | 29,021.4 | 2.67 |
| layered | 1000000 | localized | 0.1% | level_buckets | 41,495.6 | 14,922.4 | 2.78 |
| layered | 1000000 | critical | 1% | level_buckets | 729,914.0 | 179,333.8 | 4.07 |
| layered | 1000000 | distributed | 1% | level_buckets | 577,990.9 | 162,999.0 | 3.55 |
| layered | 1000000 | localized | 1% | level_buckets | 340,403.8 | 96,287.1 | 3.54 |
| random | 1000000 | critical | 0.1% | full recompute | 168,212.3 | 47,242.8 | 3.56 |
| random | 1000000 | distributed | 0.1% | full recompute | 167,942.9 | 47,392.5 | 3.54 |
| random | 1000000 | localized | 0.1% | full recompute | 169,330.2 | 47,530.6 | 3.56 |
| random | 1000000 | critical | 1% | full recompute | 168,275.4 | 47,424.3 | 3.55 |
| random | 1000000 | distributed | 1% | full recompute | 167,926.2 | 47,323.7 | 3.55 |
| random | 1000000 | localized | 1% | full recompute | 168,264.8 | 47,308.4 | 3.56 |
| random | 1000000 | critical | 0.1% | level_buckets | 383,631.4 | 145,970.6 | 2.63 |
| random | 1000000 | distributed | 0.1% | level_buckets | 54,619.3 | 27,206.0 | 2.01 |
| random | 1000000 | localized | 0.1% | level_buckets | 20,155.0 | 11,777.4 | 1.71 |
| random | 1000000 | critical | 1% | level_buckets | 478,252.7 | 192,534.6 | 2.48 |
| random | 1000000 | distributed | 1% | level_buckets | 351,975.2 | 156,932.4 | 2.24 |
| random | 1000000 | localized | 1% | level_buckets | 365,678.6 | 146,560.0 | 2.50 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 155,659.5 | 32,858.0 | 4.74 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 155,556.0 | 32,982.6 | 4.72 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 155,431.4 | 32,828.9 | 4.73 |
| reconvergent | 1000000 | critical | 1% | full recompute | 155,562.1 | 32,932.6 | 4.72 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 155,605.1 | 32,840.4 | 4.74 |
| reconvergent | 1000000 | localized | 1% | full recompute | 155,003.5 | 33,046.8 | 4.69 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 651,908.3 | 164,207.0 | 3.97 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 118,414.2 | 39,544.4 | 2.99 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 33,514.4 | 13,727.2 | 2.44 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 740,521.1 | 194,140.0 | 3.81 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 571,788.3 | 168,186.6 | 3.40 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 294,468.3 | 91,362.0 | 3.22 |

## Experiment H — dense_fraction sweep

Incremental time per dense_fraction (or fraction/exit; µs, edits excluded where apply_us is recorded); level_buckets never sweeps; full = serial full recompute.

| topology | nodes | repr | dist | ratio | threads | level_buckets | hybrid_buckets@0.3/0 | hybrid_buckets@0.3/0.05 | hybrid_buckets@0.3/0.1 | hybrid_buckets@0.3/0.2 | hybrid_buckets@0.3/0.3 | hybrid_buckets@0.4/0 | hybrid_buckets@0.4/0.05 | hybrid_buckets@0.4/0.1 | hybrid_buckets@0.4/0.2 | hybrid_buckets@0.4/0.3 | full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 1000000 | csr | critical | 0.1% | 1 | 641,669.5 | - | - | - | - | - | 216,031.9 | 215,593.3 | 220,300.0 | 219,537.7 | 241,178.1 | 153,885.4 |
| layered | 1000000 | csr | critical | 1% | 1 | 713,582.8 | - | - | - | - | - | 226,113.3 | 225,314.1 | 226,552.8 | 228,035.2 | 247,957.0 | 153,419.0 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 75,862.4 | - | - | - | - | - | 85,854.5 | 81,355.3 | 77,929.9 | 74,853.2 | 70,451.0 | 153,552.1 |
| layered | 1000000 | csr | distributed | 1% | 1 | 561,137.3 | - | - | - | - | - | 224,217.5 | 223,815.2 | 225,858.5 | 230,718.4 | 249,500.2 | 154,034.4 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 40,008.0 | - | - | - | - | - | 39,192.1 | 39,170.7 | 40,817.6 | 39,835.3 | 41,995.2 | 154,333.2 |
| layered | 1000000 | csr | localized | 1% | 1 | 326,169.5 | - | - | - | - | - | 135,769.7 | 135,720.3 | 134,588.4 | 135,702.5 | 137,430.0 | 154,166.0 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 149,134.3 | 39,598.4 | 39,597.6 | 39,600.9 | 40,330.2 | 42,130.2 | - | - | - | - | - | 29,508.1 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 163,092.0 | 39,126.9 | 39,515.6 | 40,794.1 | 39,668.7 | 41,818.9 | - | - | - | - | - | 29,553.7 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 27,241.9 | 27,581.7 | 27,166.6 | 27,196.8 | 27,329.0 | 26,236.0 | - | - | - | - | - | 29,494.4 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 146,067.6 | 47,958.2 | 47,981.5 | 48,190.1 | 50,045.2 | 54,092.2 | - | - | - | - | - | 29,507.9 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 13,764.4 | 13,719.1 | 13,777.7 | 13,735.3 | 13,834.4 | 13,953.9 | - | - | - | - | - | 29,574.3 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 85,789.4 | 28,256.5 | 28,174.9 | 28,149.5 | 28,214.4 | 30,269.2 | - | - | - | - | - | 29,527.9 |
| random | 1000000 | csr | critical | 0.1% | 1 | 381,915.1 | - | - | - | - | - | 191,386.6 | 190,622.8 | 193,413.0 | 193,460.3 | 193,873.1 | 168,212.3 |
| random | 1000000 | csr | critical | 1% | 1 | 461,762.8 | - | - | - | - | - | 250,859.3 | 251,982.4 | 251,142.2 | 251,734.6 | 270,752.0 | 168,275.4 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 52,859.5 | - | - | - | - | - | 56,422.3 | 52,546.6 | 53,498.9 | 52,413.2 | 52,721.5 | 167,942.9 |
| random | 1000000 | csr | distributed | 1% | 1 | 335,166.3 | - | - | - | - | - | 203,048.2 | 206,393.2 | 206,492.4 | 208,322.4 | 212,439.8 | 167,926.2 |
| random | 1000000 | csr | localized | 0.1% | 1 | 18,682.6 | - | - | - | - | - | 19,151.8 | 18,585.3 | 19,236.0 | 18,564.5 | 18,550.6 | 169,330.2 |
| random | 1000000 | csr | localized | 1% | 1 | 351,976.3 | - | - | - | - | - | 166,090.8 | 163,562.6 | 166,776.7 | 163,323.5 | 164,802.5 | 168,264.8 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 144,399.5 | 46,906.8 | 46,404.5 | 48,421.2 | 48,804.0 | 48,836.2 | - | - | - | - | - | 47,242.8 |
| random | 1000000 | csr_level | critical | 1% | 1 | 177,670.3 | 56,773.0 | 57,001.7 | 64,525.9 | 62,972.8 | 71,650.2 | - | - | - | - | - | 47,424.3 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 25,419.5 | 33,198.7 | 25,703.4 | 25,774.3 | 25,692.4 | 25,690.6 | - | - | - | - | - | 47,392.5 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 140,123.4 | 56,808.6 | 60,762.3 | 61,220.1 | 62,315.9 | 62,370.4 | - | - | - | - | - | 47,323.7 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 10,347.1 | 10,420.8 | 10,393.5 | 10,382.9 | 10,330.8 | 10,352.5 | - | - | - | - | - | 47,530.6 |
| random | 1000000 | csr_level | localized | 1% | 1 | 133,365.4 | 40,447.1 | 40,649.3 | 41,284.5 | 40,919.1 | 40,837.8 | - | - | - | - | - | 47,308.4 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 650,193.4 | - | - | - | - | - | 220,498.0 | 221,255.9 | 224,206.2 | 242,771.5 | 233,935.9 | 155,659.5 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 724,154.8 | - | - | - | - | - | 233,944.6 | 231,187.2 | 266,032.5 | 242,923.3 | 234,550.3 | 155,562.1 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 116,676.2 | - | - | - | - | - | 121,128.2 | 108,216.0 | 107,805.0 | 117,177.2 | 122,681.7 | 155,556.0 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 555,161.2 | - | - | - | - | - | 225,015.7 | 223,790.7 | 225,856.1 | 245,773.9 | 262,740.6 | 155,605.1 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 32,030.0 | - | - | - | - | - | 31,697.7 | 31,672.6 | 32,091.2 | 33,448.2 | 32,060.1 | 155,431.4 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 280,326.4 | - | - | - | - | - | 138,223.4 | 137,535.7 | 137,205.3 | 145,525.7 | 163,098.4 | 155,003.5 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 162,510.3 | 44,201.8 | 44,183.2 | 44,572.2 | 45,106.7 | 46,883.6 | - | - | - | - | - | 32,858.0 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 178,302.7 | 43,683.7 | 44,088.0 | 44,775.4 | 44,060.0 | 45,606.6 | - | - | - | - | - | 32,932.6 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 37,775.3 | 32,507.4 | 30,499.5 | 31,088.5 | 33,910.3 | 36,783.7 | - | - | - | - | - | 32,982.6 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 151,515.6 | 54,364.6 | 51,456.9 | 52,210.4 | 53,943.3 | 62,369.9 | - | - | - | - | - | 32,840.4 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 12,440.0 | 12,375.2 | 12,395.4 | 20,744.2 | 12,759.6 | 12,369.9 | - | - | - | - | - | 32,828.9 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 79,585.3 | 33,433.0 | 31,368.9 | 31,156.4 | 33,141.4 | 40,077.8 | - | - | - | - | - | 33,046.8 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 1000000 | 640.2 |
| random | 1000000 | 642.0 |
| reconvergent | 1000000 | 632.5 |

33 configuration(s) with CV > 10% (median > 100 µs): layered/1000000/csr/incremental/level_buckets/t1; layered/1000000/csr/incremental/level_buckets/t1; layered/1000000/csr/full_recompute/pull/t1; layered/1000000/csr_level/full_recompute/pull/t1; layered/1000000/csr_level/full_recompute/pull/t1; layered/1000000/csr/incremental/hybrid_buckets@0.4/0.05/t1; layered/1000000/csr/incremental/hybrid_buckets@0.4/0.05/t1; layered/1000000/csr_level/incremental/hybrid_buckets@0.3/0.05/t1; layered/1000000/csr/incremental/hybrid_buckets@0.4/0.1/t1; layered/1000000/csr_level/incremental/hybrid_buckets@0.3/0.1/t1; layered/1000000/csr_level/incremental/hybrid_buckets@0.3/0.3/t1; reconvergent/1000000/csr/incremental/hybrid_buckets@0.4/0.1/t1; reconvergent/1000000/csr/incremental/hybrid_buckets@0.4/0.1/t1; reconvergent/1000000/csr_level/incremental/hybrid_buckets@0.3/0.1/t1; reconvergent/1000000/csr_level/incremental/level_buckets/t1

