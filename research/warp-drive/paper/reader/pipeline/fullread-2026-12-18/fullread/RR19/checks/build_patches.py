#!/usr/bin/env python3
"""RR19: build patches.json, check each old string occurs exactly once in the chapter as read,
apply all patches to a scratch copy, and check that every line of each new string is at most 120 characters.
Usage: python3 build_patches.py CHAPTER_PATH OUT_JSON
"""
import json
import sys

src, out = sys.argv[1], sys.argv[2]
F = "33-s14-constraint-damping.md"
P = []


def add(pid, old, new):
    P.append({"id": pid, "file": F, "old": old, "new": new})


# RR19-m1: ellipticity of the factor only at finite frequencies
add("RR19-m1",
    "1 + iCL_h*ρ_sf⁻² is semiclassically elliptic everywhere, its principal symbol 1 + iCρ⁻²ℓ being invertible (ℓ\n"
    "self-adjoint). The symbol j of J is homogeneous of degree 3 and vanishes cubically at o. Near (K⁺)°, ρ_K := t⁻¹, and the\n"
    "weight at 𝗌𝖿 and the differential order are dropped.",
    "1 + iCL_h*ρ_sf⁻² is semiclassically elliptic at finite frequencies, its principal symbol 1 + iCρ⁻²ℓ being invertible\n"
    "there (ℓ self-adjoint). It is not elliptic at fibre infinity, where ℓ(ζ) is singular when ⟨c, ζ⟩ = 0, and only its\n"
    "ellipticity near o is used. The symbol j of J is homogeneous of degree 3 and vanishes cubically at o. Near (K⁺)°,\n"
    "ρ_K := t⁻¹, and the weight at 𝗌𝖿 and the differential order are dropped.")

# RR19-m2: the factor of the adjoint stands on the right of P_h*
add("RR19-m2",
    "(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ and take\n"
    "a = ρ_K^(α_K)ψχ_K(𝔛ρ_K)χ_0(𝔛|ζ|). As J and Q are self-adjoint and Im(−L_h*) = Im L_h = hS, the pairing is",
    "(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ, and take a = ρ_K^(α_K)ψχ_K(𝔛ρ_K)χ_0(𝔛|ζ|).\n"
    "As 1 − iCρ_sf⁻²L_h stands on the right of P_h*, the estimate is first proved for Zω, where Z, with Schwartz kernel\n"
    "in K × K, inverts 1 − iCρ_sf⁻²L_h microlocally near o, where it is elliptic: B̃_0𝓛_h*Zω = iB̃_0P_h*ω and\n"
    "B_0ω = B_0(1 − iCρ_sf⁻²L_h)Zω up to h^N‖χω‖_(ρ_K^(−α_K)H^(−N)_(3b,h)), and the quantisation of e applied to Zω is\n"
    "bounded by ‖Eω‖ in the same way. As J and Q are self-adjoint and Im(−L_h*) = Im L_h = hS, the pairing is")

# RR19-m3: the a priori set of prop:iv5-2-1 (2)
add("RR19-m3",
    "(2) If B_0, B_1 are as in (1) and Ell(E) ⊃ {|r − r_c| ∈ [(55/50)ε_c, (60/50)ε_c], ρ_K ≤ 2δ, |ζ| < 1}, then",
    "(2) If B_0, B_1 are as in (1) and Ell(E) ⊃ {|r − r_c| ∈ [(55/50)ε_c, (60/50)ε_c], ρ_K ≤ 3δ, |ζ| < 1}, then")

# RR19-m4: the order of the small parameters
add("RR19-m4a",
    "Fix (α_sf, α_K) as in [[lem:iv5-0-5]] and b ∈ U.",
    "Fix (α_sf, α_K) as in [[lem:iv5-0-5]] and b ∈ U. The proofs of [[prop:iv5-2-1]], [[prop:iv5-3-1]] and\n"
    "[[prop:iv5-4-1]] take δ := 𝔛⁻¹ and go through for every larger 𝔛, so each holds for every sufficiently small δ;\n"
    "below, each δ is chosen after the quantities that bound it.")
add("RR19-m4b",
    "(iii) [[prop:iv5-3-1]] (2) at ∂K⁺; its E at ρ_K ∈ [(5/4)δ_r, 2δ_r] is covered by (ii).",
    "(iii) [[prop:iv5-3-1]] (2) at ∂K⁺, with its δ less than δ′/2; its E at ρ_K ∈ [(5/4)δ_r, 2δ_r], ρ_sf ≤ 2δ, is\n"
    "covered by (ii).")
add("RR19-m4c",
    "(vii) [[prop:iv5-2-1]] (2) at r_c; its E at |r − r_c| ∈ [55/50, 60/50]r_c e^(1/2)/v is covered by (iv) and (vi).",
    "(vii) [[prop:iv5-2-1]] (2) at r_c, with its δ less than 1/(3t_2) for the t_2 of (iv) and of (vi); its E at\n"
    "|r − r_c| ∈ [55/50, 60/50]r_c e^(1/2)/v, ρ_K ≤ 3δ, is covered by (iv) and (vi).")

# RR19-n1: undefined C₀ in the Garding lemma
add("RR19-n1", "‖C₀v‖² + ⟨Rv, v⟩", "‖Θ_ηv‖² + ⟨Rv, v⟩")

# RR19-n2: the removed set of prop:iv5-4-1 (1) must be open
add("RR19-n2",
    "∖ {|s/v − 1| ≤ (5/4)δ_sf, ρ_sf ≤ (5/4)δ}, then for",
    "∖ {|s/v − 1| < (5/4)δ_sf, ρ_sf < (5/4)δ}, then for")

# RR19-n3: the causal past is compact only in {t ≥ 0}
add("RR19-n3",
    "with support in the causal past of supp φ. That set is\n"
    "compact, since t decreases and |dr/dt| is bounded along causal curves. It is disjoint from Σ^♯: along past-directed\n"
    "causal curves r increases inside {r ≤ r̂} ([[lem:iv5-0-3]] (c)), so r stays above min(min_(supp φ) r, r̂). Pairing the",
    "with support in the causal past of supp φ. Its part in\n"
    "{t ≥ 0} is compact, since t decreases and |dr/dt| is bounded along causal curves. It is disjoint from Σ^♯: along\n"
    "past-directed causal curves r increases inside {r ≤ r̂} ([[lem:iv5-0-3]] (c)), so r stays above\n"
    "min(min_(supp φ) r, r̂). Pairing the")

text = open(src, encoding="utf-8").read()
ok = True
cur = text
for p in P:
    n = text.count(p["old"])
    if n != 1:
        print(p["id"], "old occurs", n, "times in the file as read")
        ok = False
    cur = cur.replace(p["old"], p["new"], 1)
    for ln in p["new"].split("\n"):
        if len(ln) > 120:
            print(p["id"], "new line too long:", len(ln), ln)
            ok = False
# check that the patched lines in context are within 120 characters
for i, ln in enumerate(cur.split("\n"), 1):
    if len(ln) > 120 and ln not in text.split("\n"):
        print("patched file line", i, "length", len(ln), ":", ln)
        ok = False
for bad in ["`", ".py", "\\(", "\\frac"]:
    for p in P:
        if bad in p["new"]:
            print(p["id"], "contains", bad)
            ok = False
json.dump(P, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(P), "patches;", "ALL OK" if ok else "FAIL")
