#!/usr/bin/env python3
"""centre_768.py -- item 768: does the exact centre between two opposite poles make the skin's tension nought?

Units: length in a or r_h, weights in E, five dimensions, round, thin, f_i = 1 - M_i/r^2 + c/r^4, Q = c/a^4,
q_i = sqrt(f_i(a)). The skin's law, all terms:  G(a, v^2) = sum sqrt(f_i + v^2) - L(1+v^2)/a - s c/a^5 + t a = 0.
  L: the skin's own bend term.  s: the lines' term, energy density -s u, u = 3c/(kappa a^6) the lines' own.
  t = kappa T0/3: the skin's own tension.  kappa = 8 pi l5^3 (hbar = c = 1), so T0 = 1/l5^4 is t = 8.4/l5.
COMPUTED here: everything marked C1 to C16. READ (record): r_h, ell, the floor of the breath, the lines' count.
ASSUMED: Einstein's law in the bulk, a thin round skin, slow passage, round swings only.
Run: python3 centre_768.py            prints the checks
     python3 centre_768.py --selftest runs them, then one mutant for each; every mutant must fail its check."""
import math
import sys
import numpy as np

RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)          # metres, small and large (READ, record)
AL5 = 1.52e9                                                  # r_h in l5 (READ, record)
HBARC = 1.973269804e-16                                       # GeV m
FLOOR = ((3.7e25, 2.1e-8, 2e-17), (2.2e28, 2.5e-9, 3e-19), (9.3e28, 1.5e-9, 1e-19))  # T, own/E, on the way/E (READ)
LINES = (3.0e17, 1.4e17)                                      # electric steps through the throat (READ, record)
HEAVY = (3e5, 6e4)                                            # GeV, the heavy field at strength one (READ, record)
MUT = None
np.seterr(all="ignore")


def G(a, v2, M, c, L, s, t):
    return sum(math.sqrt(1 - m / a**2 + c / a**4 + v2) for m in M) - L * (1 + v2) / a - s * c / a**5 + t * a


def rest(q1, q2, Q, law):
    """a = 1 at rest: G = 0 and dG/da = 0 fix (t, L) or (t, s). Gv, Gaa: the swing; both above nought = steady."""
    S, S1 = q1 + q2, 1 / q1 + 1 / q2
    if law == "L":
        t = (Q - 1) * S1 / 2
        L, s = S + t, 0 * S
    else:
        t = ((Q - 1) * S1 - 4 * S) / 6
        L, s = 0 * S, (S + t) / Q
    Gv = S1 / 2 - L
    Gaa = sum((7 * Q - 3 + 3 * q * q) / q - (1 - Q - q * q)**2 / q**3 for q in (q1, q2)) - 2 * L - 30 * s * Q
    return t, L, s, Gv, Gaa


def c1():
    """a skin closed round nothing: sqrt(f_out) - 1 = L/a - t a"""
    ok = True
    for a, L in ((1.0, .3), (5.0, 1.0), (.2, 2.0)):
        M = a * a * (1 - (1 + L / a)**2)
        want = -(2 * a * L + (0 if MUT == 1 else L * L))
        ok &= abs(M - want) < 1e-12
    w = lambda a, L, t: a * a * (1 - (1 + L / a - t * a)**2)
    b = 7.0
    ok &= w(b * 1.01, 1., 1 / b**2) > 0 > w(b * .99, 1., 1 / b**2)
    return ok, "a bubble weighs -(2aL + L^2); a tension L/b^2 quiets those larger than b, not the smaller ones"


