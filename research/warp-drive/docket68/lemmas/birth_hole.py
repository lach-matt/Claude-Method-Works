#!/usr/bin/env python3
"""birth_hole.py  (item 730)

Could our universe and position n have been born inside one hole of the bulk?

The bulk: five dimensions, empty, with a hole.  ds^2 = -f dt^2 + da^2/f + a^2 dx^2, f = a^2/ell^2 - C/a^2 (k = 0).
Units inside the script: r_h = ell = 1 (so f = a^2 - 1/a^2, kappa = 2 r_h/ell^2 = 2) unless SI is said.

COMPUTED here (exact = sympy or closed form; computed = numbers; estimate = a bound or a rough count):
  H1  exact     the plane's push rule gives H^2 = ((1+rho/sigma)^2 - 1)/ell^2 + C/a^4; K^x_x = f t'/a
  H2  exact     at the hole's face (f = 0) H = (1+rho/sigma)/ell; the crossing is smooth (u' -> 1/(2 a')); C > 0 needed
  H3  computed  when and how hot: rho/sigma at the face = 1/(2 delta), delta = dark radiation over the rest
  H4  exact     two planes out of one past end: signs of f t' at each, mirror, no crossing if T1 <= T2
  H5  exact     the wall between unlike bulks: its equation, the two windows for its push, one example of each
  H6  computed  light between the planes: g(a), the last moment that reaches the other while it is inside
  H7  exact     2D plain field in the smooth state: the measure K(tau1, tau2); light cone K = 0 agrees with H6
  H8  estimate  bits: 729's count again; the light-sheet bound; the plane's own heat; energy times size
  H9  computed  the shortest line between the two far sides: t1 + t2 as a function of E, its range, its length
  H10 exact     a tilted wall in a bulk with a hole is not a plain-push wall (638's shape does not just cut it)
  H11 exact     the shared state under both clocks forward: bits kept, the state not still
READ / from the record: ell window 0.667 nm .. 10.607 um; N = 2.5e28 bits; G5 = G ell; BOND-729's B13 table.
ASSUMED: Delta N_eff up to 0.3; standard counts of particles (g = 106.75 above 200 GeV; 3.909 for today's entropy);
  T_cmb = 2.7255 K; thin plane with a tuned push; radiation only on the plane before the face; no inflation after.
FROM MEMORY, not READ: the plane-and-hole law's history in print; the first law of shared bits for small balls.

Usage: birth_hole.py [--selftest] [--mutants]     stdlib + sympy, mpmath, numpy, scipy.  One process, under a minute.
"""
import sys
import math
import numpy as np
import sympy as sp
import mpmath as mp
from scipy import integrate, optimize

HBAR, GN, C0, KB, EV = 1.054571817e-34, 6.67430e-11, 2.99792458e8, 1.380649e-23, 1.602176634e-19
LP2 = HBAR * GN / C0**3
ELLS = (0.667e-9, 10.607e-6)
NREADME = 2.5e28
MUT = None


def fhole(a):
    c = 1.0 if MUT != 'nohole' else -1.0
    return a * a - c / (a * a)


# ---------------------------------------------------------------- H1, H2
def h1_friedmann():
    """Push rule: K^x_x = (1 + rho/sigma)/ell on each of two alike sides.  K^x_x = f t'/a (sympy, from the Gammas)."""
    a, ell, C, tp, ap, e = sp.symbols('a ell C tdot adot epsilon', positive=True)
    f = a**2 / ell**2 - C / a**2
    # Gamma^a_xx = -f a for the metric above; unit normal n_mu = (-adot, tdot) in (t, a); K_xx = -Gamma^l_xx n_l
    g = sp.diag(-f, 1 / f, a**2)
    X = sp.symbols('t a x')
    gs = g.subs(a, X[1])
    gi = gs.inv()
    Gam_a_xx = sum(gi[1, l] * (2 * sp.diff(gs[l, 2], X[2]) - sp.diff(gs[2, 2], X[l])) for l in range(3)) / 2
    c1 = sp.simplify(Gam_a_xx.subs(X[1], a) + f * a) == 0
    Kxx_over_a2 = (f * a * tp) / a**2                        # K^x_x = f tdot / a
    # timelike: -f tdot^2 + adot^2/f = -1  ->  (f tdot)^2 = f + adot^2
    W = a * (1 + e) / ell                                    # f tdot, from the push rule
    H2 = sp.simplify((W**2 - f) / a**2)
    want = ((1 + e)**2 - 1) / ell**2 + C / a**4
    c2 = sp.simplify(H2 - want) == 0 and sp.simplify(Kxx_over_a2 - f * tp / a) == 0
    return c1 and c2, str(sp.factor(want))


