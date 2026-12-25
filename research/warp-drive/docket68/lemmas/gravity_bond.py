#!/usr/bin/env python3
"""gravity_bond.py  (item 729)

How the bulk's gravity entangles two gravities: what state it is in, and how much two regions share in it.

COMPUTED here (exact = sympy or closed form; computed = numbers):
  B1  exact     spin-2 waves on the plane-in-bulk shape obey the plain wave equation (linearised Einstein, sympy)
  B2  exact     the plane's edge condition (h_y = 0), the bound wave (constant, norm ell), the well's kick -3/ell
  B3  computed  no edge condition is needed at the bulk's far end (both solutions fail to be square-integrable)
  B4  computed  lowest state: the bound wave alone is pure (shares nothing with the bulk's own waves)
  B5  computed  the bulk's waves are shared across the plane, and between regions; a mirror plane shares nothing
  B6  computed  no wave of the bulk is silent in a region unless the plane is a mirror (stand-in for the theorem)
  B7  exact     a pull entangles only by its part that depends on both states; one bit at phase pi; rates
  B8  computed  acting on each side alone never changes what the two share
  B9  exact     flat plane: its bulk horizon has rate nought, so nought bits per wave; bits per wave at rate kappa
  B10 exact     expanding plane: horizon area/(4 G5) equals pi/(G H^2); the room in bits
  B11 computed  a hole: count N, the brick-wall count of gravity's waves, our 4D gravity's part ~ r_h/ell
  B12 computed  unlike gravities: equal counts for d(n); a shared state is a map; it stands still only if levels
                match up to one ratio of clocks
  B13 estimate  a hole of the bulk between us and position n: the most it can share, from the sky's limit on
                'dark radiation' (the plane-and-hole law is from memory, not READ).  [Item 730: the figure for a body's
                volume is the heat's count, not allowed in a place smaller than its waves; there it is a few 1e9]
READ / from the record: ell window 0.667 nm .. 10.607 um, r_h = 1.52e9 l5, N = 2.5e28 bits (WARPTHEOREM), G5 = G ell,
  d(n) = half our G, twice our ell (691), L_H from H0 = 67.4, Omega_L = 0.685 (assumed here).
ASSUMED: free (linear) waves on a fixed shape; one bulk field, gravity, with 5 polarisations (B8 of the register).

Usage: gravity_bond.py [--selftest] [--mutants]     stdlib + sympy, mpmath, numpy.  One process, well under a minute.
"""
import sys
import math
import numpy as np
import sympy as sp
import mpmath as mp

HBAR, GN, C = 1.054571817e-34, 6.67430e-11, 2.99792458e8
LP2 = HBAR * GN / C**3
ELLS = (0.667e-9, 10.607e-6)
RH_L5 = 1.52e9
MUT = None          # name of the mutant in force, or None


# ---------------------------------------------------------------- B1, B2
def b1_wave_equation():
    """Linearised R_AB + (4/ell^2) g_AB for a spin-2 wave h(t,z,y) on a^2(y) eta + dy^2, a = exp(-y/ell)."""
    t, x, w, z, y, e = sp.symbols('t x w z y epsilon', real=True)
    ell = sp.symbols('ell', positive=True)
    h = sp.Function('h')(t, z, y)
    a = sp.exp(-y / ell)
    X = [t, x, w, z, y]
    g = sp.diag(-a**2, a**2 * (1 + e * h), a**2 * (1 - e * h), a**2, 1)
    gi = sp.diag(-1 / a**2, (1 - e * h) / a**2, (1 + e * h) / a**2, 1 / a**2, 1)   # inverse to first order
    def lin(expr):
        return expr.subs(e, 0) + e * sp.diff(expr, e).subs(e, 0)
    Gam = [[[lin(sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l]))
                     for l in range(5)) / 2) for k in range(5)] for j in range(5)] for i in range(5)]
    def ricci(j, k):
        r = sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k]) for i in range(5))
        r += sum(Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for i in range(5) for l in range(5))
        return r
    coef = -4 if MUT != 'wave' else -2
    box = (-sp.diff(h, t, 2) + sp.diff(h, z, 2)) / a**2 + sp.diff(h, y, 2) + coef * sp.diff(h, y) / ell
    ok = True
    for j in range(5):
        for k in range(j, 5):
            E = sp.diff(lin(ricci(j, k) + 4 * g[j, k] / ell**2), e)
            want = 0
            if (j, k) == (1, 1):
                want = -a**2 * box / 2
            if (j, k) == (2, 2):
                want = a**2 * box / 2
            ok = ok and sp.simplify(E - want) == 0
    return ok


