"""WP-G1: the chosen weights z (z_L) and z-underbar (z_Lb) of def:tl5-hf-current (87:3753), enclosed on (u, v) boxes.

They are the evaluator's choice (levelM_dz/levelM_wpp 308: zL, zLb = drive0.weights(p, U, V, Rs) with Rs the seed's R,
Fs = sources.seed(U, V, X, 2), line 103), with p = final3_s1.json['-2.00']['par'] = (k_i, k_o, e_i, e_o, l_v, l_u):
    z_L  = exp(k_i) R^(-e_i) exp(-l_v (v - 1/2)),      z_Lb = exp(k_o) R^(-e_o) exp(-l_u (u + 10)),
and R = R_seed(u, v) the root R > 1 of e^(2R)(R - 1)/(R + 1) = e^(v - 2u)(u + 1)/(u - 1) (sources.seed; u < -1).
The text asks only that z, z-underbar be smooth positive weights fixed before the constants (def:tl5-hf-current); this is
one such choice, and every constant that carries them (the rates of the current, kk2, C_S, the f's) must use the same.

Enclosure of R on a box [u0, u1] x [v0, v1]: G(R) := e^(2R)(R - 1)/(R + 1) is increasing on R > 1 (G' = 2R^2 e^(2R)/(R + 1)^2)
and rhs(u, v) = e^(v - 2u)(u + 1)/(u - 1) is increasing in v and decreasing in u on u < -1, so R is largest at (u0, v1) and
smallest at (u1, v0).  At each corner the float root r is bracketed: r_hi = r (1 + 1e-12) is accepted when
G(r_hi)(1 - 1e-13) > rhs (1 + 1e-13), r_lo = r (1 - 1e-12) when G(r_lo)(1 + 1e-13) < rhs (1 - 1e-13) -- the 1e-13 margins
cover the float error of exp and the few products (under 1e-15 relative), so a sign change of G - rhs is verified on
each side and the root lies in [r_lo, r_hi].  z_Lb's lower end on the box is then exp(k_o) R_hi^(-e_o) exp(-l_u (u1 + 10))
(e_o, l_u > 0) and its upper end exp(k_o) R_lo^(-e_o) exp(-l_u (u0 + 10)), each widened by 1e-13 relative; z_L likewise
(signs of e_i, l_v handled).  Label: PROVED for the enclosure, CHOICE for the weights themselves."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PARS = os.path.join(HERE, '..', 'data', 'final3_s1.json')
EPS_R = 1e-12
EPS_F = 1e-13


def pars(fn=PARS, key='-2.00'):
    return tuple(float(x) for x in json.load(open(fn))[key]['par'])


def G(R):
    return np.exp(2 * R) * (R - 1) / (R + 1)


def rhs(u, v):
    return np.exp(v - 2 * u) * (u + 1) / (u - 1)


def r_float(u, v):
    """the float root R > 1 of G(R) = rhs(u, v) (bisection then Newton), as sources.seed computes it"""
    u = np.asarray(u, float); v = np.asarray(v, float)
    r0 = rhs(u, v)
    lo = np.full(np.shape(r0), 1.0 + 1e-14); hi = np.full(np.shape(r0), 60.0)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        f = G(mid)
        lo = np.where(f > r0, lo, mid); hi = np.where(f > r0, mid, hi)
    R = 0.5 * (lo + hi)
    for _ in range(4):
        Fv = G(R); dF = 2 * R * R * np.exp(2 * R) / ((R + 1) * (R + 1))
        R = R - (Fv - r0) / dF
    return R


def r_encl(u, v):
    """(lo, hi) with lo <= R_seed(u, v) <= hi, verified as in the docstring; raises if a bracket fails"""
    r = r_float(u, v); q = rhs(np.asarray(u, float), np.asarray(v, float))
    hi = r * (1 + EPS_R); lo = r * (1 - EPS_R)
    ok_hi = G(hi) * (1 - EPS_F) > q * (1 + EPS_F)
    ok_lo = G(lo) * (1 + EPS_F) < q * (1 - EPS_F)
    if not (np.all(ok_hi) and np.all(ok_lo)):
        raise ArithmeticError('R_seed bracket not verified at %d points' % int((~ok_hi).sum() + (~ok_lo).sum()))
    return lo, hi


def R_box(u0, u1, v0, v1):
    """enclosure of R_seed over boxes: (lo at (u1, v0), hi at (u0, v1))"""
    lo, _ = r_encl(u1, v0)
    _, hi = r_encl(u0, v1)
    return lo, hi


def weights_box(u0, u1, v0, v1, p=None):
    """(zL_lo, zL_hi, zLb_lo, zLb_hi) over boxes"""
    p = p or pars()
    ki, ko, ei, eo, lv, lu = p
    Rl, Rh = R_box(u0, u1, v0, v1)
    def mono(k, e, l, s0, s1, base):        # exp(k) R^(-e) exp(-l (s - base)) over R in [Rl, Rh], s in [s0, s1]
        Ra, Rb = (Rh, Rl) if e > 0 else (Rl, Rh)          # R giving the min, the max of R^(-e)
        sa, sb = (s1, s0) if l > 0 else (s0, s1)          # s giving the min, the max of exp(-l (s - base))
        lo = np.exp(k) * Ra ** (-e) * np.exp(-l * (sa - base))
        hi = np.exp(k) * Rb ** (-e) * np.exp(-l * (sb - base))
        return lo * (1 - EPS_F), hi * (1 + EPS_F)
    zl = mono(ki, ei, lv, np.asarray(v0, float), np.asarray(v1, float), 0.5)
    zb = mono(ko, eo, lu, np.asarray(u0, float), np.asarray(u1, float), -10.0)
    return zl[0], zl[1], zb[0], zb[1]


def weights_point(u, v, p=None):
    p = p or pars()
    ki, ko, ei, eo, lv, lu = p
    R = r_float(u, v)
    return np.exp(ki) * R ** (-ei) * np.exp(-lv * (v - 0.5)), np.exp(ko) * R ** (-eo) * np.exp(-lu * (u + 10)), R
