"""Builds W-RR12/patches.json from the current chapter text (old strings copied from the file, so they match
exactly), and reports the length of every line of each new text.  Not a mathematical check."""
import json
import os

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
F = '27-s08-iota-normal.md'
OUT = '/tmp/claude-0/s/973586964190/scratchpad/fullread/W-RR12/patches.json'
T = open(os.path.join(P, F), encoding='utf-8').read()
L = T.split('\n')


def lines(a, b):
    """lines a..b (1-based, inclusive), joined."""
    return '\n'.join(L[a - 1:b])


patches = []

# 1. The orders paragraph: what admissibility gives is the sign on the characteristic set.
old1 = 'is non-increasing along the future flow over sf, constant near the radial sets [[eq:ii-f-1-14]], and'
new1 = ('is non-increasing along the future flow on the characteristic set of G_(ι,±1) over sf (off it nothing is\n'
        'assumed), constant near the radial sets [[eq:ii-f-1-14]], and')
patches.append(('W-RR12-1', old1, new1))

# 2. prop:ii-f-2-5, the hypothesis.
old2 = 'Let U_0 be a neighbourhood of γ([−T, 0]) on which ς𝖧_z𝖻 ≤ 0 for z ∈ Z. Suppose Im 𝐏 ='
new2 = ('Let U_0 ⊂ 𝒫_ι be a neighbourhood of\n'
        'γ([−T, 0]) with compact closure at finite frequencies on which, for z ∈ Z, the *monotonicity condition*\n'
        '\n'
        '    ς𝖧_z𝖻 ≤ g_z Re(λ_zw_𝐦⁻¹𝐠_z) + ℓr_z\n'
        '\n'
        'holds, where 𝐠_z is the principal symbol of 𝐏, λ_z ∈ ℂ, g_z and r_z are real and smooth near Ū_0, all continuous\n'
        'in z, and ℓ is as below; r_z = 0 unless |ℓ| ≤ Ch, or (B) holds with M̃ scalar, Ū_0 lies over a compact subset of\n'
        '(ι⁺)° and r_z = Σ_(j,k) c_jM̃_(jk) Im σ(W_k) with c_j real, smooth near Ū_0 and continuous in z. (For g_z = r_z = 0\n'
        'the condition is ς𝖧_z𝖻 ≤ 0.) Suppose Im 𝐏 =')
patches.append(('W-RR12-2', old2, new2))

