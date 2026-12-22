#!/usr/bin/env python3
"""figures.py -- regenerates every figure in figures/ from the objects check.py computes.

    python3 figures.py

matplotlib (not stdlib).  Nothing is drawn by hand: every vertex, cell, edge and non-face plotted is one
check.py computes, and Figure 1 draws the relations that section 2 of the paper states with their sources.
"""
import importlib.util
import itertools
import math
import os
import sys
from fractions import Fraction as Fr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check", os.path.join(HERE, "check.py"))
C = importlib.util.module_from_spec(spec)
sys.modules["check"] = C
spec.loader.exec_module(C)

BLUE, ORANGE, AQUA, VIOLET = "#2a78d6", "#eb6834", "#1baf7a", "#7a5bd6"
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e6e5e1", "#fcfcfb"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.titlesize": 10, "axes.titleweight": "bold", "figure.facecolor": SURF,
                     "axes.facecolor": SURF, "savefig.facecolor": SURF, "axes.spines.top": False, "axes.spines.right": False,
                     "font.family": "DejaVu Sans"})
OUT = os.path.join(HERE, "figures")
os.makedirs(OUT, exist_ok=True)


# --------------------------------------------------------------------------- Figure 1
WINDOWS = {1: ("W1", "convex polytopes"), 2: ("W2", "associahedra"), 3: ("W3", "the positive\nGrassmannian"),
           4: ("W4", "the moduli space of\nordered points"), 5: ("W5", "accordiohedra, cyclohedra,\nStokes polytopes"),
           6: ("W6", "the amplituhedron"), 7: ("W7", "cosmological polytopes"), 8: ("W8", "the positive tropical\nGrassmannian")}
POS = {4: (1.5, 5.0), 2: (5.0, 5.0), 8: (8.5, 5.0), 5: (1.5, 3.0), 3: (8.5, 3.0), 7: (1.5, 1.0), 1: (5.0, 1.0), 6: (8.5, 1.0)}
# (from, to, kind, label): the relations of section 2
RELATIONS = [(2, 4, "same", "one polytope"), (2, 8, "same", "polytope and\ndual fan"), (2, 5, "kin", "other dissections"),
             (3, 8, "map", "tropical limit"), (3, 6, "map", "linear image"),
             (2, 1, "inside", "a convex polytope"), (7, 1, "inside", "a convex\npolytope"), (6, 1, "inside", "with one\nrow")]
BOX_W, BOX_H = 2.4, 1.0


