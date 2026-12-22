#!/usr/bin/env python3
"""RR34: write patches.json and validate it against the chapter files (old occurs exactly once; new lines <= 120 chars;
lines of the patched file <= 121 chars)."""
import json, os, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
patches = [
    {"id": "RR34m1", "file": "61-after-shell.md",
     "old": "(z1, z2) ↦ ((z1, −z̄2), (z2, z̄1)), the columns of the matrix.",
     "new": "(z1, z2) ↦ ((z1, −z̄2), (z2, z̄1)), the rows of the matrix."},
    {"id": "RR34m2", "file": "61-after-shell.md",
     "old": "Fix r_χ ≥ max(R₃, 4R_i) and χ_c ∈ C^∞(ℝ) with χ_c(r) = 0 for r ≤ r_χ\nand χ_c(r) = 1 for r ≥ 2r_χ.",
     "new": "Fix r_χ ≥ max(R₃, 4R_i, 1) and χ_c ∈ C^∞(ℝ) with χ_c(r) = 0 for\nr ≤ r_χ and χ_c(r) = 1 for r ≥ 2r_χ."},
    {"id": "RR34m2", "file": "61-after-shell.md",
     "old": "For κ the weight is ℓ0 + 1 and the order a + 1, with the same integral. On {r ≤ 2r_χ},",
     "new": "As r_χ ≥ 1, the right side is at most C² Ξ² π²/(a − ℓ0).\n"
            "For κ the weight is ℓ0 + 1 and the order a + 1, with the same integral. On {r ≤ 2r_χ},"},
    {"id": "RR34n1", "file": "61-after-shell.md",
     "old": "(c) If T > r_q(μ_end) − a,",
     "new": "(c) If T > r_q(v_end) − a,"},
    {"id": "RR34n1", "file": "61-after-shell.md",
     "old": "(c) Write V = v_end + T and r_q(μ) := (√72 μ l5²)^(1/4). As μ(V) = μ_end,\n"
            "τ_end = max_(v ≤ V)(v − r_q(v)) ≥ V − r_q(μ_end) = v_end + T − r_q(μ_end) > v_end − a,",
     "new": "(c) Write V = v_end + T. As μ = μ_end on v ≥ v_end, r_q(V) = r_q(v_end) = (√72 μ_end l5²)^(1/4), and\n"
            "τ_end = max_(v ≤ V)(v − r_q(v)) ≥ V − r_q(V) = v_end + T − r_q(v_end) > v_end − a,"},
]
ok = True
texts = {}
for p in patches:
    path = os.path.join(P, p["file"])
    t = texts.setdefault(p["file"], open(path, encoding='utf-8').read())
    n = t.count(p["old"])
    if n != 1:
        print("FAIL count", p["id"], n); ok = False
    for line in p["new"].split("\n"):
        if len(line) > 120:
            print("FAIL new line length", p["id"], len(line)); ok = False
# apply all patches to a copy and check line widths of the touched lines
for f, t in texts.items():
    u = t
    for p in patches:
        if p["file"] == f:
            u = u.replace(p["old"], p["new"], 1)
    for i, line in enumerate(u.split("\n"), 1):
        if len(line) > 121 and line not in t.split("\n"):
            print("FAIL patched line too long", f, i, len(line)); ok = False
json.dump(patches, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("patches:", len(patches), "OK" if ok else "ERRORS")
sys.exit(0 if ok else 1)
