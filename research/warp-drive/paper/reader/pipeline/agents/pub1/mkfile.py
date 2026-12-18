import pickle, re, hashlib
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pub1/'
blocks = pickle.load(open(W + 'blocks.pkl', 'rb'))
head = open(W + 'head.md', encoding='utf-8').read().rstrip('\n').split('\n')
tail = open(W + 'tail.md', encoding='utf-8').read().rstrip('\n').split('\n')
fname = {71: '71-explicit-constants.md', 96: '96-tables.md'}
out = list(head)
order = sorted(blocks, key=lambda b: (b[1], b[2]))
for tid, c, a, b, title, old, new in order:
    out += ['', f'### {tid}. {title}, {fname[c]} lines {a}–{b}', '', f'Old ({len(old)} lines):', '', '```old'] + old + \
           ['```', '', f'New ({len(new)} lines):', '', '```new'] + new + ['```']
out += tail
# crosswalk
NEWLABELS = [
 ('sec:is-z', 71, 'prop:is-ci-pp', 'subsection: The elements of Z of real part below 3', 'new; the roots 1 + 𝒵 of the repaired def:iii-i10-1-1 at the computational point'),
 ('eq:is-c-int', 71, 'sec:is-z', 'display: the cubic C with integer coefficients', 'new; 102400·10¹²C at (v, e, h) = (1/2, 1/102400, 10⁻⁶)'),
 ('lem:is-disc', 71, 'eq:is-c-int', 'Lemma (A simple root in a disc.)', 'new; Rouché against the linear Taylor polynomial, with a sufficient condition by real and imaginary parts'),
 ('lem:is-z3', 71, 'lem:is-disc', 'Lemma (The elements of Z of real part below 3.)', 'new; 2629 elements, enclosed to 10⁻²¹ by the tables of sec:tab-is; count from prop:np-10-54, lem:s14-sextic-large, cor:t49-right, lem:s14-vector-distance'),
 ('lem:is-gap-z', 71, 'lem:is-reduction', 'Lemma (The least excesses of Z₃.)', 'new; replaces V-I11 §5.4 (same label); ι_* enclosed to 10⁻²⁴; μ_Z ∈ (1.6747856, 1.6747859)·10⁻¹⁷; every other excess ≥ 1.1076·10⁻¹⁵'),
 ('eq:is-mu-z', 71, 'lem:is-gap-z', 'display: μ_Z and its bounds', 'new'),
 ('cor:is-lower', 71, 'thm:is-gap', 'Corollary (The loss for the index sets as constructed.)', 'new, optional; prop:ec-rounds at ε_K < μ_Z: 3R > 1.2250·10²⁷'),
 ('sec:tab-is', 96, 'sec:tab-a-vector', 'tables section: the roots of the damping polynomials of real part below 3', 'new; checks stated per row'),
 ('sec:tab-is-real', 96, 'sec:tab-is', 'table: the 1269 real roots', 'new; sign changes at r, r + 10⁻²¹; least excess (p, q, m)'),
 ('sec:tab-is-complex', 96, 'sec:tab-is-real', 'table: the 680 non-real roots of positive imaginary part', 'new; lem:is-disc at a + ib, radius 10⁻²¹; least excess (p, q, m)'),
]
CHANGED = [
 ('rem:gap-sums', 'T1: last sentence: (G) exactly for ε_K < μ_Z ≈ 1.6748·10⁻¹⁷ for the repaired Λ; μ_G for the part without 1 + 𝒵'),
 ('sec:is', 'T2: opening paragraph rewritten for the repaired Λ (Z₃, μ_Z, N_Λ, cor:is-lower, conditional cor:is-flat)'),
 ('eq:is-mu', 'T2: kept; now the least excess of the part Λ_ℬ'),
 ('def:uc-choice', 'T3: ε_K = 1.6747·10⁻¹⁷, ε_+ = 1.67478·10⁻¹⁷ (repaired Λ)'),
 ('eq:uc-deltas', 'T4: Δβ_0 = 1.6713522747·10⁻¹⁷'),
 ('lem:uc-admissible', 'T5, T6: (G), (G⁺) by thm:is-gap with μ_Z; ε′_0 = 4·10⁻²²'),
 ('sec:is-lambda', 'T7: heading kept, after the new sec:is-z'),
 ('prop:is-lambda', 'T7: Λ_ℬ and the families ι + p𝔡₀ + q𝔡₁, ι ∈ Z₃; non-real elements have real part > 2.514; replaces V-I11 §5.2'),
 ('thm:is-gap', 'T8, T9: (G) ⟺ ε_K < μ_Z, (G⁺) ⟺ ε_+ < μ_Z; the old table is the part Λ_ℬ; replaces V-I11 §5.3'),
 ('prop:is-count', 'T10, T11: (a) 1.85753·10¹⁴ < N_Λ ≤ 909,507,124,095,312; (b), (c) unchanged'),
 ('cor:is-flat', 'T12: under c_b = 0 for the repaired Λ: μ♭_Z ∈ (3.548125563, 3.548125564)·10⁻¹⁰, N_Λ ≤ 3,683,190,611'),
 ('rem:is-summary', 'T13: the roots of Z below 3 enter Λ; μ_Z; c_b decides ε_K up to ε_Υ'),
]
cw = ['', '## 7. Crosswalk', '',
      'New rows, in the four tab-separated columns, the source pinned as "paper/reader/proofs/P-UB1.md@PENDING:N", N the',
      'line of this file that carries the label. Each row goes after the row of the label named, which keeps each file in',
      'chapter order.', '', '| new label | crosswalk file | goes after the row of |', '|---|---|---|']
lab_line = {}
for i, l in enumerate(out):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9\-]+)\}', l):
        if m.group(1) not in lab_line: lab_line[m.group(1)] = i + 1
for lab, c, after, sname, note in NEWLABELS:
    cw.append(f'| {lab} | crosswalk/{fname[c][:-3]}.tsv | {after} |')
cw += ['', '```text']
for lab, c, after, sname, note in NEWLABELS:
    cw.append(f'{lab}\tpaper/reader/proofs/P-UB1.md@PENDING:{lab_line[lab]}\tP-UB1, {sname}\t{note}')
cw += ['```', '', 'Notes to append to the existing rows of crosswalk/71-explicit-constants.tsv (fourth column, after a "; "):', '',
       ]
import textwrap
for lab, note in CHANGED:
    w = textwrap.wrap(f'- {lab}: P-UB1 {note}.', 121, subsequent_indent='  ')
    cw += w
out += cw
out += ['', '## 8. Checks run', '']
out += open(W + 'checks.md', encoding='utf-8').read().rstrip('\n').split('\n')
txt = '\n'.join(out) + '\n'
open(W + 'P-UB1.md', 'w', encoding='utf-8').write(txt)
long = [(i+1, len(l)) for i, l in enumerate(out) if len(l) > 121 and '\t' not in l]
print('lines', len(out), 'long lines (non-tsv):', long[:10], 'md5', hashlib.md5(txt.encode()).hexdigest())
print({k: lab_line[k] for k, *_ in NEWLABELS})