def skin(cfg):
    """the skin's quantities, from a two-sided still state. E_i: the lines' field along the way (one direction),
    P: the radiation's flow along the way, th_i: an angle on each side, B: a tangential magnetic field"""
    a, M, E, P, th = cfg["a"], cfg["M"], cfg["E"], cfg["P"], cfg["th"]
    q = [math.sqrt(1 - M[i] / a**2 + E[i]**2 * a**2) for i in (0, 1)]          # c = E^2 a^6, both sides
    p = [-E[i]**2 for i in (0, 1)]
    mean = (E[0] + E[1]) / 2
    return {"tension": 1.0, "bend term": 6 / a**2, "lines squared": mean**2, "|lines|": abs(mean),
            "lines, linear": mean, "charge": E[1] - E[0], "push across": p[1] - p[0] + (q[1]**2 - q[0]**2),
            "mean bend": q[1] - q[0], "flow": P, "angle's step": th[1] - th[0], "angle's mean": (th[0] + th[1]) / 2,
            "E.B": mean * cfg["B"], "B.B": cfg["B"]**2}


def turn(cfg, mirror=True, sign=True):
    """mirror: change the sides, the way reversed. sign: every line's sign turned"""
    r = dict(cfg)
    if mirror:                         # the field along the way and the flow turn over; a tangential field doesn't;
        r["M"], r["E"], r["P"] = cfg["M"][::-1], [-x for x in cfg["E"][::-1]], -cfg["P"]
        r["th"] = [-x for x in cfg["th"][::-1]]              # an angle in theta F F is odd under any mirror
    if sign:
        r["E"], r["B"] = [-x for x in r["E"]], -cfg["B"]
    return r


def parity(mirror, sign):
    out = {}
    rng = np.random.default_rng(5)
    for _ in range(6):
        cfg = {"a": rng.uniform(1.5, 2), "M": list(rng.uniform(.1, .8, 2)), "E": list(rng.uniform(-1, 1, 2)),
               "P": rng.normal(), "th": list(rng.normal(size=2)), "B": rng.normal()}
        x, y = skin(cfg), skin(turn(cfg, mirror, sign))
        for k in x:
            e = 1 if abs(x[k] - y[k]) < 1e-12 else -1 if abs(x[k] + y[k]) < 1e-12 else 0
            out[k] = e if out.get(k, e) == e else 0
    return out


def c2():
    p, m, s = parity(True, MUT != 2), parity(True, False), parity(False, True)
    even = {"tension", "bend term", "lines squared", "|lines|", "lines, linear", "angle's step", "B.B"}
    ok = all((p[k] == 1) == (k in even) for k in p) and all(p[k] == -1 for k in p if k not in even)
    ok &= m["lines, linear"] == -1 and s["lines, linear"] == -1 and m["tension"] == s["tension"] == 1
    return ok, "mirror with turned sign: even " + ", ".join(k for k in p if p[k] == 1) + "; odd " + \
        ", ".join(k for k in p if p[k] == -1)


def c3():
    """the closed forms against plain differences, and the lines' skin at t = 0"""
    ok, h = True, 1e-4
    for law in "Ls":
        for q1, q2, Q in ((.7, .4, 1.2), (.3, .9, .8)):
            t, L, s, Gv, Gaa = rest(q1, q2, Q, law)
            M = [1 + Q - x * x for x in (q1, q2)]
            g = lambda a, v: G(a, v, M, Q, L, s, t)
            ok &= abs(g(1, 0)) < 1e-9 and abs(g(1 + h, 0) - g(1 - h, 0)) / 2 / h < 1e-5
            ok &= abs((g(1 + h, 0) - 2 * g(1, 0) + g(1 - h, 0)) / h**2 - Gaa) < 1e-4
            ok &= abs((g(1, h) - g(1, 0)) / h - Gv) < 1e-2
    q1, q2 = .2, .15
    t, L, s, Gv, Gaa = rest(q1, q2, 1 + 4 * q1 * q2, "s")
    want = 4 * (1 + 2 * q1 * q2 - (3 if MUT == 3 else 4) * (q1**2 + q2**2))
    ok &= abs(t) < 1e-12 and abs(Gaa / 2 / Gv - want) < 1e-9
    return ok, "rest and swing for both laws; lines' skin, t = 0: Q = 1 + 4 q1 q2, rate^2 = 4(1 + 2q1q2 - 4q1^2 - 4q2^2)"


