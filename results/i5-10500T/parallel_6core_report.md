# Timing Graph Lab — results summary

- rows: 10488; commits: 90308c374cbf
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

| topology | nodes | edges | sources | sinks | max fo | max fi | depth | median level width | arrival µs | edges/s | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chain | 100000 | 99999 | 1 | 1 | 1 | 1 | 100000 | 1 | 974.3 | 1.026e+08 | 5.9% |
| layered | 100000 | 396000 | 1000 | 2866 | 14 | 4 | 100 | 1000 | 2,530.1 | 1.565e+08 | 19.0% |
| layered | 1000000 | 3960000 | 10000 | 28140 | 18 | 4 | 100 | 10000 | 72,717.0 | 5.446e+07 | 1.4% |
| random | 100000 | 400000 | 1799 | 20055 | 46 | 16 | 82 | 335 | 3,234.4 | 1.237e+08 | 6.5% |
| random | 1000000 | 4000000 | 18228 | 199838 | 57 | 16 | 106 | 1446 | 82,355.6 | 4.857e+07 | 1.1% |
| reconvergent | 100000 | 396000 | 1000 | 2981 | 17 | 4 | 100 | 1000 | 2,652.6 | 1.493e+08 | 5.8% |
| reconvergent | 1000000 | 3960000 | 10000 | 29983 | 19 | 4 | 100 | 10000 | 73,342.4 | 5.399e+07 | 1.4% |

## Experiment C — incremental vs full recompute (CSR)

S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) ∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.

_(no data)_

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds, tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

