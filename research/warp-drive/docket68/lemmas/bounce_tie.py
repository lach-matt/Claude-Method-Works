#!/usr/bin/env python3
"""bounce_tie.py -- item 732: what ties both positions together in the quantum bounce (QB).

The record's reduced system (BOUNCE-PROOF.md L2 to L8): Y = r^2, xi = -r^2 f, k = p_xi,
xi = xi0 - (9Y - (3/2) L Y^2)/k^2, mass mu = xi0 k^2/9.
k > 0 falls, k < 0 rises.  tau = 9/|k| is three times the outside time t that a unit of z stands
for.  A joint takes every state on k > 0 to one on k < 0 and loses nothing (a unitary map).

  T1 (exact) The pair: dxi0^dk = -sgn(k) dmu^dtau.  QB's joints give mu_in + mu_out = 2 mu_p(k).  "Same mass, same
     length, turned round" reverses the pair's sign.
  T2 (exact) No joint keeps the mass of every state, whatever it does to k and tau.  The mass moves a state along tau: on
     the falling side by a shift that loses nothing, on the rising side by one that loses all in the end.  A map that
     keeps the mass must swap the two, so it loses long stretches.  The rope over a pulley, tau_out = g - tau_in, keeps
     every mass for stretches shorter than g and has no place for the rest.
  T3 (exact) Marks along z.  One stretch: chi may be any function X of the outside time it stands for.  Put together out
     of parts: X is straight, chi = -18 mu_p/k, one pivot.
  T4 (exact) Any place-by-place joint that doesn't care for the marks, k-keeping or not: mu_out = F(mu), tau_out =
     h(mu) tau, F' h = -1.  h > 0, so F falls: one mass at most comes out as it went in.
  T5 (exact and computed) A real example: a thin sheet across the inside with push w(Y) = a/Y.  It bounces every hole,
     and F' h = -1.  A sheet that does not bounce has F' h = +1 (the control).
  T6 (exact) Two ends.  In five dimensions the action's pair along a slice is (M, -T'), M' = 0 by the constraints, with
     the size of the bracket right: M = 3 pi mu/(8 G5).  So what is left is (M, the setting of the end clocks).
  T7 (computed) A joint e^{i phi(M)} keeps every mass and moves the setting by phi'(M).  A joint M -> F(M) loses nothing
     either, is as even along z, and doesn't keep it: the clocks' rates then differ by F'.  Equal mass isn't forced.
  T8 (exact) A slice from our outside to position n's, crossed at one place only.  Joined place by place, the pair left
     is (M, how position n's clock is set against ours) wherever the crossing is.  With equal masses 2 dM^dt is left
     over at the crossing place: something there would have to bear 2M.
  T9 (computed) The trade for a body's README hole.
  T10 (computed) The half-way bit.
  T11 (exact) The other kept numbers (a charge threading the line; the bulk's constant): the inside alone can keep them.

READ from the record: N = 2.5e28, r_h = 1.52e9 l5, ell = 0.667 nm and 10.607 um, the place of the bounce (1.4565 l5/c at
sT = 0.478).  ASSUMED: vacuum, round, two ends that are quiet far away; phases worked at leading order in T4, T5, T8.
Nothing here is about which partner holds a share.   Run: python3 bounce_tie.py | --selftest | --mutants
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

R = sp.Rational


def t1(mut=False):
    x0, k = sp.symbols('xi0 k', real=True, nonzero=True)
    chi = sp.Function('chi')
    ok = True
    for s in (1, -1):
        kk = s * sp.Symbol('q', positive=True); q = sp.Symbol('q', positive=True)
        mu, tau = x0 * k**2 / 9, 9 / (s * k)
        J = sp.Matrix([mu, tau]).jacobian([x0, k]).det()                        # dmu^dtau = J dxi0^dk
        ok &= sp.simplify(J.subs(k, kk) * (-s) - 1) == 0
    x1, k1 = sp.diff(chi(k), k) - x0, -k
    ok &= sp.simplify(sp.Matrix([x1, k1]).jacobian([x0, k]).det() - 1) == 0       # QB's joint keeps the pair
    ok &= sp.simplify(x1 * k1**2 / 9 + x0 * k**2 / 9 - k**2 * sp.diff(chi(k), k) / 9) == 0
    same = (x0, -k) if not mut else (x1, k1)                                    # same mass, same length
    ok &= sp.Matrix(same).jacobian([x0, k]).det() == -1
    return bool(ok), "pair, pivot rule, and the reversed sign: exact"


def t2(mut=False):
    # mass operator: falling side -i d/dtau, rising side +i d/dtau, both on tau > 0 (from xi0 = i d/dk, half densities)
    k, t = sp.symbols('k tau', positive=True)
    f = sp.Function('f')
    phi = f(9 / k) * 3 / k                                                      # sqrt(dtau/dk) f(tau)
    m = (sp.I / 9) * (k**2 * sp.diff(phi, k) + k * phi)
    want = -sp.I * sp.diff(f(t), t).subs(t, 9 / k) * 3 / k
    ok = sp.simplify((m - want).doit()) == 0
    # deficiency: -i f' = +-i f gives e^{-tau}, e^{+tau}: numbers (1, 0) falling, (0, 1) rising
    n = [sp.integrate(sp.exp(2 * c * t), (t, 0, sp.oo)) for c in (-1, 1)]
    ok &= n[0] == R(1, 2) and n[1] == sp.oo
    # a grid: S = the falling side's shift; the rising side's is its mirror S^T.  Rope on n cells: J S = S^T J, unitary
    n0, g = 400, 160
    S = np.eye(n0, k=-1)
    J = np.zeros((n0, n0)); J[:g, :g] = np.fliplr(np.eye(g))
    inner = slice(0, n0 - 1)
    keeps = np.abs((J @ S - S.T @ J)[inner, inner]).max()
    short, long_ = np.zeros(n0), np.zeros(n0)
    short[40:60] = 1 / math.sqrt(20); long_[200:220] = 1 / math.sqrt(20)
    if mut:
        long_ = short
    ok &= keeps < 1e-15 and abs(np.linalg.norm(J @ short) - 1) < 1e-12 and np.linalg.norm(J @ long_) < 1e-12
    # what the theorem uses: the rising side's shift empties any state, the falling side's loses nothing
    ga = lambda a: float(mp.quad(lambda s: mp.exp(-(s + a - 5)**2), [0, 40])) ** 0.5
    fall = lambda a: float(mp.quad(lambda s: mp.exp(-(s - a - 5)**2), [a, a + 5, a + 40])) ** 0.5
    r = [ga(a) / ga(0) for a in (0, 5, 12)]
    ok &= r[2] < 1e-10 and abs(fall(12) / fall(0) - 1) < 1e-9
    return bool(ok), "deficiency numbers (1,0) and (0,1); the rope: short kept %.2f, long kept %.2f" % (
        np.linalg.norm(J @ short), np.linalg.norm(J @ long_))


def t3(mut=False):
    lam, x, k, N, L, Y, dz, dY, dx = sp.symbols('lambda xi k N Lambda Y dz dY dxi', positive=True)
    Lag = lambda x_, N_, dx_: -R(3, 2) / N_ * dx_ * dY + 6 * N_ - 2 * L * N_ * Y
    ok = sp.simplify(Lag(lam**2 * x, lam * N, lam**2 * dx) - lam * Lag(x, N, dx)) == 0    # action per unit z
    kd = lambda N_: -R(3, 2) / N_ * dY
    ok &= sp.simplify(kd(lam * N) - kd(N) / lam) == 0                          # k -> k/lambda, xi -> lambda^2 xi
    ok &= sp.simplify((lam**2 * x) * (k / lam)**2 - x * k**2) == 0             # the mass doesn't change
    # one stretch of coordinate size dz: P = dz k, dz -> dz/lambda; any X(3 dz/k) is blind to the marks
    ok &= sp.simplify((dz / lam) / (k / lam) - dz / k) == 0
    mp_ = sp.symbols('mu_p', positive=True)
    X = lambda T: -6 * mp_ * T if not mut else -6 * mp_ * T**2                 # chi as a function of t = 3 dz/k
    a, b = sp.symbols('a b', positive=True)
    ok &= sp.expand(X(a + b) - X(a) - X(b)) == 0                               # parts add up only if straight
    chi = X(3 / k)
    ok &= sp.simplify(k**2 * sp.diff(chi, k) / 9 - 2 * mp_) == 0 and sp.simplify(chi + 18 * mp_ / k) == 0
    return bool(ok), "chi = X(t) for one stretch; added up out of parts, chi = -18 mu_p/k"


def t4(mut=False):
    m, t, c = sp.symbols('mu tau c', positive=True)
    F, h = sp.Function('F'), sp.Function('h')
    J = sp.Matrix([F(m), h(m) * t]).jacobian([m, t]).det()
    ok = sp.simplify(J - F(m).diff(m) * h(m)) == 0                             # must be -1: k has turned its sign
    fam = {'pivot': (2 * c - m, 1), 'one over': (c**2 / m, m**2 / c**2)}
    if mut:
        fam['same mass'] = (m, 1)
    for Fm, hm in fam.values():
        ok &= sp.simplify(sp.diff(Fm, m) * hm + 1) == 0
        ok &= sp.simplify((sp.diff(Fm, m) < 0)) in (sp.true, True)
        ok &= len([s for s in sp.solve(sp.Eq(Fm, m), m)]) == 1
    # a README with 1 % fewer bits than the pivot's: mass out over mass in
    u = 0.99 ** (2 / 3)
    return bool(ok), "F falls; 1%% fewer bits than the pivot's come out %.2f %% too heavy" % (100 * ((2 - u) / u - 1))


def sheet(mu, a, bounce=True):
    """surface term W = -(or +) sqrt(xi) a/Y at L = 0, k per outside time: X = k sqrt(xi), X^2 = 9 (mu - Y)"""
    if bounce:
        g = lambda Y: 18 * mu - 9 * Y - 3 * a * mp.sqrt(mu - Y) / Y              # both constraints hold across it
        Y = mp.findroot(g, (mp.mpf(10) ** -9 * mu, mu * (1 - mp.mpf(10) ** -9)), solver='anderson', tol=1e-20)
        X = 3 * mp.sqrt(mu - Y); X1 = X - a / (2 * Y)
        return Y, X, X1, X1**2 / 9 + Y
    Y = mp.mpf(1)                                                              # a sheet put at one fixed size
    X = 3 * mp.sqrt(mu - Y); X1 = X - a
    return Y, X, X1, X1**2 / 9 + Y


def t5(mut=False):
    with mp.workdps(30):
        a, ok, out, worst = mp.mpf(4), True, [], 0
        pivot = None
        for mu in (0.5, 1, 2, 5):
            Y, X, X1, m1 = sheet(mp.mpf(mu), a, not mut)
            ok &= X1 < 0
            d = mp.mpf(10) ** -8
            F1 = (sheet(mu + d, a, not mut)[3] - sheet(mu - d, a, not mut)[3]) / (2 * d)
            h = X / abs(X1)                                                    # tau_out/tau_in at one xi: |k_in/k_out|
            worst = max(worst, abs(F1 * h + 1)); out.append((mu, float(m1)))
        gs = [[18 * mu - 9 * y - 12 * math.sqrt(mu - y) / y for y in np.linspace(1e-4, mu * 0.99999, 4000)]
              for mu in (0.5, 1, 2, 5)]
        ok &= all(sum(p * q < 0 for p, q in zip(g, g[1:])) == 1 for g in gs)     # one meeting place for each hole
        ok &= worst < 1e-9 and all(p[1] > q[1] for p, q in zip(out, out[1:]))
        f = lambda m: sheet(m, a, not mut)[3] - m
        pivot = mp.findroot(f, (mp.mpf(1), mp.mpf(8)), solver='anderson', tol=1e-15) if not mut else 0
        # the control: a sheet that lets the hole go on falling
        d = mp.mpf(10) ** -8
        c0 = sheet(mp.mpf(5), a / 8, False)
        F1 = (sheet(5 + d, a / 8, False)[3] - sheet(5 - d, a / 8, False)[3]) / (2 * d)
        ok &= c0[2] > 0 and abs(F1 * c0[1] / c0[2] - 1) < 1e-9
        return bool(ok), "in -> out: %s; only %.4f keeps its mass; F'h + 1 = %.0e" % (
            ", ".join("%g -> %.3f" % p for p in out), pivot, worst)


def t6(mut=False):
    c, r, Lb = sp.symbols('c r Lambda', real=True)
    A, PA, Q, PQ = [sp.Function(n)(r) for n in ('A', 'P_A', 'R', 'P_R')]        # g_rr = A^2, sphere size R
    a, p, q, q1 = sp.symbols('a p q q1', positive=True)
    F = (q1 / a)**2 - (p / (6 * c * q**2))**2
    M = 3 * c * q**2 * (1 - F - Lb * q**2 / 6)                                  # 3 pi mu/(8 G5), c = pi/(8 G5)
    PM = a * p / (6 * c * q**2 * F)                                            # = -T', by the slice's own geometry
    if mut:
        PM = 2 * PM
    # P_A dA - P_M dM must be a pure change d(omega) at fixed R, R': cross derivatives agree
    ok = sp.simplify(sp.diff(p - PM * sp.diff(M, a), p) - sp.diff(-PM * sp.diff(M, p), a)) == 0
    # the slice: A^2 = -F T'^2 + R'^2/F with T' = -PM
    ok &= sp.simplify(-F * PM**2 + q1**2 / F - a**2) == 0
    # M' is a sum of the constraints
    Q1 = Q.diff(r)
    H = (-PA * PQ / (6 * c * Q**2) + A * PA**2 / (6 * c * Q**3)
         - c * A * Q**3 * (6 / Q**2 - 6 * Q1.diff(r) / (Q * A**2) + 6 * Q1 * A.diff(r) / (Q * A**3)
                           - 6 * Q1**2 / (Q**2 * A**2) - 2 * Lb))
    Hr = PQ * Q1 - A * PA.diff(r)
    Ms = M.subs({a: A, p: PA, q: Q, q1: Q1}, simultaneous=True)
    ok &= sp.simplify(sp.expand(Ms.diff(r) + (Q1 / A) * H + PA / (6 * c * Q**2 * A) * Hr)) == 0
    # the inside's own pair has the same size: c * 3 dmu^dt = dM^dt with M = 3 c mu; c = 2 pi^2/(16 pi G5)
    G5, m = sp.symbols('G5 mu', positive=True)
    ok &= sp.simplify(2 * sp.pi**2 / (16 * sp.pi * G5) * 3 * m - 3 * sp.pi * m / (8 * G5)) == 0
    return bool(ok), "pair (M, -T'), M' = 0, M = 3 pi mu/(8 G5): exact, in five dimensions with the bulk's constant"


def t7(mut=False):
    n = 4096
    M = np.linspace(0, 40, n); dM = M[1] - M[0]
    psi = np.exp(-(M - 20)**2 / (4 * 1.0**2)); psi /= np.sqrt((psi**2).sum() * dM)
    dphi = lambda m: 1.5 + 0.2 * (m - 20)
    phi = 1.5 * M + 0.1 * (M - 20)**2
    out = psi * np.exp(1j * phi)
    if mut:
        out = np.interp(2 * 21 - M, M, psi)                                    # a pivot joint at mass 21
    mean = lambda f: (M * abs(f)**2).sum() * dM
    setting = lambda f: (np.conj(f) * (-1j) * np.gradient(f, dM)).sum().real * dM
    ok = abs(mean(out) - mean(psi)) < 1e-9 and np.abs(abs(out)**2 - abs(psi)**2).max() < 1e-12
    ok &= abs(setting(out) - setting(psi) - 1.5) < 1e-3
    # unequal masses, nothing lost, even along z: a sheet of fixed push at one size r0, sqrt(-f2) = sqrt(-f1) - s
    m1, r0, s = sp.symbols('m1 r0 s', positive=True)
    f1 = m1 / r0**2 - 1
    m2 = r0**2 * (1 + (sp.sqrt(f1) - s)**2)
    rate = sp.sqrt(f1) / (sp.sqrt(f1) - s)                                      # dt2/dt1 from one induced length
    ok &= sp.simplify(sp.diff(m2, m1) * rate - 1) == 0
    ok &= sp.simplify(m2.subs(s, 0) - m1) == 0
    # keep N instead: dM = T dS on both sides, so F' = T2/T1; T of the record's holes, equal size r_h
    x, e1, e2 = sp.symbols('x e1 e2', positive=True)
    T = lambda e: (1 + 2 * x * e) / 1
    ok &= sp.simplify(sp.series(T(e1) / T(e2), x, 0, 2).removeO() - (1 + 2 * (e1 - e2) * x)) == 0
    # dM^dp = dS^d(T p)
    S_, p_ = sp.symbols('S p', positive=True); Tm, Mm = sp.Function('T'), sp.Function('M')
    J = sp.Matrix([S_, Tm(S_) * p_]).jacobian([S_, p_]).det()
    ok &= sp.simplify(J - Tm(S_)) == 0
    return bool(ok), "every mass kept, setting moved by %.3f; a sheet of fixed push loses nothing, masses unequal" % (
        setting(out) - setting(psi))


def t8(mut=False):
    # M paired with -T' (T6).  T' > 0 to the right where the hole falls, T' < 0 where it rises (sign of P_A at F < 0).
    a, p, q, q1, c = sp.symbols('a p q q1 c', positive=True)
    val = {a: 1, q: 1, c: 1, q1: R(1, 10)}
    Tp = lambda P: (-a * P / (6 * c * q**2 * ((q1 / a)**2 - (P / (6 * c * q**2))**2))).subs(val)
    ok = Tp(R(6)) > 0 and Tp(R(-6)) < 0
    # a slice from our outside (clock end TR) over the crossing place (our time u there) to position n's (end TL).
    # Falling part: mass m, times TR .. u.  Rising part: mass F(m), times -h u + b .. TL (it runs the other way: T').
    # Pair: d(-(TR - u))^dm + d(-(t_out - TL))^dF, in the coordinates (m, b, u)
    m, b, u, TR, TL = sp.symbols('m b u TR TL', real=True)
    d = lambda f: [sp.diff(f, v) for v in (m, b, u)]
    wedge = lambda f, g: sp.Matrix(3, 3, lambda i, j: d(f)[i] * d(g)[j] - d(f)[j] * d(g)[i])
    pair = lambda Fm, hm: (wedge(-(TR - u), m) + wedge(-((b - hm * u) - TL), Fm)).applyfunc(sp.simplify)
    M0 = sp.symbols('M0', positive=True)
    for Fm, hm in ((2 * M0 - m, 1), (M0**2 / m, m**2 / M0**2)):                 # place by place: u drops out
        ok &= pair(Fm, hm)[2, 0] == 0 and sp.simplify(pair(Fm, hm)[1, 0] + sp.diff(Fm, m)) == 0
    left = pair(m, 1)[2, 0]                                                     # equal masses: 2 du^dm is left over
    ok &= left == (2 if not mut else 0) and pair(m, 1)[1, 0] == -1
    # and QB's joint phase is just such a load: chi = -2 mu_p tau in units c gives 2 M_p t
    mu, t, cc = sp.symbols('mu t c', positive=True)
    ok &= sp.simplify(cc * 2 * mu * (3 * t) - 2 * (3 * cc * mu) * t) == 0
    return bool(ok), "equal masses leave 2 dM^dt at the crossing place; the pivot rule leaves none"


HB, CL, GN, L2 = 1.054571817e-34, 2.99792458e8, 6.6743e-11, math.log(2)


def t9(mut=False):
    N, rows, ok = 2.5e28, [], True
    rl = (2 * N * L2 / math.pi**2) ** (1 / 3)                                   # 2 pi^2 r^3/(4 l5^3) = N ln 2
    ok &= abs(rl / 1.52e9 - 1) < 2e-3
    for ell in (0.667e-9, 10.607e-6):
        l5 = (HB * GN / CL**3 * ell) ** (1 / 3); rh = rl * l5; clock = rh / CL
        E = 3 * math.pi * rh**2 * CL**4 / (8 * GN * ell)
        perbit = HB * CL * L2 / (2 * math.pi * rh)                             # k_B T ln 2
        dE = HB / (2 * clock)
        rows.append((ell, l5, rh, clock, E, dE, dE / E, dE / perbit))
        ok &= abs(E * L2 / 1.5 / (N * L2) / perbit - 1) < 1e-9                  # E = (3/2) T S
    one = math.pi / L2 if not mut else 1.0
    ok &= all(abs(r[7] - one) < 1e-9 for r in rows)
    ok &= abs(rows[0][4] / 1.5e19 - 1) < 0.05 and abs(rows[1][4] / 6.1e17 - 1) < 0.02
    own = math.sqrt(3 * N / L2)                                                # T sqrt|C|, |C| = 3 S
    ent = lambda s: math.log2(s * math.sqrt(2 * math.pi * math.e))
    d = dict(one=one, own=own, tie_own=one / own, tie_own_l5=one / own * rl, l5bits=one * rl, h1=ent(one), hown=ent(own),
             hl5=ent(one * rl), all=math.log2(N), period=4 * math.pi**2 / L2)
    return bool(ok), rows, d


def t10(mut=False):
    h = lambda P: 0 if P in (0, 1) else -(P * math.log2(P) + (1 - P) * math.log2(1 - P))
    P = lambda x: math.erfc(x) / 2
    tm = lambda x: 1.4565 * math.sqrt(x / (0.676 / math.sqrt(2)))               # l5/c, the record's formula (H5)
    ok = abs(h(P(0)) - (1 if not mut else 0.9)) < 1e-12
    xs = {}
    for lev in (0.5, 0.01):
        lo, hi = 0.0, 6.0
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if h(P(m)) > lev else (lo, m)
        xs[lev] = (lo, tm(lo))
    ok &= abs(P(0.676 / math.sqrt(2)) - 0.25) < 1e-3
    return bool(ok), "one bit at the middle, whatever N; half a bit at %.2f l5/c either side, a hundredth at %.2f" % (
        xs[0.5][1], xs[0.01][1])


def t11(mut=False):
    # a charge threading the line: sqrt(-g) F_tz F^tz = (Y^2/N) A_z'^2, no xi and no sign of k in it
    N, xi, Y, Ad, Qc, k, L = sp.symbols('N xi Y Adot Q k Lambda', positive=True)
    lag = N * Y * (xi / N**2) * (Y / xi) * Ad**2
    ok = sp.simplify(lag - Y**2 * Ad**2 / N) == 0
    pA = sp.diff(lag, Ad)
    ham = sp.simplify((Qc * Ad - lag).subs(Ad, sp.solve(sp.Eq(pA, Qc), Ad)[0]))
    ok &= sp.simplify(ham - N * Qc**2 / (4 * Y**2)) == 0 and not ham.has(xi)    # Q and k both stay kept
    # joint e^{i chi(k, Q)}: (Q, a) -> (Q, a + dchi/dQ), (xi0, k) -> (dchi/dk - xi0, -k).  It keeps the pairs and Q
    x0, a_, q_, kk = sp.symbols('xi0 a q k', real=True); chi = sp.Function('chi')(kk, q_)
    v = [x0, kk, a_, q_]
    w = [sp.diff(chi, kk) - x0, -kk, a_ + sp.diff(chi, q_), q_]
    if mut:
        w = [x0, -kk, a_, q_]
    Jm = sp.Matrix(w).jacobian(v)
    # d xi0^dk and da^dq with chi's signs: Omega = dxi0^dk - da^dq or + ; try both, one must be kept
    good = False
    for s in (1, -1):
        Om = sp.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, s], [0, 0, -s, 0]])
        good |= sp.simplify(Jm.T * Om * Jm - Om) == sp.zeros(4)
    ok &= good
    return bool(ok), "a threading charge is kept by the inside alone, its partner moved by dchi/dQ"


CHECKS = [("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5), ("T6", t6), ("T7", t7), ("T8", t8), ("T9", t9),
          ("T10", t10), ("T11", t11)]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    mut = arg == "--mutants"
    bad = 0
    for name, f in CHECKS:
        try:
            r = f(mut)
        except Exception as e:                                                 # a mutant may break the sum itself
            r = (False, "stopped: %s" % type(e).__name__)
        ok = r[0]
        bad += (ok if mut else not ok)
        if arg == "--selftest" or mut:
            print("%-4s %s" % (name, ("caught" if not ok else "NOT CAUGHT") if mut else ("ok" if ok else "FAIL")))
        elif name == "T9":
            print("T9", ok)
            for w in r[1]:
                print("   ell %.3g m: l5 %.3g m, r_h %.3g m, clock %.3g s, E %.3g J;" % w[:5],
                      "one clock: %.3g J, %.2g of E, %.2f bits" % w[5:])
            print("  ", {a: float("%.4g" % b) for a, b in r[2].items()})
        else:
            print(name, ok, r[1])
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "pass"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
