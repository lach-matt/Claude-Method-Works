import re
ORIG = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC.md'
L = open(ORIG, encoding='utf-8').read().split('\n')
def lines(a, b): return L[a - 1:b]           # 1-based inclusive
def rep(block, old, new, count=1):
    s = '\n'.join(block)
    assert s.count(old) == count, (old[:60], s.count(old))
    return s.replace(old, new).split('\n')

opening = '''## Appendix. The certified approximant {#app:approximant}

This appendix defines the explicit metric ĝ that serves as the background of the continuation argument of
[[sec:tl5-beyond]], states and proves the procedure by which its residual is bounded, and records the bounds obtained.
The coefficients of ĝ are not printed. They are defined by an exactly specified rule ([[sec:appc-rule]]): a finite
sequence of operations on integers, each stated with its rounding, so that every correct execution of it gives the same
integers. [[sec:appc-digest]] fixes a canonical form of these integers and a digest of it, and [[sec:appc-spot]] gives
the digests and values at which an execution of the rule can be checked. The paper thus contains the complete
definition of the approximant, though not its coefficients. A reader who carries out the rule, and has the formulas of
[[ch:ten-l5]] and of this appendix and any arithmetic of intervals with exact rational end points, can repeat every
step.

The metric is defined at each seed of [[def:tl5-seeds]] on one of two regions,

    D_A := [−10, −2] × [1/2, 7/2],      D* := [−10, −11/10] × [1/2, 7/2],                              {#eq:appc-regions}

in the coordinates (u, v), times S³. The cases are named by the seed and the region: (1, D_A), (2, D*) and (1, D*); the
case (2, D_A) is defined in the same way, and the approximant of (2, D*) serves on D_A as well. Everything below is
stated for a case; the seed enters through the constant λ̂ of the rule and through the targets.'''.split('\n')

defn = lines(16, 128)
defn = rep(defn, '### The printed approximant {#sec:appc-definition}', '### The approximant {#sec:appc-definition}')
defn = rep(defn, '''The layout is admissible if c_i + d < c_(i+1) − d and c′_j + d′ < c′_(j+1) − d′ for all i and j, and if U_ij lies in
[m_i − (9/10)h_i, m_i + (9/10)h_i] × [m′_j − (9/10)h′_j, m′_j + (9/10)h′_j] for every element.

So each element is used only on the inner nine tenths of its box in t and σ.''',
'''The layout is admissible if c_i + d < c_(i+1) − d and c′_j + d′ < c′_(j+1) − d′ for all i and j, and if for every
element U_ij lies in [α_i, m_i + (9/10)h_i] × [α′_j, m′_j + (9/10)h′_j], where α_i := m_i − (9/10)h_i for i ≥ 2,
α₁ := m₁ − h₁, and likewise α′_j := m′_j − (9/10)h′_j for j ≥ 2 and α′₁ := m′₁ − h′₁.

So each element is used only on the inner nine tenths of its box in t and σ, except at the two characteristic edges
ξ = ξ₀ (u = −10) and v = 1/2, where the first boxes begin and are used up to their ends.''')
s = '\n'.join(defn)
a = s.index('**Definition {#def:appc-layouts}**'); b = s.index('**Definition {#def:appc-pou}**')
s = s[:a] + '''**Definition {#def:appc-layouts}** (The layouts.) In every case n_v = 2, c′₁ = 2, d′ = 3/80, and the v-boxes are
[1/2, 21231/10000] and [18769/10000, 7171/2000]. The ξ-parameters are:

    case        n_ξ   breakpoints c_i     d        ξ-boxes [m_i − h_i, m_i + h_i]
    (1, D_A)    2     −801/100            11/200   [−1821/200, −7891/1000], [−813/100, −3421/500]
    (2, D_A)    2     −801/100            11/200   [−1821/200, −7891/1000], [−813/100, −3421/500]
    (2, D*)     2     −343/50             14/125   [−1821/200, −827/125], [−1421/200, −4473/1000]
    (1, D*)     3     −761/100, −611/100  3/40     [−1821/200, −7447/1000], [−7777/1000, −5943/1000],
                                                   [−6273/1000, −4517/1000]

The first ξ-box of every case begins at −1821/200, 2.02 × 10⁻⁵ below ξ₀ = −9.104979…. In u the ξ-boxes of D_A are
[−10.000, −3.673] and [−4.395, −1.936] to three decimals; those of the second seed on D* are [−10.000, −1.747] and
[−2.218, −1.088], and those of the first seed on D* are [−10.000, −2.715], [−3.385, −1.381] and [−1.530, −1.092]. At
u = −10 and v = 1/2 the boxes begin at the edge of the region (the first ξ-box 2 × 10⁻⁴ before it in u); at the other
edges they extend beyond the region by about one twentieth of their length, and the approximant is only required to be
small in the region. Each layout is admissible, as the numbers show.

''' + s[b:]
defn = s.split('\n')
defn = rep(defn, '''**Definition {#def:appc-approximant}** (The printed approximant.) For each element (i, j) and each F ∈ {R, m, n, W, s}
the tables give an integer p = p_(ij,F) and integers z_abk = z^(ij,F)_abk for (a, b, k) in a finite set I_(ij,F) of
triples of nonnegative integers. Put''',
'''**Definition {#def:appc-approximant}** (The approximant.) For each element (i, j) and each F ∈ {R, m, n, W, s} the
rule of [[sec:appc-rule]] gives an integer p = p_(ij,F) and integers z_abk = z^(ij,F)_abk for (a, b, k) in a finite set
I_(ij,F) of triples of nonnegative integers. Put''')
defn = rep(defn, 'Let ĝ be the printed approximant of a case', 'Let ĝ be the approximant of a case')
defn = rep(defn, 'exact, whatever the printed integers.', 'exact, whatever the integers.')
defn = rep(defn, '''whatever the printed integers. The tables are
printed for κ = 4.''', '''whatever the integers. The rule is
stated for κ = 4.''')

