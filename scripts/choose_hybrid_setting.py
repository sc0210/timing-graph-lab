#!/usr/bin/env python3
"""Leave-one-seed-out choice of dense_fraction per representation.

usage: scripts/choose_dense_fraction.py results/<dir>/hybrid_fraction_*.csv

Cell = (topology, dist, ratio, seed). Score of a fraction in a cell = hybrid / level_buckets,
both median over repetitions with the edit application subtracted, level_buckets taken from the
same run (same point). For each held-out seed: pick the fraction with the lowest geometric mean
over the other seeds' cells, then report it on the held-out seed.
"""
import csv, math, statistics as st, sys
from collections import defaultdict

t = defaultdict(list)  # (run, repr, topo, dist, ratio, seed, alg) -> net times
frac_of_run = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r["phase"] != "incremental" or r["correctness_pass"] != "true":
        continue
    f = dict(kv.split("=", 1) for kv in r["notes"].split(";") if "=" in kv)
    run = r["run_id"].rsplit("-", 1)[1]
    if r["algorithm"] == "hybrid_buckets":
        frac_of_run[run] = float(f["dense_fraction"])
    t[(run, r["representation"], r["topology"], r["update_dist"], r["update_ratio"], r["seed"], r["algorithm"])].append(
        float(r["runtime_us"]) - float(f["apply_us"]))

score = defaultdict(dict)  # repr -> {(cell, fraction): ratio}
for k, v in t.items():
    run, rep, topo, dist, ratio, seed, alg = k
    if alg != "hybrid_buckets":
        continue
    lb = t[(run, rep, topo, dist, ratio, seed, "level_buckets")]
    score[rep][((topo, dist, ratio, seed), frac_of_run[run])] = st.median(v) / st.median(lb)

gm = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
for rep, sc in sorted(score.items()):
    fracs = sorted({f for _, f in sc})
    seeds = sorted({c[3] for c, _ in sc})
    print(f"\n## {rep}\n")
    print("| fraction | " + " | ".join(f"seed {s}: geomean / worst" for s in seeds) + " | all: geomean / worst |")
    print("|---" * (len(seeds) + 2) + "|")
    for f in fracs:
        cells = lambda s: [v for (c, ff), v in sc.items() if ff == f and (s is None or c[3] == s)]
        print(f"| {f:g} | " + " | ".join(f"{gm(cells(s)):.3f} / {max(cells(s)):.2f}" for s in seeds)
              + f" | {gm(cells(None)):.3f} / {max(cells(None)):.2f} |")
    print("\n| held-out seed | chosen on the other two | held-out geomean / worst | best fraction on held-out |")
    print("|---|---|---|---|")
    for s in seeds:
        train = {f: gm([v for (c, ff), v in sc.items() if ff == f and c[3] != s]) for f in fracs}
        test = {f: [v for (c, ff), v in sc.items() if ff == f and c[3] == s] for f in fracs}
        pick = min(train, key=train.get)
        best = min(fracs, key=lambda f: gm(test[f]))
        print(f"| {s} | {pick:g} | {gm(test[pick]):.3f} / {max(test[pick]):.2f} | {best:g} ({gm(test[best]):.3f}) |")
