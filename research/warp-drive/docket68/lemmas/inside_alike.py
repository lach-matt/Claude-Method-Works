#!/usr/bin/env python3
"""inside_alike.py -- item 702: our plane's inside worked again for like sides.  At 670 (ell_inside.py) the other side
was a bulk of twice our l.  Since 684 and 694 it is alike in every condition and in the size of every amount, and only
the separate field's leaks are turned: where a wall's leak stands d above the mean on our side, it stands d below it
across our plane.  Gravity passes (671).  Numbers are for the pure law; l in um, heights in hbar c/(16 pi^2 l^4).
Status: C computed, CX computed exactly, R read, E estimate, A assumed.  Selftest about 50 s, two processes.

  A0 (R) M's words 684 and 694.
  A1 (CX) The heavy field's profile and the bend: sin u = tanh(y/t), A' = -tanh(y/t)/l, one wave in the law, and the
     whole of the register's push.  The bend is nought at the middle, where at 670 it was 1/4l.
  A2 (C) Gravity's own waves.  With like sides a wave that passes is either alike on the two sides or opposite, and both
     kinds count.  667 took 665's figure for one side, the alike kind alone.  The opposite kind is minus 5/3 of it in the
     logarithm, and -0.791 against 0.316 in what is left, so gravity's share changes sign.  Control: the opposite kind is
     the same, exactly, as a field of weight -3 that ends on our plane (663 U1).
  A3 (CX; C) The height.  The six leaks are b + A cos(theta + 60k).  For any inside that is alike on the two sides, what
     stays as t/l goes to 0 is a polynomial of the fourth power at most in each leak, the same one on both sides.  Over
     the ring those sums do not move.  So the inside adds nothing: V is 665's closed form, nought at rest (654's demand)
     and above nought elsewhere, since T_6(X) > 1 for every wave while no leak is at the floor.  A plane solved at three
     real thicknesses goes to it.  The leak need not follow the bend: any shape does, if it is alike.
  A4 (C) The numbers for each swing A: mean leak, M^2 of the separate field, height D, l.  Two solutions up to A = 0.34,
     one from there to 1.37, where the lowest leak reaches the floor.  For small swings D goes as A^6 and l as A^1.5.
  A5 (C) The longest l is 10.66 um at the light field's top and 8.97 a quarter turn out; 11.5 and 9.7 if two copies carry
     each leak.  [Corrects 667's 8.80, 7.40 and 10.1, in use again since 684: they count one side of gravity.]
  A6 (E) What was left out.  A further uniform part of 0.5 either way moves the longest l between 9.9 and 11.3 um; of 1
     either way, between 8.9 and 11.9.  658's figure for the heavy field's own waves, the alike kind alone, gives 10.5 or
     12.7, by the sign of its logarithm.
  A7 (CX; C) The second way.  With the first four sums held the six leaks have two free numbers: the light field's turn,
     and p, the slope of the line that cuts T_6.  V falls with p always, and V is concave in the two, so the one floor
     is a corner.  From rest the two leaks at b + A/2 part.  The corner is 4.2 to 2.2 D below nought at swings of 1.0 to
     1.3; from 1.355 on a leak meets the floor before it.  It starts sqrt(2Y - 1) times as fast as the light field's own
     pace, Y the mean of X over the waves.
  A8 (C; A) Its pace, if its reach is the light field's own.  Let go today, a quarter turn out at a reach of one Planck
     unit, the dark energy is nought in about 2 Gyr.  Free from the start, it would be below nought before today for any
     reach under about 5.
  A9 (CX) What holds it.  The turned sign, if it is a law at every moment: a wall's two leaks add up to 2b, the odd sums
     are still by themselves, and 2 sum d^4 - (sum d^2)^2 is a product of four factors, so three numbers have one way
     left, the light field's.  The bulk's mirrors do not give this law: the second way is the same on both sides of our
     plane, and a mirror allows that.  Nor does the motion keep it: off rest the leaks are pushed the second way, 8.5
     times harder than round the ring at a swing of 1.2.
  A10 (CX; C) What else would.  k, times the sum over the walls of (ours + theirs - 2b)^2.  Every symmetry of 667 allows
     it, with either sign of k.  It is nought all along the light field's turn.  It holds if k is over 0.5 to 0.9 for
     swings of 1.0 to 1.36, an ordinary number in this unit.
  A11 (CX; C) The lopsided part.  Mirror the depth, turn the heavy field about, turn the light field by half: the law is
     the same.  So V(theta + 60) = V(theta) exactly, and a lopsided part is nought.  Without that 3 parts in 1e17 would
     match D at a swing of 1.2.
  A12 (C) Inside our plane.  670's witness-dependence of the size 1/l^4, mu (3 - mu) m^4/8, is nought, since m is.  Two
     larger ones stay in either case, -h/8 a copy (t^-3 l^-1) and -(h^2 + h - mu)/8 (t^-2 l^-2), which 670 does not
     list.  They do not feel the light field.
  A13 (C) The tide of 671 for like sides: at a swing of 1.2, from rest to top, ours +38.90 and theirs -38.90, 0.01 left.
Assumed: the six copies end on our plane while gravity passes; one mass for all six; spin 0; one wave in each leak; the
five parts of gravity and one light field pass; 654's two demands; the heavy field's own waves are plane energy (652).

python3 inside_alike.py [--selftest | --mutants | --table]
"""
import itertools
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = HERE
sys.path.insert(0, HERE if os.path.exists(os.path.join(HERE, "ell_inside.py")) else RECORD)
import ell_copies as ec  # noqa: E402
import ell_inside as ei  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_positive as pg  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = {684: "position n shouldn't have to share either", 694: "Do you rule that a turned sign makes"}
LONG, THIN = 88.1, 2.38e-15                                  # um (665); t/l at 8.24 um, strength one (659)
PARTS, GRAV = 6, (-1.5, 3.75)                                # gravity's five and the light field; a massless leak
SHOWN = (0.2, 0.5, 0.8, 1.0, 1.1, 1.2, 1.3)
COS6 = (32, 0, -48, 0, 18, 0, -1)                            # T_6