rule = []
for f in ['rule_part1.md', 'rule_part2_head.md']:
    rule += open(f, encoding='utf-8').read().strip('\n').split('\n') + ['']
disp = open('rhs_display.txt', encoding='utf-8').read().rstrip('\n').split('\n')
last = disp[-1]; pad = 121 - len(last) - len('{#eq:appc-rhs}')
assert pad >= 4, pad
disp[-1] = last + ' ' * min(pad, 20) + '{#eq:appc-rhs}'
rule += disp
rule += ['', 'The outputs are X_R, X_m, X_n, X_W and X_s; they stand for ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s',
         '([[rem:appc-rhs-origin]]).']
for f in ['rule_part2_tail.md', 'iteration.md', 'rule_part3.md']:
    rule += open(f, encoding='utf-8').read().strip('\n').split('\n') + ['']

digest = open('digest.md', encoding='utf-8').read().rstrip('\n').split('\n')   # ends with the sec:appc-regular heading
cert = lines(173, 496)
cert = rep(cert, '#### Exact operations on the printed coefficients {#sec:appc-exact}', '#### Exact operations on the coefficients {#sec:appc-exact}')
cert = rep(cert, 'exact rational combinations of the printed integers evaluated at the nodes', 'exact rational combinations of the integers z evaluated at the nodes')
cert = rep(cert, 'same field to the accuracy of the tables,', 'same field to the accuracy of the rule,')
cert = rep(cert, 'given by [[prop:appc-element-bound]] and [[prop:appc-overlap]], printed rounded upward,', 'given by [[prop:appc-element-bound]] and [[prop:appc-overlap]], stated rounded upward,')
spot = open('spot.md', encoding='utf-8').read().rstrip('\n').split('\n')
body = opening + [''] + defn + [''] + rule + [''] + digest + cert + spot
open('body_appendix.md', 'w', encoding='utf-8').write('\n'.join(body) + '\n')
print('appendix lines', len(body), 'max length', max(len(l) for l in body))
for i, l in enumerate(body, 1):
    if len(l) > 121: print('LONG', i, len(l), l[:60])
