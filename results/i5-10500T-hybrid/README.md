# Hybrid incremental update: sweep dense levels whole (Experiment H)

Measured on 2026-12-19 on an Intel Core i5-10500T (6 cores, desktop in use, governor `powersave`).
Same machine as [i5-10500T-level-order/](../i5-10500T-level-order/README.md). All values are medians
over repetitions. Every row in both suites was verified and is bit-identical to the reference engine.

`hybrid_buckets` works like `level_buckets` until a level's bucket holds at least `dense_fraction`
of that level. Then it evaluates the whole level and keeps sweeping level by level. The sweep stops
in one of two ways:

- No node changed by the sweep feeds a later level.
- Fewer than `dense_exit` (default 0.1) of a level's nodes changed. The nodes the sweep changed then
  put their fanout past that level into the buckets, and the update goes on in bucket mode.

`dense_fraction` defaults to 0.4 on `csr` and 0.3 on `csr_level`, chosen leave-one-seed-out
(section 2). `parallel_hybrid` does the same with each level split over 2, 4 or 6 threads. Both
change the same nodes as `level_buckets`; they may evaluate more.

This is the second version (v2). The first one (v1) had no early stop and used `dense_fraction` 0.3
for both representations, tuned on one seed. Its data and README are in git history at commit
`551e39f`. Section 3 compares the two.

## 1. Hybrid against level buckets, and against a full recompute

1M nodes, three graphs, three seeds. In the three "Hybrid / buckets" columns, values above 1 mean
the hybrid is faster:

- **Serial:** 1 thread. The range covers the three graphs, each taken as the median over seeds.
- **Single seeds:** the same ratio for each of the nine graph/seed pairs on its own.
- **Parallel:** the best of 2/4/6 threads for each mode.

"vs full" above 1 means the hybrid beats the full recompute: the serial one for the serial hybrid,
the fastest serial or parallel one for the parallel hybrid. The first number includes applying the
edits to the graph, the second leaves it out. The full recompute rows never include it.

`csr` (`dense_fraction` 0.4):

| Edited edges | Where | Hybrid / buckets, serial | Single seeds | Hybrid / buckets, parallel | Serial vs full | Parallel vs full |
|---|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00 | 0.99–1.00 | 0.98–1.00 | 21–78 → 22–87 | 7.1–21 → 7.3–23 |
| 0.01 % | localized | 1.00 | 1.00–1.02 | 1.00 | 40–138 → 41–161 | 13–38 → 14–44 |
| 0.01 % | critical | 2.03–2.28 | 1.82–2.47 | 1.62–2.23 | 0.70–0.99 → 0.70–0.99 | 0.71–0.97 → 0.72–0.97 |
| 0.1 % | distributed | 1.00–1.01 | 0.99–1.33 | 1.00–1.04 | 1.32–3.11 → 1.34–3.22 | 0.99–2.48 → 1.03–2.77 |
| 0.1 % | localized | 1.00 | **0.94**–1.97 | 1.00 | 3.68–8.29 → 3.82–8.94 | 2.73–4.33 → 3.02–5.11 |
| 0.1 % | critical | 1.85–2.66 | 1.82–2.66 | 1.78–2.30 | 0.63–0.79 → 0.63–0.80 | 0.64–0.74 → 0.66–0.76 |
| 1 % | distributed | 1.45–2.16 | **0.89**–2.32 | 1.41–1.94 | 0.57–0.70 → 0.61–0.75 | 0.51–0.56 → 0.63–0.71 |
| 1 % | localized | 1.72–2.08 | 1.58–2.19 | 1.37–1.88 | 0.87–0.93 → 0.93–1.02 | 0.72–0.78 → 0.91–1.06 |
| 1 % | critical | 1.67–2.73 | 1.65–2.73 | 1.65–2.13 | 0.57–0.58 → 0.60–0.62 | 0.50–0.52 → 0.61–0.65 |

`csr_level` (nodes renumbered in level order, `dense_fraction` 0.3):

