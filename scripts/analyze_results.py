#!/usr/bin/env python3
"""Summarize timing_graph_bench CSVs into per-experiment tables (stdlib only).

usage: scripts/analyze_results.py results/<suite>_*.csv [--out report.md] [--summary summary.csv]

Gate D (plan §7.5): rows with correctness_pass=false are excluded from every performance
table and listed separately. Statistics over repetitions: median (primary), p90, min, max
and coefficient of variation (CV > 10% is flagged as noisy). Seeds are aggregated by
taking the median over seeds of the per-seed medians, and the seed spread is reported.
"""
import argparse
import csv
import statistics as st
import sys
from collections import defaultdict

INT_COLS = ("node_count", "edge_count", "thread_count", "rep", "updated_edges", "affected_nodes", "changed_nodes",
            "work", "struct_mem_bytes", "peak_rss_bytes", "depth", "sources", "sinks", "max_fanout", "max_fanin",
            "level_width_median", "level_width_max")



def engine_name(alg):
    """level_parallel_spin -> spin, level_parallel_tbb -> tbb, dag_parallel_tbb -> tbb_dag."""
    return "tbb_dag" if alg == "dag_parallel_tbb" else alg.replace("level_parallel_", "")

def load(paths):
    rows = []
    for p in paths:
        with open(p, newline="") as f:
            rows += list(csv.DictReader(f))
    for r in rows:
        for k in INT_COLS:
            r[k] = int(r[k])
        r["runtime_us"] = float(r["runtime_us"])
        r["update_ratio"] = float(r["update_ratio"])
        r["pass"] = r["correctness_pass"] == "true"
        fields = dict(kv.split("=", 1) for kv in r["notes"].split(";") if "=" in kv)
        r["apply_us"] = float(fields["apply_us"]) if "apply_us" in fields else None
        r["dense_fraction"] = fields.get("dense_fraction")
        r["dense_exit"] = fields.get("dense_exit")

    # A sweep over hybrid settings: when one representation has several, keep them apart as
    # algorithm@fraction, plus /exit when the exits differ too.
    def several(key):
        per_repr = defaultdict(set)
        for r in rows:
            if r[key]:
                per_repr[r["representation"]].add(r[key])
        return any(len(v) > 1 for v in per_repr.values())
    by_fraction, by_exit = several("dense_fraction"), several("dense_exit")
    for r in rows:
        if r["dense_fraction"] and (by_fraction or by_exit):
            r["algorithm"] += "@" + r["dense_fraction"] + ("/" + r["dense_exit"] if by_exit else "")
    return rows


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(q * (len(xs) - 1))))]


def stats(xs):
    m = st.mean(xs)
    return {"n": len(xs), "median": st.median(xs), "p90": pct(xs, 0.9), "min": min(xs), "max": max(xs),
            "cv": st.pstdev(xs) / m if len(xs) > 1 and m > 0 else 0.0}


# A configuration = everything except seed / rep; a "cell" additionally includes the seed.
CFG = ("topology", "node_count", "fanout_target", "representation", "phase", "algorithm", "thread_count",
       "update_ratio", "update_dist")