def nodes(cuts, n):
    a, w = np.polynomial.legendre.leggauss(n)
    x = [((q - p) / 2 * a + (q + p) / 2, (q - p) / 2 * w) for p, q in zip(cuts, cuts[1:])]
    return np.concatenate([v[0] for v in x]), np.concatenate([v[1] for v in x])


XL, WL = nodes((0, .02, .1, .3, 1), 40)
XH, WH = nodes((1, 2, 4, 8, 16, 30), 40)
XD, WD = nodes((0, .001, .01, .05, .2, .6, 1.5, 4, 10, 30, 100, 400, 1500), 30)
XA, W3 = np.concatenate([XL, XH, [30.0]]), WD * XD ** 3


def order4(p):
    """A2: the inside's finite part for one copy (h, mu) on a like side; or, for gravity, both kinds of wave"""
    kap = np.concatenate(ei.waves()[::2])
    h, mu = p[:2]
    w, r = ei.half(kap, 1.0, 0.0, 1.0, h, mu, n=5000)
    log = ei.short((1.0,), h, mu)[4]
    whole = ei.finite(ei.logs(w)[4] + r[4], log)
    if len(p) == 2:
        return whole
    both = ei.short((1.0, 1.0), h, mu)[4]
    far = ei.thin((1.0,), h, mu)[0], ei.thin((1.0, 1.0), h, mu)[0]
    two = ei.finite(ei.logs(w)[4] + 2 * r[4], both)
    return whole + far[0], log, two + far[1], both


def push():
    """A1, exact"""
    y, t, k, ell, u = sp.symbols("y t k ell u", positive=True)
    a1, f2 = -sp.tanh(y / t) / ell, 3 * t / (k * ell)
    p1, w = sp.sqrt(f2) / (t * sp.cosh(y / t)), 6 / (k * ell) * sp.sin(u)
    v = sp.diff(w, u) ** 2 / (8 * f2) - k / 6 * w ** 2
    at = {sp.cos(u): 1 / sp.cosh(y / t), sp.sin(u): sp.tanh(y / t)}
    left = [sp.diff(p1, y) + 4 * a1 * p1 - sp.diff(v, u).subs(at) / sp.sqrt(f2), sp.diff(a1, y) + k / 3 * p1 ** 2,
            6 * a1 ** 2 - k * (p1 ** 2 / 2 - v.subs(at))]
    size = 2 * sp.integrate(f2 / t ** 2 / sp.cosh(y / t) ** 2, (y, 0, sp.oo))
    return ([sp.simplify(z.rewrite(sp.exp)) for z in left], sp.simplify(size * k * ell / 6),
            sp.simplify(v - v.subs(u, -u)), a1.subs(y, 0))


def rise(mu):
    nu = math.sqrt(mu + 0.25)
    return XD * kve(abs(nu - 1), XD) / kve(nu, XD) + nu - 0.5


def floor(mu):
    return 0.5 - math.sqrt(mu + 0.25)


def ring(b, a, n=6):
    return [b + a * math.cos(2 * math.pi * k / n) for k in range(n)]


