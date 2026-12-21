# Hybrid incremental update: sweep dense levels whole (Experiment H)

Measured from 2026-12-19 to 2026-12-21 on an Intel Core i5-10500T (6 cores, desktop in use, governor
`powersave`). Same machine as [i5-10500T-level-order/](../i5-10500T-level-order/README.md). All
values are medians over repetitions. Every row in all three suites was verified and is bit-identical
to the reference engine.

`hybrid_buckets` works like `level_buckets` until a level's bucket holds at least `dense_fraction`
of that level. Then it evaluates the whole level and keeps sweeping level by level. The sweep stops
in one of two ways:

- No node changed by the sweep feeds a later level.
- Fewer than `dense_exit` (default 0.05) of a level's nodes changed. The nodes the sweep changed then
  put their fanout past that level into the buckets, and the update goes on in bucket mode.

`dense_fraction` defaults to 0.4 on `csr` and 0.3 on `csr_level` (section 4). `dense_exit` defaults
to 0.05 (section 3). Both were chosen leave-one-seed-out. `parallel_hybrid` does the same with each
level split over 2, 4 or 6 threads. Both change the same nodes as `level_buckets`; they may evaluate
more.

This is the third version (v3). Earlier versions are in git history:

- **v1** (commit `551e39f`): no early stop, `dense_fraction` 0.3 on both representations.
- **v2** (commit `1bc7586`): added the early stop (`dense_exit` 0.1, not tuned). It fixed the losses
  at 0.1 % edits but made 1 % and critical edits 6–10 % slower than v1.

v3 removes that slowdown (section 2) and tunes `dense_exit`. Section 5 compares the three versions.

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
| 0.01 % | distributed | 1.00–1.01 | 1.00–1.01 | 1.00–1.01 | 21–79 → 22–87 | 7.2–22 → 7.5–24 |
| 0.01 % | localized | 1.00–1.03 | 1.00–1.03 | 0.98–1.00 | 40–139 → 42–163 | 13–37 → 14–43 |
| 0.01 % | critical | 2.23–2.55 | 2.05–2.72 | 1.69–2.37 | 0.77–1.10 → 0.77–1.10 | 0.75–1.03 → 0.75–1.03 |
| 0.1 % | distributed | 1.00–1.06 | 0.99–1.45 | 0.99–1.07 | 1.40–3.08 → 1.42–3.19 | 1.02–2.47 → 1.07–2.75 |
| 0.1 % | localized | 1.00 | 1.00–2.19 | 1.00 | 3.71–8.31 → 3.85–8.94 | 2.71–4.33 → 3.00–5.11 |
| 0.1 % | critical | 2.01–2.94 | 2.01–2.95 | 1.87–2.44 | 0.69–0.87 → 0.70–0.88 | 0.67–0.85 → 0.69–0.88 |
| 1 % | distributed | 1.61–2.42 | **0.95**–2.57 | 1.48–2.03 | 0.64–0.76 → 0.68–0.82 | 0.53–0.59 → 0.67–0.75 |
| 1 % | localized | 1.94–2.28 | 1.76–2.40 | 1.41–1.96 | 0.94–1.03 → 1.02–1.14 | 0.75–0.80 → 0.96–1.10 |
| 1 % | critical | 1.78–2.97 | 1.78–3.00 | 1.74–2.24 | 0.62–0.63 → 0.66–0.67 | 0.53–0.54 → 0.65–0.68 |

`csr_level` (nodes renumbered in level order, `dense_fraction` 0.3):

| Edited edges | Where | Hybrid / buckets, serial | Single seeds | Hybrid / buckets, parallel | Serial vs full | Parallel vs full |
|---|---|---|---|---|---|---|
| 0.01 % | distributed | 1.00 | 1.00 | 1.00–1.01 | 7.5–29 → 7.9–34 | 2.0–5.5 → 2.1–6.4 |
| 0.01 % | localized | 1.00–1.01 | 0.99–1.03 | 1.00 | 17–49 → 18–61 | 4.2–9.3 → 4.6–11 |
| 0.01 % | critical | 2.83–3.65 | 2.55–3.77 | 4.27–5.66 | 0.74–1.35 → 0.75–1.36 | 0.62–0.83 → 0.63–0.85 |
| 0.1 % | distributed | 0.99–1.22 | 0.99–1.79 | 0.99–1.40 | 1.00–1.72 → 1.06–1.84 | 0.43–0.65 → 0.48–0.78 |
| 0.1 % | localized | 1.00 | 0.99–3.50 | 0.99–1.01 | 1.99–3.99 → 2.15–4.55 | 0.84–1.23 → 0.99–1.54 |
| 0.1 % | critical | 2.97–3.64 | 2.97–3.66 | 4.16–6.33 | 0.71–0.97 → 0.74–1.00 | 0.56–0.62 → 0.64–0.73 |
| 1 % | distributed | 2.02–2.50 | 1.29–2.69 | 2.00–3.17 | 0.45–0.61 → 0.61–0.78 | 0.24 → 0.45–0.58 |
| 1 % | localized | 2.09–2.72 | 1.88–2.82 | 2.23–2.77 | 0.75–0.88 → 1.03–1.16 | 0.34–0.40 → 0.69–0.99 |
| 1 % | critical | 2.66–3.24 | 2.49–3.27 | 2.79–3.76 | 0.53–0.66 → 0.75–0.83 | 0.26–0.31 → 0.62–0.66 |

