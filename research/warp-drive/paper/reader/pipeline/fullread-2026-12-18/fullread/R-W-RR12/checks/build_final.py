"""Builds R-W-RR12/patches.final.json: the W-RR12 set with the reader's changes (W-RR12-1, -2, -3 amended, ids kept)
and the reader's new patches (RW12-s01-1..3 in Chapter 11's file, RW12-s02-1 in Chapter 12's file)."""
import json, os

S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
W = json.load(open(os.path.join(S, 'W-RR12/patches.json'), encoding='utf-8'))
by = {p['id']: p for p in W}


def amend(pid, old, new):
    p = by[pid]
    assert p['new'].count(old) == 1, (pid, old)
    p['new'] = p['new'].replace(old, new)


# W-RR12-1: "nothing is assumed" would also drop the constancy near the radial sets stated next
amend('W-RR12-1', '(off it nothing is\nassumed)', '(off it no sign is\nassumed)')

# W-RR12-2: r_z must be real; with a complex Hermitian Mtilde the symbol of T_r is not sum c_j Mt_jk Im sigma(W_k)
amend('W-RR12-2',
      'in z, and ℓ is as below; r_z = 0 unless |ℓ| ≤ Ch, or (B) holds with M̃ scalar, Ū_0 lies over a compact subset of\n'
      '(ι⁺)° and r_z = Σ_(j,k) c_jM̃_(jk) Im σ(W_k) with c_j real, smooth near Ū_0 and continuous in z. (For g_z = r_z = 0\n'
      'the condition is ς𝖧_z𝖻 ≤ 0.)',
      'in z, and ℓ is as below; r_z = 0 unless |ℓ| ≤ Ch, or (B) holds with M̃ real and scalar, Ū_0 lies over a compact\n'
      'subset of (ι⁺)° and r_z = Σ_(j,k) c_jM̃_(jk) Im σ(W_k) with c_j real, smooth near Ū_0 and continuous in z. (For\n'
      'g_z = r_z = 0 the condition is ς𝖧_z𝖻 ≤ 0.)')

# W-RR12-3: lem:i-b-3-3 has no slot for T (its J needs WF' in Ell(P)); say how the term is carried
amend('W-RR12-3',
      'term above that comes from g_z, so T enters the decomposition of ςC beside −B*B, with an error of the class of\n'
      'the remainders. Op(q)* maps H^(𝐨−(1−ϵ)𝐞) to H^(−𝐨+𝐦−𝐞), so by [[lem:ii-f-2-2]] (a), (c) and (h), with G elliptic\n'
      'on Ū_0 and ϵ ≤ ½,',
      'term above that comes from g_z, so T is one more term of the decomposition of ςC, with an error of the class of\n'
      'the remainders, and the identity for ‖Bu‖² in the proof of [[lem:i-b-3-3]] has the further term ⟨Tu, u⟩. It is\n'
      'bounded as follows. Op(q)* maps H^(𝐨−(1−ϵ)𝐞) to H^(−𝐨+𝐦−𝐞), so by [[lem:ii-f-2-2]] (a), (c) and (h), with G\n'
      'elliptic on Ū_0 and ϵ ≤ ½,')

S01 = '20-s01-spectral-bounded.md'
S02 = '21-s02-spectral-high.md'
new = [
    {'id': 'RW12-s01-1', 'file': S01,
     'old': '(d) 𝐬 is an order whose component 𝗄_F on F satisfies 𝖧_f𝗄_F ≤ 0 near γ.',
     'new': '(d) 𝐬 is an order whose component 𝗄_F on F satisfies 𝖧_f𝗄_F ≤ 0 near γ, or only on F ∩ {p = 0} near γ when\n'
            'd(w⁻¹p)|_F ≠ 0 on γ for a weight w > 0 of order 𝐦.'},
    {'id': 'RW12-s01-2', 'file': S01,
     'old': '[[eq:i-a-5-1]] with ‖Gu‖_(𝐬₀) ≤ ‖u‖_(−𝐌). ∎',
     'new': '[[eq:i-a-5-1]] with ‖Gu‖_(𝐬₀) ≤ ‖u‖_(−𝐌).\n'
            '\n'
            '*If (d) holds on {p = 0} only.* Let p̂ := w⁻¹p. Taking δ and δ₁ smaller, there is a smooth retraction π of O\n'
            'onto O ∩ {p̂ = 0}, and Hadamard\'s lemma gives 𝖧_f𝗄 = f_− + g̃p̂ on O, with f_− := (𝖧_f𝗄) ∘ π ≤ 0 and g̃ smooth\n'
            'and real; extend both off F as z and y are extended. With f_− in place of 𝖧_f𝗄 in Q_ε and Λ_ϱ, all of the above\n'
            'holds, except that μ[𝖧_f(ǎ_ε²) + 2ǎ_ε²p′] = −b_ε² − b_(e,ε)² + e_ε² + q_εp, with q_ε := 2μǎ_ε²g̃w⁻¹ log ϱ⁻¹ a\n'
            'scalar symbol bounded in S^(2𝐬−𝐦+δ𝟏) for every δ > 0. Let T_ε := ½(Op(q_ε)P + (Op(q_ε)P)^(∗h)). Its principal\n'
            'symbol is q_εp Id, since P − P_R = iP_I and [Op(q_ε), P_I] is of lower order. So T_ε is added on the right of\n'
            '[[eq:i-a-3-1]], and in Step 2 of [[lem:i-a-3-1]], ⟨T_εv, v⟩ = Re⟨ΦPu, Op(q_ε)^(∗h)v⟩ up to a term bounded by\n'
            'C‖u‖²_(−𝐌) (Step 0). As Op(q_ε)^(∗h) maps H^(𝐬−𝟏+δ𝟏) to H^(−𝐬+𝐦−𝟏), for δ ≤ ½ the modulus of ⟨T_εv, v⟩\n'
            'is at most C(‖GPu‖²_(𝐬−𝐦+𝟏) + ‖v‖²_(𝐬−κ𝟏) + ‖u‖²_(−𝐌)), which (e) of that proof, read with [[rem:i-a-3-3]],\n'
            'covers; the limit t → 0 is taken as for the first term in Step 1. ∎'},
    {'id': 'RW12-s01-3', 'file': S01,
     'old': 'asks for monotonicity along −𝖧_f of the dual order, which is minus the order: the same condition.',
     'new': 'asks for monotonicity along −𝖧_f of the dual order, which is minus the order: the same condition. (O2) gives\n'
            '(d) in its second form: Σ^∂_(σ₀) lies at finite frequencies, and the fibre differential 2(σ₀ + ξ) dξ + 2η·dη of\n'
            'g_(σ₀) vanishes only at ξ = −σ₀, η = 0, where g_(σ₀) = −σ₀² ≠ 0.'},
    {'id': 'RW12-s02-1', 'file': S02,
     'old': 'characteristic set but on the support of a commutant could not be absorbed. [[sec:i-b-1-4]] is stated in this form.',
     'new': 'characteristic set but on the support of a commutant could not be absorbed by the commutator alone (one bounded\n'
            'by a multiple of the symbol of P can be, through P itself, as in the proof of [[prop:i-a-5-2]]). [[sec:i-b-1-4]]\n'
            'is stated in this form.'},
]
out = [by[p['id']] for p in W] + new
json.dump(out, open(os.path.join(S, 'R-W-RR12/patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'patches written')
