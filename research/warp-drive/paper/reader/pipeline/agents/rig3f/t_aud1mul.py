"""RIG-AUD1's case M1 (aud1/tests/test_tmk_mul.py), copied into rig3f for t_fast.py, with two more layouts aimed at
rig3f's own order of summation.

M1: in rig2's and rig3c's tmk.py, TMK.S() and Adeg() are float sums of KC coefficients (numpy adds the rows of axis 0
one after another), which can fall short of the exact sums by (KC - 1)U relative, and __mul__ used them unrounded.
Instance: a = a pure radius A (every coefficient 0), b = polynomial with nonnegative coefficients, radius U.  The
function A (b_p(delta) + U) is a member of a * b, and at delta = (1, 1, 1), where every monomial is 1, its value is
A (sum_q c_q + U).  The product's polynomial part is exactly 0, so its radius must be at least that.  Checked in exact
rationals, over the audit's ten values of A, for both products a * b and b * a.

Layouts of b: 'aud1' (the audit's: c_0 = 1, every other coefficient U); 'top' (in the top-degree block one coefficient
1 followed by coefficients 0.99 U, all other coefficients 0) and 'all' (the same in every degree block): rig3f forms the
degree sums A_d as a matrix product and S = sum_d A_d, so these are the layouts in which its sums lose most (measured:
up to 4.95 U at K = 2, 'top').

usage: python3 t_aud1mul.py CODEDIR    one line per (K, layout); exit 1 if any instance is not contained."""
import sys, os
from fractions import Fraction as Fr
import numpy as np

U = 2.0 ** -53
AS = [1.0, 1.0 + 2 * U] + [1.0 + 2 * U * k for k in (3, 7, 11, 2**40 + 5, 2**46 + 1, 2**47 - 3, 2**48 - 1, 3 * 2**47 + 1)]
LAYOUTS = ('aud1', 'top', 'all')


def layout(TK, K, lay):
    idx = TK._tables(K)[0]
    deg = np.array([sum(a) for a in idx])
    cb = np.zeros((len(idx), 2))
    if lay == 'aud1':
        cb[0] = 1.0; cb[1:] = U
    else:
        for d in ([K] if lay == 'top' else range(K + 1)):
            w = np.nonzero(deg == d)[0]
            cb[w[0]] = 1.0; cb[w[1:]] = 0.99 * U
    return cb


def case(TK, K, lay):
    """(worst shortfall in units of U, > 0 means NOT contained; the A where it occurs; S() as computed; exact sum)"""
    TK.set_order(K)
    cb = layout(TK, K, lay); kc = cb.shape[0]
    ex = sum(Fr(float(z)) for z in cb[:, 0])
    worst, wA = -float('inf'), None
    for A in AS:
        a = TK.TMK(np.zeros((kc, 2)), np.full(2, A))
        b = TK.TMK(cb.copy(), np.full(2, U))
        need = Fr(A) * (ex + Fr(U))
        for p in (a * b, b * a):
            assert not np.any(p.c)
            rel = float((need - Fr(float(p.rad[0]))) / need) / U
            if rel > worst:
                worst, wA = rel, A
    s = float(TK.TMK(cb.copy(), np.full(2, U)).S()[0])
    return worst, wA, s, ex


if __name__ == '__main__':
    code = os.path.abspath(sys.argv[1])
    sys.path.insert(0, code)
    import tmk as TK
    bad = 0
    for K in (2, 3, 4):
        for lay in LAYOUTS:
            w, A, s, ex = case(TK, K, lay)
            bad += w > 0
            print('%s K=%d %-4s S() %.17g (exact %.17g): worst radius %s by %.2f U (A = %r) -> %s'
                  % (os.path.basename(code), K, lay, s, float(ex), 'short' if w > 0 else 'clear', abs(w), A,
                     'CONTAINMENT FAILS' if w > 0 else 'contained'))
    sys.exit(1 if bad else 0)