def b2_edge_and_bound():
    y, z, ell = sp.symbols('y z ell', positive=True)
    e = sp.symbols('epsilon')
    hy = sp.symbols('h_y')
    a = sp.exp(-y / ell)
    # extrinsic curvature of y = 0 for a^2 (1 + e h): K = (1/2) d_y g.  Edge law: K proportional to g, so h_y = 0.
    h = sp.Function('h')(y)
    K = sp.diff(a**2 * (1 + e * h), y) / 2
    resid = sp.simplify((K + a**2 * (1 + e * h) / ell).subs(sp.Derivative(h, y), hy))
    c1 = sp.simplify(resid - e * a**2 * hy / 2) == 0            # vanishes only when h_y = 0
    norm = 2 * sp.integrate(a**2, (y, 0, sp.oo))                # bound wave h = const, both sides
    c2 = sp.simplify(norm - ell) == 0
    psi0 = (z + ell)**sp.Rational(-3, 2)                        # same wave in the well's variable
    c3 = sp.simplify(-sp.diff(psi0, z, 2) + sp.Rational(15, 4) / (z + ell)**2 * psi0) == 0
    kick = sp.simplify(2 * sp.diff(psi0, z).subs(z, 0) / psi0.subs(z, 0))
    c4 = sp.simplify(kick + 3 / ell) == 0
    return c1 and c2 and c3 and c4


def b3_no_far_condition():
    """Both solutions sqrt(u) J2(m u), sqrt(u) Y2(m u) have norms that grow without end: limit point."""
    with mp.workdps(30):
        out = []
        for f in (mp.besselj, mp.bessely):
            F = lambda u: u**2 / 2 * (f(2, u)**2 - f(1, u) * f(3, u))     # exact integral of u Z2(u)^2
            i1 = F(mp.mpf(100)) - F(mp.mpf(50))
            i2 = F(mp.mpf(200)) - F(mp.mpf(100))
            out.append(float(i2 / i1))
        return all(abs(r - 2) < 0.05 for r in out), out


# ---------------------------------------------------------------- the chain: a plane in a bulk, one mode along it
def chain(M=60, d=0.25, ell=1.0, k=0.35, mirror=False):
    n = 2 * M + 1
    zs = (np.arange(n) - M) * d
    K = np.zeros((n, n))
    for j in range(n):
        K[j, j] = 2 / d**2 + 15 / (4 * (abs(zs[j]) + ell)**2) + k**2
        if j + 1 < n:
            K[j, j + 1] = K[j + 1, j] = -1 / d**2
    K[M, M] -= 3 / (ell * d)
    if mirror:                      # a plane that turns every wave back: the two sides are not joined
        K[M - 1, M] = K[M, M - 1] = 0.0
        K[M, M + 1] = K[M + 1, M] = 0.0
    w2, V = np.linalg.eigh(K)
    assert w2.min() > 0, w2.min()
    w = np.sqrt(w2)
    Xc = (V / (2 * w)) @ V.T
    Pc = (V * (w / 2)) @ V.T
    return dict(M=M, zs=zs, K=K, w2=w2, V=V, X=Xc, P=Pc)


def ent_bits(nu):
    nu = np.maximum(nu, 0.5 + 1e-15)
    return float(np.sum((nu + .5) * np.log2(nu + .5) - (nu - .5) * np.log2(nu - .5)))


def block_entropy(ch, idx):
    Xa, Pa = ch['X'][np.ix_(idx, idx)], ch['P'][np.ix_(idx, idx)]
    nu = np.sqrt(np.abs(np.linalg.eigvals(Xa @ Pa).real))
    return ent_bits(nu)


def mutual(ch, ia, ib):
    return block_entropy(ch, ia) + block_entropy(ch, ib) - block_entropy(ch, list(ia) + list(ib))


def negativity(ch, ia, ib):
    idx = list(ia) + list(ib)
    Xa, Pa = ch['X'][np.ix_(idx, idx)], ch['P'][np.ix_(idx, idx)].copy()
    s = np.array([1.0] * len(ia) + [-1.0] * len(ib))
    Pa = Pa * np.outer(s, s)
    nu = np.sqrt(np.abs(np.linalg.eigvals(Xa @ Pa).real))
    return float(np.sum(np.maximum(0.0, -np.log2(2 * nu))))