def copies(leaks, mu, poly):
    """the energy of copies with these leaks (flat chart), and its logarithm of l/t"""
    nu, tot, log = math.sqrt(mu + 0.25), 0.0, 0.0
    s = XA * kve(abs(nu - 1), XA) / kve(nu, XA) + nu - 0.5
    r = np.log(np.sqrt(2 * XA / math.pi) * kve(nu, XA))
    for x in leaks:
        c = ei.short((1.0,), x, mu)
        f = np.log((s + x) / XA) + r
        g = f - sum(c[n] / XA ** n for n in range(1, 5))
        m = len(XL)
        tot += (WL * XL ** 3 * f[:m]).sum() + (WH * XH ** 3 * g[m:-1]).sum() + g[-1] * 30.0 ** 4
        tot += sum(q * x ** i * mu ** j for q, (i, j) in zip(poly, ei.MON)) - sum(c[n] / (4 - n) for n in range(1, 4))
        log += c[4]
    return float(tot), float(log)


def height(b, a, mu, v=math.pi):
    """A3: 665's closed form for six"""
    t = np.cosh(6 * np.arccosh(np.maximum((rise(mu) + b) / a, 1.0)))
    return float((W3 * np.log1p((1 - math.cos(v)) / (t - 1))).sum())


def length(d, v=math.pi):
    return LONG * (d / 2 * (1 - math.cos(v)) / 16 / math.pi ** 2) ** 0.25


def demands(b, a, mu, poly, grav, times=1, more=0.0):
    """654's two demands at rest: nothing left over, and the same for every witness"""
    c = copies(ring(b, a), mu, poly)
    return [grav[0] + more + times * c[0], grav[1] + times * c[1]]


def solve(a, poly, grav, bs=np.linspace(-1.5, 6, 151)):
    """A4: every (mean leak, mu) for a swing: the second demand gives mu (a square), the first is searched along b"""
    def mass(b):
        q = [grav[1] - sum(et.run(x + 1.5, m - 3.75) for x in ring(b, a)) for m in (0.0, 1.0, 2.0)]
        c2 = (q[2] - 2 * q[1] + q[0]) / 2
        c1 = q[1] - q[0] - c2
        d = c1 * c1 - 4 * c2 * q[0]
        return [(-c1 + s * math.sqrt(d)) / (2 * c2) for s in (-1, 1)] if d >= 0 else [-1, -1]

    def left(b, i):
        m = mass(b)[i]
        return None if m <= -0.25 + 1e-9 or b - a <= floor(m) + 1e-10 else demands(b, a, m, poly, grav)[0]
    out = []
    for i in (0, 1):
        old = None
        for b in bs:
            v = left(b, i)
            if v is not None and old and old[1] * v < 0:
                r = brentq(left, old[0], b, args=(i,), xtol=1e-12)
                out.append((r, mass(r)[i]))
            old = (b, v) if v is not None else None
    return sorted(out)


def end(poly, grav, times=1, more=0.0, start=(0.83, 0.85)):
    """A5: the swing at which the lowest leak reaches the floor"""
    def f(p):
        a = (1 - 1e-10) * (p[0] - floor(p[1])) if p[1] > -0.24 else -1
        return demands(p[0], a, p[1], poly, grav, times, more) if a > 0 else [9.0, 9.0]
    b, mu = fsolve(f, start, xtol=1e-11)
    a = (1 - 1e-10) * (b - floor(mu))
    d = times * height(b, a, mu)
    return float(b) + 1.5, float(mu) - 3.75, float(a), d, length(d), length(d, math.pi / 2), max(map(abs, f((b, mu))))


def thick(p):
    """A3, A11: the six copies on a plane of real thickness t (l = 1), all waves: V at 30 and 60 degrees less V at 0.
    tilt: a part of the leaks' moving half that is odd inside our plane; alike: the same outward on both sides"""
    b, a, mu, t, tilt, alike = p
    k, wk = nodes((0, .01, .1, .4, 1, 2, 4, 8, 16, 40, 100, 300), 12)
    nu, far, n = math.sqrt(mu + 0.25), 16.0, 2000
    h, z = far / n, math.cosh(far) ** t

    def one(c, odd):
        def f(s, w):
            e, g = math.cosh(s) ** -t, math.cosh(s) ** -2
            u = e * e * ((b + c * (1 + odd * math.tanh(s))) * g / t + mu * math.tanh(s) ** 2)
            return np.array([t / e * (w[0] ** 2 - k * k - u), -t / e * (w[0] - k)])
        w = np.array([k * kve(abs(nu - 1), k * z) / kve(nu, k * z) + (nu - 0.5) / z,
                      np.log(np.sqrt(2 * k * z / math.pi) * kve(nu, k * z))])
        for i in range(n):
            s = far - i * h
            q1 = f(s, w)
            q2 = f(s - h / 2, w - h / 2 * q1)
            q3 = f(s - h / 2, w - h / 2 * q2)
            w = w - h / 6 * (q1 + 2 * q2 + 2 * q3 + f(s - h, w - h * q3))
        return np.log(w[0] / k) + w[1]
    v = [sum(one(s * a * math.cos(q + 2 * math.pi * i / 3), tilt * (s if not alike else 1)) for i in range(3)
             for s in (1, -1)) for q in (0.0, math.pi / 6, math.pi / 3)]
    return [float((wk * k ** 3 * (x - v[0])).sum()) for x in v[1:]]