def summarize(rows):
    cells = defaultdict(list)
    for r in rows:
        if r["pass"]:
            cells[tuple(r[k] for k in CFG) + (r["seed"],)].append(r)
    per_cfg = defaultdict(list)
    for key, rs in cells.items():
        s = stats([r["runtime_us"] for r in rs])
        s.update(edges=st.median(r["edge_count"] for r in rs), work=st.median(r["work"] for r in rs),
                 mem=max(r["struct_mem_bytes"] for r in rs), affected=st.median(r["affected_nodes"] for r in rs),
                 changed=st.median(r["changed_nodes"] for r in rs), updated=rs[0]["updated_edges"],
                 depth=rs[0]["depth"], lw_median=rs[0]["level_width_median"], sources=rs[0]["sources"],
                 sinks=rs[0]["sinks"], max_fanout=rs[0]["max_fanout"], max_fanin=rs[0]["max_fanin"],
                 notes=rs[0]["notes"],
                 apply=st.median(r["apply_us"] for r in rs) if all(r["apply_us"] is not None for r in rs) else None)
        per_cfg[key[:-1]].append(s)
    out = {}
    for key, ss in per_cfg.items():
        meds = [s["median"] for s in ss]
        agg = dict(ss[0])
        agg.update(median=st.median(meds), p90=st.median(s["p90"] for s in ss), min=min(s["min"] for s in ss),
                   max=max(s["max"] for s in ss), cv=max(s["cv"] for s in ss), seeds=len(ss),
                   seed_spread=(max(meds) - min(meds)) / st.median(meds) if len(ss) > 1 and st.median(meds) > 0 else 0.0,
                   edges=st.median(s["edges"] for s in ss), work=st.median(s["work"] for s in ss),
                   affected=st.median(s["affected"] for s in ss), changed=st.median(s["changed"] for s in ss),
                   n=sum(s["n"] for s in ss),
                   apply=st.median(s["apply"] for s in ss) if all(s["apply"] is not None for s in ss) else None)
        out[key] = agg
    return out


def get(S, topo, n, f, repr_, phase, alg, t=1, ratio=0.0, dist=""):
    return S.get((topo, n, f, repr_, phase, alg, t, ratio, dist))


def us(x):
    return f"{x:,.1f}" if x >= 100 else f"{x:.2f}"


def table(headers, body):
    if not body:
        return "_(no data)_"
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in body]
    return "\n".join(lines)


def graphs(S):
    return sorted({(k[0], k[1], k[2]) for k in S}, key=lambda g: (g[0], g[1], g[2]))


def layout_section(S):
    """Experiment F: the same engines on CSR and on CSR with nodes renumbered in level order."""
    md = ["## Experiment F — node order (CSR vs csr_level)", "",
          "csr_level = the same graph with nodes renumbered in level order. relabel = CSR build + Kahn sort + "
          "renumbering, paid once per graph; break-even = full AT+RT passes after which it is repaid.", ""]
    body = []
    for g in graphs(S):
        rl = get(S, *g, "csr_level", "relabel", "level_order")
        runs = sorted({(k[5] != "pull", k[5], k[6]) for k in S if k[4] == "required"})
        for _, alg, t in runs:
            pair = [[get(S, *g, r, ph, alg, t) for ph in ("arrival", "required")] for r in ("csr", "csr_level")]
            if rl and all(all(x) for x in pair):
                a, b = (sum(x["median"] for x in p) for p in pair)
                body.append([*g[:2], "serial" if alg == "pull" else engine_name(alg), t, us(a), us(b), f"{a / b:.2f}",
                             us(rl["median"]), f"{rl['median'] / (a - b):.1f}" if a > b else "never"])
    md += [table(["topology", "nodes", "engine", "threads", "AT+RT csr µs", "AT+RT csr_level µs", "csr/csr_level",
                  "relabel µs", "break-even"], body), ""]
    body = []
    for k in sorted(k for k in S if k[3] == "csr" and k[4] in ("incremental", "full_recompute")):
        a, b = S[k], S.get(k[:3] + ("csr_level",) + k[4:])
        if b:
            body.append([k[0], k[1], k[8], f"{k[7] * 100:g}%", "full recompute" if k[4] == "full_recompute" else k[5],
                         us(a["median"]), us(b["median"]), f"{a['median'] / b['median']:.2f}" if b["median"] > 0 else "-"])
    if body:
        md += [table(["topology", "nodes", "dist", "ratio", "mode", "csr µs", "csr_level µs", "csr/csr_level"], body), ""]
    return md