def _edge_point(p, q):
    """where the segment from the centre p towards q leaves the box around p"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    sx = (BOX_W / 2) / abs(dx) if dx else math.inf
    sy = (BOX_H / 2) / abs(dy) if dy else math.inf
    s = min(sx, sy)
    return (p[0] + s * dx, p[1] + s * dy)


def fig_windows():
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0.2, 5.8)
    ax.axis("off")
    for a, b, kind, lab in RELATIONS:
        p, q = _edge_point(POS[a], POS[b]), _edge_point(POS[b], POS[a])
        if kind == "map":
            ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=BLUE, linewidth=1.4, shrinkA=0, shrinkB=0, zorder=2))
        else:
            style = {"same": dict(color=INK, linewidth=1.6, linestyle="-"), "kin": dict(color=INK2, linewidth=1.2, linestyle="--"),
                     "inside": dict(color=ORANGE, linewidth=1.4, linestyle=":")}[kind]
            ax.plot([p[0], q[0]], [p[1], q[1]], zorder=2, **style)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        vertical = abs(p[0] - q[0]) < 1e-9
        horizontal = abs(p[1] - q[1]) < 1e-9
        if vertical:
            ax.text(mx + 0.12, my, lab, fontsize=7, color=INK2, ha="left", va="center", linespacing=1.05)
        elif horizontal:
            ax.text(mx, my + 0.11, lab, fontsize=7, color=INK2, ha="center", va="bottom", linespacing=1.05)
        else:
            ax.text(mx - 0.22, my + 0.12, lab, fontsize=7, color=INK2, ha="right", va="bottom", linespacing=1.05)
    for k, (code, name) in WINDOWS.items():
        x, y = POS[k]
        ax.add_patch(FancyBboxPatch((x - BOX_W / 2, y - BOX_H / 2), BOX_W, BOX_H, boxstyle="round,pad=0,rounding_size=0.12",
                                    facecolor="#ffffff", edgecolor=INK2, linewidth=0.9, zorder=3))
        ax.text(x, y + 0.27, code, fontsize=9, fontweight="bold", color=INK, ha="center", va="center", zorder=4)
        ax.text(x, y - 0.14, name, fontsize=7.5, color=INK, ha="center", va="center", zorder=4, linespacing=1.05)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(os.path.join(OUT, "windows.png"), dpi=200)
    plt.close(fig)


# --------------------------------------------------------------------------- Figure 2
LINE_POINTS = [Fr(-2), Fr(-1, 2), Fr(1, 3), Fr(1), Fr(3)]     # five points of the line, in cyclic order
PENTAGON_C = (Fr(1), Fr(2), Fr(3))                            # the mesh constants c13, c14, c24


def _angle(a):
    """the point a of the real line on the circle: the line is the circle less the point at angle pi"""
    return 2 * math.atan(float(a))


def fig_line_pentagon():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.5), gridspec_kw={"width_ratios": [1, 1.05]})
    # left: the five arcs.  The sum of their functions at a point of the line is computed, not asserted.
    pts = LINE_POINTS
    x0 = Fr(7, 5)
    total = sum(C.f_int(pts[i], pts[(i + 1) % 5], x0) for i in range(5))
    assert total == 0, total
    cols = [BLUE, AQUA, ORANGE, VIOLET, INK2]
    for i in range(5):
        t0, t1 = _angle(pts[i]), _angle(pts[(i + 1) % 5])
        if t1 < t0:
            t1 += 2 * math.pi                      # the arc through the point at infinity
        ts = [t0 + (t1 - t0) * k / 60 for k in range(61)]
        ax1.plot([math.cos(t) for t in ts], [math.sin(t) for t in ts], color=cols[i], linewidth=3.2, solid_capstyle="butt")
        tm = (t0 + t1) / 2
        cx = math.cos(tm)
        ax1.text(1.13 * cx, 1.16 * math.sin(tm), "[a%s, a%s]" % ("₁₂₃₄₅"[i], "₁₂₃₄₅"[(i + 1) % 5]),
                 fontsize=7.5, color=cols[i], ha="left" if cx > 0.4 else ("right" if cx < -0.4 else "center"), va="center")
    for i, a in enumerate(pts):
        t = _angle(a)
        ax1.scatter([math.cos(t)], [math.sin(t)], s=30, color=INK, zorder=4)
        ax1.text(0.8 * math.cos(t), 0.8 * math.sin(t), "a" + "₁₂₃₄₅"[i], fontsize=8.5, color=INK, ha="center", va="center")
    ax1.scatter([-1], [0], s=22, facecolor=SURF, edgecolor=INK2, zorder=5)
    ax1.text(-0.86, 0, "∞", fontsize=9, color=INK2, ha="left", va="center")
    ax1.text(0, 0, "the five forms\nsum to 0", fontsize=8, color=INK2, ha="center", va="center")
    ax1.set_xlim(-1.75, 1.75)
    ax1.set_ylim(-1.45, 1.45)
    ax1.set_aspect("equal")
    ax1.axis("off")
    # right: the kinematic pentagon and the fan triangulation from its first vertex
    poly = [(float(x), float(y)) for x, y in C.pentagon(*PENTAGON_C)]
    ax2.add_patch(Polygon(poly, closed=True, facecolor="#e9f1fb", edgecolor=INK, linewidth=1.6, zorder=2))
    for k in (2, 3):
        ax2.plot([poly[0][0], poly[k][0]], [poly[0][1], poly[k][1]], color=ORANGE, linewidth=1.3, linestyle="--", zorder=3)
    ax2.scatter([p[0] for p in poly], [p[1] for p in poly], s=22, color=INK, zorder=4)
    # each side is the zero set of one planar variable; the labels are read off planar_X at the side's midpoint
    side_at = {"left": (-0.12, 0, "right", "center"), "bottom": (0, -0.22, "center", "top"), "slant": (0.14, -0.1, "left", "top"),
               "right": (0.12, 0, "left", "center"), "top": (0, 0.16, "center", "bottom")}
    names = {(1, 3): "X₁₃ = 0", (1, 4): "X₁₄ = 0", (2, 4): "X₂₄ = 0", (2, 5): "X₂₅ = 0", (3, 5): "X₃₅ = 0"}
    verts = C.pentagon(*PENTAGON_C)
    for i, where in enumerate(("bottom", "slant", "right", "top", "left")):
        a, b = verts[i], verts[(i + 1) % 5]
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        X = C.planar_X(*PENTAGON_C, mid[0], mid[1])
        zero = [k for k, v in X.items() if v == 0]
        assert len(zero) == 1, zero
        dx, dy, ha, va = side_at[where]
        ax2.text(float(mid[0]) + dx, float(mid[1]) + dy, names[zero[0]], fontsize=8, color=INK, ha=ha, va=va)
    ax2.text(0.9, 4.15, "the two cuts:\npoles of the\nthree terms,\nabsent from\ntheir sum", fontsize=7, color=ORANGE, ha="center", va="center", linespacing=1.1)
    ax2.set_xlim(-1.3, 4.4)
    ax2.set_ylim(-0.8, 5.7)
    ax2.set_aspect("equal")
    ax2.set_xlabel("X₁₃")
    ax2.set_ylabel("X₁₄")
    ax2.set_xticks(range(0, 4))
    ax2.set_yticks(range(0, 6))
    ax2.grid(color=GRID, linewidth=0.6, zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "line-pentagon.png"), dpi=200)
    plt.close(fig)


# --------------------------------------------------------------------------- Figure 3
def _proj(p):
    """an oblique drawing of the cube: the second coordinate runs into the page"""
    x, y, z = p
    return (x + 0.46 * y, z + 0.30 * y)


def _cube(ax):
    for p in itertools.product((0, 1), repeat=3):
        for i in range(3):
            if p[i] == 0:
                q = tuple(1 if k == i else p[k] for k in range(3))
                (x0, y0), (x1, y1) = _proj(p), _proj(q)
                ax.plot([x0, x1], [y0, y1], color=GRID, linewidth=1.0, zorder=1)
    ax.set_xlim(-0.42, 1.88)
    ax.set_ylim(-0.42, 1.62)
    ax.set_aspect("equal")
    ax.axis("off")


def _label(ax, p, dx=0.0, dy=-0.13, **kw):
    x, y = _proj(p)
    ax.text(x + dx, y + dy, "%d%d%d" % p, fontsize=7, color=INK2, ha="center", va="center", **kw)


def fig_projections():
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.55))
    # left: the witness, its join-closure and the 2-cylinder of the closure
    X3 = set(C.W)
    J = set(C.D.joinclose(X3))
    cyl = C.cyl_k(J, 3, 2)
    added, spurious = J - X3, cyl - J
    assert len(X3) == 3 and len(added) == 1 and spurious == {(0, 0, 1)}, (X3, added, spurious)
    ax = axes[0]
    _cube(ax)
    for p in sorted(X3):
        ax.scatter(*_proj(p), s=58, color=BLUE, zorder=4)
        _label(ax, p)
    for p in sorted(added):
        ax.scatter(*_proj(p), s=64, facecolor=SURF, edgecolor=BLUE, linewidth=1.8, zorder=4)
        _label(ax, p, dy=0.14)
    for p in sorted(spurious):
        ax.scatter(*_proj(p), s=70, marker="x", color=ORANGE, linewidth=2.0, zorder=4)
        _label(ax, p, dx=-0.17, dy=0.0)
    ax.set_title("X₃, its join-closure,\nand the spurious cell", fontsize=8.5)
    # centre: the alternating tetrahedron; each projection is the full square, so its 2-cylinder is the cube
    T = set(C.TETRA)
    assert len(C.cyl_k(T, 3, 2)) == 8
    ax = axes[1]
    _cube(ax)
    for p, q in itertools.combinations(sorted(T), 2):
        (x0, y0), (x1, y1) = _proj(p), _proj(q)
        ax.plot([x0, x1], [y0, y1], color=VIOLET, linewidth=1.4, zorder=3)
    for p in sorted(T):
        ax.scatter(*_proj(p), s=58, color=VIOLET, zorder=4)
        _label(ax, p, dy=-0.13 if p[2] == 0 else 0.14)
    for p in sorted(set(itertools.product((0, 1), repeat=3)) - T):
        ax.scatter(*_proj(p), s=40, marker="x", color=ORANGE, linewidth=1.5, zorder=4)
    ax.set_title("the alternating tetrahedron:\n4 cells, a 2-cylinder of 8", fontsize=8.5)
    # right: the cyclic polytope on six points.  Edges and minimal non-faces from the computed face list
    facets, faces = C.cyclic_polytope_faces()
    edges = sorted(tuple(sorted(f)) for f in faces if len(f) == 2)
    nonfaces = [sub for r in range(1, 7) for sub in itertools.combinations(range(6), r)
                if frozenset(sub) not in faces and all(frozenset(q) in faces for q in itertools.combinations(sub, r - 1))]
    assert len(edges) == 15 and nonfaces == [(0, 2, 4), (1, 3, 5)], (len(edges), nonfaces)
    ax = axes[2]
    hexa = [(math.cos(math.pi / 2 - k * math.pi / 3), math.sin(math.pi / 2 - k * math.pi / 3)) for k in range(6)]
    for tri, col in zip(nonfaces, (ORANGE, AQUA)):
        ax.add_patch(Polygon([hexa[v] for v in tri], closed=True, facecolor=col, alpha=0.16, edgecolor=col, linewidth=0, zorder=1))
    for a, b in edges:
        ax.plot([hexa[a][0], hexa[b][0]], [hexa[a][1], hexa[b][1]], color=INK, linewidth=0.9, zorder=2)
    for tri, col in zip(nonfaces, (ORANGE, AQUA)):
        ring = [hexa[v] for v in tri] + [hexa[tri[0]]]
        ax.plot([p[0] for p in ring], [p[1] for p in ring], color=col, linewidth=2.2, zorder=3)
    for k, (x, y) in enumerate(hexa):
        ax.scatter([x], [y], s=40, color=INK, zorder=4)
        ax.text(1.2 * x, 1.2 * y, str(k + 1), fontsize=8.5, color=INK, ha="center", va="center")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.42, 1.42)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("six points, 15 edges;\n{1,3,5} and {2,4,6} are not faces", fontsize=8.5)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "projections.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    fig_windows()
    fig_line_pentagon()
    fig_projections()
    for f in sorted(os.listdir(OUT)):
        print("figures/" + f)
