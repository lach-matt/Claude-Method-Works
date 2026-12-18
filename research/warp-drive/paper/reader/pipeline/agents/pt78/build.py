"""Assemble proofs/P-T78.md from the scratch source, filling in byte-exact old texts and crosswalk rows."""
import os
import re
import sys

S = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
src = open(os.path.join(S, 'P-T78.src.md'), encoding='utf-8').read()


def old(name):
    return open(os.path.join(S, name), encoding='utf-8').read().rstrip('\n')


# the new proof of lem:iii-d-7-1, from the old proof lines
L = old('old-lem.txt').split('\n')
assert L[8] == ('standard inner product, H_0 = Id: by [[prop:i-c-5-3]] it is tf-admissible with every weight in '
                '(0, 2). *Small γ_Υ.*'), L[8]
new_a = [
    'standard inner product, H_0 = Id: by [[prop:i-c-5-3]] it is tf-admissible with every weight in (0, 2), which is (a)',
    'at γ_Υ = 0, where z = 0. *(a): γ_Υ > 0.* This is [[prop:tf-gauge-explicit]] (b): for e_Υ ∈ [0, ½] and γ_Υ ∈ (0, ¼],',
    'z = 4e_Υγ_Υ² ≤ ⅛ and Λ_tf(γ_Υ, e_Υ) ≤ 41/64 < 1 ([[eq:tf-lambda]]). *(b): small |γ_Υ|.*',
]
lemproof = '\n'.join(L[4:8] + new_a + L[9:])
src = src.replace('{{LEMPROOF}}', lemproof)

prop_stmt = """**Proposition {#prop:iii-f1-3-3}** (tf-admissibility; [Hin26, Proposition 8.6] in dimension 4 + 1.) Assume (C1),
0 < e_Υ ≤ ½ and 0 < γ_Υ ≤ ¼ (so that z = 4e_Υγ_Υ² ∈ (0, ⅛]), or more generally (C1), 0 < e_Υ < 1, γ_Υ > 0, z ≤ ½
and Λ_tf(γ_Υ, e_Υ) < 1 ([[eq:tf-lambda]]). Then for every b near b_0, L_b^(·) is tf-admissible ([[def:i-c-5-1]]) with
every weight β ∈ (0, 1].

*Proof.* (i) of [[def:i-c-5-1]]: (0, 1] lies in an indicial gap, by [[prop:iii-f1-2-3]] (a), and the gap contains
(0, β_+) with β_+ > 1. As N_tf depends only on the model, b plays no role. Fix α_+, s ∈ ℤ large, and by
[[lem:iii-f1-3-2]] orders admissible at once for (2L_b)^(·), (□^C_b)^(·), (□^Υ_b)^(·) at the given gauge parameters and
at γ_Υ = 0, and the operators P̂_τ with parameters (τγ_C, τγ_Υ), uniformly for τ ∈ [0, 1]; by [[thm:i-c-4-3]] (3)
kernels, annihilators and indices do not depend on these choices or on q with 2 − q in the gap."""
step5 = """*Step 5: reduction to the gauge potential operator.* By Steps 1–4, u_0 ∈ 𝒳(β), N_tf((2L_b)^(·), σ̂)u_0 = 0 and
(δ̄_(Ē_Υ)Ḡ)^(σ̂)u_0 = η_0 = 0. By [[lem:tf-lin-reduction]], u_0 = (δ̄*)^(σ̂)ω_0 with ω_0 in the kernel of
N_tf((□^Υ_b)^(·), σ̂) on its space 𝒳_(tf,θ) at the weight ½. By [[prop:tf-gauge-explicit]] (a), whose hypotheses are
those of the statement, ω_0 = 0. So u_0 = 0, for every θ ∈ [0, π]."""
iii = old('keep-iii.txt').split('\n')
assert iii[3].endswith('(the differences are') and iii[4].startswith('as in Step 6).') and iii[5].endswith(', put')
iii[3:6] = [
    'S²T*. 𝒳 does not depend on τ, and τ ↦ N_tf(P̂_τ, 1) is continuous in the norm of bounded maps 𝒳 → 𝒴: the differences',
    'are −2iρ̂ times a bundle map plus ρ̂² times an operator in Diff¹_b, homogeneous of degree 0 and polynomial in τ, which',
    'are bounded from the space of 𝒳 into that of 𝒴 as in the proof of [[lem:iii-d-7-1]]. Let I_τ be the indicial family',
    'of P̂_τ(0), apply [[lem:iii-f1-2-4]] with X := 2 and 𝒯 = [0, 1], and for a β″ with |β″ − β| < 1 that is not the',
    'real part of a root of I_τ, put',
]
propnew = '\n\n'.join([prop_stmt, old('keep-ii.txt'), step5, '\n'.join(iii)])
src = src.replace('{{PROPNEW}}', propnew)
for m in set(re.findall(r'\{\{OLD:([a-z0-9\-]+\.txt)\}\}', src)):
    src = src.replace('{{OLD:%s}}' % m, old(m))