| Edited edges | Where | Hybrid / buckets, serial | Single seeds | Hybrid / buckets, parallel | Serial vs full | Parallel vs full |
|---|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00 | 0.99–1.00 | 1.00 | 7.5–30 → 7.9–34 | 2.0–5.5 → 2.1–6.4 |
| 0.01 % | localized | 0.99–1.00 | 0.99–1.00 | 0.99–1.00 | 17–49 → 18–60 | 4.2–9.3 → 4.6–11 |
| 0.01 % | critical | 2.62–3.47 | 2.39–3.65 | 4.14–5.44 | 0.70–1.28 → 0.70–1.29 | 0.60–0.82 → 0.61–0.84 |
| 0.1 % | distributed | 0.99–1.16 | **0.89**–1.67 | 1.00–1.34 | 0.96–1.71 → 1.02–1.83 | 0.41–0.65 → 0.46–0.78 |
| 0.1 % | localized | 1.00 | 0.99–3.31 | 0.99–1.00 | 1.94–4.01 → 2.10–4.56 | 0.83–1.19 → 0.98–1.50 |
| 0.1 % | critical | 2.84–3.45 | 2.80–3.47 | 3.56–6.12 | 0.68–0.91 → 0.70–0.94 | 0.50–0.60 → 0.54–0.70 |
| 1 % | distributed | 1.97–2.41 | 1.27–2.58 | 1.98–3.09 | 0.43–0.60 → 0.57–0.76 | 0.24 → 0.43–0.55 |
| 1 % | localized | 1.98–2.68 | 1.77–2.71 | 2.05–2.75 | 0.71–0.86 → 0.95–1.12 | 0.34–0.39 → 0.68–0.93 |
| 1 % | critical | 2.36–3.13 | 2.35–3.13 | 2.48–3.63 | 0.51–0.58 → 0.71–0.72 | 0.25–0.26 → 0.43–0.63 |

- **Large or critical edits:** with one thread, the hybrid is 1.4–2.7× faster than level buckets
  on `csr` and 2.0–3.5× on `csr_level`. In parallel on `csr_level` it is up to 6.1× faster, because
  a whole level splits evenly between threads.
- **Tiny edits (0.01 %, not critical):** no level becomes dense, so the hybrid never sweeps. It
  takes the same time as level buckets (0.98–1.02×).
- **0.1 % edits** no longer lose much. In v1 the worst single seed was 0.41× (`csr`); now no
  single seed is below 0.89×.
- **Three cells are still more than 5 % slower than level buckets** on a single seed:

  | Cell | Buckets → hybrid | Evaluated nodes, buckets → hybrid |
  |---|---|---|
  | `csr`, random, seed 20261017, 1 % distributed | 207.8 → 234.8 ms (0.89×) | 605K → 986K |
  | `csr_level`, random, seed 20261018, 0.1 % distributed | 41.4 → 46.4 ms (0.89×) | 329K → 927K |
  | `csr`, reconvergent, seed 20261019, 0.1 % localized | 86.2 → 92.0 ms (0.94×) | 272K → 412K |

  In each of them a higher `dense_fraction` would have matched level buckets (section 2): 0.7, 0.4
  and 0.5 respectively. The parallel hybrid has the same worst cell on `csr` (0.88×).
- **Against a full recompute** (edits left out), one thread wins in two places:
  - 1 % localized: on some graphs (0.95–1.12× on `csr_level`, 0.93–1.02× on `csr`).
  - 0.01 % critical: on some graphs (up to 1.29× on `csr_level`).

  Other 1 % and critical edits still lose (0.57–0.99×). The parallel full recompute is faster
  still. In parallel, the hybrid wins clearly only on edits that are not critical: 0.01 % on both
  representations, and 0.1 % on `csr`.
- **Applying the edits** is serial and costs the same in every mode. At 1 % on `csr_level` it is
  about half of the parallel hybrid's time.

## 2. Choosing `dense_fraction`, leave one seed out

`configs/hybrid_fraction.json`: 1M nodes, three graphs, three seeds (20261017–19), 0.1 % and 1 %
edits, three distributions, one thread, `dense_exit` 0.1. That gives 18 cells per representation
and seed.

The score of a fraction in a cell is the hybrid's time divided by level buckets, both with the
edits left out and both from the same run. Lower is better. For each seed:

1. Leave that seed out.
2. On the other two seeds, pick the fraction with the lowest geometric mean.
3. Report that fraction on the seed left out.

The script is [`scripts/choose_dense_fraction.py`](../../scripts/choose_dense_fraction.py).

All seeds (geometric mean / worst cell):

| `dense_fraction` | `csr` | `csr_level` |
|---|---|---|
| 0.2 | 0.650 / 2.01 | 0.466 / 1.15 |
| 0.3 | 0.612 / 1.93 | **0.461** / 1.11 |
| 0.4 | **0.598** / 1.14 | 0.467 / 1.03 |
| 0.5 | 0.605 / 1.10 | 0.475 / 1.02 |
| 0.7 | 0.606 / 1.01 | 0.497 / 1.00 |
| 1.0 | 0.811 / 1.03 | 0.747 / 1.03 |

Leaving one seed out:

| Seed left out | `csr`: chosen | `csr`: on the seed left out | `csr_level`: chosen | `csr_level`: on the seed left out |
|---|---|---|---|---|
| 20261017 | 0.4 | 0.623 / 1.14 (best there: 0.7, 0.607) | 0.3 | 0.466 / 1.00 (best there) |
| 20261018 | 0.4 | 0.578 / 1.01 (best there) | 0.3 | 0.447 / 1.11 (best there) |
| 20261019 | 0.4 | 0.602 / 1.07 (best there) | 0.3 | 0.472 / 1.01 (best there) |

