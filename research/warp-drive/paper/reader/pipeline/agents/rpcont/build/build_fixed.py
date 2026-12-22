import re, sys
sys.path.insert(0, sys.argv[1])
from wraplib import wrap, check
S = sys.argv[2]
orig = open(S + '/rpcont/P-CONT.orig.md', encoding='utf-8').read()
t = orig

def once(s, old, new):
    n = s.count(old)
    if n != 1: raise SystemExit('count %d for: %s' % (n, old[:80]))
    return s.replace(old, new)

def join(par): return ' '.join(l.strip() for l in par.split('\n'))

# ---------- 1. the insertion block ----------
m = re.search(r'Inserted text \(101 lines\):\n\n```text\n(.*?)\n```', t, re.S)
ins = m.group(1)
pars = ins.split('\n\n')
def modpar(i, pairs):
    p = join(pars[i])
    for o, n in pairs: p = once(p, o, n)
    pars[i] = '\n'.join(wrap(p))
# lead
modpar(0, [('the hypotheses of the level-four existence theorem [[thm:tl5-hfaleph4]] hold',
            'the hypotheses of the last of the level-four existence theorems, [[thm:tl5-hfaleph4]], hold'),
           ('on the first stage for u ≤ −11/10', 'on the first stage for −10 ≤ u ≤ −11/10')])
idx = {k: i for i, p in enumerate(pars) for k in ['*Step 1', '*Step 2', '*Step 3', '*Step 4', '*Step 5'] if p.startswith(k)}
modpar(idx['*Step 1'], [(
 'Indeed, an element (i, j) of the case needs a certificate when its use interval U_ij has a point in D^κ '
 '([[sec:appc-norm]]), and every element does: at the corner',
 'Indeed, every element (i, j) of the case has a point of its use interval U_ij in D^κ, and so carries targets and a '
 'certificate ([[sec:appc-norm]]): at the corner')])
step3 = (
 '*Step 3 (the hypotheses of [[thm:tl5-hfaleph4]]).* Take N = 4 and the setting of that theorem with the data and the '
 'choice of options of the case ([[sec:appc-outcomes]]): the μ of the case, Θ_Ω, U_Ω and the choice of options stated '
 'there, fixed with the other choices, and the exponent θ, ϑ₁, ϑ₂, 𝔰₁, 𝔰_♭, 𝔵^(z,Ξ), the rates a_o, a_i, the free '
 'functions of [[lem:tl5-hfxi-choices]], the numbers of [[eq:appc-split]], r_ℵ and s_ℵ, and numbers k₃^Ξ ≥ '
 'sup_(D^κ) k₃ and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)] with 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ), k₃ and '
 '𝔰_(θ,Θ) being as in [[def:tl5-hftheta-constants]], all of which are entered with the targets '
 '[[pending:computational-appc-targets]]. By (b) of [[lem:tl5-hfxi-theta]], which holds in the setting of '
 '[[thm:tl5-hfaleph4]] ([[rem:tl5-hfaleph-what]]), 𝔰₁ satisfies [[eq:tl5-hftheta-s1]], as that setting asks. By '
 '[[lem:appc-closing]], (a) and (c) of [[thm:tl5-hfaleph4]] hold if ϱ ≤ ϱ^♯/10, 𝒮[s₄[2R̂ic]] ≤ s_ℵ ε^♯/10, '
 'δ_w ≤ ε^♯ and η₀ ≤ η₀^♯. The first two hold because every certificate of the case lies below its allocated target '
 '[[pending:computational-appc-1a]] [[pending:computational-appc-2d]] [[pending:computational-appc-1d]]: by '
 '[[sec:appc-norm]] this gives ϱ ≤ ϱ_t and 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢], and ϱ_t ≤ ϱ^♯/10 and 2f 𝒮₀[𝒢] ≤ s_ℵ ε^♯/10 by '
 'the definition of the targets ([[sec:appc-outcomes]]). The last two are [[lem:appc-data]] [[pending:lem-appc-data]], '
 'with the enclosures of η₀ and δ_w of the case [[pending:computational-appc-data-1a]] '
 '[[pending:computational-appc-data-2d]] [[pending:computational-appc-data-1d]], η₀ and δ_w being formed with the G^♯ '
 'of Step 2. Hypothesis (b), that (1 − ϑ₁) a_o and (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N), follows by (a) '
 'of [[lem:tl5-hfxi-rates]], as in its (c), from the positive semidefiniteness of the matrices 𝔘_ℓ formed there with '
 'these rates on the sets of a finite covering of D^κ, which holds for the case [[pending:computational-appc-rates-1a]] '
 '[[pending:computational-appc-rates-2d]] [[pending:computational-appc-rates-1d]]. As the left side of '
 '[[eq:tl5-hf-admissible]] is nondecreasing in the rates, E_o^N and E_i^N being nonnegative, and 0 < 1 − ϑ₁ < 1 and '
 '0 < 1 − ϑ₂ < 1, a_o and a_i are then admissible for (𝔅_N, E_o^N, E_i^N), as the setting asks.')