# crosswalk rows: locate labels in the assembled text (line numbers of this file)
rows_spec = [
    ('sec:tf-explicit', 'section heading', 'new section, inserted in ch:s13 after sec:iii-d-7; proves lem:iii-d-7-1 (a)'),
    ('lem:tf-damped-helmholtz', 'Lemma (Damped Helmholtz inequalities.)',
     'new: the two weighted inequalities for the damped Helmholtz operator on R^4 at every theta in [0, pi], from '
     'Green\'s formula with v and with v/r'),
    ('eq:tf-dh-bounds', 'display', 'the bounds at 0 and at infinity under which the inequalities hold'),
    ('eq:tf-dh-zero', 'display', 'the zeroth-order inequality'),
    ('eq:tf-dh-one', 'display', 'the first-order inequality'),
    ('lem:tf-gauge-modes', 'Lemma (The transition face operator of the gauge potential operator, conjugated.)',
     'new: N_tf of the gauge potential operator, conjugated by e^(i sigma r), in the frame (dt-bar, dx^i): two '
     'coupled damped Helmholtz systems'),
    ('eq:tf-modes', 'display', 'the components F_0, F_i'),
    ('prop:tf-gauge-explicit', 'Proposition (tf-admissibility of the gauge potential operator at explicit parameters.)',
     'new: injectivity of N_tf for every theta and tf-admissibility for gamma > 0, 0 <= e < 1, z <= 1/2, '
     'Lambda_tf < 1; Lambda_tf <= 41/64 on e <= 1/2, gamma <= 1/4; Lambda_tf < 1.0111e-4 at (1/100, 1/100); '
     '(iii) by the index along gamma -> tau gamma'),
    ('eq:tf-lambda', 'display', 'definition of Lambda_tf'),
    ('eq:tf-lambda-point', 'display', 'Lambda_tf = 250248044601/2475062500000000 at the computational gauge point'),
    ('rem:tf-sign', 'Remark (Where the sign of gamma enters.)', 'why gamma > 0 is used; (b) of lem:iii-d-7-1 stays'),
    ('lem:tf-lin-reduction', 'Lemma (The kernel at the transition face, reduced to the gauge potential operator.)',
     'new, inserted in ch:s15 before prop:iii-f1-3-3: a kernel element u_0 with eta_0 = 0 is delta-bar*(omega_0), '
     'omega_0 in the kernel of N_tf of the gauge potential operator; by the flat 1-form inverse and the flat tensor '
     'tf-admissibility; replaces the perturbation in gamma of Step 6'),
]
lines = src.split('\n')


def where(label):
    tag = '{#%s}' % label
    for i, ln in enumerate(lines, 1):
        if tag in ln:
            return i
    raise SystemExit('label not found: ' + label)


rows = ['New rows for the crosswalk tables, one per label, each given as its four fields (label; location in this '
        'file; name; note), to be written with tab separators. Rows 1–11 belong to the table of [[ch:s13]], row 12 '
        'to that of [[ch:s15]].', '']
for k, (lab, name, note) in enumerate(rows_spec, 1):
    rows.append('Row %d. %s; paper/reader/proofs/P-T78.md:%d; explicit tf-admissibility proof P-T78, %s; %s.'
                % (k, lab, where(lab), name, note))
    rows.append('')
rows += ['Notes for existing rows. In the table of [[ch:s13]]: lem:iii-d-7-1 (statement split into (a), explicit '
         'for e in [0, 1/2], gamma in [0, 1/4], proved by prop:tf-gauge-explicit, and (b), the former statement; '
         'text 2). In the table of [[ch:s15]]: prop:iii-f1-3-3 (hypotheses explicit, no gamma_1; Steps 5-6 replaced by '
         'Step 5 through lem:tf-lin-reduction; text 5) and sec:iii-f1-3 (the operator with parameters (0, gamma) '
         'dropped from its opening; text 12). In the table of [[ch:s16]]: ch:s16 (gamma as in prop:iii-f1-3-3, not '
         'small; text 13). In the table of [[ch:s27]]: sec:vi-c-1 (rows u3 and u4 without epsilon_L and gamma_1; '
         'text 6) and thm:vi-c-2-1 (step (2); text 7). In the table of [[ch:explicit-constants]]: rem:ec-point-outside '
         '(append to the existing note: "; the tf conditions hold at the point (prop:tf-gauge-explicit, '
         'lem:tf-lin-reduction), the gauge half is undecided only through epsilon_1, Z_exc a separate condition (P-T78 '
         'text 8)"), rem:ec-lb-conditions (append: "; epsilon_L and gamma_1 replaced by the bounds of rows u3-u4 (P-T78 '
         'text 9)") and rem:ec-not-evaluated (text 10). In the table of [[ch:scope]]: sec:scope-constants (text 11).']


def wrap(par, width=121):
    out, cur = [], ''
    for wd in par.split(' '):
        if cur and len(cur) + 1 + len(wd) > width:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + ' ' + wd) if cur else wd
    if cur:
        out.append(cur)
    return out


cw = []
for r in rows:
    cw += wrap(r) if r else ['']
src = src.replace('{{CROSSWALK}}', '\n'.join(cw).rstrip('\n'))
assert '{{' not in src, re.findall(r'\{\{[^}]*\}\}', src)
open(OUT, 'w', encoding='utf-8').write(src.rstrip('\n') + '\n')
print('written', OUT, len(src.split('\n')), 'lines')