def openway(m, c, a):
    """no face outside the throat: f has no nought at r > a"""
    return (2 * c <= m * a * a) | (m < 2 * np.sqrt(c))


def cloud(law, n=1200000, seed=0):
    rng = np.random.default_rng(seed)
    q1, q2 = 10**rng.uniform(-5, .5, n), 10**rng.uniform(-5, .5, n)
    q2 = np.where(rng.random(n) < .4, q1 * rng.uniform(.8, 1.25, n), q2)
    Q = np.abs(1 + rng.choice([-1, 1], n) * 10**rng.uniform(-8, 0, n))
    Q = np.where(rng.random(n) < .6, rng.uniform(0, 4, n), Q)
    t, L, s, Gv, Gaa = rest(q1, q2, Q, law)
    keep = ((L > 0) | (s > 0)) & (Gaa > 0) & (1 + Q - q1**2 >= 0) & (1 + Q - q2**2 >= 0)
    keep &= openway(1 + Q - q1**2, Q, 1) & openway(1 + Q - q2**2, Q, 1)
    if MUT != 4:
        keep &= Gv > 0
    return q1[keep], q2[keep], Q[keep], t[keep], L[keep], s[keep]


def c4():
    """largest |t a| of any open steady coin, whatever L or s; and the cold limits 2 and 2/3"""
    r = {}
    for law in "Ls":
        x = cloud(law)
        r[law] = (x[3].min(), x[3].max())
    cold = []
    for law in "Ls":
        q = 1e-4
        Q = 1 + np.logspace(-9, .5, 200000)
        t, L, s, Gv, Gaa = rest(q, q, Q, law)
        k = (Gv > 0) & (Gaa > 0)
        cold.append(t[k].max())
    ok = 2.25 < r["L"][1] <= 7 / 3 and -2 / math.sqrt(3) <= r["L"][0] < -1.1
    ok &= .6 < r["s"][1] < 2 / 3 + 1e-3 and -1.3 < r["s"][0] < -1.2
    ok &= abs(cold[0] - 2) < .01 and abs(cold[1] - 2 / 3) < .01
    e = 1e-6                                                  # the corners: q = 1/3, Q = 16/9 and q = 3^-1/2, Q = 1/3
    top, low = rest(1 / 3, 1 / 3, 16 / 9, "L"), rest(3**-.5, 3**-.5, 1 / 3, "L")
    ok &= abs(top[0] - 7 / 3) < e and abs(top[3]) < e and abs(low[0] + 2 / 3**.5) < e and abs(low[1]) < e
    return ok, "open and steady: t a from %.2f (-2/sqrt3) to %.2f (7/3), bend skin; %.2f to %.2f (2/3), lines' skin; " \
        "cold: under %.3f and %.3f" % (*r["L"], *r["s"], *cold)


def c5():
    """a whole README, no breath, t = 0: q1^2 - q2^2 = 1/a^2 at the start"""
    x = np.linspace(.3, .8, 2001)[:, None]
    y = np.linspace(0, .5, 2001)[None, :]
    k = 1 + 2 * x * y - 4 * x * x - 4 * y * y > 0
    a = 1 / math.sqrt(np.where(k, x * x - y * y, 0).max())
    want = (16 if MUT == 5 else 15)**.25
    y = np.linspace(1e-6, 1, 200001)                          # bend skin: q1 = sqrt(1+y^2), half way q = sum/2
    S = np.sqrt(1 + y * y) + y
    good = S * S / 2 < 1
    ok = abs(a - want) < 2e-3 and abs(S[good].min() - 1) < 1e-4 and abs(S[good].max() - math.sqrt(2)) < 1e-4
    return ok, "no breath: lines' skin from a = %.3f = 15^(1/4) r_h; bend skin at a = r_h for L from 1 to 1.414" % a


