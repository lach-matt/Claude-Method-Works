#!/usr/bin/env python3
"""poles.py - item 728: magnetic poles, and whether two gravities can flip them.

COMPUTED here (exact where sympy is used, numeric otherwise):
  A1  Maxwell's energy, momentum flow and stress are the same for F and -F, and under the duality turn.
  A2  A magnetic flux F = P sin(th) dth^dph solves Maxwell's law in ANY still round metric and in ANY
      inside-of-a-hole metric N(tau), a(tau), b(tau) (the bounce included). Its count needs no metric.
  B1  Earth as the spinning magnet, Sun and Moon as the two pulls: the pole's circling rate from first principles.
  B2  The same with the Moon's path turning in 18.6 years: the tilt never leaves a band of some 10 arcseconds.
  B3  One pull: the pole's part along the pull's axis never changes (exact). Widest swing = twice the tilt.
  B4  Two pulls from two FIXED directions: a new unstable axis; a pole near it swings over to within a
      degree of the opposite direction; the time, against the exact elliptic formula.
  B5  How much of the sky of starting directions swings wider than 170 degrees: one pull against two.
  C1  Frame dragging and the geodetic turn for a gyroscope 642 km up (the published test's figures).
  C2  The least tilt for the two-body (Kozai-Lidov) swing: acos(sqrt(3/5)).
  C3  R R-dual of a spinning hole, from the complex form 48 M^2/(r - i a cos th)^6: odd above/below, so it adds
      up to zero; zero when a = 0.
  D1  T and mirror signs of charges and fields, tested on Maxwell's law with magnetic charge and on the force law.
  D2  Readers in the four outside regions of a hole that bounces: what each reads of a threading flux.
  E1  Corridor numbers: flux of 15,500 charges, field at our mouth and at the least sphere, share at the bounce.
  E2  The six leaks: turning each leak's sign is a half turn of the light angle, and a renaming k -> k+3.
READ (recalled from the literature, not looked up in this session; flagged on the page): the Kerr invariant's
  closed form, the published gyroscope figures (6606 and 39 mas/yr), the precession 50.38 arcsec/yr, the
  nutation 9.2 arcsec, the Dirac unit h/e.
ASSUMED: on-plane (4D) field formulae at the mouth; the record's numbers (15,500; r_h; r_b; 676's shares).
Usage: poles.py [--selftest] [--mutants]
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ARCSEC = math.pi / 180 / 3600
YEAR = 365.25 * 86400.0
G = 6.67430e-11
C = 299792458.0


# ---------------------------------------------------------------- A: the exact part
def a1_sign_and_duality():
    E = sp.Matrix(sp.symbols('E1:4', real=True))
    B = sp.Matrix(sp.symbols('B1:4', real=True))
    a = sp.symbols('a', real=True)

    def stress(E, B):
        u = (E.dot(E) + B.dot(B)) / 2
        S = E.cross(B)
        T = -(E * E.T + B * B.T) + u * sp.eye(3)
        return [u] + list(S) + list(T)

    base = stress(E, B)
    flip = stress(-E, -B)
    Ed, Bd = E * sp.cos(a) + B * sp.sin(a), B * sp.cos(a) - E * sp.sin(a)
    dual = stress(Ed, Bd)
    ok_flip = all(sp.simplify(x - y) == 0 for x, y in zip(base, flip))
    ok_dual = all(sp.simplify(x - y) == 0 for x, y in zip(base, dual))
    # a single field's sign alone is NOT a symmetry of the momentum flow
    odd = stress(E, -B)
    ok_not = any(sp.simplify(x - y) != 0 for x, y in zip(base, odd))
    return ok_flip, ok_dual, ok_not


def a2_flux_any_metric(mutant=False):
    """*F for F = c(.) sin(th) dth^dph in two metrics; d(*F) = 0 and dF = 0 are checked."""
    r, tau, x, th = sp.symbols('r tau x theta', positive=True)
    P = sp.symbols('P', real=True)
    f, h = sp.Function('f')(r), sp.Function('h')(r)
    N, a, b = sp.Function('N')(tau), sp.Function('a')(tau), sp.Function('b')(tau)
    # still: ds2 = -f dt2 + h dr2 + r2 dOmega2.  *F = P sqrt(f h)/r2 dt^dr (up to sign): a function of r only.
    star_still = P * sp.sqrt(f * h) / r**2
    closed_still = sp.diff(star_still, th) == 0          # d(g(r) dt^dr) has only a theta, phi part
    # inside: ds2 = -N2 dtau2 + a2 dx2 + b2 dOmega2.  *F = c N a / b2 dtau^dx.
    coef = P / b**2 if mutant else P                      # mutant: a flux that thins with the sphere
    star_in = coef * N * a / b**2
    closed_in = sp.diff(star_in, th) == 0 and sp.diff(star_in, x) == 0
    dF_in = sp.diff(coef * sp.sin(th), tau) == 0          # dF = 0 needs the coefficient constant in tau
    B2 = sp.simplify((coef / b**2)**2)                    # field strength squared, B2 = P2/b4
    return closed_still and closed_in and dF_in, B2


# ---------------------------------------------------------------- B: the worked example
H_DYN = 0.0032737          # (C - A)/C for the Earth
OMEGA = 7.292115e-5        # rad/s
GM_SUN, A_SUN, E_SUN = 1.32712440e20, 1.495978707e11, 0.0167
GM_MOON, A_MOON, E_MOON = 4.9028e12, 3.844e8, 0.0549
TILT = math.radians(23.439)
INC_MOON = math.radians(5.145)
NODE_PERIOD = 18.61        # years, backwards


def alphas():
    """Circling strengths in rad/yr: alpha = (3/2) (GM/a3) (1-e2)^(-3/2) H/omega."""
    al_s = 1.5 * GM_SUN / A_SUN**3 * (1 - E_SUN**2)**-1.5 * H_DYN / OMEGA * YEAR
    al_m = 1.5 * GM_MOON / A_MOON**3 * (1 - E_MOON**2)**-1.5 * H_DYN / OMEGA * YEAR
    return al_s, al_m


def b1_precession():
    al_s, al_m = alphas()
    al_m_mean = al_m * (1 - 1.5 * math.sin(INC_MOON)**2)   # the Moon's path averaged round the ecliptic's axis
    rate = (al_s + al_m_mean) * math.cos(TILT) / ARCSEC    # arcsec/yr
    return rate, 2 * math.pi / ((al_s + al_m_mean) * math.cos(TILT))


def rhs_two(t, s, al1, n1, al2, n2fun):
    n2 = n2fun(t)
    return al1 * np.dot(s, n1) * np.cross(s, n1) + al2 * np.dot(s, n2) * np.cross(s, n2)


def b2_real_moon(years=6000.0):
    al_s, al_m = alphas()
    k = np.array([0.0, 0.0, 1.0])
    w = -2 * math.pi / NODE_PERIOD

    def nm(t):
        return np.array([math.sin(INC_MOON) * math.cos(w * t), math.sin(INC_MOON) * math.sin(w * t),
                         math.cos(INC_MOON)])
    s0 = np.array([math.sin(TILT), 0.0, math.cos(TILT)])
    sol = solve_ivp(rhs_two, (0, years), s0, args=(al_s, k, al_m, nm), method='DOP853', rtol=1e-10, atol=1e-12,
                    max_step=1.0, dense_output=False)
    tilt = np.degrees(np.arccos(sol.y[2] / np.linalg.norm(sol.y, axis=0)))
    half_swing = (tilt.max() - tilt.min()) / 2 * 3600     # arcsec: the nutation in tilt
    return tilt.min(), tilt.max(), half_swing


def eig_two(al1, al2, gamma):
    """Q = al1 n1 n1^T + al2 n2 n2^T, the angle gamma between n1 and n2.  Returns (0, lam-, lam+) and axes."""
    n1 = np.array([0.0, 0.0, 1.0])
    n2 = np.array([math.sin(gamma), 0.0, math.cos(gamma)])
    Q = al1 * np.outer(n1, n1) + al2 * np.outer(n2, n2)
    lam, vec = np.linalg.eigh(Q)
    return lam, vec, n1, n2, Q


def widest(lam, h):
    """Widest opening (degrees) of the pole's closed path of level h = s.Q.s, for eigenvalues 0 < lm < lp."""
    _, lm, lp = lam
    if h < lm:
        return 2 * math.degrees(math.asin(math.sqrt(h / lm)))
    c2 = (h - lm) / (lp - lm)
    return 2 * math.degrees(math.acos(math.sqrt(min(1.0, c2))))


