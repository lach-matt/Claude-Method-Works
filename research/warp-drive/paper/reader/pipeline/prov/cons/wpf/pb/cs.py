"""RIG-S3 builder A, items 2-3: the zeroth-order constants C_S^(f,Pi), C_S^(h,Pi) and C_P^(0,Pi), letter-free, enclosed.

Definitions (87:line):
  C_S^(f,j)(p)^2 = C_(E,0)(y)^2   w0(p)^4 sup_(Sigma_1(a,b)) v0^4 R^-3 min(A, max(B1, 7 mu z^2 k2j u0a))
  C_S^(h,j)(p)^2 = C_(E,0)(y^h)^2 w0(p)^4 sup_(Sigma_1(a,b)) v0^4 R^-3 min(A, max(B1, 6 mu z^2 k2j u0a + y0h mu^2 A))
      A = max(u0a k0j, k1/u0),  B1 = k1/u0 + 6 mu z^2 k2' u0a,  u0a = u0 + 4|D d_gamma| + 4 l_gamma,
      (eq:tl5-hfa-cs 8917 with lem:tl5-hfj-face (b) 9146: k0j = 1/(2 Om^2 (zb + kap' z)), k2j = max(k0j, k2'));
      at index Pi, k1 := k_gamma (def:tl5-hfpi-constants 10914, eq:tl5-hfpi-dir 10659); a = tau1(p), b = tau2(p)
      (lem:tl5-hfe-face 7460); frak z = max_Z (|Z|^2 + 4|D Z|^2)^(1/2) (87:5226).
  C_P^(0,Pi) = max(g1 C_S^(h,Pi), C_S^(f,Pi)), g1 = 1 + 2 s_flat.
  C_(E,0)(y)^2 = S_0(y) = (1/(2 pi^2)) sum_(k >= 0) (k+1)^2 / (y0 + y1 k(k+2) + (k(k+2))^2)  (lem:tl5-hfd-leaf 7271 with
      c_(j1j2) = 2j1(j1+1) + 2j2(j2+1), lem:tl5-hfp-leaf; j = 0 forces j1 = j2 = k/2); y0 in (0, mu^-2], y1 in (0, mu^-1].
The choices (free in the chapter; each is a valid instance):
  forms: constant along the curves (alpha, beta, rho constant on each face, so l_gamma = 0; lem:tl5-hft-face 5991,
      lem:tl5-hfj-forms 9108), h0 = e^t1 du^2 + e^t2 dv^2 + gamma0 (rho = 1: a common scale cancels in w0(p)^4 v0^4), the
      pair (t1, t2) chosen per face from a candidate list (FormSet), as a function of the face (a, b) only;
  v0^2 = sup |X|^2/|X|_0^2 = the largest eigenvalue of k against h0, w0^2 = 1/the smallest.  In the h0-orthonormal frame
      k is block diagonal (verified from the metric: k(d_u, d_v) = 0, k(d_u, d_x) = -G_x b, E0 orthogonal to d_x):
      the (u, x) block [[DU2/a2, o], [o, RXX]] with DU2 = 2 Om^2/c + b^2 e^(2zeta), RXX = R^2 e^(-2(P+Q)),
      o^2 = b^2 e^(2zeta) RXX / a2, determinant 2 Om^2 RXX/(c a2) (no cancellation); v: 2 c Om^2/b2; leaf: R^2 e^(2P),
      R^2 e^(2Q) (the program's mvals, levelJ.py 410-423, has the same blocks);
  u0 (a positive continuous function, lem:tl5-hfa-zero): rule 'A' u0 = (k_gamma/k0j)^(1/2) (balances A), rule 'B'
      u0 = (k_gamma/(6 mu Z0^2 k2'))^(1/2) with a constant Z0 (minimises B1 at frak z = Z0), rule 'C'
      u0 = (k_gamma/(mu Z0^2 (6 k2' + 7 k0j)))^(1/2) (B1 against 7 mu z^2 k2j u0, k2j <= k0j + k2'; within a factor 2 of
      the minimiser of max(B1, B2) at frak z = Z0, d = 0).  u0 enters no constant but C_S (87:10265-10269, 9067);
  z, zb: the program's seed weights (D0.weights: z = e^(k_i) R^(-e_i) e^(-l_v (v - 1/2)), zb = e^(k_o) R^(-e_o)
      e^(-l_u (u + 10))) with its parameters taken as exact doubles.
Enclosures: the TMK closed forms of each term over a cell, combined through the monotone max / min / products (every
formula is nondecreasing in |D d_gamma| and frak z, which enter through their upper bounds)."""
import json, math, os
import numpy as np
from fractions import Fraction
import pw, rnew as RN
from ball import U as UR, ETA

HERE = os.path.dirname(os.path.abspath(__file__))
KAPD = 0.01


def rup(x, k=4): return np.asarray(x, float) * (1 + k * UR) + ETA
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * UR) - ETA, 0.0)


