# Usage

Building, running and reading results. The short version is in the [README](../README.md#quick-start);
what each phase times is in the [experiment protocol](experiment_protocol.md).

**Contents:** [A single run](#a-single-run) · [Experiments](#experiments--configs) · [Figures](#figures) ·
[Output](#output-91) · [Sanitizer builds](#sanitizer-builds-optional) · [oneTBB engines](#optional-onetbb-engines) ·
[Shell environment](#shell-environment)

All commands run from the repository root.

## A single run

```bash
./build/timing_graph_bench --topology layered --nodes 100000 --layers 100 --fanout 4 \
  --representation both --algorithm timing --threads 1,2,4 --seed 20261017 \
  --repetitions 10 --warmup 2 --output results/benchmark.csv
```

`./build/timing_graph_bench --help` lists every option. The defaults are the §5.2
baseline: 100,000 nodes, 100 layers, fanout target 4, seed 20261017, update ratios
0/1/5/10 %, threads 1/2/4, 10 measured repetitions after 2 warm-ups.

## Experiments → configs

| Plan | Config | Varies |
|---|---|---|
| Exp. A — representation (A1–A4) | `scaling.json` | 10K / 100K / 500K / 1M nodes × list/CSR × 3 seeds |
| Exp. B — topology | `baseline.json` | chain / layered / reconvergent / random at 100K, 3 seeds |
| Exp. C — incremental | `incremental.json` | ratio 0, 0.01, 0.1, 1, 5, 10 % × localized/distributed/critical × conservative/early-stop |
| Exp. D — threads | `parallel.json` | 1/2/4 threads × spin/blocking barrier, 100K and 1M (chain capped at 100K) |
| Exp. D — threads + oneTBB | `parallel_tbb.json` | as above, plus `tbb` and `tbb_dag` engines (needs a TBB build) |
| Exp. D — narrow levels | `narrow_levels.json` | one barrier per level vs merged narrow levels, on 50-node levels and the chain |
| Exp. E — BFS/DFS/Kahn | `baseline.json` | traversal cost + same propagation over Kahn vs DFS orders |
| Exp. F — node order (not in the plan) | `layout.json`, `layout_incremental.json`, `layout_ordered.json` | CSR vs CSR renumbered in level order, full and incremental; `level_buckets` vs `early_stop`; control with unshuffled input |
| Exp. G — parallel incremental (not in the plan) | `parallel_incremental.json` | `parallel_buckets` at 2/4/6 threads vs `level_buckets` and vs the parallel full recompute |
| Exp. H — hybrid incremental (not in the plan) | `hybrid_incremental.json`, `hybrid_fraction.json`, `hybrid_exit.json` | `hybrid_buckets` / `parallel_hybrid` (sweep dense levels) vs `level_buckets` / `parallel_buckets` and the full recompute; `--dense-fraction` 0.2–1, `--dense-exit` |

Run one, then summarize it (results land in `results/`):

```bash
python3 scripts/run_suite.py configs/baseline.json
python3 scripts/analyze_results.py results/baseline_*.csv --out results/baseline_report.md
```

## Figures

Regenerate the figures with `scripts/plot_results.py` (needs `pip install matplotlib`).
Each figure is drawn from its own suite: `scaling` for Fig. 1, `parallel` for Fig. 2 and
`incremental` for Fig. 3.

## Output (§9.1)

One CSV row per (representation, phase, algorithm, threads, update set, repetition).
Main columns: `run_id, git_commit, seed, update_seed, topology, node_count, edge_count,
representation, phase, algorithm, thread_count, update_ratio, update_dist, updated_edges,
affected_nodes, changed_nodes, runtime_us, peak_rss_bytes, correctness_pass, compiler,
build_type, cpu_model, notes`, plus `work`, `edges_per_s`, `struct_mem_bytes`,
`bitwise_equal`, `max_abs_err`, `checksum`, `graph_fp` (input content hash) and graph
shape columns (`sources, sinks, max_fanout, max_fanin, depth, level_width_*`).
`run_suite.py` adds a `.meta.json` (OS, kernel, CPU, cores, RAM, compiler, flags,
governor, load, config SHA-256, gate results, failed points with reasons) and a
`.graphs.jsonl` with fanout/fanin histograms.

## Sanitizer builds (optional)

`run_suite.py` also runs the ASan/UBSan and TSan test gates when these build directories exist:

```bash
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug -DTGL_SANITIZER=address && cmake --build build-asan -j
cmake -S . -B build-tsan -DCMAKE_BUILD_TYPE=RelWithDebInfo -DTGL_SANITIZER=thread && cmake --build build-tsan -j
```

## Optional: oneTBB engines

[oneTBB](https://github.com/uxlfoundation/oneTBB) comes with the repository as a git
submodule (`third_party/oneTBB`, pinned to v2022.3.0), so no system package is needed.
Clone with `--recursive`, or fetch it later (`scripts/check_env.sh` offers this too):

```bash
git clone --recursive https://github.com/sc0210/timing-graph-lab      # or, in an existing clone:
git submodule update --init --depth 1 third_party/oneTBB
```

| `-DTGL_TBB=` | oneTBB used |
|---|---|
| `AUTO` (default) | system package if installed (faster to build), else the submodule if checked out, else none |
| `ON` | like `AUTO`, but an error if neither is available |
| `BUNDLED` | always the submodule (built with the project, ≈ 40 s) |
| `OFF` | none |

Without TBB everything else builds and runs unchanged; the two TBB engines are simply absent.

```bash
cmake -S . -B build -DTGL_TBB=ON && cmake --build build -j
./build/timing_graph_bench --topology layered --nodes 1000000 --algorithm timing,parallel \
  --representation csr --barrier spin,block,tbb,tbb_dag --threads 1,2,4
python3 scripts/run_suite.py configs/parallel_tbb.json    # Experiment D with the TBB engines
```

| `--barrier` | CSV `algorithm` | Schedule |
|---|---|---|
| `spin`, `block` | `level_parallel_spin`, `level_parallel_block` | `LevelPool`: fixed `std::thread` workers, one barrier per level |
| `spin_merged`, `block_merged` | `level_parallel_spin_merged`, `level_parallel_block_merged` | as above, but consecutive levels of ≤ 256 nodes run on one thread with a single barrier after them |
| `tbb` | `level_parallel_tbb` | one `tbb::parallel_for` per level (work stealing, 256-node grain); levels ≤ 256 nodes run inline |
| `tbb_dag` | `dag_parallel_tbb` | no levels: a node runs when its last predecessor finishes (atomic counters + `parallel_for_each` feeder); needs a `dag_prepare` pass |

TSan builds use the submodule under `AUTO`: it is compiled with `-fsanitize=thread`, so the
TBB engines are race-checked as well. A prebuilt `libtbb` is not instrumented and makes
TSan report false races inside TBB, so without the submodule TSan builds leave TBB off.

## Shell environment

`env.sh` puts the benchmark binary and the scripts on `PATH` and defines helpers, so
everything can be run from any directory (bash or zsh):

```bash
source env.sh                     # uses ./build; or: TGL_BUILD_DIR=build-tsan source env.sh
tgl_check                         # toolchain check + install prompt (scripts/check_env.sh)
tgl_build                         # toolchain check, then configure + build (Release; sanitizer set for build-asan/build-tsan)
tgl_test                          # ctest in the current build dir (extra args go to ctest, e.g. -L unit)
timing_graph_bench --help         # the binary, now on PATH
tgl_suite smoke                   # = run_suite.py configs/smoke.json --build-dir $TGL_BUILD_DIR
analyze_results.py $TGL_RESULTS_DIR/smoke_*.csv
tgl_info                          # show paths and build type
tgl_unload                        # restore PATH and remove everything env.sh set
```

Exported variables: `TGL_ROOT`, `TGL_BUILD_DIR`, `TGL_BENCH`, `TGL_RESULTS_DIR`, plus
defaults for `ASAN_OPTIONS`, `UBSAN_OPTIONS`, `TSAN_OPTIONS` (halt on first report) and
`PYTHONDONTWRITEBYTECODE`. Values you already set are kept. Sourcing again is safe.