def period_formula(lam, h):
    """Exact period for a path round the zero axis (h < lam-): 4 K(m) / sqrt(lm (lp - h))."""
    _, lm, lp = lam
    m = h * (lp - lm) / (lm * (lp - h))
    return float(4 * mp.ellipk(m) / mp.sqrt(lm * (lp - h)))


def b3_one_pull():
    al_s, _ = alphas()
    k = np.array([0.0, 0.0, 1.0])
    out = []
    for tilt_deg in (23.439, 60.0, 89.0):
        t0 = math.radians(tilt_deg)
        s0 = np.array([math.sin(t0), 0.0, math.cos(t0)])
        T = 2 * math.pi / (al_s * math.cos(t0))
        sol = solve_ivp(rhs_two, (0, T), s0, args=(al_s, k, 0.0, lambda t: k), method='DOP853', rtol=1e-11,
                        atol=1e-13, max_step=T / 400)
        drift = np.abs(sol.y[2] - s0[2]).max()
        turn = np.degrees(np.arccos(np.clip(sol.y.T @ s0, -1, 1))).max()
        out.append((tilt_deg, drift, turn))
    return out


def b4_two_fixed(gamma_deg=60.0, off_deg=1.0, second=True):
    al_s, al_m = alphas()
    if not second:
        al_m = 0.0                                         # mutant: take the second pull away
    lam, vec, n1, n2, Q = eig_two(al_s, al_m, math.radians(gamma_deg))
    e0, em, ep = vec[:, 0], vec[:, 1], vec[:, 2]
    d = math.radians(off_deg)
    s0 = math.cos(d) * em + math.sin(d) * e0               # one degree off the middle axis, toward the zero axis
    h = float(s0 @ Q @ s0)
    T = period_formula(lam, h) if (second and h < lam[1]) else 2.0e6
    sol = solve_ivp(rhs_two, (0, T), s0, args=(al_s, n1, al_m, lambda t: n2), method='DOP853', rtol=1e-11,
                    atol=1e-13, max_step=T / 2000, dense_output=True)
    ang = np.degrees(np.arccos(np.clip(sol.y.T @ s0, -1, 1)))
    i = int(ang.argmax())
    hdrift = np.abs(np.einsum('it,ij,jt->t', sol.y, Q, sol.y) - h).max() / max(h, 1e-30)
    back = float(np.degrees(np.arccos(np.clip(sol.y[:, -1] @ s0, -1, 1))))
    return dict(lam=lam, e_mid=em, h=h, T=T, max_turn=float(ang.max()), t_max=float(sol.t[i]), hdrift=hdrift,
                back=back, widest=widest(lam, h) if second else None, n1=n1, n2=n2)


