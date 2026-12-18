# Timing Graph Lab — results summary

- rows: 2730; commits: ffa8007aa878
- CPU: Intel(R) Core(TM) i5-10500T CPU @ 2.30GHz; build: Release
- seeds: 20261017; times are medians over repetitions (µs), then median over seeds; `spread` = (max-min)/median of per-seed medians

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
| layered | 1000000 | critical | 0.1% | 3960 | level_buckets | 999227 | 1712759 | 995464 | 626,405.5 | 152,797.1 | 0.24 |
| layered | 1000000 | distributed | 0.1% | 3960 | level_buckets | 999103 | 205079 | 52150 | 58,756.9 | 153,296.6 | 2.61 |
| layered | 1000000 | localized | 0.1% | 3960 | level_buckets | 978977 | 132671 | 35860 | 39,044.1 | 153,480.1 | 3.93 |
| layered | 1000000 | critical | 1% | 39600 | level_buckets | 999477 | 1901230 | 998728 | 704,163.3 | 152,793.3 | 0.22 |
| layered | 1000000 | distributed | 1% | 39600 | level_buckets | 999393 | 1661112 | 946572 | 596,267.8 | 152,842.3 | 0.26 |
| layered | 1000000 | localized | 1% | 39600 | level_buckets | 987640 | 694533 | 317534 | 237,883.4 | 153,414.3 | 0.64 |
| random | 1000000 | critical | 0.1% | 4000 | level_buckets | 984729 | 1119024 | 981963 | 382,599.9 | 168,241.1 | 0.44 |
| random | 1000000 | distributed | 0.1% | 4000 | level_buckets | 983791 | 86466 | 20155 | 27,568.0 | 169,855.5 | 6.16 |
| random | 1000000 | localized | 0.1% | 4000 | level_buckets | 981143 | 922897 | 704216 | 304,506.0 | 168,175.4 | 0.55 |
| random | 1000000 | critical | 1% | 40000 | level_buckets | 988198 | 1346892 | 985717 | 473,525.4 | 168,047.7 | 0.35 |
| random | 1000000 | distributed | 1% | 40000 | level_buckets | 986866 | 604860 | 223752 | 209,049.6 | 169,920.7 | 0.81 |
| random | 1000000 | localized | 1% | 40000 | level_buckets | 984216 | 1033913 | 980526 | 357,803.9 | 169,824.3 | 0.47 |
| reconvergent | 1000000 | critical | 0.1% | 3960 | level_buckets | 999267 | 1648663 | 993895 | 620,762.8 | 154,368.3 | 0.25 |
| reconvergent | 1000000 | distributed | 0.1% | 3960 | level_buckets | 998990 | 241962 | 63438 | 72,797.7 | 154,772.9 | 2.13 |
| reconvergent | 1000000 | localized | 0.1% | 3960 | level_buckets | 989421 | 105338 | 27417 | 33,070.3 | 157,798.6 | 4.77 |
| reconvergent | 1000000 | critical | 1% | 39600 | level_buckets | 999712 | 1877097 | 998753 | 709,406.4 | 154,458.6 | 0.22 |
| reconvergent | 1000000 | distributed | 1% | 39600 | level_buckets | 999532 | 1611809 | 913111 | 609,906.2 | 155,919.0 | 0.26 |
| reconvergent | 1000000 | localized | 1% | 39600 | level_buckets | 982725 | 729125 | 378601 | 270,537.5 | 156,309.5 | 0.58 |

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
| layered | 1000000 | critical | 0.1% | full recompute | 152,797.1 | 29,271.8 | 5.22 |
| layered | 1000000 | distributed | 0.1% | full recompute | 153,296.6 | 29,293.2 | 5.23 |
| layered | 1000000 | localized | 0.1% | full recompute | 153,480.1 | 29,238.6 | 5.25 |
| layered | 1000000 | critical | 1% | full recompute | 152,793.3 | 29,332.2 | 5.21 |
| layered | 1000000 | distributed | 1% | full recompute | 152,842.3 | 29,348.1 | 5.21 |
| layered | 1000000 | localized | 1% | full recompute | 153,414.3 | 29,201.3 | 5.25 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.1 | 215,430.1 | 40,161.1 | 5.36 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.1 | 158,955.2 | 32,218.7 | 4.93 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.1 | 100,997.6 | 19,251.3 | 5.25 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.1 | 237,528.0 | 54,363.1 | 4.37 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.1 | 235,912.8 | 60,451.5 | 3.90 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.1 | 142,931.5 | 38,577.3 | 3.71 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 213,887.5 | 40,187.9 | 5.32 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 84,515.3 | 25,839.4 | 3.27 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 98,282.9 | 19,067.3 | 5.15 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.2 | 237,721.0 | 54,529.8 | 4.36 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 235,900.2 | 60,577.8 | 3.89 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.2 | 142,815.0 | 38,501.2 | 3.71 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 214,315.1 | 40,435.2 | 5.30 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 58,839.0 | 26,541.8 | 2.22 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 39,078.3 | 16,123.1 | 2.42 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.3 | 238,034.8 | 54,461.1 | 4.37 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 234,767.5 | 60,692.1 | 3.87 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.3 | 142,837.6 | 38,538.6 | 3.71 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 222,975.5 | 42,160.0 | 5.29 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 58,591.6 | 27,417.1 | 2.14 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 38,953.3 | 16,473.0 | 2.36 |
| layered | 1000000 | critical | 1% | hybrid_buckets@0.5 | 245,834.1 | 55,250.9 | 4.45 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 236,802.1 | 62,738.0 | 3.77 |
| layered | 1000000 | localized | 1% | hybrid_buckets@0.5 | 141,798.5 | 39,396.4 | 3.60 |
| layered | 1000000 | critical | 0.1% | hybrid_buckets@1 | 428,917.5 | 109,645.4 | 3.91 |
| layered | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 58,517.3 | 27,389.2 | 2.14 |
| layered | 1000000 | localized | 0.1% | hybrid_buckets@1 | 38,818.2 | 16,054.4 | 2.42 |
| layered | 1000000 | critical | 1% | hybrid_buckets@1 | 451,385.6 | 123,245.7 | 3.66 |
| layered | 1000000 | distributed | 1% | hybrid_buckets@1 | 488,323.4 | 147,280.9 | 3.32 |
| layered | 1000000 | localized | 1% | hybrid_buckets@1 | 237,278.0 | 77,616.0 | 3.06 |
| layered | 1000000 | critical | 0.1% | level_buckets | 626,405.5 | 157,206.1 | 3.98 |
| layered | 1000000 | distributed | 0.1% | level_buckets | 58,756.9 | 26,676.0 | 2.20 |
| layered | 1000000 | localized | 0.1% | level_buckets | 39,044.1 | 16,050.7 | 2.43 |
| layered | 1000000 | critical | 1% | level_buckets | 704,163.3 | 185,396.2 | 3.80 |
| layered | 1000000 | distributed | 1% | level_buckets | 596,267.8 | 173,439.5 | 3.44 |
| layered | 1000000 | localized | 1% | level_buckets | 237,883.4 | 77,383.7 | 3.07 |
| random | 1000000 | critical | 0.1% | full recompute | 168,241.1 | 46,879.7 | 3.59 |
| random | 1000000 | distributed | 0.1% | full recompute | 169,855.5 | 46,824.0 | 3.63 |
| random | 1000000 | localized | 0.1% | full recompute | 168,175.4 | 46,656.9 | 3.60 |
| random | 1000000 | critical | 1% | full recompute | 168,047.7 | 46,765.8 | 3.59 |
| random | 1000000 | distributed | 1% | full recompute | 169,920.7 | 46,831.5 | 3.63 |
| random | 1000000 | localized | 1% | full recompute | 169,824.3 | 46,652.4 | 3.64 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.1 | 227,570.3 | 54,059.3 | 4.21 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.1 | 38,458.4 | 19,402.4 | 1.98 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.1 | 141,336.8 | 35,433.1 | 3.99 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.1 | 253,594.8 | 71,977.6 | 3.52 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.1 | 212,205.3 | 71,055.4 | 2.99 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.1 | 178,876.0 | 53,030.3 | 3.37 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 192,226.5 | 47,462.1 | 4.05 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 29,881.2 | 17,097.8 | 1.75 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 140,163.7 | 35,135.5 | 3.99 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.2 | 253,662.2 | 70,982.7 | 3.57 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 209,820.9 | 71,156.3 | 2.95 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.2 | 174,207.9 | 50,864.4 | 3.42 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 189,814.9 | 48,272.6 | 3.93 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 27,179.8 | 16,449.4 | 1.65 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 141,140.0 | 35,100.8 | 4.02 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.3 | 253,834.7 | 70,983.7 | 3.58 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 208,960.4 | 73,892.6 | 2.83 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.3 | 170,987.2 | 50,816.0 | 3.36 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 189,881.6 | 50,672.4 | 3.75 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 27,595.7 | 16,527.1 | 1.67 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 141,199.2 | 35,746.9 | 3.95 |
| random | 1000000 | critical | 1% | hybrid_buckets@0.5 | 268,339.6 | 83,975.7 | 3.20 |
| random | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 215,379.4 | 90,290.4 | 2.39 |
| random | 1000000 | localized | 1% | hybrid_buckets@0.5 | 171,170.1 | 51,073.2 | 3.35 |
| random | 1000000 | critical | 0.1% | hybrid_buckets@1 | 193,842.0 | 53,944.6 | 3.59 |
| random | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 27,599.5 | 16,490.4 | 1.67 |
| random | 1000000 | localized | 0.1% | hybrid_buckets@1 | 306,436.7 | 118,968.2 | 2.58 |
| random | 1000000 | critical | 1% | hybrid_buckets@1 | 289,287.5 | 99,399.4 | 2.91 |
| random | 1000000 | distributed | 1% | hybrid_buckets@1 | 211,605.1 | 100,493.7 | 2.11 |
| random | 1000000 | localized | 1% | hybrid_buckets@1 | 171,205.5 | 51,101.1 | 3.35 |
| random | 1000000 | critical | 0.1% | level_buckets | 382,599.9 | 147,866.8 | 2.59 |
| random | 1000000 | distributed | 0.1% | level_buckets | 27,568.0 | 16,477.9 | 1.67 |
| random | 1000000 | localized | 0.1% | level_buckets | 304,506.0 | 120,022.4 | 2.54 |
| random | 1000000 | critical | 1% | level_buckets | 473,525.4 | 194,320.2 | 2.44 |
| random | 1000000 | distributed | 1% | level_buckets | 209,049.6 | 101,011.5 | 2.07 |
| random | 1000000 | localized | 1% | level_buckets | 357,803.9 | 143,515.8 | 2.49 |
| reconvergent | 1000000 | critical | 0.1% | full recompute | 154,368.3 | 32,518.5 | 4.75 |
| reconvergent | 1000000 | distributed | 0.1% | full recompute | 154,772.9 | 32,752.1 | 4.73 |
| reconvergent | 1000000 | localized | 0.1% | full recompute | 157,798.6 | 32,762.9 | 4.82 |
| reconvergent | 1000000 | critical | 1% | full recompute | 154,458.6 | 32,887.1 | 4.70 |
| reconvergent | 1000000 | distributed | 1% | full recompute | 155,919.0 | 32,621.4 | 4.78 |
| reconvergent | 1000000 | localized | 1% | full recompute | 156,309.5 | 32,680.4 | 4.78 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.1 | 217,191.2 | 44,422.5 | 4.89 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.1 | 164,913.4 | 36,185.3 | 4.56 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.1 | 111,624.8 | 22,601.2 | 4.94 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.1 | 242,449.3 | 59,035.1 | 4.11 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.1 | 245,353.1 | 65,457.7 | 3.75 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.1 | 156,820.8 | 45,828.8 | 3.42 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.2 | 215,171.9 | 44,977.9 | 4.78 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.2 | 127,105.5 | 34,450.2 | 3.69 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.2 | 64,697.9 | 17,121.0 | 3.78 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.2 | 241,380.8 | 59,841.3 | 4.03 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.2 | 235,926.3 | 65,414.8 | 3.61 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.2 | 150,960.4 | 45,809.1 | 3.30 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.3 | 219,619.0 | 45,048.3 | 4.88 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.3 | 73,723.1 | 30,890.5 | 2.39 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.3 | 33,312.2 | 14,762.7 | 2.26 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.3 | 251,560.5 | 60,019.2 | 4.19 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.3 | 240,587.6 | 65,946.7 | 3.65 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.3 | 154,070.9 | 46,143.0 | 3.34 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@0.5 | 220,676.1 | 47,006.6 | 4.69 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@0.5 | 72,260.8 | 30,864.3 | 2.34 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@0.5 | 32,928.9 | 14,563.1 | 2.26 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@0.5 | 244,907.5 | 59,786.8 | 4.10 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@0.5 | 241,587.4 | 68,730.3 | 3.52 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@0.5 | 154,122.4 | 47,255.1 | 3.26 |
| reconvergent | 1000000 | critical | 0.1% | hybrid_buckets@1 | 462,545.8 | 121,442.4 | 3.81 |
| reconvergent | 1000000 | distributed | 0.1% | hybrid_buckets@1 | 72,562.6 | 31,246.1 | 2.32 |
| reconvergent | 1000000 | localized | 0.1% | hybrid_buckets@1 | 33,328.7 | 14,801.3 | 2.25 |
| reconvergent | 1000000 | critical | 1% | hybrid_buckets@1 | 504,182.1 | 135,180.0 | 3.73 |
| reconvergent | 1000000 | distributed | 1% | hybrid_buckets@1 | 599,681.1 | 182,201.6 | 3.29 |
| reconvergent | 1000000 | localized | 1% | hybrid_buckets@1 | 267,989.5 | 89,337.0 | 3.00 |
| reconvergent | 1000000 | critical | 0.1% | level_buckets | 620,762.8 | 163,959.7 | 3.79 |
| reconvergent | 1000000 | distributed | 0.1% | level_buckets | 72,797.7 | 30,818.2 | 2.36 |
| reconvergent | 1000000 | localized | 0.1% | level_buckets | 33,070.3 | 14,595.3 | 2.27 |
| reconvergent | 1000000 | critical | 1% | level_buckets | 709,406.4 | 197,975.0 | 3.58 |
| reconvergent | 1000000 | distributed | 1% | level_buckets | 609,906.2 | 180,177.3 | 3.39 |
| reconvergent | 1000000 | localized | 1% | level_buckets | 270,537.5 | 89,399.4 | 3.03 |