pars[idx['*Step 3']] = '\n'.join(wrap(step3))
modpar(idx['*Step 4'], [(
 'Through the proofs that it repeats, back to those of [[thm:tl5-hfc]] and [[thm:tl5-hf4]], the solution is given by '
 '[[lem:tl5-hfc-cont]], the form of [[lem:tl5-continuation]] with a threshold below 2A, applied with y_σ the weighted '
 'norm Y_σ of [[def:tl5-hf-norm]]: (H1), (H2) and (H4) are given by the a priori estimate at level four and the '
 'persistence of its bounds, and (H3) by the closing condition [[eq:tl5-hfaleph-closing4]] and Y_(1/2) = 0.',
 'Through the proofs it repeats, back to those of [[thm:tl5-hfc]] and [[thm:tl5-hf4]], that theorem obtains g from '
 '[[lem:tl5-hfc-cont]], the form of [[lem:tl5-continuation]] with a threshold below 2A, applied with y_σ the weighted '
 'norm Y_σ of [[def:tl5-hf-norm]].')])
modpar(idx['*Step 5'], [(
 'and (W1)–(W4) of [[def:tl5-wg-data]] are conditions at the points of N⁺ and of N₀ ∪ N₁, which for u* = −2 is part of '
 'N₀ ∪ N₁ for u* = −11/10.',
 'and (W1)–(W4) of [[def:tl5-wg-data]], stated there with N₀⁺ and N⁺ in place of N₀ and N, are conditions at the points '
 'of N⁺ alone.')])
newins = '\n\n'.join(pars)
check(newins.split('\n'))
nlines = len(newins.split('\n'))
t = t.replace(m.group(0), 'Inserted text (%d lines):\n\n```text\n%s\n```' % (nlines, newins))

# ---------- 2. site blocks ----------
def site_block(t, head):
    i = t.index(head)
    j = t.index('New (', i)
    k = t.index('```text\n', j) + len('```text\n')
    e = t.index('\n```', k)
    return j, k, e
def set_site(t, head, newlines):
    j, k, e = site_block(t, head)
    hdr_end = t.index('\n', j)
    check(newlines)
    return t[:j] + 'New (%d lines):' % len(newlines) + t[hdr_end:k] + '\n'.join(newlines) + t[e:]
def get_site(t, head):
    j, k, e = site_block(t, head)
    return t[k:e]

# 2.6 the remark
rem = get_site(t, '### 2.6.')
rp = rem.split('\n\n')
p0 = join(rp[0]); p1 = join(rp[1])
p0 = once(p0, 'and bound the corresponding quantities of [[thm:tl5-hfaleph4]] over D^κ ([[lem:appc-closing]]);',
          'and bound the corresponding quantities of [[thm:tl5-hfaleph4]] over D^κ ([[sec:appc-norm]], [[lem:appc-closing]]);')