def h2_face():
    """At f = 0: H = (1+eps)/ell.  u' = (W - a')/f stays finite: the plane crosses a PAST face from inside."""
    W, f = sp.symbols('W f', positive=True)
    ud = (W - sp.sqrt(W**2 - f)) / f
    c1 = sp.simplify(sp.limit(ud, f, 0) - 1 / (2 * W)) == 0
    eps = 4.0
    c2 = abs(math.sqrt((1 + eps)**2 * 1.0 - fhole(1.0)) - (1 + eps)) < 1e-12      # H ell at a = r_h
    # before the face the plane is at f < 0 (inside); needs C > 0, else f never vanishes
    grid = np.linspace(0.05, 0.999, 400)
    c3 = bool(np.all(fhole(grid) < 0))
    return c1 and c2 and c3, float(fhole(0.5))


# ---------------------------------------------------------------- H3: when, how hot
def delta_early(dn, g=106.75, gs0=3.909, nnu=3.044):
    """Dark radiation over the plane's own radiation while g kinds are light.  rho_r a^4 falls as g^(-1/3)."""
    per_photon = dn * (7 / 8) * (4 / 11)**(4 / 3)
    today = per_photon / (1 + (7 / 8) * (4 / 11)**(4 / 3) * nnu)
    early = per_photon / ((g / 2) * (gs0 / g)**(4 / 3))
    return today, early


def hubble_l(x, eps):
    """H ell as a function of x = a/r_h, radiation only: rho/sigma = eps/x^4, C/a^4 = 1/(ell^2 x^4)."""
    return math.sqrt((1 + eps / x**4)**2 - 1 + 1 / x**4)


def h3_when(dn=0.3):
    if MUT == 'bigdn':
        dn = 3.0e6
    today, early = delta_early(dn)
    eps = 1 / (2 * early)
    tau_l = integrate.quad(lambda x: 1 / (x * hubble_l(x, eps)), 0, 1)[0]          # in units of ell/c
    rows = []
    for ell in ELLS:
        sigma = 3 * C0**4 / (4 * math.pi * GN * ell**2)                              # J/m^3
        gev4 = 1e9 * EV / (HBAR * C0 / (1e9 * EV))**3
        T = (eps * sigma / gev4 / (math.pi**2 / 30 * 106.75))**0.25                  # GeV
        rows.append((ell, sigma**0.25 / gev4**0.25, eps, T, tau_l * ell / C0, (1 + eps) * C0 / ell))
    ok = eps > 1 and all(r[3] > 200 for r in rows) and all(r[4] < 1e-9 for r in rows)
    return ok, dict(delta_today=today, delta_early=early, eps=eps, tau_l=tau_l, rows=rows)


# ---------------------------------------------------------------- the plane's path in units r_h = ell = 1
def Wf(a, eps):
    return a * (1 + eps / a**4)


def chi(a):
    """Light's own time inside the hole, from the past end: chi = integral da/|f|.  Closed form."""
    return 0.25 * (math.log((1 + a) / (1 - a)) - 2 * math.atan(a))


def rstar(a):
    """Tortoise depth with r*(infinity) = 0 (real part inside)."""
    return 0.25 * (math.log(abs((a - 1) / (a + 1))) + 2 * math.atan(a) - math.pi)


def gfun(a, eps):
    """g = u - u(birth), the plane's outgoing time since birth; finite at the face.  Works inside and outside."""
    def integrand(x):
        W = Wf(x, eps)
        ad = math.sqrt(2 * eps / x**2 + eps**2 / x**6 + 1 / x**2)      # a'^2 = W^2 - f, written without the loss
        return 1 / (ad * (W + ad))                           # = (1 - W/a')/|f| inside, same form outside
    if a <= 1:
        return integrate.quad(integrand, 0, a, limit=200)[0]
    return integrate.quad(integrand, 0, 1, limit=200)[0] + integrate.quad(integrand, 1, a, limit=400)[0]


