"""Builds patches.json for RR22 and checks each old string occurs once and new lines are <= 120 chars."""
import json, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/35-s16-iota-plus.md'
F = '35-s16-iota-plus.md'
t = open(P, encoding='utf-8').read()
L = t.split('\n')
def ln(n): return L[n - 1]
patches = []
def add(pid, old, new):
    patches.append({'id': pid, 'file': F, 'old': old, 'new': new})

# m1 (a): the statement of lem:iii-g-4-2
add('RR22-m1a',
    '0 ≤ ψ ≤ 1, equal to 1 on a neighbourhood of 𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)), which is compact; and g ∈ C^∞(ℝ)\n'
    'non-increasing with g = 1 on (−∞, −¼] and g = 0 on [−⅛, ∞). Here ξ̃, |η|² and the functions below are defined in the\n'
    'frame of N_sf over {v < 4}, pulled back to the frame of P on {½ ≤ R ≤ 1} by the fibre translation of\n',
    '0 ≤ ψ ≤ 1, equal to 1 on a neighbourhood of 𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)) ∩ {v ≥ −½}, which is compact; and\n'
    'g ∈ C^∞(ℝ) non-increasing with g = 1 on (−∞, −¼] and g = 0 on [−⅛, ∞). Here ξ̃, |η|² and the functions below are\n'
    'defined in the frame of N_sf over {v < 4}, pulled back to the frame of P on {½ ≤ R ≤ 1} by the fibre translation of\n')
# m1 (b): compactness of C
add('RR22-m1b',
    'Over {v ≤ 0}, f_1 ≠ 0 excludes Σ_+ (there a ≤ 0, so ξ̃ ≥ 0)',
    'Over {−½ ≤ v ≤ 0}, f_1 ≠ 0 excludes Σ_+ (there a ≤ 0, so ξ̃ ≥ 0)')
# m1 (c): the factor g
old_c = ('below. Near fibre infinity Φ = 0 (ψ = 0), and on a neighbourhood of Σ_+ ∩ {v ≤ 0}, Φ = 0 (ξ̃ ≥ 0 there, so f_1 = 0 on\n'
         '{ξ̃ > −δ′}); there 𝖻 = b_out + (b_in − b_out)g(v) is non-increasing in v. On a neighbourhood of Σ_− over\n'
         '{−¼ < v < −⅛}, H_pv > 0 ([[lem:iii-g-4-1]] (c)), and\n')
new_c = ('below. Near fibre infinity Φ = 0 (ψ = 0), and on a neighbourhood of Σ_+ ∩ {−½ ≤ v ≤ 0}, Φ = 0 (ξ̃ ≥ 0 there, so\n'
         'f_1 = 0 on {ξ̃ > −δ′}); there 𝖻 = b_out + (b_in − b_out)g(v) is non-increasing in v, and over {v < −½}, 𝖻 = b_in.\n'
         'On a neighbourhood of Σ_− over {−¼ < v < −⅛}, H_pv > 0 ([[lem:iii-g-4-1]] (c)), and\n')
