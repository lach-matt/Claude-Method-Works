"""GN3 numerics: the non-local residual inherits the order of vanishing of the local mismatch at a face
section, IF the face section is a leaf of the approximate state; and it does not vanish at all if the face
section crosses the leaves (the obstruction S-T3 1.5 describes)."""
import numpy as np
from scipy.optimize import brentq
from leafmodel import leaf, sigma_on, H0field

zf, rmax, rx = 1.5, 0.45, 0.3
face = leaf(H0field, zf, rmax)                 # the face section: a leaf of the base ('true') state
hf = lambda rr: face.sol(rr)[0]

def delta_sigma(Hpert, d):
    """sigma[pert] - sigma[base] at the point x on the base leaf with axis point zf + d, at r = rx."""
    base = leaf(H0field, zf + d, rmax)
    zx = base.sol(rx)[0]
    s0 = sigma_on(H0field, base, rx)
    g = lambda lam: leaf(Hpert, lam, rx + 1e-3, dense=True).sol(rx)[0] - zx
    lam1 = brentq(g, zf + d - 0.05, zf + d + 0.05, xtol=1e-15)
    pert = leaf(Hpert, lam1, rx + 1e-3)
    return sigma_on(Hpert, pert, rx) - s0

print('GN3: face section a leaf of the approximate state; mismatch dH = c * (z - h_face(r))^m')
for m in (1, 2, 3, 4):
    c = 0.5
    Hp = lambda zz, rr, m=m: H0field(zz, rr) + c*np.sign(zz - hf(rr))*np.abs(zz - hf(rr))**m
    ds = [(d, delta_sigma(Hp, d)) for d in (0.08, 0.04, 0.02, 0.01, 0.005)]
    sl = [np.log(abs(ds[i+1][1]/ds[i][1]))/np.log(0.5) for i in range(len(ds)-1)]
    print(f'  m={m}: ' + '  '.join(f'd={d:.3f}: {s:+.3e}' for d, s in ds) + '   slopes ' + ' '.join(f'{x:.3f}' for x in sl))

print('GN3 negative control: mismatch vanishing to order m on a curve z = zf + kappa r^2 that is NOT a leaf')
kap_leaf = (hf(0.2) - zf)/0.04
for kap in (kap_leaf + 0.3,):
    for m in (2, 3):
        c = 0.5
        Phi = lambda zz, rr: zz - zf - kap*rr**2
        Hp = lambda zz, rr, m=m: H0field(zz, rr) + c*np.sign(Phi(zz, rr))*np.abs(Phi(zz, rr))**m
        # points x on the P side of the curve at distance d (measured at r = rx along z)
        out = []
        for d in (0.08, 0.04, 0.02, 0.01, 0.005, 0.0025):
            zx = zf + kap*rx**2 + d
            g0 = lambda lam: leaf(H0field, lam, rx + 1e-3).sol(rx)[0] - zx
            lam0 = brentq(g0, zx - 0.3, zx + 0.1, xtol=1e-15)
            s0 = sigma_on(H0field, leaf(H0field, lam0, rx + 1e-3), rx)
            g1 = lambda lam: leaf(Hp, lam, rx + 1e-3).sol(rx)[0] - zx
            lam1 = brentq(g1, zx - 0.3, zx + 0.1, xtol=1e-15)
            s1 = sigma_on(Hp, leaf(Hp, lam1, rx + 1e-3), rx)
            out.append((d, s1 - s0))
        print(f'  kappa_curve - kappa_leaf = {kap-kap_leaf:+.2f}, m={m}: ' + '  '.join(f'd={d:.4f}: {s:+.3e}' for d, s in out))
