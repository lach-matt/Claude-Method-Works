"""R-PHI-C, F3's cause: at the builder's seed-1 A(1,0) cell (and A(0,0)'s), nested at the common corner, how much of each
Taylor model is remainder -- (a) in the background jets themselves (local Chebyshev re-expansion, order-3 TMK), (b) in
the reciprocal/sqrt arguments of Side (rho/a, the quantity TMK recip's remainder a^-(K+2) rho^(K+1) grows with), (c) in
Side's outputs.  Float diagnostic of the enclosures only.  usage: fdiag.py"""
import sys, os, math, numpy as np
CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code')
sys.path.insert(0, CODE)
import phic as PH
from phic import TK, C3, CL, mul, smul, tr
TK.set_order(3)
bg = CL.Background(1)
N = 3


def cellset(t0, s0, x0, dt=1):
    """cells nested at corner (t0, s0, x0): thin, iso5, iso4, t4 (t 2^-4, s,x 2^-7) -- half-widths, so width 2h"""
    th = 2.0 ** -24
    hw = {'thin': (th, th, th), 'iso6': (2**-6,) * 3, 'iso5': (2**-5,) * 3, 'iso4': (2**-4,) * 3,
          't4': (2**-4, 2**-7, 2**-7), 't5': (2**-5, 2**-7, 2**-7)}
    names = list(hw)
    cells = np.array([[sorted([t0, t0 + dt * 2 * h[0]]), [s0, s0 + 2 * h[1]], [x0, x0 + 2 * h[2]]] for h in hw.values()])
    return names, cells


def frac(T):
    """per cell: (remainder radius) / (spread), and spread / |c0|"""
    sp = T.spread(); r = np.asarray(T.rad)
    return r / np.maximum(sp, 1e-300), sp / np.maximum(np.abs(T.c[0]), 1e-300)


for label, corner, dt in (('A(1,0) s1 (t12 corner)', (-0.20346307754516602, -1.0, -0.25), -1), ('A(0,0) s1', (-0.91692, -0.5625, 0.5), 1)):
    names, cells = cellset(*corner, dt=dt)
    side = 'A' if corner[2] + 0.25 <= 0 else 'B'
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    print('==', label, 'corner', corner, 'side', side)
    idx = PH.basisN(N)
    print(' (a) background jets: max over fields of rad/spread, by jet order |alpha| (u,v,x derivatives)')
    for o in range(N + 1):
        row = []
        for ic in range(len(names)):
            m = 0.0
            for k in ('R', 'm', 'n', 'W', 's'):
                for ia, a in enumerate(idx):
                    if sum(a) != o: continue
                    rf, sf = frac(F[k].c[ia])
                    m = max(m, rf[ic])
            row.append('%s %.3g' % (names[ic], m))
        print('   order %d:' % o, ', '.join(row))
    print('   value (order 0) spread/|c0| per field:', {k: ['%.3g' % v for v in frac(F[k].c[0])[1]] for k in ('R', 'W', 's')})
    Sd = PH.Side(F, Ut, Xt, N, side)
    C = Sd.C
    R, m, n, W, s = (F[k] for k in ('R', 'm', 'n', 'W', 's'))
    if side == 'B':
        print('   (side B: (b) skipped)')
    else:
        x, xp1, om = C.x, C.xp1, C.om
        P = smul(smul(mul(xp1, m), 2.0) - mul(om, n), 1 / 3)
        Q = smul(smul(mul(om, n), 2.0) - mul(xp1, m), 1 / 3)
        Rsq = mul(R, R)
        Cc = smul(C.g.c[(2, 2)], 0.25)
        RP = mul(R, P.exp())
        D = mul(RP, RP) + smul(mul(xp1, Cc), 8.0)
        args = {'R^4': mul(Rsq, Rsq), 'om': om, 'D': D, 'RP': RP, 'Rsq om e2Q/2': smul(mul(mul(Rsq, om), smul(Q, 2.0).exp()), 0.5),
                'T2': Sd.T2}
        print(' (b) reciprocal / sqrt arguments, value coefficient: rho/a (a = min |range|), per cell')
        for nm, A in args.items():
            V = A.c[0]
            rho, lo, hi = V._hull3()
            a = np.minimum(np.abs(lo), np.abs(hi)); bad = (lo <= 0) & (hi >= 0)
            print('   %-14s' % nm, ', '.join('%s %s' % (names[i], 'CONTAINS 0' if bad[i] else '%.3g' % (rho[i] / a[i])) for i in range(len(names))))
    print(' (c) Side outputs: absup of the value coefficient relative to the thin cell')
    for nm, A in (('irho', Sd.irho), ('T2', Sd.T2)):
        v = tr(A, 0).c[0].absup()
        print('   %-6s' % nm, ', '.join('%s %.4g' % (names[i], v[i] / v[0]) for i in range(len(names))))
    for q in range(8):
        mx = np.zeros(len(names))
        for I, Fq in Sd.W[q].c.items():
            mx = np.maximum(mx, tr(Fq, 0).c[0].absup())
        print('   W_%d   ' % q, ', '.join('%s %.4g' % (names[i], mx[i] / max(mx[0], 1e-300)) for i in range(len(names))))
    sys.stdout.flush()
