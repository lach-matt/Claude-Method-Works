#!/usr/bin/env python3
"""R2-M (second reader of RR26): the constants behind RR26-M1 and the weight chain of Steps 3.2-3.5 of
prop:iii-i6-2-1, in exact rational arithmetic, with negative controls.

Encodings (read from the chapters, not from any program in the repository):
  prop:iii-g4-5-1 (36-s17:1634-1639): forcing tf-weight a  ->  remainder tf-weight a + eps_U - eps'
                                       (window: -eps_ind < w; the gain is eps_U, the window constant eps_ind)
  prop:iii-h-3-2 (37-s18:334-338, eq:iii-h-1-1): needs alpha + 2 in (0, 1) (|dx| weight); in mu_b weights the input
                                       weight is alpha + 4 and the output weight alpha + 2
  lem:iii-i2-4-2 (38-s19:1626-1630):   needs beta_tf - beta_zf in (0, 1)
Constants (71-explicit-constants:62-65, 1366-1372, 1429-1435):
  eps_U = 1.4619e-10 admissible, every admissible eps_U < 1.46214e-10; delta_50 in (1.941370568463, ...64)e-8;
  at the computational point eps_ind = delta_50.
"""
from fractions import Fraction as Fr
import sys

ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)


# --- the constants -------------------------------------------------------------------------------------------
dM_lo, dM_hi = Fr(29239, 10**14), Fr(292428, 10**15)          # 2.9239e-10 < d_M < 2.92428e-10
eU = Fr(14619, 10**14)                                         # 1.4619e-10
eU_sup = Fr(146214, 10**15)                                    # 1.46214e-10
d50_lo, d50_hi = Fr(1941370568463, 10**20), Fr(1941370568464, 10**20)
check(dM_lo / 2 > eU, 'eps_U = 1.4619e-10 < d_M/2 (admissible)')
check(dM_hi / 2 == eU_sup, 'd_M/2 < 1.46214e-10 (every admissible eps_U below it)')
check(132 * eU_sup < Fr(19301, 10**12) < d50_lo, '132 * 1.46214e-10 < 1.9301e-8 < delta_50')
check(Fr(5, 171) - Fr(7, 240) == Fr(1, 13680), '5/171 - 7/240 = 1/13680')
check(Fr(4, 10**6) / 13680 > dM_lo and Fr(4, 10**6) / 13680 < dM_hi, 'z/13680 lies in the bracket of d_M')
print('   delta_50 / eps_U >', float(d50_lo / eU_sup), '(every admissible eps_U)')
check(eU < Fr(1, 2), 'eps_U < 1/2, so 2 + eps_U < 5/2: the cap 5/2 is implied once the range is 2 + eps_U')


# --- Steps 3.2-3.4 as a function of the gain g -----------------------------------------------------------------
def steps(aK, g, eps):
    """Return (ok, reason) for Steps 3.2-3.4 of prop:iii-i6-2-1 with tf gain g and loss eps."""
    a = 2 - eps                                   # prop:iii-g4-5-1 alpha
    w = (aK - 2) - a + 2                          # w = l_zf - alpha + 2
    if not (1 < a < 2):
        return False, 'alpha not in (1,2)'
    tf_f4 = a + g - eps                           # remainder tf-weight
    al2 = tf_f4 - 2                               # Step 3.3: alpha + 2 (|dx|) = mu_b weight - 2
    if not (0 < al2 < 1):
        return False, 'Step 3.3: alpha+2 = %s not in (0,1)' % float(al2)
    bt, bz = tf_f4 - 2, aK - 2                    # Step 3.4 input (bs+1, bt+2, bz)
    if not (0 < bt - bz < 1):
        return False, 'Step 3.4: beta_tf - beta_zf = %.4e not in (0,1)' % float(bt - bz)
    return True, 'tf(f4) = 2 + g - 2 eps; Step 3.4 margin %.3e' % float(bt - bz)


def exists_eps(aK, g):
    # scan eps = g * 2^-k, k = 2..60 (the conditions are monotone in eps, so a small eps decides)
    for k in range(2, 61):
        r = steps(aK, g, g / 2**k)
        if r[0]:
            return True, r[1]
    return False, steps(aK, g, g / 2**60)[1]


# The text as printed: gain eps_ind = delta_50.  The cited proposition: gain eps_U.
inside_gap = [2 + eU * Fr(3, 2), 2 + Fr(1, 10**9), 2 + Fr(1, 10**8), 2 + d50_lo * Fr(99, 100)]
for aK in inside_gap:
    pr, why_pr = exists_eps(aK, d50_lo)
    pv, why_pv = exists_eps(aK, eU)
    print('   alpha_K - 2 = %.4e: printed gain eps_ind -> %s (%s); proved gain eps_U -> %s (%s)'
          % (float(aK - 2), pr, why_pr, pv, why_pv))
    check(pr and not pv, 'alpha_K - 2 = %.3e in [eps_U, eps_ind): printed steps close, proved steps do not'
          % float(aK - 2))

# Corrected range: every alpha_K - 2 < eps_U has an eps that closes Steps 3.2-3.4 with the proved gain.
for frac in [Fr(1, 10**6), Fr(1, 2), Fr(9, 10), Fr(999, 1000)]:
    aK = 2 + eU * frac
    pv, why = exists_eps(aK, eU)
    check(pv, 'alpha_K - 2 = %.4f eps_U: proved gain closes Steps 3.2-3.4 (%s)' % (float(frac), why))

# Negative control: the checker must reject a gain of 0 (no improvement at tf) at every alpha_K > 2.
check(not exists_eps(2 + eU / 2, Fr(0))[0], 'control: gain 0 never closes Step 3.3 (alpha+2 = -2 eps < 0)')
# Negative control: alpha_K - 2 = eps_U exactly fails with the proved gain.
check(not exists_eps(2 + eU, eU)[0], 'control: alpha_K - 2 = eps_U fails with gain eps_U (open endpoint)')


# --- Step 3.5 / eq:iii-i6-2-9 with the corrected gain (and with the corrected zf-weight of lem:iii-i6-1-3) ---------
def step35(aK, g, eps, zf_first):
    """zf_first: zf-weight of the first component of L~^-1(0, E_k) (claimed 0, true -eps)."""
    e_k = 1 - eps                                   # e_k(sigma) = O(|sigma|^(1-eps)) adds 1-eps to tf and zf
    U_r = (2 - 2 * eps, zf_first + e_k)            # (tf, zf) of U_r; first component tf 1-eps
    pieces = {
        'sigma u3prime': (1 - eps, 1 - eps),        # u'_3 in (.,-eps,-eps) near zf and tf, times sigma
        'sigma chi u4': (1 + g - 2 * eps, 1 + 0 - eps),   # u_4 stationary of weight g-2eps; zf (0,0) -> -eps, x sigma
        'sigma u5': (1 + g - 2 * eps, 1 + (aK - 2)),
        'U_r': U_r,
    }
    need = 1 - 2 * eps
    res = all(tf >= need and zf >= need and zf > aK - 2 for tf, zf in pieces.values())
    return res, pieces


for zf_first, label in [(-Fr(1, 10**12), 'corrected zf-weight -eps of the first component'),
                        (Fr(0), 'zf-weight 0 as printed')]:
    eps = Fr(1, 10**12)
    aK = 2 + eU / 2
    zf = -eps if zf_first != 0 else Fr(0)
    r, pieces = step35(aK, eU, eps, zf)
    check(r, 'eq:iii-i6-2-9: every piece has tf- and zf-weight >= 1 - 2 eps > alpha_K - 2 (%s)' % label)

sys.exit(0 if ok else 1)
