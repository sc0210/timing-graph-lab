# Timing Graph Lab — Mini STA Benchmark Lab

[![CI](https://github.com/sc0210/timing-graph-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/sc0210/timing-graph-lab/actions/workflows/ci.yml)
[![macOS](https://github.com/sc0210/timing-graph-lab/actions/workflows/macos.yml/badge.svg)](https://github.com/sc0210/timing-graph-lab/actions/workflows/macos.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![C++20](https://img.shields.io/badge/C%2B%2B-20-informational)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS-lightgrey)

A reproducible lab for studying how graph layout, traversal order, incremental updates and
threads affect the speed of static timing analysis (STA). Every measured result is checked
against an independent reference engine.

The model is a DAG with fixed edge delays. Liberty, SDC, clocks, setup/hold and parasitics
are out of scope.

## Quick start

Needs CMake ≥ 3.20, a C++20 compiler and Python ≥ 3.8.

```bash
scripts/check_env.sh                                # lists missing tools and offers to install them
cmake -S . -B build && cmake --build build -j
ctest --test-dir build
python3 scripts/run_suite.py configs/smoke.json     # ~1 min benchmark; results land in results/
```

Run STA on a netlist:

```bash
./build/timing_graph_sta benchmarks/iscas/seq_example.bench --period 5 --out result.csv
```

Single runs, experiment configs, CSV columns, sanitizers and oneTBB: [docs/usage.md](docs/usage.md).

## Pilot findings

From one run on a shared 4-vCPU cloud VM, so treat them as a pilot. Details and limitations
are in the [report](docs/report.md), raw data in [`results/`](results/README.md).

| Question | Answer |
|---|---|
| CSR or Adjacency List? | CSR uses 1.7–1.9× less memory and propagates 1.06–1.24× faster at 1M nodes |
| Incremental or full recompute? | Incremental wins 36–78× for 0.01 % non-critical edits, breaks even around 0.1 % and loses from 1 % upward; critical edits lose even at 0.01 % |
| Do threads help? | Up to 2.6× at 4 threads on 1M nodes; graphs with very narrow levels get slower |
| Are the results correct? | 0 of 20,132 measured rows failed verification |

<p align="center">
  <img src="results/figures/fig3_incremental_speedup.png" alt="Incremental update vs full recompute" width="49%">
  <img src="results/figures/fig2_parallel_speedup.png" alt="Level-parallel speedup by topology" width="49%">
</p>

## Documentation

| To learn about | Read |
|---|---|
| STA itself, from netlist to slack, with animations | [Illustrated guide](docs/netlist_to_sta.zh-TW.md) (Traditional Chinese); the interactive version, `docs/netlist_to_sta.zh-TW.html`, opens in any browser once downloaded |
| Setup/hold, SDC, and what to study in OpenSTA and Tatum | [Learning notes](docs/learning_notes.zh-TW.md) (Traditional Chinese) |
| Running experiments and reading the output | [Usage](docs/usage.md) |
| Where things are in the code, and why | [Code layout and design decisions](docs/design.md) |
| What exactly is timed | [Experiment protocol](docs/experiment_protocol.md) |
| How correctness is checked | [Validation report](docs/validation_report.md), [comparison with OpenSTA](docs/opensta.md) |

## Contributing, citation, license

Contributions are welcome; start with [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Report security issues as
described in [SECURITY.md](SECURITY.md). To cite this lab, use [CITATION.cff](CITATION.cff).
Changes are in the [changelog](CHANGELOG.md). Licensed under [MIT](LICENSE).