def b4_bound_wave_pure():
    ch = chain()
    v = ch['V'][:, 0]                                   # the bound wave: lowest, sits on the plane
    if MUT == 'bound':
        v = np.exp(-np.abs(ch['zs']))                   # a lump on the plane that is not the bound wave
        v = v / np.linalg.norm(v)
    on_plane = abs(v[ch['M']]) == np.abs(v).max()
    unc = float((v @ ch['X'] @ v) * (v @ ch['P'] @ v))  # 1/4 exactly for a pure, unshared oscillator
    return on_plane and abs(unc - 0.25) < 1e-10, unc


def b5_shared_across():
    ch = chain(mirror=(MUT == 'mirror'))
    M = ch['M']
    left, right = list(range(0, M)), list(range(M + 1, 2 * M + 1))
    whole = negativity(ch, left, right + [M])
    a, b = list(range(M - 14, M - 2)), list(range(M + 3, M + 15))
    gap = (negativity(ch, a, b), mutual(ch, a, b))
    s1, s2 = list(range(M + 3, M + 15)), list(range(M + 18, M + 30))
    same = (negativity(ch, s1, s2), mutual(ch, s1, s2))
    chm = chain(mirror=True)
    mir = (negativity(chm, left, right), mutual(chm, a, b))
    ok = whole > 0.05 and gap[1] > 1e-6 and same[1] > 1e-6 and mir[0] < 1e-9 and abs(mir[1]) < 1e-9
    return ok, dict(halves_neg=whole, across_gap=gap, same_side=same, mirror=mir)


def b6_no_silent_wave():
    """Density of the time-translates of a region's data <=> no mode of the bulk vanishes on the region."""
    ch = chain(mirror=(MUT == 'mirror'))
    M = ch['M']
    reg = list(range(M + 8, M + 14))
    least = float(np.min(np.linalg.norm(ch['V'][reg, :], axis=0)))
    chm = chain(mirror=True)
    least_m = float(np.min(np.linalg.norm(chm['V'][reg, :], axis=0)))
    return least > 1e-9 and least_m < 1e-12, (least, least_m)


# ---------------------------------------------------------------- B7, B8: entangling by acting
def phase_bits(phi):
    """Two bodies, each in two places with equal weight; the pull leaves a phase phi on one of the four branches."""
    psi = np.array([[1, 1], [1, np.exp(1j * phi)]]) / 2
    sv = np.linalg.svd(psi, compute_uv=False)**2
    sv = sv[sv > 1e-15]
    return float(-np.sum(sv * np.log2(sv)))


def b7_acting():
    c1 = abs(phase_bits(math.pi) - 1) < 1e-12 and phase_bits(0.0) < 1e-12
    # a pull that is the same in all four branches is one common phase: nothing shared
    psi = np.exp(1j * 0.7) * np.ones((2, 2)) / 2
    sv = np.linalg.svd(psi, compute_uv=False)**2
    c2 = abs(sv.max() - 1) < 1e-12
    # second cross-derivative of V = -Kc/(d + x2 - x1)^2
    d, x1, x2, Kc = sp.symbols('d x1 x2 K', positive=True)
    V = -Kc / (d + x2 - x1)**2
    cross = sp.simplify(sp.diff(V, x1, x2).subs({x1: 0, x2: 0}))
    c3 = sp.simplify(cross - 6 * Kc / d**4) == 0
    # each spread by d, across the line that joins them: 2 (V(sqrt2 d) - V(d)).  The small-spread formula, 6 Kc/d^2 at
    # spread d, is 6 times too fast there (two_gravities.py T3)
    rate4 = 2 * (1 - 1 / math.sqrt(2)) * GN * (1e-14)**2 / (HBAR * 200e-6)      # a table-top test's size
    c4 = 0.1 < rate4 < 0.40
    rows = []
    for ell in ELLS:
        m1 = math.sqrt(3 * math.pi * HBAR * ell / (4 * GN))        # mass for 1 rad/s at d = spread = ell
        r_kg = 4 * GN * ell * 1.0**2 / (3 * math.pi * HBAR * ell**2)   # rad/s for two 1 kg bodies, same layout
        rows.append((ell, m1, r_kg, C / ell))
    return c1 and c2 and c3 and c4, dict(rate4=rate4, rows=rows)