- **Large or critical edits:** with one thread, the hybrid is 1.6–3.0× faster than level buckets
  on `csr` and 2.0–3.7× on `csr_level`. In parallel on `csr_level` it is up to 6.3× faster, because
  a whole level splits evenly between threads.
- **Tiny edits (0.01 %, not critical):** no level becomes dense, so the hybrid never sweeps. It
  takes the same time as level buckets (0.98–1.03×).
- **0.1 % edits:** no single seed is below 0.99×. In v1 the worst was 0.41×, in v2 0.89×.
- **One cell is still more than 5 % slower than level buckets** on a single seed: `csr`, random,
  seed 20261017, 1 % distributed. Buckets take 210.7 ms, the hybrid 220.9 ms (0.95×). The hybrid
  evaluates 1.00M nodes there and level buckets 605K. The parallel hybrid's worst cell is the same
  one (0.93×). In v2 the cell was 0.89×; section 4 found that a higher `dense_fraction` (0.7)
  matches level buckets there.
- **Against a full recompute** (edits left out), one thread wins in these places:
  - 1 % localized: on all three graphs (1.03–1.16× on `csr_level`, 1.02–1.14× on `csr`).
  - 0.01 % critical: on some graphs (up to 1.36× on `csr_level`, 1.10× on `csr`).

  Other 1 % and critical edits still lose (0.61–1.00×). The parallel full recompute is faster
  still. In parallel, the hybrid wins clearly only on edits that are not critical: 0.01 % on both
  representations, and 0.1 % on `csr`.
- **Applying the edits** is serial and costs the same in every mode. At 1 % on `csr_level` it is
  about half of the parallel hybrid's time.

## 2. Why v2 was slower on large edits

v2 measured 6–10 % slower than v1 on 1 % and critical edits. The early stop can make the hybrid
evaluate a different set of nodes, so the first step was to compare the versions at the same work.

**Setup.** `--dense-exit 0` turns the early stop off. With `--dense-fraction 0.3` as well, every
version evaluates exactly the same nodes as v1; the `work` column matched in every cell. Each binary
was built from its commit with the same flags (Release, `-O3 -DNDEBUG`). The cells were 1M nodes,
seed 20261017, three graphs, 0.1 % and 1 % edits, three distributions, one thread, 5 repetitions.
The binaries took turns graph by graph over two rounds. Times leave out applying the edits.

Each version's time divided by v1's, as the geometric mean over the six cells of one graph:

| Version | `csr` layered | `csr` random | `csr` reconvergent | `csr_level` layered | `csr_level` random | `csr_level` reconvergent |
|---|---|---|---|---|---|---|
| v2 | 1.10 | 1.10 | 1.10 | 1.01 | 1.03 | 1.01 |
| v2, no flag written (diagnostic) | 1.02 | 1.02 | 1.01 | 0.98 | 1.01 | 0.99 |
| v3 | 1.03 | 1.02 | 1.02 | 0.97 | 1.01 | 0.98 |

- **At the same work, v2 was about 10 % slower on `csr`.** In single cells it was 1.01–1.15×; an
  earlier run with three rounds reached 1.30×. On `csr_level` it was 1–3 % slower. So the smaller
  work of the early stop was not what changed: the sweep itself had become slower.
- **Removing one store fixed it.** For the early stop, v2 had added a store on every swept node,
  `sweep_changed_[v]`, which records whether the node changed. With that store removed, the sweep is
  as fast as v1 (row 2). That build gives wrong results; it was only a test.
- **Writing the flag in order was not enough.** The flag was then indexed by the node's position in
  the level order instead of its id, so its writes were sequential on `csr` too. On `csr` (random
  and layered only) that build was still 1.07–1.08× v1 at the same work.
- **The cause was in the compiled code.** In v1 the loop branches past the other stores when a node
  did not change. With one store on every node, GCC 13 compiled v2's loop without that branch and
  turned the conditional writes into selects. Every swept node then wrote `val[v]` (its arrival or
  required time) and `changed_[v]`, changed or not. On `csr` a level's node ids are scattered, so
  those are random writes. On `csr_level` they are sequential and cost little.
