"""RR31: build patches.json and check each old string occurs exactly once and every new line is <= 120 characters.

Usage: python3 c5_build_patches.py CHAPTER_FILE OUT_JSON
"""
import json
import sys

src = open(sys.argv[1], encoding='utf-8').read()

patches = [
    {
        "id": "RR31-m1",
        "file": "45-s26-exterior.md",
        "old": ("Summing over j, the last sum is absorbed for c small. This gives [[eq:iv-3-2]] at k + 1. The statement on\n"
                "{x_I ≥ c/2} holds as 𝒱_(e,b) = 𝒱_b there, so [[eq:iv-3-2]] gives one b-derivative more. ∎"),
        "new": ("Summing over j, the last sum is absorbed for c small. This gives [[eq:iv-3-2]] at k + 1.\n"
                "\n"
                "*Every c < c_♯.* The absorptions ask c ≤ c_k, with c_k > 0 depending on k, α₀ and α_I (at k = 0 through\n"
                "the constant of the bulk term). For c_k < c < c_♯, solve first on Ω ∩ {x_I > c_k/2}, which lies away from\n"
                "ℐ⁺ and so near I₀ inside a set {τ ≤ 1 − δ}, δ depending on c_k: there [[prop:iv-4-1]], whose higher\n"
                "orders use the weight e^(−Λτ) and no smallness of the domain, and the standard estimate on compact sets\n"
                "give the estimate with H^(k+1)_b on the left. Then solve on Ω ∩ {x_I < c_k} by the case\n"
                "c ≤ c_k, with Σ_in replaced by (Σ_in ∩ {x_I < c_k}) ∪ (Ω ∩ x_I⁻¹(c_k)), spacelike by [[eq:iv-3-1]], the\n"
                "data there entering as sources as in [[rem:iv-4-2]]; on the overlap the weights are equivalent. This gives\n"
                "[[eq:iv-3-2]] for every c < c_♯, with C depending on c. The statement on\n"
                "{x_I ≥ c/2} holds as 𝒱_(e,b) = 𝒱_b there, so [[eq:iv-3-2]] gives one b-derivative more. ∎"),
    },
    {
        "id": "RR31-m1",
        "file": "45-s26-exterior.md",
        "old": "[[eq:iv1-2-1]]. At m = 3 the constant depends on ‖h‖_(H⁸) ([Hin23a, (3.54)]). ∎",
        "new": ("[[eq:iv1-2-1]] for x_I below a bound depending on m, k, α₀ and α_I; on the rest of Ω the estimate near the\n"
                "interior of I₀ for the system, in the tame form of the proof of [[lem:iv2-2-2]], and the gluing of\n"
                "[[rem:iv-4-2]] give it, as in the last step of the proof of [[prop:iv-3-1]], for every Ω of [[sec:iv-3]].\n"
                "At m = 3 the constant depends on ‖h‖_(H⁸) ([Hin23a, (3.54)]). ∎"),
    },
    {
        "id": "RR31-m2",
        "file": "45-s26-exterior.md",
        "old": ("α′ ∉ 3/2 + σ_Υ and α′ ∉ Re π₁ℰ₀ (which is not needed if α′ = ℓ_I, by the hypotheses). So"),
        "new": ("α′ ∉ 3/2 + σ_Υ and α′ ∉ Re π₁ℰ₀. If α′ = ℓ_I, the first holds by the hypotheses, but the second is not\n"
                "among them: if ℓ_I ∈ Re π₁ℰ₀, run this step with ℓ_I + δ in place of ℓ_I, δ > 0 so small that ℓ_I + δ still\n"
                "satisfies the strict hypotheses on ℓ_I and avoids 3/2 + σ_Υ and Re π₁ℰ₀; the class at the weight ℓ_I + δ lies\n"
                "in that at ℓ_I ([[def:s11-b-analysis]] (5)), and the count of repetitions below has ℓ_I + δ in place of ℓ_I. So"),
    },
    {
        "id": "RR31-n1",
        "file": "45-s26-exterior.md",
        "old": ("[[prop:iv-3-1]] removes; and the contribution of L̃_g, whose coefficients are O(c^(γ′)) on {x_I < c} for every\n"
                "γ′ < min(2 min Re ℱ − 2, 2ℓ_I − 2) by the smallness in [[prop:iv1-1-2]], and which is absorbed for c small, as in\n"
                "[[prop:iv-3-1]]."),
        "new": ("[[prop:iv-3-1]] removes; and the contribution of L̃_g, whose coefficients are O(c^(γ′)) on {x_I < c} for every\n"
                "γ′ < min(1, 2 min Re ℱ − 2, 2ℓ_I − 2) (the 1 from the part in x_IC^∞, the rest by the smallness in\n"
                "[[prop:iv1-1-2]]), and which is absorbed for c small, as in [[prop:iv-3-1]]."),
    },
]

ok = True
for p in patches:
    n = src.count(p["old"])
    long_lines = [l for l in p["new"].split("\n") if len(l) > 120]
    print(p["id"], "occurrences of old:", n, " new lines > 120:", [len(l) for l in long_lines])
    ok = ok and n == 1 and not long_lines
# the patches must not overlap
spans = sorted((src.index(p["old"]), src.index(p["old"]) + len(p["old"]), p["id"]) for p in patches)
for (a0, a1, i), (b0, b1, j) in zip(spans, spans[1:]):
    if a1 > b0:
        ok = False
        print("overlap", i, j)
patched = src
for p in patches:
    patched = patched.replace(p["old"], p["new"])
print("max line length after all patches:", max(len(l) for l in patched.split("\n")))
print("all ok:", ok)
json.dump(patches, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
