"""RIG-S3: the round-24 (index Pi) assembly of W's entry, on top of per-ingredient bounds, so that round 25's Omega
formulas can replace these functions without touching the ingredients, the face tables or the driver.

Every formula here is NONDECREASING in each enclosed ingredient (sums, products, maxima and minima with nonnegative
coefficients; (1 - x)^-1 increasing in x < 1), so its value at the ingredients' upper bounds is an upper bound, and at
their lower bounds a lower bound.  The free weights u0, u1 enter both ways; they are exact data (multilinear on cells,
lem:tl5-hfxi-choices 87:10252), and each occurrence takes the vertex extreme that makes the term larger (u at its
largest where it multiplies, u^-1 at the smallest u), which is again an upper bound.

Sources (87:line):
  integrand of C_S^(f,j), C_S^(h,j):  eq:tl5-hfa-cs 8917 with lem:tl5-hfj-face (b) 9146 (u0^a + 4 l_gam, k0^j, k2^j)
                                      and k_gamma for k_1 (def:tl5-hfpi-constants 10914, eq:tl5-hfpi-dir 10659)
  integrand of C_1^Pi:                eq:tl5-hfpi-c1 10829 (b_o, b_Pi; u1^a + 6 l_gam; k2^j)
  k_rec^r:                            eq:tl5-hfr-krec 8643 (with index Pi through 10914)
  C_P^v entry:                        (1 - x^Pi_q)^-1 max(C_P^(0,Pi), C_1^Pi, k_rec^Pi), C_P^(0,Pi) = max(g1 C_S^(h,Pi), C_S^(f,Pi)),
                                      g1 = 1 + 2 s_flat (def:tl5-hfa-constants 8959, def:tl5-hfj-constants 9222,
                                      lem:tl5-hfpsi-point 9465 for the factor)
Ingredient status (RIG-S3.md §1): k_gamma, k2', |d_gamma|, R^-3, K_rec, k_Gamma: PROVED here (pw.py); |D d_gamma|, z,
z-bar, frak z, the forms' v0, w0, l_gamma: buildable, not built; l_D, l_J, l_D^Pi, l_J^Pi, varpi', x^Pi_q: need letters
(RIG-LIE) and S2's suprema."""
import numpy as np


def integrand_CS(I, mu, kind, y0h=None):
    """the function under the supremum of C_S^(f,j)^2 / C_(E,0)^2 w0(p)^4 (kind 'f') or of C_S^(h,j)^2 (kind 'h'), at a
    face point: v0^4 R^-3 min(max(u0a k0j, k1/u0), max(k1/u0 + 6 mu z^2 k2p u0a, 7 mu z^2 k2j u0a)) for 'f', the second
    maximum with 6 mu z^2 k2j u0a + y0h mu^2 max(u0a k0j, k1/u0) for 'h'.  I: dict of arrays (bounds of one side):
    v0, iR3, u0 (as it multiplies), u0inv, Ddg (|D d_gamma|), lgam, k0j, k1 (k_gamma at index Pi), z2 (frak z^2), k2p, k2j"""
    u0a = I['u0'] + 4 * I['Ddg'] + 4 * I['lgam']
    A = np.maximum(u0a * I['k0j'], I['u0inv'] * I['k1'])
    B1 = I['u0inv'] * I['k1'] + 6 * mu * I['z2'] * I['k2p'] * u0a
    if kind == 'f':
        B2 = 7 * mu * I['z2'] * I['k2j'] * u0a
    else:
        B2 = 6 * mu * I['z2'] * I['k2j'] * u0a + y0h * mu ** 2 * A
    return I['v0'] ** 4 * I['iR3'] * np.minimum(A, np.maximum(B1, B2))