def b8_local_cannot():
    rng = np.random.default_rng(729)
    def ru(n):
        q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        return q * (np.diag(r) / abs(np.diag(r)))
    psi = rng.normal(size=(4, 5)) + 1j * rng.normal(size=(4, 5))
    psi /= np.linalg.norm(psi)
    def ent(p):
        s = np.linalg.svd(p, compute_uv=False)**2
        return float(-np.sum(s * np.log2(s)))
    e0 = ent(psi)
    worst = 0.0
    for _ in range(20):
        worst = max(worst, abs(ent(ru(4) @ psi @ ru(5).T) - e0))
    joint = ru(20) @ psi.reshape(20)                    # an action on both at once does change it
    return worst < 1e-10 and abs(ent(joint.reshape(4, 5)) - e0) > 1e-3, worst


# ---------------------------------------------------------------- B9, B10: horizons of the bulk
def pair_bits(x):
    """Bits shared by one wave and its partner; weights e^(-x n), x = 2 pi w / kappa."""
    if x == math.inf:
        return 0.0
    n = 1 / math.expm1(x)
    return (n + 1) * math.log2(n + 1) - (n * math.log2(n) if n > 0 else 0.0)


def b9_flat_horizon():
    y, ell = sp.symbols('y ell', positive=True)
    N = sp.exp(-y / ell)                                # length of the still clock's arrow, |d_t|
    kappa = sp.limit(sp.diff(N, y), y, sp.oo)           # rate of the horizon at y -> infinity (static: kappa = |N'|)
    dist = sp.integrate(1, (y, 0, sp.oo))               # proper distance from the plane to it
    c1 = kappa == 0 and dist == sp.oo
    x = math.inf if MUT != 'cold' else 1.0
    c2 = pair_bits(x) == 0.0
    c3 = abs(pair_bits(1.0) - 1.5013) < 1e-3 and pair_bits(30.0) < 1e-10
    return c1 and c2 and c3, pair_bits(1.0)


def b10_expanding_room():
    rho, rb, ell, G5, H = sp.symbols('rho rho_b ell G5 H', positive=True)
    # bulk beside a plane with dark energy: dr^2 + ell^2 sinh^2(r/ell) dS4(unit), plane at rho_b, sinh rho_b = 1/(H ell)
    J = sp.integrate(sp.sinh(rho)**2, (rho, 0, rb))
    area = 2 * 4 * sp.pi * ell**3 * J                   # the horizon's cut: two 3-balls, one on each side of the plane
    invG4 = (2 * ell / G5) * J / sp.sinh(rb)**2         # weight of the bound wave, both sides
    S5 = area / (4 * G5)
    S4 = sp.pi * invG4 / H**2
    c1 = sp.simplify((S5 - S4).subs(H, 1 / (ell * sp.sinh(rb)))) == 0
    flat = sp.limit((invG4 * G5 / ell).rewrite(sp.exp), rb, sp.oo)   # far-off horizon: G = G5/ell comes back
    c2 = sp.simplify(flat - 1) == 0
    H_L = 67.4e3 / 3.0856775814913673e22 * math.sqrt(0.685)
    L = C / H_L
    bits = math.pi * L**2 / LP2 / math.log(2)
    depth = [e * math.log(2 * L / e) for e in (7.43e-6,) + ELLS]
    c3 = abs(depth[0] - 0.54e-3) < 0.01e-3                     # the record's 0.54 mm (CONTAIN-639)
    return c1 and c2 and c3, dict(L=L, bits=bits, depth=depth, kT_eV=HBAR * H_L / (2 * math.pi) / 1.602176634e-19)


