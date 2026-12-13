"""Field jets (R, m, n, W, s) on a grid, for: the exact seed (lem:tl5-seed), the chart-Pi approximant
(docket68/n1star/data/rcert5_C3R.npz, read only), and a provisional approximant on D* fitted to G0's runs."""
import numpy as np
from numpy.polynomial import chebyshev as Ch
from jets import Jet, compose_chart, basis

NPZ_R = '/home/user/Claude-Method-Works/research/warp-drive/docket68/n1star/data/rcert5_C3R.npz'
A_CH = 1.0 / 500


def seed(U, V, Xc, N):
    """exact seed: F(R) = e^{v-2u}(u+1)/(u-1), F(R) = e^{2R}(R-1)/(R+1), solved by Newton in jet arithmetic (u < -1)"""
    u = Jet.var(0, U, N); v = Jet.var(1, V, N)
    rhs = (v - 2 * u).exp() * (u + 1) / (u - 1)
    # initial value by bisection on the values
    r0 = rhs.val
    lo = np.full(U.shape, 1.0 + 1e-14); hi = np.full(U.shape, 60.0)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        f = np.exp(2 * mid) * (mid - 1) / (mid + 1)
        lo = np.where(f > r0, lo, mid); hi = np.where(f > r0, mid, hi)
    R = Jet.const(0.5 * (lo + hi), N)
    for _ in range(N + 3):
        Fv = (2 * R).exp() * (R - 1) / (R + 1)
        dF = 2 * R * R * (2 * R).exp() / ((R + 1) * (R + 1))
        R = R - (Fv - rhs) / dF
    E2W = (R + 1) * (R + 1) * u * u * (v - 2 * u - 2 * R).exp() / (2 * R * R * (u - 1) * (u - 1))
    W = 0.5 * E2W.log()
    Z = Jet.const(np.zeros(U.shape), N)
    return {'R': R, 'm': Z, 'n': Z, 'W': W, 's': Z}


def cheb_derivs(C, t, s, x, N):
    """all partial derivatives of order <= N of the Chebyshev tensor C at the tensor grid (t, s, x); returns dict
    alpha -> array (nt, ns, nx)"""
    idx, pos, pairs, fact = basis(N)
    out = {}
    cache = {}
    for a in idx:
        A = C
        for ax, pts in ((0, t), (1, s), (2, x)):
            key = (ax, a[ax])
            Cd = Ch.chebder(A, m=a[ax], axis=ax) if a[ax] else A
            Cm = np.moveaxis(Cd, ax, 0)
            Vm = Ch.chebvander(pts, Cm.shape[0] - 1)
            A = np.moveaxis(np.tensordot(Vm, Cm, axes=(1, 0)), 0, ax)
        out[a] = A
    return out


class Chart:
    """t = (xi - xi_a)/h - 1, xi = arsinh((u+1)/a); sigma = (2v - va - vb)/(vb - va)"""
    def __init__(self, ua, ub, va, vb, a=A_CH):
        self.a = a
        self.xa, self.xb = np.arcsinh((ua + 1) / a), np.arcsinh((ub + 1) / a)
        self.h = (self.xb - self.xa) / 2
        self.va, self.vb = va, vb

    def u_of_t(self, t):
        return -1 + self.a * np.sinh(self.xa + (t + 1) * self.h)

    def v_of_s(self, s):
        return (s * (self.vb - self.va) + self.va + self.vb) / 2

    def t_jet(self, U, N):
        u = Jet.var(0, U, N)
        z = (u + 1) / self.a
        xi = (z + (z * z + 1).sqrt()).log()          # arsinh for z < 0 also: use log(z + sqrt(z^2+1)) (stable enough?)
        return (xi - self.xa) / self.h - 1

    def s_jet(self, V, N):
        v = Jet.var(1, V, N)
        return (2 * v - (self.va + self.vb)) / (self.vb - self.va)


def asinh_jet(z):
    """arsinh as a jet, stable for large negative z: arsinh(z) = -arsinh(-z)"""
    z0 = z.val
    sgn = np.where(z0 < 0, -1.0, 1.0)
    w = z * sgn
    r = (w + (w * w + 1).sqrt()).log()
    return r * sgn


def approx_from_cheb(Cdict, chart, tg, sg, xg, N):
    """field jets from Chebyshev tensors in (t, sigma, x) on the tensor grid (tg, sg, xg)"""
    T3, S3, X3 = np.meshgrid(tg, sg, xg, indexing='ij')
    U = chart.u_of_t(T3); V = chart.v_of_s(S3)
    u = Jet.var(0, U, N)
    xi = asinh_jet((u + 1) / chart.a)
    tj = (xi - chart.xa) / chart.h - 1
    sj = chart.s_jet(V, N)
    xj = Jet.var(2, X3, N)
    F = {}
    for k in ('R', 'm', 'n', 'W', 's'):
        d = cheb_derivs(Cdict[k], tg, sg, xg, N)
        F[k] = compose_chart(d, tj, sj, xj, N)
    return F, U, V, X3


def pi_approx(tg, sg, xg, N, path=NPZ_R):
    Z = np.load(path)
    chart = Chart(-4.0, -1.1, 11 / 20, 8 / 5)
    return approx_from_cheb({k: Z[k] for k in Z.files}, chart, tg, sg, xg, N)
