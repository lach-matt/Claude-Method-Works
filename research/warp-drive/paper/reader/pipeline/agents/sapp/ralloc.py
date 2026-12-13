"""S-APP (computed on the seed geometry, as G0's epsconv.py): the source norm eps for a pointwise residual bound that
grows with the areal radius, |f_ab| <= f (R/Rref)^p, against the uniform bound |f_ab| <= f.  The ratio is the factor by
which f must be lowered to keep eps fixed when the far field is relaxed by (R/Rref)^p."""
import numpy as np
def seedRW(U, V):
    rhs = np.exp(V - 2 * U) * (U + 1) / (U - 1)
    lo = np.full(U.shape, 1 + 1e-15); hi = np.full(U.shape, 60.0)
    for _ in range(200):
        mid = 0.5 * (lo + hi); fm = np.exp(2 * mid) * (mid - 1) / (mid + 1)
        lo = np.where(fm > rhs, lo, mid); hi = np.where(fm > rhs, mid, hi)
    R = 0.5 * (lo + hi)
    O2 = (R + 1) ** 2 * U ** 2 * np.exp(V - 2 * U - 2 * R) / (2 * R ** 2 * (U - 1) ** 2)
    return R, O2
for ustar in (-1.1, -2.0):
    xi = np.linspace(np.arcsinh(-9 / 0.002), np.arcsinh((ustar + 1) / 0.002), 400)
    u = -1 + 0.002 * np.sinh(xi); v = np.linspace(0.5, 3.5, 301)
    U, V = np.meshgrid(u, v, indexing='ij'); R, O2 = seedRW(U, V); c = (1 - 1 / U ** 2) / 2
    def eps(fp):
        ric = np.sqrt(8) * np.sqrt(72) * fp / R ** 4
        No = np.sqrt(np.trapezoid(O2 ** 2 * (2 * ric) ** 2 * 2 * np.pi ** 2 * R ** 3, v, axis=1))
        Ni = np.sqrt(np.trapezoid(c * O2 ** 2 * (2 * ric) ** 2 * 2 * np.pi ** 2 * R ** 3, u, axis=0))
        return 2 * (np.trapezoid(No, u) + np.trapezoid(Ni, v))
    e0 = eps(np.ones_like(R)); Rref = R.min()
    print('u* = %.1f: eps/f uniform = %.0f (G0: 231 at u* = -1.1); Rmin %.3f, Rmax %.2f' % (ustar, e0, Rref, R.max()))
    for p in (1.0, 1.5, 2.0, 2.5):
        e = eps((R / Rref) ** p)
        print('   f (R/Rmin)^%.1f: eps/f = %.0f, ratio %.2f -> f lowered by %.2f decades; far field relaxed by up to %.2f decades'
              % (p, e, e / e0, np.log10(e / e0), p * np.log10(R.max() / Rref)))
