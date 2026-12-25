#!/usr/bin/env python3
"""unlike_join.py -- item 729: how two unlike gravities join in the corridor.  Two routes are tested.

(A) WALL: one bulk, a round wall of push s between two Schwarzschild-anti-de Sitter holes (ell_1, mu_1 | ell_2, mu_2),
    with one G5.
(B) MAP : our side ends at the quantum bounce, position n's begins there; the join is a one-to-one map of states.

Units: k = 8 pi G5; kap = k s/3; f_i = 1 + r^2/ell_i^2 - mu_i/r^2; m_i = 3 pi mu_i/(8 G5); a = 1/ell_1^2 - 1/ell_2^2.
Israel's junction for the round wall R(tau): b1 - b2 = kap R, b_i = +-sqrt(f_i + Rdot^2), side 1 behind the normal.

exact    : W1 the wall's motion, Rdot^2 = -1 - R^2/L^2 + C/R^2 + D/R^6, 1/L^2 = (kmax^2-kap^2)(kap^2-kmin^2)/(4 kap^2).
           W2 no round wall stands still, for any push from the least (kmin) to the greatest (kmax).
           W3 at its greatest size R, with mu_1 - mu_2 = (a + th kap^2) R^4: b1 = kap R (1-th)/2, b2 = -kap R (1+th)/2.
              So the wall lies between two throats (behind both horizons) exactly when -1 < th < 1.
           E1 the far part of the timeless shape: each side's swept time is 2 ell_i artanh(q_i ell_i); q_1 >= sqrt(a).
           P1 where the wall meets the planes: cos(phi) = s_least/s.
           B1 the join's boundary form, with rates and an offset.
           L1 a thin wall turns back |r|^2 = g^2/(4 k^2 + g^2) of a wave, g = 2 kap.
computed : W4 the two horizons and their bit counts; W5 equal masses; W6 lifetime and the speed at QB's least sphere
           (it reproduces push_steps S7: 0.98 and 0.008); E2 the whole swept time against the formula; E3 the size of
           the gap for a body's hole, and a scan for larger holes; B2 the join as a unitary on both worlds' states;
           B3 how well the two holes' levels mimic; L2 README quanta turned back.
READ     : N = 2.5e28 bits (BITS-702), r_h = 1.52e9 l5, r_b = 6.65e4 l5, E = 1.5e19 to 6e17 J (the record), d(n): twice
           our ell with our G5 (POSITIONS-691), l5^3 = hbar G5/c^3 with G5 = G ell.
assumed  : thin walls; a README quantum's wave number is its energy over hbar c (estimate); the least throat's area over
           4 G5 counts the shared bits (the usual rule, not derived here); in E the far edge is anti-de Sitter's own.

python3 unlike_join.py [--selftest | --mutants]
"""
import math
import sys

import mpmath as mp
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import quad

MUT = {}
warnings.simplefilter("ignore")                              # quad's notes on the sharp start of the wall
HBARG_C3, RH, RB, NBITS = 2.6121e-70, 1.52e9, 6.65e4, 2.5e28
ELLS = (0.667e-9, 10.607e-6)
ENERGY = (1.5e19, 6.0e17)
HBARC = 3.1615e-26                                           # J m

R, K, A1, A2, M1, M2, TH = sp.symbols("R kappa a1 a2 mu1 mu2 theta", positive=True)   # a_i = 1/ell_i


def f(i):
    return 1 + R ** 2 * (A1 if i == 1 else A2) ** 2 - (M1 if i == 1 else M2) / R ** 2


def betas():
    """b1, b2 from b1 - b2 = kap R and b1^2 - b2^2 = f1 - f2."""
    d = sp.simplify(f(1) - f(2))
    sgn = -1 if MUT.get("junction") else 1
    return sp.simplify((d + sgn * K ** 2 * R ** 2) / (2 * K * R)), sp.simplify((d - sgn * K ** 2 * R ** 2) / (2 * K * R))