p0 = once(p0, '|g − ĝ|_k̂ < κ_m/2 and 𝔰 ≤ (31/40) 𝔰₁ on D^κ(D).',
          '|g − ĝ|_k̂ < κ_m/2 and 𝔰 ≤ (31/40) 𝔰₁ on D^κ(D), 𝔰 being the quantity that [[thm:tl5-hf4]] bounds.')
p1 = once(p1, 'whose constants are at most those of the theorems it sharpens, so that their hypotheses imply its and not conversely;',
          'whose constants are at most those of [[thm:tl5-hflambda4]] with the same choice of options, so that the '
          'hypotheses of that theorem imply its, the converse not being asserted;')
t = set_site(t, '### 2.6.', wrap(p0) + [''] + wrap(p1))

# 2.9 chapter 01
s01 = ('high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a '
 'prescribed wavelength of 10 l5; there existence holds where the solution is the seed and on a strip beyond it whose '
 'width is not estimated ([[thm:ten-l5]]), and, at either seed, on the region {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2} less two '
 'slivers of width at most 3/100 in u and 9/100 in v, in the wave gauge relative to an explicit reference metric '
 '([[thm:tl5-beyond]]). [[ch:scope]] collects these statements.')
t = set_site(t, '### 2.9.', wrap(s01))
# 2.10 abstract
s00 = ('curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5 '
 'there is no separation of scales, existence holding where the solution is the seed, on a strip beyond it, and, in the '
 'wave gauge relative to an explicit reference metric, on an explicit region crossed by the incoming wave.')
t = set_site(t, '### 2.10.', wrap(s00))
# 2.11 chapter 03 list item
s03 = ('- *Physical wavelengths.* An upper bound for λ0 at a numerical point, and an approximate value, which is not proved, '
 'of the first stage\'s mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5 '
 'there is no separation of scales, and existence holds where the solution is the seed, on a strip beyond it whose width '
 'is not estimated ([[thm:ten-l5]]), and at either seed on the tilted domain of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}, in '
 'the wave gauge relative to an explicit reference metric ([[thm:tl5-beyond]]).')
w = s03.split(' ', 1)
t = set_site(t, '### 2.11.', wrap(w[1], first='- ', rest='  '))
# 2.12 chapter 90
s90 = ('([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. Beyond the strip the continuation lemma, '
 'which applies stage by stage, needs an a priori estimate on a whole region, the axes included, and a closing condition '
 '([[lem:tl5-continuation]]). The residual bounds proved for the two explicit metrics of [[sec:tl5-residuals]] hold at '
 'points and on boxes of a region not of that form; those of the explicit reference metrics of [[app:approximant]] hold '
 'on boxes that cover the region, and with them the hypotheses of the last existence theorem at level four of '
 '[[ch:ten-l5]] hold. So at either seed a smooth vacuum metric that induces the data exists on the tilted domain of '
 '{−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}, the region less two slivers of width at most 3/100 in u and 9/100 in v, in the '
 'wave gauge relative to such a metric ([[thm:tl5-beyond]]). It is not claimed in the double-null gauge, which would '
 'need the hypotheses of [[thm:tl5-dn]] for the reference metric, nor on any other region beyond the strip '
 '([[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of its constraint '
 '([[lem:tl5-cip-shift]]). The size of the constant of a linear estimate on a numerical solution at the first seed, and '
 'with it how far the closing condition of the continuation lemma lies from the residual bounds of '
 '[[sec:tl5-residuals]], is a numerical observation that no proof uses ([[rem:tl5-constants]]).')
t = set_site(t, '### 2.12.', wrap(s90))
open(S + '/rpcont/build/stage1.md', 'w', encoding='utf-8').write(t)
print('stage1 ok', len(t.split('\n')))
