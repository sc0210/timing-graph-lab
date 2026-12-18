# Hybrid incremental update: sweep dense levels whole (Experiment H)

Measured on 2026-12-18 on an Intel Core i5-10500T (6 cores, desktop in use, governor `powersave`).
Same machine as [i5-10500T-level-order/](../i5-10500T-level-order/README.md). All values are medians
over repetitions, then over three seeds. Every row in both suites was verified and is bit-identical to
the reference engine.

`hybrid_buckets` works like `level_buckets` until a level's bucket holds at least `dense_fraction`
(default 0.3) of that level. It then evaluates the whole level, and keeps sweeping level by level
until no changed node feeds a later level. `parallel_hybrid` does the same with each level split over
2, 4 or 6 threads. Both change the same nodes as `level_buckets`; they may evaluate more.

## 1. Hybrid against level buckets, and against a full recompute

1M nodes, range over the three graphs. "Hybrid / buckets" above 1 means the hybrid is faster
(serial: 1 thread; parallel: best of 2/4/6 threads for each mode). "vs full" above 1 means the hybrid
beats the full recompute: the serial full recompute for the serial hybrid, the fastest serial or
parallel one for the parallel hybrid. The first number includes applying the edits to the graph, the
second leaves it out. The full recompute rows never include it.

`csr`:

| Edited edges | Where | Hybrid / buckets, serial | Hybrid / buckets, parallel | Serial vs full | Parallel vs full |
|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00 | 0.99–1.01 | 22–79 → 23–88 | 9.0–22 → 9.4–24 |
| 0.01 % | localized | 0.99–1.01 | 0.99–1.00 | 41–139 → 43–162 | 13–38 → 14–44 |
| 0.01 % | critical | 2.22–2.42 | 1.64–2.42 | 0.77–1.09 → 0.77–1.09 | 0.77–1.04 → 0.77–1.05 |
| 0.1 % | distributed | **0.41**–1.00 | 0.70–1.02 | 1.24–2.18 → 1.26–2.23 | 0.97–2.49 → 1.01–2.73 |
| 0.1 % | localized | **0.67**–1.00 | 0.54–1.00 | 2.65–8.35 → 2.72–9.00 | 2.49–3.39 → 2.69–3.79 |
| 0.1 % | critical | 2.01–2.93 | 1.89–2.49 | 0.68–0.89 → 0.69–0.90 | 0.69–0.85 → 0.71–0.87 |
| 1 % | distributed | 1.64–2.38 | 1.57–2.05 | 0.64–0.78 → 0.69–0.84 | 0.54–0.62 → 0.68–0.80 |
| 1 % | localized | 1.94–2.23 | 1.33–2.00 | 0.96–1.03 → 1.04–1.14 | 0.76–0.84 → 0.98–1.11 |
| 1 % | critical | 1.86–3.02 | 1.53–2.27 | 0.63–0.66 → 0.68–0.71 | 0.47–0.57 → 0.58–0.72 |

`csr_level` (nodes renumbered in level order):

| Edited edges | Where | Hybrid / buckets, serial | Hybrid / buckets, parallel | Serial vs full | Parallel vs full |
|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00 | 0.90–1.00 | 6.7–29 → 7.1–34 | 1.9–5.6 → 2.0–6.5 |
| 0.01 % | localized | 1.00–1.01 | 0.99–1.00 | 16–50 → 17–62 | 4.1–9.6 → 4.5–11 |
| 0.01 % | critical | 3.00–3.70 | 3.75–5.71 | 0.73–1.34 → 0.74–1.35 | 0.62–0.89 → 0.63–0.90 |
| 0.1 % | distributed | **0.78**–1.22 | 0.99–1.38 | 0.92–1.33 → 0.97–1.40 | 0.43–0.73 → 0.48–0.85 |
| 0.1 % | localized | 1.00 | 1.00 | 1.86–3.89 → 2.00–4.43 | 0.83–1.27 → 0.97–1.55 |
| 0.1 % | critical | 3.03–3.88 | 4.20–6.24 | 0.71–0.96 → 0.73–0.99 | 0.56–0.62 → 0.64–0.71 |
| 1 % | distributed | 2.12–2.63 | 2.10–3.14 | 0.45–0.63 → 0.60–0.81 | 0.24–0.27 → 0.49–0.57 |
| 1 % | localized | 2.19–2.78 | 2.18–2.82 | 0.75–0.89 → 1.02–1.18 | 0.35–0.42 → 0.73–0.96 |
| 1 % | critical | 2.67–3.35 | 2.62–3.86 | 0.54–0.65 → 0.75–0.83 | 0.27–0.32 → 0.63–0.68 |