def w1():
    b1, b2 = betas()
    rd2 = sp.expand(b1 ** 2 - f(1))
    a = A1 ** 2 - A2 ** 2
    invl2 = (((A1 + A2) ** 2 - K ** 2) * (K ** 2 - (A1 - A2) ** 2)) / (4 * K ** 2)
    c = M1 - (a + K ** 2) * (M1 - M2) / (2 * K ** 2)
    d = (M1 - M2) ** 2 / (4 * K ** 2)
    want = -1 - R ** 2 * invl2 + c / R ** 2 + d / R ** 6
    same = sp.simplify(rd2 - want) == 0 and sp.simplify(b1 - b2 - K * R) == 0
    both = sp.simplify(b2 ** 2 - f(2) - rd2) == 0
    flat = sp.simplify(invl2.subs(K, A1 - A2)) == 0          # the least wall: no R^2 term
    return same and both and flat, "Rdot^2 = -1 - R^2/L^2 + C/R^2 + D/R^6; 1/L^2 = 0 for the least wall"


def w2():
    """V = 0 and V' = 0 together: R V'/2 + ... gives -2 D/R^6 = 1 + 2 R^2/L^2, and D >= 0, 1/L^2 >= 0."""
    il, c, d = sp.symbols("iL C D", real=True)
    v = -1 - R ** 2 * il + c / R ** 2 + d / R ** 6
    csol = sp.solve(sp.diff(v, R), c)[0]
    left = sp.simplify(v.subs(c, csol) * R ** 6)             # = -(R^6 + 2 iL R^8 + 2 D)
    ok = sp.simplify(left + R ** 6 + 2 * il * R ** 8 + 2 * d) == 0
    return ok, "at rest for good would need -2 D/R^6 = 1 + 2 R^2/L^2: never, since D >= 0 and 1/L^2 >= 0"


def w3():
    b1, b2 = betas()
    a = A1 ** 2 - A2 ** 2
    m1 = R ** 2 + R ** 4 * (A1 ** 2 - K ** 2 * (1 - TH) ** 2 / 4)
    m2 = R ** 2 + R ** 4 * (A2 ** 2 - K ** 2 * (1 + TH) ** 2 / 4)
    sub = {M1: m1, M2: m2}
    ok = sp.simplify(m1 - m2 - (a + TH * K ** 2) * R ** 4) == 0
    ok = ok and sp.simplify(b1.subs(sub) - K * R * (1 - TH) / 2) == 0
    ok = ok and sp.simplify(b2.subs(sub) + K * R * (1 + TH) / 2) == 0
    ok = ok and sp.simplify((b1 ** 2 - f(1)).subs(sub)) == 0
    return ok, "at the greatest size b1 = kap R (1 - th)/2, b2 = -kap R (1 + th)/2: between two throats iff |th| < 1"


def lengths(ell):
    l5 = (HBARG_C3 * ell) ** (1 / 3)
    return l5, ell / l5


def horizon(mu, a2):
    """r with r^2 + a2 r^4 = mu"""
    return mp.sqrt((mp.sqrt(1 + 4 * a2 * mu) - 1) / (2 * a2))


def faces(l1, l2, kap, th, rstar):
    a1, a2 = mp.mpf(1) / l1, mp.mpf(1) / l2
    m1 = rstar ** 2 + rstar ** 4 * (a1 ** 2 - kap ** 2 * (1 - th) ** 2 / 4)
    m2 = rstar ** 2 + rstar ** 4 * (a2 ** 2 - kap ** 2 * (1 + th) ** 2 / 4)
    return horizon(m1, a1 ** 2), horizon(m2, a2 ** 2), m1, m2