def par_for(seed, ustar):
    d = json.load(open(os.path.join(HERE, '..', 'g0', 'final3_s%d.json' % seed)))
    key = '%.2f' % ustar
    if key not in d: key = '-2.00' if ustar < -2 else '-1.20'
    return [float(v) for v in d[key]['par']]


def ce0sq(y0, y1, K=200_000_000, chunk=10_000_000):
    """enclosure (lo, hi) of C_(E,0)(y)^2 (cached in ce0_cache.json by the exact doubles y0, y1 and K; _ce0sq computes)"""
    import json, os
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ce0_cache.json')
    key = '%s|%s|%d' % (float(y0).hex(), float(y1).hex(), K)
    try: C = json.load(open(fn))
    except Exception: C = {}
    if key in C: return tuple(float.fromhex(h) for h in C[key])
    r = _ce0sq(y0, y1, K, chunk)
    C[key] = [r[0].hex(), r[1].hex()]
    json.dump(C, open(fn, 'w'), indent=0)
    return r


def _ce0sq(y0, y1, K=200_000_000, chunk=10_000_000):
    """enclosure (lo, hi) of C_(E,0)(y)^2 = (1/(2 pi^2)) sum_k (k+1)^2/(y0 + y1 k(k+2) + (k(k+2))^2), y0, y1 > 0 doubles.
    Partial sum to K - 1 in binary64 with a relative error bound, tail by the integral of (x+1)^2/x^4 from K - 1."""
    s = 0.0; n = 0
    for a in range(0, K, chunk):
        k = np.arange(a, min(a + chunk, K), dtype=float); m = k * (k + 2.0)
        s += float(np.sum((k + 1.0) ** 2 / (y0 + y1 * m + m * m))); n += len(k)
    err = (n + 16) * UR * 2 * s                                   # each term ~8 roundings (relative) and the summation
    Km = K - 1.0
    tail = 1 / Km + 1 / Km ** 2 + 1 / (3 * Km ** 3)               # sum_(k >= K) f(k) <= int_(K-1)^inf (x+1)^2/x^4 dx
    pi_lo, pi_hi = 3.141592653589793, 3.1415926535897936           # pi in [pi_lo, pi_hi]
    lo = (s - err) / (2 * pi_hi ** 2) * (1 - 4 * UR)
    hi = (s + err + tail) / (2 * pi_lo ** 2) * (1 + 4 * UR)
    return lo, hi


def mu_inv_pow(mu_dec, p):
    """the largest double <= mu^-p for the decimal mu (a weight y in (0, mu^-p])"""
    q = Fraction(mu_dec) ** (-p)
    x = float(q)
    while Fraction(x) > q: x = math.nextafter(x, 0.0)
    return x


def cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule='A', Z0=None):
    """per-cell quantities for the zeroth-order constants: dict of (upper, lower) arrays.
    T2b: tier2 bounds (Ddg, zfr, nT, DT); mu, y0h: doubles >= the case's mu (mu enters increasingly)"""
    ar = RN.ArRig
    S = pw.smooth(F, Xt, Ut, ar)
    k = ar.K(1, 100)
    Rr = S['R']; O2 = S['Om2']; c = S['c']; ic = S['ic']
    iO2 = ar.recip(O2)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    lR = __import__('wz').logR(Rr, Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
    z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
    zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
    k0 = iO2 * ar.recip((zb + k * z) * 2.0)
    k2p = iO2 * 50.0                                              # k2' = max(1/c, 1/kap')/(2 Om^2) = 50/Om^2 where c >= kap'
    ic_up = np.asarray(ic.upper())
    kg = S['kgam']
    # the form-independent pieces of v0, w0
    b2G = S['b2G']
    RXX = Rr * Rr * ar.recip((S['P'] + S['Q']).exp() * (S['P'] + S['Q']).exp())
    DU2 = O2 * ic * 2.0 + b2G
    BR2 = b2G * RXX
    D2 = O2 * ic * RXX * 2.0
    VQ = O2 * c * 2.0
    M11 = Rr * Rr * (S['P'] * 2.0).exp(); M22 = Rr * Rr * (S['Q'] * 2.0).exp()
    out = {}
    for nm, v in (('DU2', DU2), ('RXX', RXX), ('BR2', BR2), ('D2', D2), ('VQ', VQ), ('M11', M11), ('M22', M22), ('iR3', S['iR3'])):
        out[nm] = (np.asarray(v.upper(), float), np.asarray(v.lower(), float))
    out['k2p_valid'] = ic_up <= 100.0
    # u0 rule and the terms of the integrand
    if rule == 'A':
        u0 = (kg * ar.recip(k0)).sqrt()
    elif rule == 'B':
        u0 = (kg * ar.recip(k2p * (6.0 * mu * Z0 * Z0))).sqrt()
    elif rule == 'C':
        u0 = (kg * ar.recip((k2p * 6.0 + k0 * 7.0) * (mu * Z0 * Z0))).sqrt()
    else:
        raise ValueError(rule)
    Dd = T2b['Ddg'][0]; zf = T2b['zfr'][0]
    t_k1u = kg * ar.recip(u0)                                     # k_gamma/u0
    t_u0k0 = u0 * k0
    t_u0k2p = u0 * k2p
    U = lambda o: np.asarray(o.upper(), float)
    k0u, k2pu, kgu = U(k0), U(k2p), U(kg)
    A = np.maximum(rup(U(t_u0k0) + 4 * Dd * k0u), U(t_k1u))
    u0ak2p = rup(U(t_u0k2p) + 4 * Dd * k2pu)
    k2ju = np.maximum(k0u, k2pu)
    u0k2j = np.maximum(U(t_u0k0), U(t_u0k2p))
    u0ak2j = rup(u0k2j + 4 * Dd * k2ju)
    z2 = rup(zf * zf)
    B1 = rup(U(t_k1u) + 6 * mu * z2 * u0ak2p, 8)
    B2f = rup(7 * mu * z2 * u0ak2j, 6)
    B2h = rup(6 * mu * z2 * u0ak2j + y0h * mu * mu * A, 8)
    If = np.minimum(A, np.maximum(B1, B2f))
    Ih = np.minimum(A, np.maximum(B1, B2h))
    out['If'] = rup(If * out['iR3'][0], 2); out['Ih'] = rup(Ih * out['iR3'][0], 2)
    out['branchB_f'] = np.maximum(B1, B2f) < A
    # lower bounds (for the probe lower bounds of the face suprema): frak z >= (|T|^2 + 4|D T|^2)^(1/2), T in Gamma
    L = lambda o: np.asarray(o.lower(), float)
    Dl = T2b['Ddg'][1]; z2l = np.maximum(rdn(T2b['nT'][1] ** 2 + 4 * T2b['DT'][1] ** 2), rdn(T2b['zfr'][1] ** 2))
    mul_ = mu * (1 - 2 * UR)
    k0l, k2pl = L(k0), L(k2p)
    Al = np.maximum(rdn(L(t_u0k0) + 4 * Dl * k0l), L(t_k1u))
    B1l = rdn(L(t_k1u) + 6 * mul_ * z2l * rdn(L(t_u0k2p) + 4 * Dl * k2pl), 8)
    u0ak2jl = np.maximum(rdn(L(t_u0k0) + 4 * Dl * k0l), rdn(L(t_u0k2p) + 4 * Dl * k2pl))
    B2fl = rdn(7 * mul_ * z2l * u0ak2jl, 6)
    B2hl = rdn(6 * mul_ * z2l * u0ak2jl + y0h * (1 - 2 * UR) * mul_ * mul_ * Al, 8)
    out['If_lo'] = rdn(np.minimum(Al, np.maximum(B1l, B2fl)) * out['iR3'][1], 2)
    out['Ih_lo'] = rdn(np.minimum(Al, np.maximum(B1l, B2hl)) * out['iR3'][1], 2)
    out['u0'] = (U(u0), np.asarray(u0.lower(), float))
    return out


def form_v0w0(Q, t1, t2):
    """upper bounds of v0^2 and of w0^2 per cell for the constant form h0 = e^t1 du^2 + e^t2 dv^2 + gamma0, from the
    per-cell bounds Q (cell_terms); t1, t2 floats (the form's choice; any value is admissible)"""
    a2 = math.exp(t1); b2 = math.exp(t2)
    au = Q['DU2'][0] / a2; du = Q['RXX'][0]; o2u = Q['BR2'][0] / a2
    lp = (au + du) / 2 + np.sqrt(((au - du) / 2) ** 2 + o2u)          # lambda_+ is increasing in a, d, o^2
    lpu = rup(lp, 8)
    al = Q['DU2'][1] / a2; dl = Q['RXX'][1]; o2l = np.maximum(Q['BR2'][1] / a2, 0.0)   # o^2 >= 0
    lpl = rdn((al + dl) / 2 + np.sqrt(((al - dl) / 2) ** 2 + o2l), 8)
    lml = rdn((Q['D2'][1] / a2) / lpu, 4)                            # lambda_- = det/lambda_+
    v0sq = np.maximum.reduce([lpu, rup(Q['VQ'][0] / b2, 2), Q['M11'][0], Q['M22'][0]])
    mn = np.minimum.reduce([lml, rdn(Q['VQ'][1] / b2, 2), Q['M11'][1], Q['M22'][1]])
    w0sq = rup(1.0 / np.maximum(mn, 1e-300), 2)
    # lower bounds (for the probes): v0^2 >= max of the lowers, w0^2 >= 1/min of the uppers
    v0sq_lo = np.maximum.reduce([lpl, rdn(Q['VQ'][1] / b2, 2), Q['M11'][1], Q['M22'][1]])
    lmu = rup((Q['D2'][0] / a2) / np.maximum(lpl, 1e-300), 4)
    w0sq_lo = rdn(1.0 / np.minimum.reduce([lmu, rup(Q['VQ'][0] / b2, 2), Q['M11'][0], Q['M22'][0]]), 2)
    return v0sq, w0sq, v0sq_lo, w0sq_lo