def parallel_incremental_section(S):
    full_alg = "level_parallel_spin_merged"
    md = ["## Experiment G — parallel incremental update", "",
          "parallel_buckets on a spin-barrier pool. vs serial = level_buckets / parallel_buckets; "
          "vs best full = fastest full recompute (serial, or parallel at the same thread count) / parallel_buckets "
          "(> 1: updating incrementally is faster than recomputing everything).", ""]
    body = []
    for (topo, n, f, rep, dist, ratio, t) in sorted({(k[0], k[1], k[2], k[3], k[8], k[7], k[6]) for k in S
                                                     if k[5] == "parallel_buckets"}):
        par = get(S, topo, n, f, rep, "incremental", "parallel_buckets", t, ratio, dist)
        ser = get(S, topo, n, f, rep, "incremental", "level_buckets", 1, ratio, dist)
        fulls = [x for x in (get(S, topo, n, f, rep, "full_recompute", "pull", 1, ratio, dist),
                             get(S, topo, n, f, rep, "full_recompute", full_alg, t, ratio, dist)) if x]
        if not (ser and fulls and par["median"] > 0):
            continue
        best = min(x["median"] for x in fulls)
        body.append([topo, n, rep, dist, f"{ratio * 100:g}%", int(par["work"]), t, us(ser["median"]), us(par["median"]),
                     us(best), f"{ser['median'] / par['median']:.2f}", f"{best / par['median']:.2f}"])
    return md + [table(["topology", "nodes", "repr", "dist", "ratio", "evaluated", "threads", "level_buckets µs",
                        "parallel_buckets µs", "best full µs", "vs serial", "vs best full"], body), ""]


def hybrid_section(S):
    """Experiment H: level buckets that sweep whole levels once a bucket is dense."""
    full_alg = "level_parallel_spin_merged"
    md = ["## Experiment H — hybrid incremental update (sweep dense levels)", "",
          "hybrid = level buckets, but a level whose bucket holds >= dense_fraction of it is evaluated whole and "
          "changed nodes queue nothing until the sweep has passed every level they feed, or until a level changes fewer "
          "than dense_exit of its nodes: then they queue their dependents past it. speedup = buckets / hybrid; "
          "vs best full = fastest full recompute (serial, or parallel at the same thread count) / hybrid. The "
          "incremental time includes applying the edge-delay edits; 'vs full, edits excluded' subtracts that part "
          "(apply_us), which a full recompute after the same edits also has to pay.", ""]
    body = []
    pairs = (("level_buckets", "hybrid_buckets"), ("parallel_buckets", "parallel_hybrid"))
    for (topo, n, f, rep, dist, ratio, t, alg) in sorted({(k[0], k[1], k[2], k[3], k[8], k[7], k[6], k[5]) for k in S
                                                          if k[5] in ("hybrid_buckets", "parallel_hybrid")}):
        base_alg = dict((h, b) for b, h in pairs)[alg]
        hyb = get(S, topo, n, f, rep, "incremental", alg, t, ratio, dist)
        base = get(S, topo, n, f, rep, "incremental", base_alg, t, ratio, dist)
        fulls = [x for x in (get(S, topo, n, f, rep, "full_recompute", "pull", 1, ratio, dist),
                             get(S, topo, n, f, rep, "full_recompute", full_alg, t, ratio, dist) if t > 1 else None) if x]
        if not (base and fulls and hyb["median"] > 0):
            continue
        best = min(x["median"] for x in fulls)
        net = hyb["median"] - hyb["apply"] if hyb["apply"] is not None else None
        body.append([topo, n, rep, dist, f"{ratio * 100:g}%", t, f"{int(base['work'])} → {int(hyb['work'])}",
                     us(base["median"]), us(hyb["median"]), us(best), f"{base['median'] / hyb['median']:.2f}",
                     f"{best / hyb['median']:.2f}", f"{best / net:.2f}" if net and net > 0 else "-"])
    md += [table(["topology", "nodes", "repr", "dist", "ratio", "threads", "evaluated", "buckets µs", "hybrid µs",
                  "best full µs", "speedup", "vs best full", "vs full, edits excluded"], body), ""]
    return md


