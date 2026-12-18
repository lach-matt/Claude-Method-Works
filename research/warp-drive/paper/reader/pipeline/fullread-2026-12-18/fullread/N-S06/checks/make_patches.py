"""Build N-S06/patches.json from the base text.

Each "old" is cut from the base built by `sh $S/merge/run.sh $N/base` by line range and checked against the
expected first and last characters, so that a drifted base fails here instead of producing a wrong patch.
Each "new" is written out below in full. Run: python3 make_patches.py (writes ../patches.json).
"""
import json, os, sys

N = '/tmp/claude-0/s/973586964190/scratchpad/fullread/N-S06'
BASE = N + '/base'


def cut(fname, a, b, head, tail):
    lines = open(os.path.join(BASE, fname), encoding='utf-8').read().split('\n')
    old = '\n'.join(lines[a - 1:b])
    if not old.startswith(head) or not old.endswith(tail):
        sys.exit('base drifted at %s %d-%d: %r ... %r' % (fname, a, b, old[:60], old[-60:]))
    return old


S06 = '25-s06-regularity.md'
S09 = '28-s09-forward.md'
P = []

# N-S06-1: the statement of prop:ii-d-3-6, with the scale omega_0 and the condition that keeps the commutant in the
# collar where P^ext is given with the margin of the threshold.
P.append(dict(id='N-S06-1', file=S06, old=cut(S06, 519, 530, '**Proposition {#prop:ii-d-3-6}', '[[sec:s06-remarks]]).'),
new='''**Proposition {#prop:ii-d-3-6}** (The outgoing radial set over ℐ⁺.) Let t_(*,−) ∈ ℝ and ω_0 ∈ (0, 1]. There are B,
E, G with (1) operator wave front sets in any fixed neighbourhood of ∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ t_(*,−) − ω_0/2}; (2)
Schwartz kernels in K × K for any fixed compact neighbourhood K ⊂ M̃ of cl(ℐ⁺ ∩ {t_* ≥ t_(*,−) − ω_0/2}); (3) B
elliptic at ∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ t_(*,−)}; (4) WF′(E) ∩ ∂R_(ℐ⁺,out) ⊂ {t_*^♭ ≤ t_(*,−) − ω_0/4}; such that for all
constants s > s_0 and α_I, α_+ with

    α_I < −½ + p̄_1                                                                                        {#eq:ii-d-3-9}

(p̄_1 of [[def:ii-c-3-5]], for P) and with t_(*,−) − ω_0/2 > 1 − η_0, η_0 ∈ (0, ½] being such that [[lem:ii-e-1-2]]
(iii) holds with it for the fibre inner product h_I of the proof, and with P standing for P^ext of [[lem:ii-e-1-2]]
below t_* = 1, [[eq:ii-d-3-8]] holds in the strong sense, for P = P_0 and every P with ε_P small.

This is [Hin26c, Proposition 7.9] in dimension 4 + 1, with t_(*,+) = ∞ and with property (4) in the form stated (see
[[sec:s06-remarks]]). The scale ω_0 of the time cut-off and the condition on t_(*,−) are added here: with them
t_(*,−) can be taken at 1, the commutant staying where P^ext is given with the margin of the threshold.'''))

