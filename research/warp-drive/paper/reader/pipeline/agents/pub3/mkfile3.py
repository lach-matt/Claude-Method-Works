import os, sys, re, hashlib, subprocess
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen3
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
v, errs, out = gen3.run(F('1.4589e-10'), F('1.459e-10'), 3683190611)
assert not errs, errs
LABN = sys.argv[1] if len(sys.argv) > 1 else '?'
head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=REPO, capture_output=True, text=True).stdout.strip()
H = open(os.path.join(HERE, 'head3.md'), encoding='utf-8').read().rstrip('\n').replace('@@HEAD@@', head)
order = {'chapters/71-explicit-constants.md': 0, 'chapters/00-front.md': 1, 'chapters/01-introduction.md': 2,
         'chapters/03-theorems.md': 3, 'chapters/90-scope.md': 4}
out.sort(key=lambda b: (order[b['file']], b['a']))
PD0 = {'U11': 'T6', 'U12': 'T7', 'U13': 'T8', 'U14': 'T9', 'U15': 'T12'}
def headlines(b):
    L = open(os.path.join(REPO, b['file']), encoding='utf-8').read().split('\n'); n = len(b['old'])
    return [i + 1 for i in range(len(L) - n + 1) if L[i:i + n] == b['old']]
P = ['', '### Placement', '',
 'This part and the crosswalk rows are instructions for merging; they are not chapter text. Each old text is quoted',
 'exactly between the fences and occurs exactly once, as whole lines, in its chapter at HEAD %s with P-D0\'s sixteen' % head,
 'texts applied; each new text replaces it as a whole, with the line breaks shown. Line numbers serve only to find the',
 'place: "with P-D0" is the line in the chapter with P-D0 applied, "HEAD" the line at HEAD. U11–U15 replace P-D0\'s new',
 'texts T6–T9 and T12 and so apply only after P-D0; all others apply at HEAD before or after P-D0. The texts are',
 'pairwise disjoint; apply from the bottom up, or by matching the old texts. U46 changes only numbers and keeps the line',
 'breaks.', '']
starts = {}
for b in out:
    rng = lambda a, c: ('%d' % a) if a == c else ('%d–%d' % (a, c))
    hl = headlines(b)
    if b['key'] in PD0:
        where = 'lines %s with P-D0 (P-D0\'s new text of %s)' % (rng(b['a'], b['b']), PD0[b['key']])
    else:
        assert len(hl) == 1
        where = 'lines %s with P-D0 (HEAD %s)' % (rng(b['a'], b['b']), rng(hl[0], hl[0] + len(b['old']) - 1))
    P += ['#### %s. %s, %s' % (b['key'], b['file'].replace('chapters/', ''), where), '']
    P += gen3.wrap_par0('Place: ' + b['place'] + '.')
    P += ['',
          'Old (%d line%s):' % (len(b['old']), '' if len(b['old']) == 1 else 's'), '', '```old'] + b['old'] + ['```', '',
          'New (%d line%s):' % (len(b['newl']), '' if len(b['newl']) == 1 else 's'), '', '```new']
    starts[b['key']] = len(P) + 1   # relative index of the first new line
    P += b['newl'] + ['```', '']
P += ['### Crosswalk rows', '',
 'No label is added, removed or renamed. For each changed label: its existing row keeps its fields and takes the note',
 'below, appended with the text name and after P-D0\'s notes (which this file does not repeat; for eq:uc-choice,',
 'eq:uc-deltas, def:uc-choice, lem:uc-admissible and lem:uc-lambda the values below supersede P-D0\'s); the four',
 'tab-separated fields give the label, the source',
 '"paper/reader/proofs/P-UB3.md@PENDING:N" (N the line of this file where the label\'s new text begins, PENDING to be',
 'replaced by the commit of the merge), the source name and the note, for a merge that records the new source.', '']