add('RR22-m1c', old_c, new_c)
# m1 (d): monotonicity of Phi
old_d = '\n'.join(L[783:792]) + '\n'
assert old_d.startswith('*Monotonicity of Φ.*') and old_d.endswith('neighbourhood of Σ the first term is ≤ 0.\n'), old_d
new_d = ('*Monotonicity of Φ.* Only Σ over {v > −½} matters, as 𝖻 = b_in over {v ≤ −¼}. H_pΦ = ψf_2f_1′(ξ̃)H_pξ̃ +\n'
         'f_1f_2H_pψ, as H_p|η|² = 0 identically on {v < 4} ([[lem:iii-g-4-1]] (b)) and, in the cone region,\n'
         '{G_(ι,1), R²|η_cħ|²} = {v²p, |η|²} = 0 likewise. The second term vanishes on a neighbourhood of Σ ∩ {v > −½}:\n'
         'supp dψ ∩ supp(f_1(ξ̃)f_2(|η|²)) is compact, as ψ has compact support, and does not meet Σ ∩ {v ≥ −½}, as ψ = 1\n'
         'near 𝒞. For the first, f_1′ ≤ 0, and H_pξ̃ > 0 on 𝒞′ := Σ ∩ supp f_1′(ξ̃) ∩ supp f_2(|η|²) ∩ {v ≥ −½}, a compact\n'
         'set: over {v < 4} by [[lem:iii-g-4-1]] (b), as η ≠ 0 on 𝒞′ (there ξ̃ ∈ [−2 + δ′, −δ′], while ξ̃ ∈ {−2, 0} where\n'
         'η = 0); over the cone region by [[lem:iii-g-4-1]] (e), as −ξ_cħ = −ξ̃/(1 + 2R) ≥ δ′/(1 + 2R) and ξ̃ + 2 ≥ δ′, so\n'
         '𝖧ξ̃ ≥ 2δ′²/(1 + 2R). By continuity H_pξ̃ > 0 on a neighbourhood O′ of 𝒞′. The compact set\n'
         '(supp ψ ∩ supp f_1′(ξ̃) ∩ supp f_2(|η|²) ∩ {v ≥ −½}) ∖ O′ does not meet Σ, so on a neighbourhood of Σ ∩ {v > −½}\n'
         'the first term is ≤ 0.\n')
add('RR22-m1d', old_d, new_d)
# n1
add('RR22-n1',
    '𝖧v ≤ −c(v_0) < 0 on {v ≤ v_0}, v_0 < 0, so v reaches every value in (−2, v_0). ∎',
    '𝖧v ≤ −c(v_1, v_0) < 0 on {v_1 ≤ v ≤ v_0}, −2 < v_1 < v_0 < 0, so v reaches every value in (−2, v_0). ∎')
# n2
add('RR22-n2',
    'smaller than the distance from ν_0 to\n3/2 + σ_S + ℕ_0, and let |ν − ν_0| < r/2.',
    'smaller than the distance from ν_0 to\nΛ_0, and let |ν − ν_0| < r/2.')
# n3
add('RR22-n3',
    '*Proof.* Under the dilations (t_*, x) ↦ (st_*, sx), t_*^(k−i)h̆^i has leading degree k − μ for every i (for s1,\n',
    '*Proof.* Under the dilations (t_*, x) ↦ (st_*, sx), acting on coefficients, a term t_*^jρ^aφ(ω) has degree j − a\n'
    '(the opposite sign to the degree μ − i in ρ used above), so t_*^(k−i)h̆^i has leading degree k − μ for every i (for s1,\n')
# n4
add('RR22-n4',
    'a = 1 − vt → 0 (the branch near t = 1/(v + 2) lies over v < 0 backwards, by the sign of H_pv there, and is the\n'
    'incoming part); in the rescaled coordinates (ρ_∞, v, η̂) = (t⁻¹, v, η/t) → (0, 0, 0), that is to ∂ℛ_−. The turning\n'
    'point is unique: at a critical point of v over {v > 0}, ξ = −w/(w² − 1), so (v + 1)ξ + 1 = −1/(w² − 1),\n',
    'a = 1 − vt → 0 (the branch through t = (1 + L²)/2 at v = 0 lies over v < 0 backwards, by the sign of H_pv there,\n'
    'and is the incoming part); in the rescaled coordinates (ρ_∞, v, η̂) = (t⁻¹, v, η/t) → (0, 0, 0), that is to ∂ℛ_−.\n'
    'The turning point is unique: at a critical point of v over {v > 0}, ξ = −w/(w² − 1), so (v + 1)ξ + 1 = −1/(w² − 1),\n')

bad = 0
for p in patches:
    n = t.count(p['old'])
    i = t.index(p['old']); a = t.rfind('\n', 0, i) + 1
    j = i + len(p['old']); b = t.find('\n', j); b = len(t) if b < 0 else b
    seg = t[a:i] + p['new'] + t[j:b]
    long = [len(x) for x in seg.split('\n') if len(x) > 120]
    print(p['id'], 'occ', n, 'long', long)
    bad += (n != 1) or bool(long)
json.dump(patches, open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR22/patches.json', 'w'), ensure_ascii=False, indent=1)
print('bad', bad)
