#!/usr/bin/env python3
"""Draw the figures of docs/netlist_to_sta.zh-TW.md and build its interactive version (stdlib only).

usage: scripts/draw_sta_guide.py

Writes docs/figures/netlist_to_sta/*.svg and docs/netlist_to_sta.zh-TW.html, a single page with the
same figures inline (text and controls: scripts/sta_guide_template.html) that needs no network.

The example is benchmarks/iscas/seq_example.bench with AND = 2, XOR = 3, other gates 1 and a
period of 5. Arrival, required and slack are computed here, not typed in, so the figures stay
consistent; timing_graph_sta prints the same values (the command is in the guide).
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERIOD = 5
NAMES = ["a", "b", "q1", "q2", "n1", "n2", "n3", "y", "q1:d", "q2:d", "y:po", "n2:po"]
EDGES = [(0, 4, 2), (2, 4, 2), (4, 5, 1), (1, 5, 1), (5, 6, 1), (5, 7, 3), (3, 7, 3), (6, 8, 0), (7, 9, 0), (7, 10, 0),
         (5, 11, 0)]
POS = {"a": (70, 60), "q1": (70, 150), "b": (70, 240), "q2": (70, 330), "n1": (240, 105), "n2": (410, 170),
       "n3": (590, 80), "n2:po": (590, 175), "y": (590, 290), "q1:d": (770, 80), "y:po": (770, 235), "q2:d": (770, 340)}
# Light colors; the figures carry their own white ground so they read the same on any page.
COLORS = {"bg": "#ffffff", "ink": "#10131a", "mute": "#5b6270", "line": "#9aa1ad", "fwd": "#0b4f8a", "fwds": "#dbe9f6",
          "bwd": "#c1121f", "bwds": "#fbe1e2", "soft": "#f1f3f6"}
FONT = "'Noto Sans TC','Noto Sans CJK TC','PingFang TC','Microsoft JhengHei',sans-serif"


def sta(edges, period=PERIOD):
    """Same recurrences as include/sta/arrival.hpp and required.hpp."""
    n = len(NAMES)
    fanin, fanout = [[] for _ in range(n)], [[] for _ in range(n)]
    for u, v, w in edges:
        fanin[v].append((u, w))
        fanout[u].append((v, w))
    indeg = [len(f) for f in fanin]
    order = [v for v in range(n) if indeg[v] == 0]
    for u in order:  # grows while iterating: the list is the FIFO queue
        for v, _ in fanout[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                order.append(v)
    at, rt, level = [0] * n, [period] * n, [0] * n
    for v in order:
        if fanin[v]:
            at[v] = max(at[u] + w for u, w in fanin[v])
            level[v] = 1 + max(level[u] for u, _ in fanin[v])
    for v in reversed(order):
        if fanout[v]:
            rt[v] = min(rt[w] - d for w, d in fanout[v])
    return {"order": order, "level": level, "at": at, "rt": rt, "slack": [r - a for r, a in zip(rt, at)],
            "fanin": fanin, "fanout": fanout}


def c(name):
    return f"var(--{name})"


def text(x, y, s, size=14, fill="ink", anchor="middle", weight=400, halo=False):
    h = f' stroke="{c("bg")}" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ""
    s = str(s).replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{c(fill)}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{h}>{s}</text>')


def path(d, color="ink", width=1.6, arrow=None, dash=None, fill="none"):
    a = f' marker-end="url(#{arrow})"' if arrow else ""
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    f = fill if fill == "none" else c(fill)
    return f'<path d="{d}" fill="{f}" stroke="{c(color)}" stroke-width="{width}" stroke-linejoin="round"{a}{ds}/>'


def rect(x, y, w, h, fill="soft", stroke=None, r=6):
    s = f' stroke="{c(stroke)}" stroke-width="1.6"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c(fill)}"{s}/>'


def svg(fig, w, h, label, body):
    """Marker ids carry the figure name, so several figures can share one HTML page."""
    marks = "".join(
        f'<marker id="{fig}-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
        f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c(k)}"/></marker>'
        for k in ("ink", "line", "fwd", "bwd", "mute"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'font-family="{FONT}"><defs>{marks}</defs>{"".join(body)}</svg>\n')


# ---- figure 1: the circuit ----

def gate(kind, x, y):
    """Gate body with its inputs at (x, y -+ 14) and its output on the axis y; returns (svg, output x)."""
    if kind == "AND":
        return path(f"M{x} {y-24}h24a24 24 0 0 1 0 48h-24z", fill="soft", width=2), x + 48
    if kind == "NOT":
        return (path(f"M{x} {y-18}L{x+34} {y}L{x} {y+18}z", fill="soft", width=2)
                + f'<circle cx="{x+39}" cy="{y}" r="5" fill="{c("soft")}" stroke="{c("ink")}" stroke-width="2"/>', x + 44)
    body = path(f"M{x-6} {y-24}q12 24 0 48h16q30 0 46 -24q-16 -24 -46 -24z", fill="soft", width=2)
    if kind == "XOR":
        return body + path(f"M{x-13} {y-24}q12 24 0 48", width=2), x + 56
    return body + f'<circle cx="{x+61}" cy="{y}" r="5" fill="{c("soft")}" stroke="{c("ink")}" stroke-width="2"/>', x + 66


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{c("ink")}"/>'


def flop(x, y, name):
    return (rect(x, y, 74, 80, "soft", "ink", 3) + text(x + 12, y + 29, "D", 13) + text(x + 62, y + 29, "Q", 13)
            + path(f"M{x} {y+58}l10 7l-10 7", width=1.6) + text(x + 42, y + 70, name, 14, weight=700))


def port(x, y, name, out=False):
    d = f"M{x} {y-11}h34l11 11l-11 11h-34z"
    return path(d, "bwd" if out else "fwd", 1.8, fill="bwds" if out else "fwds") + text(x + 19, y + 5, name, 14, weight=700)


def fig_circuit():
    b = []
    # wires first, gates on top
    b += [path("M174 94H250"), path("M65 170H215V122H250"), path("M298 108H372"), path("M65 225H335V136H372"),
          path("M432 122H530"), dot(475, 122), path("M475 122V284H530"), dot(475, 203), path("M475 203H760"),
          path("M574 122H640V30H60V94H100"), path("M174 312H530"), path("M580 298H760"), dot(650, 298),
          path("M650 298V395H60V312H100")]
    b += [flop(100, 65, "q1"), flop(100, 283, "q2"), port(20, 170, "a"), port(20, 225, "b"),
          port(760, 203, "n2", True), port(760, 298, "y", True)]
    for kind, x, y, label in (("AND", 250, 108, "AND"), ("NOR", 372, 122, "NOR"), ("NOT", 530, 122, "NOT"),
                              ("XOR", 530, 298, "XOR")):
        b += [gate(kind, x, y)[0], text(x + 22, y + 44, label, 13, "mute")]
    for x, y, s in ((335, 100, "n1"), (455, 114, "n2"), (610, 114, "n3"), (615, 290, "y"), (205, 86, "q1"), (205, 304, "q2")):
        b.append(text(x, y, s, 14, "ink", weight=700, halo=True))
    return svg("circuit", 840, 420, "範例電路：四個閘、兩個正反器、一條回授路徑", b)


# ---- figure 2: mapping rules ----

def node(x, y, name, kind="mid", r=22):
    if kind == "sink":
        w = 60
        return rect(x - w / 2, y - 17, w, 34, "bwds", "bwd", 5) + text(x, y + 5, name, 13, weight=700)
    f, s = ("fwds", "fwd") if kind == "source" else ("bg", "ink")
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c(f)}" stroke="{c(s)}" stroke-width="2"/>'
            + text(x, y + 5, name, 14, weight=700))


def fig_rules():
    b = []
    arrow = lambda x, y: path(f"M{x} {y}h34", "mute", 2.4, "rules-mute")
    # 1 gate -> edges
    b += [text(20, 30, "閘：每個輸入到輸出各一條邊", 16, anchor="start", weight=700)]
    b += [path("M30 86H80"), path("M30 114H80"), gate("AND", 80, 100)[0], path("M128 100H170"), text(24, 78, "a", anchor="start"),
          text(24, 134, "q1", anchor="start"), text(160, 92, "n1"), arrow(192, 100)]
    b += [path("M280 75L355 96", arrow="rules-ink"), path("M280 130L355 106", arrow="rules-ink"), node(258, 70, "a", "source"),
          node(258, 135, "q1", "source"), node(378, 100, "n1"), text(320, 78, "2", 14, "ink", weight=700, halo=True),
          text(320, 134, "2", 14, "ink", weight=700, halo=True)]
    # 2 input
    x = 440
    b += [text(x, 30, "主要輸入：起點", 16, anchor="start", weight=700), port(x + 10, 100, "b"), path(f"M{x+55} 100H{x+100}"),
          arrow(x + 130, 100), node(x + 215, 100, "b", "source"), text(x + 255, 105, "AT = 0", 14, "fwd", "start", 700)]
    # 3 flip-flop
    y = 190
    b += [text(20, y + 10, "正反器：從中間切開", 16, anchor="start", weight=700), path(f"M24 {y+69}H60"), path(f"M134 {y+69}H170"),
          flop(60, y + 40, "q2"), text(30, y + 60, "y"), text(162, y + 60, "q2"), arrow(192, y + 80)]
    b += [path(f"M280 {y+50}H326", arrow="rules-ink"), node(258, y + 50, "y"), node(360, y + 50, "q2:d", "sink"),
          text(302, y + 42, "0", weight=700), node(258, y + 115, "q2", "source"), text(292, y + 120, "下一個週期的起點", 14, "fwd", "start"),
          ]
    # 4 output
    b += [text(x, y + 10, "主要輸出：另加一個終點", 16, anchor="start", weight=700), path(f"M{x+10} {y+80}H{x+40}"),
          port(x + 40, y + 80, "n2", True), arrow(x + 130, y + 80), path(f"M{x+237} {y+80}H{x+281}", arrow="rules-ink"),
          node(x + 215, y + 80, "n2"), node(x + 315, y + 80, "n2:po", "sink"), text(x + 258, y + 72, "0", weight=700),
          path(f"M{x+230} {y+97}L{x+262} {y+124}", "line", 1.6, "rules-line"), text(x + 270, y + 134, "n2 仍可推動其他閘", 14, "mute", "start")]
    return svg("rules", 860, 335, "四條轉換規則：閘變成邊、主要輸入是起點、正反器切開、主要輸出加上終點", b)


# ---- the timing graph, with whatever each figure needs on it ----

def graph(fig, label, values=None, hot_edges=(), hot="bwd", mark=(), levels=False, edges=EDGES, changed=None, notes=(), h=400,
          dim=False, rank=None, alt=()):
    """values: node -> [(text, color)], drawn under the node; mark: node -> halo color."""
    b, r = [], sta(edges)
    if levels:
        for k, x in enumerate((70, 240, 410, 590, 770)):
            b += [rect(x - 62, 8, 124, h - 16, "soft", None, 8), text(x, h - 20, f"第 {k} 層", 14, "mute", weight=700)]
    for i, (u, v, w) in enumerate(edges):
        (x1, y1), (x2, y2) = POS[NAMES[u]], POS[NAMES[v]]
        sink = ":" in NAMES[v]
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        dx, dy = (x2 - x1) / length, (y2 - y1) / length
        end = 34 / dx if sink else 25
        on = i in hot_edges or i in alt
        col = "fwd" if i in alt else hot if on else ("line" if dim else "ink")
        b.append(path(f"M{x1+dx*23:.1f} {y1+dy*23:.1f}L{x2-dx*end:.1f} {y2-dy*end:.1f}", col, 4 if on else 1.6, f"{fig}-{col}"))
        mx, my = x1 + (x2 - x1) * 0.45, y1 + (y2 - y1) * 0.45 + 5
        b.append(text(round(mx, 1), round(my, 1), changed[1] if changed and changed[0] == i else w, 15,
                      "bwd" if changed and changed[0] == i else "ink", weight=700, halo=True))
    for v, name in enumerate(NAMES):
        x, y = POS[name]
        kind = "sink" if ":" in name else ("source" if not r["fanin"][v] else "mid")
        if name in mark:
            col = mark[name]
            b.append(rect(x - 37, y - 24, 74, 48, f"{col}s", col, 9) if kind == "sink" else
                     f'<circle cx="{x}" cy="{y}" r="29" fill="{c(col + "s")}" stroke="{c(col)}" stroke-width="2"/>')
        b.append(node(x, y, name, kind))
        if rank:
            b.append(text(x + (36 if kind == "sink" else 25), y - 18, f"#{rank[v]}", 13, "mute", "start", halo=True))
        for k, (s, col) in enumerate((values or {}).get(name, [])):
            b.append(text(x, y + (47 if name in mark else 41) + 17 * k, s, 14, col, weight=700, halo=True))
    for x, y, s, col in notes:
        b.append(text(x, y, s, 14, col, "start", 700, True))
    return svg(fig, 850, h, label, b)


def edge_ids(pairs):
    want = {tuple(p.split(">")) for p in pairs}
    ids = [i for i, (u, v, _) in enumerate(EDGES) if (NAMES[u], NAMES[v]) in want]
    assert len(ids) == len(want), pairs
    return ids


def with_delay(edge, delay):
    i, = edge_ids([edge])
    out = list(EDGES)
    out[i] = (*EDGES[i][:2], delay)
    return i, out


def fig_incremental(fig, edge, delay, label):
    """Highlights the nodes whose AT (blue) or RT (red) changes after one delay edit."""
    i, edges = with_delay(edge, delay)
    old, new = sta(EDGES), sta(edges)
    values, mark = {}, {}
    for v, name in enumerate(NAMES):
        rows = []
        for key, tag, col in (("at", "AT", "fwd"), ("rt", "RT", "bwd")):
            if old[key][v] != new[key][v]:
                rows.append((f"{tag} {old[key][v]}→{new[key][v]}", col))
                mark[name] = col
        values[name] = rows
    if edge == "b>n2":
        values["n2"] = [("AT 3 不變，停止", "fwd")]
    return graph(fig, label, values, [i], "ink", mark, edges=edges, changed=(i, f"{EDGES[i][2]}→{delay}"), dim=True)


# ---- animations ----

def fig_animation(fig, forward):
    """One node per step: a dot runs along each incoming edge with its candidate value, then the node
    takes the max (arrival) or min (required). CSS only, so it also plays inside an <img>. The base
    style of every element is its final state: viewers without animation see the finished graph."""
    r = sta(EDGES)
    key, tag, col = ("at", "AT", "fwd") if forward else ("rt", "RT", "bwd")
    before = r["fanin"] if forward else r["fanout"]
    order = r["order"] if forward else r["order"][::-1]
    starts = [v for v in order if not before[v]]
    steps = [starts] + [[v] for v in order if before[v]]
    sec, hold = 2.2, 5.0
    total = sec * len(steps) + hold
    css, b = [], []
    pc = lambda t: f"{max(0.0, min(100.0, 100 * t / total)):.2f}%"

    def anim(cls, frames, timing="linear"):
        css.append(f"@keyframes {cls}{{{frames}}}.{cls}{{animation:{cls} {total:g}s {timing} infinite}}")

    def wrap(cls, body, shown=True):
        return f'<g class="{cls}" opacity="{int(shown)}">{body}</g>'

    def ends(u, v):
        """Start and end of the drawn line u -> v, clear of both shapes."""
        (x1, y1), (x2, y2) = POS[NAMES[u]], POS[NAMES[v]]
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        dx, dy = (x2 - x1) / length, (y2 - y1) / length
        end = 34 / dx if ":" in NAMES[v] else 25
        return x1 + dx * 23, y1 + dy * 23, x2 - dx * end, y2 - dy * end

    for u, v, _ in EDGES:
        x1, y1, x2, y2 = ends(u, v)
        b.append(path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", "line", 1.6, f"{fig}-line"))
    top, shapes = [], []
    for k, nodes in enumerate(steps):
        t0, t1, t2 = k * sec, k * sec + 0.75, (k + 1) * sec
        show = f"on{k}"
        anim(show, f"0%,{pc(t1)}{{opacity:0}}{pc(t1 + 0.15)},{pc(total - 0.3)}{{opacity:1}}100%{{opacity:0}}")
        now = f"now{k}"
        anim(now, f"0%,{pc(t0)}{{opacity:0}}{pc(t0 + 0.1)},{pc(t2 - 0.1)}{{opacity:1}}{pc(t2)},100%{{opacity:0}}")
        for v in nodes:
            x, y = POS[NAMES[v]]
            ring = (rect(x - 37, y - 24, 74, 48, f"{col}s", col, 9) if ":" in NAMES[v] else
                    f'<circle cx="{x}" cy="{y}" r="29" fill="{c(col + "s")}" stroke="{c(col)}" stroke-width="2"/>')
            b.append(wrap(now, ring, False))
            top.append(wrap(show, text(x, y + 46, f"{tag} {r[key][v]}", 15, col, weight=700, halo=True)))
        v = nodes[0]
        if k == 0:
            say = (f"起點：{tag} = 0" if forward else f"終點：{tag} = 週期 {PERIOD}")
        else:
            op, sign = ("max", "+") if forward else ("min", "−")
            terms = [f"{r[key][u]} {sign} {w}" for u, w in before[v]]
            say = f"{tag}({NAMES[v]}) = " + (f"{op}( {' , '.join(terms)} )" if len(terms) > 1 else terms[0]) + f" = {r[key][v]}"
            for j, (u, w) in enumerate(before[v]):
                x1, y1, x2, y2 = ends(u, v) if forward else ends(v, u)
                if not forward:  # the dot runs against the arrow
                    x1, y1, x2, y2 = x2, y2, x1, y1
                value = r[key][u] + w if forward else r[key][u] - w
                d = f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" if forward else f"M{x2:.1f} {y2:.1f}L{x1:.1f} {y1:.1f}"
                if value == r[key][v]:
                    b.append(wrap(show, path(d, col, 4, f"{fig}-{col}")))
                dot_cls = f"d{k}x{j}"
                anim(dot_cls, f"0%,{pc(t0)}{{opacity:0;transform:translate(0,0)}}{pc(t0 + 0.05)}{{opacity:1;transform:translate(0,0)}}"
                              f"{pc(t1)}{{opacity:1;transform:translate({x2 - x1:.1f}px,{y2 - y1:.1f}px)}}"
                              f"{pc(t1 + 0.2)},100%{{opacity:0;transform:translate({x2 - x1:.1f}px,{y2 - y1:.1f}px)}}")
                top.append(wrap(dot_cls, f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="13" fill="{c(col)}"/>'
                                + text(round(x1, 1), round(y1 + 5, 1), value, 13, "bg", weight=700), False))
        top.append(wrap(now, text(425, 396, say, 18, col, weight=700), False))
    for u, v, w in EDGES:
        (x1, y1), (x2, y2) = POS[NAMES[u]], POS[NAMES[v]]
        b.append(text(round(x1 + (x2 - x1) * 0.45, 1), round(y1 + (y2 - y1) * 0.45 + 5, 1), w, 15, weight=700, halo=True))
    for v, name in enumerate(NAMES):
        shapes.append(node(*POS[name], name, "sink" if not r["fanout"][v] else "source" if not r["fanin"][v] else "mid"))
    css.append("@media(prefers-reduced-motion:reduce){g{animation:none!important}}")
    label = "動畫：arrival time 由起點往終點逐一算出" if forward else "動畫：required time 由終點往起點逐一算出"
    return svg(fig, 850, 412, label, [f"<style>{''.join(css)}</style>"] + b + shapes + top)


# ---- flow, CSR and parallel schedule ----

def fig_flow():
    b = []
    rows = [
        ("建圖", "fwd", [(".bench", "netlist 文字檔"), ("parse_bench", "檢查語法、重複驅動"), ("to_timing_graph", "閘變邊、正反器切開"),
                       ("validate", "編號、延遲是否合法"), ("CsrGraph", "壓成連續陣列")]),
        ("計算", "bwd", [("kahn_topo_sort", "決定順序、找迴圈"), ("propagate_arrival", "往前，取最大"), ("propagate_required", "往後，取最小"),
                       ("compute_slack", "RT − AT"), ("summarize", "WNS、TNS")]),
    ]
    for r, (title, col, steps) in enumerate(rows):
        y = 50 + r * 145
        b.append(text(12, y - 18, title, 16, col, "start", 700))
        for k, (name, what) in enumerate(steps):
            x = 10 + k * 172
            b += [rect(x, y, 148, 66, f"{col}s", col), text(x + 74, y + 28, name, 14, weight=700), text(x + 74, y + 51, what, 13, "mute")]
            if k < 4:
                b.append(path(f"M{x+148} {y+33}H{x+171}", "ink", 1.8, "flow-ink"))
    b.append(path("M772 116V142H84V194", "ink", 1.8, "flow-ink"))
    return svg("flow", 856, 278, "從 netlist 檔案到 WNS 與 TNS 的十個步驟", b)


def fig_csr():
    r = sta(EDGES)
    offs, dst, dly = [0], [], []
    for f in r["fanout"]:
        dst += [v for v, _ in f]
        dly += [w for _, w in f]
        offs.append(len(dst))
    b, n2 = [], NAMES.index("n2")
    lo, hi = offs[n2], offs[n2 + 1]
    cw, x0 = 54, 120

    def row(y, label, cells, hot=(), small=None):
        b.append(text(x0 - 12, y + 23, label, 14, "ink", "end", 700))
        for k, s in enumerate(cells):
            on = k in hot
            b.append(rect(x0 + k * cw, y, cw - 4, 34, "fwds" if on else "soft", "fwd" if on else None, 4))
            b.append(text(x0 + k * cw + (cw - 4) / 2, y + 23, s, 14, weight=700 if on else 400))
            if small:
                b.append(text(x0 + k * cw + (cw - 4) / 2, y - 6, small[k], 13, "mute"))

    row(30, "out_offsets", offs, (n2, n2 + 1), [f"{i} {n}" for i, n in enumerate(NAMES)] + ["結尾"])
    row(130, "out_dst", dst, range(lo, hi), list(range(len(dst))))
    row(174, "out_delay", dly, range(lo, hi))
    for k, t in ((n2, lo), (n2 + 1, hi)):
        b.append(path(f"M{x0+k*cw+25} 66L{x0+t*cw-2 if t == hi else x0+t*cw+2} 108", "fwd", 1.8, "csr-fwd"))
    names = "、".join(NAMES[v] for v in dst[lo:hi])
    b.append(text(x0 + lo * cw, 234, f"n2 的去向在位置 {lo} 到 {hi-1}：{names}", 15, "fwd", "start", 700))
    return svg("csr", 830, 250, "CSR：用 out_offsets 查出 n2 的去向存在哪一段", b)


def fig_parallel():
    r = sta(EDGES)
    b, x = [], 110
    for t in (0, 1):
        b.append(text(12, 72 + t * 56, f"執行緒 {t}", 14, anchor="start", weight=700))
    for k in range(max(r["level"]) + 1):
        nodes = [NAMES[v] for v in r["order"] if r["level"][v] == k]
        cut = max(1, len(nodes) // 2)  # same split as LevelPool: size * id / parts
        half = max(cut, len(nodes) - cut)
        w = 66 * half
        b.append(text(x + w / 2, 30, f"第 {k} 層", 14, "mute", weight=700))
        for t, part in enumerate((nodes[:cut], nodes[cut:])):
            for j, name in enumerate(part):
                b += [rect(x + j * 66 + 2, 48 + t * 56, 62, 38, "fwds", "fwd", 4), text(x + j * 66 + 33, 72 + t * 56, name, 14, weight=700)]
            if len(part) < half:
                b += [path(f"M{x+len(part)*66+6} {67+t*56}H{x+w-4}", "line", 2, dash="4 5"),
                      text(x + (len(part) + half) * 33, 60 + t * 56, "等待", 13, "mute")]
        x += w + 12
        b.append(path(f"M{x} 40V150", "bwd", 3))
        x += 16
    b.append(text(110, 178, "紅線是同步點：兩個執行緒都做完這一層，才能進下一層。", 14, "bwd", "start", 700))
    return svg("parallel", x + 4, 194, "逐層平行：同一層分給兩個執行緒，層與層之間同步", b)


def fig_diversions():
    """The worst path to y:po, and where each alternative fanin arc would leave it."""
    r = sta(EDGES)
    worst = edge_ids(["a>n1", "n1>n2", "n2>y", "y>y:po"])
    alt, notes = [], []
    for i in worst:
        v = EDGES[i][1]
        for j, (u, w, d) in enumerate(EDGES):
            if w == v and j != i:
                alt.append(j)
                loss = r["at"][v] - (r["at"][u] + d)
                (x1, y1), (x2, y2) = POS[NAMES[u]], POS[NAMES[v]]
                notes.append((round(x1 + (x2 - x1) * 0.45 - 20), round(y1 + (y2 - y1) * 0.45 + 27), f"少 {loss}", "fwd"))
    return graph("topk", "紅色是到 y:po 的最差路徑，藍色是三個可以岔出去的地方", None, worst, "bwd", alt=alt, notes=notes, dim=True)


def fig_mcp():
    """set_multicycle_path 2 -from {a q1}: one arrival per tag, M = exempted launch points, N = the rest."""
    r, at = sta(EDGES), {}
    for tag, starts in (("M", ("a", "q1")), ("N", ("b", "q2"))):
        at[tag] = [0 if n in starts else None for n in NAMES]
        for v in r["order"]:
            got = [at[tag][u] + w for u, w in r["fanin"][v] if at[tag][u] is not None]
            if got:
                at[tag][v] = max(got)
    values = {n: [(f"{tag} {at[tag][v]}", col) for tag, col in (("M", "fwd"), ("N", "bwd")) if at[tag][v] is not None]
              for v, n in enumerate(NAMES)}
    return graph("mcp", "每個節點分開存兩個抵達時間：M 來自 a 和 q1，N 來自其他起點", values, h=410, dim=True)


def fig_mcp_edges():
    """Setup and hold capture edges for a multiplier of 2, without and with -hold 1."""
    x0, step, b = 190, 190, []
    rows = [("沒有例外", 1, 0), ("-setup 2", 2, 1), ("-setup 2 加 -hold 1", 2, 0)]
    for k in range(3):
        x = x0 + step * k
        b += [path(f"M{x} 40V330", "line", 1.4, dash="4 4"), text(x, 28, f"{k * PERIOD}", 15, weight=700)]
    b.append(text(x0 - 22, 28, "時間", 13, "mute", "end"))
    for i, (label, setup, hold) in enumerate(rows):
        y = 75 + 95 * i
        xs, xh = x0 + step * setup, x0 + step * hold
        b += [text(x0 - 22, y + 18, label, 14, anchor="end", weight=700), rect(xh, y, xs - xh, 26, "fwds", "fwd", 3),
              text((xs + xh) / 2, y + 18, "資料要在這段時間內抵達", 13, "fwd"),
              text(xh, y + 46, f"hold {hold * PERIOD}", 14, "fwd", weight=700, halo=True),
              text(xs, y + 46, f"setup {setup * PERIOD}", 14, "bwd", weight=700, halo=True)]
    return svg("mcp_edges", 640, 340, "setup 放寬到第 2 個週期時，hold 預設跟著移到第 1 個週期；加上 -hold 1 才移回原處", b)


# Setup / hold example of docs/learning_notes.zh-TW.md: flip-flop A drives flip-flop B.
FF = {"period": 5, "clk_a": 1.0, "clk_b": 1.2, "setup": 0.2, "hold": 0.2, "unc": 0.1, "cq": (0.3, 0.4), "logic": (0.1, 3.2)}


def ff_times(extra_min=0.0):
    """Earliest / latest data change at B for the launch at time 0, and both slacks."""
    f = FF
    early = round(f["clk_a"] + f["cq"][0] + f["logic"][0] + extra_min, 3)
    late = round(f["clk_a"] + f["cq"][1] + f["logic"][1], 3)
    setup_rt = round(f["period"] + f["clk_b"] - f["setup"] - f["unc"], 3)
    hold_rt = round(f["clk_b"] + f["hold"] + f["unc"], 3)
    return {"early": early, "late": late, "setup_rt": setup_rt, "hold_rt": hold_rt,
            "setup_slack": round(setup_rt - late, 3), "hold_slack": round(early - hold_rt, 3)}


def wave_clock(X, y, rise, t1, h=34):
    """Clock with 50 % duty from time 0 to t1; rise is the first rising edge."""
    half, d, t, high = FF["period"] / 2, f"M{X(0):.1f} {y+h}", rise, False
    while t < t1:
        d += f"H{X(t):.1f}V{y if not high else y+h}"
        high, t = not high, t + half
    return path(d + f"H{X(t1):.1f}", width=2)


def wave_data(X, y, spans, h=34):
    """spans: (from, to, label); label None = the value may be changing."""
    b = []
    for t0, t1, label in spans:
        x0, x1 = X(t0), X(t1)
        if label is None:
            b.append(f'<rect x="{x0:.1f}" y="{y}" width="{x1-x0:.1f}" height="{h}" fill="{c("line")}" opacity=".45"/>')
            b += [path(f"M{x0:.1f} {y}H{x1:.1f}M{x0:.1f} {y+h}H{x1:.1f}", "mute", 1.4)]
            if x1 - x0 > 130:
                b.append(text((x0 + x1) / 2, y + 22, "可能正在變化", 13, "ink"))
        else:
            b += [rect(round(x0, 1), y, round(x1 - x0, 1), h, "bg", "ink", 0), text((x0 + x1) / 2, y + 22, label, 13, weight=700)]
    return b


def window(X, edge, y, h):
    """Forbidden zone around a capture edge: setup (red) before, hold (blue) after; both include uncertainty."""
    s, k = X(edge - FF["setup"] - FF["unc"]), X(edge + FF["hold"] + FF["unc"])
    e = X(edge)
    return [f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{c(col)}" opacity=".28"/>'
            for x, w, col in ((s, e - s, "bwd"), (e, k - e, "fwd"))] + [path(f"M{e:.1f} {y-6}V{y+h}", "ink", 1.6, dash="4 3")]


def span(x0, x1, y, s, col, ty=None):
    """Dimension line with end ticks and a label."""
    return [path(f"M{x0:.1f} {y-6}V{y+6}M{x1:.1f} {y-6}V{y+6}M{x0:.1f} {y}H{x1:.1f}", col, 2),
            text(round((x0 + x1) / 2, 1), ty or y + 22, s, 14, col, weight=700, halo=True)]


def fig_wave():
    f, r, T = FF, ff_times(), FF["period"]
    X, end = (lambda t: 120 + 98 * t), 7.4
    e1, e2 = f["clk_b"], f["clk_b"] + T
    b = [text(104, y, s, 14, anchor="end", weight=700) for y, s in ((62, "A 的時脈"), (132, "B 的時脈"), (212, "B 的資料 D"))]
    b += [wave_clock(X, 40, f["clk_a"], end), wave_clock(X, 110, f["clk_b"], end)]
    b += wave_data(X, 190, [(0, r["early"], "舊資料"), (r["early"], r["late"], None), (r["late"], r["early"] + T, "新資料"),
                            (r["early"] + T, end, None)])
    b += window(X, e1, 104, 126) + window(X, e2, 104, 126)
    b += [text(X(f["clk_a"]), 30, f"送出 {f['clk_a']:g}", 13, "mute"), text(X(f["clk_a"] + T) - 4, 30, f"{f['clk_a']+T:g}", 13, "mute"),
          text(X(e1) + 8, 98, f"{e1:g}", 13, "mute", "start"), text(X(e2) + 8, 98, f"收下 {e2:g}", 13, "mute", "start")]
    b += [text(X(r["early"]), 250, f"最早變 {r['early']:g}", 13, "fwd", weight=700), text(X(r["late"]), 250, f"最晚穩定 {r['late']:g}", 13, "bwd", weight=700)]
    b += span(X(r["late"]), X(r["setup_rt"]), 276, f"setup slack +{r['setup_slack']:g}", "bwd")
    b += [text(X(e1), 298, "這裡做 hold 檢查（放大見下圖）", 13, "fwd", weight=700)]
    b += [rect(250, 322, 16, 16, "bwds", "bwd", 2), text(274, 335, "setup 禁區", 13, anchor="start"),
          rect(390, 322, 16, 16, "fwds", "fwd", 2), text(414, 335, "hold 禁區", 13, anchor="start"),
          text(520, 335, "資料在禁區內不能變（已含 uncertainty）", 13, "mute", "start")]
    return svg("wave", 870, 352, "波形圖：資料在 B 的時脈邊緣前後不能變化", b)


def fig_wave_hold():
    """Zoom on the hold check: as is, and with 0.2 of buffer delay on the fastest path."""
    X, t0, end, b = (lambda t: 190 + (t - 0.9) * 560), 0.9, 2.0, []
    e = FF["clk_b"]
    for i, (label, extra) in enumerate((("原本", 0.0), ("最快路徑加 0.2 的 buffer", 0.2))):
        y, r = 60 + 150 * i, ff_times(extra)
        sl, ok = r["hold_slack"], r["hold_slack"] >= 0
        b += [text(176, y + 22, label, 14, anchor="end", weight=700)]
        b += wave_data(X, y, [(t0, r["early"], "舊資料"), (r["early"], end, None)])
        b += window(X, e, y - 14, 62)
        b += span(X(min(r["early"], r["hold_rt"])), X(max(r["early"], r["hold_rt"])), y + 62, "", "fwd" if ok else "bwd")
        b += [text(X(max(r["early"], r["hold_rt"])) + 12, y + 67, f"hold slack {sl:+g}，".replace("-", "−") + ("通過" if ok else "違規：還在禁區內就變了"),
                   14, "fwd" if ok else "bwd", "start", 700)]
    b += [text(X(e), 32, f"時脈邊緣 {e:g}", 13, "mute"), text(X(ff_times()["hold_rt"]), 32, f"禁區結束 {ff_times()['hold_rt']:g}", 13, "fwd")]
    return svg("wave_hold", 830, 300, "放大 hold 檢查：資料要等 hold 禁區結束才能變", b)


def figures():
    r = sta(EDGES)
    val = lambda key, tag, col: {n: [(f"{tag} {r[key][v]}", col)] for v, n in enumerate(NAMES)}
    rank = {v: i + 1 for i, v in enumerate(r["order"])}
    critical = [i for i, (u, v, w) in enumerate(EDGES) if r["at"][u] + w == r["at"][v] and min(r["slack"][u], r["slack"][v]) < 0
                and r["slack"][u] == r["slack"][v] == min(r["slack"])]
    slack = {n: [(f"{r['slack'][v]:+d}" if r["slack"][v] else "0", "bwd" if r["slack"][v] < 0 else "ink")] for v, n in enumerate(NAMES)}
    return {
        "circuit": fig_circuit(),
        "rules": fig_rules(),
        "graph": graph("graph", "範例電路轉換後的 timing graph，邊上的數字是延遲"),
        "flow": fig_flow(),
        "csr": fig_csr(),
        "levels": graph("levels", "節點依層排列，#號是 Kahn 排序的順序", levels=True, rank=rank, h=410),
        "arrival": graph("arrival", "arrival time 由左往右算，藍色粗邊決定了每個節點的值", val("at", "AT", "fwd"),
                         [i for i, (u, v, w) in enumerate(EDGES) if r["at"][u] + w == r["at"][v]], "fwd", dim=True),
        "required": graph("required", "required time 由右往左算，紅色粗邊決定了每個節點的值", val("rt", "RT", "bwd"),
                          [i for i, (u, v, w) in enumerate(EDGES) if r["rt"][v] - w == r["rt"][u]], "bwd", dim=True),
        "arrival_anim": fig_animation("arrival_anim", True),
        "required_anim": fig_animation("required_anim", False),
        "slack": graph("slack", "每個節點的 slack，紅色是關鍵路徑", slack, critical, "bwd", dim=True),
        "inc_stop": fig_incremental("inc_stop", "b>n2", 2, "把 b 到 n2 的延遲從 1 改成 2：arrival 沒變，立刻停止"),
        "inc_spread": fig_incremental("inc_spread", "n2>y", 2, "把 n2 到 y 的延遲從 3 改成 2：變化往兩邊傳開"),
        "parallel": fig_parallel(),
        "topk": fig_diversions(),
        "wave": fig_wave(),
        "wave_hold": fig_wave_hold(),
        "mcp": fig_mcp(),
        "mcp_edges": fig_mcp_edges(),
    }


def html(figs):
    page = (ROOT / "scripts/sta_guide_template.html").read_text(encoding="utf-8")
    data = {"names": NAMES, "edges": [e[:2] for e in EDGES], "pos": POS, "order": sta(EDGES)["order"]}
    for name, s in {**figs, "data": json.dumps(data), "ff": json.dumps(FF)}.items():
        page = page.replace("{{" + name + "}}", s.strip())
    assert "{{" not in page, "unknown figure name in the template"
    return page


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    out = ROOT / "docs/figures/netlist_to_sta"
    out.mkdir(parents=True, exist_ok=True)
    figs = figures()
    for name, s in figs.items():
        s = s.replace("</defs>", f'</defs><rect width="100%" height="100%" fill="{c("bg")}"/>', 1)
        for k, v in COLORS.items():
            s = s.replace(f"var(--{k})", v)
        (out / f"{name}.svg").write_text(s, encoding="utf-8")
    page = ROOT / "docs/netlist_to_sta.zh-TW.html"
    page.write_text(html(figs), encoding="utf-8")
    print(f"wrote {len(figs)} figures to {out} and {page}")


if __name__ == "__main__":
    main()