def h4_two_planes(eps=4.76):
    """Plane 1: f t' = +W (comes out on one side).  Plane 2: f t' = -W in the same t (the mirror).  Both push out."""
    sgn2 = -1.0 if MUT != 'push' else +1.0
    D = 0.3
    aa = np.linspace(1e-3, 0.999, 300)
    t1 = np.array([-D / 2 - (chi(a) - gfun(a, eps)) for a in aa])      # t = u + r*, inside: t1 = T1 - (chi - g)
    t2 = np.array([+D / 2 - sgn2 * (chi(a) - gfun(a, eps)) for a in aa])
    apart = bool(np.all(t2 - t1 >= D - 1e-9))               # they never meet again if T1 <= T2
    # the bulk shrinks as you leave each: the kept side is a < a_plane on both; K^x_x = +W/a > 0 on both
    k1 = Wf(0.7, eps) / 0.7
    k2 = (-sgn2) * Wf(0.7, eps) / 0.7                        # mirror turns t and the normal together
    return apart and k1 > 0 and k2 > 0, dict(min_gap=float(np.min(t2 - t1)), D=D)


# ---------------------------------------------------------------- H5: the wall between unlike bulks
def h5_wall():
    """Wall at radius R between bulk 1 (ell1, C1) and bulk 2 (ell2, C2), push s = 8 pi G5 sigma_w/3:
    e1 sqrt(f1 + R'^2) + e2 sqrt(f2 + R'^2) = s R.  Squared twice: R'^2 = -f1 + (f1 - f2 + s^2 R^2)^2/(4 s^2 R^2)."""
    R, s, l1, l2, C1, C2, Rd = sp.symbols('R s ell1 ell2 C1 C2 Rdot', positive=True)
    f1 = R**2 / l1**2 - C1 / R**2
    f2 = R**2 / l2**2 - C2 / R**2
    Rd2 = -f1 + (f1 - f2 + s**2 * R**2)**2 / (4 * s**2 * R**2)
    r1 = (f1 - f2 + s**2 * R**2) / (2 * s * R)               # = e1 sqrt(f1 + R'^2)
    r2 = (f2 - f1 + s**2 * R**2) / (2 * s * R)               # = e2 sqrt(f2 + R'^2)
    c1 = sp.simplify(r1**2 - (f1 + Rd2)) == 0 and sp.simplify(r2**2 - (f2 + Rd2)) == 0
    c1 = c1 and sp.simplify(r1 + r2 - s * R) == 0
    lead = sp.simplify(sp.limit(Rd2 / R**2, R, sp.oo))
    c2 = sp.simplify(lead - (((1 / l1**2 - 1 / l2**2) + s**2)**2 / (4 * s**2) - 1 / l1**2)) == 0
    # the leading term vanishes exactly at s = 1/l1 + 1/l2 and at s = |1/l1 - 1/l2|
    c3 = sp.simplify(lead.subs(s, 1 / l1 + 1 / l2)) == 0 and sp.simplify(lead.subs(s, 1 / l1 - 1 / l2)) == 0

    def run(l1v, l2v, C1v, C2v, sv):
        F1 = lambda r: r * r / l1v**2 - C1v / r**2
        F2 = lambda r: r * r / l2v**2 - C2v / r**2
        V = lambda r: -(-F1(r) + (F1(r) - F2(r) + sv**2 * r * r)**2 / (4 * sv**2 * r * r))
        rr = np.geomspace(1e-2, 1e3, 20000)
        vv = np.array([V(r) for r in rr])
        idx = np.where(vv > 0)[0]
        if len(idx) == 0:
            return None
        Rmax = optimize.brentq(V, rr[idx[0] - 1], rr[idx[0]])
        e1 = (F1(Rmax) - F2(Rmax) + sv**2 * Rmax**2)
        e2 = (F2(Rmax) - F1(Rmax) + sv**2 * Rmax**2)
        return Rmax, (C1v * l1v**2)**0.25, (C2v * l2v**2)**0.25, math.copysign(1, e1), math.copysign(1, e2)
    # A: both sides shrink away from the wall (two throats; the wall is a third, short-lived plane)
    sA = 1.2 if MUT != 'heavy' else 2.5                      # window: sqrt|1/l1^2 - 1/l2^2| < s < 1/l1 + 1/l2
    A = run(1.0, 1.5, 1.0, 1.0, sA)
    okA = A is not None and A[0] > A[1] and A[0] > A[2] and A[3] > 0 and A[4] > 0
    # B: one throat, in the deeper bulk (2); the wall comes out on plane 1's side and falls back
    # sqrt(f2 + R'^2) - sqrt(f1 + R'^2) = s R: same square; signs (e1, e2) = (-, +); window 1/l2 - 1/l1 < s
    B = run(1.0, 0.6, 1.0, 1.0, 0.9)                         # 1/0.6 - 1 = 0.667 < 0.9 < sqrt(1/0.36 - 1) = 1.333
    okB = B is not None and B[3] < 0 and B[4] > 0 and B[0] > B[1]
    # a timelike wall never turns inside a face: R'^2 = r_i^2 - f_i >= -f_i > 0 where f_i < 0 (exact, from c1)
    return c1 and c2 and c3 and okA and okB, dict(A=A, B=B)