def integrand_C1(I, mu):
    """the function under the supremum of C_1^Pi[l_D, l_J; l_D^d, l_J^d]^2 / C_(E,0)^2 w0(p)^6 at a face point;
    I adds: u1, u1inv, dgam (|d_gamma|), varpi (varpi'), lD, lJ, lDd, lJd, kdir"""
    u1a = I['u1'] + 6 * I['Ddg'] + 6 * I['lgam']
    lJp = I['lJ'] + np.sqrt(2 * I['varpi']); lJdp = I['lJd'] + I['dgam'] * np.sqrt(2 * I['varpi'])
    bo = I['dgam'] ** 2 * (I['lD'] * np.sqrt(I['k2p']) + lJp * np.sqrt(I['k2j'])) ** 2
    bP = (np.sqrt(I['kdir']) + I['lDd'] * np.sqrt(I['k2p']) + lJdp * np.sqrt(I['k2j'])) ** 2
    first = u1a * (np.sqrt(mu * I['k2p']) + np.sqrt(I['varpi'] * I['k2j'])) ** 2
    return I['v0'] ** 6 * I['iR3'] * (first + I['u1inv'] * np.minimum(bo, bP))


def krec(P, mu, s1):
    """k_rec^r at p (eq:tl5-hfr-krec): C1u + z1u mu^1/2 C1r + z2u mu CSh + (1 - s1)^-1 mu rsharp CSh"""
    return P['C1u'] + P['z1u'] * np.sqrt(mu) * P['C1r'] + P['z2u'] * mu * P['CSh'] + mu * P['rsharp'] * P['CSh'] / (1 - s1)


def entry(P, mu, s1, x, sflat):
    """the entry of C_P^v at p: (1 - x)^-1 max(g1 CSh, CSf, C1, k_rec), g1 = 1 + 2 s_flat"""
    g1 = 1 + 2 * sflat
    return np.maximum.reduce([g1 * P['CSh'], P['CSf'], P['C1'], krec(P, mu, s1)]) / (1 - x)


def selftest(seed=3, n=4000):
    """monotonicity: raising any enclosed ingredient never lowers the assembled value (the property the upper bounds use)"""
    rng = np.random.default_rng(seed)
    keys_cs = ['v0', 'iR3', 'u0', 'u0inv', 'Ddg', 'lgam', 'k0j', 'k1', 'z2', 'k2p', 'k2j']
    for kind in ('f', 'h'):
        I = {k: rng.uniform(0.1, 3, n) for k in keys_cs}
        base = integrand_CS(I, 1e-5, kind, 2.0)
        for k in keys_cs:
            if k in ('u0', 'u0inv'): continue
            J = dict(I); J[k] = I[k] * rng.uniform(1, 2, n)
            assert np.all(integrand_CS(J, 1e-5, kind, 2.0) >= base * (1 - 1e-15)), (kind, k)
    keys_c1 = keys_cs + ['u1', 'u1inv', 'dgam', 'varpi', 'lD', 'lJ', 'lDd', 'lJd', 'kdir']
    I = {k: rng.uniform(0.1, 3, n) for k in keys_c1}
    base = integrand_C1(I, 1e-5)
    for k in keys_c1:
        if k in ('u0', 'u0inv', 'u1', 'u1inv'): continue
        J = dict(I); J[k] = I[k] * rng.uniform(1, 2, n)
        assert np.all(integrand_C1(J, 1e-5) >= base * (1 - 1e-15)), k
    P = {k: rng.uniform(0.1, 3, n) for k in ('C1u', 'z1u', 'C1r', 'z2u', 'CSh', 'rsharp', 'CSf', 'C1')}
    b = entry(P, 1e-5, 1e-4, 0.1, 1e-4)
    for k in P:
        Q = dict(P); Q[k] = P[k] * 1.5
        assert np.all(entry(Q, 1e-5, 1e-4, 0.1, 1e-4) >= b * (1 - 1e-15)), k
    assert np.all(entry(P, 1e-5, 1e-4, 0.2, 1e-4) >= b)
    return 'ok: every assembled quantity is nondecreasing in each enclosed ingredient'


if __name__ == '__main__':
    print(selftest())