- **The fix (v3)** keeps the flag indexed by position and written for every node, and writes
  everything else only for a node that changed. The disassembly has the branch back. v3 is 1–3 %
  behind v1 on `csr` and 0.97–1.01× on `csr_level` (row 3).

A planted bug that reads the flag by node id instead of position was caught by the unit,
differential and stress tests.

## 3. Choosing `dense_exit`, leave one seed out

`configs/hybrid_exit.json`: 1M nodes, three graphs, three seeds (20261017–19), 0.1 % and 1 % edits,
three distributions, one thread, `dense_fraction` at its defaults, `dense_exit` 0, 0.05, 0.1, 0.2
and 0.3. That gives 18 cells per representation and seed.

The score of a value in a cell is the hybrid's time divided by level buckets, both with the edits
left out and both from the same run. Lower is better. For each seed:

1. Leave that seed out.
2. On the other two seeds, pick the value with the lowest geometric mean.
3. Report that value on the seed left out.

The script is [`scripts/choose_hybrid_setting.py`](../../scripts/choose_hybrid_setting.py), run with
`dense_exit` as its second argument.

All seeds (geometric mean / worst cell):

| `dense_exit` | `csr` | `csr_level` |
|---|---|---|
| 0 | 0.553 / 1.08 | 0.443 / 1.31 |
| 0.05 | **0.550** / 1.05 | **0.436** / 1.01 |
| 0.1 | 0.556 / 1.05 | 0.441 / 1.50 |
| 0.2 | 0.560 / 1.21 | 0.452 / 1.06 |
| 0.3 | 0.581 / 1.16 | 0.469 / 1.07 |

Leaving one seed out:

| Seed left out | `csr`: chosen | `csr`: on the seed left out | `csr_level`: chosen | `csr_level`: on the seed left out |
|---|---|---|---|---|
| 20261017 | 0.05 | 0.558 / 1.05 (best there) | 0.05 | 0.444 / 1.00 (best there) |
| 20261018 | 0.05 | 0.534 / 1.01 (best there: 0.1, 0.533) | 0.05 | 0.420 / 1.00 (best there) |
| 20261019 | 0.05 | 0.557 / 1.03 (best there) | 0.05 | 0.442 / 1.01 (best there) |

- All three folds pick 0.05 on both representations, so the default is 0.05 for both.
- The differences are small: on `csr`, 0, 0.05 and 0.1 are within 1.1 % in geometric mean. The worst
  cell separates them more: on `csr_level`, 0 (no early stop) has a cell at 1.31× and 0.1 one at
  1.50×, while 0.05 stays at 1.01×.
- With the sweep fixed, a threshold that stops only on nearly empty levels does best.

## 4. Choosing `dense_fraction`, leave one seed out

`configs/hybrid_fraction.json`: the same cells as section 3, with `dense_exit` 0.1 and
`dense_fraction` 0.2, 0.3, 0.4, 0.5, 0.7 and 1.0. The score and the procedure are the same.

This suite was measured at v2, before the fix of section 2. The fix made a swept node cheaper on
`csr`, so a lower fraction might now do better there. The fraction was not tuned again for v3.

These tables differ slightly from the ones published with v2. The script then keyed runs by the
number at the end of the run id, so repeated runs, numbered from 001 again, were mixed up with the
first ones. It now keys them by the whole run id. The chosen fractions did not change.

All seeds (geometric mean / worst cell):

| `dense_fraction` | `csr` | `csr_level` |
|---|---|---|
| 0.2 | 0.647 / 2.01 | 0.467 / 1.15 |
| 0.3 | 0.607 / 1.93 | **0.461** / 1.11 |
| 0.4 | **0.594** / 1.14 | 0.467 / 1.03 |
| 0.5 | 0.600 / 1.10 | 0.474 / 1.02 |
| 0.7 | 0.607 / 1.01 | 0.499 / 1.00 |
| 1.0 | 0.827 / 1.03 | 0.766 / 1.03 |

Leaving one seed out:

| Seed left out | `csr`: chosen | `csr`: on the seed left out | `csr_level`: chosen | `csr_level`: on the seed left out |
|---|---|---|---|---|
| 20261017 | 0.4 | 0.602 / 1.14 (best there: 0.5, 0.601) | 0.3 | 0.465 / 1.00 (best there) |
| 20261018 | 0.4 | 0.578 / 1.01 (best there) | 0.3 | 0.447 / 1.11 (best there) |
| 20261019 | 0.4 | 0.602 / 1.07 (best there) | 0.3 | 0.472 / 1.01 (best there) |

- All three folds pick the same fraction: 0.4 on `csr` and 0.3 on `csr_level`.
- On `csr`, 0.4, 0.5 and 0.7 are within 2.2 % of each other in geometric mean, and the higher ones
  have a better worst cell (1.10, 1.01). 0.4 was kept because it is what the procedure chose.
