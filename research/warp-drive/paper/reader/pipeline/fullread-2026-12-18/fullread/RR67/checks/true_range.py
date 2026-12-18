"""At one point of G and one kind: the value of f_ab for the printed approximant and the first-order range of f_ab
over all approximants of the kind (coefficients within eps0 of the printed ones):
   f(C~) +/- eps0 * sum_ijk |d f / d C_ijk|,
the gradient taken by central differences in the fifty field values y = d^delta F(c) (|delta| <= 2), and
dy/dC_ijk = d^delta(T_i T_j T_k)(c) exactly.  Orientation, plus an explicit approximant: C = C~ - eps0 sign(grad),
whose f_ab is then evaluated in interval arithmetic (rigorous).
Usage: python3 true_range.py work/tables.pkl KIND p q r COMPONENT"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import flint
from flint import arb
from centre import Grid, arb2iv, cheb_mat
from cheb import gfact, all_derivs, N, dmat
from jets import Ctx, Jet
from rules import residual, xi_bounds
flint.ctx.prec = 200
T = pickle.load(open(sys.argv[1], 'rb'))
kind, p, q, r = map(int, sys.argv[2:6]); comp = sys.argv[6]
ts = [arb(2 * p - 23) / 24]; ss = [arb(2 * q - 23) / 24]
c = 1 - (arb.pi() / 32).cos()
d = [c * (arb(3) / 2) ** k for k in range(10)] + [arb(1) / 4]
xsall = [-1 + (d[k] + d[k + 1]) / 2 for k in range(10)] + [arb(-3) / 4 + (2 * j + 1) * arb(3) / 32 for j in range(8)] \
        + [1 - (d[k] + d[k + 1]) / 2 for k in range(9, -1, -1)]
xs = [xsall[r]]
grid = Grid(ts, ss, xs)
DELTAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
ctx = Ctx(0)

def field_values(coefs):
    """exact (arb) values y[F,delta] = d^delta F(c) for integer coefficient arrays (scaled 1e-18)."""
    y = {}
    for F in 'RmnWs':
        ders = all_derivs(coefs[F], 2)
        for dl in DELTAS:
            lo, hi = grid.values(ders[dl], dl)      # gives F~_delta = d^delta F / delta!
            g = gfact(dl)
            y[(F, dl)] = (lo.reshape(-1)[0] * g, hi.reshape(-1)[0] * g)
    return y

xl, xh = arb2iv(xs); ql, qh = xi_bounds(ts[0], ts[0])
def evalf(ylo, yhi, n):
    fj = {k: Jet.const(ctx, ylo[k], yhi[k], n) for k in ylo}
    f, _ = residual(fj, Jet.const(ctx, np.full(n, xl[0]), np.full(n, xh[0]), n),
                    Jet.const(ctx, np.full(n, ql), np.full(n, qh), n))
    return f

base = {F: T['coef'][(kind, F)] for F in 'RmnWs'}
y0 = field_values(base)
keys = list(y0.keys())
mid = {k: 0.5 * (y0[k][0] + y0[k][1]) for k in keys}
# central differences, vectorised: 2*50 + 1 evaluations
n = 2 * len(keys) + 1
ylo = {k: np.full(n, mid[k]) for k in keys}
hs = {}
for i, k in enumerate(keys):
    h = 1e-7 * max(1.0, abs(mid[k]))
    hs[k] = h
    ylo[k][1 + 2 * i] += h; ylo[k][2 + 2 * i] -= h
f = evalf(ylo, ylo, n)
fm = 0.5 * (f[comp].lo[0] + f[comp].hi[0])
grad = {k: (fm[1 + 2 * i] - fm[2 + 2 * i]) / (2 * hs[k]) for i, k in enumerate(keys)}
print('f_%s(printed approximant) ~ %.10e' % (comp, fm[0]))
# dy/dC: for field F, delta: d^delta (T_i T_j T_k)(c) = T_i^(d1)(t) T_j^(d2)(s) T_k^(d3)(x)
def tder(nmax, a, x):
    out = []
    for i in range(nmax + 1):
        e = np.array([0] * (nmax + 1), dtype=object); e[i] = 1
        D = dmat(nmax)
        for _ in range(a): e = D.dot(e)
        # evaluate sum e_l T_l(x)
        T0, T1 = 1.0, x; vals = [1.0, x]
        for l in range(2, nmax + 1): T0, T1 = T1, 2 * x * T1 - T0; vals.append(T1)
        out.append(sum(float(e[l]) * vals[l] for l in range(nmax + 1)))
    return np.array(out)
tv, sv, xv = float(ts[0].mid()), float(ss[0].mid()), float(xs[0].mid())
eps0 = 5e-19
tot = 0.0
sign = {}
for F in 'RmnWs':
    G = np.zeros((25, 31, 16))
    for dl in DELTAS:
        G += grad[(F, dl)] * np.einsum('i,j,k->ijk', tder(24, dl[0], tv), tder(30, dl[1], sv), tder(15, dl[2], xv))
    tot += np.abs(G).sum()
    sign[F] = np.sign(G)
print('first-order range: f +/- %.6e  -> [%.10e, %.10e]' % (eps0 * tot, fm[0] - eps0 * tot, fm[0] + eps0 * tot))
# explicit approximants pushing f down / up: C = C~ -/+ eps0 sign(G); in integers of 1e-18 units: z -/+ 0.5 sign
for s_, name in ((-1, 'down'), (1, 'up')):
    coefs = {}
    for F in 'RmnWs':
        z2 = 2 * base[F] + s_ * sign[F].astype(int).astype(object)      # twice the coefficient, in 1e-18 units
        coefs[F] = z2
    y = {}
    for F in 'RmnWs':
        ders = all_derivs(coefs[F], 2)
        for dl in DELTAS:
            lo, hi = grid.values(ders[dl], dl)
            g = gfact(dl)
            y[(F, dl)] = (np.array([lo.reshape(-1)[0] * g / 2]), np.array([hi.reshape(-1)[0] * g / 2]))
    ylo1 = {k: np.nextafter(y[k][0], -np.inf) for k in y}; yhi1 = {k: np.nextafter(y[k][1], np.inf) for k in y}
    f1 = evalf(ylo1, yhi1, 1)
    print('approximant pushed %s: f_%s in [%.10e, %.10e] (rigorous enclosure for this one approximant)'
          % (name, comp, f1[comp].lo[0, 0], f1[comp].hi[0, 0]))