def cut(c):
    """the six leaks, b - A X, as the places X where the line c0 X + c1 cuts T_6"""
    r = np.roots(np.array(COS6, float) - np.array([0, 0, 0, 0, 0, c[0], c[1]]))
    return np.sort(r.real), float(np.abs(r.imag).max())


def corner():
    t, d = np.polynomial.Polynomial(COS6[::-1]), np.polynomial.Polynomial(COS6[::-1]).deriv()
    return fsolve(lambda p: [t(p[2]) - p[0] * p[2] - p[1], d(p[2]) - p[0], t(p[3]) - p[0] * p[3] - p[1],
                             d(p[3]) - p[0]], (1.49, 0.28, 0.47, -0.855), xtol=1e-13)


def second(b, a, mu):
    """A7, A10: the second way at one swing.  T: T_6(X) - 1 over the waves"""
    x = (rise(mu) + b) / a
    t = np.polyval(COS6, x) - 1
    j = (W3 / t).sum()
    y, d = float((W3 * x / t).sum() / j), height(b, a, mu)
    part = 24 * j / a ** 2 * np.array([-(y - 0.5), y + 0.5]) * (-1 if MUT.get("pair") else 1)
    e = 1e-3                                                 # the upper pair split by e, the lower whole: A7's line
    line = (24 * e * e, 1 - 12 * e * e)
    test = float((W3 * np.log1p(-(line[0] * x + line[1] - 1) / t)).sum()) / (e * a) ** 2
    c = corner()
    low = float((W3 * np.log1p(-(c[0] * x + c[1] - 1) / t)).sum()) if x[0] > cut(c[:2])[0][-1] else None
    hold = 0.0
    for be in np.linspace(-0.98, 0.999, 40):
        for al in np.linspace(0.02, 1.48, 60):
            r, im = cut((al, be))
            if im < 1e-6 and r[-1] < x[0]:
                s = a * a * sum((r[i] + r[5 - i]) ** 2 for i in range(3))
                hold = max(hold, -float((W3 * np.log1p(-(al * x + be - 1) / t)).sum()) / s)
    s, th = x * a - b, math.pi / 12                          # a quarter turn out: the push along the ring, and off it
    q = b + a * np.cos(th + math.pi * np.arange(6) / 3)
    still = np.vander(q - b, 4, increasing=True)
    g = np.array([(W3 * (1 / (s + v) - sum((b - v) ** n / (s + b) ** (n + 1) for n in range(4)))).sum() for v in q])
    g = g - still @ np.linalg.lstsq(still, g, rcond=None)[0]
    way = np.sin(th + math.pi * np.arange(6) / 3) / math.sqrt(3)
    off = math.sqrt(max(float(g @ g - (g @ way) ** 2), 0)) / abs(float(g @ way))
    return {"Y": y, "off": off, "parts": part, "test": test, "pace": math.sqrt(max(2 * y - 1, 0)),
            "low": low and low / d, "local": 12 * j * (y * y - 0.25) / a ** 2, "hold": hold}


def let_go(b, a, mu, reach=1.0, start=0.0, om=0.3153, age=14.516):
    """A8: both ways free, the leaks' motion counted as the light field's own is, our expansion slowing it.  From rest
    at a quarter turn; start: ln of our universe's size then.  Gyr until the height is nought, and the size then"""
    x = (rise(mu) + b) / a
    t, f2 = np.polyval(COS6, x) - 1, 12 * reach ** 2 / a ** 2

    def v(c):
        return float((W3 * np.log1p(-(c[0] * x + c[1] - 1) / t)).sum())
    unit = 3 * (1 - om) / v((0, 0))

    def metric(c):
        r = cut(c)[0]
        j = np.array([r, np.ones(6)]) / (np.polyval(np.polyder(COS6), r) - c[0]) * a
        return f2 * j @ j.T

    def f(_, s):
        c, q, g, e = s[:2], s[2:4], metric(s[:2]), 1e-5 * np.eye(2)
        dg = [(metric(c + i) - metric(c - i)) / 2e-5 for i in e]
        den = t + 1 - c[0] * x - c[1]
        dv = -unit * np.array([(W3 * x / den).sum(), (W3 / den).sum()])
        hub = math.sqrt(max(om * math.exp(-3 * s[4]) + (q @ g @ q / 2 + unit * v(c)) / 3, 0))
        rhs = -dv - 3 * hub * g @ q - (q[0] * dg[0] + q[1] * dg[1]) @ q + np.array([q @ i @ q for i in dg]) / 2
        return [*q, *np.linalg.solve(g, rhs), hub]

    def gone(_, s):
        return v(s[:2])
    gone.terminal = True
    s = solve_ivp(f, (0, 8), [1e-9, 0, 0, 0, start], events=gone, rtol=1e-6, atol=1e-9, max_step=0.05)
    return float(s.t[-1]) * age, float(s.y[4, -1]), len(s.t_events[0])