# ---------------------------------------------------------------- B11: a hole that joins two regions
def b11_hole():
    pw = 3 if MUT != 'area' else 2
    N = 2 * math.pi**2 * RH_L5**pw / (4 * math.log(2))
    c1 = abs(N / 2.5e28 - 1) < 0.02                           # the record's 2.5e28 bits
    with mp.workdps(30):
        # entropy density of one polarisation in 4 space dimensions: s = c T^4, c = 15 zeta(5)/(4 pi^2)
        snat = lambda u: (lambda n: (n + 1) * mp.log(n + 1) - n * mp.log(n))(1 / mp.expm1(u))
        cnum = 2 * mp.pi**2 / (2 * mp.pi)**4 * mp.quad(lambda u: u**3 * snat(u), [0, 1, 10, 80])
        c2 = abs(cnum / (15 * mp.zeta(5) / (4 * mp.pi**2)) - 1) < mp.mpf(10)**-12
        # brick wall: S = A * 5 pol * c/((2 pi)^4 3 eps^3); equal to A/(4 l5^3) at eps = e0 l5
        e0 = float((5 * 4 * 15 * mp.zeta(5) / (4 * mp.pi**2) / ((2 * mp.pi)**4 * 3))**(mp.mpf(1) / 3))
    m, w = sp.symbols('m omega', positive=True)
    c3 = sp.simplify(sp.integrate(sp.sqrt(w**2 - m**2), (m, 0, w)) - sp.pi * w**2 / 4) == 0
    rows = []
    for ell in ELLS:
        l5 = (LP2 * ell)**(1 / 3)
        rh = RH_L5 * l5
        r = rh / ell
        state_part = 9 * math.pi / 8 * r                      # S of a 4D hole of the same mass, over S of ours
        glow_part = 2 * math.pi**3 / (3 * float(mp.zeta(3))) * r   # bound wave's share of gravity's waves sent out
        rows.append(dict(ell=ell, l5=l5, rh=rh, r=r, state_part=state_part, glow_part=glow_part,
                         bits4=(state_part * N, glow_part * N),
                         kT_eV=HBAR * C / (2 * math.pi * rh) / 1.602176634e-19,
                         plane_fields_over_bulk=2 / math.pi * e0 / RH_L5))
    c4 = abs(rows[0]['rh'] - 8.5e-18) < 0.1e-18 and abs(rows[1]['rh'] - 2.1e-16) < 0.05e-16   # STATE-706
    return c1 and c2 and c3 and c4, dict(N=N, eps=e0, rows=rows, bits_at_kT=pair_bits(1.0))


# ---------------------------------------------------------------- B12: two unlike gravities
def b12_unlike():
    rng = np.random.default_rng(12)
    out = {}
    counts = []
    for ell in ELLS:
        ours = (GN, ell)
        theirs = (GN / 2, 2 * ell)                           # d(n): half our G, twice our ell
        l5o = (HBAR * ours[0] * ours[1] / C**3)**(1 / 3)
        l5t = (HBAR * theirs[0] * theirs[1] / C**3)**(1 / 3)
        rh = RH_L5 * l5o
        No = 2 * math.pi**2 * rh**3 / (4 * l5o**3 * math.log(2))
        Nt = 2 * math.pi**2 * rh**3 / (4 * l5t**3 * math.log(2))
        E = 3 * math.pi * rh**2 * C**4 / (8 * ours[0] * ours[1])
        counts.append((ell, No, Nt, E, rh / ell, rh / (2 * ell)))
    c1 = all(abs(a[1] / a[2] - 1) < 1e-12 for a in counts)
    c1 = c1 and abs(counts[0][3] / 1.5e19 - 1) < 0.05 and abs(counts[1][3] / 6.1e17 - 1) < 0.05   # STATE-706
    # a fully shared state is a map, and the map is the state (exact, d = 6)
    d = 6
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    U = q * (np.diag(r) / abs(np.diag(r)))
    Phi = U.T / math.sqrt(d)                                  # sum_i |i>|U i>/sqrt d  as a matrix
    c2 = np.allclose(Phi @ Phi.conj().T, np.eye(d) / d) and np.allclose(math.sqrt(d) * Phi.T, U)
    # the smooth state between unlike sides: weights e^(-x_i/2); still only if levels match up to one ratio
    Ei = np.sort(rng.uniform(0, 3, d))
    wts = np.exp(-Ei / 2)
    wts /= np.linalg.norm(wts)
    Psi = np.diag(wts) @ U.T
    def evolve(Eb, ratio, tt):
        Hb = U @ np.diag(Eb) @ U.conj().T
        wb, Vb = np.linalg.eigh(Hb)
        return np.diag(np.exp(-1j * Ei * tt)) @ Psi @ ((Vb * np.exp(1j * wb * tt / ratio)) @ Vb.conj().T).T
    def ent(p):
        s = np.linalg.svd(p, compute_uv=False)**2
        return float(-np.sum(s * np.log2(s)))
    fid_match = abs(np.vdot(Psi, evolve(1.7 * Ei, 1.7, 2.3)))
    Eodd = Ei + rng.uniform(0, 1, d)
    fid_odd = abs(np.vdot(Psi, evolve(Eodd, 1.0, 2.3)))
    same_bits = abs(ent(evolve(Eodd, 1.0, 2.3)) - ent(Psi)) < 1e-10
    c3 = abs(fid_match - 1) < 1e-10 and fid_odd < 0.999 and same_bits
    out.update(counts=counts, fid_match=fid_match, fid_odd=fid_odd, bits=ent(Psi), cap=math.log2(d))
    return c1 and c2 and c3, out