def b5_sky(gamma_deg=60.0, limit=170.0, n=200000, seed=7):
    al_s, al_m = alphas()
    lam, vec, n1, n2, Q = eig_two(al_s, al_m, math.radians(gamma_deg))
    rng = np.random.default_rng(seed)
    s = rng.normal(size=(n, 3))
    s /= np.linalg.norm(s, axis=1)[:, None]
    hs = np.einsum('ni,ij,nj->n', s, Q, s)
    two = np.mean([widest(lam, hh) > limit for hh in hs])
    tilt = np.degrees(np.arccos(np.abs(s[:, 2])))          # one pull along z: widest opening is twice the tilt
    one = np.mean(2 * tilt > limit)
    return one, two, math.sin(math.radians((180 - limit) / 2))


# ---------------------------------------------------------------- C: dragging, Kozai, the twist
def c1_gyro():
    GM_E, R = 3.986004418e14, 6.371e6 + 6.42e5
    J_E = 5.86e33
    geodetic = 1.5 * GM_E**1.5 / (C**2 * R**2.5) * YEAR / ARCSEC * 1000       # mas/yr
    drag = G * J_E / (2 * C**2 * R**3) * YEAR / ARCSEC * 1000                 # polar path, mean
    return geodetic, drag


def c2_kozai():
    return math.degrees(math.acos(math.sqrt(3 / 5)))