# ---------------------------------------------------------------- H6: light between the planes
def h6_light(eps=4.76):
    """Inside, light runs along t -/+ chi.  From plane 1 at a_e it meets plane 2 at a_r where
    g(a_r) = D + 2 chi(a_e) - g(a_e).  Plane 2 is still inside iff the right side is below Delta = g(face)."""
    Delta = gfun(1.0, eps)
    rows = []
    for D in (0.0, 0.25 * Delta, 0.5 * Delta, 0.9 * Delta, 1.5 * Delta):
        if D >= Delta:
            rows.append((D / Delta, None, None))
            continue
        ae = optimize.brentq(lambda a: D + 2 * chi(a) - gfun(a, eps) - Delta, 1e-6, 1 - 1e-12)
        tau_frac = integrate.quad(lambda x: 1 / (x * hubble_l(x, eps)), 0, ae)[0] / \
            integrate.quad(lambda x: 1 / (x * hubble_l(x, eps)), 0, 1)[0]
        rows.append((D / Delta, ae, tau_frac))
    # an independent check of one meeting, straight in (t, a): t2(a_r) = t1(a_e) + chi(a_r) - chi(a_e)
    D, ae = 0.0, 0.1
    target = D + 2 * chi(ae) - gfun(ae, eps)
    ar = optimize.brentq(lambda a: gfun(a, eps) - target, ae, 1 - 1e-13)
    dtda1 = lambda x: -Wf(x, eps) / (abs(fhole(x)) * math.sqrt(Wf(x, eps)**2 - fhole(x)))
    t1e = integrate.quad(dtda1, 0, ae, limit=200)[0]
    t2r = D - integrate.quad(dtda1, 0, ar, limit=400)[0]
    ray = t1e + integrate.quad(lambda x: 1 / abs(fhole(x)), ae, ar, limit=400)[0]
    c1 = abs(t2r - ray) < 1e-6
    # light sent just before the face arrives without end later: target grows without bound as a_e -> 1
    late = [D + 2 * chi(1 - 10.0**(-k)) - gfun(1 - 10.0**(-k), eps) for k in (2, 6, 10)]
    c2 = late[0] < late[1] < late[2] and late[2] > 5 * Delta
    c3 = rows[0][1] is not None and 0 < rows[0][1] < 1 and rows[-1][1] is None
    # where light sent from inside lands when plane 2 is already out: a_r/r_h for a few a_e (D = 0)
    out_rows = []
    for a_e in (0.3, 0.6, 0.9, 0.99):
        tg = 2 * chi(a_e) - gfun(a_e, eps)
        out_rows.append((a_e, optimize.brentq(lambda a: gfun(a, eps) - tg, a_e, 1e6)))
    c4 = all(r[1] > 1 for r in out_rows) and out_rows[0][1] < out_rows[-1][1]
    return c1 and c2 and c3 and c4, dict(Delta=Delta, rows=rows, late=late, ar=ar, out_rows=out_rows)


# ---------------------------------------------------------------- H7: plain field, smooth state, the measure K
def kruskal(a, eps, D):
    """Plane 1 born at t = -D/2.  U = -exp(-kappa u), V = sign(f) exp(kappa v), kappa = 2, v = u + 2 r*."""
    u = -D / 2 + math.pi / 4 + gfun(a, eps)
    v = u + 2 * rstar(a)
    return -math.exp(-2 * u), math.copysign(math.exp(2 * v), fhole(a))


def kmeasure(a1, a2, eps, D):
    """K = -(dU)(dV) between plane 1 at a1 and plane 2 (the mirror, U <-> V) at a2.  The 2D massless field in the
    smooth state has <phi phi> = -(1/4 pi) ln K.  K = 0: joined by light.  K large: nothing in common left."""
    U1, V1 = kruskal(a1, eps, D)
    V2, U2 = kruskal(a2, eps, D)
    return -(U1 - U2) * (V1 - V2)