def w4():
    out = []
    with mp.workdps(60):
        for ell in ELLS:
            _, l = lengths(ell)
            l1, l2 = mp.mpf(l), 2 * mp.mpf(l)
            kap = 1 / l1 - 1 / l2                            # the least wall
            a = 1 / l1 ** 2 - 1 / l2 ** 2
            row = []
            for th in (mp.mpf(1), mp.mpf(-1), mp.mpf(0)):
                r1, r2, m1, m2 = faces(l1, l2, kap, th, mp.mpf(RH))
                bits = NBITS * (r1 ** 3 - r2 ** 3) / r1 ** 3
                lead = NBITS * 1.5 * th * kap ** 2 * RH ** 2
                row.append((float(bits), float(lead), float((m1 - m2) / m1)))
            th0 = mp.findroot(lambda t: (lambda q: q[0] - q[1])(faces(l1, l2, kap, t, mp.mpf(RH))), 0)
            r1, r2, m1, m2 = faces(l1, l2, kap, th0, mp.mpf(RH))
            exact = abs((m1 - m2) / (a * r1 ** 4) - 1)
            out.append((row, float(th0), float((m1 - m2) / m1), float(exact), float(a * RH ** 2)))
    ok = True
    for row, th0, dm, exact, ar2 in out:
        ok = ok and all(abs(b - s) <= 1e-6 * abs(s) + 1 for b, s, _ in row) and abs(th0) < 1e-12 and exact < 1e-20
        ok = ok and abs(dm / ar2 - 1) < 1e-12
    ok = ok and 1.4e12 < out[0][0][0][0] < 1.7e12 and 3e6 < out[1][0][0][0] < 5e6
    return ok, ("least wall to d(n): faces differ by up to %.2e bits (smallest ell), %.2e (largest); equal at th = 0, "
                "where (m1 - m2)/m = a r_h^2 = %.2e, %.2e"
                % (out[0][0][0][0], out[1][0][0][0], out[0][2], out[1][2])), out


def w5():
    a = A1 ** 2 - A2 ** 2
    th_eq = sp.simplify(sp.solve((a + TH * K ** 2), TH)[0].subs({A2: A1 / 2, K: A1 / 2}))      # equal masses, least wall
    if MUT.get("theta"):
        th_eq = -th_eq / 9
    peek = []
    for ell in ELLS:
        _, l = lengths(ell)
        kap = 0.5 / l
        peek.append(RH * kap ** 2 * RH ** 2 * (1 + float(th_eq)) ** 2 / 8)       # R* - r_2, in l5
    ok = th_eq == -3 and peek[0] < 1e-6
    return ok, ("equal masses: th = -a/kap^2 = %s for the least wall to d(n): not between two throats; hidden only if "
                "kap^2 > |a|.  It stands %.1e l5 clear of position n's horizon" % (th_eq, peek[0]))


def w6():
    """Lifetime 0 -> R* -> 0 in the wall's own time, and gamma v along the line at the least sphere, for th = -1, 0, 1.
    th = 0 is 728's own figure (push_steps S7), which left the wall's own weight out."""
    life = 2 * quad(lambda x: 2 * x / math.sqrt(max(1 / (1 - x * x) ** 2 - 1, 1e-300)), 0, 1)[0]   # R = 1 - x^2, mu = 1
    out = []
    for ell in ELLS:
        _, l = lengths(ell)
        a1, a2 = 1 / l, 0.5 / l
        kap, a = a1 - a2, a1 ** 2 - a2 ** 2
        row = []
        for th in (-1, 0, 1):
            dmu = (a + th * kap ** 2) * RH ** 4
            b1 = (a + kap ** 2) * RB / (2 * kap) - dmu / (2 * kap * RB ** 3)
            gv = abs(b1) / math.sqrt((RH / RB) ** 2 - 1)
            row.append(gv / math.sqrt(1 + gv * gv))
        out.append(row)
    ok = abs(life - 2) < 1e-6 and 0.97 < out[0][1] < 0.99 and 0.007 < out[1][1] < 0.009
    return ok, ("the wall lives 2 r_h/c from end to end; at the least sphere %.3f, %.3f, %.3f of light's speed "
                "(smallest ell; th = -1, 0, 1) and %.4f, %.4f, %.4f (largest)" % (*out[0], *out[1]))