def held():
    """A9, exact: ways left with the turned sign and without; the four-factor form; which patterns the mirror turns"""
    d1, d2, d3 = d = sp.symbols("d1 d2 d3", real=True)
    form = 2 * sum(x ** 4 for x in d) - sum(x ** 2 for x in d) ** 2
    four = -(d1 + d2 + d3) * (-d1 + d2 + d3) * (d1 - d2 + d3) * (d1 + d2 - d3)
    b, th = sp.Rational(7, 8), sp.Rational(3, 10)
    s = [sp.Rational(6, 5) * sp.cos(th + 2 * sp.pi * i / 3).evalf(40) for i in range(3)]
    leaks = [b + x for x in s] + [b - x for x in s]
    powers = np.array([[float(p * x ** (p - 1)) for x in leaks] for p in range(1, 5)])
    rule = np.vstack([np.eye(3), -np.eye(3)])                # ours +d, theirs -d
    if MUT.get("rule"):
        rule = np.vstack([np.eye(3), np.eye(3)])             # the mutant: the sign not turned
    free = 6 - int(np.linalg.matrix_rank(powers, tol=1e-9))
    left = 4 - int(np.linalg.matrix_rank(powers @ np.column_stack([rule, np.ones(6)]), tol=1e-9))
    at = next(o for _, o in ec.orbits() if len(o) == 6 and (1, 0, "*", "*") in o)
    side = ec.group()[0][0], (-1, 1, 1, 1)
    flip = [at.index(ec.act(side, q)) for q in at]
    turn = sorted({(w.shape[1], ec.felt(w), int(round(float((w[flip] * w).sum() / (w * w).sum())))) for w in
                   ec.patterns(at)})
    rng = np.random.default_rng(702)
    x = rng.normal(size=6)

    def term(z):                                             # A10's, over the places
        return sum((z[i] + z[flip[i]] - 2 * z.mean()) ** 2 for i in range(6)) / 2
    moved = max(abs(term(x[[at.index(ec.act(g, q)) for q in at]]) - term(x)) for g in ec.group())
    light = max(abs(term(np.array([q[0] * math.cos(v + 2 * math.pi * q.index(0) / 3) for q in at])))
                for v in (0.1, 0.9, 2.2))
    cube = [w for w in ec.patterns(at) if w.shape[1] == 2]   # 667 allows a term linear in the second pattern
    even = next(w for w in cube if (w[flip] * w).sum() > 0)
    odd = next(w for w in cube if (w[flip] * w).sum() < 0)
    pull = max(abs(float(((odd @ rng.normal(size=2)) ** 2 * (even @ rng.normal(size=2))).sum())) for _ in range(5))
    way = np.array([-math.sin(0.3 + 2 * math.pi * i / 3) for i in range(3)])
    miss = float(np.abs(powers @ np.concatenate([way, -way])).max())
    return sp.expand(form - four), free, left, turn, moved, light, pull, miss


def walls(most=6):
    """A9: angles d_ij between the four planes (0 is ours).  Of the products that no mirror of a wall turns, how many
    does our plane's own mirror turn?"""
    pairs, kept, odd = list(itertools.combinations(range(4), 2)), 0, 0
    for n in range(1, most + 1):
        for m in itertools.combinations_with_replacement(pairs, n):
            count = [sum(i in p for p in m) for i in range(4)]
            if all(c % 2 == 0 for c in count[1:]):
                kept, odd = kept + 1, odd + count[0] % 2
    return kept, odd