# N-S06-2: the first paragraph of the proof: P^ext below t_* = 1, the facts the threshold rests on, and Q_eps >= 8 delta'.
P.append(dict(id='N-S06-2', file=S06, old=cut(S06, 532, 541, '*Proof.* W′, ℓ, ρ, 𝖧, w as in', 'is small as before.'),
new='''*Proof.* W′, ℓ, ρ, 𝖧, w as in [[prop:ii-d-3-5]]. Let δ′ := ¼(p̄_1 − ½ − α_I) > 0, and let h_I be a smooth fibre inner
product near cl(ℐ⁺ ∩ Ω) with Re_(h_I) p_1 ≥ p̄_1 − δ′ there. It is constructed as in [[lem:ii-c-2-5]]: p_1 is continuous
on the compact closure of ℐ⁺ ∩ Ω (with p̃_1 ∈ ρ_+^(ℓ_+) C_b tending to 0 at ι⁺), so Jordan scalings at points,
continuity and a smooth partition of unity apply verbatim; h_I is extended independently of x_I. It is the h_I of
[[eq:ii-e-1-2]] for this δ′, and A is its frame. Below t_* = 1 the operator is P^ext: near ℐ⁺ at t_* ∈ [½, 1] it has
the normal form [[eq:ii-e-1-1]] ([[lem:ii-e-1-2]] (iii)), which at bounded times is that of [[lem:ii-c-3-4]] (proof of
[[lem:ii-e-1-1]]), and P^ext − P_0 is bounded by P − P_0 (its (ii)). So [[eq:ii-b-7-4]], [[lem:ii-c-4-1]] and
[[lem:ii-d-3-4]], whose proofs use only these, hold for P^ext there, and Re_(h_I) p_1 ≥ p̄_1 − 2δ′ for
t_* ∈ [1 − η_0, 1] (its (iii)). At R := ∂R_(ℐ⁺,out) = {x_I = 0, ξ̂ = 0, η̂ = 0}, over all of ℐ⁺, 𝖧 = 0; ρ⁻¹𝖧ρ = 0,
x_I⁻¹𝖧x_I = −1, ρ_+⁻¹𝖧ρ_+ = −ξ̂ = 0 ([[eq:ii-b-7-4]]); and 𝔭′ = −2 Re_(h_I) p_1 ([[lem:ii-d-3-4]]). So at R over
{t_* ≥ 1 − η_0}

    Q_ε = 4A⁻¹(Re_(h_I) p_1)A − 2 + 2·2α_I·(−1) ≥ 4(p̄_1 − 2δ′ − ½ − α_I) = 8δ′ =: 2c > 0,

by [[eq:ii-d-3-9]] (over Ω, with δ′ in place of 2δ′, it is ≥ 12δ′), independently of s_ε; near R, ρ⁻¹𝖧ρ is small as
before. No other part of R enters: supp Ψ lies in {t_*^♭ ≥ t_(*,−) − 7ω_0/16} (below), where t_* ≥ t_*^♭ > 1 − η_0
([[lem:ii-c-3-2]] (b), [[lem:ii-e-1-2]] (iv)), and the Schwartz kernels are taken in K × K with K ⊂ {t_* > 1 − η_0},
as (2) allows.'''))

# N-S06-3: the cut-offs with the gaps 1/2, 3/8, 1/4 scaled by omega_0 (first part of the second paragraph).
P.append(dict(id='N-S06-3', file=S06, old=cut(S06, 543, 548, 'Put q := ξ̂² + |η̂|² and fix η_t', '½ξ̂(2 − ξ̂),'),
new='''Put q := ξ̂² + |η̂|² and fix η_t ∈ C^∞(ℝ) with η_t = 0 on (−∞, −½], η_t = 1 on [−¼, ∞), η_t′ ≥ 0 and
(η_t η_t′)^(1/2) smooth. The pattern (6) is applied with Γ the closure of R ∩ {t_*^♭ ≥ t_(*,−) − 3ω_0/8} in the
compactified bundle, which is compact, and with U_0 inside the neighbourhood of (1). Given an open U with
Γ ⊂ U ⊂ U_0, take λ ∈ (0, ω_0/8] and ψ_− := η_t((t_*^♭ − t_(*,−) + 3ω_0/8)/λ), which equals 1 for
t_*^♭ ≥ t_(*,−) − 3ω_0/8 − λ/4, and put Ψ := ψ(𝔐_Σ ρ²ℓ) ψ(𝔐_R q) ψ(𝔐x_I) ψ_−, with λ small and 𝔐_Σ, 𝔐_R, 𝔐 large,
so that supp Ψ lies in U near fibre infinity. On the characteristic set over ℐ⁺, with |η̂|² = ½ξ̂(2 − ξ̂),'''))

# N-S06-4: the rest of the second paragraph, with the same scaling; the sign of H t^flat is not used below t_* = 1.
P.append(dict(id='N-S06-4', file=S06, old=cut(S06, 555, 565, 'evaluated at (t_*^♭ − t_(*,−) + ⅜)/λ.', 'holds uniformly. ∎'),
new='''evaluated at (t_*^♭ − t_(*,−) + 3ω_0/8)/λ. Whatever its sign, with C_t := 1 + sup|𝖧t_*^♭| over the support, it is
e_−*e_− − b′_−*b′_− with e_−² := 2λ⁻¹ C_t η_t η_t′ (⋯)² and b′_−² := 2λ⁻¹ (C_t − 𝖧t_*^♭) η_t η_t′ (⋯)², both smooth
squares, supported in {t_*^♭ ∈ [t_(*,−) − 3ω_0/8 − λ/2, t_(*,−) − 3ω_0/8 − λ/4]}. The localiser φ_E of the pattern
(6) is taken supported, near fibre infinity, in U ∩ ({q ≥ (4𝔐_R)⁻¹} ∪ {x_I ≥ (4𝔐)⁻¹} ∪
{t_*^♭ ∈ [t_(*,−) − 3ω_0/8 − 3λ/4, t_(*,−) − 3ω_0/8 − λ/8]}). On R, q = x_I = 0, so the set of (6) meets R only where
t_*^♭ ≤ t_(*,−) − 3ω_0/8 − λ/8; it misses Γ, as [[lem:ii-d-2-2]] requires, and its part off the last set has a
neighbourhood that misses R. So E, elliptic on the union of these sets over the finitely many U of the iteration, can
be chosen with WF′(E) ∩ R ⊂ {t_*^♭ ≤ t_(*,−) − ω_0/4}, which is (4); B is elliptic at Γ ⊃ R ∩ {t_*^♭ ≥ t_(*,−)},
which is (3). On the characteristic set over Ω°, 𝖧t_*^♭ > 0 ([[lem:ii-c-3-2]] (2)), and e_− is the a priori term at
earlier times; off it, and below t_* = 1, the sign of 𝖧t_*^♭ is not used. The pattern gives [[eq:ii-d-3-8]]. Here
supp Ψ is not compact in t_*^♭, but it is compact in M̃, its closure meeting ℐ⁺ ∩ ι⁺, where [[eq:ii-b-7-4]] holds
uniformly. ∎'''))