def swept(l1, l2, kap, th, rstar=1.0):
    """The timeless shape: each side's swept time 2 int b_i/(f_i sqrt(f_i - b_i^2)) dR, and the circle's length P_i."""
    a1, a2 = 1 / l1, 1 / l2
    a = a1 ** 2 - a2 ** 2
    m = [rstar ** 2 + rstar ** 4 * (a1 ** 2 - kap ** 2 * (1 - th) ** 2 / 4),
         rstar ** 2 + rstar ** 4 * (a2 ** 2 - kap ** 2 * (1 + th) ** 2 / 4)]
    dmu = m[0] - m[1]
    if min(m) <= 0:
        return None
    q = [(a + kap ** 2) / (2 * kap), (a - kap ** 2) / (2 * kap)]
    res = []
    for i, ai in enumerate((a1, a2)):
        def fi(r, ai=ai, i=i):
            return 1 + r * r * ai * ai - m[i] / (r * r)

        def bi(r, i=i):
            return q[i] * r - dmu / (2 * kap * r ** 3)

        def integrand(x, fi=fi, bi=bi):
            r = rstar + x * x
            w = fi(r) - bi(r) ** 2
            if w <= 0:
                return 0.0
            return 2 * x * bi(r) / (fi(r) * math.sqrt(w))
        b0 = abs(bi(rstar)) + 1e-12
        cuts = sorted({0.0, b0, 3 * b0, 10 * b0, 0.1, 1.0, 10.0, 100.0, 1e3})
        tot = 0.0
        for lo, hi in zip(cuts[:-1], cuts[1:]):
            tot += quad(integrand, lo, hi, limit=400, epsabs=0, epsrel=1e-9)[0]
        tot += quad(integrand, cuts[-1], np.inf, limit=400)[0]
        rh = float(horizon(mp.mpf(m[i]), mp.mpf(ai) ** 2))
        period = 4 * math.pi / (2 * rh * ai * ai + 2 * m[i] / rh ** 3)
        res.append((2 * tot, period, q[i]))
    return res


def e1():
    k, a = sp.symbols("k a", positive=True)
    q1 = (a + k ** 2) / (2 * k)
    least = sp.simplify(q1.subs(k, sp.solve(sp.diff(q1, k), k)[0]) - sp.sqrt(a)) == 0
    worst = 0.0
    for q, l in ((0.3, 1.7), (0.05, 3.0), (0.9, 1.1)):
        inv = 1 / l ** 2 - q * q                             # 1/L^2
        far = quad(lambda r: 2 * q * r / ((1 + r * r / l ** 2) * math.sqrt(1 + r * r * inv)), 0, np.inf)[0]
        worst = max(worst, abs(far / (2 * l * math.atanh(q * l)) - 1))
    text = "far part of the swept time = 2 ell_i artanh(q_i ell_i), to %.0e; q_1 >= sqrt(a)" % worst
    return least and worst < 1e-7, text


def e2():
    """The whole swept time against  +-P/2 + 2 ell artanh(q ell), for a hole a thousandth of ell wide."""
    l1, l2 = 1e3, 2e3
    a = 1 / l1 ** 2 - 1 / l2 ** 2
    worst = 0.0
    for kap, th in ((1.3 * math.sqrt(a), 0.0), (0.9 * (1 / l1 + 1 / l2), 0.5), (1.05 * (1 / l1 - 1 / l2), -0.5)):
        (t1, p1, q1), (t2, p2, q2) = swept(l1, l2, kap, th)
        w1_ = p1 / 2 + 2 * l1 * math.atanh(q1 * l1)
        w2_ = -p2 / 2 + 2 * l2 * math.atanh(q2 * l2)
        worst = max(worst, abs(t1 / w1_ - 1), abs(t2 / w2_ - 1))
    return worst < 0.02, "swept time = +-half the circle + the far part, to %.1e, at r_h = ell/1000" % worst


def e3():
    """A body's hole: by how much the circle is overrun; how alike the ells must be; then a scan for larger holes."""
    out = []
    for ell in ELLS:
        _, l = lengths(ell)
        ratio = 0.5 if not MUT.get("alike") else 1.0         # ell_1/ell_2
        over = 2 * l * math.atanh(math.sqrt(1 - ratio ** 2)) / (math.pi * RH) if ratio < 1 else 0.0
        alike = (math.pi * RH / l) ** 2 / 2                  # largest (ell_2 - ell_1)/ell for which it closes
        where = math.sqrt(math.pi * RH * l / math.sqrt(0.75)) / l            # q R^2 = pi r_h: R over ell
        out.append((over, alike, where))
    found = {}
    for size in (0.03, 1.0, 1.8, 2.1, 10.0):                 # R*/ell_1, ell_2 = 2 ell_1
        l1, l2 = 1 / size, 2 / size
        kmin, kmax = 1 / l1 - 1 / l2, 1 / l1 + 1 / l2
        hits = 0
        for kap in np.linspace(kmin, kmax, 31)[1:-1]:
            for th in np.linspace(-0.99, 0.99, 34):
                got = swept(l1, l2, float(kap), float(th))
                if got is None:                              # one side has no hole (mu <= 0)
                    continue
                (t1, p1, _), (t2, p2, _) = got
                if 0 < p1 - t1 < p1 and 0 < p2 + t2 < p2:
                    hits += 1
        found[size] = hits
    _, l = lengths(ELLS[0])
    edge = math.pi * RH / (8 * math.sqrt(0.75) * l)          # one throat: |d kap|/kap allowed about kap = sqrt(a)
    ok = out[0][0] > 1e7 and out[1][0] > 1e9 and out[0][1] < 1e-14 and found[0.03] == 0
    ok = ok and edge < 1e-8 and out[0][2] < 1e-3
    ok = ok and found[1.8] == 0 and found[2.1] > 0 and found[10.0] > 0
    text = ("a body's hole: our side's swept time overruns its circle %.1e to %.1e times; it closes only if the "
            "ells agree to %.0e to %.0e; the overrun starts at %.0e to %.0e of ell.  Scan, two throats, "
            "ell_2 = 2 ell_1, by R*/ell_1: %s"
            % (out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], found))
    return ok, text, (out, found)