def tails():
    """A12: what a witness who sees inside our plane finds, order by order in t/l: the size of 1/kappa^4 in ln det"""
    x, out = np.linspace(6, 20, 60), []
    p = np.array([x ** float(q) for q in (0, 3, 2, 1, -1, -2, -3, -4, -5, -6)]).T
    size = np.abs(p).max(axis=0)
    for h, mu in ((0.8, 0.8), (2.0, 0.85)):
        w, r = ei.half(x, 1.0, 0.0, 1.0, h, mu, n=6000)
        v = ei.logs(w)
        c = [np.linalg.lstsq(p / size, (v[n] + r[n]) * x ** 4, rcond=None)[0][0] / size[0] for n in range(1, 5)]
        out.append((h, mu, [float(q) for q in c]))
    return out


def tide(b, a, mu, poly):
    big, out = math.log(1 / THIN), []
    for th in (0.0, math.pi / 6):
        for s in (1, -1):
            v = copies([b + s * a * math.cos(th + 2 * math.pi * i / 3) for i in range(3)], mu, poly)
            out.append(v[0] + big * v[1])
    return out[2] - out[0], out[3] - out[1]


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    o = {"words": all(w in " ".join(el._item(n).split()) for n, w in WORDS.items())}
    if "inside" not in CACHE:
        with Pool(2) as pool:
            r = pool.map(order4, [(*GRAV, 0)] + [(1.5, 0.75)] + ei.PTS, chunksize=1)
        a = np.array([[h ** i * mu ** j for i, j in ei.MON] for h, mu in ei.PTS])
        CACHE["inside"] = r[0], r[1] + ei.thin((1.0,), 1.5, 0.75)[0], np.linalg.lstsq(a, np.array(r[2:]), rcond=None)[0]
        CACHE["push"], CACHE["tails"], CACHE["walls"] = push(), tails(), walls()
    o["grav"], o["twin"], poly = CACHE["inside"]
    one = [PARTS * x for x in o["grav"][:2]]                 # the alike kind alone, as at 667
    both = one if MUT.get("one_side") else [PARTS * x for x in o["grav"][2:]]
    o.update({"push": CACHE["push"], "tails": CACHE["tails"], "walls": CACHE["walls"], "held": held()})
    o["old"] = [end(poly, one, 1, 0.0, (0.65, 0.7)), end(poly, one, 2, 0.0, (0.675, 0.61))]
    o["ends"] = [end(poly, both, c, 0.0, s) for c, s in ((1, (0.83, 0.85)), (2, (0.78, 0.71)), (4, (0.75, 0.62)))]
    o["low"] = end(poly, both, 1, 0.0, (-0.83, 2.54))
    o["more"] = [end(poly, both, 1, x)[4] for x in (0.5, -0.5, 1.0, -1.0)]
    o["heavy"] = [end(poly, [both[0], both[1] + x], 1, -0.795)[4] for x in (61 / 128, -61 / 128)]
    if MUT:
        o["table"], o["count"], main = CACHE["o"]["table"], CACHE["o"]["count"], CACHE["o"]["main"]
    else:
        rows = {a: solve(a, poly, both) for a in SHOWN}
        o["count"] = {a: len(rows[a]) for a in SHOWN} | {a: len(solve(a, poly, both)) for a in (0.3, 0.36)}
        main = {a: rows[a][-1] for a in SHOWN}
        o["table"] = {a: (b + 1.5, m - 3.75, b - a - floor(m), height(b, a, m)) for a, (b, m) in main.items()}
    o["main"] = main
    o["second"] = {a: second(main[a][0], a, main[a][1]) for a in (1.0, 1.2, 1.3)}
    o["corner"] = corner()
    b, mu = main[1.2]
    if "thick" not in CACHE or MUT.get("unlike"):
        jobs = [(b, 1.2, mu, t, 0.0, True) for t in (0.01, 0.005, 0.0025)] + [
            (b, 1.2, mu, t, 0.3, not MUT.get("unlike")) for t in (0.01, 0.005)] + [
            (b, 1.2, mu, t, 0.01, False) for t in (0.01, 0.005)]
        with Pool(2) as pool:
            o["thick"] = pool.map(thick, jobs, chunksize=1)
        CACHE.setdefault("thick", o["thick"])
    o.setdefault("thick", CACHE["thick"])
    if not MUT:
        CACHE["cube"] = pg.cubic(0.005, 1.0, 1.0, 0.0) * 0.005 / 1.5
        CACHE["tide"] = tide(b, 1.2, mu, poly)
        CACHE["go"] = [let_go(b, 1.2, mu), let_go(b, 1.2, mu, 4.0, -5.0), let_go(b, 1.2, mu, 6.0, -5.0)]
        CACHE["o"] = o
    o["cube"], o["tide"], o["go"] = CACHE["cube"], CACHE["tide"], CACHE["go"]
    return o