# N-S06-5: the paragraph after the proof: the two uses take t_(*,-) = 1, omega_0 = eta_0/2; the e_- part of E.
P.append(dict(id='N-S06-5', file=S06, old=cut(S06, 567, 568, 'In both uses below, t_(*,−) ≤ ½.', 'the estimate for t_* ∈'),
new='''In both uses below, t_(*,−) = 1 and ω_0 = η_0/2, which the condition t_(*,−) − ω_0/2 > 1 − η_0 allows. The
commutant then lies in {t_*^♭ ≥ 1 − 7η_0/32}: over Ω_* above {t_*^♭ = 1}, and below it in the collar of
[[lem:ii-e-1-2]], where P^ext is given with the margin used above and u = 0. The e_−-set lies in
{t_*^♭ ≤ 1 − 3η_0/16}. Quantise the part of E for it with Schwartz kernel within η_0/32 of the diagonal in t_*,
which changes E by an operator of order −∞ with kernel in K × K, absorbed by the term ‖χ̃u‖; with K so close to ℐ⁺
at these times that |t_*^♭ − t_*| < η_0/32 there (t_*^♭ = t_* over ℐ⁺, [[lem:ii-c-3-2]] (a)), its kernel lies in
{t_* < 1 − η_0/8}² ⊂ {t_*^♭ < 1}², where the u of [[thm:ii-d-1-2]] vanishes, so that this part of ‖Eu‖ is zero.
[Hin26c, Proposition 7.9] states the estimate for t_* ∈'''))

# N-S06-6: Step 6 of sec:ii-d-5.
P.append(dict(id='N-S06-6', file=S06, old=cut(S06, 1101, 1108, '*Step 6: ∂R_(ℐ⁺,out).* [[prop:ii-d-3-6]] with t_(*,−) := ½',
                                               'of ∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ ½}.'),
new='''*Step 6: ∂R_(ℐ⁺,out).* [[prop:ii-d-3-6]] with t_(*,−) := 1 and ω_0 := η_0/2, η_0 as in its condition for the α_I
of [[eq:ii-d-1-3]], the orders (𝗌, 𝗌_0), constant near ∂R_(ℐ⁺,out) ([[prop:ii-c-5-1]] (5), and below t_* = 1 as
continued in (P2)), and [[eq:ii-d-3-9]] from [[eq:ii-d-1-3]]. Below t_* = 1 its operator is P^ext, and P^ext u = Pu
(P2). Its B is elliptic on ∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ 1}, which is all of it over Ω_*. The part of E from the cut-off ψ_−
has kernel in {t_*^♭ < 1}², where u = 0 (the paragraph after [[prop:ii-d-3-6]]). The rest of E is microsupported in a
punctured neighbourhood of ∂R_(ℐ⁺,out). Let ϖ be a point of it in ∂Σ⁺. Over (ℐ⁺)°, it lies in {t_* < 1}, where u = 0,
or its curve reaches {t_* = 1} backward (first row of the table). Over ℐ⁺ ∩ ι⁺ it is of type (R^I_in, R^I_out), and
over (ι⁺)° of type (R^I_in, ·) or (R^K_out, R^I_out); it enters V_I ∪ V_(K,out). Over M°, it reaches {t_*^♭ < 1}.
(P1) at order 𝗌 bounds ‖Eu‖_𝗌, and u is controlled at order 𝗌 on a neighbourhood V_(I,out) of
∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ 1}.'''))