def fraction_section(S):
    """Experiment H, dense_fraction sweep: hybrid_buckets@<fraction> next to level_buckets and full."""
    def order(a):
        name, setting = a.split("@")
        return (name, *map(float, setting.split("/")))
    algs = sorted({k[5] for k in S if "@" in k[5]}, key=order)
    md = ["## Experiment H — dense_fraction sweep", "",
          "Incremental time per dense_fraction (or fraction/exit; µs, edits excluded where apply_us is recorded); "
          "level_buckets never sweeps; full = serial full recompute.", ""]
    body = []
    for (topo, n, f, rep, dist, ratio, t) in sorted({(k[0], k[1], k[2], k[3], k[8], k[7], k[6]) for k in S
                                                    if k[5] in algs}):
        def net(x):
            return x["median"] - (x["apply"] or 0) if x else None
        row = [net(get(S, topo, n, f, rep, "incremental", a, t, ratio, dist)) for a in ["level_buckets"] + algs]
        full = get(S, topo, n, f, rep, "full_recompute", "pull", 1, ratio, dist)
        body.append([topo, n, rep, dist, f"{ratio * 100:g}%", t] + [us(x) if x is not None else "-" for x in row] +
                    [us(full["median"]) if full else "-"])
    md += [table(["topology", "nodes", "repr", "dist", "ratio", "threads", "level_buckets"] + algs + ["full"], body), ""]
    return md


