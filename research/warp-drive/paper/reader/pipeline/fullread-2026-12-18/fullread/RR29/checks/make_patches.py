#!/usr/bin/env python3
"""Write RR29 patches.json and verify: each old occurs exactly once, new lines <= 120 chars."""
import json, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
OUT = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR29/patches.json'
patches = [
    {"id": "RR29-n1", "file": "42-s23-augmentation.md",
     "old": "η_E)− > w_+ ([[sec:iii-i14-1]]); and those of S_rem, b_rem, of ι⁺-order (α + 3)−. The terms quadratic in h_rem are as in\n[[lem:iii-i14-2-3]]. ∎",
     "new": "η_E)− > w_+ ([[sec:iii-i14-1]]); and those of S_rem, b_rem, of ι⁺-order (α + 1)− (the proof of\n[[lem:iii-i14-2-2]] (a)), which L maps to the weight (α + 3)− > w_+. The terms quadratic in h_rem are as in\n[[lem:iii-i14-2-3]]. ∎"},
    {"id": "RR29-n2", "file": "42-s23-augmentation.md",
     "old": "value excluded in [[prop:iii-g4-5-1]]: each is affine in ε with nonzero slope, so it crosses each of the finitely many\nthresholds at most once. [[prop:iii-g4-5-1]] solves [[eq:iii-g4-5-3]] by Mellin inversion on Re λ = α_τ − 2 − j, and",
     "new": "value excluded in [[prop:iii-g4-5-1]]: each is affine in ε with nonzero slope, except the switch, the minimum of such\na function and a constant; so each is monotone in ε and crosses each of the finitely many thresholds at most once.\n[[prop:iii-g4-5-1]] solves [[eq:iii-g4-5-3]] by Mellin inversion on Re λ = α_τ − 2 − j, and"},
]
ok = True
for p in patches:
    txt = open(P + p["file"], encoding="utf-8").read()
    n = txt.count(p["old"])
    lens = [len(l) for l in p["new"].split("\n")]
    print(p["id"], "occurrences:", n, "new line lengths:", lens)
    if n != 1 or max(lens) > 120:
        ok = False
    # applying the patch leaves the rest of the file unchanged
    new_txt = txt.replace(p["old"], p["new"], 1)
    assert new_txt.count(p["new"]) == 1
json.dump(patches, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written" if ok else "PROBLEM", OUT)
sys.exit(0 if ok else 1)