def h7_pairing(eps=4.76):
    D = 0.0
    Delta = gfun(1.0, eps)
    # the light cone of H6 is K = 0
    ae = 0.5
    ar = optimize.brentq(lambda a: gfun(a, eps) - (D + 2 * chi(ae) - gfun(ae, eps)), ae, 1e6)
    c1 = abs(kmeasure(ae, ar, eps, D)) < 1e-6
    c1 = c1 and kmeasure(ae, 0.9 * ar, eps, D) * kmeasure(ae, 1.1 * ar, eps, D) < 0
    # equal moments, both far outside: ln K grows as kappa (v1 + v2): the plain correlation dies
    eq = [(A, math.log(kmeasure(A, A, eps, D))) for A in (1.5, 3.0, 10.0, 100.0)]
    c2 = all(eq[i][1] < eq[i + 1][1] for i in range(3))
    # late here, any moment there: K is least where plane 2 is at its face (a2 -> 1), not at the equal moment
    A1 = 50.0
    a2s = [1.0001, 1.01, 1.5, 5.0, 50.0, 500.0]
    ks = [kmeasure(A1, a2, eps, D) for a2 in a2s]
    c3 = ks[0] == min(ks) and ks[4] > 10 * ks[0]
    # a late moment here lies on the light cone of a moment there just before its face: K changes sign at a2*
    cone = []
    for a1 in (1.5, 3.0, 6.0):
        a2s_ = optimize.brentq(lambda a2: kmeasure(a1, a2, eps, D), 1e-3, 1 - 1e-12)
        u1 = -D / 2 + math.pi / 4 + gfun(a1, eps)
        approx = 2 * math.exp(math.pi / 2 - 2 * (u1 + math.pi / 4 + Delta))       # 1 - a2*, for a2* near 1
        cone.append((a1, 1 - a2s_, approx))
    c4 = cone[0][1] > cone[1][1] > cone[2][1] > 0 and abs(cone[2][1] / cone[2][2] - 1) < 0.05
    return c1 and c2 and c3 and c4, dict(eq=eq, late=list(zip(a2s, ks)), Delta=Delta, cone=cone)