# 3. prop:ii-f-2-5, the proof.
old3 = 'The\nmonotonicity is needed for 𝖻 only, the weights being constant (D7). ∎'
new3 = ('The\n'
        'monotonicity is needed for 𝖻 only, the weights being constant (D7). It enters through the term\n'
        '2(ς𝖧_z𝖻) log ρ_sf⁻¹ of the factor multiplying w_(2𝐨)φ² in the principal symbol of ςC. Write ς𝖧_z𝖻 = f_z +\n'
        'g_z Re(λ_zw_𝐦⁻¹𝐠_z) + ℓr_z, so that f_z ≤ 0 on U_0, and let χ̃ and U_1 be as in the proof of [[prop:i-b-4-5]].\n'
        '(1) f_z is smooth near 𝒫_ι and ≤ 0 on U_0 ⊂ {ρ_sf = 0}, so f_z ≤ C_fρ_sf on Ū_1, uniformly in z. As for the decay\n'
        'order in that proof, 2χ̃f_z log ρ_sf⁻¹ = −κ_b + 2χ̃C_fρ_sf log ρ_sf⁻¹ with κ_b := 2χ̃(C_fρ_sf − f_z) log ρ_sf⁻¹ ≥ 0,\n'
        'which satisfies the hypotheses of [[lem:ii-f-2-2]] (e); the last term is bounded (ρ_sf log ρ_sf⁻¹ ≤ e⁻¹) and is\n'
        'part of β. (2) Let q := 2w_(2𝐨)w_𝐦⁻¹φ²g_z log ρ_sf⁻¹, which lies in S^(2𝐨−𝐦+ϵ𝐞) for every ϵ > 0, and T :=\n'
        '½(Op(q)λ_z𝐏 + (Op(q)λ_z𝐏)*). By [[lem:ii-f-2-2]] (b) the principal symbol of T is q Re(λ_z𝐠_z), the part of the\n'
        'term above that comes from g_z, so T enters the decomposition of ςC beside −B*B, with an error of the class of\n'
        'the remainders. Op(q)* maps H^(𝐨−(1−ϵ)𝐞) to H^(−𝐨+𝐦−𝐞), so by [[lem:ii-f-2-2]] (a), (c) and (h), with G elliptic\n'
        'on Ū_0 and ϵ ≤ ½,\n'
        '\n'
        '    ⟨Tu, u⟩ = Re⟨λ_z𝐏u, Op(q)*u⟩ ≤ C‖G𝐏u‖²_(𝐨−𝐦+𝐞) + C‖Gu‖²_(𝐨−½𝐞) + C‖u‖²_(𝐨−K𝐞):\n'
        '\n'
        'the term ‖G𝐏u‖_(𝐨−𝐦+𝐞) of [[eq:ii-f-2-5]] has one 𝐞 to spare, and the logarithm uses ϵ of it. (3) If |ℓ| ≤ Ch,\n'
        'then |2ℓr_z log ρ_sf⁻¹| ≤ 4C|r_z|ρ_sf log ρ_sf⁻¹ (h ≤ 2ρ_sf) is bounded and is part of β. In case (B), Ū_0 lies\n'
        'over a compact subset of (ι⁺)°, where only the sf order matters and w_(𝐦−𝐞) ≍ ρ_sf at finite frequencies. As\n'
        'w_(2𝐨) = w_(𝐦−𝐞)w_𝐤² (D6), the part 2ℓw_(2𝐨)φ²r_z log ρ_sf⁻¹ = 2ℓǎ²Σ_(j,k)d_jM̃_(jk) Im σ(W_k), with d_j :=\n'
        'χ̃w_(𝐦−𝐞)c_j log ρ_sf⁻¹, is the principal symbol of T_r := 2ℓ Re Σ_(j,k)(D_jǍ)*M̃_(jk)W_kǍ, D_j := Op(id_j),\n'
        'which lies in Ψ^(−(1−ϵ)𝐞) there. By the Cauchy–Schwarz inequality for the form M̃ ≥ 0,\n'
        '\n'
        '    ⟨T_ru, u⟩ ≤ ℓΣ_(j,k)⟨M̃_(jk)W_kǍu, W_jǍu⟩ + ℓΣ_(j,k)⟨M̃_(jk)D_kǍu, D_jǍu⟩.\n'
        '\n'
        'The first sum is at most ½⟨F_Bu, u⟩, where F_B := 2ℓǍ(𝒜 − 𝒜_1)Ǎ is the absorbing term of case (B), which enters\n'
        'ςC with the sign − and has ⟨F_Bu, u⟩ ≥ 2ℓΣ_(j,k)⟨M̃_(jk)W_kǍu, W_jǍu⟩ ([[rem:i-b-4-7]] (b)); so ½F_B is left,\n'
        'with its sign. The second sum is ⟨R_Du, u⟩ with R_D ∈ Ψ^(2𝐨−𝐞+2ϵ𝐞), a remainder of the class of\n'
        '[[prop:ii-f-2-3]]. Nothing in (1)–(3) depends on the order, so the iteration (D5) and the chaining are unchanged. ∎')
patches.append(('W-RR12-3', old3, new3))