## Experiment H — dense_fraction sweep

Incremental time per dense_fraction (µs, edits excluded where apply_us is recorded); level_buckets never sweeps; full = serial full recompute.

| topology | nodes | repr | dist | ratio | threads | level_buckets | hybrid_buckets@0.1 | hybrid_buckets@0.2 | hybrid_buckets@0.3 | hybrid_buckets@0.5 | hybrid_buckets@1 | full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| layered | 1000000 | csr | critical | 0.1% | 1 | 624,712.0 | 213,794.9 | 212,271.2 | 212,637.9 | 221,265.2 | 427,206.7 | 152,797.1 |
| layered | 1000000 | csr | critical | 1% | 1 | 687,979.3 | 221,399.0 | 221,551.5 | 221,991.9 | 229,119.4 | 435,275.0 | 152,793.3 |
| layered | 1000000 | csr | distributed | 0.1% | 1 | 57,039.4 | 157,226.0 | 82,804.6 | 57,121.9 | 56,888.5 | 56,793.1 | 153,296.6 |
| layered | 1000000 | csr | distributed | 1% | 1 | 579,816.4 | 219,568.6 | 219,472.0 | 218,271.3 | 220,349.0 | 471,776.1 | 152,842.3 |
| layered | 1000000 | csr | localized | 0.1% | 1 | 37,579.7 | 99,523.2 | 96,825.5 | 37,609.4 | 37,493.5 | 37,360.6 | 153,480.1 |
| layered | 1000000 | csr | localized | 1% | 1 | 223,898.5 | 128,854.9 | 128,822.4 | 128,778.6 | 127,851.5 | 223,302.2 | 153,414.3 |
| layered | 1000000 | csr_level | critical | 0.1% | 1 | 155,533.3 | 38,487.7 | 38,498.4 | 38,764.6 | 40,494.5 | 107,907.5 | 29,271.8 |
| layered | 1000000 | csr_level | critical | 1% | 1 | 169,512.4 | 38,536.5 | 38,531.0 | 38,586.4 | 39,414.5 | 106,878.4 | 29,332.2 |
| layered | 1000000 | csr_level | distributed | 0.1% | 1 | 24,913.0 | 30,454.5 | 24,083.7 | 24,806.7 | 25,589.7 | 25,575.4 | 29,293.2 |
| layered | 1000000 | csr_level | distributed | 1% | 1 | 156,797.8 | 43,803.1 | 43,894.1 | 44,209.0 | 46,095.7 | 130,130.7 | 29,348.1 |
| layered | 1000000 | csr_level | localized | 0.1% | 1 | 14,884.4 | 18,086.5 | 17,904.7 | 14,960.3 | 15,277.7 | 14,892.8 | 29,238.6 |
| layered | 1000000 | csr_level | localized | 1% | 1 | 66,875.3 | 28,078.9 | 27,943.9 | 28,060.6 | 28,524.7 | 67,043.3 | 29,201.3 |
| random | 1000000 | csr | critical | 0.1% | 1 | 380,899.9 | 225,875.5 | 190,494.0 | 188,190.5 | 188,190.2 | 192,129.6 | 168,241.1 |
| random | 1000000 | csr | critical | 1% | 1 | 457,229.6 | 237,304.1 | 237,374.7 | 237,587.9 | 251,996.3 | 272,879.1 | 168,047.7 |
| random | 1000000 | csr | distributed | 0.1% | 1 | 25,807.5 | 36,704.1 | 28,202.5 | 25,421.3 | 25,796.4 | 25,791.4 | 169,855.5 |
| random | 1000000 | csr | distributed | 1% | 1 | 191,930.0 | 195,524.3 | 192,690.1 | 192,266.0 | 198,162.8 | 194,342.4 | 169,920.7 |
| random | 1000000 | csr | localized | 0.1% | 1 | 303,071.4 | 139,907.9 | 138,726.2 | 139,724.8 | 139,770.0 | 304,972.1 | 168,175.4 |
| random | 1000000 | csr | localized | 1% | 1 | 344,376.3 | 165,612.5 | 160,625.1 | 157,725.6 | 157,544.8 | 157,543.5 | 169,824.3 |
| random | 1000000 | csr_level | critical | 0.1% | 1 | 146,383.9 | 52,533.2 | 45,989.7 | 46,805.6 | 49,196.9 | 52,454.0 | 46,879.7 |
| random | 1000000 | csr_level | critical | 1% | 1 | 180,043.3 | 57,313.9 | 56,739.8 | 56,755.4 | 69,712.6 | 85,110.5 | 46,765.8 |
| random | 1000000 | csr_level | distributed | 0.1% | 1 | 14,684.7 | 17,582.2 | 15,321.8 | 14,660.8 | 14,740.5 | 14,687.4 | 46,824.0 |
| random | 1000000 | csr_level | distributed | 1% | 1 | 84,228.0 | 54,032.9 | 54,491.9 | 57,135.4 | 73,519.1 | 83,574.7 | 46,831.5 |
| random | 1000000 | csr_level | localized | 0.1% | 1 | 118,599.7 | 34,042.5 | 33,725.8 | 33,683.8 | 34,321.5 | 117,541.4 | 46,656.9 |
| random | 1000000 | csr_level | localized | 1% | 1 | 130,647.9 | 40,101.8 | 38,025.7 | 37,944.4 | 38,141.8 | 38,291.7 | 46,652.4 |
| reconvergent | 1000000 | csr | critical | 0.1% | 1 | 619,070.1 | 215,487.8 | 213,480.6 | 217,881.7 | 218,988.9 | 460,860.2 | 154,368.3 |
| reconvergent | 1000000 | csr | critical | 1% | 1 | 693,074.7 | 226,056.5 | 225,239.4 | 234,990.8 | 228,675.7 | 487,768.7 | 154,458.6 |
| reconvergent | 1000000 | csr | distributed | 0.1% | 1 | 71,072.5 | 163,127.8 | 125,394.2 | 71,966.3 | 70,553.9 | 70,841.6 | 154,772.9 |
| reconvergent | 1000000 | csr | distributed | 1% | 1 | 593,386.4 | 228,190.3 | 219,454.6 | 223,666.0 | 225,137.3 | 583,183.1 | 155,919.0 |
| reconvergent | 1000000 | csr | localized | 0.1% | 1 | 31,566.3 | 110,099.0 | 63,252.5 | 31,804.1 | 31,454.9 | 31,809.5 | 157,798.6 |
| reconvergent | 1000000 | csr | localized | 1% | 1 | 256,238.8 | 142,176.0 | 136,856.1 | 139,480.5 | 139,953.8 | 253,764.2 | 156,309.5 |
| reconvergent | 1000000 | csr_level | critical | 0.1% | 1 | 162,270.7 | 42,726.8 | 43,293.3 | 43,348.0 | 45,323.6 | 119,709.7 | 32,518.5 |
| reconvergent | 1000000 | csr_level | critical | 1% | 1 | 181,936.3 | 43,262.3 | 43,745.4 | 43,864.4 | 44,020.3 | 119,026.0 | 32,887.1 |
| reconvergent | 1000000 | csr_level | distributed | 0.1% | 1 | 29,058.5 | 34,427.4 | 32,709.3 | 29,130.2 | 29,112.0 | 29,448.3 | 32,752.1 |
| reconvergent | 1000000 | csr_level | distributed | 1% | 1 | 163,668.4 | 48,956.6 | 48,802.1 | 49,362.7 | 52,278.4 | 165,192.7 | 32,621.4 |
| reconvergent | 1000000 | csr_level | localized | 0.1% | 1 | 13,295.6 | 21,297.5 | 15,849.8 | 13,461.3 | 13,273.5 | 13,484.9 | 32,762.9 |
| reconvergent | 1000000 | csr_level | localized | 1% | 1 | 77,752.7 | 34,196.2 | 34,159.0 | 34,514.5 | 35,621.5 | 77,512.0 | 32,680.4 |

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 1000000 | 623.9 |
| random | 1000000 | 640.9 |
| reconvergent | 1000000 | 631.7 |

3 configuration(s) with CV > 10% (median > 100 µs): reconvergent/1000000/csr/incremental/hybrid_buckets@0.2/t1; reconvergent/1000000/csr_level/incremental/hybrid_buckets@0.3/t1; random/1000000/csr_level/incremental/hybrid_buckets@0.1/t1

