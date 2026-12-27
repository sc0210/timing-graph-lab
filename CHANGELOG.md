# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/). Changes to generator output or CSV columns
are listed under **Changed**, because they break comparability with earlier results.

## [Unreleased]

### Added
- Stress testbench (`tests/stress`): degenerate graphs (200K-fanout/fanin stars, a 1M-level
  chain, duplicate arcs, delays from 1e-3 to 1e6, zero delays, dense DAGs, per-node
  constraints, incremental edit storms), each run through every engine via the shared
  `tests/engine_check.hpp`.
- Incremental operation traces: `include/sta/trace.hpp` format and replayer, the
  `timing_graph_trace` CLI, committed traces in `tests/traces/` with hand-computed
  expectations, and `tests/trace` (committed, random and malformed traces).
- Fuzzing (`fuzz/`): libFuzzer targets for the edge-list reader and a differential
  engine/incremental fuzzer (`-DTGL_FUZZ=ON`, Clang); minimized corpora; standalone
  `fuzz_*_replay` tests on every compiler; a 60 s-per-target fuzz job in CI.
- `parse_edge_list()`: in-memory edge-list parser used by `read_edge_list`, and
  `parse_double()`, a portable replacement for floating-point `std::from_chars`, which
  libc++ (Apple Clang, LLVM < 20) does not provide.
- ISCAS `.bench` netlist import (`include/graph/bench_netlist.hpp`): one node per signal,
  primary inputs and flip-flop outputs as launch points, capture nodes for primary outputs
  and flip-flop inputs, unit / per-gate-type / per-fanout delay models; ISCAS-85 c17 and a
  small sequential example in `benchmarks/iscas/` with hand-computed golden timing
  (`tests/netlist`).
- `timing_graph_sta`: full STA on a `.bench` netlist or an edge-list file, with a per-node
  AT / RT / slack CSV and edge-list / name export.