# 4. lem:ii-f-3-4, step (c).
old4 = lines(962, 966)
assert old4.startswith('(c) *Propagation.*') and old4.endswith('and 𝖻_mid is constant.'), old4[-60:]
new4 = ('(c) *Propagation.* Along curves in Σ_1 ∖ o_sf use [[prop:ii-f-2-5]] for 𝐏 = P, ς = +1: for y ≤ hν_1 with |ℓ| ≤ Ch (the\n'
        'term −yQ_1 in 𝒫_1), for y ∈ [hν_1, ν] with (A), ℓ = y and 𝒜 = Q_1, as q > 0 there. Along o_sf use [[prop:ii-f-2-5]]\n'
        'for 𝐏 = P̃, ς = +1, with (B) for Im z ≥ 0 and |ℓ| ≤ Ch for Im z < 0 ([[lem:ii-f-3-3]], the proof of (R2)), on\n'
        'segments of o_sf over compact subsets of (ι⁺)°. 𝖻_mid is constant. For 𝖻_+, [[eq:ii-f-1-17]] ([[def:ii-c-2-4]] (1)\n'
        'pulled back) gives 𝖧𝖻_+ ≤ 0 on Σ_1 only, 𝖧 being the field of G_(ι,1); the monotonicity condition of\n'
        '[[prop:ii-f-2-5]] holds as follows. Over sf at finite frequencies, G_(ι,1) is in each fibre the linear form −σ(Q_1)\n'
        '(= 2ξ_cħ near F_K, −x_I²ξ near F_I), which is not 0, plus the positive definite form σ(𝒜) ([[lem:ii-f-3-2]] (c)),\n'
        'so its fibre differential vanishes only at its minimum, where G_(ι,1) < 0; so p̂ := w_𝐦⁻¹G_(ι,1) is a defining\n'
        'function of Σ_1 there. For a smooth retraction π of a neighbourhood of Σ_1 onto Σ_1, Hadamard\'s lemma gives\n'
        '𝖧𝖻_+ − (𝖧𝖻_+)∘π = g p̂ with g smooth, and (𝖧𝖻_+)∘π ≤ 0, so 𝖧𝖻_+ ≤ g p̂ near Σ_1. For 𝐏 = P, Re G_(ι,z) = G_(ι,1)\n'
        '(Re z = 1), so 𝖧_z = 𝖧 and the condition holds with g_z = g, λ_z = 1 and r_z = 0. For 𝐏 = P̃ and z = 1 + iy (also\n'
        'for y ∈ [ν, 1] in (e)), Re z⁻¹ − 1 = −yℓ gives Re(z⁻¹G_(ι,z)) = G_(ι,1) − yℓσ(𝒜), so 𝖧_z𝖻_+ = 𝖧𝖻_+ + ℓr_z with\n'
        'r_z := −yw_(𝐦−𝐞)⁻¹H_(σ(𝒜))𝖻_+, and Re(zw_𝐦⁻¹z⁻¹G_(ι,z)) = p̂: the condition holds with g_z = g and λ_z = z. As\n'
        'σ(𝒜) vanishes to second order on o_sf, r_z vanishes there; over a compact subset of (ι⁺)° the symbols Im σ(W_k)\n'
        'of the fields of [[lem:ii-f-3-2]] (c) span the fibre-linear functions (R∂_R and the Z_a span the tangent space, as\n'
        'in [[sec:ii-f-4-1]]) and M̃ is diagonal, scalar and positive, so Hadamard\'s lemma gives r_z = Σ_(j,k)\n'
        'c_jM̃_(jk) Im σ(W_k) with c_j smooth, as (B) requires; for Im z < 0 any r_z is allowed. On o_sf itself 𝖧_z = 𝖧 =\n'
        '2R∂_R, the same flow as at z = 1.')
patches.append(('W-RR12-4', old4, new4))

# 5. lem:ii-f-3-4, step (e): point back to (c).
old5 = ('set, [[prop:ii-f-2-5]] for P̃ with (B) along o_sf, (R2) at R_(ℐ⁺,out), and the elliptic estimate elsewhere, '
        'uniformly')
new5 = ('set, [[prop:ii-f-2-5]] for P̃ with (B) along o_sf (its monotonicity condition as in (c)), (R2) at R_(ℐ⁺,out),\n'
        'and the elliptic estimate elsewhere, uniformly')
patches.append(('W-RR12-5', old5, new5))

# 6. The adjoint in the proof of prop:ii-f-3-1.
old6 = ('the dual sf order −𝖻 − 1 is non-increasing\n'
        'along −𝖧. So the assembly runs backwards: from R_(ℐ⁺,out) (now a source), along o_sf and Σ_1 ∖ o_sf backwards, to')
new6 = ('the dual sf order −𝖻 − 1\n'
        'meets the monotonicity condition of [[prop:ii-f-2-5]] for ς = −1 with the g_z and r_z of (c) in the proof of\n'
        '[[lem:ii-f-3-4]] and with λ_z replaced by its conjugate, as −𝖧_z(−𝖻 − 1) = 𝖧_z𝖻 and the principal symbol of 𝐏* is\n'
        'the conjugate of that of 𝐏. So the assembly runs backwards: from R_(ℐ⁺,out) (now a source), along o_sf and\n'
        'Σ_1 ∖ o_sf backwards, to')
patches.append(('W-RR12-6', old6, new6))

out = []
for pid, old, new in patches:
    n = T.count(old)
    i = T.index(old)
    a = T.rfind('\n', 0, i) + 1
    j = i + len(old)
    b = T.find('\n', j)
    seg = T[a:i] + new + T[j:b]
    ls = [len(x) for x in seg.split('\n')]
    print(pid, 'occurrences', n, 'max line', max(ls), [x for x in ls if x > 120])
    out.append({'id': pid, 'file': F, 'old': old, 'new': new})
json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', OUT)
