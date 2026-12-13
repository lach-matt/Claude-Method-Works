"""Deformation tensors pi^Z = L_Z g of the commutation fields Z in Gamma = {T, E_ab} w.r.t. a metric of the class
(computed).  T = d_v + (f(-u)/2)(d_u + b d_x) is the seed's static Killing field; E_ab (a < b) the six rotations of R^4
restricted to S^3 in (x, phi1, phi2): Killing for every metric F(u,v)^2 gamma_{S^3} + (orbit block), so pi^E measures
the approximant's departure from round leaves.  Norms in the frame of geom.frame (k-norm)."""
import numpy as np
import geom as Gm

def E_fields(x, p1, p2):
    """components (E^x, E^phi1, E^phi2) and their partial derivatives d/dx, d/dphi1, d/dphi2 for the six fields"""
    c1, s1, c2, s2 = np.cos(p1), np.sin(p1), np.cos(p2), np.sin(p2)
    r = np.sqrt(1 - x * x); ta = np.sqrt((1 - x) / (1 + x)); ct = np.sqrt((1 + x) / (1 - x))
    dr = -x / r; dta = -1 / ((1 + x) * np.sqrt(1 - x * x)); dct = 1 / ((1 - x) * np.sqrt(1 - x * x))
    # E = -2 r A(phi) d_x + ta Bf(phi) d_phi1 + ct Cf(phi) d_phi2 with trig A, Bf, Cf
    trig = {
        '13': ((c1 * c2, -s1 * c2, -c1 * s2), (s1 * c2, c1 * c2, -s1 * s2), (-c1 * s2, s1 * s2, -c1 * c2)),
        '14': ((c1 * s2, -s1 * s2, c1 * c2), (s1 * s2, c1 * s2, s1 * c2), (c1 * c2, -s1 * c2, -c1 * s2)),
        '23': ((s1 * c2, c1 * c2, -s1 * s2), (-c1 * c2, s1 * c2, c1 * s2), (-s1 * s2, -c1 * s2, -s1 * c2)),
        '24': ((s1 * s2, c1 * s2, s1 * c2), (-c1 * s2, s1 * s2, -c1 * c2), (s1 * c2, c1 * c2, -s1 * s2)),
    }
    out = {}
    for k, (A, Bf, Cf) in trig.items():
        # each of A, Bf, Cf given as (value, d/dphi1, d/dphi2)
        comp = np.array([-2 * r * A[0], ta * Bf[0], ct * Cf[0]])
        dx = np.array([-2 * dr * A[0], dta * Bf[0], dct * Cf[0]])
        dp1 = np.array([-2 * r * A[1], ta * Bf[1], ct * Cf[1]])
        dp2 = np.array([-2 * r * A[2], ta * Bf[2], ct * Cf[2]])
        out[k] = (comp, dx, dp1, dp2)
    z = np.zeros_like(x); one = np.ones_like(x)
    out['12'] = (np.array([z, one, z]), np.array([z, z, z]), np.array([z, z, z]), np.array([z, z, z]))
    out['34'] = (np.array([z, z, one]), np.array([z, z, z]), np.array([z, z, z]), np.array([z, z, z]))
    return out

def pi_E(G, dG, E, xflat, p1, p2):
    """pi^E for each field, frame components [p, A, B]; G, dG at the points, E the frame rows"""
    F = E_fields(xflat, p1, p2)
    npts = G.shape[0]
    res = {}
    for k, (comp, dxc, dp1, dp2) in F.items():
        Z = np.zeros((npts, 5)); Z[:, 2:] = comp.T
        dZ = np.zeros((npts, 5, 5))           # dZ[p, mu, rho] = d_mu Z^rho
        dZ[:, 2, 2:] = dxc.T; dZ[:, 3, 2:] = dp1.T; dZ[:, 4, 2:] = dp2.T
        pi = (np.einsum('pr,prmn->pmn', Z, dG) + np.einsum('prn,pmr->pmn', G, dZ) + np.einsum('pmr,pnr->pmn', G, dZ))
        res[k] = Gm.to_frame2(pi, E)
        res[k + '_vec'] = np.einsum('pAm,pmn,pn->pA', E, G, Z) * np.array([-1, 1, 1, 1, 1])[None]   # frame components
    return res