# N-S06-7: the remark on property (4) in the b-regular inductions: t_(*,-) may be lowered only within the room.
P.append(dict(id='N-S06-7', file=S06, old=cut(S06, 1289, 1291, 'union, with wave front set in a small neighbourhood',
                                               'We use this without comment.'),
new='''union, with wave front set in a small neighbourhood of it, can be chosen to satisfy (4) again; for [[prop:ii-d-3-6]] it
satisfies (4) with t_(*,−) + δ′ in place of t_(*,−), for any δ′ > 0, and since t_(*,−) may be lowered there by less
than the room its condition leaves (3η_0/4 in Step 6 of [[sec:ii-d1-7]]), starting the inductions below from
t_(*,−) − kδ′, with kδ′ less than that room, gives (4) as stated at the order k. We use this without comment.'''))

# N-S06-8: prop:ii-d1-3-2: the commutator lemma near I+ holds for P^ext below t_* = 1.
P.append(dict(id='N-S06-8', file=S06, old=cut(S06, 1474, 1475, 'The thresholds ([[eq:ii-d-3-7]] and [[eq:ii-d-3-9]])', '(d). ∎'),
new='''The thresholds ([[eq:ii-d-3-7]] and [[eq:ii-d-3-9]]) concern the weights only and are unchanged by [[lem:ii-d1-3-1]]
(d). Below t_* = 1, where [[prop:ii-d-3-6]] uses P^ext, [[lem:ii-d1-3-1]] holds for P^ext: the proof of its (b) uses
only the normal form of [[lem:ii-c-3-4]] with coefficients of class (d_0; k), which P^ext has at t_* ∈ [½, 1] by
[[lem:ii-e-1-2]] (ii)–(iii), as in [[lem:ii-e-4-2]]. ∎'''))

# N-S06-9: Step 6 of sec:ii-d1-7 (b-regular).
P.append(dict(id='N-S06-9', file=S06, old=cut(S06, 1689, 1694, '*Step 6: ∂R_(ℐ⁺,out).* [[prop:ii-d1-3-2]] (for [[prop:ii-d-3-6]]), with',
                                               '∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ ½}.'),
new='''*Step 6: ∂R_(ℐ⁺,out).* [[prop:ii-d1-3-2]] (for [[prop:ii-d-3-6]]), with t_(*,−) := 1, ω_0 := η_0/2 and P^ext below
t_* = 1, as in Step 6 of [[sec:ii-d-5]], the orders (𝗌, 𝗌_0) and [[eq:ii-d-3-9]] from [[eq:ii-d-1-3]]. By its property
(4), WF′(E) ∩ ∂R_(ℐ⁺,out) lies over {t_*^♭ ≤ 1 − η_0/8}, where u = 0, and (P2) controls u at every order near it. The
rest of WF′(E) lies in a punctured neighbourhood of ∂R_(ℐ⁺,out), from which, by Step 6 of [[sec:ii-d-5]], the backward
curves reach {t_* = 1} or {t_*^♭ < 1} or enter V_I ∪ V_(K,out). (P1_k) at order (𝗌; k) bounds ‖Eu‖_(𝗌;k), and u is
controlled at order (𝗌; k) on a neighbourhood V_(I,out) of ∂R_(ℐ⁺,out) ∩ {t_*^♭ ≥ 1}.'''))

# N-S06-10: sec:s06-remarks (1): the restriction of (4) now reads t_(*,-) - omega_0/4.
P.append(dict(id='N-S06-10', file=S06, old=cut(S06, 1734, 1736, 't_(*,−); [[prop:ii-d-3-6]] (4) restricts it to',
                                                'as ξ̂ < 0 occurs there.'),
new='''t_(*,−); [[prop:ii-d-3-6]] (4) restricts it to {t_*^♭ ≤ t_(*,−) − ω_0/4}. For finite t_(*,+) the proof there needs
H_G t_* ≥ 0 on the support of the commutant, for the symbol b_+ to be real. The cut-off to the characteristic set
localises only to a neighbourhood of it, and off it, at x_I = 0, 𝖧t_*^♭ = t_* ξ̂ takes negative values, as ξ̂ < 0
occurs there.'''))

# N-S06-11: Chapter 19, lem:ii-f1-2-1 (b): prop:ii-d-3-6 now also uses the 2 delta' margin of P^ext below t_* = 1.
P.append(dict(id='N-S06-11', file=S09, old=cut(S09, 1009, 1009, 'at the radial set R = ∂R_(ℐ⁺,out): in [[prop:ii-d-3-6]]',
                                                '= 12δ′_I; in'),
new='''at the radial set R = ∂R_(ℐ⁺,out): in [[prop:ii-d-3-6]], where Q_ε ≥ 4(p̄_1 − δ′_I − 1/2 − α_I) = 12δ′_I over Ω
(and ≥ 8δ′_I with 2δ′_I below t_* = 1, where it uses P^ext); in'''))

out = os.path.join(N, 'patches.json')
json.dump(P, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote %d patches to %s' % (len(P), out))