def p1():
    s, sm, phi, k, a, b = sp.symbols("s s_min phi k a b", positive=True)
    plane1, plane2 = 6 * a / k, 6 * b / k                    # pushes 6/(k ell)
    least, most = 3 * (a - b) / k, 3 * (a + b) / k
    cosphi = sp.solve(sp.Eq(plane1, plane2 + 2 * s * sp.cos(phi)), sp.cos(phi))[0]
    ok = sp.simplify(cosphi - least / s) == 0
    ok = ok and sp.simplify(cosphi.subs(s, least)) == 1
    ok = ok and sp.simplify(cosphi.subs(s, most).subs(b, a / 2)) == sp.Rational(1, 3)
    ok = ok and sp.solve(sp.Eq(cosphi, 0), a) == [b]         # the round wall crosses at 90 degrees: only like planes
    return ok, "wall meets planes: cos(phi) = s_least/s; least wall phi = 0 (folded shut); greatest, d(n): 70.5 deg"


def b1():
    """Two half-lines s > 0.  Side 1 falls at rate c1 (h = i c1 d/ds), side 2 rises at rate c2 with an offset e
    (h = -i c2 d/ds + e).  <phi, h psi> - <h phi, psi> = i [c2 phi2* psi2 - c1 phi1* psi1] at s = 0."""
    s, c1, c2, e = sp.symbols("s c1 c2 e", positive=True)
    p1_, p2_, g1, g2 = (sp.exp(-s) * (2 + sp.I * s), sp.exp(-2 * s) * (1 - 3 * sp.I + s),
                        sp.exp(-s) * (1 + s + sp.I), sp.exp(-3 * s) * (sp.I + 2 * s))

    def h(u, side):
        return sp.I * c1 * sp.diff(u, s) if side == 1 else -sp.I * c2 * sp.diff(u, s) + e * u

    def ip(u, v):
        return sp.integrate(sp.conjugate(u) * v, (s, 0, sp.oo))
    form = sp.simplify(ip(g1, h(p1_, 1)) - ip(h(g1, 1), p1_) + ip(g2, h(p2_, 2)) - ip(h(g2, 2), p2_))
    edge = sp.I * (c2 * sp.conjugate(g2.subs(s, 0)) * p2_.subs(s, 0) - c1 * sp.conjugate(g1.subs(s, 0)) * p1_.subs(s, 0))
    ok = sp.simplify(form - edge) == 0 and sp.diff(form, e) == 0
    return ok, "the join's edge form is c2 phi2* psi2 - c1 phi1* psi1: rates enter as sqrt(c1/c2), an offset not at all"


