# Timing Graph Lab — results summary

- rows: 4878; commits: 90308c374cbf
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
| layered | 100000 | critical | 0% | 0 | conservative | 0 | 0 | 0 | 0.29 | 6,262.4 | 21973.18 |
| layered | 100000 | critical | 0% | 0 | early_stop | 0 | 0 | 0 | 0.50 | 6,262.4 | 12625.72 |
| layered | 100000 | distributed | 0% | 0 | conservative | 0 | 0 | 0 | 0.48 | 6,227.3 | 12946.67 |
| layered | 100000 | distributed | 0% | 0 | early_stop | 0 | 0 | 0 | 0.35 | 6,227.3 | 17792.42 |
| layered | 100000 | localized | 0% | 0 | conservative | 0 | 0 | 0 | 0.62 | 6,240.1 | 10048.47 |
| layered | 100000 | localized | 0% | 0 | early_stop | 0 | 0 | 0 | 0.46 | 6,240.1 | 13448.49 |
| layered | 100000 | critical | 0.01% | 40 | conservative | 99867 | 136124 | 86846 | 25,519.9 | 6,171.4 | 0.24 |
| layered | 100000 | critical | 0.01% | 40 | early_stop | 99867 | 106506 | 86846 | 23,749.8 | 6,171.4 | 0.26 |
| layered | 100000 | distributed | 0.01% | 40 | conservative | 99810 | 182277 | 119 | 31,828.1 | 6,212.8 | 0.20 |
| layered | 100000 | distributed | 0.01% | 40 | early_stop | 99810 | 556 | 119 | 116.2 | 6,212.8 | 53.49 |
| layered | 100000 | localized | 0.01% | 40 | conservative | 93055 | 93061 | 163 | 15,722.6 | 6,155.1 | 0.39 |
| layered | 100000 | localized | 0.01% | 40 | early_stop | 93055 | 668 | 163 | 138.4 | 6,155.1 | 44.48 |
| layered | 100000 | critical | 0.1% | 396 | conservative | 99906 | 187963 | 98623 | 35,882.2 | 6,045.0 | 0.17 |
| layered | 100000 | critical | 0.1% | 396 | early_stop | 99906 | 168444 | 98623 | 39,792.0 | 6,045.0 | 0.15 |
| layered | 100000 | distributed | 0.1% | 396 | conservative | 99896 | 187907 | 6915 | 33,595.5 | 6,136.5 | 0.18 |
| layered | 100000 | distributed | 0.1% | 396 | early_stop | 99896 | 24583 | 6915 | 5,304.9 | 6,136.5 | 1.16 |
| layered | 100000 | localized | 0.1% | 396 | conservative | 96225 | 96307 | 1949 | 16,105.8 | 6,210.0 | 0.39 |
| layered | 100000 | localized | 0.1% | 396 | early_stop | 96225 | 6817 | 1949 | 1,327.9 | 6,210.0 | 4.68 |
| layered | 100000 | critical | 1% | 3960 | conservative | 99930 | 192133 | 99859 | 38,670.9 | 6,196.0 | 0.16 |
| layered | 100000 | critical | 1% | 3960 | early_stop | 99930 | 188588 | 99859 | 45,976.5 | 6,196.0 | 0.13 |
| layered | 100000 | distributed | 1% | 3960 | conservative | 99937 | 191370 | 69102 | 39,435.0 | 6,226.9 | 0.16 |
| layered | 100000 | distributed | 1% | 3960 | early_stop | 99937 | 145196 | 69102 | 36,334.2 | 6,226.9 | 0.17 |
| layered | 100000 | localized | 1% | 3960 | conservative | 99142 | 101909 | 42759 | 19,732.6 | 6,127.6 | 0.31 |
| layered | 100000 | localized | 1% | 3960 | early_stop | 99142 | 76011 | 42759 | 18,815.1 | 6,127.6 | 0.33 |
| layered | 100000 | critical | 5% | 19800 | conservative | 99950 | 194339 | 99928 | 44,849.2 | 6,233.5 | 0.14 |
| layered | 100000 | critical | 5% | 19800 | early_stop | 99950 | 193978 | 99928 | 54,958.5 | 6,233.5 | 0.11 |
| layered | 100000 | distributed | 5% | 19800 | conservative | 99950 | 193650 | 99758 | 46,058.1 | 6,122.7 | 0.13 |
| layered | 100000 | distributed | 5% | 19800 | early_stop | 99950 | 189307 | 99758 | 55,292.1 | 6,122.7 | 0.11 |
| layered | 100000 | localized | 5% | 19800 | conservative | 99527 | 106249 | 99167 | 23,589.4 | 6,163.6 | 0.26 |
| layered | 100000 | localized | 5% | 19800 | early_stop | 99527 | 105884 | 99167 | 26,983.9 | 6,163.6 | 0.23 |
| layered | 100000 | critical | 10% | 39600 | conservative | 99956 | 195082 | 99938 | 50,091.0 | 6,152.3 | 0.12 |
| layered | 100000 | critical | 10% | 39600 | early_stop | 99956 | 195034 | 99938 | 60,849.8 | 6,152.3 | 0.10 |
| layered | 100000 | distributed | 10% | 39600 | conservative | 99967 | 194427 | 99856 | 50,777.1 | 6,189.8 | 0.12 |
| layered | 100000 | distributed | 10% | 39600 | early_stop | 99967 | 192760 | 99856 | 62,104.3 | 6,189.8 | 0.10 |
| layered | 100000 | localized | 10% | 39600 | conservative | 99151 | 108709 | 99140 | 27,441.8 | 6,331.3 | 0.23 |
| layered | 100000 | localized | 10% | 39600 | early_stop | 99151 | 108696 | 99140 | 30,884.2 | 6,331.3 | 0.20 |
| random | 100000 | critical | 0% | 0 | conservative | 0 | 0 | 0 | 0.32 | 7,066.2 | 22116.38 |
| random | 100000 | critical | 0% | 0 | early_stop | 0 | 0 | 0 | 0.45 | 7,066.2 | 15633.15 |
| random | 100000 | distributed | 0% | 0 | conservative | 0 | 0 | 0 | 0.64 | 7,098.9 | 11118.04 |
| random | 100000 | distributed | 0% | 0 | early_stop | 0 | 0 | 0 | 0.56 | 7,098.9 | 12609.00 |
| random | 100000 | localized | 0% | 0 | conservative | 0 | 0 | 0 | 0.51 | 7,143.7 | 14020.92 |
| random | 100000 | localized | 0% | 0 | early_stop | 0 | 0 | 0 | 0.57 | 7,143.7 | 12532.73 |
| random | 100000 | critical | 0.01% | 40 | conservative | 98229 | 108732 | 98065 | 26,624.7 | 6,948.2 | 0.26 |
| random | 100000 | critical | 0.01% | 40 | early_stop | 98229 | 102974 | 98065 | 30,028.5 | 6,948.2 | 0.23 |
| random | 100000 | distributed | 0.01% | 40 | conservative | 89358 | 90711 | 26 | 19,816.3 | 7,449.0 | 0.38 |
| random | 100000 | distributed | 0.01% | 40 | early_stop | 89358 | 182 | 26 | 56.00 | 7,449.0 | 133.02 |
| random | 100000 | localized | 0.01% | 40 | conservative | 71628 | 71631 | 393 | 15,107.1 | 7,446.6 | 0.49 |
| random | 100000 | localized | 0.01% | 40 | early_stop | 71628 | 2133 | 393 | 488.5 | 7,446.6 | 15.24 |
| random | 100000 | critical | 0.1% | 400 | conservative | 98441 | 117802 | 98162 | 28,888.8 | 7,216.1 | 0.25 |
| random | 100000 | critical | 0.1% | 400 | early_stop | 98441 | 109518 | 98162 | 32,463.8 | 7,216.1 | 0.22 |
| random | 100000 | distributed | 0.1% | 400 | conservative | 97639 | 112106 | 1810 | 25,334.3 | 7,146.7 | 0.28 |
| random | 100000 | distributed | 0.1% | 400 | early_stop | 97639 | 6419 | 1810 | 1,611.4 | 7,146.7 | 4.44 |
| random | 100000 | localized | 0.1% | 400 | conservative | 60052 | 60484 | 1485 | 13,410.5 | 7,044.3 | 0.53 |
| random | 100000 | localized | 0.1% | 400 | early_stop | 60052 | 4293 | 1485 | 1,147.5 | 7,044.3 | 6.14 |
| random | 100000 | critical | 1% | 4000 | conservative | 98815 | 136885 | 98586 | 33,572.4 | 6,994.9 | 0.21 |
| random | 100000 | critical | 1% | 4000 | early_stop | 98815 | 131247 | 98586 | 40,647.4 | 6,994.9 | 0.17 |
| random | 100000 | distributed | 1% | 4000 | conservative | 98711 | 132062 | 33803 | 31,784.8 | 6,984.9 | 0.22 |
| random | 100000 | distributed | 1% | 4000 | early_stop | 98711 | 77330 | 33803 | 23,445.5 | 6,984.9 | 0.30 |
| random | 100000 | localized | 1% | 4000 | conservative | 98485 | 121354 | 14608 | 29,022.8 | 6,920.3 | 0.24 |
| random | 100000 | localized | 1% | 4000 | early_stop | 98485 | 52087 | 14608 | 14,170.1 | 6,920.3 | 0.49 |
| random | 100000 | critical | 5% | 20000 | conservative | 99086 | 154861 | 98976 | 41,018.3 | 7,038.4 | 0.17 |
| random | 100000 | critical | 5% | 20000 | early_stop | 99086 | 153377 | 98976 | 50,381.9 | 7,038.4 | 0.14 |
| random | 100000 | distributed | 5% | 20000 | conservative | 99006 | 146305 | 98479 | 39,122.1 | 7,018.8 | 0.18 |
| random | 100000 | distributed | 5% | 20000 | early_stop | 99006 | 137720 | 98479 | 46,965.1 | 7,018.8 | 0.15 |
| random | 100000 | localized | 5% | 20000 | conservative | 98677 | 130244 | 98239 | 35,314.1 | 7,388.4 | 0.21 |
| random | 100000 | localized | 5% | 20000 | early_stop | 98677 | 117768 | 98239 | 41,185.7 | 7,388.4 | 0.18 |
| random | 100000 | critical | 10% | 40000 | conservative | 99195 | 162442 | 99137 | 46,683.0 | 7,100.5 | 0.15 |
| random | 100000 | critical | 10% | 40000 | early_stop | 99195 | 161835 | 99137 | 56,250.1 | 7,100.5 | 0.13 |
| random | 100000 | distributed | 10% | 40000 | conservative | 99149 | 154160 | 98774 | 45,353.6 | 7,112.8 | 0.16 |
| random | 100000 | distributed | 10% | 40000 | early_stop | 99149 | 149170 | 98774 | 53,717.1 | 7,112.8 | 0.13 |
| random | 100000 | localized | 10% | 40000 | conservative | 98797 | 136435 | 98375 | 40,115.9 | 7,125.8 | 0.18 |
| random | 100000 | localized | 10% | 40000 | early_stop | 98797 | 126561 | 98375 | 47,207.0 | 7,125.8 | 0.15 |
| reconvergent | 100000 | critical | 0% | 0 | conservative | 0 | 0 | 0 | 0.38 | 6,294.0 | 16369.19 |
| reconvergent | 100000 | critical | 0% | 0 | early_stop | 0 | 0 | 0 | 0.40 | 6,294.0 | 15913.92 |
| reconvergent | 100000 | distributed | 0% | 0 | conservative | 0 | 0 | 0 | 0.31 | 6,289.7 | 20127.04 |
| reconvergent | 100000 | distributed | 0% | 0 | early_stop | 0 | 0 | 0 | 0.47 | 6,289.7 | 13410.87 |
| reconvergent | 100000 | localized | 0% | 0 | conservative | 0 | 0 | 0 | 0.32 | 6,327.3 | 20054.77 |
| reconvergent | 100000 | localized | 0% | 0 | early_stop | 0 | 0 | 0 | 0.45 | 6,327.3 | 13967.50 |
| reconvergent | 100000 | critical | 0.01% | 40 | conservative | 99605 | 165319 | 81745 | 34,266.8 | 6,308.1 | 0.18 |
| reconvergent | 100000 | critical | 0.01% | 40 | early_stop | 99605 | 136503 | 81745 | 34,260.4 | 6,308.1 | 0.18 |
| reconvergent | 100000 | distributed | 0.01% | 40 | conservative | 99815 | 175960 | 272 | 33,009.8 | 6,337.3 | 0.19 |
| reconvergent | 100000 | distributed | 0.01% | 40 | early_stop | 99815 | 1107 | 272 | 216.6 | 6,337.3 | 29.26 |
| reconvergent | 100000 | localized | 0.01% | 40 | conservative | 91992 | 92008 | 203 | 17,330.4 | 6,190.8 | 0.36 |
| reconvergent | 100000 | localized | 0.01% | 40 | early_stop | 91992 | 826 | 203 | 165.6 | 6,190.8 | 37.38 |
| reconvergent | 100000 | critical | 0.1% | 396 | conservative | 99920 | 185323 | 98993 | 38,185.5 | 6,317.4 | 0.17 |
| reconvergent | 100000 | critical | 0.1% | 396 | early_stop | 99920 | 168334 | 98993 | 42,266.2 | 6,317.4 | 0.15 |
| reconvergent | 100000 | distributed | 0.1% | 396 | conservative | 99897 | 182665 | 3355 | 35,166.7 | 6,405.1 | 0.18 |
| reconvergent | 100000 | distributed | 0.1% | 396 | early_stop | 99897 | 12792 | 3355 | 2,685.5 | 6,405.1 | 2.39 |
| reconvergent | 100000 | localized | 0.1% | 396 | conservative | 98016 | 98654 | 3801 | 19,127.8 | 6,338.6 | 0.33 |
| reconvergent | 100000 | localized | 0.1% | 396 | early_stop | 98016 | 13527 | 3801 | 3,068.1 | 6,338.6 | 2.07 |
| reconvergent | 100000 | critical | 1% | 3960 | conservative | 99975 | 190851 | 99884 | 40,807.2 | 6,477.5 | 0.16 |
| reconvergent | 100000 | critical | 1% | 3960 | early_stop | 99975 | 188266 | 99884 | 51,022.8 | 6,477.5 | 0.13 |
| reconvergent | 100000 | distributed | 1% | 3960 | conservative | 99962 | 188345 | 94246 | 41,013.1 | 6,257.9 | 0.15 |
| reconvergent | 100000 | distributed | 1% | 3960 | early_stop | 99962 | 161035 | 94246 | 43,670.0 | 6,257.9 | 0.14 |
| reconvergent | 100000 | localized | 1% | 3960 | conservative | 98273 | 105453 | 34622 | 22,068.9 | 6,281.0 | 0.28 |
| reconvergent | 100000 | localized | 1% | 3960 | early_stop | 98273 | 69800 | 34622 | 18,112.5 | 6,281.0 | 0.35 |
| reconvergent | 100000 | critical | 5% | 19800 | conservative | 99988 | 193850 | 99973 | 46,349.0 | 6,531.5 | 0.14 |
| reconvergent | 100000 | critical | 5% | 19800 | early_stop | 99988 | 193617 | 99973 | 58,042.1 | 6,531.5 | 0.11 |
| reconvergent | 100000 | distributed | 5% | 19800 | conservative | 99982 | 191851 | 99722 | 46,694.3 | 6,244.8 | 0.13 |
| reconvergent | 100000 | distributed | 5% | 19800 | early_stop | 99982 | 185870 | 99722 | 56,269.9 | 6,244.8 | 0.11 |
| reconvergent | 100000 | localized | 5% | 19800 | conservative | 98522 | 115004 | 97488 | 27,281.4 | 6,381.4 | 0.23 |
| reconvergent | 100000 | localized | 5% | 19800 | early_stop | 98522 | 110681 | 97488 | 30,396.2 | 6,381.4 | 0.21 |
| reconvergent | 100000 | critical | 10% | 39600 | conservative | 99989 | 194864 | 99983 | 52,038.3 | 6,560.3 | 0.13 |
| reconvergent | 100000 | critical | 10% | 39600 | early_stop | 99989 | 194820 | 99983 | 64,350.5 | 6,560.3 | 0.10 |
| reconvergent | 100000 | distributed | 10% | 39600 | conservative | 99987 | 193204 | 99903 | 51,203.2 | 6,243.4 | 0.12 |
| reconvergent | 100000 | distributed | 10% | 39600 | early_stop | 99987 | 191065 | 99903 | 63,885.7 | 6,243.4 | 0.10 |
| reconvergent | 100000 | localized | 10% | 39600 | conservative | 99154 | 118219 | 99071 | 31,598.5 | 6,336.2 | 0.20 |
| reconvergent | 100000 | localized | 10% | 39600 | early_stop | 99154 | 115803 | 99071 | 35,184.3 | 6,336.2 | 0.18 |

## Experiment D — level-parallel propagation (CSR)

Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. Engine spin/block = LevelPool barrier kinds, tbb = level-parallel oneTBB, tbb_dag = dependency-driven oneTBB (no levels).

_(no data)_

## Experiment E — traversal (CSR)

Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). The last two columns run the same pull propagation over Kahn vs DFS orders.

_(no data)_

## Memory and noise

peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); structure memory is the computed size of the graph arrays.

| topology | nodes | peak RSS MiB |
|---|---|---|
| layered | 100000 | 58.2 |
| random | 100000 | 58.8 |
| reconvergent | 100000 | 56.5 |

37 configuration(s) with CV > 10% (median > 100 µs): layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/conservative/t1; layered/100000/csr/full_recompute/pull/t1; layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/conservative/t1; layered/100000/csr/full_recompute/pull/t1; layered/100000/csr/full_recompute/pull/t1; layered/100000/csr/incremental/conservative/t1; layered/100000/csr/full_recompute/pull/t1; layered/100000/csr/incremental/early_stop/t1; layered/100000/csr/incremental/early_stop/t1; reconvergent/100000/csr/incremental/early_stop/t1; reconvergent/100000/csr/incremental/early_stop/t1; reconvergent/100000/csr/incremental/early_stop/t1

