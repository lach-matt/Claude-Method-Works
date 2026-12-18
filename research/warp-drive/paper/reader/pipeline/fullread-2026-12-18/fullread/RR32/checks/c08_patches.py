"""RR32: build patches.json and check it.

Each old string must occur exactly once in the chapter (in the state left by the
patches before it), every line of each new string and every line of the patched
file touched by a patch must be at most 120 characters, and the patched file must
keep every other line unchanged.

Run: python3 c08_patches.py [path to 46-s27-nonlinear.md]
"""
import json
import os
import sys

CH = sys.argv[1] if len(sys.argv) > 1 else (
    "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/46-s27-nonlinear.md")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "patches.json")

text = open(CH, encoding="utf-8").read()
L = text.split("\n")


def line(n):
    return L[n - 1]


patches = []

# RR32-n1: the time coordinate in V of lem:s27-below (ii)
patches.append({
    "id": "RR32-n1",
    "old": "(ii) V := t∂_t + r∂_r is future timelike for g on Ω_(1/2) ∩ {r ≥ R_V};",
    "new": "(ii) V := t∂_t + r∂_r, with t := t_* + r as in [[sec:ii-b-7]], is future timelike for g on "
           "Ω_(1/2) ∩ {r ≥ R_V};",
})

# RR32-n2: the inclusion Ω_* ∩ {t^♭_* ≤ T̂ + 2} ⊂ 𝒟_(−S,−S⁰) at its first use
patches.append({
    "id": "RR32-n2",
    "old": "The first component is defined on Ω_* ∩ {t^♭_* ≤ T̂ + 2} ⊂ 𝒟_(−S,−S⁰), and extended by 0.",
    "new": "The first component is defined on Ω_* ∩ {t^♭_* ≤ T̂ + 2} ⊂ 𝒟_(−S,−S⁰), and extended by 0; the inclusion\n"
           "holds for |S| + |S⁰| small, as t_IVP ≥ t_* ≥ t^♭_* ≥ 1 on Ω_* and t_IVP ≥ 1 + r/4 for r ≥ R_6 "
           "([[eq:s27-f]]),\n"
           "while φ_(−S,−S⁰) moves t_IVP by at most C(|S| + |S⁰|)r, and not at all on {r ≤ 5R₁}\n"
           "([[lem:s27-boost-move]]).",
})

# RR32-n3: what lem:iii-b-3-7 (b) states (timelike; ψ_IVP = ψ on [r_♭, 5R₁]) versus what is cited from it
assert line(82).startswith("*The two time functions.*") and line(83).startswith("and 0 ≤ ψ_IVP′ ≤ ψ′ beyond")
patches.append({
    "id": "RR32-n3",
    "old": line(82) + "\n" + line(83),
    "new": "*The two time functions.* Put F(r) := t_IVP − t_* = ψ(r) − ψ_IVP(r). By [[lem:iii-b-3-7]] (b) and its "
           "proof,\n"
           "ψ_IVP = ψ on [r_♭, 5R₁] and 0 ≤ ψ_IVP′ ≤ ψ′ beyond, so F ≥ 0, F′ ≥ 0 and F = 0 on [r_♭, 5R₁]; "
           "so t_* ≤ t_IVP.\n"
           "For r ≥ R_5 := max(R₃, 3R₁),",
})
patches.append({
    "id": "RR32-n3",
    "old": "⊃ supp V(S_w) ([[lem:iii-b-3-7]] (b); ψ′ = 1 − 8m₀|x|⁻² there)",
    "new": "⊃ supp V(S_w) ([[lem:iii-b-3-7]] (b) and its proof; ψ′ = 1 − 8m₀|x|⁻² there)",
})
assert line(327).endswith("For g_(b₀), dt_IVP is past timelike") and line(328).startswith("([[lem:iii-b-3-7]] (b)),")
patches.append({
    "id": "RR32-n3",
    "old": line(327) + "\n" + line(328),
    "new": "Ω_(ext,r_1) to the past of the first and to the future of the second. For g_(b₀), dt_IVP is timelike\n"
           "([[lem:iii-b-3-7]] (b)), and past timelike by continuity, as it equals dt_* on {r ≤ 5R₁} "
           "([[lem:ii-b-1-1]]);\n"
           "so Σ^IVP is spacelike, and {t_IVP = −ν} is spacelike (after [[prop:iii-k-1-2]]); on the",
})

# RR32-n4: C′ reused as a generic constant
patches.append({
    "id": "RR32-n4",
    "old": "≤ C|S⁰|r(q) + C|S|r(p) ≤ C′(|S| + |S⁰|)r(p);",
    "new": "≤ C|S⁰|r(q) + C|S|r(p) ≤ C(1 + C)(|S| + |S⁰|)r(p);",
})

# ---- checks ----
cur = text
for p in patches:
    p["file"] = "46-s27-nonlinear.md"
    n = cur.count(p["old"])
    assert n == 1, (p["id"], "old occurs %d times" % n)
    assert text.count(p["old"]) == 1, (p["id"], "old not unique in the original")
    for ln in p["new"].split("\n"):
        assert len(ln) <= 120, (p["id"], len(ln), ln)
    for bad in (".md", ".py", "def ", "import ", "`"):
        assert bad not in p["new"], (p["id"], bad)
    cur = cur.replace(p["old"], p["new"])

old_lines = set(text.split("\n"))
new_lines = cur.split("\n")
touched = [ln for ln in new_lines if ln not in old_lines]
for ln in touched:
    assert len(ln) <= 120, (len(ln), ln)
print("patched file: %d lines (was %d); %d lines new or changed, longest %d chars"
      % (len(new_lines), len(L), len(touched), max(len(x) for x in touched)))
for ln in touched:
    print("  %3d | %s" % (len(ln), ln))

out = [{"id": p["id"], "file": p["file"], "old": p["old"], "new": p["new"]} for p in patches]
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", os.path.abspath(OUT), "with", len(out), "patches: OK")