def report(rows, S):
    md = ["# Timing Graph Lab — results summary", ""]
    md += [f"- rows: {len(rows)}; commits: {', '.join(sorted({r['git_commit'] for r in rows}))}",
           f"- CPU: {', '.join(sorted({r['cpu_model'] for r in rows}))}; build: {', '.join(sorted({r['build_type'] for r in rows}))}",
           f"- seeds: {', '.join(sorted({r['seed'] for r in rows}))}; times are medians over repetitions (µs), "
           "then median over seeds; `spread` = (max-min)/median of per-seed medians", ""]
    bad = [r for r in rows if not r["pass"]]
    md += ["## Gate D — correctness", ""]
    if bad:
        md += [f"**{len(bad)} row(s) failed verification and are excluded from all tables:**", ""]
        md += [table(["run_id", "topology", "nodes", "repr", "phase", "algorithm", "threads", "max_abs_err"],
                     [[r["run_id"], r["topology"], r["node_count"], r["representation"], r["phase"], r["algorithm"],
                       r["thread_count"], r["max_abs_err"]] for r in bad[:30]]), ""]
    else:
        md += ["All rows passed verification against the reference engine.", ""]
    nonbit = sorted({(r["phase"], r["algorithm"]) for r in rows if r["pass"] and r["bitwise_equal"] == "false"
                     and r["phase"] in ("arrival", "required", "slack", "incremental", "full_recompute")})
    md += [f"Results not bit-identical to the reference (but within tolerance): {nonbit or 'none'}", ""]

    md += ["## Experiment A — Adjacency List vs CSR", ""]
    body = []
    for g in graphs(S):
        for phase, alg_l, alg_c in (("build", "push_back", "counting_sort"), ("topo_sort", "kahn", "kahn"),
                                    ("arrival", "pull", "pull"), ("arrival", "push", "push"),
                                    ("required", "pull", "pull"), ("edge_insert", "append", "rebuild")):
            a, c = get(S, *g, "list", phase, alg_l), get(S, *g, "csr", phase, alg_c)
            if a and c:
                body.append([*g[:2], int(a["edges"]), f"{phase}/{alg_c if phase != 'edge_insert' else 'append|rebuild'}",
                             us(a["median"]), us(c["median"]), f"{a['median'] / c['median']:.2f}",
                             f"{max(a['seed_spread'], c['seed_spread']) * 100:.0f}%"])
        a, c = get(S, *g, "list", "build", "push_back"), get(S, *g, "csr", "build", "counting_sort")
        if a and c:
            body.append([*g[:2], int(a["edges"]), "structure MiB", f"{a['mem'] / 2**20:.1f}", f"{c['mem'] / 2**20:.1f}",
                         f"{a['mem'] / c['mem']:.2f}", ""])
    md += [table(["topology", "nodes", "edges", "phase", "list µs", "csr µs", "list/csr", "seed spread"], body), ""]
    md += ["CSR break-even: number of full arrival+required passes after which CSR's (build) cost is repaid:", ""]
    body = []
    for g in graphs(S):
        b = [get(S, *g, r, "build", a) for r, a in (("list", "push_back"), ("csr", "counting_sort"))]
        p = [[get(S, *g, r, ph, "pull") for ph in ("arrival", "required")] for r in ("list", "csr")]
        if all(b) and all(all(x) for x in p):
            pl, pc = sum(x["median"] for x in p[0]), sum(x["median"] for x in p[1])
            extra = b[1]["median"] - b[0]["median"]
            gain = pl - pc
            be = "already cheaper to build" if extra <= 0 else (f"{extra / gain:.1f} passes" if gain > 0 else "never")
            body.append([*g[:2], us(b[0]["median"]), us(b[1]["median"]), us(pl), us(pc), be])
    md += [table(["topology", "nodes", "build list", "build csr", "AT+RT list", "AT+RT csr", "break-even"], body), ""]

    md += ["## Experiment B — topology (CSR, serial pull)", ""]
    body = []
    for g in graphs(S):
        at = get(S, *g, "csr", "arrival", "pull")
        if at:
            body.append([*g[:2], int(at["edges"]), at["sources"], at["sinks"], at["max_fanout"], at["max_fanin"],
                         at["depth"], at["lw_median"], us(at["median"]), f"{at['edges'] / at['median'] * 1e6:.3e}",
                         f"{at['cv'] * 100:.1f}%"])
    md += [table(["topology", "nodes", "edges", "sources", "sinks", "max fo", "max fi", "depth", "median level width",
                  "arrival µs", "edges/s", "CV"], body), ""]

    md += ["## Experiment C — incremental vs full recompute (CSR)", "",
           "S_inc = T_full / T_incremental (> 1: incremental faster). affected = nodes in the fanout cone (AT) "
           "∪ fanin cone (RT) of the edited edges; changed = nodes whose AT or RT changed.", ""]
    body = []
    keys = sorted({(k[0], k[1], k[2], k[7], k[8]) for k in S if k[4] == "incremental"})
    for (topo, n, f, ratio, dist) in keys:
        full = get(S, topo, n, f, "csr", "full_recompute", "pull", 1, ratio, dist)
        for alg in ("conservative", "early_stop", "level_buckets"):
            inc = get(S, topo, n, f, "csr", "incremental", alg, 1, ratio, dist)
            if inc and full:
                body.append([topo, n, dist, f"{ratio * 100:g}%", inc["updated"], alg, int(inc["affected"]),
                             int(inc["work"]), int(inc["changed"]), us(inc["median"]), us(full["median"]),
                             f"{full['median'] / inc['median']:.2f}" if inc["median"] > 0 else "inf"])
    md += [table(["topology", "nodes", "dist", "ratio", "edges", "mode", "affected", "evaluated", "changed",
                  "inc µs", "full µs", "S_inc"], body), ""]

    md += ["## Experiment D — level-parallel propagation (CSR)", "",
           "Speedup(p) = T_1 / T_p with T_1 = serial pull AT+RT; efficiency = speedup / p. "
           "Algorithm-only = arrival+required; end-to-end adds levelize (dag_prepare for tbb_dag) + pool_start. "
           "Engine spin/block = LevelPool barrier kinds (_merged = no barrier between narrow levels), tbb = level-parallel oneTBB, "
           "tbb_dag = dependency-driven oneTBB (no levels).", ""]
    body = []
    algs = sorted({k[5] for k in S if k[5].startswith(("level_parallel", "dag_parallel"))})
    for g in graphs(S):
        ser = [get(S, *g, "csr", ph, "pull") for ph in ("arrival", "required")]
        lv = get(S, *g, "csr", "levelize", "longest_hop")
        dp = get(S, *g, "csr", "dag_prepare", "dependency_count")
        if not all(ser):
            continue
        t1 = sum(x["median"] for x in ser)
        for alg in algs:
            for t in sorted({k[6] for k in S if k[5] == alg}):
                par = [get(S, *g, "csr", ph, alg, t) for ph in ("arrival", "required")]
                ps = get(S, *g, "csr", "pool_start", alg, t)
                if all(par):
                    tp = sum(x["median"] for x in par)
                    prep = dp if alg.startswith("dag_parallel") else lv
                    e2e = tp + (prep["median"] if prep else 0) + (ps["median"] if ps else 0)
                    body.append([*g[:2], ser[0]["depth"], ser[0]["lw_median"], engine_name(alg), t,
                                 us(tp), f"{t1 / tp:.2f}", f"{t1 / tp / t * 100:.0f}%", us(e2e), f"{t1 / e2e:.2f}",
                                 f"{tp / max(ser[0]['depth'], 1):.2f}"])
    md += [table(["topology", "nodes", "depth", "median width", "engine", "threads", "AT+RT µs", "speedup", "efficiency",
                  "end-to-end µs", "e2e speedup", "µs/level"], body), ""]

    md += ["## Experiment E — traversal (CSR)", "",
           "Traversal cost only; BFS does not produce a timing order in general (column 'BFS order valid'). "
           "The last two columns run the same pull propagation over Kahn vs DFS orders.", ""]
    body = []
    for g in graphs(S):
        k, d, b = (get(S, *g, "csr", ph, a) for ph, a in (("topo_sort", "kahn"), ("topo_sort", "dfs"), ("traversal", "bfs")))
        ki = get(S, *g, "csr", "topo_indegree", "kahn")
        ak, ad = get(S, *g, "csr", "arrival", "pull"), get(S, *g, "csr", "arrival", "pull_dfs_order")
        if k and d and b:
            valid = "yes" if "bfs_order_is_topological=1" in b["notes"] else "no"
            body.append([*g[:2], us(k["median"]), us(ki["median"]) if ki else "-", us(d["median"]), us(b["median"]),
                         f"{k['mem'] / 2**20:.1f}/{d['mem'] / 2**20:.1f}/{b['mem'] / 2**20:.1f}", valid,
                         us(ak["median"]) if ak else "-", us(ad["median"]) if ad else "-"])
    md += [table(["topology", "nodes", "kahn µs", "(indegree init)", "dfs µs", "bfs µs", "aux MiB k/d/b",
                  "BFS order valid", "AT kahn-order", "AT dfs-order"], body), ""]

    if any(k[3] == "csr_level" for k in S):
        md += layout_section(S)
    if any(k[5] == "parallel_buckets" for k in S):
        md += parallel_incremental_section(S)
    if any(k[5] in ("hybrid_buckets", "parallel_hybrid") for k in S):
        md += hybrid_section(S)
    if any("@" in k[5] for k in S):
        md += fraction_section(S)

    md += ["## Memory and noise", "",
           "peak_rss_bytes is process-wide (the whole run, incl. reference engine and both representations); "
           "structure memory is the computed size of the graph arrays.", ""]
    rss = defaultdict(int)
    for r in rows:
        key = (r["topology"], r["node_count"])
        rss[key] = max(rss[key], r["peak_rss_bytes"])
    md += [table(["topology", "nodes", "peak RSS MiB"], [[t, n, f"{v / 2**20:.1f}"] for (t, n), v in sorted(rss.items())]), ""]
    noisy = [k for k, v in S.items() if v["cv"] > 0.10 and v["median"] > 100]
    md += [f"{len(noisy)} configuration(s) with CV > 10% (median > 100 µs)" +
           (": " + "; ".join(f"{k[0]}/{k[1]}/{k[3]}/{k[4]}/{k[5]}/t{k[6]}" for k in noisy[:15]) if noisy else ""), ""]
    return "\n".join(md)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--summary", help="write per-configuration statistics as CSV")
    args = ap.parse_args()
    rows = load(args.csv)
    if not rows:
        sys.exit("no rows")
    S = summarize(rows)
    md = report(rows, S)
    if args.out:
        open(args.out, "w").write(md + "\n")
    else:
        print(md)
    if args.summary:
        cols = ("seeds", "n", "median", "p90", "min", "max", "cv", "seed_spread", "edges", "work", "mem", "affected", "changed")
        with open(args.summary, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(list(CFG) + [c if c not in ("median", "p90", "min", "max") else c + "_us" for c in cols])
            for k, v in sorted(S.items(), key=lambda kv: tuple(map(str, kv[0]))):
                w.writerow(list(k) + [v[c] for c in cols])
    return 1 if any(not r["pass"] for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
