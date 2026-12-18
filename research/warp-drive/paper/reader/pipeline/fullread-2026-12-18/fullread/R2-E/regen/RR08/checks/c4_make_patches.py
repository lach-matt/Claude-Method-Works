#!/usr/bin/env python3
"""RR08: write ../patches.json and validate it against the chapter file as read.

Each old must occur exactly once; every line of each new, and every line of the patched file touched by a patch,
must be at most 120 characters; no backticks, no LaTeX backslashes. The patched text is written to a scratch copy
(never to the repository), with --preview, as checks/patched-preview.md.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "patches.json")
CHAPTER = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/23-s04-compactified.md"
FILE = "23-s04-compactified.md"

P = [
    ("RR08-M1",
     "infinity lies in U ∖ Γ, and with b_0 elliptic of order 𝗌′ on an open",
     "infinity lies in U ∖ Γ, with b_ε supported in K_1 for every ε, and with b_0 elliptic of order 𝗌′ on an open"),
    ("RR08-M1",
     "As φ_0 = 1 on supp b ⊃ U′_j ⊃ supp χ̃, the identity",
     "As φ_0 = 1 near K_1 ⊃ supp b ⊃ U′_j ⊃ supp χ̃, the identity"),
    ("RR08-m1",
     "τ_t being bounded in S̃⁰). For the second,\n",
     "τ_t being bounded in S̃⁰). It also\n"
     "converges: (e) for the expressions T_t − I = Op(τ_t − 1) and (T_t − I)L bounds the differences by the norm of\n"
     "τ_t − 1 in S̃^δ, which tends to 0 ([[lem:ii-a1-2-3]] (b)). For the second,\n"),
    ("RR08-m2",
     "𝖧 ≠ 0 along the backward curve,\nfor a stationary point outside Ell(E) would never reach it.",
     "If α ∈ Ell(E), then\n"
     "‖B_αu‖_𝗌 ≤ C(‖Eu‖_𝗌 + ‖χu‖_(−N)) by [[lem:ii-a-8-4]] (c), for any B_α ∈ C^∞_b Ψ⁰_e3b carried by χ, elliptic at α\n"
     "and microsupported in Ell(E) ∩ Ell(G); so let α ∉ Ell(E). Then 𝖧 ≠ 0 along the backward curve, for a stationary\n"
     "point outside Ell(E) would never reach it."),
    ("RR08-n1",
     "Take δ_0 ≤ 1/4 − κ, which is positive as J > 4τ, so that 𝗌_j − 1/2 + δ_0 ≤ 𝗌_(j−1).",
     "As δ_0 ≤ 1/4 and κ < 1/4 (J > 4τ), 𝗌_j − 1/2 + δ_0 = 𝗌_(j−1) + κ + δ_0 − 1/2 ≤ 𝗌_(j−1)."),
    ("RR08-n2",
     "Also ‖χD^(k−j)u‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)), as in [[prop:ii-a-9-1]].",
     "Also ‖χD^(k−j)(χu)‖_(H^(𝗌_0)) ≤ C‖χu‖_((𝗌_0;k−j)), by [[lem:ii-a-8-4]] (a), u having been\n"
     "replaced by χu."),
    ("RR08-n3",
     "with δ_0 := δ. The other hypotheses of [[lem:ii-a1-4-1]]\n"
     "hold by the construction, with d_0 large enough that the norms used are among those available: d_0 − 2 ≥ M′ + 2 for the",
     "with δ_0 := δ; this δ is the loss in the\n"
     "orders of the remainders above, taken in (0, 1/4], not the size δ of the box. The other hypotheses of\n"
     "[[lem:ii-a1-4-1]] hold by the construction, with d_0 large enough that the norms used are among those available:\n"
     "d_0 − 2 ≥ M′ + 2 for the"),
]

text = open(CHAPTER, encoding="utf-8").read()
ok = True
for pid, old, new in P:
    n = text.count(old)
    if n != 1:
        print(f"FAIL {pid}: old occurs {n} times")
        ok = False
    for bad in ("`", "\\"):
        if bad in new:
            print(f"FAIL {pid}: forbidden character {bad!r} in new")
            ok = False
patched = text
for pid, old, new in P:
    patched = patched.replace(old, new, 1)
# every line of the patched file that contains new material must be at most 120 characters
newlines = set()
for pid, old, new in P:
    for seg in new.split("\n"):
        if seg.strip():
            newlines.add(seg)
for i, line in enumerate(patched.split("\n"), 1):
    if any(seg in line for seg in newlines) and len(line) > 120:
        print(f"FAIL line {i} of the patched text has {len(line)} characters: {line!r}")
        ok = False
json.dump([{"id": pid, "file": FILE, "old": old, "new": new} for pid, old, new in P],
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
scratch_copy = os.path.join(HERE, "patched-preview.md") if "--preview" in sys.argv else None
if scratch_copy:
    open(scratch_copy, "w", encoding="utf-8").write(patched)
print(("PASS " if ok else "FAIL ") + f"{len(P)} patches; written {os.path.abspath(OUT)}")
sys.exit(0 if ok else 1)