# ---------------------------------------------------------------- H8: bits
def h8_bits(dn=0.3):
    rho_gamma = 4.6451e-31                                   # kg/m^3, light at 2.7255 K (as gravity_bond.py B13)
    u_d = dn * 0.2271 * rho_gamma * C0**2                    # J/m^3 of dark radiation today
    s0 = (2 * math.pi**2 / 45) * 3.909 * (KB * 2.7255 / (HBAR * C0))**3 / math.log(2)      # bits/m^3 today
    Vbody, Vsky = 0.07, 3.6e80
    Rbody = (3 * Vbody / (4 * math.pi))**(1 / 3)
    _, early = delta_early(dn)
    eps = 1 / (2 * early)
    out = dict(u_d=u_d, s0=s0, rows=[])
    for ell in ELLS:
        x4 = 8 * math.pi * GN * (u_d / C0**2) / 3 * ell**2 / C0**2                # (r_h/a)^4 today
        per_m3 = x4**0.75 / (4 * LP2 * ell) / math.log(2)                         # face/(4 G5) per m^3 of our space
        kT = HBAR * C0 * x4**0.25 / (math.pi * ell)
        lam = 2 * math.pi * HBAR * C0 / kT
        per_patch = ell**2 / (4 * LP2) / math.log(2)                              # per ell^3 at the face: light-sheet
        sigma = 3 * C0**4 / (4 * math.pi * GN * ell**2)
        T4 = eps * sigma / (math.pi**2 / 30 * 106.75) * (HBAR * C0)**3             # (kT)^4 at the face
        s_face = (2 * math.pi**2 / 45) * 106.75 * (T4**0.25 / (HBAR * C0))**3 / math.log(2)
        heat_frac = s_face * (4 * LP2 * ell) * math.log(2)                        # plane's heat over the face count
        en_size = 6 * eps / (1 + eps)                                             # energy x size over the face count
        side = (NREADME / per_m3)**(1 / 3)
        kappa_u = 4 * math.pi**2 * 4.4e26 / lam
        out['rows'].append(dict(ell=ell, per_m3=per_m3, body=per_m3 * Vbody, sky=per_m3 * Vsky, kT_eV=kT / EV, lam=lam,
                                per_patch=per_patch, heat_frac=heat_frac, en_size=en_size, side=side, kappa_u=kappa_u))
    # first law for a ball smaller than the waves: dS = 2 pi * integral (R^2 - r^2)/(2R) u d^3x = (8 pi^2/15) u R^4
    r, R = sp.symbols('r R', positive=True)
    coef = sp.integrate(2 * sp.pi * (R**2 - r**2) / (2 * R) * 4 * sp.pi * r**2, (r, 0, R)) / R**4
    c1 = sp.simplify(coef - sp.Rational(8, 15) * sp.pi**2) == 0
    fl = lambda Rr: float(coef) * u_d * Rr**4 / (HBAR * C0) / math.log(2)
    out['body_firstlaw'] = fl(Rbody)
    out['R_for_N'] = (NREADME * math.log(2) * HBAR * C0 / (float(coef) * u_d))**0.25
    out['cross_over_lam'] = (10 / (3 * math.pi)) / (2 * math.pi)                  # R/lambda where the two counts meet
    out['passed_body'], out['passed_sky'] = s0 * Vbody, s0 * Vsky
    out['passed_side'] = (NREADME / s0)**(1 / 3)
    b = out['rows']
    ref = ((1.9e21, 1.3e20, 6.7e101), (2.4e23, 1.7e22, 8.5e103))                  # BOND-729's table, READ
    c2 = all(abs(b[i]['per_m3'] / ref[i][0] - 1) < 0.05 and abs(b[i]['body'] / ref[i][1] - 1) < 0.05
             and abs(b[i]['sky'] / ref[i][2] - 1) < 0.05 for i in range(2))
    c3 = all(x['body'] < NREADME < x['sky'] for x in b) and out['body_firstlaw'] < 1e-10 * NREADME
    c4 = all(x['lam'] > 1e6 * out['R_for_N'] for x in b) and out['passed_body'] < NREADME < out['passed_sky']
    c5 = all(x['heat_frac'] < 1e-6 for x in b)
    return c1 and c2 and c3 and c4 and c5, out


# ---------------------------------------------------------------- H9: the shortest line between the far sides
def tsum_of_E(E):
    """t1 + t2 (both clocks forward, far sides) of the line with f t' = E.  Principal value across the face."""
    ym = (-E * E + math.sqrt(E**4 + 4)) / 2                  # a_min^2
    b2 = 1 / ym
    s0 = math.sqrt(1 - ym)
    G = lambda s: E * (ym + s * s) / ((ym + s * s + 1) * math.sqrt(ym + s * s + b2))
    g0 = G(s0)
    def reg(s):
        if abs(s - s0) < 1e-9:
            s = s0 + 1e-9
        return (G(s) / (s + s0) - g0 / (2 * s0)) / (s - s0)
    S = 2000.0
    val = integrate.quad(reg, 0, S, points=[s0], limit=400)[0] + g0 / (2 * s0) * math.log((S - s0) / s0)
    return 2 * val


def h9_line():
    Es = [0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0, 100.0, 1000.0]
    ts = [tsum_of_E(E) for E in Es]
    Lreg = [-0.5 * math.log(E**4 + 4) for E in Es]           # length less 2 ln(2A), exact: -(1/2) ln(E^4 + 4)
    A, E = 300.0, 1.3                                        # check the closed form against a straight integral
    ym = (-E * E + math.sqrt(E**4 + 4)) / 2
    Lnum = integrate.quad(lambda y: 1 / math.sqrt((y - ym) * (y + 1 / ym)), ym, A * A, limit=400)[0]
    c1 = abs(Lnum - 2 * math.log(2 * A) - (-0.5 * math.log(E**4 + 4))) < 1e-3
    lim = math.pi / 2      # pi/kappa: light off the hole's end joins t1 + t2 = pi/kappa
    c2 = abs(abs(ts[-1]) - lim) < 0.005 and abs(ts[0]) < 0.05
    c3 = all(ts[i] < ts[i + 1] for i in range(len(ts) - 1)) and max(abs(t) for t in ts) < lim
    return c1 and c2 and c3, dict(rows=list(zip(Es, ts, Lreg)), lim=lim)


