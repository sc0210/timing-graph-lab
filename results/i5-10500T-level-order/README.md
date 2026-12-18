# Level-order layout, level buckets and merged narrow levels, parallel incremental update (Experiments F and G)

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

## 4. Parallel incremental update (Experiment G)

`parallel_buckets` splits each level's bucket between 2, 4 or 6 threads; the best thread count is
shown. "vs full" compares with the faster of the serial and the parallel full recompute (spin
barrier, merged narrow levels, 2/4/6 threads) on the same representation; above 1 the incremental
update wins. 1M nodes, range over the three graphs:

| Edited edges | Where | `csr`: parallel / serial update | `csr`: vs full, serial → parallel update | `csr_level`: parallel / serial update | `csr_level`: vs full, serial → parallel update |
|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00–1.26 | 5.8–22 → 7.3–22 | 1.01–1.12 | 1.8–5.5 → 2.0–5.6 |
| 0.01 % | localized | 1.00–1.34 | 11–38 → 13–38 | 1.00–1.22 | 3.8–9.8 → 4.2–9.8 |
| 0.1 % | distributed | 1.91–3.78 | 0.35–0.87 → 0.97–2.26 | 1.64–2.46 | 0.19–0.33 → 0.32–0.60 |
| 0.1 % | localized | 1.46–3.62 | 1.03–2.37 → 2.74–3.71 | 1.39–2.41 | 0.48–0.77 → 0.83–1.14 |
| 1 % | distributed | 2.96–4.84 | 0.07–0.13 → 0.27–0.39 | 1.79–2.34 | 0.04–0.06 → 0.08–0.12 |
| 1 % | localized | 2.96–4.52 | 0.13–0.15 → 0.38–0.57 | 1.70–2.47 | 0.06–0.08 → 0.12–0.18 |
| 0.01–1 % | critical | 3.07–5.72 | 0.06–0.14 → 0.24–0.47 | 1.89–2.95 | 0.04–0.07 → 0.07–0.17 |

- Threads help only when an update has enough nodes to share: tiny edits gain at most 1.34×,
  large or critical edits 3.1–5.7× on `csr`, always with 6 threads.
- On `csr` this moves the break-even point. At 0.1 % distributed the serial update lost on all three
  graphs; the parallel one wins on two and ties on the third. At 0.1 % localized the win grows from
  1.0–2.4× to 2.7–3.7×. 1 % and critical edits still lose.
- On `csr_level` the gain is smaller (at most 3.0×) and the full recompute is 5–6× faster than on
  `csr` to begin with, so the update wins clearly only at 0.01 %; 0.1 % localized is about even. Why `csr_level` gains less was not measured.
  Two untested guesses: the serial update is already less memory-bound there, or threads share
  cache lines of per-node flags that renumbering puts next to each other.
- At 100K the gain is at most 2.6× on `csr` and 1.6× on `csr_level`. As with the serial update,
  0.01 % edits win, 0.1 % edits depend on the graph, and 1 % or critical edits lose.

## Data and how runs were accepted

| Suite | Commit | Files |
|---|---|---|
| `layout` | `8e00308` | `layout_*`, [report](layout_report.md) |
| `layout_incremental` | `8e00308` | `layout_incremental_*`, [report](layout_incremental_report.md) |
| `layout_ordered` | `d71d8eb` | `layout_ordered_*`, [report](layout_ordered_report.md) |
| `narrow_levels` | `d71d8eb` | `narrow_levels_*`, [report](narrow_levels_report.md) |
| `parallel_incremental` | `1da158b` | `parallel_incremental_*`, [report](parallel_incremental_report.md) |

`d71d8eb` and `8e00308` differ only in configs and docs; `1da158b` adds the parallel update.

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
- `parallel_incremental` failed on one graph: layered, 100K, seed 20261019, full recompute 1.88×.
  Three repeats of that graph failed too (2.22×, 1.77×, 1.45×), so the original rows are kept;
  `parallel_incremental_retry_*.meta.json` describe the repeats. Leaving the graph out changes only
  100K cells, most of them layered at 0.01–0.1 % distributed, where the median falls on another
  seed. The 1M table and the findings above do not change.

The rule does not cover the parallel rows: in `layout`, 49 of 180 arrival/required cells still have a
coefficient of variation above 10 %.