- All three folds pick the same fraction, so the defaults are 0.4 on `csr` and 0.3 on `csr_level`.
- On `csr`, 0.4, 0.5 and 0.7 are within 1.5 % of each other in geometric mean, and the higher ones
  have a better worst cell (1.10, 1.01). 0.4 was kept because it is what the procedure chose.
- Why `csr` needs a higher fraction was not measured. A likely reason: a swept node costs about
  ten times as much there as on `csr_level` (estimated from one v1 cell), so sweeping a level that is
  only partly needed costs more.

## 3. Compared with v1

The hybrid's speedup over level buckets on the same graphs: geometric mean over the nine
graph/seed pairs, and the worst pair. Serial, 1M nodes. Each ratio comes from a single run, so the
two versions, measured on different days, can be compared.

| Edited edges | Where | `csr` v1 → v2 | `csr` worst v1 → v2 | `csr_level` v1 → v2 | `csr_level` worst v1 → v2 |
|---|---|---|---|---|---|
| 0.01 % | critical | 2.36 → 2.14 | 2.06 → 1.82 | 3.29 → 3.04 | 2.64 → 2.39 |
| 0.1 % | distributed | 0.87 → 1.03 | **0.41 → 0.99** | 1.09 → 1.07 | **0.78 → 0.89** |
| 0.1 % | localized | 1.03 → 1.11 | **0.49 → 0.94** | 1.25 → 1.24 | 0.93 → 0.99 |
| 0.1 % | critical | 2.51 → 2.32 | 1.65 → 1.82 | 3.45 → 3.21 | 2.68 → 2.80 |
| 1 % | distributed | 2.01 → 1.82 | 0.99 → 0.89 | 2.33 → 2.18 | 1.36 → 1.27 |
| 1 % | localized | 2.02 → 1.87 | 1.69 → 1.58 | 2.43 → 2.28 | 1.91 → 1.77 |
| 1 % | critical | 2.54 → 2.30 | 1.83 → 1.65 | 3.08 → 2.84 | 2.51 → 2.35 |

0.01 % distributed and localized stayed at 1.00 in both versions.

- **The losses at 0.1 % are mostly gone.** In v1, a sweep that started on a level just over the
  threshold ran almost to the end of the graph: one changed node feeding a later level was enough to
  keep it going. Now it stops once a level has few changed nodes.
- **Large and critical edits got 6–10 % slower.** On `csr_level` the fraction did not change, so
  this comes from the early stop. A quick check on one graph compared `--dense-exit 0` with 0.1
  (random, seed 20261017, 5 repetitions, not part of a suite, edits left out):

  | Cell | `--dense-exit 0` | `--dense-exit 0.1` |
  |---|---|---|
  | `csr_level`, 1 % critical | 60.4 ms, 1.98M nodes evaluated | 68.2 ms, 1.60M nodes |
  | `csr_level`, 1 % distributed | 59.0 ms, 1.16M nodes | 64.5 ms, 1.15M nodes |
  | `csr`, 1 % distributed | 210.8 ms, 1.00M nodes | 218.3 ms, 0.99M nodes |

  The early stop evaluates fewer nodes but takes longer. A probable cause, not measured: each stop
  walks the fanout of every node the sweep changed to fill the buckets, and the next dense level
  then starts a new sweep. The suites measured only `dense_exit` 0.1; it was not tuned.

## Data and how runs were accepted

| Suite | Commit | Files |
|---|---|---|
| `hybrid_incremental` | `6475d27` | `hybrid_incremental_*`, [report](hybrid_incremental_report.md) |
| `hybrid_fraction` | `d5f01f2` | `hybrid_fraction_*`, [report](hybrid_fraction_report.md) |

`d5f01f2` has the same engine as `6475d27`. Only the default `dense_fraction` on `csr` differs, and
`hybrid_fraction` sets the fraction for every run. Both suites passed the Release, ASan+UBSan and
TSan tests before measuring, and no point failed. They use the noise rule of
[i5-10500T-level-order/](../i5-10500T-level-order/README.md#data-and-how-runs-were-accepted):
serial `pull` on `csr`, within one graph, slowest repetition ≤ 1.4× the fastest.

- `hybrid_incremental` passed.
- `hybrid_fraction` failed on the full recompute of four layered 1M graphs:
  - seed 20261017 at fractions 0.5, 0.7 and 1.0 (1.59×, 1.58×, 1.40×)
  - seed 20261019 at 0.7 (1.48×)

  They were measured again. Seed 20261017 passed the first time. Seed 20261019 failed once more
  (1.64×) and passed the second time.
  - `hybrid_fraction_20261219-170740.csv` holds the new rows.
  - `replaced_points_20261219-170740.csv` holds the replaced ones.
  - The three `hybrid_fraction_retry_*.meta.json` files describe the repeats, including the one
    that failed.

The rule does not cover the parallel rows.