- Why `csr` needs a higher fraction was not measured. A likely reason: a swept node costs about
  ten times as much there as on `csr_level` (estimated from one v1 cell), so sweeping a level that is
  only partly needed costs more.

## 5. Compared with v1 and v2

The hybrid's speedup over level buckets on the same graphs: geometric mean over the nine
graph/seed pairs, and the worst pair. Serial, 1M nodes, edits included. Each ratio comes from a
single run, so versions measured on different days can be compared.

| Edited edges | Where | `csr` v1 → v2 → v3 | `csr` worst | `csr_level` v1 → v2 → v3 | `csr_level` worst |
|---|---|---|---|---|---|
| 0.01 % | critical | 2.36 → 2.14 → 2.37 | 2.06 → 1.82 → 2.05 | 3.29 → 3.04 → 3.21 | 2.64 → 2.39 → 2.55 |
| 0.1 % | distributed | 0.87 → 1.03 → 1.05 | **0.41** → 0.99 → 0.99 | 1.09 → 1.07 → 1.12 | **0.78** → 0.89 → 0.99 |
| 0.1 % | localized | 1.03 → 1.11 → 1.14 | **0.49** → 0.94 → 1.00 | 1.25 → 1.24 → 1.28 | 0.93 → 0.99 → 0.99 |
| 0.1 % | critical | 2.51 → 2.32 → 2.57 | 1.65 → 1.82 → 2.01 | 3.45 → 3.21 → 3.39 | 2.68 → 2.80 → 2.97 |
| 1 % | distributed | 2.01 → 1.82 → 2.00 | 0.99 → 0.89 → 0.95 | 2.33 → 2.18 → 2.26 | 1.36 → 1.27 → 1.29 |
| 1 % | localized | 2.02 → 1.87 → 2.05 | 1.69 → 1.58 → 1.76 | 2.43 → 2.28 → 2.37 | 1.91 → 1.77 → 1.88 |
| 1 % | critical | 2.54 → 2.30 → 2.51 | 1.83 → 1.65 → 1.78 | 3.08 → 2.84 → 3.01 | 2.51 → 2.35 → 2.49 |

0.01 % distributed and localized stayed at 1.00 in all three versions.

- **On `csr`, v3 is back at v1 on large and critical edits** (−1 % to +3 % in geometric mean) and
  keeps v2's gains at 0.1 %.
- **On `csr_level`, v3 is 2–3 % behind v1 on large and critical edits.** At the same work its sweep
  is as fast as v1's (section 2), so the gap comes from the early stop itself, or from differences
  between days. It was not split further.
- At 0.1 %, v3's worst pair is 0.99–1.00× on both representations.

## Data and how runs were accepted

| Suite | Commit | Files |
|---|---|---|
| `hybrid_incremental` | `f33479e` | `hybrid_incremental_*`, [report](hybrid_incremental_report.md) |
| `hybrid_exit` | `6d3c37a`, repeats at `7119165` | `hybrid_exit_*`, [report](hybrid_exit_report.md) |
| `hybrid_fraction` | `d5f01f2` (v2) | `hybrid_fraction_*`, [report](hybrid_fraction_report.md) |

`6d3c37a` and `7119165` have the same engine as `f33479e`; only the default `dense_exit` differs, and
`hybrid_exit` sets it for every run. `d5f01f2` is the v2 engine (section 4). All suites passed the
Release, ASan+UBSan and TSan tests before measuring, and no point failed. They use the noise rule
of [i5-10500T-level-order/](../i5-10500T-level-order/README.md#data-and-how-runs-were-accepted):
serial `pull` on `csr`, within one graph, slowest repetition ≤ 1.4× the fastest. A point that fails
is measured again, up to three times. The suite's CSV holds the new rows, `replaced_points_*.csv`
the replaced ones, and each repeat has its own `*_retry_*.meta.json`, including the ones that failed.

- **`hybrid_incremental`:** one point failed, the layered 1M graph with seed 20261019 (1.62×). It
  passed the first repeat.
- **`hybrid_exit`:** 14 of 45 points failed. The run went through the night with the desktop in use.
  They were layered and reconvergent on all three seeds and random on seed 20261017, at various
  `dense_exit` values. 13 passed the first repeat. Reconvergent seed 20261017 at 0.3 failed twice
  more (1.61×, 1.49×) and passed the third repeat.
- **`hybrid_fraction`:** four layered 1M points failed (seed 20261017 at 0.5, 0.7 and 1.0; seed
  20261019 at 0.7). Seed 20261017 passed the first repeat; seed 20261019 failed once more (1.64×) and
  passed the second.

The rule does not cover the parallel rows. The rule is checked by hand, not by a script in this
repository. Its first check had the same run-id bug as the script in section 4. Checked again by the
whole run id, the fraction data still passes.
