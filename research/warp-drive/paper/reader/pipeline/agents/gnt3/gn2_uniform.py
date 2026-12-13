"""GN2 numerics.
(a) Leaf-wise estimate on a thin shell D between two leaves that are leaves of BOTH states:
    ratio ||sigma[U'] - sigma[U]||_{L2(D, r<delta)} / ||H[U'] - H[U]||_{L2(D, r<2 delta)} as the width w -> 0.
(b) Obstruction to a uniform extension operator from a thin shell of R^4: the least H^1(R^4) norm of an
    extension of f = 1 from {R <= |x| <= R + w}, divided by ||f||_{H^1(shell)}."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import iv, kv, ivp, kvp
from leafmodel import leaf, sigma_on, H0field, f_vol

delta, rmax = 0.2, 0.42
rg_s = np.linspace(1e-3, delta, 60)            # for sigma
rg_H = np.linspace(1e-3, 2*delta, 80)          # for H
def bump(s):
    x = np.atleast_1d((2*np.asarray(s, float) - 1)/0.7); out = np.zeros_like(x); m = np.abs(x) < 1
    out[m] = np.exp(1 - 1/(1 - x[m]**2))
    return out if np.ndim(s) else out[0]

def run(w, eps=1e-5, zin=1.5, NL=31):
    zout = zin + w
    hin = leaf(H0field, zin, rmax); hout = leaf(H0field, zout, rmax)
    def s_of(zz, rr):
        a = hin.sol(rr)[0]; b = hout.sol(rr)[0]
        return (zz - a)/(b - a)
    Hp = lambda zz, rr: H0field(zz, rr) + eps*bump(s_of(zz, rr))*np.cos(3.0*rr/(2*delta))
    # check: the boundary leaves are leaves of the perturbed state
    e_in = np.max(np.abs(leaf(Hp, zin, rmax).sol(rg_H)[0] - hin.sol(rg_H)[0]))
    e_out = np.max(np.abs(leaf(Hp, zout, rmax).sol(rg_H)[0] - hout.sol(rg_H)[0]))
    # base table
    lam0 = np.linspace(zin - 0.02*w - 1e-3, zout + 0.02*w + 1e-3, 61)
    H0tab = np.array([leaf(H0field, l, rmax).sol(rg_s)[0] for l in lam0])
    S0tab = np.array([sigma_on(H0field, leaf(H0field, l, rmax), rg_s) for l in lam0])
    # perturbed leaves
    lam1 = np.linspace(zin, zout, NL)
    sols1 = [leaf(Hp, l, rmax) for l in lam1]
    H1tab = np.array([s.sol(rg_s)[0] for s in sols1])
    S1tab = np.array([sigma_on(Hp, s, rg_s) for s in sols1])
    inside = (H1tab.min(axis=0) >= hin.sol(rg_s)[0] - 1e-12).all() and (H1tab.max(axis=0) <= hout.sol(rg_s)[0] + 1e-12).all()
    ds = np.zeros_like(H1tab)
    for j, rr in enumerate(rg_s):
        inv = CubicSpline(H0tab[:, j], lam0)        # base label as a function of z at this r
        sig0 = CubicSpline(lam0, S0tab[:, j])
        ds[:, j] = S1tab[:, j] - sig0(inv(H1tab[:, j]))
    dzdl = np.gradient(H1tab, lam1, axis=0)
    vol = f_vol(H1tab, rg_s[None, :])
    nsig = np.sqrt(np.trapezoid(np.trapezoid(ds**2*vol*dzdl, lam1, axis=0), rg_s))
    # ||dH|| on D, r < 2 delta, with the base foliation
    lamH = np.linspace(zin, zout, 41)
    Zt = np.array([leaf(H0field, l, rmax).sol(rg_H)[0] for l in lamH])
    dH = np.array([eps*bump(s_of(Zt[i], rg_H))*np.cos(3.0*rg_H/(2*delta)) for i in range(len(lamH))])
    dzdlH = np.gradient(Zt, lamH, axis=0)
    nH = np.sqrt(np.trapezoid(np.trapezoid(dH**2*f_vol(Zt, rg_H[None, :])*dzdlH, lamH, axis=0), rg_H))
    return nsig/nH, e_in, e_out, inside, np.max(np.abs(ds))/eps

import sys
print('(a) leaf-wise estimate on the shell between two common leaves')
for w in (0.2, 0.05, 0.0125, 0.003125):
    ratio, e1, e2, ins, mx = run(w)
    print(f'  w={w:<8} ratio ||d sigma||/||d H|| = {ratio:.5f}   boundary leaves moved by {max(e1,e2):.1e}   '
          f'perturbed leaves stay in D: {ins}   sup|d sigma|/eps = {mx:.4f}', flush=True)

print('(b) least H^1(R^4) extension of f=1 from the shell {5 <= |x| <= 5+w}, over ||f||_{H^1(shell)}')
for w in (1.0, 0.1, 0.01, 0.001, 1e-4):
    Ri, Ro = 5.0, 5.0 + w
    # radial solutions of -Delta phi + phi = 0 in R^4: I_1(r)/r (regular), K_1(r)/r (decaying)
    din = (ivp(1, Ri)/iv(1, Ri) - 1/Ri)            # phi'/phi at Ri^- for I1(r)/r
    dout = (kvp(1, Ro)/kv(1, Ro) - 1/Ro)           # phi'/phi at Ro^+ for K1(r)/r (negative)
    cap = Ri**3*din - Ro**3*dout + (Ro**4 - Ri**4)/4
    shell = (Ro**4 - Ri**4)/4
    print(f'  w={w:<7} ratio = {np.sqrt(cap/shell):9.3f}    ratio*sqrt(w) = {np.sqrt(cap/shell)*np.sqrt(w):.4f}')
