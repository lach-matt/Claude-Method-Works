"""Write RR05/patches.final.json and RR15/patches.final.json for the R2-F second reading.
Referee patches kept as they are are copied from each unit's patches.json by index; the rest are written here."""
import json, os
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
F12 = '21-s02-spectral-high.md'
r05 = json.load(open(os.path.join(S, 'RR05/patches.json'), encoding='utf-8'))
r15 = json.load(open(os.path.join(S, 'RR15/patches.json'), encoding='utf-8'))
ids05 = [p['id'] for p in r05]
assert ids05 == ['RR05-m1'] * 3 + ['RR05-m2'] + ['RR05-m3'] * 2 + ['RR05-m4'] + ['RR05-n1'] * 2 + ['RR05-n2'], ids05
final05 = r05[0:3] + [
    {"id": "RR05-m2", "file": F12,
     "old": "(3) (Invertibility.) There is C_0 such that P̂(σ) : 𝒳_σ → 𝒴_σ ([[thm:i-a-7-2]]) is invertible for every σ with\n"
            "Im σ ≥ 0 and |σ| ≥ C_0, the orders at σ being those of (1) or (2) read at h = |Re σ|⁻¹, resp. h = |σ|⁻¹\n"
            "([[sec:i-b-8-4]]).",
     "new": "(3) (Invertibility.) Fix ν′ ∈ (0, √3/2] in (2). There is C_0 such that P̂(σ) : 𝒳_σ → 𝒴_σ ([[thm:i-a-7-2]]) is\n"
            "invertible for every σ with Im σ ≥ 0 and |σ| ≥ C_0, the orders at σ being those of (1) read at h = |Re σ|⁻¹ if\n"
            "Im σ < ν′|σ|, and those of (2) read at h = |σ|⁻¹ otherwise ([[sec:i-b-8-4]])."},
    {"id": "RR05-m2", "file": F12,
     "old": "*Proof of [[thm:i-b-1-3]] (3).* Let σ with Im σ ≥ 0 and |σ| ≥ C_0. If Im σ ≥ ν′|σ|, put h := |σ|⁻¹ and z := hσ,",
     "new": "*Proof of [[thm:i-b-1-3]] (3).* As ν′ ≤ √3/2, √(1 − ν′²) ≥ ½. Let σ with Im σ ≥ 0 and |σ| ≥ C_0.\n"
            "If Im σ ≥ ν′|σ|, put h := |σ|⁻¹ and z := hσ,"},
    {"id": "RR05-m3", "file": F12,
     "old": "Let γ_− < β < γ_+ < β′. There is h_0 such that for",
     "new": "Let γ_− < β < β′ with β′ > γ_+. There is h_0 such that for"},
] + r05[6:10] + [
    {"id": "RR05-r2-1", "file": "70-resolvent-bounds.md",
     "old": "where ν′ ∈ (0, 1) is the constant of [[thm:i-b-1-3]] (2) used in",
     "new": "where ν′ ∈ (0, √3/2] is the constant of [[thm:i-b-1-3]] (2) used in"},
    {"id": "RR05-r2-2", "file": F12,
     "old": "dimension 4 + 1 in three points. The regularity order is constant ([[rem:i-a-1-1]]).",
     "new": "dimension 4 + 1 in four points. Part (1) takes ν ≤ √3, so that z stays in the family of [[sec:i-b-1-3]].\n"
            "The regularity order is constant ([[rem:i-a-1-1]])."},
]
assert [p['id'] for p in r15] == ['RR15-m1', 'RR15-n1']
final15 = [
    {"id": "RR15-m1", "file": "30-s11-myers-perry.md",
     "old": "ρ₀ ↦ ρ₀(1 + ρ₀T_m)⁻¹, ρ_+ ↦ ρ_+(1 − ρ_+T_m)⁻¹,\n"
            "ρ_K = t₀⁻¹ ↦ ρ_K(1 − ρ_KT_m)⁻¹, τ ↦ τ − ρT_m, and near ι⁺ ∩ K⁺, ρ_K = |x|/t₀ ↦ ρ_K(1 − ρ_+ρ_KT_m)⁻¹, the other\n"
            "coordinates fixed; each factor is 1 + O(ρ) or 1 + O(ρ_K) with ρ ∈ ρ₀ρ_Iρ_+C^∞. So the defining functions are multiplied",
     "new": "ρ₀ ↦ ρ₀(1 + ρ₀T_m)⁻¹ and\n"
            "ρ_I ↦ ρ_I(1 + ρ₀T_m) near I₀ ∩ ℐ⁺, ρ_+ ↦ ρ_+(1 − ρ_+T_m)⁻¹ and ρ_I ↦ ρ_I(1 − ρ_+T_m) near ℐ⁺ ∩ ι⁺,\n"
            "v ↦ v − ρ_+T_m near the interior of ι⁺, ρ_K = t₀⁻¹ ↦ ρ_K(1 − ρ_KT_m)⁻¹, τ ↦ τ − ρT_m, and near ι⁺ ∩ K⁺,\n"
            "ρ_K = |x|/t₀ ↦ ρ_K(1 − ρ_+ρ_KT_m)⁻¹, the other coordinates fixed; each factor is 1 + O(ρ) or 1 + O(ρ_K) with\n"
            "ρ ∈ ρ₀ρ_Iρ_+C^∞. So the defining functions are multiplied"},
    r15[1],
]
for u, fl in (('RR05', final05), ('RR15', final15)):
    with open(os.path.join(S, u, 'patches.final.json'), 'w', encoding='utf-8') as f:
        json.dump(fl, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(u, len(fl), 'patches written')