ROWS = [
 ('ch:explicit-constants', 'U1', 'the opening: bounds at the choice (D_acc < 7.12778e37, D_NM < 1.42556e38, N_NM < 2.99367e39, K < 3.13622e39); "one admissible choice of the index sets"; the sentence on other h for the index sets as constructed (U1-U3)'),
 ('rem:ec-point-outside', 'U3a', 'last sentence: the transfer to other h for the index sets as constructed; "the count N_Λ of lem:uc-lambda" becomes "the count N_Λ"'),
 ('thm:loss-d', 'U4', 'closing paragraph: for the index sets of def:uc-choice (G) asks only ε_K < μ♭_Z; upper bounds at the new choice (U4, U5)'),
 ('rem:ec-lb-unbounded', 'U6', 'd_NM exceeds 1.42556e38 for h ≤ 4.71e-20; the last sentence for the same index sets (U6, U6a)'),
 ('rem:ec-upper-point', 'U7', 'at the choice ε_K = 1.4589e-10: first line < 1.41633e20, windows < 4.84721e17, < 1.0071 · 3R, 3R > 1.40639e20; L_< = 6,868,208,951, L_> = R_b = 6,868,208,953; C_lev < 1.0378e28, C_* < 3.11338e28'),
 ('rem:ec-upper-open', 'U8', '(1) for the index sets of def:uc-choice (cor:is-flat, thm:is-flat-serves): N_Λ ≤ 3,683,190,611; the numbers at the new choice'),
 ('sec:uc-close', 'U9', 'opening: the smaller index sets serve; D_acc < 7.12778e37, D_NM < 1.42556e38, against 3R > 1.40639e20 at the choice'),
 ('lem:uc-fourier-count', 'U10', 'last sentence: J_* = 15,000,015 for both index sets; lem:uc-n-iota at the choice'),
 ('def:uc-choice', 'U11', 'ε_K = 1.4589e-10, ε_+ = 1.459e-10 (on P-D0 T6)'),
 ('eq:uc-choice', 'U11', 'display: ε_K := 1.4589·10⁻¹⁰, ε_+ := 1.459·10⁻¹⁰ (on P-D0 T6)'),
 ('lem:uc-admissible', 'U12', 'the constants at the new choice; ε_K < 0.998ε_Υ ≤ ε_g − 2ε added; ε′_0 = 5e-15 (U12-U14, on P-D0 T7-T9)'),
 ('eq:uc-deltas', 'U12', 'display: Δβ_0 = 1.4559836589·10⁻¹⁰ (on P-D0 T7)'),
 ('lem:uc-lambda', 'U15', 'N̄_Λ := 3,683,190,611, the count of cor:is-flat; k̄_max = 2,817,643,822,898,538,579, d̄_Φ = 228,357,817,884 (on P-D0 T12, whose larger N̄_Λ is no longer needed)'),
 ('lem:uc-n-iota', 'U16', 'N_ι = 5,188,959,638,229,843,970,554,286,700 < 5.18896e27 at N̄_Λ = 3,683,190,611 (U16, U17)'),
 ('prop:uc-explicit', 'U18', 'recomputed at ε_K = 1.4589e-10: L_<, L_>, R_b, the decimals and D_e = 1.41633e20; ε_+ < 1e-9 in the T_2 bound'),
 ('eq:uc-counts', 'U18', 'display: N < 6.86821e9, T < 2.35143e19, T_2 < 2.06047e16'),
 ('thm:uc-integer', 'U19', '"with the index sets of def:uc-choice"; D_acc < 7.12778e37, D_NM < 1.42556e38, 21D_NM + 6 < 2.99367e39; eq:uc-lower stated for the index sets as constructed, beside 1.403e20 at every choice; 3R > 1.40639e20 at the choice, D_e < 1.0071 · 3R'),
 ('eq:uc-lower', 'U19', 'now introduced as the bound for the index sets as constructed (cor:is-lower)'),
 ('prop:uc-dependence', 'U20', 'P-UB3 Part 1: hypothesis 4k̄_max + 24 > I_base + 22,119 removed (D′_* with max(T_11, T_12)); ε_+ < 1e-13 replaced by ε_K < 0.998ε_Υ; either family of index sets'),
 ('rem:uc-missing', 'U21', 'L_> = 6,868,208,953, C_lev < 1.0378e28, all of D_acc but less than 3.12e28'),
 ('cor:is-lower', 'U22', 'the clause and sentence at ε_K = 1.6747e-17 (the former choice) removed (U22, U22b)'),
 ('sec:cs', 'U23', 'opening: c_0 < 6N_ι + 8.64e20, C_* < 3.11338e28'),
 ('eq:cs-clev', 'U24', 'C_lev = 10,377,919,276,459,687,944,791,764,540'),
 ('eq:cs-iterations', 'U25', 'I_base = 161,579,883,606,166,913'),
 ('lem:cs-rest', 'U26', 'd̄_Φ = 228,357,817,884'),
 ('prop:cs-cstar', 'U27', '"with the choices of def:uc-choice"; recomputed at N̄_Λ = 3,683,190,611'),
 ('eq:cs-cstar', 'U27', 'C_* = 31,133,758,693,167,165,978,342,162,162 < 3.11338e28'),
 ('rem:cs-sharpness', 'U27', 'all but less than 8.64e20 is 6N_ι; next term < 8.411e20; L_>C_lev all of D_acc but less than 3.12e28'),
 ('sec:cs-small', 'U28', 'R_base = 161,579,883,606,189,010'),
 ('lem:cs-sharp', 'U29', 'D_♭ = 71,277,718,119,225,469,720,805,142,747,913,308,950 < 7.12778e37 (U29, U30)'),
 ('eq:cs-sharp', 'U29', 'D_♭ < 7.12778e37'),
 ('lem:uc-small-orders', 'U31', '"with the choices of def:uc-choice"; k̂_0 = 3,200,585,392,700; D_* < 1.0378e28; X_12 = 11,270,575,291,594,154,340 > R_base + 22 (U31-U35)'),
 ('eq:uc-small', 'U33', 'D_* = 10,377,919,287,730,263,270,654,748,746'),
 ('rem:uc-small-reading', 'U36', 'D′_* = 71,277,718,098,469,630,550,670,708,708,947,562,256 < 7.12778e37'),
 ('prop:uc-d-small', 'U37', '"with the choices of def:uc-choice"; (b) d_NM < 7.12778e37, N_NM < 1.4969e39; (c) d_NM < 1.42556e38, N_NM < 2.99367e39 (U37-U39)'),
 ('prop:uc-data-order', 'U40', '(d) at the choices of def:uc-choice: K < 3.13622e39; fixed seminorms K < 1.5682e39; K > 22d > 3.094058e21; 1.27642e43 < K* < 3.93435e79 (U40, U41)'),
 ('sec:tr', 'U41a', 'opening: the section keeps the index sets as constructed; the smaller sets are shown to serve at the computational point only'),
 ('thm:tr-transfer', 'U42', '(iii): N̄_Λ := N̄(h), N₁ removed, as prop:uc-dependence no longer needs it (the index sets as constructed are P-D0 T16)'),
 ('rem:tr-scope', 'U43a', '(iii) concerns the index sets as constructed; ε_ind(h) < 1.45e-19; the lower bounds of (ii) and prop:tr-mu-small for the index sets as constructed (U43a, U43)'),
 ('sec:tr-proof', 'U44a', '(iii): lem:uc-admissible with the index sets as constructed; ε_K < μ(h) ≤ μ_G < 0.998ε_Υ in place of N₁ (U44a, U44, U45)'),
 ('prop:tr-fail', 'U46', 'ε_ind(h) < 1.45e-19 gives more than 1.4268e38, for 0 < |h − h_c| < 1.447e-25'),
 ('sec:tr-exceptional', 'U47', 'the paragraph after prop:tr-mu-small: exceeds 1.42556e38 for h ≤ 4.71e-20'),
 ('sec:introduction-scope', 'U49', 'd > 1.403e20 at every choice and 1.2250e27 for the index sets as constructed; d < 1.42556e38 at one choice of the index sets, weights, orders and inner products'),
 ('thm:settling', 'U50', 'the paragraph after the theorem: d < 1.42556e38, K < 3.13622e39 at one choice of the index sets, weights, orders and inner products'),
 ('sec:further-results', 'U50a', 'the item on the constants: "of the index sets"; the bounds at other h for the index sets as constructed'),
 ('sec:scope-constants', 'U51', 'upper bounds at the smaller index sets: d < 1.42556e38, N_NM < 2.99367e39, K < 3.13622e39; the sentence on other h for the index sets as constructed (U51-U53)'),
]
CW03 = ('the theorems chapter, constants item (03-theorems, no label of its own beyond the list): "of the index sets"; the '
        'transfer for the index sets as constructed (U50a)')
base_len = len(H.split('\n'))
lines_P = P
cw = []
for lab, key, note in ROWS:
    n = base_len + starts[key]
    cw.append('    %s\tpaper/reader/proofs/P-UB3.md@PENDING:%d\tP-UB3, text %s\t%s' % (lab, n, key, note))
P += cw
P += ['', 'Without a crosswalk label: 00-front (U48); the front matter has no labels.', '']
T = open(os.path.join(HERE, 'tail3.md'), encoding='utf-8').read().rstrip('\n').replace('@@LABELS@@', LABN)
text = H + '\n' + '\n'.join(P) + '\n' + T + '\n'
open(os.path.join(HERE, 'P-UB3.md'), 'w', encoding='utf-8').write(text)
L = text.split('\n')
# verify the PENDING line numbers
for lab, key, note in ROWS:
    n = base_len + starts[key]
    b = [x for x in out if x['key'] == key][0]
    assert L[n - 1] == b['newl'][0], (key, L[n - 1][:50], b['newl'][0][:50])
bad = [(i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith('    ') ]
print('long lines (outside crosswalk rows):', bad)
print('md5', hashlib.md5(text.encode()).hexdigest(), len(L), 'lines')
