#!/usr/bin/env python3
"""figures.py -- regenerates every figure in figures/ from the data check.py verifies.

    python3 figures.py

matplotlib (not stdlib).  Nothing is drawn by hand; every plotted number is one check.py computes.
"""
import importlib.util
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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

NAMES = {(1, 1): "g₁", (1, 2): "g₂", (1, 3): "g₃", (1, 4): "Λℓ²", (2, 1): "m_H", (2, 2): "v",
         (2, 3): "s₁₂", (2, 4): "s₂₃", (2, 5): "s₁₃", (2, 6): "δ", (2, 7): "s²₁₂", (2, 8): "s²₂₃", (2, 9): "s²₁₃", (2, 10): "δ",
         (3, 1): "u", (3, 2): "d", (3, 3): "c", (3, 4): "s", (3, 5): "t", (3, 6): "b",
         (4, 1): "e", (4, 2): "ν₁", (4, 3): "μ", (4, 4): "ν₂", (4, 5): "τ", (4, 6): "ν₃"}
TIER_COL = {1: BLUE, 2: AQUA, 3: ORANGE, 4: VIOLET}
TIER_LAB = {1: "tier 1: three gauge couplings, Λℓ²", 2: "tier 2: Higgs mass and v; CKM; PMNS",
            3: "tier 3: quark masses / m_Pl", 4: "tier 4: lepton masses / m_Pl"}


def fig_span():
    v = C.reference_values()
    rows = [("tier 1", [x for x in C.X if x[0] == 1]), ("tier 2 · Higgs", [(2, 1), (2, 2)]),
            ("tier 2 · CKM", [(2, j) for j in (3, 4, 5, 6)]), ("tier 2 · PMNS", [(2, j) for j in (7, 8, 9, 10)]),
            ("tier 3 · quarks", [x for x in C.X if x[0] == 3]), ("tier 4 · leptons", [x for x in C.X if x[0] == 4])]
    panels = [(-123.5, -119.5), (-31.5, -15.5), (-3.2, 1.2)]
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.6), sharey=True, gridspec_kw={"width_ratios": [1, 4.2, 3.4], "wspace": 0.06})
    for ax, (lo, hi) in zip(axes, panels):
        for r, (lab, slots) in enumerate(rows):
            y = len(rows) - r
            pts = sorted((math.log10(v[x]), x) for x in slots if lo <= math.log10(v[x]) <= hi)
            ax.scatter([p for p, _ in pts], [y] * len(pts), s=24, color=TIER_COL[slots[0][0]], zorder=3)
            for k, (p, x) in enumerate(pts):
                ax.annotate(NAMES[x], (p, y), xytext=(0, 6 if k % 2 == 0 else -12), textcoords="offset points", ha="center", fontsize=7.5, color=INK)
        ax.set_xlim(lo, hi)
        ax.grid(axis="x", color=GRID, linewidth=0.6, zorder=0)
        ax.set_ylim(0.4, len(rows) + 0.6)
    axes[0].set_yticks(range(len(rows), 0, -1), [lab for lab, _ in rows])
    axes[0].set_xticks([-122])
    for ax in axes[1:]:
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[1].set_xlabel("log₁₀ of the reference value (three windows of one axis; the gaps hold no entry)")
    fig.subplots_adjust(left=0.17, right=0.985, bottom=0.15, top=0.97)
    fig.savefig(os.path.join(OUT, "span.png"), dpi=200)
    plt.close(fig)


def fig_pairing():
    p = C.pairing()
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    ax.hist(p["all"], bins=40, color=GRID, edgecolor=INK2, linewidth=0.4, zorder=2)
    for val, col, lab in ((p["var"], BLUE, "slot pairing  %.2f" % p["var"]), (p["iso_var"], ORANGE, "isospin-aligned  %.2f" % p["iso_var"])):
        ax.axvline(val, color=col, linewidth=1.6, zorder=3, label=lab)
    ax.axvline(p["mean"], color=INK2, linewidth=0.9, linestyle="--", zorder=3, label="mean of the 720  %.2f" % p["mean"])
    ax.set_xlabel("variance of log₁₀(lepton / quark) over the six pairs")
    ax.set_ylabel("bijections (of 720)")
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "pairing.png"), dpi=200)
    plt.close(fig)


def fig_running():
    d = C.DATA
    gY, g1, g2, g3 = C.gauge_couplings()
    a = [g * g / (4 * math.pi) for g in (g1, g2, g3)]
    xs = [2 + 0.05 * k for k in range(0, 341)]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    for ai, b, col, lab in zip(a, (C.B1, C.B2, C.B3), (BLUE, AQUA, ORANGE), ("α₁⁻¹ (U(1), GUT-normalised)", "α₂⁻¹ (SU(2))", "α₃⁻¹ (SU(3))")):
        ys = [C.run_inv(1 / ai, b, math.log(10 ** x * 1e9 / d["M_Z"])) for x in xs]
        ax.plot(xs, ys, color=col, linewidth=1.6, label=lab)
    ax.axvline(10, color=INK2, linewidth=0.7, linestyle=":")
    ax.text(10.15, 58, "10¹⁰ GeV", fontsize=7, color=INK2)
    ax.set_xlabel("log₁₀(μ / GeV)")
    ax.set_ylabel("inverse coupling, one loop")
    ax.grid(color=GRID, linewidth=0.6)
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "running.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    fig_span()
    fig_pairing()
    fig_running()
    for f in sorted(os.listdir(OUT)):
        print("figures/" + f)
