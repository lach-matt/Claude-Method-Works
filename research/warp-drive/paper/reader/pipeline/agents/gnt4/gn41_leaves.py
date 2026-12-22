"""GN4-1 (optional part): rem:class-leaf-numerics repeated for a large state that is not a solution.

Metric gamma3 = A3 dz^2 + 2 C3 r dz dr + (B3 + D3 r^2) dr^2 + B3 r^2 dphi^2 (eq:class-m3-metric) with A3..D3
non-constant, O(1) away from flat; prescribed mean curvature H(z, r) of order one, depending on z, smooth and
even in r. Any such H is H_L[V] for some smooth state V (choose Theta_A); no phase is involved, so V is not a
solution. The leaves are the solutions of eq:class-leaf-volterra issued from the axis points (z0, 0).

Outputs (floating point, scipy solve_ivp, rtol 1e-11):
 (1) code check: a prescribed graph h is recovered from its own mean curvature;
 (2) foliation: d h / d z0 along the leaves, and the radius r_V up to which the leaves from z0 in I foliate;
 (3) the Lipschitz quotient of lem:class-leaf-differences (b) at a large reference V:
       Q := ||sigma_L[U] - sigma_L[V]||_{L^2(U_delta)} / ||H_U - H_V||_{L^2(U_2delta)},
     comparing at the same points x (so the shift of the foliation is included), for perturbations
     concentrating at the axis (eps -> 0) and for perturbations of decreasing amplitude.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

z, r, p = sp.symbols('z r p', real=True)
A3 = 1 + sp.Rational(2, 5) * z + sp.Rational(3, 10) * r**2
B3 = sp.Rational(6, 5) - sp.Rational(3, 10) * z + sp.Rational(1, 5) * r**2
C3 = sp.Rational(3, 10) + sp.Rational(1, 5) * z
D3 = sp.Rational(1, 4) + sp.Rational(1, 10) * z
det2 = A3 * (B3 + D3 * r**2) - C3**2 * r**2
NL = sp.sqrt(B3 + D3 * r**2 + 2 * C3 * r * p + A3 * p**2)
nuz = ((B3 + D3 * r**2) + C3 * r * p) / (sp.sqrt(det2) * NL)
nur = -(C3 * r + A3 * p) / (sp.sqrt(det2) * NL)
S = sp.sqrt(B3 * det2)                       # sqrt(det gamma3) = r S
Btil = (sp.diff(S * nuz, z) + sp.diff(S * nur, r)) / S   # partials at fixed p
aL = sp.diff(nur, p)                          # = -det2^(1/2)/N_L^3
# nu^r / r written without the 1/r: with p = r*y2
y2 = sp.Symbol('y2')
nur_over_r = (-(C3 + A3 * y2) / (sp.sqrt(det2) * NL)).subs(p, r * y2)
kphi_expr = nur_over_r + sp.Rational(1, 2) * (nuz.subs(p, r * y2) * sp.diff(sp.log(B3), z)
                                               + nur.subs(p, r * y2) * sp.diff(sp.log(B3), r))
f_Btil = sp.lambdify((z, r, y2), Btil.subs(p, r * y2), 'numpy')
f_aL = sp.lambdify((z, r, y2), aL.subs(p, r * y2), 'numpy')
f_nuor = sp.lambdify((z, r, y2), nur_over_r, 'numpy')
f_kphi = sp.lambdify((z, r, y2), kphi_expr, 'numpy')
f_det = sp.lambdify((z, r), det2, 'numpy')
# mean curvature of a graph z = h(r): H = aL h'' + nu^r/r + Btil  (lem:class-leaf (c))
hh = sp.Function('hh')(r)
H_of_graph = (aL * sp.diff(hh, r, 2) + (nur / r) + Btil).subs(p, sp.diff(hh, r))


def H_V(zz, rr):
    return 2.0 + 1.5 * zz + 1.0 * rr**2 + 0.8 * np.sin(3 * zz)


def make_rhs(Hfun):
    def rhs(rr, Y):
        h, w = Y   # w = h'/r
        Phi = (Hfun(h, rr) - f_nuor(h, rr, w) - f_Btil(h, rr, w)) / f_aL(h, rr, w) - w
        return [rr * w, Phi / rr]
    return rhs


def axis_slope(Hfun, z0):
    # regularity at r = 0: Phi(0, z0, w0) = 0, solve for w0 by secant on the r -> 0 limit
    rr = 1e-7
    def Phi(w):
        return (Hfun(z0, rr) - f_nuor(z0, rr, w) - f_Btil(z0, rr, w)) / f_aL(z0, rr, w) - w
    w0, w1 = 0.0, 1.0
    for _ in range(60):
        f0, f1 = Phi(w0), Phi(w1)
        if abs(f1 - f0) < 1e-300:
            break
        w0, w1 = w1, w1 - f1 * (w1 - w0) / (f1 - f0)
        if abs(w1 - w0) < 1e-15:
            break
    return w1


def leaf(Hfun, z0, rgrid):
    w0 = axis_slope(Hfun, z0)
    rs = 1e-6
    Y0 = [z0 + 0.5 * w0 * rs**2, w0]
    sol = solve_ivp(make_rhs(Hfun), (rs, rgrid[-1]), Y0, t_eval=np.maximum(rgrid, rs), rtol=1e-11, atol=1e-13,
                    method='DOP853')
    if not sol.success or sol.y.shape[1] != len(rgrid):
        return None, None
    return sol.y[0], sol.y[1]       # h, h'/r


def code_check():
    hk = sp.Rational(1, 10) + sp.Rational(3, 10) * r**2 - sp.Rational(1, 5) * r**4
    Hk = H_of_graph.subs(hh, hk).doit().subs(z, hk)
    fH = sp.lambdify(r, Hk, 'numpy')
    rg = np.linspace(0, 0.5, 201)
    Hfun = lambda zz, rr: fH(max(rr, 1e-12))
    h, w = leaf(Hfun, 0.1, rg)
    hex_ = sp.lambdify(r, hk, 'numpy')(rg)
    wex = sp.lambdify(r, sp.diff(hk, r) / r, 'numpy')(np.maximum(rg, 1e-12))
    print(f'(1) code check: max |h - h_exact| = {np.max(np.abs(h - hex_)):.2e}, '
          f'max |h\'/r - exact| = {np.max(np.abs(w - wex)):.2e}')


def family(Hfun, z0s, rg):
    Hs, Ws = [], []
    for z0 in z0s:
        h, w = leaf(Hfun, z0, rg)
        if h is None:
            return None, None
        Hs.append(h); Ws.append(w)
    return np.array(Hs), np.array(Ws)


def foliation(Hfun, label):
    rg = np.linspace(0, 0.6, 241)
    z0s = np.linspace(-0.45, 0.45, 181)
    Hs, Ws = family(Hfun, z0s, rg)
    dz = np.gradient(Hs, z0s, axis=0)
    inner = (z0s >= -0.3) & (z0s <= 0.3)
    mn = dz[inner].min(axis=0)
    rV = rg[np.argmax(mn <= 0)] if np.any(mn <= 0) else rg[-1]
    print(f'(2) {label}: min over z0 in [-0.3, 0.3] of dh/dz0 at r = 0.1, 0.25, 0.4, 0.6:',
          ', '.join(f'{mn[np.argmin(abs(rg - q))]:.4f}' for q in (0.1, 0.25, 0.4, 0.6)),
          f'; foliation up to r = {rV:.3f} (end of grid 0.6)' if rV == rg[-1] else f'; first crossing at r = {rV:.3f}')
    print(f'    leaf excursion: max |h - z0| over leaves and r <= 0.5: '
          f'{np.max(np.abs(Hs[:, rg <= 0.5] - z0s[:, None])):.4f}; max |h\'| = '
          f'{np.max(np.abs(Ws * rg[None, :])):.4f}')
    return rg, z0s, Hs, Ws


def sigma_on_box(Hfun, rg, z0s, zbox, rbox):
    Hs, Ws = family(Hfun, z0s, rg)
    sig = np.zeros((len(zbox), len(rbox)))
    for j, rr in enumerate(rbox):
        k = np.argmin(abs(rg - rr))
        assert abs(rg[k] - rr) < 1e-12
        col = Hs[:, k]
        assert np.all(np.diff(col) > 0), 'leaves not ordered (no foliation)'
        z0x = np.interp(zbox, col, z0s)                 # axis point of the leaf through (z, r)
        wx = np.interp(z0x, z0s, Ws[:, k])              # h'/r on that leaf at r
        rr_ = max(rr, 1e-9)
        kphi = f_kphi(zbox, rr_, wx)
        sig[:, j] = 0.5 * Hfun(zbox, rr_) - kphi       # sigma_L = H_L/2 - k_phi
    return sig


def l2(f, zb, rb):
    w = rb[None, :] * np.ones((len(zb), 1))
    return np.sqrt(np.trapezoid(np.trapezoid(f**2 * w, rb, axis=1), zb))


def lipschitz():
    rg = np.concatenate([np.linspace(0, 0.1, 401), np.linspace(0.1, 0.5, 401)[1:]])
    z0s = np.linspace(-0.55, 0.55, 441)
    zb1, rb1 = np.linspace(-0.15, 0.15, 61), rg[rg <= 0.25]        # U_delta
    zb2, rb2 = np.linspace(-0.3, 0.3, 121), rg[rg <= 0.5]          # U_2delta
    sV = sigma_on_box(H_V, rg, z0s, zb1, rb1)
    print('(3) Lipschitz quotients at the large reference V (weight r dr dz):')
    for eps in (0.2, 0.1, 0.05, 0.025):
        A = 0.01
        dH = lambda zz, rr, eps=eps: A * np.exp(-rr**2 / eps**2) * (1 + 0.5 * np.cos(4 * zz))
        HU = lambda zz, rr: H_V(zz, rr) + dH(zz, rr)
        sU = sigma_on_box(HU, rg, z0s, zb1, rb1)
        ZZ, RR = np.meshgrid(zb2, rb2, indexing='ij')
        q = l2(sU - sV, zb1, rb1) / l2(dH(ZZ, RR), zb2, rb2)
        ZZ1, RR1 = np.meshgrid(zb1, rb1, indexing='ij')
        q1 = l2(sU - sV, zb1, rb1) / l2(dH(ZZ1, RR1), zb1, rb1)
        print(f'    concentrating, eps = {eps:5.3f}, amplitude {A}: Q = {q:.5f}   (same box in the denominator: {q1:.5f})')
    for A in (0.4, 0.2, 0.1, 0.05, 0.025):
        dH = lambda zz, rr, A=A: A * np.exp(-rr**2 / 0.15**2) * (1 + zz)
        HU = lambda zz, rr: H_V(zz, rr) + dH(zz, rr)
        sU = sigma_on_box(HU, rg, z0s, zb1, rb1)
        ZZ, RR = np.meshgrid(zb2, rb2, indexing='ij')
        q = l2(sU - sV, zb1, rb1) / l2(dH(ZZ, RR), zb2, rb2)
        print(f'    amplitude A = {A:5.3f} (width 0.15, z-dependent): Q = {q:.5f}')
    # a perturbation that tilts the foliation: changes H at the axis linearly in z
    for A in (0.2, 0.1, 0.05):
        dH = lambda zz, rr, A=A: A * zz * np.ones_like(rr)
        HU = lambda zz, rr: H_V(zz, rr) + dH(zz, rr)
        sU = sigma_on_box(HU, rg, z0s, zb1, rb1)
        ZZ, RR = np.meshgrid(zb2, rb2, indexing='ij')
        q = l2(sU - sV, zb1, rb1) / l2(dH(ZZ, RR), zb2, rb2)
        print(f'    shear of the foliation dH = A z, A = {A:4.2f}: Q = {q:.5f}')


if __name__ == '__main__':
    code_check()
    foliation(H_V, 'large reference V')
    foliation(lambda zz, rr: 0.0 * zz + 0.0 * rr, 'H = 0 on the same metric')
    lipschitz()