# ---------------------------------------------------------------- H10: 638's tilted walls and a hole
def h10_tilted_wall():
    """Bulk (1/z^2)(-h dt^2 + dx^2 + dw^2 + dz^2/h), h = 1 - mu z^3 (a 4D stand-in).  Wall w = m z.
    A plain-push wall needs K_ab = lam gamma_ab.  With mu = 0 it holds for every tilt.  With a hole it fails."""
    t, x, w, z, m, mu = sp.symbols('t x w z m mu', positive=True)
    h = 1 - mu * z**3
    X = [t, x, w, z]
    g = sp.diag(-h / z**2, 1 / z**2, 1 / z**2, 1 / (h * z**2))
    gi = g.inv()
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l]))
                 for l in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    n = [0, 0, 1, -m]                                        # covector normal to w - m z = 0 (not normalised)
    E = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, m, 1]]           # tangents: t, x, and along the wall
    K = sp.Matrix(3, 3, lambda i, j: -sum(n[l] * Gam[l][mm][nn] * E[i][mm] * E[j][nn]
                                          for l in range(4) for mm in range(4) for nn in range(4)))
    gam = sp.Matrix(3, 3, lambda i, j: sum(g[mm, nn] * E[i][mm] * E[j][nn] for mm in range(4) for nn in range(4)))
    r_t = sp.simplify(K[0, 0] / gam[0, 0])
    r_x = sp.simplify(K[1, 1] / gam[1, 1])
    r_s = sp.simplify(K[2, 2] / gam[2, 2])
    flat_ok = sp.simplify((r_t - r_x).subs(mu, 0)) == 0 and sp.simplify((r_s - r_x).subs(mu, 0)) == 0
    hole_fails = sp.simplify(r_t - r_x) != 0
    untilted_ok = sp.simplify((r_t - r_x).subs(m, 0)) == 0 and sp.simplify((r_s - r_x).subs(m, 0)) == 0
    return flat_ok and hole_fails and untilted_ok, str(sp.factor(sp.simplify(r_t - r_x)))


# ---------------------------------------------------------------- H11: the shared state and two forward clocks
def h11_clocks():
    """|S> = sum_n w_n |n>|n>, w_n ~ exp(-x n/2).  Clock 1 forward with clock 2 back: still.  Both forward: it turns,
    with the bits unchanged.  Pairs are then (t, -t), not (t, t)."""
    with mp.workdps(30):
        xw = mp.mpf(1)
        w = [mp.e**(-xw * n / 2) for n in range(40)]
        nrm = mp.sqrt(sum(v * v for v in w))
        w = [v / nrm for v in w]
        bits = -sum(v * v * mp.log(v * v, 2) for v in w)
        t = mp.mpf('0.7')
        still = abs(sum(v * v * mp.e**(-1j * n * t) * mp.e**(+1j * n * t) for n, v in enumerate(w)))
        turns = abs(sum(v * v * mp.e**(-2j * n * t) for n, v in enumerate(w)))
        want = abs((1 - mp.e**(-xw)) / (1 - mp.e**(-xw - 2j * t)))
        c1 = abs(still - 1) < mp.mpf(10)**-25 and abs(turns - want) < mp.mpf(10)**-15 and turns < 0.9
        n_th = 1 / (mp.e**xw - 1)
        c2 = abs(bits - ((n_th + 1) * mp.log(n_th + 1, 2) - n_th * mp.log(n_th, 2))) < mp.mpf(10)**-12
    return bool(c1 and c2), dict(bits=float(bits), overlap=float(turns))


CHECKS = [('H1', h1_friedmann), ('H2', h2_face), ('H3', h3_when), ('H4', h4_two_planes), ('H5', h5_wall),
          ('H6', h6_light), ('H7', h7_pairing), ('H8', h8_bits), ('H9', h9_line), ('H10', h10_tilted_wall),
          ('H11', h11_clocks)]
MUTANTS = {'nohole': 'H2', 'bigdn': 'H3', 'push': 'H4', 'heavy': 'H5'}


def run(names=None, quiet=False):
    res = {}
    for name, fn in CHECKS:
        if names and name not in names:
            continue
        try:
            ok, info = fn()
        except Exception as ex:                              # a mutant may break the arithmetic itself
            ok, info = False, 'error: %s' % ex
        res[name] = (bool(ok), info)
        if not quiet:
            print('%-4s %s' % (name, 'pass' if ok else 'FAIL'))
    return res