def passage(q1, q2, Q, law, N=16):
    """the README goes over slowly: dM1/q1 = -dM2/q2 at rest, so G = 0 = G_a all along: solve for (a, M1)"""
    t, L, s, Gv, Gaa = rest(q1, q2, Q, law)
    m1, m2, c, a = 1 + Q - q1 * q1, 1 + Q - q2 * q2, Q, np.ones_like(q1)
    ok = ((L > 0) | (s > 0)) & (Gv > 0) & (Gaa > 0) & (m1 >= 0) & (m2 >= 0) & openway(m1, c, a) & openway(m2, c, a)
    m = m1.copy()
    F = lambda w, b: 1 - w / b**2 + c / b**4
    for k in range(1, N + 1):
        n = m2 - k / N
        m = m + np.sqrt(np.maximum(F(m, a), 1e-12) / np.maximum(F(n + 1 / N, a), 1e-12)) / N
        for _ in range(9):
            r = [np.sqrt(np.maximum(F(w, a), 1e-300)) for w in (m, n)]
            d = [2 * w / a**3 - 4 * c / a**5 for w in (m, n)]
            g = r[0] + r[1] - L / a - s * c / a**5 + t * a
            ga = d[0] / 2 / r[0] + d[1] / 2 / r[1] + L / a**2 + 5 * s * c / a**6 + t
            gaa = sum((-6 * w / a**4 + 20 * c / a**6) / 2 / x - y * y / 4 / x**3 for w, x, y in zip((m, n), r, d))
            gaa = gaa - 2 * L / a**3 - 30 * s * c / a**7
            gm, gam = -1 / (2 * r[0] * a * a), 1 / (r[0] * a**3) + d[0] / (4 * r[0]**3 * a * a)
            det = ga * gam - gaa * gm
            a = a + np.nan_to_num(np.clip(-(g * gam - ga * gm) / det, -.05, .05))
            m = m + np.nan_to_num(np.clip(-(ga * ga - gaa * g) / det, -.05, .05))
        ok &= (F(m, a) > 0) & (F(n, a) > 0) & (abs(g) < 1e-7) & (abs(ga) < 1e-6) & (gaa > 0)
        ok &= (.5 / r[0] + .5 / r[1] - L / a > 0) & openway(m, c, a) & openway(n, c, a)
    return ok, t, L, s, a


def c6():
    rng = np.random.default_rng(3)
    n = 50000
    q2 = 10**rng.uniform(-2, .1, n)
    q1 = np.sqrt((1.2 if MUT == 6 else 1.0) + q2 * q2)
    Q = rng.uniform(.5, 1.3, n)
    ok, t, L, s, a = passage(q1, q2, Q, "L")
    k = ok & (abs(L - 1.4) < .03)
    lo, hi, top, bot = t[k].min(), t[k].max(), t[ok].max(), t[ok].min()
    k2, t2 = passage(q1, q2, Q, "s")[:2]
    good = -.12 < lo < -.02 and .3 < hi < .43 and .48 < top < .6 and -.86 < bot < -.75 and t2[k2].max() < -.55
    return good, "whole README, no breath, a = r_h: L = 1.4 stands for t a from %.2f to %.2f (any L: %.2f to %.2f); " \
        "lines' skin only for t a %.2f to %.2f" % (lo, hi, bot, top, t2[k2].min(), t2[k2].max())


