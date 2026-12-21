# Code layout and design decisions

Section numbers (§) refer to the experiment plan *EDA Timing Graph 實驗環境建置與驗證計劃書 v1.0* (2026-10-17).

## Layout (§2.3)

| Path | Contents |
|---|---|
| `include/graph/edge_list.hpp` | Canonical `EdgeList` / `GraphInput` (§4.1), validation, fingerprint, save/load |
| `include/graph/adjacency_list.hpp` | Adjacency List with in + out vectors (§4.2) |
| `include/graph/csr_graph.hpp` | SoA CSR: `out_offsets/out_dst/out_delay`, `in_offsets/in_src/in_delay` (§4.3) |
| `include/graph/relabel.hpp` | Renumbers nodes in level order for memory locality (`--representation csr_level`) |
| `include/graph/generators.hpp` | Deterministic chain / layered / reconvergent / random DAGs (§5) |
| `include/graph/graph_stats.hpp` | Sources, sinks, fanout/fanin histograms (§5.3 item 7) |
| `include/graph/traversal.hpp` | Kahn (with indegree-init timing), DFS topo sort, BFS, levelization (§6.1) |
| `include/sta/arrival.hpp`, `required.hpp` | Pull / push arrival, required, slack, level-parallel versions (§6.2, §6.3, §6.6) |
| `include/sta/level_pool.hpp` | Fixed worker pool, one barrier per level; spin or blocking barrier, optional merging of narrow levels (§6.6) |
| `third_party/oneTBB` | oneTBB v2022.3.0 as a git submodule (optional; see [oneTBB engines](usage.md#optional-onetbb-engines)) |
| `include/sta/tbb_parallel.hpp` | Optional oneTBB engines: level-parallel `parallel_for` and dependency-driven DAG scheduling |
| `include/sta/incremental.hpp` | Incremental STA: conservative, early-stop, and early-stop with level buckets, serial or split between threads, optionally sweeping dense levels whole (§6.4, §6.5) |
| `include/sta/oracle.hpp` | Path-enumeration and relaxation oracles, independent O(V+E) reference engine (§7.3) |
| `include/sta/compare.hpp` | Tolerance comparison ε_abs + ε_rel·max(\|x\|,\|y\|), NaN/∞ checks (§7.4) |
| `src/benchmark/timing_graph_bench.cpp` | Experiment driver / CLI (§10.1), CSV writer (§9.1) |
| `tests/{unit,property,differential,regression}` | L1–L4 test levels (§7.1); T01–T14 in `tests/unit` (§7.2) |
| `tests/stress`, `tests/engine_check.hpp` | Degenerate and extreme graphs, each checked through every engine variant against the reference |
| `tests/trace`, `tests/traces/`, `include/sta/trace.hpp` | Incremental operation traces and their replayer (`timing_graph_trace` CLI) |
| `fuzz/` | libFuzzer targets (edge-list reader, differential engine fuzzer) and committed corpora |
| `include/graph/bench_netlist.hpp`, `benchmarks/iscas/` | ISCAS `.bench` netlist import (c17 and a sequential example included) |
| `src/tools/timing_graph_sta.cpp` | `timing_graph_sta`: STA on a netlist or edge list, per-node AT/RT/slack CSV |
| `scripts/opensta/`, `docs/opensta.md` | OpenSTA equivalence harness (OpenSTA as an external reference) |
| `scripts/check_env.sh` | Toolchain check: required/optional tools, install commands, install prompt (`--check`, `--yes`, `--quiet`) |
| `scripts/run_suite.py` | SOP runner: gates → matrix of runs → CSV + `.meta.json` + `.graphs.jsonl` (§10) |
| `scripts/analyze_results.py` | Gate D filter, per-experiment tables (stdlib only) |
| `scripts/plot_results.py` | The three §12.1 figures: runtime vs size, parallel speedup, incremental speedup (needs matplotlib) |
| `env.sh` | Sourceable shell environment: PATH, variables, `tgl_*` helpers |
| `.github/` | CI workflows (GCC/Clang, ASan/UBSan, TSan, clang-format, smoke suite); issue and PR templates |
| `configs/*.json` | `smoke`, `baseline` (Exp. B/E), `scaling` (Exp. A), `parallel` (Exp. D), `parallel_tbb` (Exp. D + oneTBB), `incremental` (Exp. C), `narrow_levels` (Exp. D), `layout`, `layout_incremental` and `layout_ordered` (Exp. F), `parallel_incremental` (Exp. G), `hybrid_incremental`, `hybrid_fraction` and `hybrid_exit` (Exp. H) |
| `docs/netlist_to_sta.zh-TW.md` | Illustrated, animated guide (Traditional Chinese): from netlist to timing graph to slack; figures by `scripts/draw_sta_guide.py` |
| `docs/learning_notes.zh-TW.md` | Learning notes (Traditional Chinese): mechanisms worth studying in OpenSTA and Tatum, their status here, experiment log |
| `docs/usage.md` | Building, running, configs, CSV columns, oneTBB, shell environment |
| `docs/experiment_protocol.md` | What exactly each phase times, statistics, environment recording |
| `docs/validation_report.md` | Test levels, gate results, bugs found, verification evidence |
| `docs/report.md` | Pilot experiment report in the §12.2 template, one section per experiment |

## Design decisions and deviations from the plan

- **Arc layout.** The Adjacency List stores `{neighbor, delay}` (16 bytes, same size as
  the plan's `Edge`), since the owning node is implicit. The CSR follows §4.3 exactly
  (SoA, `uint64_t` offsets). The CSR's edge-id → position maps, which exist only for
  in-place delay updates, are excluded from `struct_mem_bytes` and reported in `notes`.
- **Reverse index.** Both representations always build in- and out-arcs, so the
  `build` time includes the reverse index for both (§4.4).
- **Arrival direction.** The engine's default is *pull* (max over fanin); the plan's
  *push* pseudo-code (§6.2) is implemented and measured as `algorithm=push`.
- **Fanout target.** `--fanout F` is the mean fanin drawn per non-source node (layered,
  reconvergent) or |E| = F·|V| (random). The generated edge count is always recorded;
  for layered graphs it is about F·(|V| − first layer).
- **Delays** are real-valued (uniform in [1, 100)) by default, generated from the seed
  with a self-contained RNG; `--delay-dist int` gives integer delays.
- **Exactness.** All engines (pull, push, level-parallel, incremental) produce
  bit-identical results, because max/min never round and every candidate is the same
  sum. Correctness is still judged with the §7.4 tolerance; bitwise equality is
  reported separately in `bitwise_equal` and is not required.
- **Barriers.** `std::barrier` sleeps in the kernel and costs ~40 µs per level at 4
  threads on the development machine, so a spin barrier is also provided. Both are
  measured (`level_parallel_spin`, `level_parallel_block`).
- **Hardware counters.** `run_suite.py --perf` wraps runs with `perf stat` when it is
  installed. It was not available in the development container, so no cache-locality
  claims are made from these results (§9.3).