- OpenSTA equivalence harness (`scripts/opensta/`, `docs/opensta.md`): writes a
  reduced-semantics Liberty / Verilog / SDF / SDC netlist, runs OpenSTA as an external tool,
  and checks every node in two stages (engine vs. an independent double model; OpenSTA vs. the
  same model in OpenSTA's float32 arithmetic), with a perturbation self-check. Matches on c17,
  a sequential circuit and generated graphs up to 20K nodes. New CI workflow
  `.github/workflows/opensta.yml` (pinned OpenSTA and CUDD, cached build).
- `fuzz_bench_parser` libFuzzer target with a `.bench` dictionary and corpus.
- Optional oneTBB engines (`include/sta/tbb_parallel.hpp`), built when CMake finds TBB
  (`-DTGL_TBB=AUTO|ON|BUNDLED|OFF`, default `AUTO`):
  `--barrier tbb` (`level_parallel_tbb`, one `parallel_for` per level) and
  `--barrier tbb_dag` (`dag_parallel_tbb`, dependency-driven, no levels, with a new
  `dag_prepare` phase). Both are bit-identical to the serial engine and covered by the
  unit, differential and bench-smoke tests.
- `configs/parallel_tbb.json`; `analyze_results.py` and `plot_results.py` include the
  new engines; `.meta.json` records `tbb_engines`.
- CI installs oneTBB for the compiler, ASan and smoke jobs and keeps one job without it.
- `scripts/check_env.sh`: checks CMake, make/Ninja, a C++20 compiler (compiles and runs a
  `<barrier>`/`<span>` probe), Python, and optional oneTBB, matplotlib, git, clang-format;
  prints what is installed and missing with the install commands for Homebrew / apt / dnf /
  pacman, and offers to run them (`--check`, `--yes`, `--quiet`). `env.sh` gains `tgl_check`,
  and `tgl_build` runs the check first. All CI jobs run it.
- oneTBB v2022.3.0 as a git submodule (`third_party/oneTBB`): the repository builds the TBB
  engines without any system package. `TGL_TBB` gains `BUNDLED`; `AUTO` prefers a system
  TBB, then the submodule. TSan builds use the submodule compiled with `-fsanitize=thread`,
  so the TBB engines are now race-checked in CI. `check_env.sh` reports the submodule and
  offers `git submodule update --init` for a missing TBB; `.meta.json` records `tbb_source`.
- `--representation csr_level` (`include/graph/relabel.hpp`): CSR with nodes renumbered in
  level order, so propagation walks memory almost sequentially. Its preparation cost is the
  new `relabel` phase. Edge ids do not change.
- `--inc-mode parallel_buckets` (`IncMode::ParallelBuckets`, `LevelPool::run_all`): level buckets split
  between threads, with a parallel full recompute as baseline, `configs/parallel_incremental.json`
  and an "Experiment G" table in `analyze_results.py`.
- `--inc-mode hybrid_buckets,parallel_hybrid` (`IncMode::HybridBuckets`, `IncMode::ParallelHybrid`):
  level buckets that evaluate a whole level once its bucket holds `--dense-fraction` of it
  (`auto`: 0.4 on `csr`, 0.3 on `csr_level`) and then sweep, without queuing, up to the farthest
  level the changed nodes feed. A sweep stops early after a level where fewer than `--dense-exit`
  (0.05) of the nodes changed, and the nodes it changed queue their dependents past that level.
  Same values and changed nodes as `level_buckets`. `configs/hybrid_incremental.json`,
  `configs/hybrid_fraction.json`, `configs/hybrid_exit.json`, "Experiment H" sections in
  `analyze_results.py`, `scripts/choose_hybrid_setting.py` (leave-one-seed-out choice of either
  setting), and traces accept `update hybrid_buckets`.
- Incremental rows record the time spent applying the edits as `apply_us` in `notes`; it stays
  part of `runtime_us`.
- `--inc-mode level_buckets` (`IncMode::LevelBuckets`): early-stop incremental update with one
  bucket per level instead of a priority queue. Evaluates the same nodes as `early_stop`.
  Traces accept `update level_buckets`.
- `--barrier spin_merged,block_merged`: `LevelPool` runs consecutive narrow levels on one
  thread without a barrier between them. `spin` and `block` are unchanged.
- `configs/layout.json`, `configs/layout_incremental.json`, `configs/layout_ordered.json`,
  `configs/narrow_levels.json`, and an
  "Experiment F" section in `analyze_results.py` when `csr_level` rows are present.
- Results from an Intel Core i5-10500T in `results/i5-10500T/`, with
  `configs/parallel_6core.json` (1/2/4/6 threads) and `configs/parallel_smt.json`
  (6 vs 12 threads).
- `docs/netlist_to_sta.zh-TW.md`: illustrated guide in Traditional Chinese, from a `.bench`
  netlist to the timing graph, arrival, required and slack, with animated propagation,
  and a self-contained interactive page next to it (`.html`). `scripts/draw_sta_guide.py`
  computes the example, draws the figures and builds the page.
- `docs/learning_notes.zh-TW.md`: mechanisms to study in OpenSTA and Tatum, with status and an
  experiment log, and common SDC commands explained on the example circuit.
- Setup and hold as waveforms: two figures in the learning notes and an animated section with
  live formulas in the interactive page.
- The README is now one page. Its reference sections moved to `docs/usage.md` (runs, configs, CSV
  columns, sanitizers, oneTBB, shell environment) and `docs/design.md` (code layout, design decisions).

### Changed
- `timing_graph_bench` turns glibc malloc's fast bins off by default (`mallopt(M_MXFAST, 0)`);
  `--malloc-fastbins` restores the old behavior, and `.meta.json` records `malloc_fastbins` and
  `libc`. This changes timings of the adjacency list, so results are not comparable with earlier
  ones: see the next entry.

### Fixed
- Adjacency-list timings included a deferred cleanup by glibc malloc. Destroying one
  repetition's `AdjacencyList` left millions of small blocks in malloc's fast bins, which were
  merged at the next large allocation: the first `reserve` inside Kahn's sort. On 1M-node layered
  and reconvergent graphs this added about 200 ms to `topo_indegree` / `kahn`, and the published
  list-vs-CSR Kahn ratio (2.1–2.4×) was mostly this artifact. CSR timings are unaffected.
- `LevelPool::run` on an empty graph (no levels) returned before its worker threads had read
  the job, so they could read the caller's destroyed `Levels` (use-after-return; crash with a
  reused pool). Found by the new engine fuzzer. The pool also stores the per-pass callback by
  value instead of pointing at the caller's temporary.
