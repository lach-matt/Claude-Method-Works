"""The intervals J^F_gamma(c) of lem:tl5-centre on tensor grids of points, from the printed coefficients alone.

F~_gamma(c) = sum_ijk C~^(F,gamma)_ijk T_i(c1) T_j(c2) T_k(c3) / gamma!  is evaluated in arb ball arithmetic
(python-flint, 200 bits) through three matrix contractions, and converted to float64 intervals rounded outward.
r_gamma(c) = (eps0/gamma!) prod_d sum_l (1^(gamma_d)_(n_d))_l |T_l(c_d)| is evaluated the same way and rounded up.
"""
import numpy as np
import flint
from flint import arb, arb_mat
from math import factorial
from cheb import N, ones_vec, all_derivs, gfact

flint.ctx.prec = 200
NINF, PINF = -np.inf, np.inf

def dn(x, k=1):
    for _ in range(k): x = np.nextafter(x, NINF)
    return x

def up(x, k=1):
    for _ in range(k): x = np.nextafter(x, PINF)
    return x

def arb2iv(xs):
    """List/array of arb -> (lo, hi) float arrays, rounded outward."""
    lo = np.array([float(x.lower()) for x in xs]); hi = np.array([float(x.upper()) for x in xs])
    return dn(lo, 2), up(hi, 2)

def cheb_mat(n, pts):
    """(n+1) x len(pts) arb_mat of T_i(pts)."""
    M = arb_mat(n + 1, len(pts))
    for r, x in enumerate(pts):
        T0, T1 = arb(1), x
        M[0, r] = T0
        if n >= 1: M[1, r] = T1
        for i in range(2, n + 1):
            T0, T1 = T1, 2 * x * T1 - T0
            M[i, r] = T1
    return M

class Grid:
    def __init__(self, ts, ss, xs):
        self.ts, self.ss, self.xs = ts, ss, xs
        self.Tt = cheb_mat(N[0], ts); self.Ts = cheb_mat(N[1], ss); self.Tx = cheb_mat(N[2], xs)
        self.shape = (len(ts), len(ss), len(xs))
        self._rad1 = {}

    def values(self, Cg, gamma):
        """Enclosure (lo, hi) arrays of shape (nt, ns, nx) of sum C T T T * 1e-18 / gamma!  (C integer array 25x31x16)."""
        nt, ns, nx = self.shape
        A = arb_mat(25 * 31, 16, [int(v) for v in Cg.reshape(-1)])
        M1 = A * self.Tx                       # (775, nx)
        out = np.empty((nt, ns, nx), dtype=object)
        TtT = self.Tt.transpose()              # (nt, 25)
        scale = arb(1) / (arb(10) ** 18 * gfact(gamma))
        for r in range(nx):
            M2 = arb_mat(25, 31)
            for i in range(25):
                for j in range(31):
                    M2[i, j] = M1[i * 31 + j, r]
            M3 = TtT * (M2 * self.Ts)          # (nt, ns)
            for p in range(nt):
                for q in range(ns):
                    out[p, q, r] = M3[p, q] * scale
        lo, hi = arb2iv(out.reshape(-1))
        return lo.reshape(nt, ns, nx), hi.reshape(nt, ns, nx)

    def rad1(self, d, a):
        """sum_l (1^(a)_(n_d))_l |T_l(c_d)| for every grid coordinate along axis d, as arb list."""
        key = (d, a)
        if key not in self._rad1:
            n = N[d]; v = ones_vec(n, a)
            T = (self.Tt, self.Ts, self.Tx)[d]; pts = (self.ts, self.ss, self.xs)[d]
            self._rad1[key] = [sum((int(v[l]) * abs(T[l, r]) for l in range(n + 1)), arb(0)) for r in range(len(pts))]
        return self._rad1[key]

    def radius(self, gamma):
        """Upper bounds for r_gamma(c) on the grid, float array (nt, ns, nx)."""
        eps0 = arb(5) / arb(10) ** 19
        a = self.rad1(0, gamma[0]); b = self.rad1(1, gamma[1]); c = self.rad1(2, gamma[2])
        g = gfact(gamma)
        nt, ns, nx = self.shape
        out = np.empty((nt, ns, nx))
        for p in range(nt):
            for q in range(ns):
                ab = a[p] * b[q] * eps0 / g
                for r in range(nx):
                    out[p, q, r] = float((ab * c[r]).upper())
        return up(out, 2)

def J_intervals(grid, coef, gammas):
    """dict gamma -> (lo, hi) of J^F_gamma(c) on the grid, for one field's integer coefficient array."""
    maxo = max(sum(g) for g in gammas)
    ders = all_derivs(coef, maxo)
    out = {}
    for g in gammas:
        flo, fhi = grid.values(ders[g], g)
        r = grid.radius(g)
        out[g] = (dn(flo - r), up(fhi + r))
    return out
