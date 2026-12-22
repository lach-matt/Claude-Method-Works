#!/usr/bin/env python3
"""Write patches.json for RR17 and check: each old occurs exactly once in the chapter; no new line exceeds 120 chars."""
import json, sys
CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/32-s13-gauge-potential.md'
F = 'research/warp-drive/paper/reader/chapters/32-s13-gauge-potential.md'
P = [
 ("RR17-M1", "with ϑ_ℋ = 1 ([[lem:iii-d-5-1]]), (G)", "with ϑ_ℋ < 2 ([[lem:iii-d-5-1]]), (G)"),
 ("RR17-M1",
  "𝒳_σ → 𝒴_σ when σ ≠ 0, and when σ = 0 as a map 𝒳_0 → 𝒴_0 for every s > 3/2 and every α with\n"
  "α + 2 ∈ (0, ι^Υ_(s1,2)). In particular (□^Υ_b)^(0) has trivial kernel on 𝒜^ϵ(X̄; E) for every ϵ > 0.",
  "𝒳_σ → 𝒴_σ when σ ≠ 0, and when σ = 0 as a map 𝒳_0 → 𝒴_0 for every s > ½ + ϑ_ℋ, ϑ_ℋ the threshold quantity\n"
  "of (□^Υ_b)^(·) (1 at b_0, [[lem:iii-d-5-1]]), and every α with α + 2 ∈ (0, ι^Υ_(s1,2)). In particular\n"
  "(□^Υ_b)^(0) has trivial kernel on 𝒜^ϵ(X̄; E) for every ϵ > 0."),
 ("RR17-M1", "hence for all s > 3/2 and all α", "hence for all s > ½ + ϑ_ℋ and all α"),
 ("RR17-M1", "(1) For s > 3/2 and α ∈ (0, ι^Υ_(s1,2)),",
  "(1) For s > ½ + ϑ_ℋ (as in [[prop:iii-d1-4-1]]) and α ∈ (0, ι^Υ_(s1,2)),"),
 ("RR17-M1", "The threshold is 3/2 for every γ_(Υ,H) ([[lem:iii-d-5-1]]).",
  "At b_0 the threshold is 3/2 for every γ_(Υ,H) ([[lem:iii-d-5-1]])."),
 ("RR17-M1", "for every s > 3/2 and every weight in the gap", "for every s > ½ + ϑ_ℋ and every weight in the gap"),
 ("RR17-m1",
  "H̄_b^(∞,α″) for every α″ < 2 ([[lem:iii-d1-5-1]]), so that (δ*_(g_b))^(0) of it is O(ρ^(α″+1)), α″ ∈ (1, 2). So, in",
  "H̄_b^(∞,α−1) ([[lem:iii-d1-5-1]]; α − 1 ∈ (1, 2) lies in the gap), so that (δ*_(g_b))^(0) of it is O(ρ^α).\nSo, in"),
 ("RR17-n1",
  "[[lem:iii-a-1-4]] is stated for scalar operators; its proof uses A only through the\n"
  "meromorphy of N(A, ι)⁻¹ with bounds on vertical strips, which hold for the matrix-valued indicial family\n"
  "[[eq:i-c-1-3]] by [[lem:i-c-2-4]]; so it applies verbatim on E. The same holds for [[lem:iii-a-1-5]]. ∎",
  "[[lem:iii-a-1-4]] is stated for ℂ^(N_E)-valued b-operators\n"
  "([[sec:iii-a-1-1]]), and A is elliptic in that sense, its principal symbol near ∂X being a scalar one times the\n"
  "identity; so it applies on E, and so does [[lem:iii-a-1-5]]. ∎"),
 ("RR17-n1",
  "[[lem:iii-a-1-5]] (formal solutions; on the\n"
  "bundle, by the argument given for [[lem:iii-a-1-4]] in the proof of [[lem:iii-d1-5-1]]) with β = 3 gives u_1 ∈ 𝒜^(ℰ_1)",
  "[[lem:iii-a-1-5]] (formal solutions, for\n"
  "ℂ^(N_E)-valued b-operators, [[sec:iii-a-1-1]]) with β = 3 gives u_1 ∈ 𝒜^(ℰ_1)"),
 ("RR17-n2", "rotations, where Kerr has three.", "rotations, where Schwarzschild has three."),
 ("RR17-n3", "g − ḡ = m_0ρ²dt² + m_0ρ²(1 − m_0ρ²)⁻¹dr² for ḡ := −dt² + dr² + r²g_𝕊",
  "g − η = m_0ρ²dt² + m_0ρ²(1 − m_0ρ²)⁻¹dr² for η := −dt² + dr² + r²g_𝕊"),
 ("RR17-n3", "and g − ḡ = (1 − f)dt² + (f⁻¹ − 1)dr². ∎", "and g − η = (1 − f)dt² + (f⁻¹ − 1)dr². ∎"),
]
P += [tuple(x) for x in json.load(open(sys.argv[1]))] if len(sys.argv) > 1 else []
text = open(CH, encoding='utf-8').read()
ok = True
new = text
for pid, old, nw in P:
    c = text.count(old)
    if c != 1:
        print('COUNT', c, pid, old[:60]); ok = False
    new = new.replace(old, nw, 1)
for ln in new.split('\n'):
    if len(ln) > 121:
        print('LONG', len(ln), ln[:80]); ok = False
for pid, old, nw in P:
    for ln in nw.split('\n'):
        if len(ln) > 120:
            print('NEWLONG', pid, len(ln), ln[:60]); ok = False
out = [{"id": pid, "file": F, "old": old, "new": nw} for pid, old, nw in P]
json.dump(out, open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR17/patches.json', 'w'), ensure_ascii=False, indent=1)
print('patches:', len(out), 'OK' if ok else 'PROBLEMS')