def b2():
    """Both worlds' falling states in, both worlds' rising states out: any unitary S keeps the amount.  QB is S with
    no crossing.  All of ours across needs as many states there as here; all across both ways needs the same number."""
    rng = np.random.default_rng(729)

    def uni(n):
        return np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]

    def across(n1, n2):
        """Is there a unitary S on n1 + n2 whose first n1 columns (our falling states) land wholly in world 2?"""
        cols = np.zeros((n1 + n2, n1), complex)
        cols[n1:, :] = uni(max(n1, n2))[:n2, :n1]
        full = np.linalg.qr(np.hstack([cols, rng.normal(size=(n1 + n2, n2))]))[0]
        whole = np.allclose(full[:n1, :n1], 0, atol=1e-9) and np.allclose(np.linalg.norm(full[n1:, :n1], axis=0), 1)
        return bool(np.allclose(full.conj().T @ full, np.eye(n1 + n2)) and (whole or MUT.get("unequal")))
    s_any = uni(5)
    x = rng.normal(size=5) + 1j * rng.normal(size=5)
    keeps = abs(np.linalg.norm(s_any @ x) - np.linalg.norm(x)) < 1e-12
    ok = keeps and across(3, 3) and across(2, 3) and not across(3, 2)
    return ok, "any unitary on (3 + 2) keeps the amount; all of ours across: 3 to 3 yes, 2 to 3 yes, 3 to 2 no"


def b3():
    """Two holes with the same N and G5 in bulks ell and 2 ell: clock ratio and the mismatch of levels over a spread."""
    out = []
    with mp.workdps(50):
        for ell in ELLS:
            _, l = lengths(ell)
            r = mp.mpf(RH)
            x1, x2 = (r / l) ** 2, (r / (2 * l)) ** 2
            temp = (1 + 2 * x1) / (1 + 2 * x2)               # T1/T2 at equal r
            cap = ((1 + 2 * x1) / (1 - 2 * x1)) / ((1 + 2 * x2) / (1 - 2 * x2))     # C1/C2
            out.append((float(temp - 1), float(abs(1 - cap) / 2)))
    ok = 1e-16 < out[0][0] < 1e-15 and out[0][1] < 1e-15
    return ok, ("same N: the clocks' ratio is 1 + %.1e (smallest ell), 1 + %.1e (largest); over the hole's own spread "
                "the levels disagree by %.0e of a nat" % (out[0][0], out[1][0], out[0][1])), out


def l1():
    k, g = sp.symbols("k g", positive=True)
    r, t = sp.symbols("r t")
    sol = sp.solve([sp.Eq(1 + r, t), sp.Eq(sp.I * k * t - sp.I * k * (1 - r), g * t)], [r, t])
    refl = sp.simplify(sp.Abs(sol[r]) ** 2 - g ** 2 / (4 * k ** 2 + g ** 2)) == 0
    return refl, "a thin wall, chi'' + k^2 chi = g delta chi, g = half the bend's jump = 2 kap: |r|^2 = g^2/(4k^2 + g^2)"


def l2():
    out = []
    for ell, en in zip(ELLS, ENERGY):
        l5, _ = lengths(ell)
        kap = 0.5 / ell                                      # least wall to d(n), per metre
        k = en / NBITS / HBARC
        frac = (2 * kap) ** 2 / (4 * k * k + (2 * kap) ** 2)
        deep = frac * (RH / RB) ** 2                         # stretched along the line near the least sphere
        out.append((frac, NBITS * frac, NBITS * min(deep, 1.0), k * RH * l5))
    ok = out[0][1] > 1e12 and out[1][1] > 1e6
    return ok, ("README quanta turned back by the least wall: %.1e (smallest ell), %.1e (largest), at least; up to %.0e "
                "if met near the least sphere" % (out[0][1], out[1][1], out[0][2])), out


CHECKS = [("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4), ("W5", w5), ("W6", w6), ("E1", e1), ("E2", e2), ("E3", e3),
          ("P1", p1), ("B1", b1), ("B2", b2), ("B3", b3), ("L1", l1), ("L2", l2)]


def selftest(show=True):
    good = True
    for name, fn in CHECKS:
        try:
            res = fn()
            ok, text = res[0], res[1]
        except Exception as err:                             # a mutant may break the algebra outright
            ok, text = False, "error: %r" % (err,)
        good = good and bool(ok)
        if show:
            print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    if show:
        print("selftest: %s" % ("%d of %d" % (len(CHECKS), len(CHECKS)) if good else "FAILED"))
    return bool(good)


def mutants():
    caught = 0
    names = ("junction", "theta", "alike", "unequal")
    for name in names:
        MUT.clear()
        MUT[name] = True
        bad = not selftest(show=False)
        caught += bad
        print("mutant %-9s %s" % (name, "caught" if bad else "NOT CAUGHT"))
    MUT.clear()
    print("mutants: %d of %d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
