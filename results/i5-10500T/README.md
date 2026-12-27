# Results: Intel Core i5-10500T

Run on 2026-12-13 at commit `90308c3`. Every suite passed Gates A–C before measuring, and
every row matches the reference engine bit for bit (32,178 rows, 0 failed points).

| Suite | Config | Report |
|---|---|---|
| baseline (Exp. B, E) | `configs/baseline.json` | [baseline_report.md](baseline_report.md) |
| incremental (Exp. C) | `configs/incremental.json` | [incremental_report.md](incremental_report.md) |
| scaling (Exp. A) | `configs/scaling.json` | [scaling_report.md](scaling_report.md) |
| parallel_6core (Exp. D, 1/2/4/6 threads) | `configs/parallel_6core.json` | [parallel_6core_report.md](parallel_6core_report.md) |
| parallel_smt (Exp. D, 1/6/12 threads) | `configs/parallel_smt.json` | [parallel_smt_report.md](parallel_smt_report.md) |

Figures: `figures/` (fig. 1 scaling, fig. 2 parallel_6core, fig. 3 incremental).

## Environment and caveats

- Recorded with glibc malloc's fast bins on. The list-vs-CSR `topo_indegree` / `kahn` ratios in
  `scaling_report.md` and `baseline_report.md` include a deferred malloc cleanup (about 200 ms at
  1M nodes); see [`../i5-10500T-fastbins-off/`](../i5-10500T-fastbins-off/README.md) for the rerun.

- 6 cores / 12 threads, 12 MB L3, 31 GB RAM, Ubuntu 24.04, GCC 13.3.0, Release, bundled oneTBB.
- Turbo off (2.3 GHz maximum), governor `powersave`, threads not pinned.
- Desktop in use, not an idle machine: the CPU was about 10–18 % busy overall, suites included.
- Run under `setarch -R` (ASLR off), which TSan needs on this kernel; this also applies to the benchmarks.
- `parallel_smt` is a second run. The first was discarded because other load slowed runs 10–15,
  up to 1.9x even on one thread.
- Compare 6 and 12 threads within `parallel_smt`, not across suites: oneTBB at 6 threads is 7–25 %
  slower there than in `parallel_6core`. The cause is not known.
