# Level-order layout, level buckets and merged narrow levels (Experiment F)

Measured on 2026-12-13 on an Intel Core i5-10500T (6 cores, desktop in use, governor `powersave`).
All values are medians; AT + RT is the serial or parallel arrival plus required time. Every row in
every suite was verified and is bit-identical to the reference engine.

## 1. Renumbering nodes in level order

Shuffled input (the generator's default), 6 threads = spin barrier:

| Graph | Nodes | 1 thread, before → after (ms) | | 6 threads, before → after (ms) | |
|---|---|---|---|---|---|
| layered | 100K | 5.58 → 2.49 | 2.24× | 2.01 → 1.39 | 1.44× |
| reconvergent | 100K | 5.67 → 2.52 | 2.25× | 2.02 → 1.04 | 1.95× |
| random | 100K | 6.56 → 4.09 | 1.60× | 1.96 → 1.08 | 1.82× |
| layered | 1M | 151.8 → 26.8 | 5.66× | 43.8 → 6.8 | 6.45× |
| reconvergent | 1M | 153.8 → 30.1 | 5.12× | 43.9 → 8.2 | 5.37× |
| random | 1M | 167.6 → 46.5 | 3.60× | 49.1 → 10.6 | 4.65× |

Control: input whose ids were never shuffled:

| Graph | Nodes | 1 thread | 6 threads |
|---|---|---|---|
| layered | 1M | 1.96× | 1.97× |
| reconvergent | 1M | 1.84× | 1.82× |
| random | 1M | 3.04× | 3.67× |

At 100K the control gains 1.35–1.50× with 1 thread and 1.27–1.85× with 6.

**Cost.** Renumbering, including the second CSR build, takes ≈ 35 ms (100K) and ≈ 1.3 s (1M) on
shuffled input. It pays off after 10–15 serial passes, or 33–56 passes with 6 threads.

## 2. Level buckets instead of a priority queue (incremental)

Same nodes evaluated, less time: 1.13–2.25× faster on `csr` (median 1.87×), 1.17–2.46× on
`csr_level` (median 2.11×). Speedup over a full serial recompute, 100K nodes, `csr`, range over the
three graphs (below 1 = slower than recomputing everything):

| Edited edges | Where | Priority queue | Level buckets |
|---|---|---|---|
| 0.01 % | distributed | 28–139 | 38–156 |
| 0.1 % | distributed | 1.3–4.2 | 2.3–7.2 |
| 0.1 % | localized | 2.1–6.0 | 3.8–10.5 |
| 1 % | distributed | 0.15–0.29 | 0.29–0.62 |
| 1 % | localized | 0.32–0.46 | 0.58–1.02 |
| 0.01 % | critical | 0.18–0.26 | 0.35–0.52 |

Large or critical edits still lose to a full recompute.

## 3. Merging narrow levels

100K nodes, 6 threads, AT + RT. Merging removes most of the penalty but never beats one thread:

| Graph | Barrier | Before (ms) | Merged (ms) | Serial / merged |
|---|---|---|---|---|
| chain | spin | 98.8 | 4.8 | 0.42 |
| layered, 50 nodes per level | spin | 6.7 | 6.0 | 0.88 |
| layered, 50 nodes per level | block | 11.3 | 6.0 | 0.87 |

## Data and how runs were accepted

| Suite | Commit | Files |
|---|---|---|
| `layout` | `8e00308` | `layout_*`, [report](layout_report.md) |
| `layout_incremental` | `8e00308` | `layout_incremental_*`, [report](layout_incremental_report.md) |
| `layout_ordered` | `d71d8eb` | `layout_ordered_*`, [report](layout_ordered_report.md) |
| `narrow_levels` | `d71d8eb` | `narrow_levels_*`, [report](narrow_levels_report.md) |

The two commits differ only in configs and docs.

The desktop was in use, so a noise rule was set after two disturbed `layout` runs and before the
runs reported here. It looks only at the baseline (serial `pull` on `csr`): within one graph, the
slowest repetition must be at most 1.4× the fastest, for arrival, for required and for the full
recompute of incremental suites.

- `layout_incremental`, `layout_ordered` and `narrow_levels` passed. The last two had been measured
  before the rule existed.
- `layout` failed three times, with 12, 10 and 2 of 36 checks over the limit. The third run is used.
  Its two failing graphs (reconvergent, 100K, seeds 20261017 and 20261019; 1.53× and 1.42×) were
  measured again and passed the first time. `layout_*.csv` holds the new rows;
  `replaced_points_*.csv` holds the replaced ones. The two `layout_retry_*.meta.json` files describe
  the repeated measurements.

The rule does not cover the parallel rows: in `layout`, 49 of 180 arrival/required cells still have a
coefficient of variation above 10 %.