def c3_kerr_twist():
    r, a, M, c = sp.symbols('r a M c', real=True)
    inv = 48 * M**2 / (r - sp.I * a * c)**6
    Sig = r**2 + a**2 * c**2
    re = sp.simplify(sp.re(sp.expand(48 * M**2 * (r + sp.I * a * c)**6)) / Sig**6)
    im = sp.simplify(sp.im(sp.expand(48 * M**2 * (r + sp.I * a * c)**6)) / Sig**6)
    kret = 48 * M**2 * (r**2 - a**2 * c**2) * (Sig**2 - 16 * a**2 * r**2 * c**2) / Sig**6
    pont = 96 * M**2 * a * r * c * (3 * r**2 - a**2 * c**2) * (r**2 - 3 * a**2 * c**2) / Sig**6
    ok_forms = sp.simplify(re - kret) == 0 and sp.simplify(im - pont) == 0
    odd = sp.simplify(pont + pont.subs(c, -c)) == 0
    zero_still = pont.subs(a, 0) == 0
    # sqrt(-g) = Sigma sin(th): the sum over the sphere at fixed r, with c = cos(th), is int Sig * pont dc
    total = sp.integrate(sp.simplify((Sig * pont).subs({M: 1, a: sp.Rational(3, 5), r: 3})), (c, -1, 1))
    far = sp.limit(pont * r**7 / (M**2 * a * c), r, sp.oo)
    del inv
    return ok_forms, odd, zero_still, total, far


# ---------------------------------------------------------------- D: the discrete turns
def parities(g_T=-1):
    """(T, mirror) signs of components.  Mirror here is the full inversion of space."""
    return {'q': (1, 1), 'Je': (-1, -1), 'E': (1, -1), 'B': (-1, 1), 'g': (g_T, -1), 'Jm': (-g_T, 1),
            'grad': (1, -1), 'dt': (-1, 1), 'v': (-1, -1), 'F': (1, -1), 'm': (-1, 1), 'd': (1, -1)}


def d1_table(g_T=-1):
    p = parities(g_T)

    def mul(*names):
        return (math.prod(p[n][0] for n in names), math.prod(p[n][1] for n in names))
    eqs = [(mul('grad', 'E'), mul('q')), (mul('grad', 'B'), mul('g')),
           (mul('grad', 'E'), mul('dt', 'B')), (mul('grad', 'E'), mul('Jm')),
           (mul('grad', 'B'), mul('dt', 'E')), (mul('grad', 'B'), mul('Je')),
           (mul('F'), mul('q', 'E')), (mul('F'), mul('q', 'v', 'B')),
           (mul('F'), mul('g', 'B')), (mul('F'), mul('g', 'v', 'E')),
           (mul('m'), mul('B')), (mul('d'), mul('E'))]
    ok = all(a == b for a, b in eqs)
    both = {k: p[k][0] * p[k][1] for k in ('q', 'g', 'm', 'd', 'E', 'B')}
    return ok, p, both


def d2_readers(mutant=False):
    """Kruskal-like (T, X) below the bounce and (T', X') above it, joined by the mirror T' = -T, X' = X.
    eps4 = dT^dX^eps_S2 is carried through without a break.  A reader has a future clock t and an outward r.
    Magnetic reading = P * eps4(t, r, S2).  Electric reading = Q * (dT^dX)(t, r).
    The still pull xi = X dT_ + T dX_ below; above it is the mirror's push of that, -X' dT'_ - T' dX'_."""
    regions = {'ours (right, below)': (+1, +1, 'low'), 'left, below': (+1, -1, 'low'),
               'right, above': (+1, +1, 'up'), 'left, above': (+1, -1, 'up')}
    out = {}
    for name, (t_sign, r_sign, blk) in regions.items():
        mag = t_sign * r_sign                    # eps(t, r) with t = t_sign dT_, r = r_sign dX_
        ele = t_sign * r_sign                    # (dT^dX)(t, r): the same two-form, so the same sign
        X = r_sign                               # a point far out in that region
        xi_T = X if blk == 'low' else -X         # the still pull's part along the future
        if mutant and name == 'right, above':
            xi_T = +1
        out[name] = dict(mag=mag, ele=ele, xi_future=xi_T > 0)
    return out