def c7():
    """a layer of ordinary fields between two pulling lines: eps(phi) and V(phi) free, D fixed.
    At rest across: phi'^2/2 = V + u/eps - u. Net weight = int(phi'^2/2 + V + u/eps - u) = int phi'^2."""
    ok, vals = True, []
    for kink in (1.0, 2.5):
        z = np.linspace(-12, 12, 48001)
        phi = np.tanh(kink * z)
        dphi = kink / np.cosh(kink * z)**2
        for g in (.5, 3.0):
            u = .7
            eps = 1 + g * (1 - phi**2)
            V = dphi**2 / 2 + u - u / eps                     # the V that lets this layer rest
            h = z[1] - z[0]
            own, lines = (dphi**2 / 2 + V).sum() * h, (u / eps - u).sum() * h
            if MUT == 7:
                V = u - u / eps - dphi**2 / 2
                own = (dphi**2 / 2 + V).sum() * h
            net = own + lines
            ok &= abs(net - (dphi**2).sum() * h) < 1e-9 and net > 0 and own > -lines
            vals.append(own / -lines)
    # Einstein along the way at the narrowest place: -3 a''/a = kappa (rho + p) = kappa phi'^2 >= 0: no throat
    return ok, "ordinary layers: own weight is %.2f to %.2f times what the lines give back; it never comes under 1" % (
        min(vals), max(vals))


def c8():
    """the bound M >= 2 sqrt(c) of the five-dimensional law with one supersymmetry (READ: hep-th/9310118)"""
    n = []
    for law in "Ls":
        q1, q2, Q, t, L, s = cloud(law, 800000, 2)
        x = [(1 + Q - q * q) - (2 if MUT != 8 else 1.5) * np.sqrt(Q) for q in (q1, q2)]
        n.append((len(Q), int(((x[0] >= 0) | (x[1] >= 0)).sum())))
    ok = n[0][1] == 0 and n[1][1] == 0
    return ok, "of %d and %d open steady coins %d and %d have even one mouth at or over the extreme weight" % (
        n[0][0], n[1][0], n[0][1], n[1][1])


def c9():
    """gravity turned round on side 2: G -> sqrt(f1+v2) - sqrt(f2+v2) - (skin's even terms)"""
    r = [abs(math.sqrt(1 - m / a**2 + c / a**4 + v) - math.sqrt(1 - m / a**2 + c / a**4 + v))
         for m, c, a, v in ((1.3, .8, 1.2, 0), (1.9, 1, 1, .4), (.5, .1, 2., 1.))]
    L = .3 if MUT != 9 else 0.0
    left = [abs(0 - L * (1 + v) / a) for a, v in ((1.2, 0), (1, .4))]
    return max(r) == 0 and min(left) > .1, "gravity turned: like sides meet at any size and speed (0 = 0), and any L " \
        "or t, being even, spoils it"


def c10():
    """a skin with no scale of its own: xi phi^2 R/2 - lam phi^4 at rest on a round sphere of radius a"""
    xi, lam, k, a = .2, .7, 8 * math.pi * 1e-3, 1.0
    ph = np.linspace(.01, 3, 300001)
    W = xi * ph**2 * 6 / a**2 / 2 - lam * ph**4
    p2 = ph[W.argmax()]**2
    L, t = k * xi * p2, k * lam * p2**2 / 3
    q1, q2 = .1, .2
    Q = 1 + (2 if MUT != 10 else 3) * q1 * q2
    tt, LL, *_ = rest(q1, q2, Q, "L")
    kk = 2 * 1.25e-9 / 2 * AL5**3 / (8 * math.pi)
    ok = abs(t * a / (L / a) - .5) < 1e-3 and abs(tt / LL - .5) < 1e-12 and 1e16 < kk < 1e18
    return ok, "no scale: t = L/(2 a^2) by itself, Q = 1 + 2 q1 q2, but the work falls as (l5/a)^3: short by %.0e" % kk