# ---------------------------------------------------------------- B13: a hole of the bulk between us and position n
def b13_bulk_hole_cap():
    """Plane in a bulk with a hole (f = r^2/ell^2 - mu/r^2, from memory, not READ): H^2 gains mu/r^4, 'dark radiation'.
    Shared across the hole: its area/(4 l5^3).  Per volume of our space: (r_h/r)^3/(4 l5^3), (r_h/r)^4 = mu ell^2/r^4."""
    r, ell, mu, rh = sp.symbols('r ell mu r_h', positive=True)
    f = r**2 / ell**2 - mu / r**2
    c1 = sp.simplify(f.subs(mu, rh**4 / ell**2).subs(r, rh)) == 0
    kap = sp.simplify((sp.diff(f, r) / 2).subs(mu, rh**4 / ell**2).subs(r, rh))
    c2 = sp.simplify(kap - 2 * rh / ell**2) == 0
    rho_gamma = 4.6451e-31                                   # kg/m^3, light at 2.7255 K
    dn = 0.3 if MUT != 'radiation' else 3.0e10               # how many more kinds of light the sky allows (assumed)
    rho_d = dn * 0.2271 * rho_gamma
    rows = []
    for e in ELLS:
        x4 = 8 * math.pi * GN * rho_d / 3 * e**2 / C**2      # (r_h/r)^4 today
        per_m3 = x4**0.75 / (4 * LP2 * e) / math.log(2)
        kT = HBAR * C * x4**0.25 / (math.pi * e)             # the hole's heat as our plane sees it
        rows.append((e, per_m3, per_m3 * 0.07, per_m3 * 3.6e80, kT / 1.602176634e-19, 2 * math.pi * HBAR * C / kT))
    c3 = all(row[2] < 2.5e28 for row in rows) and all(row[3] > 2.5e28 for row in rows)
    return c1 and c2 and c3, rows


CHECKS = [('B1', b1_wave_equation), ('B2', b2_edge_and_bound), ('B3', b3_no_far_condition),
          ('B4', b4_bound_wave_pure), ('B5', b5_shared_across), ('B6', b6_no_silent_wave), ('B7', b7_acting),
          ('B8', b8_local_cannot), ('B9', b9_flat_horizon), ('B10', b10_expanding_room), ('B11', b11_hole),
          ('B12', b12_unlike), ('B13', b13_bulk_hole_cap)]
MUTANTS = {'wave': 'B1', 'bound': 'B4', 'mirror': 'B5', 'cold': 'B9', 'area': 'B11', 'radiation': 'B13'}


def run(verbose=True, only=None):
    res = {}
    for name, f in CHECKS:
        if only and name not in only:
            continue
        r = f()
        ok, info = (r if isinstance(r, tuple) else (r, None))
        res[name] = bool(ok)
        if verbose:
            print(f"{name:4s} {'ok  ' if ok else 'FAIL'} {info if info is not None else ''}")
    return res


def main():
    global MUT
    if '--mutants' in sys.argv:
        bad = 0
        for mname, target in MUTANTS.items():
            MUT = mname
            failed = not run(verbose=False, only=[target])[target]
            print(f"mutant {mname:7s} -> {target} {'fails, as it must' if failed else 'PASSES: BAD'}")
            bad += (not failed)
        MUT = None
        print(f"mutants: {len(MUTANTS) - bad}/{len(MUTANTS)} fail as they must")
        sys.exit(1 if bad else 0)
    res = run(verbose=True)
    n = sum(res.values())
    print(f"selftest: {n}/{len(res)}")
    sys.exit(0 if n == len(res) else 1)


if __name__ == '__main__':
    main()