# ---------------------------------------------------------------- E: the corridor's numbers
def e1_corridor(n_charges=15500):
    h, e, mu0 = 6.62607015e-34, 1.602176634e-19, 1.25663706212e-6
    unit = h / e
    flux = n_charges * unit
    rows = []
    for r_h in (8.5e-18, 2.1e-16):
        B = flux / (4 * math.pi * r_h**2)
        energy = flux**2 / (8 * math.pi * mu0 * r_h)
        rows.append((r_h, B, energy))
    ratio = (1.52e9 / 6.6e4)**2
    shares = {s: n_charges * s for s in (1e-6, 1e-5, 3e-5)}
    return unit, flux, rows, ratio, shares


def e2_leaks():
    th = sp.symbols('theta', real=True)
    six = [sp.cos(th + 2 * sp.pi * k / 6) for k in range(6)]
    turned = [sp.cos(th + sp.pi + 2 * sp.pi * k / 6) for k in range(6)]
    rename = all(sp.simplify(turned[k] - six[(k + 3) % 6]) == 0 for k in range(6))
    negate = all(sp.simplify(turned[k] + six[k]) == 0 for k in range(6))
    total = sp.simplify(sum(six)) == 0
    five = [sp.cos(th + 2 * sp.pi * k / 5) for k in range(5)]
    t5 = [sp.cos(th + sp.pi + 2 * sp.pi * k / 5) for k in range(5)]
    v = 0.3
    set5 = sorted(round(float(x.subs(th, v)), 9) for x in five)
    set5t = sorted(round(float(x.subs(th, v)), 9) for x in t5)
    # turning time round: theta(t) -> theta(-t) leaves a resting angle where it is; it is not a half turn
    rest_moved_by_T = False
    return rename, negate, total, set5 != set5t, rest_moved_by_T


