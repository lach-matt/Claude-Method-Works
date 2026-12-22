#!/usr/bin/env python3
"""RR06: write ../patches.json and check it against the chapter, without touching the repository.

Checks: each old string occurs exactly once; after applying all patches to an in-memory copy, every line
touched is at most 120 characters; no backticks; prints the patched lines.
Run: python3 c04_patches.py
"""
import json
import os

CH = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/22-s03-spectral-low.md"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "patches.json")
FILE = "chapters/22-s03-spectral-low.md"

patches = [
    {"id": "RR06-m1", "file": FILE,
     "old": "annihilating the range annihilates P̂(0)C_c^∞(X̄°), so it solves P̂(0)^(*h)v = 0 and lies in 𝒳_0^*; "
            "conversely use",
     "new": "annihilating the range annihilates P̂(0)φ for every φ ∈ C_c^∞(ℝ⁴)|_X̄, which lies in 𝒳_0, so by "
            "[[lem:i-a-6-1]] (d)\nit solves P̂(0)^(*h)v = 0 as a supported distribution and lies in 𝒳_0^*; "
            "conversely use"},
    {"id": "RR06-n1", "file": FILE,
     "old": "tending to a constant. (b) The remainders",
     "new": "tending to a constant ≠ 0. (b) The remainders"},
    {"id": "RR06-n2", "file": FILE,
     "old": "(d1) ‖u‖_((s;k),(𝗋,l,q−η),ς) ≤ ‖u‖_((s;k),(𝗋,l,q),ς);",
     "new": "(d1) ‖u‖_((s;k),(𝗋,l,q−η),ς) ≤ C‖u‖_((s;k),(𝗋,l,q),ς);"},
    {"id": "RR06-n2", "file": FILE,
     "old": "than q − l. (d2) is (a).",
     "new": "than q − l, up to the factor e^η that the term k = −1 of [[def:i-c-2-1]] can carry, as the support\n"
            "reaches r̂ = 2. (d2) is (a)."},
]

src = open(CH, encoding="utf-8").read()
ok = True
txt = src
for p in patches:
    c = txt.count(p["old"])
    print(p["id"], "old occurs", c, "time(s)")
    ok &= (c == 1) and (src.count(p["old"]) == 1)
    ok &= "`" not in p["new"]
    txt = txt.replace(p["old"], p["new"])
new_lines = [ln for ln in txt.split("\n") if ln not in src.split("\n")]
for ln in new_lines:
    print(len(ln), ln)
    ok &= len(ln) <= 120
json.dump(patches, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written", os.path.abspath(OUT))
print("ALL:", ok)
