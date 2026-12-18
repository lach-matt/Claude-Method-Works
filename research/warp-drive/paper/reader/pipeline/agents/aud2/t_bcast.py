"""RIG-AUD2: TMK.einsum with a size-1 (broadcast) index dimension.  numpy's einsum broadcasts it, and so does tmk's
dense path; the term-list path (_spein) builds its term list from the stored shapes and drops the broadcast terms.
Reference: exact rational evaluation (fractions) of the numpy-semantics contraction of the polynomial parts at points,
and the claimed enclosure |f(delta) - p_out(delta)| <= rad_out.  Usage: python3 t_bcast.py CODEDIR"""
import sys, os
from fractions import Fraction as Fr
CODE = os.path.abspath(sys.argv[1])
sys.path.insert(0, CODE)
import numpy as np
import tmk as TK

TK.set_order(2)
KC = TK.kc()
idx = TK._tables(2)[0]
rng = np.random.default_rng(7)
n = 2
ac = rng.uniform(0.5, 1.0, (KC, n, 3, 1)); ar = np.zeros((n, 3, 1))
bc = rng.uniform(0.5, 1.0, (KC, n, 4, 5)); br = np.zeros((n, 4, 5))
A = TK.TMK(ac, ar); B = TK.TMK(bc, br)

def run(force_dense):
    old = TK.SPARSE_FRACTION
    TK._PLAN.clear()
    if force_dense:
        TK.SPARSE_FRACTION = -1.0
    try:
        return TK.einsum('pab,pbc->pac', A, B)
    finally:
        TK.SPARSE_FRACTION = old

def poly(c, d):
    s = Fr(0)
    for q, al in enumerate(idx):
        m = Fr(1)
        for i in range(3):
            m *= Fr(d[i]) ** al[i]
        s += Fr(float(c[q])) * m
    return s

pts = [(1.0, 1.0, 1.0), (-1.0, 0.5, 0.25), (0.3, -0.7, 1.0)]
for name, force in (('default (term list chosen)', False), ('dense path', True)):
    R = run(force)
    used_sp = (not force) and any(True for _ in TK._PLAN.values() if _ is not False)
    worst = Fr(0); bad = 0
    for p in range(n):
        for a in range(3):
            for c in range(5):
                for d in pts:
                    # numpy-semantics reference: sum over b = 0..3 of a[p, a, 0] * b[p, b, c]  (a broadcast along b)
                    f = sum(poly(ac[:, p, a, 0], d) * poly(bc[:, p, bb, c], d) for bb in range(4))
                    e = abs(f - poly(R.c[:, p, a, c], d))
                    r = Fr(float(R.rad[p, a, c]))
                    if e > r:
                        bad += 1
                        worst = max(worst, e / r if r else Fr(10 ** 9))
    print('%-28s term list used: %-5s  violations %d of %d  worst |f - p|/rad %.3g' %
          (name, used_sp, bad, n * 3 * 5 * len(pts), float(worst)))
ref = np.einsum('pab,pbc->pac', ac[0], bc[0])
print('numpy einsum shape', ref.shape, '; c0 default vs dense, entry (0,0,0):', run(False).c[0, 0, 0, 0], run(True).c[0, 0, 0, 0], ref[0, 0, 0])
