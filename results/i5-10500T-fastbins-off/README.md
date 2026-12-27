# Results: Intel Core i5-10500T, glibc fast bins off

Scaling suite (Experiment A) rerun on 2026-12-27 at commit `eba2a6a`, after the benchmark
started turning glibc malloc's fast bins off (`malloc_fastbins: false` in the `.meta.json`).
It replaces the list-vs-CSR traversal numbers of [`../i5-10500T/scaling_report.md`](../i5-10500T/scaling_report.md),
which were recorded with fast bins on. All 7,992 rows match the reference engine bit for bit;
0 failed points.

| Suite | Config | Report |
|---|---|---|
| scaling (Exp. A) | `configs/scaling.json` | [scaling_report.md](scaling_report.md) |

## What changed, 1M nodes (list ÷ CSR, median of 3 seeds)

| Phase | Layered, before → after | Reconvergent, before → after | Random, before → after |
|---|---|---|---|
| `topo_indegree` / `kahn` | 176× → 2.2× | 171× → 2.4× | 2.3× → 2.4× |
| `topo_sort` / `kahn` | 2.10× → 1.28× | 2.15× → 1.30× | 1.28× → 1.15× |
| `topo_sort` / `dfs` | 1.23× → 1.25× | 1.27× → 1.23× | 1.28× → 1.14× |
| `arrival` / `pull` | 1.06× → 1.05× | 1.05× → 1.06× | 1.05× → 1.11× |

"Before" is [`../i5-10500T/scaling_report.md`](../i5-10500T/scaling_report.md) (2026-12-13).
The Kahn gap shrank where the artifact was (layered, reconvergent); DFS, BFS and propagation,
which do not make the first large allocation after a teardown, barely changed.

At 100K nodes the list is still 1.7–2.6× slower for Kahn: there the CSR (10.6 MiB) fits in
the 12 MB L3 and the list (18.3 MiB) does not. This is a possible explanation, not measured
with counters.

## Cost of the fix

With fast bins off, freed blocks are merged inside `free()`, so the list build pays for the
blocks it frees while growing its vectors: `build` / `push_back` at 1M nodes took 8–15 % longer
(1.47–1.52 s → 1.62–1.72 s). CSR builds use a few large arrays and are not affected beyond noise.

## Environment and caveats

- Same machine as [`../i5-10500T/`](../i5-10500T/README.md): 6 cores / 12 threads, 12 MB L3, 31 GB RAM,
  Ubuntu 24.04, glibc 2.39, GCC 13.3.0, Release, turbo off, governor `powersave`, threads not pinned.
- Differences from that run: ASLR on (no `setarch -R`), no oneTBB (the scaling suite does not use it),
  and only gate A+B ran (no sanitizer builds in this checkout).
- The desktop was in use: load average 8.6 at the start and 5.0 at the end. Random-graph timings at
  1M nodes are 20–40 % higher in absolute terms than on 2026-12-13 for both representations, so compare
  ratios within one run, not absolute times across runs.