| topology | nodes | depth | median width | engine | threads | AT+RT µs | speedup | efficiency | end-to-end µs | e2e speedup | µs/level |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chain | 100000 | 100000 | 1 | tbb_dag | 1 | 11,722.4 | 0.17 | 17% | 12,043.6 | 0.16 | 0.12 |
| chain | 100000 | 100000 | 1 | tbb_dag | 2 | 11,680.3 | 0.17 | 8% | 12,006.9 | 0.16 | 0.12 |
| chain | 100000 | 100000 | 1 | tbb_dag | 4 | 11,589.1 | 0.17 | 4% | 11,923.2 | 0.16 | 0.12 |
| chain | 100000 | 100000 | 1 | tbb_dag | 6 | 11,669.3 | 0.17 | 3% | 12,007.3 | 0.16 | 0.12 |
| chain | 100000 | 100000 | 1 | block | 1 | 9,142.8 | 0.21 | 21% | 11,051.7 | 0.18 | 0.09 |
| chain | 100000 | 100000 | 1 | block | 2 | 116,198.9 | 0.02 | 1% | 118,148.3 | 0.02 | 1.16 |
| chain | 100000 | 100000 | 1 | block | 4 | 139,765.7 | 0.01 | 0% | 141,747.9 | 0.01 | 1.40 |
| chain | 100000 | 100000 | 1 | block | 6 | 208,677.7 | 0.01 | 0% | 210,715.7 | 0.01 | 2.09 |
| chain | 100000 | 100000 | 1 | spin | 1 | 8,652.7 | 0.22 | 22% | 10,561.8 | 0.18 | 0.09 |
| chain | 100000 | 100000 | 1 | spin | 2 | 38,012.7 | 0.05 | 3% | 39,962.2 | 0.05 | 0.38 |
| chain | 100000 | 100000 | 1 | spin | 4 | 79,865.6 | 0.02 | 1% | 81,844.7 | 0.02 | 0.80 |
| chain | 100000 | 100000 | 1 | spin | 6 | 129,201.7 | 0.02 | 0% | 131,242.4 | 0.01 | 1.29 |
| chain | 100000 | 100000 | 1 | tbb | 1 | 4,260.8 | 0.46 | 46% | 6,187.5 | 0.31 | 0.04 |
| chain | 100000 | 100000 | 1 | tbb | 2 | 4,576.8 | 0.43 | 21% | 6,503.2 | 0.30 | 0.05 |
| chain | 100000 | 100000 | 1 | tbb | 4 | 4,542.5 | 0.43 | 11% | 6,476.1 | 0.30 | 0.05 |
| chain | 100000 | 100000 | 1 | tbb | 6 | 4,842.4 | 0.40 | 7% | 6,779.7 | 0.29 | 0.05 |
| layered | 100000 | 100 | 1000 | tbb_dag | 1 | 51,750.0 | 0.11 | 11% | 52,143.8 | 0.11 | 517.50 |
| layered | 100000 | 100 | 1000 | tbb_dag | 2 | 27,634.3 | 0.20 | 10% | 28,035.0 | 0.20 | 276.34 |
| layered | 100000 | 100 | 1000 | tbb_dag | 4 | 15,257.3 | 0.36 | 9% | 15,668.3 | 0.35 | 152.57 |
| layered | 100000 | 100 | 1000 | tbb_dag | 6 | 11,017.3 | 0.50 | 8% | 11,430.5 | 0.48 | 110.17 |
| layered | 100000 | 100 | 1000 | block | 1 | 5,859.6 | 0.94 | 94% | 9,962.5 | 0.56 | 58.60 |
| layered | 100000 | 100 | 1000 | block | 2 | 3,672.8 | 1.51 | 75% | 7,819.2 | 0.71 | 36.73 |
| layered | 100000 | 100 | 1000 | block | 4 | 2,373.6 | 2.33 | 58% | 6,550.5 | 0.85 | 23.74 |
| layered | 100000 | 100 | 1000 | block | 6 | 2,781.3 | 1.99 | 33% | 7,018.1 | 0.79 | 27.81 |
| layered | 100000 | 100 | 1000 | spin | 1 | 5,747.1 | 0.96 | 96% | 9,850.2 | 0.56 | 57.47 |
| layered | 100000 | 100 | 1000 | spin | 2 | 3,495.2 | 1.58 | 79% | 7,641.1 | 0.72 | 34.95 |
| layered | 100000 | 100 | 1000 | spin | 4 | 1,952.2 | 2.84 | 71% | 6,128.4 | 0.90 | 19.52 |
| layered | 100000 | 100 | 1000 | spin | 6 | 1,972.9 | 2.81 | 47% | 6,213.8 | 0.89 | 19.73 |
| layered | 100000 | 100 | 1000 | tbb | 1 | 6,121.2 | 0.90 | 90% | 10,243.7 | 0.54 | 61.21 |
| layered | 100000 | 100 | 1000 | tbb | 2 | 3,687.9 | 1.50 | 75% | 7,810.3 | 0.71 | 36.88 |
| layered | 100000 | 100 | 1000 | tbb | 4 | 3,166.4 | 1.75 | 44% | 7,297.8 | 0.76 | 31.66 |
| layered | 100000 | 100 | 1000 | tbb | 6 | 3,366.7 | 1.64 | 27% | 7,498.0 | 0.74 | 33.67 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 1 | 875,522.3 | 0.17 | 17% | 879,720.9 | 0.17 | 8755.22 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 2 | 445,569.2 | 0.34 | 17% | 449,773.9 | 0.34 | 4455.69 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 4 | 232,975.1 | 0.66 | 16% | 237,189.4 | 0.64 | 2329.75 |
| layered | 1000000 | 100 | 10000 | tbb_dag | 6 | 164,724.8 | 0.93 | 15% | 168,944.2 | 0.90 | 1647.25 |
| layered | 1000000 | 100 | 10000 | block | 1 | 155,678.2 | 0.98 | 98% | 248,998.2 | 0.61 | 1556.78 |
| layered | 1000000 | 100 | 10000 | block | 2 | 84,619.6 | 1.81 | 90% | 177,989.0 | 0.86 | 846.20 |
| layered | 1000000 | 100 | 10000 | block | 4 | 49,713.5 | 3.07 | 77% | 143,121.3 | 1.07 | 497.14 |
| layered | 1000000 | 100 | 10000 | block | 6 | 56,430.9 | 2.71 | 45% | 149,907.8 | 1.02 | 564.31 |
| layered | 1000000 | 100 | 10000 | spin | 1 | 154,421.9 | 0.99 | 99% | 247,742.9 | 0.62 | 1544.22 |
| layered | 1000000 | 100 | 10000 | spin | 2 | 84,064.4 | 1.82 | 91% | 177,432.6 | 0.86 | 840.64 |
| layered | 1000000 | 100 | 10000 | spin | 4 | 48,882.2 | 3.13 | 78% | 142,286.9 | 1.07 | 488.82 |
| layered | 1000000 | 100 | 10000 | spin | 6 | 42,830.3 | 3.57 | 59% | 136,302.4 | 1.12 | 428.30 |
| layered | 1000000 | 100 | 10000 | tbb | 1 | 158,536.3 | 0.96 | 96% | 251,877.1 | 0.61 | 1585.36 |
| layered | 1000000 | 100 | 10000 | tbb | 2 | 85,503.6 | 1.79 | 89% | 178,849.0 | 0.85 | 855.04 |
| layered | 1000000 | 100 | 10000 | tbb | 4 | 50,274.0 | 3.04 | 76% | 143,628.6 | 1.06 | 502.74 |
| layered | 1000000 | 100 | 10000 | tbb | 6 | 44,010.4 | 3.47 | 58% | 137,369.8 | 1.11 | 440.10 |
| random | 100000 | 82 | 335 | tbb_dag | 1 | 49,213.4 | 0.13 | 13% | 49,873.6 | 0.13 | 600.16 |
| random | 100000 | 82 | 335 | tbb_dag | 2 | 26,038.6 | 0.24 | 12% | 26,705.3 | 0.24 | 317.54 |
| random | 100000 | 82 | 335 | tbb_dag | 4 | 13,833.2 | 0.46 | 11% | 14,509.9 | 0.44 | 168.70 |
| random | 100000 | 82 | 335 | tbb_dag | 6 | 9,638.6 | 0.65 | 11% | 10,317.1 | 0.61 | 117.54 |
| random | 100000 | 82 | 335 | block | 1 | 6,671.4 | 0.95 | 95% | 11,176.1 | 0.56 | 81.36 |
| random | 100000 | 82 | 335 | block | 2 | 4,165.2 | 1.52 | 76% | 8,719.9 | 0.72 | 50.80 |
| random | 100000 | 82 | 335 | block | 4 | 2,955.9 | 2.14 | 53% | 7,539.6 | 0.84 | 36.05 |
| random | 100000 | 82 | 335 | block | 6 | 2,865.5 | 2.20 | 37% | 7,512.0 | 0.84 | 34.95 |
| random | 100000 | 82 | 335 | spin | 1 | 6,490.3 | 0.97 | 97% | 10,995.2 | 0.57 | 79.15 |
| random | 100000 | 82 | 335 | spin | 2 | 3,945.2 | 1.60 | 80% | 8,497.2 | 0.74 | 48.11 |
| random | 100000 | 82 | 335 | spin | 4 | 2,411.0 | 2.62 | 65% | 6,994.5 | 0.90 | 29.40 |
| random | 100000 | 82 | 335 | spin | 6 | 1,959.2 | 3.22 | 54% | 6,609.7 | 0.95 | 23.89 |
| random | 100000 | 82 | 335 | tbb | 1 | 7,033.9 | 0.90 | 90% | 11,558.1 | 0.55 | 85.78 |
| random | 100000 | 82 | 335 | tbb | 2 | 4,023.7 | 1.57 | 78% | 8,548.8 | 0.74 | 49.07 |
| random | 100000 | 82 | 335 | tbb | 4 | 2,723.2 | 2.32 | 58% | 7,256.3 | 0.87 | 33.21 |
| random | 100000 | 82 | 335 | tbb | 6 | 2,393.8 | 2.64 | 44% | 6,928.8 | 0.91 | 29.19 |
| random | 1000000 | 106 | 1446 | tbb_dag | 1 | 867,157.5 | 0.19 | 19% | 873,832.3 | 0.19 | 8180.73 |
| random | 1000000 | 106 | 1446 | tbb_dag | 2 | 444,460.5 | 0.38 | 19% | 451,140.8 | 0.37 | 4193.02 |
| random | 1000000 | 106 | 1446 | tbb_dag | 4 | 234,586.6 | 0.71 | 18% | 241,276.4 | 0.69 | 2213.08 |
| random | 1000000 | 106 | 1446 | tbb_dag | 6 | 166,755.7 | 1.00 | 17% | 173,451.0 | 0.97 | 1573.17 |
| random | 1000000 | 106 | 1446 | block | 1 | 172,188.0 | 0.97 | 97% | 263,292.8 | 0.64 | 1624.42 |
| random | 1000000 | 106 | 1446 | block | 2 | 93,869.9 | 1.78 | 89% | 185,028.0 | 0.91 | 885.56 |
| random | 1000000 | 106 | 1446 | block | 4 | 55,732.4 | 3.01 | 75% | 146,921.9 | 1.14 | 525.78 |
| random | 1000000 | 106 | 1446 | block | 6 | 56,430.0 | 2.97 | 49% | 147,696.1 | 1.13 | 532.36 |
| random | 1000000 | 106 | 1446 | spin | 1 | 171,187.2 | 0.98 | 98% | 262,292.8 | 0.64 | 1614.97 |
| random | 1000000 | 106 | 1446 | spin | 2 | 92,925.4 | 1.80 | 90% | 184,079.4 | 0.91 | 876.65 |
| random | 1000000 | 106 | 1446 | spin | 4 | 55,256.0 | 3.03 | 76% | 146,446.4 | 1.14 | 521.28 |
| random | 1000000 | 106 | 1446 | spin | 6 | 47,156.5 | 3.55 | 59% | 138,414.6 | 1.21 | 444.87 |
| random | 1000000 | 106 | 1446 | tbb | 1 | 176,114.3 | 0.95 | 95% | 267,239.5 | 0.63 | 1661.46 |
| random | 1000000 | 106 | 1446 | tbb | 2 | 94,065.0 | 1.78 | 89% | 185,194.6 | 0.90 | 887.41 |
| random | 1000000 | 106 | 1446 | tbb | 4 | 55,132.7 | 3.04 | 76% | 146,271.8 | 1.15 | 520.12 |
| random | 1000000 | 106 | 1446 | tbb | 6 | 47,943.6 | 3.49 | 58% | 139,087.8 | 1.20 | 452.30 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 1 | 50,851.6 | 0.11 | 11% | 51,251.2 | 0.11 | 508.52 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 2 | 26,876.2 | 0.21 | 11% | 27,282.4 | 0.21 | 268.76 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 4 | 14,110.9 | 0.41 | 10% | 14,528.0 | 0.39 | 141.11 |
| reconvergent | 100000 | 100 | 1000 | tbb_dag | 6 | 10,460.7 | 0.55 | 9% | 10,879.0 | 0.53 | 104.61 |
| reconvergent | 100000 | 100 | 1000 | block | 1 | 6,056.6 | 0.95 | 95% | 10,383.7 | 0.55 | 60.57 |
| reconvergent | 100000 | 100 | 1000 | block | 2 | 3,746.7 | 1.53 | 76% | 8,117.9 | 0.71 | 37.47 |
| reconvergent | 100000 | 100 | 1000 | block | 4 | 2,469.7 | 2.32 | 58% | 6,872.1 | 0.83 | 24.70 |
| reconvergent | 100000 | 100 | 1000 | block | 6 | 2,814.0 | 2.04 | 34% | 7,275.4 | 0.79 | 28.14 |
| reconvergent | 100000 | 100 | 1000 | spin | 1 | 5,891.8 | 0.97 | 97% | 10,219.1 | 0.56 | 58.92 |
| reconvergent | 100000 | 100 | 1000 | spin | 2 | 3,499.8 | 1.64 | 82% | 7,872.6 | 0.73 | 35.00 |
| reconvergent | 100000 | 100 | 1000 | spin | 4 | 1,971.4 | 2.91 | 73% | 6,373.1 | 0.90 | 19.71 |
| reconvergent | 100000 | 100 | 1000 | spin | 6 | 2,012.8 | 2.85 | 47% | 6,479.0 | 0.88 | 20.13 |
| reconvergent | 100000 | 100 | 1000 | tbb | 1 | 6,337.4 | 0.90 | 90% | 10,684.1 | 0.54 | 63.37 |
| reconvergent | 100000 | 100 | 1000 | tbb | 2 | 3,758.4 | 1.52 | 76% | 8,104.8 | 0.71 | 37.58 |
| reconvergent | 100000 | 100 | 1000 | tbb | 4 | 3,627.6 | 1.58 | 39% | 7,983.4 | 0.72 | 36.28 |
| reconvergent | 100000 | 100 | 1000 | tbb | 6 | 3,438.3 | 1.67 | 28% | 7,795.3 | 0.74 | 34.38 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 1 | 884,847.7 | 0.18 | 18% | 889,024.4 | 0.17 | 8848.48 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 2 | 448,071.9 | 0.35 | 17% | 452,252.4 | 0.34 | 4480.72 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 4 | 235,947.6 | 0.66 | 16% | 240,138.6 | 0.65 | 2359.48 |
| reconvergent | 1000000 | 100 | 10000 | tbb_dag | 6 | 167,235.0 | 0.93 | 15% | 171,430.7 | 0.90 | 1672.35 |
| reconvergent | 1000000 | 100 | 10000 | block | 1 | 156,452.6 | 0.99 | 99% | 249,869.2 | 0.62 | 1564.53 |
| reconvergent | 1000000 | 100 | 10000 | block | 2 | 85,119.0 | 1.82 | 91% | 178,585.5 | 0.87 | 851.19 |
| reconvergent | 1000000 | 100 | 10000 | block | 4 | 50,138.1 | 3.09 | 77% | 143,641.7 | 1.08 | 501.38 |
| reconvergent | 1000000 | 100 | 10000 | block | 6 | 55,999.4 | 2.77 | 46% | 149,572.9 | 1.04 | 559.99 |
| reconvergent | 1000000 | 100 | 10000 | spin | 1 | 156,509.4 | 0.99 | 99% | 249,926.8 | 0.62 | 1565.09 |
| reconvergent | 1000000 | 100 | 10000 | spin | 2 | 84,755.3 | 1.83 | 91% | 178,220.9 | 0.87 | 847.55 |
| reconvergent | 1000000 | 100 | 10000 | spin | 4 | 49,198.1 | 3.15 | 79% | 142,703.5 | 1.09 | 491.98 |
| reconvergent | 1000000 | 100 | 10000 | spin | 6 | 43,371.1 | 3.57 | 60% | 136,943.7 | 1.13 | 433.71 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 1 | 159,437.1 | 0.97 | 97% | 252,873.8 | 0.61 | 1594.37 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 2 | 85,992.7 | 1.80 | 90% | 179,434.0 | 0.86 | 859.93 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 4 | 50,650.0 | 3.06 | 76% | 144,101.0 | 1.08 | 506.50 |
| reconvergent | 1000000 | 100 | 10000 | tbb | 6 | 43,737.5 | 3.54 | 59% | 137,193.2 | 1.13 | 437.38 |

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| chain | 100000 | 18.9 |
| layered | 100000 | 35.0 |
| layered | 1000000 | 309.3 |
| random | 100000 | 37.9 |
| random | 1000000 | 334.8 |
| reconvergent | 100000 | 35.1 |
| reconvergent | 1000000 | 316.7 |

76 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/arrival/pull/t1; layered/100000/csr/arrival/level_parallel_spin/t4; layered/100000/csr/required/level_parallel_spin/t4; layered/100000/csr/arrival/level_parallel_spin/t6; layered/100000/csr/required/level_parallel_spin/t6; layered/100000/csr/arrival/level_parallel_block/t4; layered/100000/csr/required/level_parallel_block/t4; layered/100000/csr/pool_start/level_parallel_block/t6; layered/100000/csr/arrival/level_parallel_block/t6; layered/100000/csr/required/level_parallel_block/t6; layered/100000/csr/arrival/level_parallel_tbb/t2; layered/100000/csr/required/level_parallel_tbb/t2; layered/100000/csr/arrival/level_parallel_tbb/t4; layered/100000/csr/required/level_parallel_tbb/t4; layered/100000/csr/arrival/level_parallel_tbb/t6