def c11():
    """the numbers: how small, against what"""
    out, ok = [], True
    for i, nm in ((0, "small"), (1, "large")):
        l5 = RH[i] / AL5
        gev = HBARC / l5                                      # 1/l5 in GeV
        need = 1 / AL5**2                                     # t l5 for L or s = l5
        T0 = need * 3 / (8 * math.pi)                         # in 1/l5^4
        scale = T0**.25 * gev
        wall = 2 * l5 / ELL[i]                                # t l5 of a wall like our plane: 2/ell
        bead = 3 * math.pi / 4 * AL5 / LINES[i] * gev
        edge = (3 / 16 * 1 / AL5)**(1 / 3) * gev
        ours = 16 / 3 * (HEAVY[i] / gev)**3 * AL5
        out.append((nm, gev, scale, wall / need, bead, edge, ours))
        ok &= 1e4 < scale < 1e6
    if MUT == 11:
        out[1] = (*out[1][:3], out[1][3] * 100, *out[1][4:])
    ok &= .02 < out[1][3] < .2 and 20 < out[0][3] < 60 and abs(1 / AL5**2 - 4.33e-19) < 1e-20
    return ok, "t l5 under 4.3e-19 (s or L = l5); " + "; ".join(
        "%s: 1/l5 %.1e GeV, T0^(1/4) under %.0f TeV, a wall like our plane %.2g of the limit, a bead under %.0f GeV, "
        "edge under %.1e GeV, at the heavy field's scale %.0e of its limit" % (
            o[0], o[1], o[2] / 1e3, *o[3:]) for o in out)


def c12():
    """a natural t: how large can its throat be?"""
    top = 7 / 3
    a = top / 1.0                                             # t = 1/l5
    bits = 4.93 * a**3 / math.log(2)
    q1, q2, Q, t, L, s = cloud("L", 800000, 4)
    k = t > 2.1
    Ln = (L[k] * t[k]).min(), (L[k] * t[k]).max()             # L in l5 when t = 1/l5: L/a * a, a = t l5
    bound = (L[t > 0] > t[t > 0]).all() if MUT != 12 else (L[t > 0] > 2 * t[t > 0]).all()
    return bound and 70 < bits < 120 and 4 < Ln[0] < Ln[1] < 9, "t = 1/l5: a up to %.1f l5, a README of %.0f bits, " \
        "L = %.1f to %.1f l5; and always a^2 < L/t for t > 0" % (a, bits, *Ln)


def c13():
    """a natural t at a README's size: rests, if L = t a^2; which sign has its swing?"""
    ok = True
    for T in (1e2, 1e4, 1.52e9):
        for x in (.5, 1.5, 3.0):
            q = x / T
            t, L, s, Gv, Gaa = rest(q, q, 1 + x, "L")
            ok &= abs(t / T - 1) < 1e-6 and abs(L / T - 1) < 1e-3
            right, wrong = Gv > 0 and Gaa > 0, Gv < 0 and Gaa < 0
            ok &= not right and wrong == (x > 1 if MUT != 13 else x < 1)
    return ok, "t = 1/l5 at a = 1.5e9 l5 rests only with L = t a^2 = %.1e l5, and is steady only as a swing of weight " \
        "below nought (Q over 2)" % AL5**2


def c14():
    """one more lines' skin closed round a cold mouth (M = 2, c = 1) at radius b, no tension"""
    s, b = 1e-6, np.linspace(1.0001, 4, 400000)
    qi = 1 - 1 / b**2
    dM = b * b * (1 + 1 / b**4 - (qi + (s if MUT != 14 else -s) / b**5)**2) - 2
    i = dM.argmin()
    ok = abs(dM[i] / s + .3718) < 1e-3 and abs(b[i]**2 - 5 / 3) < 1e-2
    return ok, "each further skin lowers a cold mouth by up to %.3f (s/a) E, at b = %.2f a" % (-dM[i] / s, b[i])


def c15():
    """a magnet's exact middle, and a wall between two opposite magnetic domains"""
    B = lambda z, r=.3, h=1.0: (z + h) / math.hypot(z + h, r) - (z - h) / math.hypot(z - h, r)     # rod or coil, axis
    e = 1e-4
    slope = (B(e)**2 - B(-e)**2) / 2 / e
    off = (B(.5 + e)**2 - B(.5 - e)**2) / 2 / e
    x = np.linspace(-15, 15, 60001)                           # A = K = 1: theta from 0 to pi
    th = 2 * np.arctan(np.exp(x))
    w = np.gradient(th, x)**2 + np.sin(th)**2
    pull = w.sum() * (x[1] - x[0])
    m0 = abs(np.cos(th[30000]))
    peak = x[w.argmax()]
    want = 4 if MUT != 15 else 0
    ok = abs(slope) < 1e-9 and B(0) > 1 and abs(off) > 1e-3 and m0 < 1e-9
    ok &= abs(peak) < 1e-2 and abs(pull - want) < 1e-3
    return ok, "middle of a magnet: slope of B^2 is nought, B isn't; a domain wall's centre: m = 0, its energy is " \
        "greatest there, its pull %.3f sqrt(AK)" % pull