- `read_edge_list` allocated the edge count declared in the header before reading any edge,
  so a tiny forged file could request gigabytes. Counts are now bounded by the input size,
  node counts by a limit (2^28 by default), and trailing content is rejected.
- Regression goldens failed on Apple Silicon: Clang contracts `a*b+c` into FMA by default
  on arm64, which changes rounding in the generators. All builds now use
  `-ffp-contract=off`; x86-64 results are unchanged (no FMA without `-march`).
- macOS: `peak_rss_bytes` multiplied `ru_maxrss` by 1024, but macOS reports bytes (1024× too
  large); CPU model, total memory and load average are now recorded on macOS too
  (`sysctl`, `os.getloadavg`) instead of `unknown`. `env.sh` no longer sets
  `detect_leaks=1` on macOS, where Apple's ASan does not support LeakSanitizer.
- `tests/unit` did not compile on macOS: POSIX `close(fd)` resolved to `tgl::close`
  because `<unistd.h>` was not included.
- `plot_results.py` drew the ideal-speedup line of figure 2 from its two end points only. On
  a linear-x, log-y plot that put it too low in between (1.6× instead of 2× at 2 of 4
  threads). Measured values were not affected; the committed figure is redrawn.

## [1.0.0] - 2026-10-17

First version that meets the plan's Definition of Done (§11):

- [x] Four graph topologies can be generated (chain, layered, reconvergent, random).
- [x] List and CSR both compute Arrival, Required and Slack.
- [x] All required correctness tests pass (T01–T14, property, differential, regression).
- [x] Incremental STA matches Full Recompute (both modes, every measured row).
- [x] The parallel version passes correctness and ThreadSanitizer data-race tests.
- [x] Every measurement is traceable to seed, parameters and Git commit.
- [x] CSV output plus three automatically generated analysis figures (§12.1).
- [x] The report separates measured results, hypotheses, interpretation and limitations (§12.2).

### Added
- `docs/report.md`: pilot experiment report, one §12.2-template section per experiment.
- `scripts/plot_results.py`: the three §12.1 figures (runtime vs size, parallel speedup,
  incremental speedup) with `--only` to draw each from its own suite; figures in
  `results/figures/`. CI draws figures 2 and 3 from the smoke suite.
- `env.sh`: sourceable shell environment (PATH, `TGL_*` variables, `tgl_*` helpers).
- Community files: license, contributing guide, code of conduct, security policy,
  issue and PR templates, CI workflow, `.clang-format`, `.editorconfig`, citation metadata.
- Scaling suite results (Experiment A, 10K–1M nodes).

### Changed
- Source formatted with `.clang-format`. No functional change; regression goldens are unchanged.

## [0.1.0] - 2026-10-17

### Added
- Canonical edge list, Adjacency List and SoA CSR representations.
- Deterministic chain / layered / reconvergent / random DAG generators.
- Kahn and DFS topological sorts, BFS, levelization.
- STA engine: pull and push arrival, required, slack; level-parallel propagation with spin
  and blocking barriers; incremental STA in conservative and early-stop modes.
- Independent oracles (path enumeration, relaxation, O(V+E) reference engine) and the
  §7.4 tolerance comparison.
- Unit (T01–T14), property, differential and regression suites; ASan/UBSan and TSan builds.
- `timing_graph_bench` CLI, suite runner with quality gates, analysis and plotting scripts.
- Pilot results for the baseline, incremental, parallel and scaling suites.

[Unreleased]: https://github.com/sc0210/timing-graph-lab/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/sc0210/timing-graph-lab/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/sc0210/timing-graph-lab/releases/tag/v0.1.0