def checks(o):
    r = [("A0", "R", "M's words 684 and 694", o["words"])]
    left, size, odd, mid = o["push"]
    r.append(("A1", "CX", "the plane solves its equations to %s; push %s of the register's; the law's odd part %s; the "
              "bend at the middle %s" % (left, size, odd, mid),
              left == [0, 0, 0] and size == 1 and odd == 0 and mid == 0))
    one, l1, two, l2 = o["grav"]
    r.append(("A2", "C", "a massless part: alike %.4f, log %.5f; opposite %.4f, log %.5f; both %.4f, %.5f; a field of "
              "weight -3 that ends there %.4f" % (one, l1, two - one, l2 - l1, two, l2, o["twin"]),
              abs(one - 0.3158) < 6e-4 and abs(l1 + 27 / 128) < 1e-9 and abs(l2 - 18 / 128) < 1e-9
              and abs(two - one - o["twin"]) < 1e-3))
    q, d = [x[0] for x in o["thick"]], o["table"][1.2][3]
    lim = [2 * q[1] - q[0], 2 * q[2] - q[1], 2 * q[4] - q[3]]
    best = (4 * lim[1] - lim[0]) / 3
    r.append(("A3", "C", "D at a swing of 1.2: closed form %.5f; planes 0.01, 0.005, 0.0025 l thick %s, carried to none "
              "%.5f; V at 60 degrees: %s; with the leak's shape tilted by 0.3 on both sides alike: %s" % (
                  d, ", ".join("%.5f" % x for x in q[:3]), best, ", ".join("%.0e" % x[1] for x in o["thick"][:3]),
                  ", ".join("%.0e" % x[1] for x in o["thick"][3:5])),
              abs(best / d - 1) < 5e-3 and all(abs(x[1]) < 1e-6 for x in o["thick"][:5]) and q[3] > 0 and q[4] > 0))
    r.append(("A4", "C", "swing: mean leak, M^2, above the floor, D, l at the top and a quarter turn out: " + "; ".join(
        "%.2f: %.3f, %.3f, %.2f, %.2e, %.2f, %.2f" % (a, *t, length(t[3]), length(t[3], math.pi / 2))
        for a, t in o["table"].items()) + "; solutions %s" % o["count"],
        all(t[2] > 0 for t in o["table"].values()) and o["count"][0.2] == o["count"][0.3] == 2
        and all(o["count"][a] == 1 for a in (0.36, 0.5, 0.8, 1.0, 1.1, 1.2, 1.3))
        and abs(o["table"][0.2][3] / 0.2 ** 6 - 6.6e-4) < 2e-5 and abs(o["table"][1.2][3] - 0.0095) < 1e-4))
    e, w = o["ends"], o["old"]
    r.append(("A5", "C", "the swing ends at %.3f (mean leak %.3f, M^2 %.3f): longest l %.2f um, a quarter turn out "
              "%.2f; each leak twice %.2f, %.2f; four times %.2f, %.2f; the other solution ends at %.2f, %.2f um; "
              "gravity on one side %.2f and %.2f (667: 8.80, 10.1)" % (
                  e[0][2], e[0][0], e[0][1], *(x for q in e for x in q[4:6]), o["low"][2], o["low"][4], w[0][4],
                  w[1][4]),
              max(q[6] for q in (*e, *w, o["low"])) < 1e-6 and abs(e[0][4] - 10.66) < 0.02
              and abs(e[0][5] - 8.965) < 0.02 and abs(e[1][4] - 11.48) < 0.03 and abs(w[0][4] - 8.80) < 0.03
              and abs(w[1][4] - 10.05) < 0.03))
    r.append(("A6", "E", "longest l with a further 0.5, -0.5, 1, -1: %s; with 658's figure for the heavy field's waves: "
              "%.2f or %.2f" % (", ".join("%.2f" % x for x in o["more"]), *o["heavy"]),
              9.8 < o["more"][0] < 9.95 and 11.2 < o["more"][1] < 11.4 and 8.8 < o["more"][2] < 9.0
              and 10.4 < o["heavy"][0] < 10.5 and 12.6 < o["heavy"][1] < 12.8))
    s = o["second"]
    r.append(("A7", "C", "swing: the upper pair's part, the lower's, pace, lowest over D: " + "; ".join(
        "%.1f: %.3f (direct %.3f), %.3f, %.2f, %.1f" % (a, x["parts"][0], x["test"], x["parts"][1], x["pace"],
                                                         x["low"])
        for a, x in s.items()) + "; the push off the ring over the push round it: %s; leaks there: %s" % (
            ", ".join("%.1f" % x["off"] for x in s.values()), ", ".join("%.3f" % -x for x in cut(o["corner"][:2])[0])),
        all(x["parts"][0] < 0 < x["parts"][1] and x["parts"].sum() > 0 and x["low"] < -2
            and abs(x["test"] / x["parts"][0] - 1) < 1e-2 and x["off"] > 5 for x in s.values())))
    g = o["go"]
    r.append(("A8", "C", "let go today at a reach of 1: nought in %.1f Gyr; from the start: at a reach of 4 when our "
              "universe was %.2f of its size, at 6, %.2f" % (g[0][0], math.exp(g[1][1]), math.exp(g[2][1])),
              all(x[2] for x in g) and 1.5 < g[0][0] < 2.1 and g[1][1] < 0 < g[2][1]))
    form, free, one, turn, moved, light, pull, miss = o["held"]
    r.append(("A9", "CX", "2 sum d^4 - (sum d^2)^2 less its four factors: %s; ways to move %d, with the turned sign %d; "
              "patterns (parts, first power felt, turned by our plane's mirror): %s; an allowed term pushes the second "
              "pattern off nought: %.2f; the turn is the way left, to %.0e; walls' angles: %d products, %d in the light "
              "field's way" % (form, free, one, turn, pull, miss, *o["walls"]),
              form == 0 and miss < 1e-9 and free == 2 and one == 1 and o["walls"][1] == 0 and pull > 1e-3
              and [x for x in turn if x[0] == 2] == [(2, 3, 1), (2, 6, -1)]))
    r.append(("A10", "CX; C", "the holding term under the 96: %.0e; along the light field's turn: %.0e; it has to be "
              "over " % (moved, light) + "; ".join("%.2f at %.1f (at rest %.2f)" % (
                  x["hold"], a, x["local"]) for a, x in s.items()),
        moved < 1e-9 and light < 1e-12 and all(0.8 < x["hold"] / x["local"] < 1.02 for x in s.values())))
    u = [x[1] * t / (0.01 * 1.2 ** 3) for x, t in zip(o["thick"][5:], (0.01, 0.005))]
    r.append(("A11", "CX; C", "sides unlike by a tilt f of the leak: V at 60 degrees %.2f and %.2f A^3 f l/t, so f of "
              "%.0e would match D at a swing of 1.2; alike, nought (A3); an even part of the leaks' motion, at %.0e" % (
                  *u, d / abs(u[1]) / 1.2 ** 3 * THIN, (d / 3 / o["cube"] * THIN) ** (1 / 3)),
              all(-0.6 < x < -0.4 for x in u) and 0.14 < o["cube"] < 0.17))
    r.append(("A12", "C", "inside our plane, orders 1 to 4: " + "; ".join("h = %.1f, mu = %.2f: %s" % (
        h, m, ", ".join("%.4f" % x for x in c)) for h, m, c in o["tails"]),
        all(abs(c[0] + h / 8) < 1e-3 and abs(c[1] + (h * h + h - m) / 8) < 2e-3 and max(map(abs, c[2:])) < 5e-3
            for h, m, c in o["tails"])))
    a, b = o["tide"]
    r.append(("A13", "C", "rest to top at a swing of 1.2: ours %+.3f, theirs %+.3f, left %.4f" % (a, b, a + b),
              abs((a + b) / d - 1) < 0.02 and abs(a - 38.88) < 0.05))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """gravity's waves counted on one side; the inside not alike on the two sides; the wrong pair; the sign not turned"""
    compute()
    want, caught = (("one_side", "A5"), ("unlike", "A3"), ("pair", "A7"), ("rule", "A9")), 0
    for name, tag in want:
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/%d caught" % (caught, len(want)))
    return caught == len(want)


def table():
    o = compute()
    poly, both = CACHE["inside"][2], [PARTS * x for x in o["grav"][2:]]

    def row(a, start):
        s = fsolve(lambda p: demands(p[0], a, p[1], poly, both) if p[1] > -0.24 and p[0] - a > floor(p[1])
                   else [9.0, 9.0], start, xtol=1e-11)
        return float(s[0]), float(s[1])
    for want in (5.0, 7.43, 8.24, 10.607):
        for v in (math.pi, math.pi / 2):
            found, p, last = None, o["main"][0.8], None
            for a in np.arange(0.8, 1.3705, 0.005):
                p = row(a, p)
                x = length(height(p[0], a, p[1]), v)
                if last and last[1] < want <= x:
                    found = last[0] + 0.005 * (want - last[1]) / (x - last[1])
                last = (a, x)
            print("l = %.2f um, %3.0f degrees out: swing %s" % (want, math.degrees(v),
                                                                "%.3f" % found if found else "none"))
    print("least angle for 8.24 um: %.0f degrees" % math.degrees(math.acos(1 - 2 * (8.24 / o["ends"][0][4]) ** 4)))


if __name__ == "__main__":
    if "--table" in sys.argv:
        table()
        sys.exit(0)
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
