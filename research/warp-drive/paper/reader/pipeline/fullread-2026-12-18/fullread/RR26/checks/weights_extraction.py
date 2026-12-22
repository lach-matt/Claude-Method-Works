#!/usr/bin/env python3
"""RR26: weight bookkeeping in the proof of prop:iii-i6-2-1 (Steps 3-5), exact arithmetic.

Each cited result is encoded as the input/output map its statement gives (as read in the chapters):
  prop:ii-g1-3-3 (1)  f in H^(I, iota, K)(M')  ->  f^ in H^(min(I,iota)-e, iota-1, ((0,0),K-1))
                      needs K in (0,inf)\\N and I >= iota - min(K, 1-e)
  prop:iii-g4-5-1     f in H^(ls+1, a, ((k0,0),lz))  ->  remainder in H^(ls+1, a + eps_U - e, ((k0,0),lz)),
                      u in H^(ls-e, a-2, a-3); window -eps_ind < w := lz - a + 2
  lem:iii-i2-4-2      input (bs+1, bt+2, bz), alpha+2 := bt - bz in (0,1), bs < 3/2
                      -> output (bs-e, bt, bz)
  prop:ii-g1-3-5 (1)  v in (bs, bi-1, ((0,0),bK-1)) -> F^-1 v in (min(bs,bi)-e, bi, bK)
  lem:iii-i2-2-1 (1)  u|Omega- in (bI, bi, bK), d_t u in (bI, bi+1, bK+1) -> u in (bI, min(bi, bI-e), ((0,0),bK))
The text's values are asserted with symbolic eps; then the step that uses the tf gain is evaluated at the
explicit constants of the paper (chapter 71) to show where the stated range exceeds the proved one.
"""
from fractions import Fraction as Fr
import sympy as sp

e, eU, eI, aK = sp.symbols('epsilon epsilon_Upsilon epsilon_ind alpha_K', positive=True)

# Step 3.2: g~ in (5/2-e, 2-e, ((0,0), aK-2)); prop:iii-g4-5-1 with a := 2-e, ls := 3/2-e, lz := aK-2, k0 = 0
a = 2 - e
ls = sp.Rational(3, 2) - e
lz = aK - 2
w = sp.simplify(lz - a + 2)
assert sp.simplify(w - (aK - 2 + e)) == 0, w           # text: w = alpha_K - 2 + eps
u_out = (ls - e, a - 2, a - 3)
assert [sp.simplify(x) for x in u_out] == [sp.Rational(3, 2) - 2*e, -e, -1 - e]   # text line 1345
tf_remainder_by_cited_prop = sp.expand(a + eU - e)       # alpha + eps_Upsilon - eps (eq:iii-g4-5-1)
tf_remainder_in_text = sp.expand(2 + eI - 2*e)           # eq:iii-i6-2-5 as printed
print('tf weight of f4 by prop:iii-g4-5-1 :', tf_remainder_by_cited_prop)
print('tf weight of f4 as printed         :', tf_remainder_in_text)
print('difference (printed - proved)      :', sp.simplify(tf_remainder_in_text - tf_remainder_by_cited_prop))

# Step 3.3/3.4 with the gain the cited proposition gives
bt = eU - 2*e           # beta_tf (text: eps_ind - 2 eps)
bz = aK - 2
cond = sp.simplify(bt - bz)   # must lie in (0,1) for lem:iii-i2-4-2
print('Step 3.4 needs  0 <', cond, '< 1')

# Explicit constants of chapter 71 (rem:ec-gauge-gap, lem:s14-delta50)
eU_val = Fr(14619, 10**14)                  # 1.4619e-10
eI_lo = Fr(1941370568463, 10**20)           # delta_50 > 1.941370568463e-8
aK_val = 2 + Fr(1, 10**8)                   # inside the stated range (2, min(a_K, 2+eps_ind, 5/2)) if a_K > aK_val
assert 2 < aK_val < 2 + eI_lo < Fr(5, 2)
for eps_val in [Fr(1, 10**12), Fr(1, 10**15)]:
    val = eU_val - 2*eps_val - (aK_val - 2)
    print(f'  at eps_U=1.4619e-10, eps_ind>1.9414e-8, alpha_K=2+1e-8, eps={float(eps_val):.0e}:'
          f' beta_tf - beta_zf = {float(val):.4e}  (in (0,1)? {0 < val < 1})')
    assert not (0 < val < 1)
print('  ratio eps_ind / eps_U >', float(eI_lo / eU_val))

# Rest of Steps 3.5-5, with the text's numbers (independent of the gain)
# eq:iii-i6-2-3 via prop:ii-g1-3-3 (1): f_flat in (l_I+1, 4-e, alpha_K), l_I >= 2
lI = sp.Integer(2)
I_, io, K = lI + 1, 4 - e, aK
assert sp.simplify(I_ - (io - sp.Min(K, 1 - e).subs(aK, sp.Rational(9, 4)))) >= 0
out = (sp.Min(I_, io) - e, io - 1, K - 1)
print('eq:iii-i6-2-3 weights (l_I = 2):', out, ' text: (3-2e, 3-e, ((0,0),alpha_K-1)) [scf 3-e >= 3-2e]')

# Step 3.4 output (lem:iii-i2-4-2), with the gain written generically as g
g = sp.symbols('g', positive=True)
bs = sp.Rational(3, 2) - 2*e
out34 = (bs - e, g - 2*e, aK - 2)
print('Step 3.4 output:', out34, ' text (g = eps_ind): (3/2-3e, eps_ind-2e, alpha_K-2)')

# Step 4: prop:ii-g1-3-5 (1) on u1 in (3/2-3e, 1-2e, ((0,0), alpha_K-2))
bs4, bi4, bK4 = sp.Rational(3, 2) - 3*e, 2 - 2*e, aK - 1
out4 = (sp.Min(bs4, bi4) - e, bi4, bK4)
assert sp.simplify(out4[0].subs(e, sp.Rational(1, 100)) - (sp.Rational(3, 2) - 4*sp.Rational(1, 100))) == 0
print('Step 4 u_reg:', (sp.Rational(3, 2) - 4*e, bi4, bK4), ' text: (3/2-4e, 2-2e, alpha_K-1)')

# Step 5: prop:ii-g1-3-5 (1) on F(d_t u_sing) in (N, 2-e, ((0,0), alpha_K-2)); N large
N = sp.Integer(100)
bi5 = 3 - e
out5 = (sp.Min(N, bi5) - e, bi5, aK - 1)
print('Step 5 d_t u_sing:', out5, ' text: (3-2e, 3-e, alpha_K-1)')
# lem:iii-i2-2-1 (1): a priori on Omega_- from u_hi + u_reg: I 3/2-4e, iota 2-2e
bI, bi = sp.Rational(3, 2) - 4*e, 2 - 2*e
need_dt = (bI, bi + 1, aK - 2 + 1)
assert sp.simplify(out5[0] - need_dt[0]).subs(e, sp.Rational(1, 100)) >= 0
assert sp.simplify(out5[1] - need_dt[1]) == e
out_sing = (bI, sp.Min(bi, bI - e), '((0,0), alpha_K-2)')
print('Step 5 u_sing:', (bI, sp.Rational(3, 2) - 5*e, out_sing[2]), ' text: (3/2-4e, 3/2-5e, ((0,0),alpha_K-2))')
print('OK')