def report():
    res = run()
    print()
    h3 = res['H3'][1]
    print('H1  H^2 =', res['H1'][1])
    print('H3  dark radiation over the rest: today %.4f, early %.4f; rho/sigma at the face %.2f; age %.4f ell/c'
          % (h3['delta_today'], h3['delta_early'], h3['eps'], h3['tau_l']))
    for r in h3['rows']:
        print('    ell %.3e m: push^(1/4) %.3e GeV, T %.3e GeV, age %.2e s, H %.2e /s' % (r[0], r[1], r[3], r[4], r[5]))
    for dn in (0.03, 0.003):
        ok, x = h3_when(dn)
        print('    Delta N = %g: rho/sigma %.1f, T %.2e and %.2e GeV, age %.1e and %.1e s'
              % (dn, x['eps'], x['rows'][0][3], x['rows'][1][3], x['rows'][0][4], x['rows'][1][4]))
    print('H5  wall A (R_max, r_h1, r_h2, e1, e2):', res['H5'][1]['A'])
    print('    wall B (R_max, r_h1, r_h2, e1, e2):', res['H5'][1]['B'])
    h6 = res['H6'][1]
    print('H6  Delta = g(face) = %.4f (units ell^2/r_h)' % h6['Delta'])
    for D, ae, tf in h6['rows']:
        print('    D/Delta %.2f: last a_e/r_h %s, at %s of the age at the face'
              % (D, 'none' if ae is None else '%.4f' % ae, 'none' if tf is None else '%.1e' % tf))
    print('    arrival g for a_e = 1 - 1e-2, 1e-6, 1e-10:', ['%.2f' % v for v in h6['late']])
    print('    sent at a_e/r_h, lands at a_r/r_h (D = 0):', [(a, '%.3g' % b) for a, b in h6['out_rows']])
    h7 = res['H7'][1]
    print('H7  equal moments (a/r_h, ln K):', [(a, round(v, 2)) for a, v in h7['eq']])
    print('    late here (a1 = 50), plane 2 at a2:', [(a, '%.3g' % v) for a, v in h7['late']])
    print('    a1, 1 - a2*/r_h on our light cone, closed form:', [(a, '%.3g' % x, '%.3g' % y) for a, x, y in h7['cone']])
    h8 = res['H8'][1]
    print('H8  dark radiation today %.3e J/m^3; entropy of the sky %.3e bits/m^3' % (h8['u_d'], h8['s0']))
    for x in h8['rows']:
        print('    ell %.3e: per m^3 %.2e, body %.2e, sky %.2e, kT %.1e eV, wave %.2e m, per ell^3 at face %.1e,'
              % (x['ell'], x['per_m3'], x['body'], x['sky'], x['kT_eV'], x['lam'], x['per_patch']))
        print('      heat/face %.1e, energy x size/face %.2f, side for N %.0f m, kappa u today %.1e'
              % (x['heat_frac'], x['en_size'], x['side'], x['kappa_u']))
    print('    first law, body: %.2e bits; ball radius for N: %.0f m; counts meet at R = %.3f wavelengths'
          % (h8['body_firstlaw'], h8['R_for_N'], h8['cross_over_lam']))
    print('    passed, by the plane\'s own heat: body %.1e, sky %.1e, cube side for N %.2e m'
          % (h8['passed_body'], h8['passed_sky'], h8['passed_side']))
    print('H9  E, t1+t2 (units ell^2/r_h), length less 2 ln 2A:')
    for E, tt, L in res['H9'][1]['rows']:
        print('    %7.2f  %+.4f  %+.4f' % (E, tt, L))
    print('    pi/kappa = %.4f' % res['H9'][1]['lim'])
    print('H10 K_tt/g_tt - K_xx/g_xx on a tilted wall:', res['H10'][1])
    print('H11', res['H11'][1])
    return all(v[0] for v in res.values())


def selftest():
    res = run()
    good = sum(v[0] for v in res.values())
    print('selftest %d/%d' % (good, len(res)))
    return good == len(res)


def mutants():
    global MUT
    caught = 0
    for mname, target in MUTANTS.items():
        MUT = mname
        ok = run([target], quiet=True)[target][0]
        MUT = None
        print('mutant %-7s on %-3s: %s' % (mname, target, 'caught' if not ok else 'NOT CAUGHT'))
        caught += (not ok)
    print('mutants %d/%d' % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest() else 1)
    if '--mutants' in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if report() else 1)