def c16():
    """item 769's shape, -dt^2 + f dchi^2 + dr^2/f + r^2 dOmega, f = 1 - a/r: our plane chi = 0, theirs chi = d"""
    a, ok = 1.3, True
    f = lambda r: 1 - a / r
    d = 2 * math.pi * a * (1 if MUT != 16 else 1.1)
    h = 1e-6
    round_tip = (f(a + h) - f(a)) / h / 2 * 2 * d             # the angle round r = a; 2 pi: smooth, nothing there
    ok &= abs(round_tip - 2 * math.pi) < 1e-4
    r = 2.1
    rkk = -2 / r * (math.sqrt(f(r + h)) - math.sqrt(f(r - h))) / 2 / h * math.sqrt(f(r))   # on our plane: -2 r''/r
    ok &= abs(rkk + a / r**3) < 1e-6
    rho = lambda r: 2 * math.sqrt(a * (r - a))
    pt = lambda chi, r: (rho(r) * math.cos(chi / 2 / a), rho(r) * math.sin(chi / 2 / a))
    x, y = pt(.7, 1.5), pt(d - .7, 1.5)                       # the exchange mirror chi -> d - chi is x -> -x
    ok &= abs(x[0] + y[0]) < 1e-9 and abs(x[1] - y[1]) < 1e-9 and pt(0, 2.)[0] > 0 > pt(d, 2.)[0]
    return ok, "no skin: smooth if d = 2 pi a (%.1e or %.1e m at the README's size); our plane reads R_kk = -a/r^3; " \
        "the exchange is x -> -x" % tuple(2 * math.pi * z for z in RH)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]


def leftovers():
    """what unlike sides, the README and our plane leave, as a share of a natural T0 (estimates, printed only)"""
    print("  leftovers, as a share of a natural T0; the limit is %.1e" % (1 / AL5**2))
    print("    unlike sides, even law: (l5 (q1-q2)/2a)^2: wide %.0e" % ((.75 / 2 / AL5)**2))
    for T, own, way in FLOOR:
        q = own / 4
        d = way / (2 * q)
        print("    write %.1e: q = %.1e, on the way it makes q1-q2 = %.2f q: %.0e; light's own density: %.0e of u" % (
            T, q, d / q, (d / 2 / AL5)**2, 1 / (2 * T * q * q)))
    print("    a law odd under the change of sides leaves l5 (q1-q2)/2a: wide %.0e, cold %.0e" % (
        .75 / 2 / AL5, .37 * 6.2e-10 / 2 / AL5))
    print("    a four-form's step: under %.0e / l5^2" % (3 / (8 * math.pi) / AL5**2 / math.sqrt(2)))


def main():
    global MUT
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        ok, msg = c()
        bad += not ok
        print("C%-2d %s  %s" % (i, "ok  " if ok else "FAIL", msg))
    if "--selftest" not in sys.argv:
        leftovers()
        return bad
    caught = 0
    for i, c in enumerate(CHECKS, 1):
        MUT = i
        try:
            ok = c()[0]
        except (ValueError, IndexError):
            ok = False
        caught += not ok
        if ok:
            print("mutant %d NOT caught" % i)
        MUT = None
    print("%d checks, %d failed; %d mutants, %d caught" % (len(CHECKS), bad, len(CHECKS), caught))
    return bad + (caught != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