- **Large or critical edits:** the hybrid is 1.6–3.0× faster than level buckets on `csr` and
  2.1–3.9× on `csr_level` with one thread, and up to 6.2× in parallel on `csr_level`, where a whole
  level splits evenly between threads. It evaluates 1.03–1.48× as many nodes as level buckets, but a
  node in a sweep costs much less than one taken from a bucket.
- **Tiny edits (0.01 %, not critical):** no level becomes dense, so the hybrid never sweeps and
  takes about the same time as level buckets (0.90–1.01×).
- **0.1 % edits depend on the graph and seed.** The table shows medians over seeds; single seeds go
  from 0.41× (random, seed 20261019, distributed, `csr`: 54.6 → 132.8 ms) to 2.16× (random, seed
  20261017, localized, `csr`: 302.7 → 140.2 ms), and on `csr_level` from 0.78× to 3.38×. In the
  losing cases a sweep starts on a level just over the threshold and then runs almost to the end of
  the graph: the sweep goes on as long as one node it changed feeds a later level, and with 10,000
  nodes per level there almost always is one. This happens on layered graphs too, whose edges never
  skip a level. The worst case evaluates 1.04M nodes where level buckets evaluate 182K. From
  that cell, each extra node costs ≈ 0.09 µs on `csr` and ≈ 0.009 µs on `csr_level`, so the same
  extra work costs `csr` ten times as much.
- **Against a full recompute** (edits left out): one thread now wins at 1 % localized on both
  representations (1.04–1.14× on `csr`, 1.02–1.18× on `csr_level`), and at 0.01 % critical on some
  graphs (up to 1.09× on `csr`, 1.35× on `csr_level`). Level buckets lost in all of these cells. Other
  1 % and critical edits still lose (0.60–0.99×). The parallel full recompute is faster still, so in
  parallel the hybrid wins clearly only on edits of 0.01 % that are not critical, and of 0.1 % on
  `csr`. Critical edits and 1 % edits lose in parallel.
- **Applying the edits** is serial and costs the same in every mode. At 1 % on `csr_level` it is
  about half of the parallel hybrid's time: leaving it out raises "vs full" from 0.24–0.42 to
  0.49–0.96.

## 2. Choosing `dense_fraction`

`configs/hybrid_fraction.json`: 1M nodes, one seed (20261017), 0.1 % and 1 % edits, three
distributions, one thread, edits left out. 36 rows per fraction:

| `dense_fraction` | Rows within 10 % of the best fraction | Worst / best | Rows > 5 % slower than level buckets |
|---|---|---|---|
| 0.1 | 24 | 3.50 (reconvergent, `csr`, 0.1 % localized) | 10 |
| 0.2 | 28 | 2.59 (layered, `csr`, 0.1 % localized) | 8 |
| **0.3** | **36** | 1.06 (random, `csr_level`, 1 % distributed) | **0** |
| 0.5 | 34 | 1.36 (random, `csr_level`, 1 % distributed) | 0 |
| 1.0 | 14 | 3.49 (random, `csr_level`, 0.1 % localized) | 0 |

A low fraction sweeps too early at 0.1 % edits; 1.0 sweeps only when every node of a level is
queued, which almost never happens. 0.3 is the best choice on this seed. But it is also the seed the
default was picked on during development, and the other two seeds in section 1 show losses at 0.3.
The default is therefore tuned on one seed. A sweep that can stop when levels become sparse again
might remove the losses; that was not tried.

## Data and how runs were accepted

| Suite | Commit | Files |
|---|---|---|
| `hybrid_incremental` | `ffa8007` | `hybrid_incremental_*`, [report](hybrid_incremental_report.md) |
| `hybrid_fraction` | `ffa8007` | `hybrid_fraction_*`, [report](hybrid_fraction_report.md) |

Both suites passed the Release, ASan+UBSan and TSan tests before measuring, and no point failed.
They use the noise rule of [i5-10500T-level-order/](../i5-10500T-level-order/README.md#data-and-how-runs-were-accepted)
(serial `pull` on `csr`: within one graph, slowest repetition ≤ 1.4× the fastest).

- `hybrid_fraction` passed.
- `hybrid_incremental` failed on the full recompute of the three reconvergent 100K graphs (1.91×,
  1.59×, 2.34×). They were measured again and passed the first time.
  `hybrid_incremental_20261218-152850.csv` holds the new rows, `replaced_points_20261218-152850.csv`
  the replaced ones, and `hybrid_incremental_retry_*.meta.json` describes the repeat.

The rule does not cover the parallel rows.