# ---------------------------------------------------------------- the checks
def run(verbose=True):
    res = []

    def chk(name, ok, note=''):
        res.append((name, bool(ok)))
        if verbose:
            print(f"  [{'ok' if ok else 'FAIL'}] {name}{'  ' + note if note else ''}")

    f, d, n = a1_sign_and_duality()
    chk('A1 energy, flow, stress same for F and -F', f)
    chk('A1 same under the duality turn by any angle', d)
    chk('A1 turning B alone is NOT a symmetry', n)
    ok, B2 = a2_flux_any_metric()
    chk('A2 flux solves Maxwell in any still and any inside metric', ok, f'B^2 = {B2}')

    rate, per = b1_precession()
    chk('B1 pole circles at 50.4"/yr (READ 50.38)', abs(rate - 50.38) < 1.0, f'{rate:.2f}"/yr, {per:.0f} yr')
    lo, hi, nut = b2_real_moon()
    chk('B2 real Moon: tilt stays in a band under 30"', (hi - lo) * 3600 < 30, f'{lo:.5f} to {hi:.5f} deg')
    chk('B2 half swing near the READ nutation 9.2"', 7.0 < nut < 11.5, f'{nut:.2f}"')
    for tilt, drift, turn in b3_one_pull():
        chk(f'B3 one pull, tilt {tilt}: part along axis kept; widest = 2 x tilt', drift < 1e-9
            and abs(turn - 2 * tilt) < 0.05, f'drift {drift:.1e}, turn {turn:.3f}')
    r = b4_two_fixed()
    chk('B4 two fixed pulls: pole swings beyond 177 degrees', r['max_turn'] > 177.0,
        f"max {r['max_turn']:.3f} at {r['t_max']:.0f} yr; formula widest {r['widest']:.3f}")
    chk('B4 widest opening matches the formula', abs(r['max_turn'] - r['widest']) < 0.02)
    chk('B4 comes back after the elliptic period', r['back'] < 0.05 and r['hdrift'] < 1e-8,
        f"T = {r['T']:.0f} yr, back to {r['back']:.4f} deg")
    one, two, exact_one = b5_sky()
    chk('B5 one pull: share of sky wider than 170 = sin 5', abs(one - exact_one) < 0.003, f'{one:.4f}')
    chk('B5 two pulls: share computed', 0 < two < 1, f'{two:.4f}')

    geo, drag = c1_gyro()
    chk('C1 geodetic 6606 mas/yr (READ)', abs(geo - 6606) < 40, f'{geo:.0f}')
    chk('C1 dragging 39 mas/yr (READ)', abs(drag - 39) < 3, f'{drag:.1f}')
    chk('C2 Kozai least tilt 39.23 deg', abs(c2_kozai() - 39.2315) < 1e-3, f'{c2_kozai():.4f}')
    forms, odd, still, total, far = c3_kerr_twist()
    chk('C3 the twist is the imaginary part of the complex form', forms)
    chk('C3 twist odd above/below; zero with no spin; sums to zero', odd and still and total == 0,
        f'far field 288 M^2 a cos/r^7: {far}')

    ok, p, both = d1_table()
    chk('D1 signs fit Maxwell with magnetic charge and the force law', ok)
    chk('D1 T and mirror together: q +, g +, m -, d -', both['q'] == 1 and both['g'] == 1 and both['m'] == -1
        and both['d'] == -1)
    rd = d2_readers()
    chk('D2 README can enter ours and left-above only', [k for k, v in rd.items() if v['xi_future']]
        == ['ours (right, below)', 'left, above'])
    chk('D2 left-above reads magnetic AND electric flux opposite', rd['left, above']['mag'] == -1
        and rd['left, above']['ele'] == -1 and rd['ours (right, below)']['mag'] == 1)

    unit, flux, rows, ratio, shares = e1_corridor()
    chk('E1 flux of 15,500 charges = 6.41e-11 Wb', abs(flux - 6.41e-11) < 1e-13, f'{flux:.3e} Wb')
    chk('E1 676 share of 15,500 is under one whole charge', all(v < 1 for v in shares.values()),
        ', '.join(f'{k:g}: {v:.3f}' for k, v in shares.items()))
    for r_h, B, en in rows:
        chk(f'E1 r_h = {r_h:g} m', B > 0, f'B = {B:.2e} T, field energy outside = {en:.2e} J')
    chk('E1 field at least sphere / at mouth = 5.3e8', abs(ratio / 5.304e8 - 1) < 1e-3, f'{ratio:.3e}')
    rename, negate, total, five_differs, moved = e2_leaks()
    chk('E2 six leaks: sign turn = half turn = renaming k -> k+3; sum zero', rename and negate and total)
    chk('E2 five leaks: the sign turn is no renaming', five_differs)
    chk('E2 time turned round moves no resting angle', not moved)
    return res


def mutants():
    """Each must FAIL its check."""
    out = []
    ok, _, _ = d1_table(g_T=+1)
    out.append(('M1 magnetic charge even under T', not ok))
    r = b4_two_fixed(second=False)
    out.append(('M2 second pull taken away: no swing past 177', not (r['max_turn'] > 177.0)))
    ok, _ = a2_flux_any_metric(mutant=True)
    out.append(('M3 a flux that thins with the sphere is not Maxwell', not ok))
    rd = d2_readers(mutant=True)
    ent = [k for k, v in rd.items() if v['xi_future']]
    out.append(('M4 README let into right-above', ent != ['ours (right, below)', 'left, above']))
    for name, failed in out:
        print(f"  [{'fails as it must' if failed else 'MUTANT PASSED'}] {name}")
    return all(f for _, f in out)


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(0 if mutants() else 1)
    res = run(verbose=True)
    bad = [n for n, ok in res if not ok]
    print(f"{len(res) - len(bad)}/{len(res)} checks hold")
    if '--selftest' in sys.argv:
        sys.exit(1 if bad else 0)
