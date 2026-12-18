#!/usr/bin/env python3
"""RR05: build patches.json and check that each old string occurs exactly once in the chapter snapshot,
that every new line is at most 120 characters, and that no backtick appears. Run from RR05/checks/:
    python3 make_patches.py [path/to/21-s02-spectral-high.md]
"""
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'ch21.snapshot.md')
text = open(src, encoding='utf-8').read()
F = "21-s02-spectral-high.md"
P = [
 ("RR05-m1",
  "(1) (High-energy estimates, I.) For ν ≥ 0 there are C, h_0 > 0 such that for z ∈ z_0 + i[0, ν] and h ∈ (0, h_0),",
  "(1) (High-energy estimates, I.) For ν ∈ [0, √3] (so that |z| ≤ 2) there are C, h_0 > 0 such that for\n"
  "z ∈ z_0 + i[0, ν] and h ∈ (0, h_0),"),
 ("RR05-m1",
  "(b) For ν ≥ ν_1, [[eq:i-b-8-1]] holds for z ∈ z_0 + i[ν_1, ν] with δ = 0.",
  "(b) For ν ∈ [ν_1, √3], [[eq:i-b-8-1]] holds for z ∈ z_0 + i[ν_1, ν] with δ = 0."),
 ("RR05-m1",
  "Let z_0 ∈ {1, −1}, ν_1 > 0 and Z_in := z_0 + i[0, ν_1]. Let\n𝗋, 𝖻 be constant near R_(z_0,in),",
  "Let z_0 ∈ {1, −1}, ν_1 ∈ (0, √3] and Z_in := z_0 + i[0, ν_1].\nLet 𝗋, 𝖻 be constant near R_(z_0,in),"),
 ("RR05-m2",
  "*Proof of [[thm:i-b-1-3]] (3).* Let σ with Im σ ≥ 0 and |σ| ≥ C_0.",
  "*Proof of [[thm:i-b-1-3]] (3).* Fix ν′ ∈ (0, √3/2] in part (2), so that √(1 − ν′²) ≥ ½; the case split\n"
  "below and h in (5) use this ν′. Let σ with Im σ ≥ 0 and |σ| ≥ C_0."),
 ("RR05-m3",
  "Consequently, for every ϵ > 0 and z ∈ z_0 + i[h(γ_− + ϵ), h(γ_+ + ϵ)],",
  "Consequently, for every ϵ ∈ (0, γ_+ − γ_−) and z ∈ z_0 + i[h(γ_− + ϵ), h(γ_+ + ϵ)],"),
 ("RR05-m3",
  "*Proof.* For Im z ≥ h(γ_+ + ϵ) this is [[eq:i-b-6-4]], with δ = 0;",
  "*Proof.* As δ_Γ is non-increasing, the estimate for some ϵ gives it for every larger ϵ, so we may take\n"
  "ϵ < γ_+ − γ_−. For Im z ≥ h(γ_+ + ϵ) this is [[eq:i-b-6-4]], with δ = 0;"),
 ("RR05-m4",
  "**Lemma {#lem:i-b-6-9}** (Direction of propagation.) Let 𝐏″ be P′ − iz_0Q̃ (or its adjoint, with forward replaced by\n"
  "backward) with ‖(𝐏″)⁻¹‖ ≤ Ch⁻¹. Let X ∈ Ψ^0 be microsupported in a compact K_X ⊂ T*X̃°, and let ϖ ∉ K_X not lie in the",
  "**Lemma {#lem:i-b-6-9}** (Direction of propagation.) Let 𝐏″ be P′ − iz_0Q̃ or its adjoint, V being the field\n"
  "of [[sec:i-b-6-1]] for 𝐏″ (the past field for the adjoint), with ‖(𝐏″)⁻¹‖ ≤ Ch⁻¹. Let X ∈ Ψ^0 be microsupported\n"
  "in a compact K_X ⊂ T*X̃°, and let ϖ ∉ K_X not lie in the"),
 ("RR05-n1",
  "change by the same scalar and, for P_Q, by O(Im z) more.",
  "change by the same scalar up to O(Im z)."),
 ("RR05-n1",
  "h⁻¹ Op_h(Im G_z), a scalar, and X(z) − X(z_0) = O(Im z) in Ψ^(−∞).",
  "h⁻¹ Op_h(Im G_z), a scalar, plus (Im z)(Re_h T − h⁻¹Op_h(τ_1)), which is O(Im z) and of order 0, and\n"
  "X(z) − X(z_0) = O(Im z) in Ψ^(−∞)."),
 ("RR05-n2",
  "The two arguments by contradiction\n"
  "([[prop:i-b-6-4]] and the absorption in part (a) of the proof of [[prop:i-b-6-7]]) are run with sequences",
  "The argument by contradiction\n"
  "of [[prop:i-b-6-4]], on which part (a) of the proof of [[prop:i-b-6-7]] rests, is run with sequences"),
]
out, ok = [], True
for pid, old, new in P:
    n = text.count(old)
    long_lines = [l for l in new.split('\n') if len(l) > 120]
    if n != 1 or long_lines or '`' in new:
        ok = False
        print("PROBLEM", pid, "count", n, "long", long_lines)
    out.append({"id": pid, "file": F, "old": old, "new": new})
# the patches must not overlap: apply in sequence and check each old still occurs once
t = text
for p in out:
    if t.count(p["old"]) != 1:
        ok = False; print("OVERLAP", p["id"])
    t = t.replace(p["old"], p["new"])
# resulting lines touched stay <= 121 characters (house style)
for p in out:
    for l in t.split('\n'):
        if p["new"].split('\n')[-1] and l.startswith(p["new"].split('\n')[-1][:40]) and len(l) > 121:
            ok = False; print("LONG RESULT LINE", p["id"], len(l))
json.dump(out, open(os.path.join(here, '..', 'patches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("patches:", len(out), "all checks", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
